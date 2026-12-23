"""Product-only motion shots made from one phone photo: no camera footage, so no hand or person can appear.

    py hero.py scenes.json out_folder [--join out.mp4]

scenes.json is a list; each scene becomes out_folder/NN_mode.mp4 (1080x1920, 30 fps, silent), used as normal
b-roll ("layout": "full"). --join also writes all scenes one after the other. Image paths are relative to scenes.json.

Common fields: mode, image, dur (s), bg [top, bottom] hex, ink (text colour), crop [l,t,r,b] px in the photo,
               radius (corner radius in photo px, only with crop), height (phone height, 0-1 of the frame), tilt (deg), y (centre).
Modes and their text fields (*asterisks* = bold part):
  behind   title (list of lines): huge letters behind the phone          (moto g max / tablet references)
  display  above, below (lists): text lying along the tilted phone       ("This phone in 2026" reference)
  battery  value (int), unit, label, fill (hex), fill_top (0-1, stop below the camera): number counts up while the phone fills  (Samsung reference)
  camera   labels [{text, sub, x, y, to:[x,y], via:[[x,y]]}]: line from the centre of the lens (0-1 of the
           photo, after crop) to its label; via = bend points that take the line around another lens
  around   title, labels (up to 8): short labels placed around the phone ("Connectivity" shot)
"""
import argparse
import json
import math
import subprocess
from multiprocessing import Pool
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

import cards as C

W, H, FPS = 1080, 1920, 30


def ease(p):
    p = max(0.0, min(1.0, p))
    return 1 - (1 - p) ** 3


def backdrop(top, bottom):
    img = C.gradient(W, H, top, bottom).convert("RGBA")
    light = Image.new("L", (W // 8, H // 8), 0)
    ImageDraw.Draw(light).ellipse((W // 40, H // 30, W // 9, H // 11), fill=120)
    img.paste((255, 255, 255, 255), (0, 0), light.filter(ImageFilter.GaussianBlur(24)).resize((W, H), Image.BICUBIC))
    return img


def phone(s):
    im = C.load_product(s["image"])
    if s.get("crop"):
        im = Image.open(s["image"]).convert("RGBA").crop(s["crop"])
        m = C.rounded_mask(im.width, im.height, s.get("radius", 60)).resize(im.size)
        im.putalpha(ImageChops.darker(m, im.getchannel("A")))
    h = int(H * s.get("height", 0.56))
    w = int(im.width * h / im.height)
    if w > W * 0.88:
        w, h = int(W * 0.88), int(im.height * W * 0.88 / im.width)
    return im.resize((w, h), Image.LANCZOS)


def fit(text, size, face, max_w):
    return C.fit_size(text.replace("*", ""), size, face, max_w)


def put(canvas, img, cx, cy, alpha=1.0, tilt=0):
    if alpha <= 0:
        return
    if tilt:
        img = img.rotate(tilt, Image.BICUBIC, expand=True)
    C.comp(canvas, C.with_alpha(img, alpha), cx - img.width / 2, cy - img.height / 2)


def wipe(img, p):
    """Reveal left to right without changing the size, so centred and tilted text does not move."""
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    w = int(img.width * ease(p))
    if w > 0:
        out.paste(img.crop((0, 0, w, img.height)), (0, 0))
    return out


def prepare(s):
    s["_bg"] = backdrop(*s["bg"])
    ph = s["_ph"] = phone(s)
    s["_sh"] = Image.new("RGBA", (ph.width + 240, ph.height + 240), (0, 0, 0, 0))
    s["_sh"].paste((0, 0, 0, 130), (120, 150), ph.getchannel("A"))
    s["_sh"] = s["_sh"].filter(ImageFilter.GaussianBlur(38))
    ink, m = s.get("ink", "#FFFFFF"), s["mode"]
    line = lambda t, size, mw=0.88: C.rich(t, fit(t, size, "bold", W * mw), ink, bold="bold", light="medium")
    if m == "behind":
        s["_t"] = [C.fancy(t, fit(t, 420, "italic", W * 0.94), "italic", ink, shadow=0) for t in s["title"]]
    elif m == "display":
        s["_a"] = [line(t, 92, 0.8) for t in s["above"]]
        s["_b"] = [line(t, 80, 0.8) for t in s["below"]]
    elif m == "battery":
        s["_label"] = C.rich(s.get("label", "Battery"), 76, ink, bold="medium")
    elif m == "camera":
        s["_l"] = [(C.rich(l["text"], 84, ink, bold="bold", light="medium"),
                    C.rich(l.get("sub", ""), 52, ink, bold="medium")) for l in s["labels"]]
    elif m == "around":
        s["_title"] = line(s["title"], 100)
        side = (W - ph.width) / 2 - 70
        size = min(fit(t, 58, "bold", side) for t in s["labels"])            # one size for all labels
        s["_l"] = [C.rich(t, size, ink, bold="bold", light="medium") for t in s["labels"]]


def frame(s, t):
    m, d, ph = s["mode"], s["dur"], s["_ph"]
    cv = s["_bg"].copy()
    enter = ease(t / 0.4)
    px, py = W / 2, H * s.get("y", 0.56) + (1 - enter) * 260
    tilt = s.get("tilt", 0) + (1 - enter) * 6 + 1.2 * math.sin(t * 1.3)
    if m == "behind":
        y = H * s.get("title_y", 0.17)
        for i, im in enumerate(s["_t"]):
            put(cv, wipe(im, (t - 0.1 - 0.15 * i) / 0.45), W / 2, y)
            y += im.height * 0.72
    put(cv, s["_sh"], px, py, enter, tilt)
    body = ph
    if m == "battery":
        p = ease((t - 0.35) / (d - 1.0))
        body, mask = ph.copy(), Image.new("L", ph.size, 0)
        top = ph.height * (1 - (1 - s.get('fill_top', 0.27)) * p)        # stops below the camera
        pts = [(x, top + 13 * math.sin(x / 62 + t * 5) * (1 if 0 < p < 1 else .6)) for x in range(0, ph.width + 9, 8)]
        ImageDraw.Draw(mask).polygon(pts + [(ph.width, ph.height), (0, ph.height)], fill=185)
        tint = Image.new("RGBA", ph.size, C.rgb(s.get("fill", "#19C8BE")) + (255,))
        tint = ImageChops.overlay(tint.convert("RGB"), ph.convert("RGB")).convert("RGBA")
        body.paste(tint, (0, 0), mask)
        body.putalpha(ph.getchannel("A"))
        num = C.rich(f"*{int(round(s['value'] * p))}{s.get('unit', 'mAh')}*", 150, s.get("ink", "#FFFFFF"), bold="bold")
        put(cv, num, W / 2, H * 0.135, min(1, t / 0.2))
        put(cv, s["_label"], W / 2, H * 0.135 + 112, min(1, max(0, t - 0.2) / 0.2))
    put(cv, body, px, py, enter, tilt)
    if m == "display":
        a = math.radians(tilt)
        ux, uy = math.sin(a), math.cos(a)                    # the phone's own "down" direction on screen
        gap = ph.height / 2 + 34
        off = gap + sum(i.height * 0.86 for i in s["_a"])
        for i, im in enumerate(s["_a"]):
            o = off - im.height * 0.43
            put(cv, wipe(im, (t - 0.35 - 0.2 * i) / 0.4), px - ux * o, py - uy * o, 1, tilt)
            off -= im.height * 0.86
        off = gap
        for i, im in enumerate(s["_b"]):
            o = off + im.height * 0.43
            put(cv, wipe(im, (t - 0.9 - 0.2 * i) / 0.4), px + ux * o, py + uy * o, 1, tilt)
            off += im.height * 0.86
    elif m == "camera":
        a = math.radians(tilt)
        dr = ImageDraw.Draw(cv)
        for i, (l, (big, small)) in enumerate(zip(s["labels"], s["_l"])):
            q = ease((t - 0.45 - 0.35 * i) / 0.4)
            if q <= 0:
                continue
            pts = []
            for u, v in [l["to"]] + l.get("via", []):
                ex, ey = (u - .5) * ph.width, (v - .5) * ph.height
                pts.append((px + ex * math.cos(a) + ey * math.sin(a), py - ex * math.sin(a) + ey * math.cos(a)))
            lx, ly = l["x"] * W, l["y"] * H
            sy = ly + big.height * 0.55 + (small.height * 1.05 if l.get("sub") else 0)
            pts += [(pts[-1][0], sy), (lx, sy)]
            ink = C.rgb(s.get("line", "#CAF23E")) + (255,)              # callout line: brand lime, no outline
            left = q * sum(math.dist(m, n) for m, n in zip(pts, pts[1:]))      # the line grows from the lens to the label
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                seg = math.dist((x0, y0), (x1, y1))
                k = min(1, left / seg) if seg else 0
                if k <= 0:
                    break
                dr.line((x0, y0, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k), fill=ink, width=5)
                left -= seg
            tx, ty = pts[0]
            dr.ellipse((tx - 13, ty - 13, tx + 13, ty + 13), fill=ink)
            put(cv, wipe(big, (t - 0.65 - 0.35 * i) / 0.4), lx, ly)
            put(cv, wipe(small, (t - 0.8 - 0.35 * i) / 0.4), lx, ly + big.height * 0.8)
    elif m == "around":
        put(cv, wipe(s["_title"], (t - 0.2) / 0.4), W / 2, H * 0.12)
        n = math.ceil(len(s["_l"]) / 2)
        for i, im in enumerate(s["_l"]):
            row, left = i // 2, i % 2 == 0
            q = (t - 0.4 - 0.11 * i) / 0.25
            if q <= 0:
                continue
            x = (W - ph.width) / 4 if left else W - (W - ph.width) / 4
            y = py - ph.height * 0.40 + row * ph.height * 0.80 / max(1, n - 1)
            put(cv, im, x, y + (1 - ease(q)) * 30, min(1, q), 9 if left else -9)
    z = 1 + 0.045 * t / d                                    # slow push-in on the whole shot
    bw, bh = W / z, H / z
    return cv.convert("RGB").resize((W, H), Image.BICUBIC, box=((W - bw) / 2, (H - bh) / 2, (W + bw) / 2, (H + bh) / 2))


def make(job):
    s, out = job
    prepare(s)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", str(out)],
                         stdin=subprocess.PIPE)
    for f in range(int(s["dur"] * FPS)):
        p.stdin.write(frame(s, f / FPS).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError(f"ffmpeg failed for {out}")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("scenes")
    ap.add_argument("out")
    ap.add_argument("--join")
    a = ap.parse_args()
    src, out = Path(a.scenes).resolve(), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    scenes = json.loads(src.read_text(encoding="utf-8"))
    for s in scenes:
        s["image"] = str((src.parent / s["image"]).resolve())
        s.setdefault("dur", 2.6)
    with Pool() as pool:
        files = pool.map(make, [(s, out / f"{i:02d}_{s['mode']}.mp4") for i, s in enumerate(scenes, 1)], chunksize=1)
    if a.join:
        lst = out / "join.txt"
        lst.write_text("".join(f"file '{f.resolve().as_posix()}'\n" for f in files))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", a.join], check=True)
    print("\n".join(str(f) for f in files))
