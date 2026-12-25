#!/usr/bin/env python3
"""Every cut of the voice: do the words right after the cut already stand in the 2.6 s before it (or the words before the cut again after it)? Compares the sound, so nothing hides behind a transcript.
python3 voice_joint_check.py DIR [DIR ..]     needs voice.wav and segs.json; everything from about .72 is listened to"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import voice_repeat_check as R
for d in sys.argv[1:]:
    q, on = R.feat(d + "/voice.wav"); T = len(q); C = np.cumsum([round(b * 30) / 30 - round(a * 30) / 30 for a, b in json.load(open(d + "/segs.json"))])[:-1]; o = []
    for c in C:
        k = int(round(c * 100)); best = (0, 0, 0, 0)
        for W in (24, 34, 50, 75):
            for s in range(k, min(T - W, k + 22), 2):          # words after the cut
                a = q[s:s + W]; m = on[s:s + W]
                if m.mean() < .6: continue
                for t in range(max(0, k - 260), max(0, k - W + 6)):
                    v = (np.maximum(np.maximum((a * q[t:t + W]).sum(1), (a[1:] * q[t:t + W - 1]).sum(1).tolist() + [0]), [0] + (a[:-1] * q[t + 1:t + W]).sum(1).tolist()) * m).mean() + .0012 * W if on[t:t + W].mean() > .6 else 0
                    if v > best[0]: best = (float(v), t / 100, s / 100, W / 100)
        o.append((best, c))
    o.sort(reverse=True); print(d.rstrip("/").split("/")[-1], f"{len(C)} cuts |", "  ".join(f"cut {c:.2f}: {b[1]:.2f}s = {b[2]:.2f}s ({b[3]:.2f}s) {b[0]:.2f}" for b, c in o[:4]), flush=True)
