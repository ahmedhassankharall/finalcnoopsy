"""python3 precheck.py OUT.jpg N [k/m]   (in a video folder, before `matte`): N moments spread over the parts where the speaker is on screen, cut out on lime, head to collar.
k/m = only every m-th moment starting with k (run several at the same time). Red number = second of the finished video."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); O, N = sys.argv[1], int(sys.argv[2]); k, m = [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "0/1").split("/")]; sys.argv = ["short.py"]
import short as s, numpy as np
from PIL import Image, ImageDraw
sys.modules["short"] = s; n = round(s.VOICE * s.FPS); on = np.where(s.needed(n))[0]; ses = s.session(1); V = []
for f in on[np.linspace(8, len(on) - 3, N).round().astype(int)][k::m]:
    rd = s.reader(max(0, f - 4) / s.FPS, "head.mp4", s.RW, s.RH); r = s.ZERO
    for i in range(5): b = rd.stdout.read(s.RW * s.RH * 3); p0, a, r = s.rvm(ses, b, r)
    rd.kill(); a = a[0, 0]; c = s.colour(p0, a * 255).astype(np.float32); ty, cx = s.measure((a * 255).astype(np.uint8)); x0, y0 = int(np.clip(cx - 320, 0, 440)), max(0, ty - 25)
    v = Image.fromarray((c * a[..., None] + np.array([219, 250, 115]) * (1 - a[..., None]))[y0:y0 + 700, x0:x0 + 640].clip(0, 255).astype(np.uint8)); ImageDraw.Draw(v).text((8, 6), f"{f / s.FPS:.1f}", fill="red"); V.append(v)
w = Image.new("RGB", (640 * len(V), 700)); [w.paste(v, (640 * i, 0)) for i, v in enumerate(V)]; w.save(O, quality=92)
