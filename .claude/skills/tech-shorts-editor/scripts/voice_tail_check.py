#!/usr/bin/env python3
"""Soft word endings that are cut off ("batte-ry hai", "mil jate hain"): after the end of every kept piece the recording is followed until it is really quiet (22 dB under the speech level) or the next word starts.
python3 voice_tail_check.py DIR ..   lists pieces whose sound goes on for 0.05 s or more behind the cut: finished time, raw end, better end. Same for starts (sound before the start)"""
import sys, json, subprocess, numpy as np
def level(d):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", d + "/raw.mp4", "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768; n = len(x) // 160
    return np.convolve(20 * np.log10(np.sqrt((x[:n * 160].reshape(n, 160) ** 2).mean(1)) + 1e-6), [.25, .5, .25], "same")
def look(d):
    e = level(d); q = [(round(a * 30) / 30, round(b * 30) / 30) for a, b in json.load(open(d + "/segs.json"))]; sp = np.percentile(np.concatenate([e[int(a * 100):int(b * 100)] for a, b in q]), 75); quiet = max(sp - 22, np.percentile(e, 5) + 6); o = []; t = 0
    for i, (a, b) in enumerate(q):
        for side, p, s in (("END", b, 1), ("START", a, -1)):
            if side == "START" and i == 0: continue
            gap = (q[i + 1][0] - b if i + 1 < len(q) else 9) if s > 0 else a - q[i - 1][1]; k = int(round(p * 100)) if s > 0 else int(round(p * 100)) - 1; f = [e[k + s * j] if 0 <= k + s * j < len(e) else -99 for j in range(34)]; j = 0; low = f[0]
            while j < 32 and f[j] > quiet:
                low = min(low, f[j])
                if f[j] > low + 9 and f[j] > sp - 13 and j > 2: j = int(np.argmin(f[:j + 1])); break          # the next word starts: stop at the quietest place before it
                j += 1
            if j >= 5 and gap > .02: o.append((round(t + b - a if s > 0 else t, 2), side, round(p, 2), round(min(j / 100, max(0, gap - .02)), 2), int(f[0] - sp)))
        t += b - a
    return sp, quiet, o
if __name__ == "__main__":
    for d in sys.argv[1:]:
        sp, quiet, o = look(d); print(d.rstrip("/").split("/")[-1], f"speech {sp:.0f} dB |", " ; ".join(f"{t}s {s} raw {p} +{j}s ({v} dB)" for t, s, p, j, v in o) or "all ends fade out", flush=True)
