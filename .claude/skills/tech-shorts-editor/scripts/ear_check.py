#!/usr/bin/env python3
"""Every frame of a finished cut-out: does a dark bump (chair) stick out above an ear, is a light spot (old wall, rim of the chair) left beside the hair, does an ear break off?
python3 ear_check.py DIR [px]      DIR = folder of the video with matte_a.mp4 and matte_fg.mp4; px = smallest bump that counts (5). Prints the times with a flaw, worst first. Every second frame; about 40 s for a 65 s video."""
import json, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
W, Y0, H = 1080, 200, 720; LUM = np.array([.299, .587, .114], np.float32) / 255

def part(job):
    d, f0, f1, px = job; q = [subprocess.Popen(["ffmpeg", "-v", "quiet", "-ss", f"{max(0, f0 / 30 - .005):.3f}", "-i", f"{d}/{n}", "-frames:v", str(f1 - f0), "-vf", f"crop={W}:{H}:0:{Y0}", "-f", "rawvideo", "-pix_fmt", p, "-"], stdout=subprocess.PIPE) for n, p in (("matte_a.mp4", "gray"), ("matte_fg.mp4", "rgb24"))]
    need = json.load(open(d + "/matte_need.json")); R = []; X = np.arange(W)
    for i in range(f0, f1):
        b = [q[0].stdout.read(W * H), q[1].stdout.read(W * H * 3)]
        if len(b[1]) < W * H * 3: break
        if not need[i] or i % 2: continue
        a = np.frombuffer(b[0], np.uint8).reshape(H, W) > 127; g = np.frombuffer(b[1], np.uint8).reshape(H, W, 3); r = np.where(a.sum(1) > 12)[0]
        if len(r) < 400: continue
        ty = int(r[0]); s = a[ty + 100:ty + 400].sum(0); mid = int((s * X).sum() / s.sum())
        for sg in (-1, 1):
            side = (X - mid) * sg; rows = np.arange(ty + 150, min(H, ty + 470)); xo = np.where(a[rows], side[None], -1).max(1).astype(np.float32)
            if (xo < 60).any(): continue
            px_ = np.stack([g[rows, np.clip(mid + sg * (xo - k), 0, W - 1).astype(int)] for k in range(2, 15)]).astype(np.float32); l = px_ @ LUM; rb = px_[..., 0] - px_[..., 2]
            skin = (np.median(rb[:5], 0) > 26) & (np.median(l[:5], 0) > .30); dark = (np.median(l[:5], 0) < .36) & ~skin
            n = [z for z in np.where(skin)[0] if z > 60 and skin[z:z + 25].mean() > .75]; ear = int(n[0]) if n else 190          # first row where skin (the ear) is the outline
            w0 = int(xo[:110].argmax()); lo = np.concatenate([xo[:w0], np.minimum.accumulate(xo[w0:])]); bump = np.where(dark, xo - lo, 0)          # from the widest point of the hair down to the ear the outline only goes inwards
            if ear < 185: bump[ear - 30:ear + 3] = np.maximum(bump[ear - 30:ear + 3], np.where(dark, xo - np.median(xo[ear + 3:ear + 16]), 0)[ear - 30:ear + 3])          # hair hanging over the ear
            bump[:w0 + 1] = 0; bump[ear + 4:] = 0; k = int(bump.argmax()); e = (bump > px).sum()
            t0 = max(0, ear - 80); light = int(((l > .62) & (rb < 34))[1:, t0:ear + 12].sum())
            R.append((i / 30, "left" if sg < 0 else "right", float(bump[k]) if e > 4 else 0., int(e), light, ty + Y0 + 150 + k))
    [p.kill() for p in q]; return R

if __name__ == "__main__":
    d = sys.argv[1]; px = float(sys.argv[2]) if len(sys.argv) > 2 else 5; need = json.load(open(d + "/matte_need.json")); n = len(need); J = []; i = 0
    while i < n:                                       # only the stretches with the speaker on screen, in pieces of 6 s
        if not need[i]: i += 1; continue
        k = i
        while k < n and need[k] and k - i < 180: k += 1
        J.append((d, i, k, px)); i = k
    with ProcessPoolExecutor(3) as p: R = sum(p.map(part, J), [])
    for name, k, lim in (("dark bump above the ear", 2, px), ("light spot beside the hair", 4, 12)):
        for s in ("left", "right"):
            q = [r for r in R if r[1] == s and r[k] > lim]; g = []
            for r in q:
                if g and r[0] - g[-1][-1][0] < .3: g[-1].append(r)
                else: g.append([r])
            print(f"{name}, {s}: {len(q)} of {sum(r[1] == s for r in R)} frames"); [print(f"   {x[0][0]:6.2f} - {x[-1][0]:6.2f} s  worst {max(r[k] for r in x):.0f} at {max(x, key=lambda r: r[k])[0]:.2f} s ({len(x)} frames)") for x in sorted(g, key=lambda x: -max(r[k] for r in x) * min(len(x), 8))[:14]]
