#!/usr/bin/env python3
"""Does the outline of head, hair and ears jump from one frame to the next (flicker)? Looks at every frame of matte_a.mp4.
python3 jump_check.py DIR [px]     px = smallest jump that counts (5): mean over 24 rows, movement of the head taken out. Prints the times, worst first. About 20 s per video."""
import json, subprocess, sys
import numpy as np
W, H = 1080, 1440

def main(d, px):
    need = json.load(open(d + "/matte_need.json")); n = len(need); p = subprocess.Popen(["ffmpeg", "-v", "quiet", "-i", d + "/matte_a.mp4", "-vf", f"scale={W // 2}:{H // 2}:flags=area", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    q = json.load(open(d + "/segs.json")); q = q.get("segs", q) if isinstance(q, dict) else q; c = np.cumsum([0] + [x[1] - x[0] for x in q]); cut = {k for t in c for k in range(round(float(t) * 30) - 2, round(float(t) * 30) + 3)}          # where the recording is cut a jump is normal
    w, h = W // 2, H // 2; X = np.arange(w, dtype=np.float32); old = None; J = []
    for i in range(n):
        b = p.stdout.read(w * h)
        if len(b) < w * h: break
        if not need[i]: old = None; continue
        a = np.frombuffer(b, np.uint8).reshape(h, w).astype(np.float32) / 255; r = np.where((a > .5).sum(1) > 6)[0]
        if len(r) < 200: old = None; continue
        ty = int(r[0]); s = a[ty + 50:ty + 200].sum(0); mid = int((s * X).sum() / s.sum()); o = []
        for half in (a[:, :mid][:, ::-1], a[:, mid:]): o.append(np.cumprod(half > .25, 1).astype(np.float32).__mul__(half).sum(1))          # width from the middle to the outline, softly
        o = np.stack(o); v = (ty, mid, o)
        if old is not None and abs(old[0] - ty) < 12:
            for k, side in enumerate(("left", "right")):
                y0 = min(ty, old[0]) + 40; q0, q1 = old[2][k][y0:y0 + 200], o[k][y0:y0 + 200]; m0, m1 = (old[1], mid); e0, e1 = (q0 - m0, q1 - m1) if k == 0 else (q0 + m0, q1 + m1); D = e1 - e0; D = D - np.median(D); f = np.abs(np.convolve(D, np.ones(12) / 12, "valid")); z = int(f.argmax())
                if f[z] * 2 > px and i not in cut: J.append((i / 30, side, float(f[z] * 2), (y0 + z + 6 - ty) * 2))
        old = v
    p.kill(); return J

if __name__ == "__main__":
    d = sys.argv[1]; J = main(d, float(sys.argv[2]) if len(sys.argv) > 2 else 5.); G = []
    for r in J:
        if G and r[0] - G[-1][-1][0] < .4: G[-1].append(r)
        else: G.append([r])
    print(f"{d.rstrip('/').split('/')[-1]}: {len(J)} jumps in {len(G)} places"); [print(f"   {x[0][0]:6.2f} - {x[-1][0]:6.2f} s  {max(r[2] for r in x):4.0f} px at {max(x, key=lambda r: r[2])[0]:.2f} s, {max(x, key=lambda r: r[2])[1]}, {max(x, key=lambda r: r[2])[3]} px below the top of the head ({len(x)})") for x in sorted(G, key=lambda x: -max(r[2] for r in x))[:16]]
