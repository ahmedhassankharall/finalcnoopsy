"""python3 layout_check.py OUT.jpg [scene numbers]   (in a video folder): every scene at its first second and near its end, with a stand-in picture of the speaker (fast, no model).
Look for: text over pictures or phones, text touching the edges or each other, empty areas, head covering text."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); O, N = sys.argv[1], [int(x) for x in sys.argv[2:]]; sys.argv = ["short.py"]
import short as s
from PIL import Image, ImageDraw
sys.modules["short"] = s; SP = os.environ.get("STANDIN", "")
if SP: m = Image.open(SP).convert("RGBA"); sp = (m, *s.measure(__import__("numpy").asarray(m.getchannel("A"))))
else: m = Image.new("RGBA", (s.RW, s.RH), (0, 0, 0, 0)); d = ImageDraw.Draw(m); d.ellipse((330, 230, 750, 800), fill=(150, 110, 90, 255)); d.rounded_rectangle((60, 780, 1020, 1440), 200, fill=(40, 44, 60, 255)); sp = (m, 230, 540)
F = s.Film(); V = []; Q = 324 if not N else 480
for i, sc in enumerate(F.sc):
    if N and i + 1 not in N: continue
    d = F.st[i + 1] - F.st[i]
    for q in (min(.55, d * .4), d - .12):
        v = s.paint(sc, sp, q, d, F.pl).convert("RGB").resize((Q, Q * 16 // 9), Image.LANCZOS); ImageDraw.Draw(v).text((6, 4), f"{i + 1} {q:.1f}s", fill="red"); V.append(v)
k = min(len(V), 14 if Q < 400 else 8); a, b = Q + 6, Q * 16 // 9 + 6; o = Image.new("RGB", (k * a, -(-len(V) // k) * b), "#777777"); [o.paste(v, (i % k * a, i // k * b)) for i, v in enumerate(V)]; o.save(O, quality=92)
