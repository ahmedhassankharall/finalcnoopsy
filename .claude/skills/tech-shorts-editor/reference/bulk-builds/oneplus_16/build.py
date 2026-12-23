"""OnePlus 16 short. Landscape talking head in a vertical video WITHOUT a tight crop: the speaker is always shown at
the full height of the raw frame (stage 1.09x, split 0.8x, circle), graphics fill the rest.
  python build.py head                 cut + grade raw.mp4 -> head.mp4 (30 fps, pauses removed)
  python scripts/matte.py head.mp4 rvm.onnx 456 0 1200 720 420      head cut-out for `stage`
  python build.py shots OUT t1 t2 ...  single frames (t = raw time of the voice)
  python build.py render OUT.mp4 [n..] full video, or only parts n.. of 12 again
Work folder (cwd): raw.mp4, segs.json (kept ranges), a/ (images from the maker's launch page)."""
import json, math, subprocess, sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path
SK = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SK / "scripts"))
from PIL import Image, ImageChops, ImageDraw, ImageFilter
import cards as C
from hero import ease, fit, put, wipe, backdrop

W, H, FPS = 1080, 1920, 30
SEGS = json.loads(Path("segs.json").read_text())
LENS = json.loads(Path("lens.json").read_text())      # real length of each kept range inside head.mp4 (measured from the sound)
TAIL = 2.6                                            # silent end sheet
GRADE = ("colorchannelmixer=rr=0.96:gg=1.0:bb=1.06,eq=brightness=0.04:contrast=1.10:saturation=1.05:gamma=1.08,"
         "curves=all='0/0 0.2/0.17 0.5/0.52 0.8/0.84 1/1',hqdn3d=2:2:3:3,unsharp=5:5:0.6:5:5:0")
FACE_X = 1056                                         # face centre in the raw frame
LIME, INK, WHITE = "#CAF23E", "#111111", "#FFFFFF"         # LIME = the user's brand colour; on light backgrounds only as a fill
SOFT = "#B9BDB0"
PALE, DARK, BRAND, BLACK = ("#FAFBF6", "#C9CEBD"), ("#050604", "#2A2F20"), ("#DDFB6E", "#BBE32F"), ("#040508", "#040508")


def T(raw):
    """raw time -> time in the finished video"""
    o = 0
    for (s, e), n in zip(SEGS, LENS):
        if raw <= s: return o
        if raw < e: return o + raw - s
        o += n
    return o
VOICE = sum(LENS)
TOTAL = VOICE + TAIL


# ---------- cached pictures
@lru_cache(None)
def im(name, w=None, h=None, crop=None, feather=0, key=False):
    m = Image.open(f"a/{name}").convert("RGBA")
    if name == "chip.png":                            # cover the Chinese name on the chip with the chip's own red
        px = m.crop((1130, 360, 1230, 402)).resize((100, 42)); m.paste(m.crop((1036, 408, 1136, 452)).resize((100, 48)), (1034, 353))
    if key: m = C.load_product(f"a/{name}")
    if crop: m = m.crop(crop)
    if w and not h: h = round(m.height * w / m.width)
    if h and not w: w = round(m.width * h / m.height)
    if w: m = m.resize((w, h), Image.LANCZOS)
    if feather:
        k = Image.new("L", m.size, 0); ImageDraw.Draw(k).rectangle((feather, feather, m.width - feather, m.height - feather), fill=255)
        m.putalpha(ImageChops.multiply(m.getchannel("A"), k.filter(ImageFilter.GaussianBlur(feather / 2.2))))
    return m

@lru_cache(None)
def shadow(name, **k):
    m = im(name, **dict(k)); s = Image.new("RGBA", (m.width + 200, m.height + 200), (0, 0, 0, 0))
    s.paste((0, 0, 0, 120), (100, 130), m.getchannel("A")); return s.filter(ImageFilter.GaussianBlur(32))

@lru_cache(None)
def bg(c): return Image.new("RGBA", (W, H), c[0]) if c[0] == c[1] else backdrop(*c)

@lru_cache(None)
def big(t, size, color, face="italic", mw=0.92, sh=0):
    return C.fancy(t, C.fit_size(t, size, face, W * mw), face, color, shadow=sh)

@lru_cache(None)
def line(t, size, color, mw=0.88, light="medium"):
    return C.rich(t, fit(t, size, "bold", W * mw), color, bold="bold", light=light)

@lru_cache(None)
def pill(t, size=56, fill=LIME, color=INK):
    x = C.rich(t, size, color, bold="bold", light="medium")
    p = C.panel(x.width + 64, x.height + 26, 26, fill, fill, alpha=255, bw=0, shadow=70, margin=26)
    p.alpha_composite(x, ((p.width - x.width) // 2, (p.height - x.height) // 2)); return p

@lru_cache(None)
def mask(w, h, r): return C.rounded_mask(w, h, r).resize((w, h))

def pop(cv, img, x, y, t):
    if t <= 0: return
    p = min(1, t / .24); s = .6 + .4 * (1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2)
    if p < 1: img = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.BILINEAR)
    put(cv, img, x, y, min(1, t / .1))

def prod(cv, name, x, y, t, tilt=0, rise=200, **k):
    e = ease(t / .4); y += (1 - e) * rise; a = tilt + (1 - e) * 5 + 1.0 * math.sin(t * 1.3)
    put(cv, shadow(name, **k), x, y, e, a); put(cv, im(name, **k), x, y, e, a)


# ---------- the speaker: never cropped tighter than the full raw height
FT, FB = 965, 1866                                     # top and bottom of the speaker frame
MX, MW, MH = 456, 1200, 420                           # part of the raw frame covered by the head matte (matte.py)
GLOW = (LIME, "#F1FFB8")

@lru_cache(None)
def frame_art(c0=GLOW[0], c1=GLOW[1]):
    """soft shadow + lime border with a light streak at the top right"""
    w, h, r, b = 972, FB - FT, 46, 11
    big_ = Image.new("L", ((w + 160) * 2, (h + 160) * 2), 0); q = ImageDraw.Draw(big_)
    q.rounded_rectangle((160, 160, 160 + 2 * w, 160 + 2 * h), 2 * r, fill=255); full = big_.resize((w + 160, h + 160), Image.LANCZOS)
    q.rounded_rectangle((160 + 2 * b, 160 + 2 * b, 160 + 2 * (w - b), 160 + 2 * (h - b)), 2 * (r - b), fill=0); ring = big_.resize((w + 160, h + 160), Image.LANCZOS)
    col = C.gradient(w + 160, h + 160, c0, c0).convert("RGBA"); st = Image.new("L", col.size, 0); ImageDraw.Draw(st).ellipse((w - 150, 20, w + 110, 180), fill=255)
    col.paste(C.rgb(c1) + (255,), (0, 0), st.filter(ImageFilter.GaussianBlur(40)))
    border = col.copy(); border.putalpha(ring); halo = col.copy(); halo.putalpha(full.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .45)))
    return halo, border

def stage(cv, sp, t, z=0.0, border=GLOW):
    """speaker in a lime frame at 1.09x; the head comes out over the top edge (user's reference picture)"""
    s = 1.09 + z; h = FB - FT; cw, ch = 972 / s, h / s; x = FACE_X - cw / 2
    halo, border = frame_art(*border); C.comp(cv, halo, 54 - 80, FT - 80)
    cv.paste(sp.resize((972, h), Image.BICUBIC, box=(x, 1080 - ch, x + cw, 1080)).convert("RGBA"), (54, FT), mask(972, h, 46))
    C.comp(cv, border, 54 - 80, FT - 80)
    k = sp.cut                                         # head: raw rows 0..MH, faded out just under the border
    hw, hh = round(MW * s), round(MH * s); m = k.resize((hw, hh), Image.BICUBIC); top = round(FB - 1080 * s); edge = FT + 60 - top
    f = Image.new("L", m.size, 255); ImageDraw.Draw(f).rectangle((0, edge, hw, hh), fill=0); f = f.filter(ImageFilter.BoxBlur(18))
    m.putalpha(ImageChops.multiply(m.getchannel("A"), f)); C.comp(cv, m, round(54 + (MX - x) * s), top)

def window(cv, m, y, h=864):
    cv.alpha_composite(split_shadow(h), (54 - 60, y - 60)) if y >= 60 else None
    cv.paste(m, (54, y), mask(972, h, 50))

@lru_cache(None)
def split_shadow(h):
    s = Image.new("RGBA", (972 + 120, h + 120), (0, 0, 0, 0)); s.paste((0, 0, 0, 90), (60, 70), mask(972, h, 50))
    return s.filter(ImageFilter.GaussianBlur(22))

GAP = 967                                             # captions of a split sit between the two windows
def split(cv, sp, top):
    """two rounded windows; speaker at 0.8x = the whole height of the raw frame, no zoom"""
    window(cv, top, 70); x = FACE_X - 607.5
    window(cv, sp.resize((972, 864), Image.BICUBIC, box=(x, 0, x + 1215, 1080)).convert("RGBA"), 1000)

def circle(cv, sp, x=800, y=1610, d=430):
    m = sp.resize((d, d), Image.BICUBIC, box=(FACE_X - 430, 90, FACE_X + 430, 950)).convert("RGBA")
    k = mask(d + 26, d + 26, (d + 26) // 2); cv.paste((255, 255, 255, 255), (x - d // 2 - 13, y - d // 2 - 13), k)
    cv.paste(m, (x - d // 2, y - d // 2), mask(d, d, d // 2))

def panel(c, h=864): return bg(c).resize((972, 1728)).crop((0, 200, 972, 200 + h)).copy()


# ---------- scenes: f(canvas, speaker frame, t since scene start, scene length)
def hook(cv, sp, t, d):
    put(cv, wipe(big("CONFUSED", 230, LIME, mw=.94), (t + .25) / .35), W / 2, 195)
    prod(cv, "kv.png", W / 2, 548, t + .3, h=480)
    stage(cv, sp, t, .05 * min(1, t / d))
def flagship(cv, sp, t, d):
    put(cv, wipe(line("*2026* ka sab se", 74, WHITE), (t - .05) / .3), W / 2, 215)
    put(cv, wipe(big("CONFUSED", 215, LIME, mw=.9), (t - 1.1) / .3), W / 2, 380)
    put(cv, wipe(big("FLAGSHIP", 215, WHITE, mw=.9), (t - 1.7) / .3), W / 2, 585)
    stage(cv, sp, t, .06)
def title(cv, sp, t, d):
    put(cv, wipe(line("OnePlus", 150, INK), t / .3), W / 2, 170)
    put(cv, wipe(big("16", 760, INK, mw=.9), (t - .1) / .35), W / 2 - 20, 560)
    prod(cv, "pair.png", W / 2, 1210, t, 6, h=1220)
def price(cv, sp, t, d):
    prod(cv, "red.png", 225, 420, t, -6, h=430)
    put(cv, wipe(line("Pakistan Price", 62, INK, .5), (t - .3) / .3), 735, 265)
    pop(cv, big("Almost", 105, INK, mw=.5), 735, 385, t - 1.4)
    pop(cv, pill("*Rs 275,000*", 88, INK, LIME), 745, 530, t - 1.7)
    q = min(1, max(0, t - 2.0) / .25); n = C.rich(C.PRICE_NOTE, C.fit_size(C.PRICE_NOTE, 40, "medium", W * .9), INK, bold="medium"); put(cv, n, W / 2, 715, q)
    stage(cv, sp, t, 0, (INK, "#3A3F2C"))
def box(cv, sp, t, d):
    p = panel(PALE)
    pop(p, im("oneplus_badge.png", w=330), 255, 380, t - .1)
    if t > .9: put(p, line("box par?", 60, INK), 486, 130, min(1, (t - .9) / .2))
    pop(p, big("=", 120, INK), 486, 380, t - 1.0)
    pop(p, im("oppo_badge.png", w=330), 717, 380, t - 1.9)
    split(cv, sp, p); pop(cv, pill("Box par *OPPO* ka naam", 58), W / 2, GAP, t - 2.0)
def coloros(cv, sp, t, d):
    e = ease(t / .4); put(cv, im("os.png", h=1000, crop=(368, 0, 1368, 928), feather=70), W / 2, 830 + 90 * (1 - e), e)
    put(cv, wipe(big("ColorOS 17", 170, WHITE, "bold", .86), (t - 1.3) / .4), W / 2, 270)
    put(cv, wipe(line("Software bhi *OPPO* ka", 68, SOFT), (t - .2) / .4), W / 2, 420)
    circle(cv, sp)
def under(cv, sp, t, d):
    put(cv, wipe(line("*OnePlus* ab", 100, INK), (t - .3) / .3), W / 2, 190)
    pop(cv, im("oppo_badge.png", w=250), W / 2, 380, t - .9)
    put(cv, wipe(line("ke andar kaam karta hai", 74, INK), (t - 1.2) / .4), W / 2, 580)
    stage(cv, sp, t, .06)
def weight(cv, sp, t, d):
    p = ease((t - 1.6) / 1.3) if t > 1.6 else 0
    if p: put(cv, line(f"*{round(225 * p)}g*", 330, WHITE), W / 2, 260); put(cv, line("Wazan", 90, SOFT), W / 2, 450)
    else: put(cv, wipe(big("HEAVY", 300, WHITE, mw=.8), (t - .5) / .35), W / 2, 280)
    e = ease(t / .45); put(cv, im("hand.png", h=1400), W / 2, 1220 + 250 * (1 - e), e)
def light(cv, sp, t, d):
    a = .55 + .45 * abs(math.sin(t * 3)); m = im("glow.png", h=1400)
    put(cv, m, W / 2 - 10, 1150 + 160 * (1 - ease(t / .4)), a if t > .4 else ease(t / .4) * .6)
    put(cv, wipe(big("LIGHT EFFECT", 200, WHITE, mw=.88), (t - .5) / .35), W / 2, 260)
def water(cv, sp, t, d):
    e = ease(t / .5); z = 1 + .05 * t / d; put(cv, im("water.png", w=1080, feather=30), W / 2, 1180 + 150 * (1 - e), e)
    put(cv, wipe(big("IP68", 280, WHITE, mw=.41), (t - .4) / .3), 285, 300); put(cv, wipe(big("IP69", 280, LIME, mw=.41), (t - 1.1) / .3), 795, 300)
    put(cv, line("Water & Dust Rating", 62, SOFT), W / 2, 460, min(1, max(0, t - 1.5) / .2))
def display(cv, sp, t, d):
    p = panel(BLACK); e = ease(t / .4)
    put(p, im("screen.png", h=780), 665, 520 + 200 * (1 - e), e)
    put(p, wipe(line("*6.78\"*", 130, WHITE, .3), (t - 1.0) / .3), 210, 260); put(p, wipe(line("*1.5K*", 130, LIME, .3), (t - 2.6) / .3), 200, 440)
    put(p, wipe(line("AMOLED", 66, WHITE), (t - 3.0) / .3), 190, 570)
    split(cv, sp, p)
def hz(cv, sp, t, d):
    v = round(1 + 164 * ease(t / 1.1)); put(cv, big(f"{v}Hz", 360, WHITE, mw=.92), W / 2, 330)
    put(cv, line("Refresh Rate", 80, SOFT), W / 2, 530)
    e = ease(t / .4); put(cv, im("screen.png", h=1220), W / 2 - 20, 1310 + 200 * (1 - e), e); circle(cv, sp, 250, 1610)
def bright(cv, sp, t, d):
    g = Image.new("L", (W // 8, 150), 0); r = 12 + 20 * ease(t / 1.4); ImageDraw.Draw(g).ellipse((67 - r * 1.6, 48 - r, 67 + r * 1.6, 48 + r), fill=210)
    cv.paste(C.rgb(LIME) + (255,), (0, 0), g.filter(ImageFilter.GaussianBlur(12)).resize((W, 1200), Image.BICUBIC))
    put(cv, wipe(line("Peak", 110, INK), (t - .2) / .3), W / 2, 300); put(cv, wipe(big("BRIGHTNESS", 210, INK, mw=.9), (t - .4) / .35), W / 2, 460)
    stage(cv, sp, t, .06)
def chip(cv, sp, t, d):
    e = ease(t / .45); s = int(1080 * (1 + .04 * t / d)) // 2 * 2
    put(cv, im("chip.png", w=1080, crop=(736, 0, 1664, 928), feather=60).resize((s, s), Image.BILINEAR), W / 2, 1130, e)
    put(cv, wipe(line("Snapdragon", 140, WHITE), (t - .5) / .3), W / 2, 225); put(cv, wipe(big("8 ELITE", 240, LIME, mw=.8), (t - .9) / .35), W / 2, 440)
def score(cv, sp, t, d):
    v = 4.5 * ease((t - .4) / 1.5); p = panel(BRAND)
    put(p, line("Benchmark Score", 70, INK), 486, 170, min(1, t / .2)); put(p, big(f"{max(0, v):.1f}M+", 330, INK, mw=.8), 486, 390)
    ImageDraw.Draw(p).rounded_rectangle((96, 610, 876, 660), 25, fill=(255, 255, 255, 255)); ImageDraw.Draw(p).rounded_rectangle((96, 610, 96 + 50 + 730 * max(0, v) / 4.5, 660), 25, fill=C.rgb(INK) + (255,))
    split(cv, sp, p)
def cooling(cv, sp, t, d):
    e = ease(t / .5); m = im("cool.jpg", h=900, crop=(1700, 700, 3960, 2000)); x = W / 2 - 60 * (t / d)
    put(cv, im("cool.jpg", h=760, crop=(260, 640, 3990, 2060), feather=40), W / 2 + 330 - 660 * ease(t / (d + .8)), 1000, e)
    put(cv, wipe(line("Bada", 100, SOFT), t / .3), W / 2, 260); put(cv, wipe(big("VAPOR CHAMBER", 200, WHITE, mw=.92), (t - .3) / .35), W / 2, 420); circle(cv, sp)
def trigger(cv, sp, t, d):
    pop(cv, pill("*NO*", 190), W / 2, 270, t - .15); put(cv, wipe(line("*Physical* Triggers", 104, INK), (t - .5) / .35), W / 2, 510)
    stage(cv, sp, t, 0)
def updates(cv, sp, t, d):
    pop(cv, disc("4"), 225, 395, t - .35); put(cv, wipe(line("*OS*", 150, INK), (t - .7) / .3), 690, 310); put(cv, wipe(line("*Updates*", 130, INK, .6), (t - .9) / .3), 715, 480)
    stage(cv, sp, t, .06)
def camera(cv, sp, t, d):
    ph = im("pair.png", h=1330); px, py = W / 2, 1210 + 250 * (1 - ease(t / .4)); a = min(1, t / .3)
    put(cv, shadow("pair.png", h=1330), px, py, a); put(cv, ph, px, py, a)
    k2 = Image.new("L", (W * 2, 2800), 0); dr = ImageDraw.Draw(k2)            # lines are drawn at 2x for smooth edges
    for i, (txt, sub, lx, t0, pts) in enumerate((("*200MP*", "Main", 260, 1.0, [(.473, .230)]), ("*50MP*", "Telephoto", 810, 2.6, [(.473, .328), (.590, .290)]))):
        q = ease((t - t0) / .4) if t > t0 else 0
        if not q: continue
        P = [(px + (u - .5) * ph.width, py + (v - .5) * ph.height) for u, v in pts]; P += [(P[-1][0], 470), (lx, 470)]
        left = q * sum(math.dist(m, n) for m, n in zip(P, P[1:]))
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            g = math.dist((x0, y0), (x1, y1)); k = min(1, left / g) if g else 0
            if k <= 0: break
            x2, y2 = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k; dr.line((2 * x0, 2 * y0, 2 * x2, 2 * y2), fill=255, width=20); dr.ellipse((2 * x2 - 10, 2 * y2 - 10, 2 * x2 + 10, 2 * y2 + 10), fill=255)   # brand colour only, no outline
            left -= g
        x, y = P[0]; dr.ellipse((2 * x - 30, 2 * y - 30, 2 * x + 30, 2 * y + 30), fill=255)
        put(cv, wipe(line(txt, 140, INK, .4), (t - t0 - .15) / .35), lx, 250); put(cv, wipe(line(sub, 70, INK), (t - t0 - .3) / .35), lx, 385)
    k2 = k2.resize((W, 1400), Image.LANCZOS); cv.paste(C.rgb(LIME) + (255,), (0, 0, W, 1400), k2)
def photos(cv, sp, t, d):
    p = panel(DARK); n = min(2, int(t / (d / 3))); q = t - n * d / 3
    m = im(("s1.png", "s2.jpg", "s3.jpg")[n], h=864, crop=((60, 110, 970, 919) if n == 0 else None)); z = 1 + .08 * q
    w, h = 972 / z, 864 / z; p = m.convert("RGB").resize((972, 864), Image.BICUBIC, box=((m.width - w) / 2, (864 - h) / 2, (m.width + w) / 2, (864 + h) / 2)).convert("RGBA")
    split(cv, sp, p); pop(cv, pill("Photos *bohat achi*", 60), W / 2, GAP, t - .5)
def video(cv, sp, t, d):
    put(cv, wipe(line("*Video* mein behtar", 92, INK), (t - .2) / .3), W / 2, 200)
    prod(cv, "findx.png", 250, 520, t - .3, 0, h=400)
    put(cv, wipe(line("OPPO", 70, INK), (t - 1.2) / .3), 730, 340); pop(cv, pill("*Find X10*", 76), 730, 470, t - 1.3); pop(cv, pill("*Pro Max*", 76), 730, 625, t - 1.6)
    stage(cv, sp, t, 0)
def batt(cv, sp, t, d):
    e = ease(t / .45); w = int(1080 * (1 + .05 * t / d)); m = im("batt.png", w=1080, crop=(400, 0, 1550, 928), feather=60); m = m.resize((w, int(m.height * w / 1080)), Image.BILINEAR)
    put(cv, m, W / 2, 1000, e); v = 0 if t < 2.1 else ease((t - 2.1) / 1.2)
    if t < 2.1: put(cv, wipe(line("Sab se badi *khasiyat*", 92, WHITE), (t - .3) / .4), W / 2, 300)
    else: put(cv, big(f"{round(9000 * v)}", 380, LIME, mw=.86), W / 2, 270); put(cv, line("*mAh* Battery", 110, WHITE), W / 2, 480)
    circle(cv, sp)
def charge(cv, sp, t, d):
    p = panel(("#14160F", "#343A26"))
    for i, (v, l, c, t0) in enumerate((("100W", "Wired Charging", LIME, .05), ("50W", "Wireless", WHITE, 1.35))):
        put(p, wipe(big(v, 250, c, mw=.62), (t - t0) / .3), 486, 200 + i * 400); put(p, wipe(line(l, 74, WHITE), (t - t0 - .2) / .3), 486, 350 + i * 400)
    split(cv, sp, p)
def verdict(cv, sp, t, d):
    for i, (x, t0) in enumerate((("Top *Performance*", .9), ("*Display*", 2.0), ("Badi *Battery*", 2.9))):
        if t > t0:
            y = 200 + i * 175; pop(cv, tick(), 190, y, t - t0); m = line(x, 100, INK, .7); put(cv, wipe(m, (t - t0) / .35), 270 + m.width / 2, y)
    stage(cv, sp, t, .06 if t > 2 else 0)
@lru_cache(None)
def disc(t, d=330):
    m = Image.new("RGBA", (d * 2, d * 2), (0, 0, 0, 0)); ImageDraw.Draw(m).ellipse((4, 4, d * 2 - 4, d * 2 - 4), fill=C.rgb(LIME) + (255,)); m = m.resize((d, d), Image.LANCZOS)
    x = big(t, 290, INK, "bold"); m.alpha_composite(x, ((d - x.width) // 2, (d - x.height) // 2)); return m

@lru_cache(None)
def tick():
    m = Image.new("RGBA", (440, 440), (0, 0, 0, 0)); q = ImageDraw.Draw(m); q.ellipse((8, 8, 432, 432), fill=C.rgb(LIME) + (255,))
    q.line((120, 230, 195, 305, 325, 150), fill=(17, 17, 17, 255), width=46, joint="curve"); return m.resize((110, 110), Image.LANCZOS)
def find(cv, sp, t, d):
    p = panel(PALE); prod(p, "findx.png", 735, 460, t, 0, h=500)
    put(p, wipe(line("*Video* ke liye", 70, INK, .38), (t - .4) / .3), 250, 330); pop(p, pill("*Find Series*", 62), 250, 450, t - 1.3)
    split(cv, sp, p)
def cta(cv, sp, t, d):
    put(cv, wipe(line("Phone kaisa laga?", 110, WHITE), (t - .1) / .35), W / 2, 260); pop(cv, pill("*Comment* karna", 92), W / 2, 480, t - 1.2)
    stage(cv, sp, t, .05 * min(1, t / d))

SHEET = dict(type="sheet", swing=0.4, start=0, end=TAIL + .4, title="OnePlus 16", image="a/pair.png", tint="#E3E8D3", dark="#1B2010", badges=["a/oneplus_badge.png", "a/priceoye_badge.png"],
             rows=['6.78" 1.5K 165Hz AMOLED', "Snapdragon 8 Elite", "ColorOS 17", "9000mAh Battery", "100W Wired | 50W Wireless", "200MP Main | 50MP Telephoto", "IP68 | IP69 | 225g"],
             icons=["display", "chip", "os", "battery", "battery", "camera", "water"], price="Almost Rs 275,000")
def sheet(cv, sp, t, d):
    cv.alpha_composite(Image.open(f"sheet/f_{min(int(t * FPS), int(TAIL * FPS)):04d}.png").convert("RGBA").resize((W, H)))

SC = [(.85, hook, DARK), (3.42, flagship, DARK), (6.6, title, BRAND), (8.2, price, BRAND), (12.2, box, PALE), (15.24, coloros, BLACK), (18.6, under, PALE),
      (21.3, weight, BLACK), (25.76, light, DARK), (27.6, water, ("#000000",) * 2), (30.7, display, DARK), (34.58, hz, BLACK), (36.55, bright, PALE), (38.65, chip, BLACK),
      (41.2, score, BRAND), (44.7, cooling, BLACK), (47.07, trigger, PALE), (49.0, updates, PALE), (51.06, camera, PALE), (55.63, photos, PALE), (57.36, video, PALE),
      (60.9, batt, BLACK), (65.02, charge, DARK), (68.67, verdict, PALE), (73.85, find, PALE), (77.05, cta, DARK), (99, sheet, PALE)]
ST = [T(s) for s, _, _ in SC] + [TOTAL]

def frame(t, sp):
    i = max(k for k in range(len(SC)) if t >= ST[k] - 1e-6); _, fn, c = SC[i]
    cv = bg(c).copy(); q = t - ST[i]; fn(cv, sp, q, ST[i + 1] - ST[i])
    if 0 < i and q < .2 and fn is not sheet:                       # quick settle on every cut
        z = 1 + .06 * (1 - ease(q / .2)); w, h = W / z, H / z
        return cv.convert("RGB").resize((W, H), Image.BICUBIC, box=((W - w) / 2, (H - h) / 2, (W + w) / 2, (H + h) / 2))
    return cv.convert("RGB")

def reader(t, src, w, h, vf, pf="rgb24"):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, t - .001):.4f}", "-i", src, *vf, "-f", "rawvideo", "-pix_fmt", pf, "-"], stdout=subprocess.PIPE), w * h * (3 if pf == "rgb24" else 1), (w, h), pf

class Speaker:
    """raw picture plus the cut-out head, read in step"""
    def __init__(s, t):
        t = min(t, VOICE - .1); s.r = [reader(t, "head.mp4", 1920, 1080, []), reader(t, "matte_fg.mp4", MW, MH, []), reader(t, "matte_a.mp4", MW, MH, [], "gray")]; s.last = None
    def next(s):
        b = [r[0].stdout.read(r[1]) for r in s.r]
        if all(len(x) == r[1] for x, r in zip(b, s.r)):
            v, f, a = (Image.frombytes("RGB" if r[3] == "rgb24" else "L", r[2], x) for x, r in zip(b, s.r))
            f.putalpha(a.point(lambda q: 0 if q < 12 else min(255, int((q - 12) * 1.1)))); v.cut = f; s.last = v
        return s.last
    def close(s): [r[0].kill() for r in s.r]

def head(t): s = Speaker(t); v = s.next(); s.close(); return v

def shot(a): t, p = a; frame(t, head(t)).save(p, quality=92)
def prep():
    if not Path("sheet").exists(): C.render_card(SHEET, W, H, FPS, "sheet")

def chunk(a):
    n, f0, f1 = a; out = f"part_{n:02d}.mp4"
    rd = Speaker(f0 / FPS)
    wr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(f0, f1): wr.stdin.write(frame(f / FPS, rd.next()).tobytes())
    rd.close(); wr.stdin.close(); assert wr.wait() == 0; return out

if __name__ == "__main__":
    if sys.argv[1] == "head":
        v = "+".join(f"between(t,{s},{e})" for s, e in SEGS)
        fc = "".join(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS,fps=30[v{i}];[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={e - s - .012:.3f}:d=0.012[a{i}];" for i, (s, e) in enumerate(SEGS))
        fc += "".join(f"[v{i}][a{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=1[v][a];[v]{GRADE}[vo]"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "raw.mp4", "-filter_complex", fc, "-map", "[vo]", "-map", "[a]", "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", "-g", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "head.mp4"], check=True)
    elif sys.argv[1] == "shots":
        prep(); o = Path(sys.argv[2]); o.mkdir(exist_ok=True)
        with Pool(4) as p: p.map(shot, [((T(float(x)) if float(x) < 99 else TOTAL - .4), o / f"{i:02d}.jpg") for i, x in enumerate(sys.argv[3:], 1)])
    else:
        prep(); n = int(TOTAL * FPS); k = 12; b = [n * i // k for i in range(k + 1)]
        only = [int(x) for x in sys.argv[3:]] or range(k)        # part numbers to redo after a small fix
        parts = [f"part_{i:02d}.mp4" for i in range(k)]
        with Pool(4) as p: p.map(chunk, [(i, b[i], b[i + 1]) for i in only], chunksize=1)
        Path("parts.txt").write_text("".join(f"file '{x}'\n" for x in parts))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "parts.txt", "-c", "copy", "silent.mp4"], check=True)
        subprocess.run([sys.executable, str(SK / "scripts/make_music.py"), "bed.wav", str(int(TOTAL) + 2)], check=True)
        fx = "".join(f"[w{i}]adelay={max(0, int(x * 1000) - 30)}:all=1[x{i}];" for i, x in enumerate(ST[1:-1])); m = len(ST) - 2
        fc = (f"[1:a]aresample=48000,highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=2,apad=whole_dur={TOTAL:.2f},aformat=channel_layouts=stereo,asplit=2[v][k];"
              f"[3:a]aresample=48000,volume=-20dB,aformat=channel_layouts=stereo,asplit={m}" + "".join(f"[w{i}]" for i in range(m)) + ";" + fx +
              f"[2:a]atrim=0:{TOTAL:.2f},volume=-20dB,afade=t=out:st={TOTAL - 1:.2f}:d=1[b];[b][k]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350[bd];"
              "[v][bd]" + "".join(f"[x{i}]" for i in range(m)) + f"amix=inputs={m + 2}:normalize=0:duration=first,loudnorm=I=-14:TP=-1:LRA=7,aresample=48000[a]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "silent.mp4", "-i", "head.mp4", "-i", "bed.wav", "-i", str(SK / "sfx/whoosh.wav"), "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{TOTAL:.2f}", "-movflags", "+faststart", sys.argv[2]], check=True)
