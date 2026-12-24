"""python3 timing_check.py  (in a video folder): graphics area empty at the start of a scene, very short or long scenes, texts that stay too short to read"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ["short.py"]
import short as s
F = s.Film(); bad = 0; print("##", os.path.basename(os.getcwd()), round(F.total, 1), "s,", len(F.sc), "scenes")
for i, sc in enumerate(F.sc):
    a, b = F.st[i], F.st[i + 1]; off = lambda at: max(0, s.T(at) - s.T(sc.at)) if at is not None else 0; T = sorted(off(p.at) for p in sc.parts); caps = [off(at) if at else .3 for _, at in (sc.cap if isinstance(sc.cap, list) else [sc.cap] if sc.cap else [])]; w = []
    if T[0] > .3: w.append(f"empty for {T[0]:.2f} s")
    if b - a < .75: w.append(f"scene only {b - a:.2f} s")
    if max(T + caps) > b - a - .75: w.append(f"last text only {b - a - max(T + caps):.2f} s")
    if max(b - a - max(T + caps), *[y - x for x, y in zip(sorted(T + caps), sorted(T + caps)[1:] + [b - a])]) > 3.2: w.append("nothing new for more than 3.2 s")
    if w: bad += 1; print(f"  {i + 1:2d}  {a:5.1f}-{b:5.1f} {sc.layout:6s} raw {sc.at}: " + "; ".join(w))
print("  all good" if not bad else f"  {bad} scenes to look at")
