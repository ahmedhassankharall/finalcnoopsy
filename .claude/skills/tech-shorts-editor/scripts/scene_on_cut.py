# scene_on_cut.py DIR : scenes that start close to a cut (8 frames) but not on it; the engine itself moves a scene to the cut when it is up to 1.6 frames late
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__))
d = sys.argv[1]; os.chdir(d); sys.argv = ["short.py"]; sys.path.insert(0, HERE); import short as s
m = s.load(); cut = lambda t: next((o for o in s.STARTS if 0 < t - o < 1.6 / s.FPS), t); o = []
for i, x in enumerate(m.SCENES):
    if not i: continue
    t = cut(s.T(x.at)); k = min(s.STARTS, key=lambda c: abs(c - t)); f = (t - k) * s.FPS
    if .05 < abs(f) <= 8: o.append(f"scene {i + 1} ({x.kind if hasattr(x, 'kind') else ''}) raw {x.at}: {f:+.1f} frames from the cut at {k:.2f} s")
print(d.rstrip("/").split("/")[-1], f"{len(m.SCENES)} scenes, {len(s.STARTS)} pieces |", " ; ".join(o) or "all good")
