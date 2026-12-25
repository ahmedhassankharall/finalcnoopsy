"""Shared engine for the approved short style (OnePlus 16 look, lime brand colour) with a replaced studio background.
Every video is one folder with a scenes.py; run from that folder:
  python short.py cut                 raw video -> head.mp4 (kept ranges only, graded)      needs segs.json
  python short.py plate               optional, fixed camera with a busy room: learns the empty room for cleaner hair edges
  python short.py grade               measures the colours of this recording -> grade.json (matte.json: tone, clothes, flip; see grade.py)
  python short.py matte [workers [parts]]     cut the speaker out of every frame                     needs RVM_MODEL (rvm_mobilenetv3_fp32.onnx)
                                     and PERSON_MODEL (MediaPipe selfie_multiclass_256x256.tflite, pip ai-edge-litert) and FACE_MODEL (edges.py): remove the chair
  python short.py shots OUT t1 t2 ..  still pictures; t = raw time of the voice, "end" = closing sheet (works before `matte`)
  python short.py render OUT.mp4 [n..]  full video, or only parts n.. of 12 again
Folder: raw.mp4 (or a link), segs.json = [[start, end], ..] in raw seconds, a/ = pictures, scenes.py = PLATE, SCENES, SHEET (see `scene`).
The speaker is never enlarged: about 0.92x of a 1080x1920 recording, framed from the head to the chest (never the lap)."""
import json, math, os, subprocess, sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path
SK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SK / "scripts"))
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
import cards as C, grade as G
from hero import ease, fit, put, wipe, backdrop

W, H, FPS = 1080, 1920, 30
RW, RH = 1080, 1440                                    # part of the recording that is used (top rows)
LIME, INK, WHITE, SOFT = "#CAF23E", "#111111", "#FFFFFF", "#B9BDB0"
BG = {"pale": ("#FAFBF6", "#C9CEBD"), "dark": ("#050604", "#2A2F20"), "lime": ("#DDFB6E", "#BBE32F"), "black": ("#040508", "#040508")}
TAIL = 2.6
GRADE = "eq=brightness=0.02:contrast=1.06:saturation=1.05:gamma=1.10,hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.5:5:5:0"
FT, FB, GAP, HEADTOP = 965, 1866, 967, 841
MODEL = os.environ.get("RVM_MODEL", "rvm.onnx")

SEGS = [[round(a * FPS) / FPS, round(b * FPS) / FPS] for a, b in json.loads(Path("segs.json").read_text())] if Path("segs.json").exists() else [[0, 1]]
VOICE = sum(b - a for a, b in SEGS)
STARTS = [sum(b - a for a, b in SEGS[:i]) for i in range(len(SEGS))]

def T(raw):
    """raw time -> time in the finished video"""
    for (a, b), o in zip(SEGS, STARTS):
        if raw <= a: return o
        if raw < b: return o + raw - a
    return VOICE

# ---------------------------------------------------------------- pictures and text (cached)
@lru_cache(None)
def im(name, w=None, h=None, crop=None, feather=0, key=False, r=0):
    m = C.load_product(f"a/{name}") if key else Image.open(f"a/{name}").convert("RGBA")
    if crop: m = m.crop(crop)
    if w and not h: h = round(m.height * w / m.width)
    if h and not w: w = round(m.width * h / m.height)
    if w: m = m.resize((w, h), Image.LANCZOS)
    if feather:
        k = Image.new("L", m.size, 0); ImageDraw.Draw(k).rectangle((feather, feather, m.width - feather, m.height - feather), fill=255)
        m.putalpha(ImageChops.multiply(m.getchannel("A"), k.filter(ImageFilter.GaussianBlur(feather / 2.2))))
    if r: m.putalpha(ImageChops.multiply(m.getchannel("A"), mask(m.width, m.height, r)))
    return m

@lru_cache(None)
def shadow(name, **k):
    m = im(name, **dict(k)); s = Image.new("RGBA", (m.width + 200, m.height + 200), (0, 0, 0, 0))
    s.paste((0, 0, 0, 110), (100, 130), m.getchannel("A")); return s.filter(ImageFilter.GaussianBlur(32))

@lru_cache(None)
def bg(c):
    c = BG.get(c, c); return Image.new("RGBA", (W, H), c[0]) if c[0] == c[1] else backdrop(*c)
@lru_cache(None)
def big(t, size, color, face="italic", mw=0.92): return C.fancy(t, C.fit_size(t, size, face, W * mw), face, color, shadow=0)
@lru_cache(None)
def line(t, size, color, mw=0.88): return C.rich(t, fit(t, size, "bold", W * mw), color, bold="bold", light="medium")
@lru_cache(None)
def pill(t, size=56, fill=LIME, color=INK, mw=0.86):
    x = C.rich(t, fit(t, size, "bold", W * mw), color, bold="bold", light="medium")
    p = C.panel(x.width + 64, x.height + 26, 26, fill, fill, alpha=255, bw=0, shadow=70, margin=26)
    p.alpha_composite(x, ((p.width - x.width) // 2, (p.height - x.height) // 2)); return p
@lru_cache(None)
def disc(t, d=330, fill=LIME, color=INK):
    m = Image.new("RGBA", (d * 2, d * 2), (0, 0, 0, 0)); ImageDraw.Draw(m).ellipse((4, 4, d * 2 - 4, d * 2 - 4), fill=C.rgb(fill) + (255,)); m = m.resize((d, d), Image.LANCZOS)
    x = big(t, int(d * .88), color, "bold", .7 * d / W); m.alpha_composite(x, ((d - x.width) // 2, (d - x.height) // 2)); return m
@lru_cache(None)
def mark(ok=True, d=110):
    m = Image.new("RGBA", (440, 440), (0, 0, 0, 0)); q = ImageDraw.Draw(m); q.ellipse((8, 8, 432, 432), fill=C.rgb(LIME if ok else INK) + (255,), outline=C.rgb(LIME) + (255,), width=1 if ok else 22)
    if ok: q.line((120, 230, 195, 305, 325, 150), fill=C.rgb(INK) + (255,), width=46, joint="curve")
    else:
        q.line((145, 145, 295, 295), fill=C.rgb(LIME) + (255,), width=46); q.line((295, 145, 145, 295), fill=C.rgb(LIME) + (255,), width=46)
    return m.resize((d, d), Image.LANCZOS)
@lru_cache(None)
def mask(w, h, r): return C.rounded_mask(w, h, r).resize((w, h))
@lru_cache(None)
def clip(name, w, h, r=0, fit_="cover"):
    """frames of a short video clip in a/, already sized"""
    d = Path("clips") / f"{Path(name).stem}_{w}x{h}"; done = d / "ok"
    if not done.exists():
        d.mkdir(parents=True, exist_ok=True)
        vf = f"fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"a/{name}", "-vf", vf, "-q:v", "2", str(d / "%04d.jpg")], check=True); done.write_text("")
    return sorted(d.glob("*.jpg"))

# ---------------------------------------------------------------- moving parts; every part is f(canvas, seconds since scene start)
def pop(cv, img, x, y, t):
    if t <= 0: return
    p = min(1, t / .24); s = .6 + .4 * (1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2)
    if p < 1: img = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.BILINEAR)
    put(cv, img, x, y, min(1, t / .1))

class Part:
    def __init__(s, at, draw, until=None): s.at, s.draw, s.until = at, draw, until
def L(t, y, size=80, color=None, x=540, at=None, mw=.88, until=None): return Part(at, lambda cv, q, ink: put(cv, wipe(line(t, size, color or ink, mw), q / .35), x, y), until)
def B(t, y, size=200, color=None, x=540, at=None, mw=.92, face="italic", until=None): return Part(at, lambda cv, q, ink: put(cv, wipe(big(t, size, color or ink, face, mw), q / .35), x, y), until)
def P(t, y, size=64, x=540, at=None, fill=LIME, color=INK, mw=.86, until=None): return Part(at, lambda cv, q, ink: pop(cv, pill(t, size, fill, color, mw), x, y, q), until)
def D(t, x, y, d=330, at=None): return Part(at, lambda cv, q, ink: pop(cv, disc(t, d), x, y, q))
def M(ok, x, y, d=110, at=None): return Part(at, lambda cv, q, ink: pop(cv, mark(ok, d), x, y, q))
def I(name, x, y, at=None, tilt=0, rise=200, sh=True, sway=1.0, until=None, **k):
    def f(cv, q, ink):
        e = ease(q / .4); yy = y + (1 - e) * rise; a = tilt + (1 - e) * 5 * (sway > 0) + sway * math.sin(q * 1.3)
        if sh: put(cv, shadow(name, **k), x, yy, e, a)
        put(cv, im(name, **k), x, yy, e, a)
    return Part(at, f, until)
def Z(name, x, y, at=None, zoom=.05, until=None, **k):
    """picture that fades in and pushes in slowly (for scenes on black: use feather=)"""
    def f(cv, q, ink):
        m = im(name, **k); z = 1 + zoom * min(q, 5) / 4; put(cv, m.resize((int(m.width * z), int(m.height * z)), Image.BILINEAR), x, y, ease(q / .35))
    return Part(at, f, until)
def V(name, x, y, w, h, at=None, r=50, ss=0, loop=False, until=None):
    def f(cv, q, ink):
        fs = clip(name, w, h); n = int((q + ss) * FPS); n = n % len(fs) if loop else min(n, len(fs) - 1)
        m = Image.open(fs[n]).convert("RGBA")
        if r: m.putalpha(mask(w, h, r))
        put(cv, m, x, y, ease(q / .2))
    return Part(at, f, until)
def N(v, fmt, y, size=330, color=None, x=540, at=None, dur=1.1, mw=.92, v0=0, dec=0):
    def f(cv, q, ink): put(cv, big(fmt.format(f"{v0 + (v - v0) * ease(q / dur):,.{dec}f}" if v >= 10000 else f"{v0 + (v - v0) * ease(q / dur):.{dec}f}"), size, color or ink, "italic", mw), x, y, min(1, q / .15))
    return Part(at, f)
def LINES(items, name=None):
    """callouts: (raw time, [(x, y) lens .. bend .. label end]); plain lime, no outline"""
    def mk(at, pts):
        def f(cv, q, ink):
            left = ease(q / .4) * sum(math.dist(a, b) for a, b in zip(pts, pts[1:])); k2 = Image.new("L", (W * 2, H * 2), 0); dr = ImageDraw.Draw(k2)
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                g = math.dist((x0, y0), (x1, y1)); k = min(1, left / g) if g else 0
                if k <= 0: break
                x2, y2 = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k; dr.line((2 * x0, 2 * y0, 2 * x2, 2 * y2), fill=255, width=20); dr.ellipse((2 * x2 - 10, 2 * y2 - 10, 2 * x2 + 10, 2 * y2 + 10), fill=255); left -= g
            x, y = pts[0]; dr.ellipse((2 * x - 30, 2 * y - 30, 2 * x + 30, 2 * y + 30), fill=255)
            k2 = k2.resize((W, H), Image.LANCZOS); cv.paste(C.rgb(LIME) + (255,), (0, 0, cv.width, cv.height), k2.crop((0, 0, cv.width, cv.height)))
        return Part(at, f)
    return [mk(a, p) for a, p in items]
def GLOW(x, y, w, h, color=LIME, a=200, at=None):
    def f(cv, q, ink):
        e = .4 + .6 * ease(q / 1.2); g = Image.new("L", (cv.width // 8, cv.height // 8), 0)
        ImageDraw.Draw(g).ellipse(((x - w * e / 2) / 8, (y - h * e / 2) / 8, (x + w * e / 2) / 8, (y + h * e / 2) / 8), fill=a)
        cv.paste(C.rgb(color) + (255,), (0, 0), g.filter(ImageFilter.GaussianBlur(12)).resize(cv.size, Image.BICUBIC))
    return Part(at, f)
def X(fn, at=None, until=None): return Part(at, lambda cv, q, ink: fn(cv, q, ink), until)

# ---------------------------------------------------------------- studio background behind the speaker
@lru_cache(None)
def plate(kind="slats", top="#30342A", bottom="#0E100C", tube=.86, seed=3):
    """out-of-focus studio wall: wooden slats, one lime light tube, a soft lamp behind the head"""
    if kind.startswith("wood"):                         # real-looking wooden strips, see wood_wall.py; a little out of focus like a real wall behind the speaker
        import wood_wall, hashlib; f = Path(f"bg_{kind}_{hashlib.md5(Path(wood_wall.__file__).read_bytes()).hexdigest()[:6]}.png")
        if not f.exists(): Image.fromarray(wood_wall.make(kind, 1100, 1300)).filter(ImageFilter.GaussianBlur(1.7)).save(f"{f}.{os.getpid()}.png"); os.replace(f"{f}.{os.getpid()}.png", f)
        return Image.open(f).convert("RGBA")
    w, h = 1100, 1300; m = np.asarray(C.gradient(w, h, top, bottom), np.float32)
    x, y = np.meshgrid(np.arange(w), np.arange(h))
    if kind == "slats":
        p = (x % 46) / 46; m *= (.62 + .5 * np.clip(np.sin(p * np.pi), 0, 1) ** .6 * (p < .80))[..., None]
    elif kind == "panels":
        p = np.minimum(np.abs((x - 100) % 330 - 165) / 165, np.abs((y - 60) % 420 - 210) / 210 * 1.0); q = np.maximum(np.abs((x - 100) % 330 - 165) / 165, np.abs((y - 60) % 420 - 210) / 210)
        m *= (1 - .45 * np.clip((q - .95) / .05, 0, 1))[..., None]
    lamp = np.exp(-(((x - w * .5) / 520) ** 2 + ((y - 330) / 430) ** 2)); m = m + lamp[..., None] * np.array([58, 62, 50], np.float32) * (1.0 if sum(C.rgb(top)) < 330 else .8)
    if tube:
        d = np.abs(x - w * tube); on = ((y > 60) & (y < 820)); lime = np.array(C.rgb(LIME), np.float32)
        fall = np.exp(-d / 75) * np.clip(1 - np.maximum(0, np.abs(y - 440) - 380) / 260, 0, 1); m = m + fall[..., None] * lime * .40
        m = np.where(((d < 7) & on)[..., None], np.array([240, 255, 190], np.float32), m)
    vig = 1 - .35 * (((x - w / 2) / (w * .75)) ** 2 + ((y - h * .42) / (h * .9)) ** 2); m = m * np.clip(vig, .4, 1)[..., None]
    return Image.fromarray(m.clip(0, 255).astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(5)).convert("RGBA")

# ---------------------------------------------------------------- speaker layouts. sp = (cut-out RGBA 1080x1440, head top y, head centre x)
@lru_cache(None)
def frame_art(c0, c1):
    w, h, r, b = 972, FB - FT, 46, 11
    B_ = Image.new("L", ((w + 160) * 2, (h + 160) * 2), 0); q = ImageDraw.Draw(B_)
    q.rounded_rectangle((160, 160, 160 + 2 * w, 160 + 2 * h), 2 * r, fill=255); full = B_.resize((w + 160, h + 160), Image.LANCZOS)
    q.rounded_rectangle((160 + 2 * b, 160 + 2 * b, 160 + 2 * (w - b), 160 + 2 * (h - b)), 2 * (r - b), fill=0); ring = B_.resize((w + 160, h + 160), Image.LANCZOS)
    col = C.gradient(w + 160, h + 160, c0, c0).convert("RGBA"); st = Image.new("L", col.size, 0); ImageDraw.Draw(st).ellipse((w - 150, 20, w + 110, 180), fill=255)
    col.paste(C.rgb(c1) + (255,), (0, 0), st.filter(ImageFilter.GaussianBlur(40)))
    border = col.copy(); border.putalpha(ring); halo = col.copy(); halo.putalpha(full.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .45)))
    return halo, border

def scale_for(cx, z=0): return max(.92, 976 / max(600, 1080 - 2 * abs(cx - 540))) + z

def body(sp, s, w, h, top, pl):
    """w x h window: studio wall + speaker with the head top `top` px below the window top"""
    cut, ty, cx = sp; k = max(w / 1080, h / 1280); m = pl.resize((int(1100 * k), int(1300 * k)), Image.BILINEAR).crop((0, 0, w, h)) if k != 1 else pl.crop((0, 0, w, h))
    m = m.copy(); x0, y0 = cx - w / 2 / s, ty - top / s
    p = cut.transform((w, h), Image.AFFINE, (1 / s, 0, x0, 0, 1 / s, y0), Image.BICUBIC); m.alpha_composite(p); return m

def stage(cv, sp, pl, z=0.0, dark_border=False):
    s = scale_for(sp[2], z); h = FB - FT; halo, border = frame_art(*((INK, "#3A3F2C") if dark_border else (LIME, "#F1FFB8")))
    C.comp(cv, halo, 54 - 80, FT - 80); cv.paste(body(sp, s, 972, h, HEADTOP - FT, pl), (54, FT), mask(972, h, 46)); C.comp(cv, border, 54 - 80, FT - 80)
    up = FT - 700; cut, ty, cx = sp                    # the head, drawn again over the border
    m = cut.transform((972, up + 60), Image.AFFINE, (1 / s, 0, cx - 486 / s, 0, 1 / s, ty - (HEADTOP - 700) / s), Image.BICUBIC)
    f = Image.new("L", m.size, 255); ImageDraw.Draw(f).rectangle((0, up + 40, 972, up + 60), fill=0); f = f.filter(ImageFilter.BoxBlur(14))
    m.putalpha(ImageChops.multiply(m.getchannel("A"), f)); C.comp(cv, m, 54, 700)

@lru_cache(None)
def split_shadow(h):
    s = Image.new("RGBA", (972 + 120, h + 120), (0, 0, 0, 0)); s.paste((0, 0, 0, 90), (60, 70), mask(972, h, 50)); return s.filter(ImageFilter.GaussianBlur(22))
def window(cv, m, y): cv.alpha_composite(split_shadow(864), (0, 0) if y < 60 else (0, y - 60), (6, 0)) if False else C.comp(cv, split_shadow(864), 54 - 60, y - 60); cv.paste(m, (54, y), mask(972, 864, 50))
def split(cv, sp, top, pl): window(cv, top, 70); window(cv, body(sp, scale_for(sp[2]), 972, 864, 84, pl), 1000)
def circle(cv, sp, pl, x=800, y=1610, d=430):
    k = mask(d + 26, d + 26, (d + 26) // 2); cv.paste((255, 255, 255, 255), (x - d // 2 - 13, y - d // 2 - 13), k); cv.paste(body(sp, d / 860, d, d, 46, pl), (x - d // 2, y - d // 2), mask(d, d, d // 2))
def panel(c, h=864): return bg(c).resize((972, 1728)).crop((0, 200, 972, 200 + h)).copy()

# ---------------------------------------------------------------- scenes
class scene:
    """scene(raw start time, layout, background, parts, ...)
    layout: stage (speaker in the lime frame, graphics above y 800) | split (parts draw in a 972 x 864 window) | circle | full (no speaker)
    A part without `at` starts with the scene; `at` is a raw time, so graphics land on the word.
    cap = (text, raw time) between the two windows of split, or a list of them. Never start a scene with an empty graphics area (`timing_check.py`)."""
    def __init__(s, at, layout, bg_, parts, panel=None, cap=None, z=0.0, cx=800, cy=1610, ink=None):
        s.at, s.layout, s.bg, s.z, s.cx, s.cy, s.cap = at, layout, bg_, z, cx, cy, cap; s.panel = panel or bg_
        s.parts = [q for p in parts for q in (p if isinstance(p, list) else [p])]
        s.ink = ink or (WHITE if (s.panel if layout == "split" else bg_) in ("dark", "black") else INK)

def paint(sc, sp, t, d, pl):
    cv = bg(sc.bg).copy(); t0 = T(sc.at); tgt = panel(sc.panel) if sc.layout == "split" else cv
    for p in sc.parts:
        q = t - (0 if p.at is None else max(0, T(p.at) - t0))
        if q > 0 and not (p.until is not None and t >= T(p.until) - t0): p.draw(tgt, q + 1e-6, sc.ink)
    if sc.layout == "split":
        split(cv, sp, tgt, pl)
        for text, at in reversed(sc.cap if isinstance(sc.cap, list) else [sc.cap] if sc.cap else []):      # one caption, or a list: the next one replaces the one before
            if (q := t - (T(at) - t0 if at else .3)) > 0: pop(cv, pill(text, 58), W / 2, GAP, q); break
    elif sc.layout == "stage": stage(cv, sp, pl, sc.z * min(1, t / 1.5) if sc.z < 0.055 else sc.z, sc.bg == "lime")
    elif sc.layout == "circle": circle(cv, sp, pl, sc.cx, sc.cy)
    return cv

def load():
    import importlib.util
    m = importlib.util.spec_from_file_location("scenes", Path.cwd() / "scenes.py"); mod = importlib.util.module_from_spec(m); m.loader.exec_module(mod); return mod

def sheet_frames(mod):
    if not getattr(mod, "SHEET", None): return
    key, k = repr(mod.SHEET), Path("sheet/key.txt")    # drawn again as soon as SHEET in scenes.py has changed
    if not k.exists() or k.read_text() != key:
        import shutil; shutil.rmtree("sheet", ignore_errors=True); C.render_card(dict(dict(type="sheet", start=0, end=TAIL + .4, tint="#E3E8D3", dark="#1B2010", swing=.4), **mod.SHEET), W, H, FPS, "sheet"); k.write_text(key)

class Film:
    def __init__(s):
        s.m = load(); s.pl = plate(**getattr(s.m, "PLATE", {})); s.sc = s.m.SCENES; s.sheet = bool(getattr(s.m, "SHEET", None)); s.tail = TAIL if s.sheet else .5
        s.total = VOICE + s.tail; cut = lambda t: next((o for o in STARTS if 0 < t - o < 1.6 / FPS), t); s.st = [cut(T(x.at)) for x in s.sc] + [VOICE if s.sheet else s.total]; s.st[0] = 0          # a scene that starts just behind a cut starts on it (never one frame of the new take in the old scene)
    def frame(s, t, sp):
        if s.sheet and t >= VOICE - 1e-6: return Image.open(f"sheet/f_{min(int((t - VOICE) * FPS), int(TAIL * FPS)):04d}.png").convert("RGB").resize((W, H))
        i = max(k for k in range(len(s.sc)) if t >= s.st[k] - 1e-6); q = t - s.st[i]; cv = paint(s.sc[i], sp, q, s.st[i + 1] - s.st[i], s.pl)
        if i and q < .2:
            z = 1 + .06 * (1 - ease(q / .2)); w, h = W / z, H / z; return cv.convert("RGB").resize((W, H), Image.BICUBIC, box=((W - w) / 2, (H - h) / 2, (W + w) / 2, (H + h) / 2))
        return cv.convert("RGB")

# ---------------------------------------------------------------- reading the speaker
def measure(a):
    """alpha (numpy 1440 x 1080) -> head top y, head centre x"""
    rows = (a[:, 150:930] > 128).sum(1); ys = np.nonzero(rows > 40)[0]
    if not len(ys): return 200, 540
    y = int(ys[0]); c = (a[y + 60:y + 420] > 128).sum(0).astype(float); return y, float((c * np.arange(a.shape[1])).sum() / max(1, c.sum()))
@lru_cache(None)
def lift():
    """LIFT in scenes.py: brighten a dark recording (1.0 = off)"""
    g = 1.0 if toned() else getattr(load(), "LIFT", 1.0); return [round(255 * (i / 255) ** (1 / g)) for i in range(256)] * 3
def tidy(a): return a if toned() else a.point(lambda q: 0 if q < 14 else min(255, int((q - 14) * 1.12)))

def reader(t, src, w, h, pf="rgb24", vf=()):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, t - .001):.4f}", "-i", src, *vf, "-f", "rawvideo", "-pix_fmt", pf, "-"], stdout=subprocess.PIPE)

class Speaker:
    def __init__(s, t):
        t = min(t, VOICE - .1); s.n = round(t * FPS); s.f, s.a = reader(t, "matte_fg.mp4", RW, RH), reader(t, "matte_a.mp4", RW, RH, "gray"); s.last = None; s.pos = json.loads(Path("pos.json").read_text())
    def next(s):
        f, a = s.f.stdout.read(RW * RH * 3), s.a.stdout.read(RW * RH)
        if len(f) == RW * RH * 3 and len(a) == RW * RH:
            m = Image.frombytes("RGB", (RW, RH), f).point(lift()); m.putalpha(tidy(Image.frombytes("L", (RW, RH), a)))
            i = max(k for k, o in enumerate(STARTS) if s.n / FPS >= o - 1e-6); s.last = (m, *s.pos[i]); s.n += 1
        return s.last
    def close(s): s.f.kill(); s.a.kill()

def session(threads=1):
    import onnxruntime as ort
    o = ort.SessionOptions(); o.intra_op_num_threads = threads; return ort.InferenceSession(MODEL, o, providers=["CPUExecutionProvider"])
def conf(k, d): return json.loads(Path("matte.json").read_text()).get(k, d) if Path("matte.json").exists() else d
def ds(): return float(conf("ds", .4))                 # matte.json: ds = detail of the cut-out (.6 for busy rooms), rows = how far down the empty room is used

@lru_cache(None)
def toned(): return conf("tone", None) is not None        # new way: neutral cut, colour per video after the cut-out (old folders: GRADE + LIFT)
def look(): return ("hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.4:5:5:0" if toned() else GRADE) + (",hflip" if conf("flip", 0) else "")
@lru_cache(1)
def tone_of(): return json.loads(Path("grade.json").read_text()) if toned() else None
def colour(f, a):
    """model output -> graded RGB picture of the speaker (only pixels with alpha)"""
    x = f[0].transpose(1, 2, 0); q = tone_of()
    if q is not None: x = x.copy(); k = a > 2; x[k] = G.apply(np.clip(x, 0, 1), q, *_PR, k=k)
    return (x * 255).round().astype(np.uint8)
def grade():
    from ai_edge_litert.interpreter import Interpreter
    pm = Interpreter(os.environ["PERSON_MODEL"], num_threads=2); pm.allocate_tensors(); i, o = pm.get_input_details()[0]["index"], pm.get_output_details()[0]["index"]; ses = session(4); X, Y = [], []
    for t in np.linspace(.5, VOICE - .5, 8):
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", "head.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        a = rvm(ses, b, ZERO, False)[1][0, 0]; y0 = int(min(max(0, measure((a * 255).astype(np.uint8))[0] - 100), RH - 1080)); im_ = Image.frombytes("RGB", (RW, RH), b).crop((0, y0, 1080, y0 + 1080))
        pm.set_tensor(i, (np.asarray(im_.resize((256, 256), Image.BILINEAR), np.float32) / 255)[None]); pm.invoke(); c = np.asarray(Image.fromarray(pm.get_tensor(o)[0].argmax(-1).astype(np.uint8)).resize((1080, 1080), 0)).copy(); c[a[y0:y0 + 1080] < .9] = 0
        X.append(np.asarray(im_, np.float32)[::2, ::2].reshape(-1, 3) / 255); Y.append(c[::2, ::2].reshape(-1))
    q = G.params(np.concatenate(X), np.concatenate(Y), own_skin=conf("tone", 1) > 0, clothes=conf("clothes", "base"), tone=conf("tone", 1) or 1); Path("grade.json").write_text(json.dumps(q)); print({k: v for k, v in q.items() if k != "skin"})

def clean():
    """empty room (made by `plate`), or None"""
    if not Path("bgplate.npz").exists(): return None
    z = np.load("bgplate.npz"); return Image.fromarray(z["bg"]).filter(ImageFilter.GaussianBlur(1.5)), z["ok"]

def tidy_edge(b, p):
    """remove bits of the old room that the model kept: in the head rows, pixels equal to the empty room are not the speaker"""
    c = clean()
    if c is None: return p
    h = c[1].shape[0]; f = Image.fromarray(np.frombuffer(b, np.uint8).reshape(RH, RW, 3)[:h]).filter(ImageFilter.GaussianBlur(1.5))
    d = np.abs(np.asarray(f, np.int16) - np.asarray(c[0], np.int16)).max(2); k = np.where(c[1], np.clip((d - 12) / 16, 0, 1), 1).astype(np.float32)
    k = np.asarray(Image.fromarray((k * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1)), np.float32) / 255
    p = p.copy(); p[0, 0, :h] *= k; return p

_PM = None; _PR = (None, 0)
@lru_cache(1)
def empty_room():
    if not Path("bgplate.npz").exists(): return None
    z = np.load("bgplate.npz"); return z["bg"].astype(np.float32) / 255, z["ok"]
@lru_cache(1)
def face_model():
    import onnxruntime as ort; o = ort.SessionOptions(); o.intra_op_num_threads = 1; return ort.InferenceSession(os.environ["FACE_MODEL"], o, providers=["CPUExecutionProvider"])
def clean_edges(b, p, keep=None):
    """new way: colours and edges from the recorded frame itself (edges.py); needs PERSON_MODEL and FACE_MODEL. keep = file with what the models found in this frame: new edge code then runs without the models"""
    global _PR
    import edges as E, pickle, zlib; x = np.frombuffer(b, np.uint8).reshape(RH, RW, 3).astype(np.float32) / 255; raw = None
    if p is None: a, pr, y0, raw, ty, cx = pickle.loads(zlib.decompress(keep.read_bytes())); a, pr = a.astype(np.float32) / 255, pr.astype(np.float32) / 255; _PR = (pr, y0)          # the colour correction (`colour`) needs skin and clothes of THIS frame
    else: person(b, p); a = p[0, 0]; ty, cx = measure((a * 255).astype(np.uint8)); pr, y0 = _PR
    face, raw = E.parse(face_model, x, ty, cx, raw=raw)
    if p is not None and keep is not None: q = keep.with_suffix(f".{os.getpid()}"); q.write_bytes(zlib.compress(pickle.dumps(((a * 255).round().astype(np.uint8), (pr * 255).round().astype(np.uint8), y0, raw, ty, cx)), 1)); os.replace(q, keep)
    y, a = E.refine(x, a, pr, y0, ty, face, empty_room(), key=conf("key", 1)); return y.transpose(2, 0, 1)[None], a[None, None]
def person(b, p):
    """remove the chair and other things behind the neck: below the ears only hair, skin and clothes stay (PERSON_MODEL, optional)"""
    global _PM, _PR
    path = os.environ.get("PERSON_MODEL", "")
    if not path: return p
    if _PM is None:
        from ai_edge_litert.interpreter import Interpreter
        _PM = Interpreter(path, num_threads=1); _PM.allocate_tensors()
    a = p[0, 0]; ty = measure((a * 255).astype(np.uint8))[0]; y0 = int(min(max(0, ty - 100), RH - 1080)); i, o = _PM.get_input_details()[0]["index"], _PM.get_output_details()[0]["index"]
    im_ = Image.frombytes("RGB", (RW, RH), b).crop((0, y0, 1080, y0 + 1080)).resize((256, 256), Image.BILINEAR)
    _PM.set_tensor(i, (np.asarray(im_, np.float32) / 255)[None]); _PM.invoke(); y = _PM.get_tensor(o)[0]; y = np.exp(y - y.max(-1, keepdims=True)); y /= y.sum(-1, keepdims=True); fg = 1 - y[..., 0]; _PR = (y, y0)
    low = np.clip((np.arange(256) * 1080 / 256 + y0 - ty - 400) / 60, 0, 1)[:, None]; fg = fg - low * y[..., 1] - np.clip((np.arange(256) * 1080 / 256 + y0 - ty - 150) / 40, 0, 1)[:, None] * y[..., 5]      # "hair" below the ears is the dark chair
    rows = np.arange(256) * 1080 / 256 + y0 - ty; f3 = (y[..., 3] > .5) & (rows > 290)[:, None] & (rows < 520)[:, None]; col = np.where(f3.any(0))[0]
    if len(col) > 12: out = np.clip(np.maximum(col[0] - np.arange(256), np.arange(256) - col[-1]) - .5, 0, 1); fg = fg - out[None] * np.clip((rows - 270) / 40, 0, 1)[:, None] * y[..., 1]   # and beside the ears
    g = np.asarray(Image.fromarray((fg * 255).clip(0, 255).astype(np.uint8)).resize((1080, 1080), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2)), np.float32) / 255; g = np.clip((g - .18) / .35, 0, 1)
    w = np.clip((np.arange(1080) + y0 - ty - 190) / 70, 0, 1)[:, None]          # the fine hair on top keeps the first model's edge
    p = p.copy(); p[0, 0, y0:y0 + 1080] = a[y0:y0 + 1080] * (1 - w + w * g); return p

def room():
    """`plate`: median picture of the room without the speaker (fixed camera only)"""
    ses = session(4); rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "head.mp4", "-vf", "fps=1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); F, A = [], []
    while len(b := rd.stdout.read(RW * RH * 3)) == RW * RH * 3 and len(F) < 60:
        p = rvm(ses, b, ZERO, False)[1]; A.append(np.asarray(Image.fromarray((p[0, 0] * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)))[:conf("rows", 720)] > 4); F.append(np.frombuffer(b, np.uint8).reshape(RH, RW, 3)[:conf("rows", 720)])
    rd.kill(); A = np.stack(A); m = np.ma.median(np.ma.masked_array(np.stack(F), np.repeat(A[..., None], 3, -1)), axis=0)
    np.savez_compressed("bgplate.npz", bg=m.filled(0).astype(np.uint8), ok=(~A).sum(0) >= 3)

def rvm(ses, b, r, fix=True, keep=None):
    src = (np.frombuffer(b, np.uint8).reshape(RH, RW, 3).transpose(2, 0, 1)[None] / 255).astype(np.float32)
    f, p, *r = ses.run(None, dict(src=src, r1i=r[0], r2i=r[1], r3i=r[2], r4i=r[3], downsample_ratio=np.array([ds()], np.float32)))
    return (*clean_edges(b, p, keep), r) if fix and toned() else (f, (person(b, tidy_edge(b, p)) if fix else p), r)
ZERO = [np.zeros((1, 1, 1, 1), np.float32)] * 4

def quick(t):
    """speaker at time t without the full matte (stills only)"""
    t = min(t, VOICE - .1)
    if Path("matte_a.mp4").exists(): s = Speaker(t); v = s.next(); s.close(); return v
    global _S
    if "_S" not in globals(): _S = session()
    i = max(k for k, o in enumerate(STARTS) if t >= o - 1e-6); t0 = max(STARTS[i], t - .5); rd = reader(t0, "head.mp4", RW, RH); r = ZERO; n = max(1, round((t - t0) * FPS))
    for _ in range(n + 1):
        b = rd.stdout.read(RW * RH * 3)
        if len(b) < RW * RH * 3: break
        f, p, r = rvm(_S, b, r)
    rd.kill(); a = (p[0, 0] * 255).round().astype(np.uint8); m = Image.fromarray(colour(f, a), "RGB").point(lift()); m.putalpha(tidy(Image.fromarray(a, "L"))); return (m, *measure(a))

def needed(n):
    """frames in which the speaker is on screen: scenes with layout "full" show no speaker, nothing to cut out there"""
    F = Film(); o = np.zeros(n + 40, bool)
    for i, sc in enumerate(F.sc):
        if sc.layout != "full": o[max(0, int(F.st[i] * FPS + 1e-6) - 2):int(F.st[i + 1] * FPS - 1e-6) + 3] = True          # two spare frames on both sides
    return o[:n]

def mjob(x):
    k, f0, f1, need = x; ses = session(); warm = min(10, f0); st = os.stat("head.mp4"); cd = Path("cut_cache") / f"{st.st_size}_{ds()}"; cd.mkdir(parents=True, exist_ok=True); run = [i for i in range(f0 - warm, f1) if need[i:i + 11].any()]
    old = toned() and all((cd / f"{i:05d}").exists() for i in run)          # all found before: only the edges are calculated again (about a third of the time). The folder cut_cache can be deleted any time
    rd = reader((f0 - warm) / FPS, "head.mp4", RW, RH); r = ZERO; ms = []
    enc = lambda p, pf: subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", pf, "-s", f"{RW}x{RH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-g", "15", "-threads", "1", "-pix_fmt", "yuv444p", p], stdin=subprocess.PIPE)
    A, F = enc(f"mt_a{k:02d}.mp4", "gray"), enc(f"mt_f{k:02d}.mp4", "rgb24")
    for i in range(f0 - warm, f1):
        b = rd.stdout.read(RW * RH * 3)
        if len(b) < RW * RH * 3: break
        if not need[i:i + 11].any():                    # no speaker for a while: empty picture, the model starts fresh later
            r = ZERO
            if i >= f0: A.stdin.write(bytes(RW * RH)); F.stdin.write(bytes(RW * RH * 3)); ms.append(None)
            continue
        if old: f, p = clean_edges(b, None, cd / f"{i:05d}")
        else: f, p, r = rvm(ses, b, r, keep=cd / f"{i:05d}" if toned() else None)
        if i >= f0 and not need[i]: A.stdin.write(bytes(RW * RH)); F.stdin.write(bytes(RW * RH * 3)); ms.append(None)
        elif i >= f0:
            a = (p[0, 0] * 255).round().astype(np.uint8); A.stdin.write(a.tobytes()); F.stdin.write(colour(f, a).tobytes()); ms.append(measure(a))
    rd.kill()
    for p in (A, F): p.stdin.close(); assert p.wait() == 0
    assert len(ms) == f1 - f0, (k, len(ms), f1 - f0); Path(f"mt_m{k:02d}.json").write_text(json.dumps(ms)); return k

def mrun(jobs, k):
    """parts that are finished (mt_mNN.json) are not done again; a worker that dies (memory) is noticed and its part is repeated"""
    from concurrent.futures import ProcessPoolExecutor, as_completed
    for go in range(4):
        left = [j for j in jobs if not Path(f"mt_m{j[0]:02d}.json").exists()]
        if not left: return
        if go: print("again, parts", [j[0] for j in left], flush=True)
        try:
            with ProcessPoolExecutor(max(1, k - go)) as p: [f.result() for f in as_completed([p.submit(mjob, j) for j in left])]
        except Exception as e: print("worker stopped:", type(e).__name__, flush=True)
    raise SystemExit("matte: parts missing")

def matte(k=4, only=()):
    n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", "head.mp4"], capture_output=True, text=True).stdout.strip().strip(","))
    c = 8; b = [n * i // c for i in range(c + 1)]; need = needed(n)
    if only:                                           # do some of the 8 parts again, keep the others
        for i in set(range(c)) - set(only):
            for t, f in (("a", "matte_a.mp4"), ("f", "matte_fg.mp4")): subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-vf", f"trim=start_frame={b[i]}:end_frame={b[i + 1]},setpts=PTS-STARTPTS", "-c:v", "libx264", "-crf", "9", "-preset", "veryfast", "-g", "15", "-pix_fmt", "yuv444p", f"mt_{t}{i:02d}.mp4"], check=True)
        mrun([(i, b[i], b[i + 1], need) for i in only], k)
    else: mrun([(i, b[i], b[i + 1], need) for i in range(c)], k); ms = sum([json.loads(Path(f"mt_m{i:02d}.json").read_text()) for i in range(c)], [])
    for t, o in (("a", "matte_a.mp4"), ("f", "matte_fg.mp4")):
        Path("mt.txt").write_text("".join(f"file 'mt_{t}{i:02d}.mp4'\n" for i in range(c))); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "mt.txt", "-c", "copy", o], check=True)
        for i in range(c): os.remove(f"mt_{t}{i:02d}.mp4")
    for q in Path(".").glob("mt_m*.json"): q.unlink()
    if only: return print("parts", *only)
    pos = []
    for o, (a, e) in zip(STARTS, SEGS):               # one framing per kept range: no drifting, small natural movement stays
        z = [m for m in ms[round(o * FPS):max(round(o * FPS) + 1, round((o + e - a) * FPS))] if m]; pos.append([float(np.median([m[0] for m in z])), float(np.median([m[1] for m in z]))] if z else None)
    ok = [q for q in pos if q]; pos = [q or ok[0] for q in pos]; Path("matte_need.json").write_text(json.dumps([int(q) for q in need]))
    Path("pos.json").write_text(json.dumps(pos)); print(n, "frames")

def cutjob(x):
    i, (a, b) = x                                      # one kept range at a time (one big filter graph runs out of memory)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{max(0, a - .01):.4f}", "-i", "raw.mp4", "-an", "-vf", f"fps={FPS},crop={RW}:{RH}:0:0,{look()}", "-frames:v", str(round((b - a) * FPS)),
                    "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", "-g", "15", "-threads", "2", "-pix_fmt", "yuv420p", f"cut_{i:02d}.mp4"], check=True)

def cut():
    import wave
    with Pool(2) as p: p.map(cutjob, list(enumerate(SEGS)), chunksize=1)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "raw.mp4", "-vn", "-ac", "1", "-ar", "48000", "full.wav"], check=True)
    r = wave.open("full.wav"); x = np.frombuffer(r.readframes(r.getnframes()), np.int16).astype(np.float32); o = []
    for a, b in SEGS:
        y = x[round(a * 48000):round(b * 48000)].copy(); n = 600; y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); o.append(y)
    w = wave.open("voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(np.concatenate(o).astype(np.int16).tobytes()); w.close(); os.remove("full.wav")
    Path("cut.txt").write_text("".join(f"file 'cut_{i:02d}.mp4'\n" for i in range(len(SEGS))))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "cut.txt", "-i", "voice.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "head.mp4"], check=True)
    for i in range(len(SEGS)): os.remove(f"cut_{i:02d}.mp4")

def shot(x): t, p = x; F = Film(); F.frame(t, quick(t)).save(p, quality=92)
def chunk(x):
    n, f0, f1 = x; F = Film(); rd = Speaker(min(f0 / FPS, VOICE - .1)); out = f"part_{n:02d}.mp4"
    wr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(f0, f1): wr.stdin.write(F.frame(f / FPS, rd.next()).tobytes())
    rd.close(); wr.stdin.close(); assert wr.wait() == 0

def render(out, only):
    F = Film(); sheet_frames(F.m)
    if Path("matte_need.json").exists():
        have = np.array(json.loads(Path("matte_need.json").read_text()), bool); lack = np.where(needed(len(have)) & ~have)[0]; assert not len(lack), f"scenes changed: the speaker is not cut out in frames {lack[0]}-{lack[-1]}, run matte again"
    n = int(F.total * FPS); k = 12; b = [n * i // k for i in range(k + 1)]
    for sc in F.sc:                                    # unpack clips once, before the workers start
        for p in sc.parts:
            if p.draw.__qualname__.startswith("V."): p.draw(Image.new("RGBA", (W, H)), .01, INK)
    with Pool(4) as p: p.map(chunk, [(i, b[i], b[i + 1]) for i in (only or range(k))], chunksize=1)
    Path("parts.txt").write_text("".join(f"file 'part_{i:02d}.mp4'\n" for i in range(k))); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "parts.txt", "-c", "copy", "silent.mp4"], check=True)
    subprocess.run([sys.executable, str(SK / "scripts/make_music.py"), "bed.wav", str(int(F.total) + 2)], check=True)
    ws = SK / "sfx/whoosh.wav"
    if not ws.exists(): import edit; ws.parent.mkdir(exist_ok=True); edit.make_sfx(ws.parent)
    cuts = F.st[1:] if F.sheet else F.st[1:-1]; m = len(cuts); fx = "".join(f"[w{i}]adelay={max(0, int(x * 1000) - 30)}:all=1[x{i}];" for i, x in enumerate(cuts))
    fc = (f"[1:a]aresample=48000,afftdn=nr=8:nf=-45,highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=2,apad=whole_dur={F.total:.2f},aformat=channel_layouts=stereo,asplit=2[v][k];"
          f"[3:a]aresample=48000,volume=-20dB,aformat=channel_layouts=stereo,asplit={m}" + "".join(f"[w{i}]" for i in range(m)) + ";" + fx +
          f"[2:a]atrim=0:{F.total:.2f},volume=-20dB,afade=t=out:st={F.total - 1:.2f}:d=1[b];[b][k]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350[bd];"
          "[v][bd]" + "".join(f"[x{i}]" for i in range(m)) + f"amix=inputs={m + 2}:normalize=0:duration=first,loudnorm=I=-14:TP=-1:LRA=7,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "silent.mp4", "-i", "voice.wav", "-i", "bed.wav", "-i", str(ws), "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{F.total:.2f}", "-movflags", "+faststart", out], check=True)

if __name__ == "__main__":
    sys.modules["short"] = sys.modules["__main__"]; c = sys.argv[1]
    if c == "cut": cut()
    elif c == "plate": room()
    elif c == "grade": grade()
    elif c == "matte": matte(int(sys.argv[2]) if len(sys.argv) > 2 else 4, [int(x) for x in sys.argv[3:]])
    elif c == "shots":
        F = Film(); sheet_frames(F.m); o = Path(sys.argv[2]); o.mkdir(exist_ok=True)
        for sc in F.sc:
            for p in sc.parts:
                if p.draw.__qualname__.startswith("V."): p.draw(Image.new("RGBA", (W, H)), .01, INK)
        with Pool(4) as p: p.map(shot, [((F.total - .4 if x == "end" else T(float(x))), o / f"{i:02d}.jpg") for i, x in enumerate(sys.argv[3:], 1)], chunksize=1)
    elif c == "render": render(sys.argv[2], [int(x) for x in sys.argv[3:]])
