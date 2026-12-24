"""python3 numbers_check.py [DIR ..]   writes what is said in DIR/voice.wav in words, without digits ("unsath sau ninanway", not 5699).
Whisper often writes a wrong digit for spoken Urdu / Hindi numbers; compare every price and spec on screen with this text before rendering."""
import sys, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=2); t = m.hf_tokenizer; bad = [i for i in range(50000) if any(c.isdigit() for c in t.decode([i]))]
for d in sys.argv[1:] or ["."]:
    r = wave.open(f"{d}/voice.wav"); x = np.frombuffer(r.readframes(r.getnframes()), np.int16).astype(np.float32)[::r.getframerate() // 16000] / 32768; print("##", d, flush=True)
    for z in m.transcribe(x, language="hi", beam_size=2, condition_on_previous_text=False, suppress_tokens=[-1] + bad)[0]: print(f"{z.start:.1f} {z.text.strip()}", flush=True)
