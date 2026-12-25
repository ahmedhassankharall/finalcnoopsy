#!/usr/bin/env python3
"""Repairs short glitches of a finished cut-out: a piece of ear, hair or jaw that is missing (or a bit of chair that shows) for one to three frames only. Head only, hands are never touched.
Every frame is compared with the three frames before and after it, moved to the same head position. What differs from nearly all of them in a compact area (not just a thin moving edge) is replaced;
colours come from the recorded frame. Run it in the folder of the video after `matte` (PERSON_MODEL set), then jump_check.py, then render.
python3 deglitch.py [try] [long] [from to]      try = only list the places, change nothing; from to = seconds. The files before are kept as cut_before/matte_*.mp4
long = patches of the chair that show for up to about 10 frames (black shirt, 25 December 2026): compared with 12 frames before and after, only "too much" and only bigger areas, from the ear (290 px below the top of the head) down to the collar.
Thick patches only (26 px): the outline of a head that turns quickly is a thin strip. Never higher: hair that swings out for a few frames is no mistake (it cut away real hair in the Honor video)"""
import json, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); cv2.setNumThreads(1)
LONG = "long" in sys.argv or os.environ.get("DG_LONG") == "1"; os.environ["DG_LONG"] = "1" if LONG else "0"; W, H, R = 1080, 1440, 12 if LONG else 3; LOW = 620 if LONG else 470; TOP = 290; agree = lambda n: .58 * n if LONG else n - 2          # LOW = rows below the top of the head
K = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))

def rd(f, i0, n, pf, vf=None): return subprocess.Popen(["ffmpeg", "-v", "quiet", "-ss", f"{max(0, i0 / 30 - .005):.3f}", "-i", f, "-frames:v", str(n)] + (["-vf", vf] if vf else []) + ["-f", "rawvideo", "-pix_fmt", pf, "-"], stdout=subprocess.PIPE)
def one(f, i, pf, c): p = rd(f, i, 1, pf); b = p.stdout.read(W * H * c); p.wait(); return np.frombuffer(b, np.uint8).reshape((H, W, 3) if c == 3 else (H, W))
def shots(n):
    """number of the shot for every frame. The recording is cut at the times of segs.json, give or take two frames: the biggest change of the picture shows the exact frame"""
    q = json.load(open("segs.json")); q = q.get("segs", q) if isinstance(q, dict) else q; B = []; w, h = W // 4, H // 4
    for t in np.cumsum([x[1] - x[0] for x in q])[:-1]:
        c = round(float(t) * 30); f0 = max(0, c - 3); p = rd("head.mp4", f0, 7, "gray", f"scale={w}:{h}:flags=area"); f = np.frombuffer(p.stdout.read(w * h * 7), np.uint8); f = f[:len(f) // (w * h) * w * h].reshape(-1, h, w).astype(np.float32); p.wait()
        if len(f) > 1: B.append(f0 + 1 + int(np.abs(np.diff(f, axis=0)).mean((1, 2)).argmax()))
    return np.searchsorted(B, np.arange(n), side="right")

def find(job):
    """search at half size: [(frame, [(neighbour, dx, dy)], top of the head)]"""
    f0, f1, n, shot = job; need = json.load(open("matte_need.json")); a0, a1 = max(0, f0 - R), min(n, f1 + R); w, h = W // 2, H // 2; A, O = rd("matte_a.mp4", a0, a1 - a0, "gray", f"scale={w}:{h}:flags=area"), rd("head.mp4", a0, a1 - a0, "gray", f"scale={W // 4}:{H // 4}:flags=area"); buf, L, nxt = {}, [], a0; win = cv2.createHanningWindow((W // 4 - 60, 150), cv2.CV_32F)
    for i in range(f0, f1):
        while nxt <= min(a1 - 1, i + R): a = np.frombuffer(A.stdout.read(w * h), np.uint8).reshape(h, w); g = np.frombuffer(O.stdout.read(w * h // 4), np.uint8).reshape(h // 2, w // 2).astype(np.float32); buf[nxt] = (a, g); nxt += 1
        [buf.pop(j) for j in list(buf) if j < i - R]
        J = [j for j in range(max(a0, i - R), min(a1, i + R + 1)) if j != i and need[j] and shot[j] == shot[i]] if need[i] else []
        if len(J) < 4 or not min(J) < i < max(J): continue
        a, g = buf[i]; r = np.where((a > 127).sum(1) > 6)[0]
        if len(r) < 150: continue
        ty = int(r[0]); z = int(np.clip(ty // 2 + 40, 0, h // 2 - 150)); f = g[z:z + 150, 30:W // 4 - 30]; y0, y1 = (min(h - 60, ty + TOP // 2) if LONG else max(0, ty - 5)), min(h, ty + LOW // 2); st, mv = [], []          # head only (470 px): a fast hand below it differs from its neighbours too, and is no mistake
        for j in J:
            (dx, dy), _ = cv2.phaseCorrelate(buf[j][1][z:z + 150, 30:W // 4 - 30], f, win); dx, dy = (float(np.clip(v * 4, -60, 60)) for v in (dx, dy)); mv.append((j, dx, dy)); st.append(cv2.warpAffine(buf[j][0], np.float32([[1, 0, dx / 2], [0, 1, dy / 2 - y0]]), (w, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
        st = np.stack(st).astype(np.int16); c = np.median(st, 0); d = a[y0:y1].astype(np.int16) - c; m = ((np.abs(d) > 110) & ((np.abs(st - c) < 90).sum(0) >= agree(len(J)))).astype(np.uint8)
        if LONG: m &= (d > 0).astype(np.uint8)
        if m.sum() < (75 if LONG else 20): continue
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, K(13 if LONG else 5)); q, lab, sz, _ = cv2.connectedComponentsWithStats(m); good = [u for u in range(1, q) if sz[u, 4] >= (75 if LONG else 24)]
        if good: m = np.isin(lab, good); L.append(dict(i=i, mv=mv, ty=ty * 2, px=int(m.sum()) * 4, what="missing" if (d[m] < 0).mean() > .5 else "too much", row=(int(np.where(m.any(1))[0][0]) + y0 - ty) * 2, side="left" if np.where(m.any(0))[0].mean() < w / 2 else "right"))
    [p.kill() for p in (A, O)]; return L

def mend(x):
    """one frame in full size -> (alpha, colours)"""
    import short as s
    i, ty = x["i"], x["ty"]; a = one("matte_a.mp4", i, "gray", 1); f = one("matte_fg.mp4", i, "rgb24", 3).astype(np.float32); o = one("head.mp4", i, "rgb24", 3); y0, y1 = (min(H - 120, ty + TOP) if LONG else max(0, ty - 10)), min(H, ty + (LOW + 60 if LONG else 580))
    st = np.stack([cv2.warpAffine(one("matte_a.mp4", j, "gray", 1), np.float32([[1, 0, dx], [0, 1, dy - y0]]), (W, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for j, dx, dy in x["mv"]]).astype(np.int16); c = np.median(st, 0); cur = a[y0:y1].astype(np.int16); d = cur - c
    m = ((np.abs(d) > 100) & ((np.abs(st - c) < 90).sum(0) >= agree(len(st))) & ((d > 0) | (not LONG))).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, K(25 if LONG else 7)); q, lab, sz, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lab, [u for u in range(1, q) if sz[u, 4] >= 80])
    weak = ((np.abs(d) > (12 if LONG else 45)) & (((st > 127) == (c > 127)).sum(0) >= agree(len(st))) & ((d > 0) | (not LONG))).astype(np.uint8); q, lab = cv2.connectedComponents(cv2.morphologyEx(weak, cv2.MORPH_CLOSE, K(5))); m = np.isin(lab, [u for u in np.unique(lab[m]) if u]) | m          # the whole piece, also its thin ends
    q, lab = cv2.connectedComponents(m.astype(np.uint8)); m = np.isin(lab, [u for u in np.unique(lab[:max(1, ty + LOW - y0)]) if u])          # a piece of jaw may go on below the head zone, a hand that only shows below it stays
    m &= ~((d > 0) & (o[y0:y1, :, 0].astype(np.int16) - o[y0:y1, :, 2] > 26))          # skin that is "too much" is a finger, not a piece of the chair
    if LONG:                                           # a hand is near: leave the whole place alone (the dark edge of a finger is not skin-coloured and was cut in the iOS video)
        red = cv2.blur((o[y0:y1, :, 0].astype(np.int16) - o[y0:y1, :, 2] > 26).astype(np.float32), (25, 25)); q, lab = cv2.connectedComponents(cv2.dilate(m.astype(np.uint8), K(15))); m = m & ~np.isin(lab, [u for u in range(1, q) if red[lab == u].max() > .35])
    w = cv2.GaussianBlur(cv2.dilate(m.astype(np.float32), K(13)), (0, 0), 2.2); na = a.copy(); na[y0:y1] = (cur * (1 - w) + c * w).clip(0, 255).round().astype(np.uint8)
    s.person(o.tobytes(), a[None, None].astype(np.float32) / 255); col = np.asarray(s.colour((o.astype(np.float32) / 255).transpose(2, 0, 1)[None], na)).reshape(H, W, 3).astype(np.float32); v = np.zeros((H, W), np.float32); v[y0:y1] = cv2.GaussianBlur(cv2.dilate((m & (d < 0)).astype(np.float32), K(9)), (0, 0), 2.0)
    return i, na.tobytes(), (f * (1 - v[..., None]) + col * v[..., None]).clip(0, 255).round().astype(np.uint8).tobytes()

def write(job):
    k, f0, f1, fix = job
    for t, src, pf, c, u in (("a", "matte_a.mp4", "gray", 1, 1), ("f", "matte_fg.mp4", "rgb24", 3, 2)):
        r = rd(src, f0, f1 - f0, pf); e = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", pf, "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "9", "-preset", "veryfast", "-g", "15", "-threads", "1", "-pix_fmt", "yuv444p", f"dg_{t}{k:02d}.mp4"], stdin=subprocess.PIPE)
        for i in range(f0, f1): b = r.stdout.read(W * H * c); e.stdin.write(fix[i][u] if i in fix else b)
        r.kill(); e.stdin.close(); assert e.wait() == 0
    return k

if __name__ == "__main__":
    dry = "try" in sys.argv; z = [float(v) for v in sys.argv[1:] if v not in ("try", "long")]; sys.argv = ["short.py"]; n = len(json.load(open("matte_need.json"))); c = 8; b = [n * i // c for i in range(c + 1)]; g0, g1 = (int(z[0] * 30), min(n, int(z[1] * 30))) if len(z) == 2 else (0, n); e = np.linspace(g0, g1, 9 if g1 - g0 > 300 else 2).astype(int)
    with ProcessPoolExecutor(3) as p:
        shot = shots(n); L = sum(p.map(find, [(int(e[i]), int(e[i + 1]), n, shot) for i in range(len(e) - 1)]), []); print(Path.cwd().name + ":", len(L), "frames with a short glitch", "(nothing changed)" if dry else "")
        [print(f"   {x['i'] / 30:6.2f} s  {x['px']:5d} px {x['what']}, {x['side']}, {x['row']} px below the top of the head") for x in sorted(L, key=lambda x: -x["px"])[:16]]
        if dry or not L: sys.exit()
        fix = {r[0]: r for r in p.map(mend, L)}; Path("cut_before").mkdir(exist_ok=True); list(p.map(write, [(i, b[i], b[i + 1], {k: v for k, v in fix.items() if b[i] <= k < b[i + 1]}) for i in range(c)]))
    for t, o in (("a", "matte_a.mp4"), ("f", "matte_fg.mp4")):
        Path("dg.txt").write_text("".join(f"file 'dg_{t}{i:02d}.mp4'\n" for i in range(c))); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "dg.txt", "-c", "copy", f"dg_{o}"], check=True); os.replace(o, f"cut_before/{o}"); os.replace(f"dg_{o}", o); [os.remove(f"dg_{t}{i:02d}.mp4") for i in range(c)]
    os.remove("dg.txt"); print("repaired")
