#!/usr/bin/env python3
"""Fills holes of a finished cut-out below the head: shirt between the fingers that was taken for the wall, a strip at the edge of the picture or a piece of sleeve that is missing for one or two frames
(found on 25 December 2026 in the iOS and Honor videos; the wall would shine through). Never touches what really looks like the empty room (gap between arm and body).
Run it in the folder of the video after deglitch.py (PERSON_MODEL set).     python3 holes.py [try]      try = only list. The files before are kept as cut_before/matte_*.mp4"""
import json, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import deglitch as D
W, H, K = D.W, D.H, D.K; w, h, R = W // 2, H // 2, 6

def find(job):
    f0, f1, n, shot = job; need = json.load(open("matte_need.json")); a0, a1 = max(0, f0 - R), min(n, f1 + R); A = D.rd("matte_a.mp4", a0, a1 - a0, "gray", f"scale={w}:{h}:flags=area"); buf, L, nxt = {}, [], a0
    for i in range(f0, f1):
        while nxt <= min(a1 - 1, i + R): buf[nxt] = np.frombuffer(A.stdout.read(w * h), np.uint8).reshape(h, w); nxt += 1
        [buf.pop(j) for j in list(buf) if j < i - R]
        if not need[i]: continue
        a = buf[i]; r = np.where((a > 127).sum(1) > 6)[0]
        if len(r) < 150: continue
        y0 = int(r[0]) + 175; cx = float(np.median(np.where(a[int(r[0]) + 60:int(r[0]) + 180] > 127)[1])); J = [j for j in range(max(a0, i - R), min(a1, i + R + 1)) if j != i and need[j] and shot[j] == shot[i]]
        if len(J) < 4: continue
        m = np.zeros((h, w), np.uint8); q, lab, st, _ = cv2.connectedComponentsWithStats((a < 235).astype(np.uint8), connectivity=8)          # 1 enclosed holes, also half-transparent ones
        for u in range(1, q):
            x, y, ww, hh, s = st[u]
            if s < 10 or s > 1500 or y < y0 or x < 2 or y < 2 or x + ww > w - 2 or (y + hh > h - 2 and hh > 9): continue          # a thin rest at the very bottom counts too
            k = lab == u; solid = np.median([(buf[j][k] > 235).mean() for j in J])
            dx = abs(x + ww / 2 - cx); neck = dx < 115 and y + hh / 2 < r[0] + 330          # beside the neck there is never a real gap (inside of the collar), and behind a hand in the middle of the picture there is always the chest
            if a[k].min() < (225 if neck else 190): m[k] = 1 if solid > .5 or neck or dx < 135 else 2
        near = [j for j in (i - 2, i - 1, i + 1, i + 2) if j in J]          # 2 pieces that both frames before and both frames after have
        if len(near) == 4:
            al = np.logical_and.reduce([buf[j] > 200 for j in near]) & (a < 128); al[:y0] = False; k = cv2.morphologyEx(al.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); q, lab, st, _ = cv2.connectedComponentsWithStats(k); m[np.isin(lab, [u for u in range(1, q) if st[u, 4] >= 25]) & (m == 0)] = 3
        if m.any(): L.append((i, np.packbits(m == 1).tobytes(), np.packbits(m == 2).tobytes(), np.packbits(m == 3).tobytes(), near))
    A.kill(); return L

def mend(x):
    import short as s
    i, m1, m2, m3, near = x; un = lambda b: np.unpackbits(np.frombuffer(b, np.uint8))[:w * h].reshape(h, w); m1, m2, m3 = un(m1), un(m2), un(m3); a = D.one("matte_a.mp4", i, "gray", 1); f = D.one("matte_fg.mp4", i, "rgb24", 3).astype(np.float32); o = D.one("head.mp4", i, "rgb24", 3); wall = s.empty_room(); keep = np.zeros((h, w), np.uint8); edge = keep.copy(); note = []
    q, lab, st, _ = cv2.connectedComponentsWithStats(((m1 + m2 + m3) > 0).astype(np.uint8), connectivity=8); small = cv2.resize(o, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; bg = None
    if wall is not None: bg = cv2.resize(wall[0], (w, wall[0].shape[0] // 2), interpolation=cv2.INTER_AREA); ok = cv2.resize(wall[1].astype(np.uint8), (w, bg.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
    for u in range(1, q):
        k = lab == u; transient = ((m1[k] + m3[k]) > 0).mean() > .5; like = None
        if bg is not None:
            kk = k[:bg.shape[0]] & ok[:, :w]
            if kk.sum() >= .5 * k.sum(): like = float(np.abs(small[:bg.shape[0]][kk] - bg[kk]).max(1).mean())
        fill = transient and (like is None or like > .035) or (like is not None and like > .13); note.append((int(k.sum()) * 4, int(st[u, 0]) * 2, int(st[u, 1]) * 2, "filled" if fill else "left", None if like is None else round(like, 3)))
        if fill: (edge if (m3[k] > 0).mean() > .5 else keep)[k] = 1
    if not keep.any() and not edge.any(): return i, None, None, note
    g = cv2.GaussianBlur(cv2.dilate(cv2.resize(keep * 255, (W, H), interpolation=cv2.INTER_LINEAR), K(7)).astype(np.float32), (0, 0), 1.2); na = np.maximum(a.astype(np.float32), g)
    if edge.any():                                     # at the outline: exactly as far as in the frames before and after (no light rim of the wall)
        z = cv2.GaussianBlur(cv2.dilate(cv2.resize(edge * 255, (W, H), interpolation=cv2.INTER_LINEAR), K(31)).astype(np.float32), (0, 0), 3.0) / 255; na = np.maximum(na, np.median(np.stack([D.one("matte_a.mp4", j, "gray", 1) for j in near]), 0) * z)
    na = na.clip(0, 255).round().astype(np.uint8)
    s.person(o.tobytes(), a[None, None].astype(np.float32) / 255); col = np.asarray(s.colour((o.astype(np.float32) / 255).transpose(2, 0, 1)[None], na)).reshape(H, W, 3).astype(np.float32); v = cv2.GaussianBlur(cv2.dilate(((na.astype(int) - a.astype(int)) > 12).astype(np.float32), K(5)), (0, 0), 1.0)[..., None]
    return i, na.tobytes(), (f * (1 - v) + col * v).clip(0, 255).round().astype(np.uint8).tobytes(), note

if __name__ == "__main__":
    dry = "try" in sys.argv; sys.argv = ["short.py"]; n = len(json.load(open("matte_need.json"))); c = 8; b = [n * i // c for i in range(c + 1)]; e = np.linspace(0, n, 9).astype(int)
    with ProcessPoolExecutor(3) as p:
        shot = D.shots(n); L = sum(p.map(find, [(int(e[i]), int(e[i + 1]), n, shot) for i in range(8)]), []); M = list(p.map(mend, L)); fix = {x[0]: x for x in M if x[1] is not None}
        G = []                                         # the same place in frames that follow each other = one line
        for x in sorted(M, key=lambda x: x[0]):
            for sz, px, py, what, like in x[3]:
                g = next((g for g in G if g["what"] == what and x[0] - g["f1"] <= 3 and abs(px - g["x"]) < 60 and abs(py - g["y"]) < 60), None)
                if g: g.update(f1=x[0], x=px, y=py, n=g["n"] + 1); g.update(px=sz, at=(x[0], px, py)) if sz > g["px"] else None
                else: G.append(dict(f0=x[0], f1=x[0], x=px, y=py, px=sz, what=what, like=like, n=1, at=(x[0], px, py)))
        print(Path.cwd().name + ":", len(fix), "frames with holes below the head" + (" (nothing changed)" if dry else " filled"), "|", sum(g["what"] == "filled" for g in G), "places filled,", sum(g["what"] == "left" for g in G), "stay (real gap between arm and body?)")
        [print(f"   {g['what']:6s} {g['f0'] / 30:6.2f} - {g['f1'] / 30:6.2f} s  {g['px']:5d} px  look at {g['at'][0]}:{g['at'][1]}:{g['at'][2]}" + (f"  difference to the empty room {g['like']}" if g["like"] is not None else "")) for g in sorted(G, key=lambda g: (g["what"], -g["px"]))[:60] if g["px"] >= 90]
        if dry or not fix: sys.exit()
        Path("holes.json").write_text(json.dumps(sorted({int(v) for v in fix} | set(json.loads(Path("holes.json").read_text()) if Path("holes.json").exists() else []))))          # these frames must be rendered again when a finished video exists
        Path("cut_before").mkdir(exist_ok=True); list(p.map(D.write, [(i, b[i], b[i + 1], {k: v for k, v in fix.items() if b[i] <= k < b[i + 1]}) for i in range(c)]))
    for t, o in (("a", "matte_a.mp4"), ("f", "matte_fg.mp4")):
        Path("dg.txt").write_text("".join(f"file 'dg_{t}{i:02d}.mp4'\n" for i in range(c))); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "dg.txt", "-c", "copy", f"dg_{o}"], check=True); os.replace(o, f"cut_before/{o}"); os.replace(f"dg_{o}", o); [os.remove(f"dg_{t}{i:02d}.mp4") for i in range(c)]
    os.remove("dg.txt"); print("repaired")
