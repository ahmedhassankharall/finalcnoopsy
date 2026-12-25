#!/usr/bin/env python3
"""Does the colour of the face stay the same through the whole video? Measures the skin of both cheeks and the forehead in the finished cut-out, five times a second.
python3 tone_check.py DIR [limit]      prints every step of the colour (default: more than 7 of 255 against the median of the video; also shows brightness, red - blue and green - (red + blue) / 2)"""
import json, subprocess, sys
import numpy as np
d = sys.argv[1]; lim = float(sys.argv[2]) if len(sys.argv) > 2 else 7; need = json.load(open(d + "/matte_need.json")); n = len(need); w, h = 270, 360; p = [subprocess.Popen(["ffmpeg", "-v", "quiet", "-i", f"{d}/{f}", "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", c, "-"], stdout=subprocess.PIPE) for f, c in (("matte_a.mp4", "gray"), ("matte_fg.mp4", "rgb24"))]; R = []
for i in range(n):
    a, f = p[0].stdout.read(w * h), p[1].stdout.read(w * h * 3)
    if len(f) < w * h * 3: break
    if not need[i] or i % 6: continue
    a = np.frombuffer(a, np.uint8).reshape(h, w) > 200; f = np.frombuffer(f, np.uint8).reshape(h, w, 3).astype(np.float32); r = np.where(a.sum(1) > 4)[0]
    if len(r) < 100: continue
    ty = int(r[0]); cx = int(np.median(np.where(a[ty + 40:ty + 90])[1])); q = np.concatenate([f[ty + 88:ty + 104, cx - 34:cx - 20].reshape(-1, 3), f[ty + 88:ty + 104, cx + 20:cx + 34].reshape(-1, 3)]); m = np.median(q, 0); R.append((i / 30, m.mean(), m[0] - m[2], m[1] - (m[0] + m[2]) / 2))
R = np.array(R); med = np.median(R[:, 1:], 0); bad = (np.abs(R[:, 1:] - med) > [lim * 2.2, lim, lim]).any(1); G = []
for r, b in zip(R, bad):
    if not b: continue
    if G and r[0] - G[-1][-1][0] < .9: G[-1].append(r)
    else: G.append([r])
print(f"{d.rstrip('/').split('/')[-1]}: face brightness {med[0]:.0f}, red - blue {med[1]:.0f};", "colour steady" if not G else f"{int(bad.sum())} of {len(R)} moments differ"); [print(f"   {g[0][0]:6.1f} - {g[-1][0]:6.1f} s: brightness {np.mean([x[1] for x in g]):.0f}, red - blue {np.mean([x[2] for x in g]):.0f}") for g in G[:14]]
