#!/usr/bin/env python3
"""Reads the voice of finished videos once more (rule 10 of the never-again list): text with times, words said twice in a row, pauses.
python3 final_text.py OUT.txt VIDEO [VIDEO ..]      about one minute per video"""
import sys, re, subprocess
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=2); o = open(sys.argv[1], "w")
for f in sys.argv[2:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    s, _ = m.transcribe(x, language="ur", word_timestamps=True, beam_size=5, condition_on_previous_text=False, vad_filter=False, initial_prompt="ٹیک ویڈیو، موبائل فون کا ریویو۔"); W = []; print("=====", f, file=o)
    for q in s: print(f"{q.start:6.2f} {q.text.strip()}", file=o); W += q.words
    n = [re.sub(r"[^\w]", "", w.word) for w in W]
    for i in range(1, len(W)):
        if W[i].start - W[i - 1].end > .55: print(f"   PAUSE {W[i].start - W[i - 1].end:.2f} s at {W[i - 1].end:.2f}", file=o)
        for k in (1, 2, 3, 4):
            if i >= k and i + k <= len(W) and n[i - k:i] == n[i:i + k] and "".join(n[i:i + k]): print(f"   TWICE '{' '.join(n[i:i + k])}' at {W[i].start:.2f}", file=o); break
    o.flush()
