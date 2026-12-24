"""Blur personal details in a screenshot or photo (user, 24 December 2026: e-mail or any detail of a person must be blurred).
python3 blur_details.py PICTURE x0,y0,x1,y1 [x0,y0,x1,y1 ..]   boxes in pixels of the picture file; the file is changed, the original is kept as PICTURE.orig (outside of a/, never in the repo)
The text is averaged away first (blocks) and then blurred, so it cannot be read back; the border of the box fades, so it looks clean."""
import sys, os, shutil
from PIL import Image, ImageDraw, ImageFilter
def blur(m, boxes):
    m = m.copy(); al = m.getchannel("A") if m.mode == "RGBA" else None; r = m.convert("RGB")
    for b in boxes:
        x0, y0, x1, y1 = b; h = y1 - y0; k = max(6, h // 2); p = max(4, h // 5); q = r.crop((x0 - p, y0 - p, x1 + p, y1 + p)); w, z = q.size
        s = q.resize((max(1, w // k), max(1, z // k)), Image.BOX).resize((w, z), Image.BICUBIC).filter(ImageFilter.GaussianBlur(k * .55)); a = Image.new("L", (w, z), 0); ImageDraw.Draw(a).rounded_rectangle((p // 2, p // 2, w - p // 2, z - p // 2), h // 3, fill=255); r.paste(s, (x0 - p, y0 - p), a.filter(ImageFilter.GaussianBlur(p / 3)))
    if al: r = r.convert("RGBA"); r.putalpha(al)
    return r
if __name__ == "__main__":
    f = sys.argv[1]; d = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(f))), "originals"); os.makedirs(d, exist_ok=True); o = os.path.join(d, os.path.basename(f))
    if not os.path.exists(o): shutil.copy(f, o)
    m = blur(Image.open(o), [tuple(int(v) for v in b.split(",")) for b in sys.argv[2:]]); m.save(f, **({"quality": 95} if f.lower().endswith(("jpg", "jpeg")) else {})); print("blurred", len(sys.argv) - 2, "place(s) in", f)
