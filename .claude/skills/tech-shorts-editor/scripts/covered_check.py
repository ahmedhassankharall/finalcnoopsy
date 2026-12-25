#!/usr/bin/env python3
"""Is a text, label or picture covered by the head of the speaker (or by his round window)? Looks at every scene with him, four times a second, part by part.
In the folder of the video, after `matte`: python3 covered_check.py      prints what is covered and when; a text or label must not lose a single letter, the lower edge of a phone picture may touch the hair"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ["short.py"]
import numpy as np, short as s; sys.modules["short"] = s
from concurrent.futures import ProcessPoolExecutor

def words(f, depth=0):
    """text or picture name inside the drawing function of a part"""
    o = []
    for c in (f.__closure__ or ()):
        v = c.cell_contents
        if isinstance(v, str) and len(v) > 1 and not v.startswith("#") and v not in ("italic", "bold", "medium"): o.append(v)
        elif callable(v) and hasattr(v, "__closure__") and depth < 2: o += words(v, depth + 1)
    return o
def scene(k):
    F = s.Film(); sc = F.sc[k]; t0, t1 = F.st[k], F.st[k + 1]; R = {}
    if sc.layout not in ("stage", "circle"): return []
    for t in np.arange(t0 + .3, t1 - .05, .25):
        sp = s.Speaker(float(t)); v = sp.next(); sp.close(); q = float(t - t0); base = s.bg(sc.bg).copy(); on = base.copy()
        if sc.layout == "stage": s.stage(on, v, F.pl, sc.z * min(1, q / 1.5) if sc.z < .055 else sc.z, sc.bg == "lime")
        else: s.circle(on, v, F.pl, sc.cx, sc.cy)
        b = np.asarray(base.convert("RGB")).astype(int); man = np.abs(np.asarray(on.convert("RGB")).astype(int) - b).max(2) > 70
        if sc.layout == "stage": man[s.FT:] = True
        for n, p in enumerate(sc.parts):
            a = 0 if p.at is None else max(0, s.T(p.at) - s.T(sc.at)); u = 1e9 if p.until is None else s.T(p.until) - s.T(sc.at)
            if not q - a > .35 or q >= u: continue
            c = base.copy(); p.draw(c, q - a, sc.ink); m = np.abs(np.asarray(c.convert("RGB")).astype(int) - b).max(2) > 45; hid = int((m & man).sum())
            if hid > 60: w = (words(p.draw) or ["?"])[0]; R.setdefault((n, w), []).append((float(t), hid, round(100 * hid / max(1, int(m.sum())))))
    return [(k + 1, sc.layout, w, min(x[0] for x in r), max(x[0] for x in r), max(x[1] for x in r), max(x[2] for x in r)) for (n, w), r in R.items()]
if __name__ == "__main__":
    n = len(s.Film().sc)
    with ProcessPoolExecutor(3) as p: L = sum(p.map(scene, range(n)), [])
    print(os.path.basename(os.getcwd()) + ":", "nothing covered" if not L else ""); [print(f"   scene {k} ({l}) {a:.1f} - {b:.1f} s: '{w}' {px} px covered, {pc} %") for k, l, w, a, b, px, pc in L]
