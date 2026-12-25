#!/usr/bin/env python3
"""Do the speaker's take and the scene change on the same frame? Looks at every cut of the finished video.
python3 cutsync.py DIR [FILE]      lists cuts where his picture jumps in one frame and the background (edges of the picture) in another"""
import json, subprocess, sys
import numpy as np
d = sys.argv[1]; f = d + "/" + (sys.argv[2] if len(sys.argv) > 2 else "final.mp4"); w, h = 108, 192
q = json.load(open(d + "/segs.json")); L = [round(b * 30) - round(a * 30) for a, b in q]; C = np.cumsum(L)[:-1]; bad, n = [], 0
for c in C:
    k0 = max(0, int(c) - 8); b = subprocess.run(["ffmpeg", "-v", "error"] + (["-ss", f"{(k0 - .5) / 30:.4f}"] if k0 else []) + ["-i", f, "-frames:v", "17", "-vsync", "0", "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    v = np.frombuffer(b, np.uint8).reshape(-1, h, w, 3).astype(np.float32); x = np.abs(np.diff(v, axis=0)).mean(3); edge = np.concatenate([x[:, :, :4], x[:, :, -4:]], 2).mean((1, 2)); face = np.maximum(x[:, 96:150, 34:74].mean((1, 2)), x[:, 160:184, 78:100].mean((1, 2)))          # frame and window layouts | round window
    e, s = int(edge.argmax()), int(face.argmax()); n += 1
    if edge[e] < 20: continue          # no new scene at this cut, or two dark scenes (cannot be told apart at the edges)
    if face[s] > 5 and s != e: bad.append((k0 + 1 + e, k0 + 1 + s, round(float(face[s])), round(float(face[e]))))
print(f"{d.rstrip('/').split('/')[-1]}: {n} cuts,", "take and scene always change together" if not bad else f"{len(bad)} not together:"); [print(f"   scene at frame {a} ({a / 30:.2f} s), his picture at {b} ({b - a:+d})   strength {p} / at the scene change {r}") for a, b, p, r in bad]
