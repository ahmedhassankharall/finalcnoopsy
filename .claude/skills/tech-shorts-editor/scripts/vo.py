"""Voice-over videos WITHOUT a talking head (user, 25 December 2026: "iPhone Myths" series). Same look as short.py: lime / near-black / white, Poppins, soft light.
Folder: voice.wav (finished voice), segs.json = [[0, length]], a/ = pictures, scenes.py = TAG, SCENES (list of S). All times are seconds of the finished voice.
  python vo.py shots OUT t1 t2 ..      still pictures
  python vo.py render OUT.mp4 [n..]    full video, or only parts n.. of 12 again
Something always moves: camera moves over REAL screens (PHONE), photos with slow push (PHOTO), icons (Phosphor, MIT, icons/), batteries, bars, gauges, water, heat."""
import io, re
import short as Z_
from short import *
from short import C, SK, FPS, W, H, T
from hero import ease, put
import resvg_py
RED, BLUE, ORANGE, GREEN, GREY = "#FF4B3E", "#3EA6FF", "#FF9F1C", "#34C759", "#8E9385"
TAILV = .7
MUSIC_DB = -7
def io2(p): p = max(0., min(1., p)); return p * p * (3 - 2 * p)
def key(t, K):
    """value at time t from [(time, value), ..], smooth between the keys"""
    if t <= K[0][0]: return K[0][1]
    for (a, u), (b, v) in zip(K, K[1:]):
        if t < b: q = io2((t - a) / (b - a)); return tuple(x + (y - x) * q for x, y in zip(u, v)) if isinstance(u, tuple) else u + (v - u) * q
    return K[-1][1]
class P2:                                               # part with absolute times: draw(canvas, video time, seconds since it appeared, ink)
    def __init__(s, at, draw, until=None): s.at, s.draw, s.until = at, draw, until
def part(f, at, until): return P2(at, f, until)

# ------------------------------------------------ icons
@lru_cache(None)
def ico(name, s, color, w="fill"):
    v = (SK / "icons" / f"{name}-{w}.svg").read_text().replace("currentColor", color); return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=v, width=s * 2)))).convert("RGBA").resize((s, s), Image.LANCZOS)
@lru_cache(None)
def tile(name, d, style="dark", w="fill"):
    a, b, c = {"dark": ("#2B3022", "#11140C", LIME), "lime": ("#DDFB6E", "#BDE634", INK), "white": ("#FFFFFF", "#E9ECDF", INK), "red": ("#FF7A6E", "#E5352A", WHITE), "blue": ("#69BCFF", "#1E7FE0", WHITE), "green": ("#5BE07D", "#22A845", WHITE), "orange": ("#FFC062", "#F58A07", WHITE), "grey": ("#A7AC9C", "#767B6C", WHITE)}[style]
    p = 70; o = Image.new("RGBA", (d + 2 * p, d + 2 * p), (0, 0, 0, 0)); k = mask(d, d, int(d * .25)); o.paste((0, 0, 0, 120), (p, p + 16), k); o = o.filter(ImageFilter.GaussianBlur(20))
    g = C.gradient(d, d, a, b).convert("RGBA"); hl = Image.new("RGBA", (d, d), (0, 0, 0, 0)); ImageDraw.Draw(hl).rounded_rectangle((2, 2, d - 3, d - 3), int(d * .24), outline=(255, 255, 255, 70), width=3); g.alpha_composite(hl); i = ico(name, int(d * .6), c, w); g.alpha_composite(i, ((d - i.width) // 2, (d - i.height) // 2)); o.paste(g, (p, p), k); return o
def _pop(cv, m, x, y, q, tilt=0, a=1.):
    p = min(1, q / .3); s = .5 + .5 * (1 + 2.4 * (p - 1) ** 3 + 1.4 * (p - 1) ** 2)
    if p < 1: m = m.resize((max(1, int(m.width * s)), max(1, int(m.height * s))), Image.BILINEAR)
    put(cv, m, x, y, min(1, q / .12) * a, tilt)
def IC(name, x, y, s, at=0, until=None, color=None, w="duotone", fl=8, spin=0, pulse=0, shake=0):
    def f(cv, t, q, ink):
        m = ico(name, s, color or ink, w); z = 1 + pulse * .5 * (1 + math.sin(q * 5))
        if pulse: m = m.resize((int(s * z), int(s * z)), Image.BILINEAR)
        _pop(cv, m, x, y + fl * math.sin(q * 1.7 + x), q, -spin * q + (shake * math.sin(q * 38) if shake else 0))
    p = part(f, at, until); p.vis = True; return p
def TI(name, x, y, d, at=0, until=None, style="dark", w="fill", fl=7, dim=None, out=None):
    """icon on a rounded tile; dim = time from which it goes to sleep (grey), out = time at which it flies up and away"""
    def f(cv, t, q, ink):
        m = tile(name, d, style, w); yy = y + fl * math.sin(q * 1.6 + x * .7)
        if dim is not None and t > dim: e = io2((t - dim) / .4); m = Image.blend(m, C.with_alpha(tile(name, d, "grey", w), .55), e); yy = y + (yy - y) * (1 - e)
        if out is not None and t > out: e = io2((t - out) / .35); yy -= 900 * e * e; _pop(cv, m, x, yy, q, 0, 1 - e); return
        _pop(cv, m, x, yy, q)
    return part(f, at, until)

@lru_cache(None)
def appimg(name, d):
    m = Image.open(f"a/app_{name}.png").convert("RGBA").resize((d, d), Image.LANCZOS); p = 60; o = Image.new("RGBA", (d + 2 * p, d + 2 * p), (0, 0, 0, 0)); o.paste((0, 0, 0, 130), (p, p + 14), m.getchannel("A")); o = o.filter(ImageFilter.GaussianBlur(17)); o.alpha_composite(m, (p, p)); return o
@lru_cache(None)
def appgrey(name, d): m = appimg(name, d); g = m.convert("L").point(lambda v: int(60 + v * .5)); o = Image.merge("RGBA", (g, g, g, m.getchannel("A").point(lambda v: int(v * .62)))); return o
def APP(name, x, y, d, at=0, until=None, dim=None, out=None, wake=None, fl=7, shake=None):
    """real app icon (a/app_NAME.png). dim = goes to sleep, wake = is on again, out = is swiped away, shake = (from, to) hangs"""
    def f(cv, t, q, ink):
        yy = y + fl * math.sin(q * 1.6 + x * .7); xx = x; e = 0 if dim is None else io2((t - dim) / .35) - (0 if wake is None else io2((t - wake) / .35)); m = appimg(name, d) if e <= 0 else appgrey(name, d) if e >= 1 else Image.blend(appimg(name, d), appgrey(name, d), e)
        if shake and shake[0] < t < shake[1]: xx += 9 * math.sin(t * 46)
        if out is not None and t > out: u = io2((t - out) / .4); _pop(cv, m, xx, yy - 1000 * u * u, q, 0, 1 - u); return
        _pop(cv, m, xx, yy, q)
    return part(f, at, until)

# ------------------------------------------------ text (times are absolute)
def TX(t_, y, size=80, color=None, x=540, at=0, until=None, mw=.88): return part(lambda cv, t, q, ink: put(cv, wipe(line(t_, size, color or ink, mw), q / .32), x, y), at, until)
def TL(t_, x, y, size=70, color=None, at=0, until=None, mw=.6):
    """left aligned text, x = left edge"""
    def f(cv, t, q, ink): m = line(t_, size, color or ink, mw); put(cv, wipe(m, q / .32), x + m.width / 2, y)
    return part(f, at, until)
def BG_(t_, y, size=200, color=None, x=540, at=0, until=None, mw=.9, face="italic"): return part(lambda cv, t, q, ink: put(cv, wipe(big(t_, size, color or ink, face, mw), q / .32), x, y), at, until)
def PL(t_, y, size=64, x=540, at=0, until=None, fill=LIME, color=INK, mw=.86): return part(lambda cv, t, q, ink: _pop(cv, pill(t_, size, fill, color, mw), x, y, q), at, until)
def NUM(v, fmt, y, size=300, color=None, x=540, at=0, until=None, dur=1., v0=0, dec=0, mw=.9): return part(lambda cv, t, q, ink: put(cv, big(fmt.format(f"{v0 + (v - v0) * ease(q / dur):.{dec}f}"), size, color or ink, "italic", mw), x, y, min(1, q / .12)), at, until)
def MK(ok, x, y, d=130, at=0, until=None): return part(lambda cv, t, q, ink: _pop(cv, mark(ok, d), x, y, q), at, until)
@lru_cache(None)
def stamp(txt, color, size):
    x = C.fancy(txt, size, "bold", color, shadow=0); p = 34; o = Image.new("RGBA", (x.width + 2 * p + 40, x.height + 2 * p), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle((6, 6, o.width - 7, o.height - 7), 34, fill=C.rgb(INK) + (238,), outline=C.rgb(color) + (255,), width=12); o.alpha_composite(x, ((o.width - x.width) // 2, (o.height - x.height) // 2)); return o
def ST(txt, x, y, at=0, until=None, color=RED, size=120, tilt=-7):
    def f(cv, t, q, ink):
        m = stamp(txt, color, size); p = min(1, q / .2); s = 1 + 1.1 * (1 - ease(p)); s += .03 * math.sin(q * 40) * max(0, 1 - q / .35)
        put(cv, m.resize((int(m.width * s), int(m.height * s)), Image.BILINEAR), x, y, min(1, q / .1), tilt)
    return part(f, at, until)
def DISC(txt, x, y, d=150, at=0, until=None, fill=LIME, color=INK): return part(lambda cv, t, q, ink: _pop(cv, disc(txt, d, fill, color), x, y, q), at, until)

# ------------------------------------------------ real screens and photos
@lru_cache(None)
def src(name, crop=None): m = Image.open(f"a/{name}").convert("RGBA"); return m.crop(crop) if crop else m
@lru_cache(None)
def src_shadow(name, crop=None):
    m = src(name, crop); k = 6; p = 40; a = m.getchannel("A").resize((max(1, m.width // k), max(1, m.height // k))); o = Image.new("L", (a.width + 2 * p, a.height + 2 * p), 0); o.paste(a, (p, p)); return o.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * .5)), k, p
def PHONE(name, cam, at=0, until=None, marks=(), rise=260, crop=None, sway=5, r=0, sh_=True):
    """real screen (transparent around the phone). cam = [(time, (scale, fx, fy, x, y)), ..]: the point fx, fy of the picture file lies at x, y of the video, enlarged by scale.
    marks: ("ring" | "row" | "tap", time, box in picture pixels[, until])"""
    def f(cv, t, q, ink):
        m = src(name, crop); s, fx, fy, x, y = key(t, cam); e = ease(q / .45); y += (1 - e) * rise + sway * math.sin(q * 1.1); x += sway * .7 * math.sin(q * .8)
        X0, Y0 = x - fx * s, y - fy * s; sh, k, p = src_shadow(name, crop); z = k * s
        def lay(img, ox, oy, zz, mode):
            u0, v0 = max(0, -ox / zz), max(0, -oy / zz); u1, v1 = min(img.width, (W - ox) / zz), min(img.height, (H - oy) / zz)
            if u1 - u0 < 1 or v1 - v0 < 1: return None
            dx, dy = ox + u0 * zz, oy + v0 * zz; w, h = max(1, round((u1 - u0) * zz)), max(1, round((v1 - v0) * zz)); return img.resize((w, h), mode, box=(u0, v0, u1, v1)), round(dx), round(dy)
        g = lay(sh, X0 - p * z, Y0 - p * z + 34, z, Image.BILINEAR)
        if g and sh_: cv.paste((0, 0, 0, 255), (g[1], g[2]), g[0].point(lambda v: int(v * e)))
        g = lay(m, X0, Y0, s, Image.LANCZOS if s > 1 else Image.BICUBIC)
        if g: C.comp(cv, C.with_alpha(g[0], min(1, q / .15)) if q < .15 else g[0], g[1], g[2])
        for mk in marks:
            kind, t0, b = mk[:3]; u = t - t0
            if u <= 0 or (len(mk) > 3 and t > mk[3]): continue
            B_ = [X0 + b[0] * s, Y0 + b[1] * s, X0 + b[2] * s, Y0 + b[3] * s]; e2 = ease(u / .35)
            if kind == "row":
                bx = [round(v) for v in B_]; bx[2] = bx[0] + max(2, round((bx[2] - bx[0]) * e2)); bx = [max(0, bx[0]), max(0, bx[1]), min(W, bx[2]), min(H, bx[3])]
                if bx[2] - bx[0] > 2 and bx[3] - bx[1] > 2: c = cv.crop(bx).convert("RGB"); l = ImageChops.multiply(c, Image.new("RGB", c.size, LIME)); kk = Image.new("L", c.size, 0); ImageDraw.Draw(kk).rounded_rectangle((0, 0, c.width - 1, c.height - 1), min(16, c.height // 3), fill=255); cv.paste(l, bx[:2], kk)
            elif kind == "ring":
                g_ = 22 * (1 - e2); bx = [B_[0] - 10 - g_, B_[1] - 10 - g_, B_[2] + 10 + g_, B_[3] + 10 + g_]; w, h = int(bx[2] - bx[0]), int(bx[3] - bx[1]); o = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0)); pu = .5 + .5 * math.sin(u * 4); d = ImageDraw.Draw(o); d.rounded_rectangle((30, 30, 30 + w, 30 + h), min(34, h // 2), outline=C.rgb(LIME) + (int(110 * pu),), width=22); o = o.filter(ImageFilter.GaussianBlur(9)); ImageDraw.Draw(o).rounded_rectangle((30, 30, 30 + w, 30 + h), min(34, h // 2), outline=C.rgb(LIME) + (255,), width=10); C.comp(cv, C.with_alpha(o, e2), round(bx[0] - 30), round(bx[1] - 30))
            elif kind == "tap":
                cx, cy = (B_[0] + B_[2]) / 2, (B_[1] + B_[3]) / 2; o = Image.new("RGBA", (260, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(o); p_ = min(1, u / .5); rr = 34 + 80 * p_; d.ellipse((130 - rr, 130 - rr, 130 + rr, 130 + rr), outline=C.rgb(LIME) + (int(255 * (1 - p_)),), width=9)
                if u < .8: a = int(230 * min(1, (.8 - u) / .25)); d.ellipse((98, 98, 162, 162), fill=C.rgb(LIME) + (a,), outline=(17, 17, 17, a), width=5)
                C.comp(cv, o, round(cx - 130), round(cy - 130))
    return part(f, at, until)
@lru_cache(None)
def qwords(): return json.loads(Path("a/words.json").read_text())
@lru_cache(None)
def qcard(name):
    m = Image.open(f"a/{name}.png").convert("RGB"); p = 26; o = Image.new("RGB", (m.width, m.height + 2 * p), "white"); o.paste(m, (0, p)); o = o.convert("RGBA"); o.putalpha(mask(o.width, o.height, 46)); return o, p
def QUOTE(name, x, y, w, at=0, until=None, mark_=None, src_=None, rise=160):
    """exact sentence of a page (quote.js); mark_ = (time, "phrase in it") is painted lime; src_ = source under the card"""
    def norm(z): return re.sub(r"[^a-z0-9%.]", "", z.lower()).strip(".")
    def f(cv, t, q, ink):
        m, p = qcard(name); s = w / m.width; h = round(m.height * s); e = ease(q / .4); X, Y = round(x - w / 2), round(y - h / 2 + (1 - e) * rise + 4 * math.sin(q * 1.2)); C.comp(cv, C.with_alpha(win_shadow(w, h, round(46 * s)), e), X - 60, Y - 50); g = m.resize((w, h), Image.LANCZOS)
        if mark_ and t > mark_[0]:
            ws = qwords()[name]; ph = [norm(z) for z in mark_[1].split()]; n = [norm(z[0]) for z in ws]; i = next(i for i in range(len(n)) if n[i:i + len(ph)] == ph); rows = {}
            for z in ws[i:i + len(ph)]: rows.setdefault(round(z[2]), []).append(z)
            for j, r in enumerate(rows.values()):
                u = min(1, max(0, (t - mark_[0] - j * .22) / .3))
                if u > 0: x0, x1 = min(z[1] for z in r) - 8, max(z[3] for z in r) + 8; y0, y1 = r[0][2] + p - 2, r[0][4] + p + 2; b = [round(v * s) for v in (x0, y0, x0 + (x1 - x0) * u, y1)]; c = g.crop(b).convert("RGB"); g.paste(ImageChops.multiply(c, Image.new("RGB", c.size, LIME)), b[:2])
        C.comp(cv, C.with_alpha(g, min(1, q / .15)) if q < .15 else g, X, Y)
        if src_: l = pill("Source: *" + src_ + "*", 42, INK if ink == INK else "#2B3022", WHITE); put(cv, l, x, Y + h + 62, min(1, max(0, (q - .3) / .25)))
    return part(f, at, until)
def fitcam(name, w, x=540, y=1000, crop=None): m = src(name, crop); return (w / m.width, m.width / 2, m.height / 2, x, y)
def PHOTO(name, x, y, w, h, K, at=0, until=None, r=54, rise=120, dark=0):
    """photo in a rounded window (r=0 and w=1080: full width). K = [(time, (cx, cy, width of the visible part in photo pixels)), ..]"""
    def f(cv, t, q, ink):
        m = src(name); cx, cy, vw = key(t, K); vh = vw * h / w; x0 = min(max(0, cx - vw / 2), m.width - vw); y0 = min(max(0, cy - vh / 2), m.height - vh); e = ease(q / .4) if r else 1
        g = m.resize((w, h), Image.BICUBIC, box=(x0, y0, x0 + vw, y0 + vh)).convert("RGBA")
        if dark: g = Image.blend(g, Image.new("RGBA", g.size, (6, 7, 5, 255)), dark)
        X, Y = round(x - w / 2), round(y - h / 2 + (1 - e) * rise)
        if r: s = win_shadow(w, h, r); C.comp(cv, C.with_alpha(s, e), X - 60, Y - 50); k = mask(w, h, r); cv.paste(g, (X, Y), k if q > .2 else k.point(lambda v: int(v * q / .2)))
        else: cv.paste(g, (X, Y))
    return part(f, at, until)
@lru_cache(None)
def win_shadow(w, h, r): s = Image.new("RGBA", (w + 120, h + 130), (0, 0, 0, 0)); s.paste((0, 0, 0, 120), (60, 72), mask(w, h, r)); return s.filter(ImageFilter.GaussianBlur(24))
def CLIP(name, x, y, w, h, ss=0, at=0, until=None, r=54, speed=1.0):
    def f(cv, t, q, ink):
        fs = clip(name, w, h); m = Image.open(fs[min(len(fs) - 1, int((q * speed + ss) * FPS))]).convert("RGBA"); e = ease(q / .4); X, Y = round(x - w / 2), round(y - h / 2 + (1 - e) * 120 * (r > 0)); r and C.comp(cv, C.with_alpha(win_shadow(w, h, r), e), X - 60, Y - 50); cv.paste(m, (X, Y), mask(w, h, r) if r else None)
    p = part(f, at, until); p.clip = (name, w, h); return p

# ------------------------------------------------ animated graphics
def BAT(x, y, w, K, at=0, until=None, bolt=False, color=None, txt=True, dark=True, hot=None):
    """battery; K = [(time, percent), ..]; under 21 % red; hot = time from which it glows orange"""
    h = int(w * .46)
    def f(cv, t, q, ink):
        v = key(t, K); s = 2; o = Image.new("RGBA", ((w + 80) * s, (h + 40) * s), (0, 0, 0, 0)); d = ImageDraw.Draw(o); b = max(8, w // 46); c = C.rgb(color or (RED if v <= 20.5 else LIME)); fr = C.rgb(WHITE if dark else INK)
        d.rounded_rectangle((20 * s, 20 * s, (20 + w) * s, (20 + h) * s), int(h * .27) * s, fill=(17, 19, 13, 255) if dark else (255, 255, 255, 255), outline=fr + (255,), width=b * s); d.rounded_rectangle(((26 + w) * s, (20 + h * .33) * s, (26 + w + w * .045) * s, (20 + h * .67) * s), int(w * .02) * s, fill=fr + (255,))
        g = b + 9; L = (w - 2 * g) * max(0.0, min(100, v)) / 100
        if L > 6: d.rounded_rectangle(((20 + g) * s, (20 + g) * s, (20 + g + L) * s, (20 + h - g) * s), int(min(h * .19, L / 2)) * s, fill=c + (255,))
        o = o.resize((w + 80, h + 40), Image.LANCZOS)
        if bolt:                                       # light running through the fill
            u = (q * .8 % 1.3) * (w + 200) - 160; k = Image.new("L", o.size, 0); ImageDraw.Draw(k).polygon([(u, 20 + g), (u + 90, 20 + g), (u + 30, 20 + h - g), (u - 60, 20 + h - g)], fill=95); m2 = Image.new("L", o.size, 0); ImageDraw.Draw(m2).rounded_rectangle((20 + g, 20 + g, 20 + g + max(2, L), 20 + h - g), int(h * .19), fill=255); o.paste((255, 255, 255, 255), (0, 0), ImageChops.multiply(k.filter(ImageFilter.GaussianBlur(7)), m2))
        if txt:
            n = big(f"{round(v)}%", int(h * .52), WHITE if dark else INK, "bold", .8); X, Y = 20 + (w - n.width) // 2, 20 + (h - n.height) // 2; o.alpha_composite(n, (X, Y)); cut = int(20 + g + L - X)
            if cut > 0 and dark: n2 = big(f"{round(v)}%", int(h * .52), INK if v > 20.5 else WHITE, "bold", .8); o.alpha_composite(n2.crop((0, 0, min(n2.width, cut), n2.height)), (X, Y))      # dark digits on the fill, white digits beside it
        if hot is not None and t > hot: e = io2((t - hot) / .6) * (.75 + .25 * math.sin(t * 6)); gl = Image.new("L", (cv.width // 8, cv.height // 8), 0); ImageDraw.Draw(gl).ellipse(((x - w * .72) / 8, (y - h * 1.0) / 8, (x + w * .72) / 8, (y + h * 1.0) / 8), fill=int(210 * e)); cv.paste(C.rgb("#FF5A1F") + (255,), (0, 0), gl.filter(ImageFilter.GaussianBlur(11)).resize(cv.size, Image.BICUBIC))
        _pop(cv, o, x + 10, y, q)
    return part(f, at, until)
def BAR(label, frac, text, y, at=0, until=None, color=LIME, x=90, w=900, h=96, dur=.9, track=True, size=56):
    """horizontal bar in true proportion: frac 0..1 of the width"""
    def f(cv, t, q, ink):
        e = ease(q / dur); lab = line(label, size, ink, .8); put(cv, wipe(lab, q / .3), x + lab.width / 2, y - h / 2 - 48)
        o = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        if track: d.rounded_rectangle((0, 0, 2 * w - 1, 2 * h - 1), h * .6, fill=C.rgb(ink) + (34,))
        L = max(h * .5, w * frac * e); d.rounded_rectangle((0, 0, 2 * L, 2 * h - 1), min(h * .6, L), fill=C.rgb(color) + (255,)); C.comp(cv, o.resize((w, h), Image.LANCZOS), x, y - h // 2)
        n = line(text, int(h * .62), INK if frac > .45 else ink, .5); put(cv, n, (x + L - n.width / 2 - 26) if frac > .45 else (x + L + n.width / 2 + 24), y, min(1, max(0, (q - .25) / .3)))
    return part(f, at, until)
def GAUGE(x, y, r, K, at=0, until=None, lo="SLOW", hi="FAST"):
    """speed meter; K = [(time, 0..1), ..]"""
    def f(cv, t, q, ink):
        v = key(t, K) + .008 * math.sin(t * 9); s = 2; R = r * s; o = Image.new("RGBA", (2 * R + 80, R + 200), (0, 0, 0, 0)); d = ImageDraw.Draw(o); cx, cy = R + 40, R + 40; e = min(1, q / .5)
        for i in range(24):
            a0 = 180 + i * 7.5 + .9; p = i / 23; c = C.rgb(RED if p < .33 else ORANGE if p < .62 else LIME); d.arc((cx - R, cy - R, cx + R, cy + R), a0, a0 + 5.7, fill=c + (255 if p <= v + .02 else 60,), width=int(R * .2))
        a = math.radians(180 + 180 * max(0, min(1, v)) * e); L = R * .74; nx, ny = math.cos(a), math.sin(a); px, py = -ny, nx; w = 11 * s; c = C.rgb(ink); d.polygon([(cx + px * w, cy + py * w), (cx - px * w, cy - py * w), (cx + nx * L, cy + ny * L)], fill=c + (255,)); d.ellipse((cx - 30 * s, cy - 30 * s, cx + 30 * s, cy + 30 * s), fill=c + (255,)); d.ellipse((cx - 11 * s, cy - 11 * s, cx + 11 * s, cy + 11 * s), fill=C.rgb(LIME) + (255,))
        o = o.resize((o.width // s, o.height // s), Image.LANCZOS); put(cv, o, x, y - r / 2 + 30, min(1, q / .2)); put(cv, line(lo, 44, ink, .3), x - r * .9, y + 66, e); put(cv, line(hi, 44, ink, .3), x + r * .9, y + 66, e)
    return part(f, at, until)
def RING(x, y, r, K, at=0, until=None, color=LIME, width=44, text=None, size=150):
    """circle that fills; K = [(time, 0..1), ..]; text = function of the value"""
    def f(cv, t, q, ink):
        v = key(t, K); s = 2; R = r * s; o = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.arc((4, 4, 2 * R - 4, 2 * R - 4), 0, 360, fill=C.rgb(ink) + (36,), width=width * s)
        if v > .002:
            d.arc((4, 4, 2 * R - 4, 2 * R - 4), -90, -90 + 360 * min(1, v), fill=C.rgb(color) + (255,), width=width * s); m = R - 4 - width * s / 2
            for a in (-90, -90 + 360 * min(1, v)): a = math.radians(a); X, Y = R + m * math.cos(a), R + m * math.sin(a); w = width * s / 2; d.ellipse((X - w, Y - w, X + w, Y + w), fill=C.rgb(color) + (255,))
        put(cv, o.resize((2 * r, 2 * r), Image.LANCZOS), x, y, min(1, q / .2))
        if text: put(cv, big(text(v), size, ink, "italic", 1.5 * r / W), x, y, min(1, q / .2))
    return part(f, at, until)
def WAVE(x, y, w, h, at=0, until=None, color=LIME, n=27, stop=None):
    """sound bars of a voice; stop = time at which they fall flat"""
    def f(cv, t, q, ink):
        o = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(o); k = 1 if stop is None or t < stop else max(.04, 1 - (t - stop) / .4); b = w * 2 / n
        for i in range(n): a = (.25 + .75 * abs(math.sin(i * 1.7 + t * 7.3) * math.sin(i * .6 - t * 4.1))) * math.sin(math.pi * (i + .5) / n) ** .6 * k; L = max(b * .5, h * 2 * a); d.rounded_rectangle((i * b + b * .22, h - L / 2, i * b + b * .78, h + L / 2), b * .28, fill=C.rgb(color) + (255,))
        put(cv, o.resize((w, h), Image.LANCZOS), x, y, min(1, q / .2))
    return part(f, at, until)
def WATER(K, at=0, until=None, color="#2E9BE6"):
    """water that rises over the picture; K = [(time, y of the surface), ..]"""
    def f(cv, t, q, ink):
        y = key(t, K)
        if y >= H: return
        xs = np.arange(0, W + 24, 24)
        for j, (al, dy, sp) in enumerate(((90, -26, 1.3), (150, 0, 1.0))):
            y0 = max(0, int(y + dy - 40)); k = Image.new("L", (W, H - y0), 0); pts = [(int(a), y + dy - y0 + 15 * math.sin(a / 150 + t * 2.2 * sp + j) + 7 * math.sin(a / 63 - t * 3.1)) for a in xs]; ImageDraw.Draw(k).polygon(pts + [(W, H), (0, H)], fill=al); cv.paste(C.rgb(color if j else "#8FD3FF") + (255,), (0, y0), k)
        for i in range(16): by = H - ((t * (70 + 17 * (i % 5)) + i * 233) % (H + 200)); bx = 60 + (i * 397) % 960 + 14 * math.sin(t * 2 + i); r = 5 + i % 4 * 4; by > y + 30 and ImageDraw.Draw(cv).ellipse((bx - r, by - r, bx + r, by + r), outline=(225, 244, 255, 255), width=3)
    return part(f, at, until)
def RAIN(at=0, until=None, n=70):
    def f(cv, t, q, ink):
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        for i in range(n): sp = 1500 + 90 * (i % 7); y = (t * sp + i * 271) % (H + 300) - 150; x = (i * 163) % (W + 200) - 40 - y * .08; L = 46 + 9 * (i % 4); d.line((x, y, x - L * .08, y + L), fill=(150, 205, 255, 120 + 20 * (i % 5)), width=4)
        C.comp(cv, C.with_alpha(o, min(1, q / .3)), 0, 0)
    return part(f, at, until)
def HEAT(x, y, w, at=0, until=None, n=5, h=300, color="#FF6A2A"):
    """waves of heat that rise from y upwards"""
    def f(cv, t, q, ink):
        o = Image.new("RGBA", (w + 80, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        for i in range(n):
            X = 40 + (i + .5) * w / n; ph = (t * .75 + i * .37) % 1; pts = [(X + 20 * math.sin(v / 34 + t * 4 + i), h + 20 - v) for v in range(0, h, 8)]
            for (a, b), (c, e) in zip(pts, pts[1:]): z = (h + 20 - b) / h; al = max(0, 1 - abs(z - ph) / .42); al > 0 and d.line((a, b, c, e), fill=C.rgb(color) + (int(235 * al),), width=15)
        C.comp(cv, C.with_alpha(o.filter(ImageFilter.GaussianBlur(1.2)), min(1, q / .4)), round(x - o.width / 2), round(y - h))
    return part(f, at, until)
def GLOW2(x, y, w, h, color=LIME, a=150, at=0, until=None):
    def f(cv, t, q, ink):
        e = ease(q / .8) * (.85 + .15 * math.sin(t * 2.4)); g = Image.new("L", (W // 8, H // 8), 0); ImageDraw.Draw(g).ellipse(((x - w / 2) / 8, (y - h / 2) / 8, (x + w / 2) / 8, (y + h / 2) / 8), fill=int(a * e)); cv.paste(C.rgb(color) + (255,), (0, 0), g.filter(ImageFilter.GaussianBlur(13)).resize((W, H), Image.BICUBIC))
    return part(f, at, until)
@lru_cache(None)
def bubble(lines_, w, head, me):
    from textwrap import wrap
    F = [C.rich(t, 46, INK if not me else WHITE, bold="bold", light="medium") for t in lines_]; h = sum(f.height + 10 for f in F) + 60 + (64 if head else 0); o = Image.new("RGBA", (w + 60, h + 90), (0, 0, 0, 0)); o.paste((0, 0, 0, 95), (30, 44), mask(w, h, 48)); o = o.filter(ImageFilter.GaussianBlur(16)); c = Image.new("RGBA", (w, h), C.rgb("#FFFFFF" if not me else "#2F8CF0") + (255,)); y = 28
    if head: i = ico(head[0], 48, RED, "fill"); c.alpha_composite(i, (36, y)); c.alpha_composite(C.rich(head[1], 38, GREY, bold="bold", light="medium"), (98, y - 2)); y += 64
    for f in F: c.alpha_composite(f, (38, y)); y += f.height + 10
    o.paste(c, (30, 30), mask(w, h, 48)); return o
def MSG(lines_, x, y, w=860, at=0, until=None, head=None, me=False, shake=False): return part(lambda cv, t, q, ink: _pop(cv, bubble(tuple(lines_), w, head, me), x + (6 * math.sin(q * 45) * max(0, 1 - q / .5) if shake else 0), y + 5 * math.sin(q * 1.5), q), at, until)
def CLOCK(x, y, size, a, b, t0, t1, at=0, until=None, color=None):
    """digital time running from a to b (hours, over midnight)"""
    def f(cv, t, q, ink): v = (a + ((b - a) % 24) * io2((t - t0) / (t1 - t0))) % 24; h, m = int(v), int(v % 1 * 60) // 5 * 5; put(cv, big(f"{(h - 1) % 12 + 1}:{m:02d} {'AM' if h < 12 else 'PM'}", size, color or ink, "bold", .86), x, y, min(1, q / .2))
    return part(f, at, until)
def LIST(items, y, dy=170, size=76, x=250, at=None, until=None, ok=True, color=None):
    """[(time, text), ..] with ticks / crosses that appear one by one, left aligned"""
    o = []
    for i, it in enumerate(items):
        t0, tx = it[:2]; k = it[2] if len(it) > 2 else ok
        o.append(part(lambda cv, t, q, ink, i=i, k=k: _pop(cv, mark(k, 108) if not isinstance(k, str) else disc(k, 112), x - 110, y + i * dy, q), t0, until))
        o.append(part(lambda cv, t, q, ink, i=i, tx=tx: (lambda m: put(cv, wipe(m, q / .3), x - 30 + m.width / 2, y + i * dy))(line(tx, size, color or ink, .74)), t0 + .08, until))
    return o
def FN(f, at=0, until=None): return part(f, at, until)

def TOG(x, y, w, K, at=0, until=None, color=GREEN):
    """switch; K = [(time, 0 | 1), ..]"""
    h = int(w * .58)
    def f(cv, t, q, ink):
        v = key(t, K); s = 2; o = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0)); d = ImageDraw.Draw(o); c = [int(a + (b - a) * v) for a, b in zip((150, 154, 142), C.rgb(color))]; d.rounded_rectangle((0, 0, w * s - 1, h * s - 1), h * s / 2, fill=tuple(c) + (255,)); g = h * .09; r = h - 2 * g; X = g + (w - h) * v; d.ellipse((X * s, g * s, (X + r) * s, (g + r) * s), fill=(255, 255, 255, 255)); _pop(cv, o.resize((w, h), Image.LANCZOS), x, y, q)
    return part(f, at, until)
def SHIELD(x, y, s, K, at=0, until=None):
    """shield that loses its strength; K = [(time, 0..1), ..]"""
    def f(cv, t, q, ink):
        v = key(t, K); a = ico("shield-check", s, LIME, "fill"); b = ico("shield-warning", s, "#5B6150", "fill"); o = b.copy(); c = int(s * (1 - v)); c < s and o.paste(a.crop((0, c, s, s)), (0, c)); _pop(cv, o, x + (5 * math.sin(t * 40) if .02 < v < .98 else 0), y, q)
    return part(f, at, until)
def FACE3D(x, y, r, at=0, until=None, flat=None, scan=True, color=LIME):
    """cloud of dots in the shape of a head that turns (Face ID); flat = time from which it is pressed flat like a photo"""
    g = np.linspace(-1, 1, 31); U, V = np.meshgrid(g, g * 1.28); k = U ** 2 + (V / 1.28) ** 2 < .98; U, V = U[k], V[k]; Z = .62 * np.sqrt(np.clip(1 - U ** 2 - (V / 1.28) ** 2, 0, 1)) + .3 * np.exp(-(U / .15) ** 2 - ((V - .08) / .3) ** 2) - .13 * np.exp(-((np.abs(U) - .38) / .17) ** 2 - ((V + .22) / .12) ** 2) + .09 * np.exp(-(U / .3) ** 2 - ((V - .58) / .07) ** 2)
    MARK = ((((np.abs(U) - .4) / .13) ** 2 + ((V + .24) / .13) ** 2 < 1) | (np.abs(V - .56 + .5 * (U / .5) ** 2 * .3) < .045) & (np.abs(U) < .42) | (np.abs(U) < .035) & (V > -.12) & (V < .24)).astype(float)
    def f(cv, t, q, ink):
        a = .62 * math.sin(q * 1.5); z = Z * (1 - (io2((t - flat) / .5) if flat is not None else 0)); X = U * math.cos(a) + z * math.sin(a); D = z * math.cos(a) - U * math.sin(a); s = 2; R = int(r * 1.5); o = Image.new("RGBA", (2 * R * s, 2 * R * s), (0, 0, 0, 0)); d = ImageDraw.Draw(o); c = C.rgb(color); ln = -1.4 + (q * .9 % 1.35) * 2.2; e = ease(q / .6)
        for u, v, w_, m_ in zip(X, V, D, MARK):
            b = .32 + .68 * max(0, min(1, (w_ + .35) / 1.15)); h_ = max(0, 1 - abs(v - ln) / .16) if scan else 0; rr = (2.6 + 3.1 * b + 2.4 * h_ + 5.5 * m_) * s * e; px, py = (R + u * r) * s, (R + v * r * .95) * s; h_ = max(h_, .85 * m_ * (c != C.rgb(INK))); b = max(b, m_); col = tuple(int(m + (255 - m) * h_) for m in c); d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=col + (int(255 * min(1, b + h_)),))
        put(cv, o.resize((2 * R, 2 * R), Image.LANCZOS), x, y, min(1, q / .2))
    return part(f, at, until)
def FRAME(x, y, w, at=0, until=None, color=WHITE, b=18):
    """four corners of a scanner around something"""
    def f(cv, t, q, ink):
        s = 2; W_ = int(w * (1.12 - .12 * ease(q / .4)) * (1 + .012 * math.sin(q * 4))); o = Image.new("RGBA", (W_ * s, W_ * s), (0, 0, 0, 0)); d = ImageDraw.Draw(o); r = int(W_ * .2) * s; e = W_ * s - 1; L = int(W_ * .13) * s; c = C.rgb(color) + (255,); bb = b * s
        for ax, ay, st in ((0, 0, 180), (e - 2 * r, 0, 270), (e - 2 * r, e - 2 * r, 0), (0, e - 2 * r, 90)): d.arc((ax, ay, ax + 2 * r, ay + 2 * r), st, st + 90, fill=c, width=bb)
        for X0, Y0, X1, Y1 in ((r, 0, r + L, bb), (e - r - L, 0, e - r, bb), (r, e - bb, r + L, e), (e - r - L, e - bb, e - r, e), (0, r, bb, r + L), (e - bb, r, e, r + L), (0, e - r - L, bb, e - r), (e - bb, e - r - L, e, e - r)): d.rectangle((X0, Y0, X1, Y1), fill=c)
        put(cv, o.resize((W_, W_), Image.LANCZOS), x, y, min(1, q / .2))
    return part(f, at, until)
def APER(x, y, r, K, at=0, until=None, n=8, light=True):
    """camera aperture with moving blades; K = [(time, 0 closed .. 1 open), ..]"""
    def f(cv, t, q, ink):
        v = .12 + .76 * key(t, K); s = 2; R = r * s; o = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=C.rgb("#23281B") + (255,)); d.ellipse((R * .05, R * .05, R * 1.95, R * 1.95), fill=C.rgb("#0B0D08") + (255,)); h = R * .9 * v; ro = .9 * (1 - v)
        if light: gl = Image.new("L", (2 * R // 8, 2 * R // 8), 0); m = R / 8; ImageDraw.Draw(gl).ellipse((m - h / 8 * .95, m - h / 8 * .95, m + h / 8 * .95, m + h / 8 * .95), fill=255); o.paste(C.rgb("#F4FFC9") + (255,), (0, 0), gl.filter(ImageFilter.GaussianBlur(5)).resize((2 * R, 2 * R), Image.BICUBIC))
        P = [(R + h * math.cos(2 * math.pi * i / n + ro), R + h * math.sin(2 * math.pi * i / n + ro)) for i in range(n)]; Q = [(R + R * .9 * math.cos(2 * math.pi * (i + 1.25) / n + ro), R + R * .9 * math.sin(2 * math.pi * (i + 1.25) / n + ro)) for i in range(n)]
        for i in range(n):
            a0 = math.degrees(2 * math.pi * (i + .25) / n + ro); arc = [(R + R * .9 * math.cos(math.radians(a0 + j * 360 / n / 8)), R + R * .9 * math.sin(math.radians(a0 + j * 360 / n / 8))) for j in range(9)]
            g = 44 + 9 * (i % 2); d.polygon([P[i], P[(i + 1) % n], Q[i]] + arc[::-1], fill=(g, g + 8, g - 10, 255)); d.line([P[i], P[(i + 1) % n], Q[i]], fill=C.rgb(LIME) + (255,), width=5, joint="curve")
        d.ellipse((R * .05, R * .05, R * 1.95, R * 1.95), outline=C.rgb(WHITE) + (255,), width=12); put(cv, o.resize((2 * r, 2 * r), Image.LANCZOS), x, y, min(1, q / .2))
    return part(f, at, until)
def SLIDER(x, y, w, K, at=0, until=None, icon="speaker-high", h=150, zone=None, red=.9):
    """volume slider; K = [(time, 0..1), ..]; zone = (from, to, time) paints the good range; above red it turns red"""
    def f(cv, t, q, ink):
        v = key(t, K); s = 2; o = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle((0, 0, w * s - 1, h * s - 1), h * .5 * s, fill=C.rgb("#3A4030") + (255,)); L = max(h, w * v) * s; k = Image.new("L", o.size, 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w * s - 1, h * s - 1), h * .5 * s, fill=255); c = RED if v > red else LIME; f_ = Image.new("L", o.size, 0); ImageDraw.Draw(f_).rectangle((0, 0, L, h * s), fill=255); o.paste(C.rgb(c) + (255,), (0, 0), ImageChops.multiply(k, f_))
        if zone and t > zone[2]: e = ease((t - zone[2]) / .4); a, b_ = zone[0] * w * s, zone[1] * w * s; ImageDraw.Draw(o).rounded_rectangle((a, 8, a + (b_ - a) * e, h * s - 9), 22, outline=C.rgb(WHITE) + (255,), width=14)
        i = ico(icon, int(h * .62 * s), WHITE if v > red else INK); o.alpha_composite(i, (int(h * .3 * s), int(h * .19 * s))); o = o.resize((w, h), Image.LANCZOS); n = big(f"{round(v * 100)}%", int(h * .62), WHITE if v > red else INK, "bold", .4); xx = min(w - n.width - 30, int(w * v) - n.width - 30)
        if xx > h * 1.1: o.alpha_composite(n, (xx, (h - n.height) // 2))
        _pop(cv, o, x + (7 * math.sin(t * 60) if v > red else 0), y, q)
    return part(f, at, until)
def KEYS(items, y, at=0, until=None, size=74, h=170, gap=56):
    """key caps side by side; items = [(time, "Ctrl"), ..]; each is pressed when it appears"""
    def f(cv, t, q, ink):
        W_ = [line("*" + s + "*", size, INK, .5).width + 90 for _, s in items]; X = 540 - (sum(W_) + gap * (len(W_) - 1)) / 2
        for (a, s), w in zip(items, W_):
            u = t - a
            if u > 0:
                d = 16 * max(0, 1 - abs(u - .18) / .14); o = Image.new("RGBA", (w + 60, h + 80), (0, 0, 0, 0)); o.paste(C.rgb("#9AA08C") + (255,), (30, 48), mask(w, h, 34)); o.paste(C.rgb("#F6F8EE") + (255,), (30, 24 + int(d)), mask(w, h, 34)); m = line("*" + s + "*", size, INK, .5); o.alpha_composite(m, (30 + (w - m.width) // 2, 24 + int(d) + (h - m.height) // 2)); _pop(cv, o, X + w / 2, y, u)
                if s != items[-1][1]: put(cv, line("*+*", 70, ink, .2), X + w + gap / 2, y, min(1, u / .2))
            X += w + gap
    return part(f, at or items[0][0], until)
def TASKS(rows, y, at=0, until=None, title="Task Manager", head="Memory", w=940, rh=120, sort=None, hot=None):
    """list like the Windows Task Manager; rows = [(icon, name, GB), ..]; sort = time at which the biggest one goes to the top; hot = time from which the first row is marked"""
    def f(cv, t, q, ink):
        S_ = sorted(rows, key=lambda r: -r[2]); k = 1 if sort is None else io2((t - sort) / .5); H_ = 200 + rh * len(rows); o = Image.new("RGBA", (w, H_), C.rgb("#20241A") + (255,)); d = ImageDraw.Draw(o); d.rectangle((0, 0, w, 92), fill=C.rgb("#2F3527") + (255,)); o.alpha_composite(ico("chart-bar", 54, LIME), (32, 19)); m = line(f"*{title}*", 46, WHITE, .6); o.alpha_composite(m, (108, 46 - m.height // 2)); m = line("Apps", 38, "#A9AF9D", .4); o.alpha_composite(m, (40, 112)); m = line(f"*{head}*", 38, LIME, .4); o.alpha_composite(m, (w - 40 - m.width, 112)); top = max(r[2] for r in rows)
        for i, r in enumerate(rows):
            yy = 172 + rh * (i + (S_.index(r) - i) * k); g = ImageDraw.Draw(o); mk_ = hot is not None and t > hot and r is S_[0]; g.rounded_rectangle((20, yy, w - 20, yy + rh - 12), 22, fill=C.rgb(LIME if mk_ else "#2B3023") + (255,)); c = INK if mk_ else WHITE; o.alpha_composite(ico(r[0], 62, c), (44, int(yy + rh / 2 - 37))); m = line("*" + r[1] + "*", 44, c, .5); o.alpha_composite(m, (128, int(yy + rh / 2 - 6 - m.height / 2))); L = 250 * r[2] / top * min(1, q / .6); g.rounded_rectangle((w - 480, yy + rh / 2 - 18, w - 480 + max(24, L), yy + rh / 2 + 6), 12, fill=C.rgb(INK if mk_ else RED if r[2] > top * .6 else "#8E9385") + (255,)); m = line(f"*{r[2]:.1f} GB*", 40, c, .3); o.alpha_composite(m, (w - 50 - m.width, int(yy + rh / 2 - 6 - m.height / 2)))
        X, Y = round(540 - w / 2), round(y - H_ / 2 + (1 - ease(q / .4)) * 120); C.comp(cv, win_shadow(w, H_, 40), X - 60, Y - 50); cv.paste(o, (X, Y), mask(w, H_, 40))
    return part(f, at, until)
def FILECARD(icon, name, y, at=0, until=None, ext="", hide=None, show=None, w=900, h=190, style="grey", size=62):
    """a file with its name; ext = last part of the name (red), hidden from time hide, visible again from show"""
    def f(cv, t, q, ink):
        o = Image.new("RGBA", (w + 80, h + 90), (0, 0, 0, 0)); o.paste((0, 0, 0, 120), (40, 52), mask(w, h, 40)); o = o.filter(ImageFilter.GaussianBlur(16)); o.paste(C.rgb("#FBFCF7") + (255,), (40, 40), mask(w, h, 40)); ti = tile(icon, h - 60, style); s = ti.resize((int(ti.width * .8), int(ti.height * .8)), Image.LANCZOS); o.alpha_composite(s, (40 + 12, 40 + (h - s.height) // 2)); X = 40 + h + 10; m = line("*" + name + "*", size, INK, .6); o.alpha_composite(m, (X, 40 + (h - m.height) // 2))
        if ext:
            a = 1. if hide is None or t < hide else max(0, 1 - (t - hide) / .3)
            if show is not None and t > show: a = min(1, (t - show) / .3)
            if a > 0: e = line("*" + ext + "*", size, RED, .4); C.comp(o, C.with_alpha(e, a), X + m.width + 2, 40 + (h - e.height) // 2)
        _pop(cv, o, 540, y, q)
    return part(f, at, until)
def RINGAT(x0, y0, x1, y1, at=0, until=None, color=LIME, b=13):
    """frame around a place of the video picture"""
    def f(cv, t, q, ink): g = 22 * (1 - ease(q / .35)); o = Image.new("RGBA", (int(x1 - x0 + 2 * g) + 40, int(y1 - y0 + 2 * g) + 40), (0, 0, 0, 0)); ImageDraw.Draw(o).rounded_rectangle((20, 20, o.width - 21, o.height - 21), 30, outline=C.rgb(color) + (int(255 * min(1, q / .15)),), width=b); C.comp(cv, o, round(x0 - g - 20), round(y0 - g - 20))
    return part(f, at, until)
def FLAG(code, x, y, w, at=0, until=None, fl=6):
    """real flag of a country (scripts/3d/flags, from flag-icons, MIT): cn in vn tw kr jp us pk"""
    def f(cv, t, q, ink):
        k = 2; h = int(w * .75); m = Image.open(SK / f"scripts/3d/flags/{code}.png").convert("RGB").resize((w, h), Image.LANCZOS); o = Image.new("RGBA", (w + 80, h + 90), (0, 0, 0, 0)); o.paste((0, 0, 0, 130), (32, 44), mask(w + 16, h + 16, int(w * .1))); o = o.filter(ImageFilter.GaussianBlur(14)); o.paste((255, 255, 255, 255), (32, 32), mask(w + 16, h + 16, int(w * .1))); o.paste(m, (40, 40), mask(w, h, int(w * .08))); _pop(cv, o, x, y + fl * math.sin(q * 1.6 + x), q)
    return part(f, at, until)
def USB(x, y, w, K=((0, 0),), at=0, until=None, blink=None, body="#CAF23E", bad=None):
    """USB stick that is plugged into a port; K = [(time, 0 in .. 1 pulled out), ..]; blink = (from, to) light flashes; bad = time from which it is broken (red)"""
    def f(cv, t, q, ink):
        s = 2; h = int(w * .34); v = key(t, list(K)); W_ = int(w * 1.75); o = Image.new("RGBA", (W_ * s, (h + 60) * s), (0, 0, 0, 0)); d = ImageDraw.Draw(o); cy = (h + 60) * s / 2; X = (w * .16 + w * .42 * v) * s; hh = h * s; c = RED if bad is not None and t > bad else body
        d.rounded_rectangle((X, cy - hh * .3, X + w * .4 * s, cy + hh * .3), 8 * s, fill=C.rgb("#C9CDBF") + (255,))
        for j in (-1, 1): d.rounded_rectangle((X + w * .09 * s, cy + j * hh * .13 - 11 * s, X + w * .17 * s, cy + j * hh * .13 + 11 * s), 3 * s, fill=C.rgb("#6C7263") + (255,))
        d.rounded_rectangle((X + w * .33 * s, cy - hh / 2, X + w * 1.05 * s, cy + hh / 2), h * .3 * s, fill=C.rgb(c) + (255,)); i = ico("usb", int(h * .62 * s), INK); o.alpha_composite(i, (int(X + w * .52 * s), int(cy - i.height / 2)))
        on = blink and blink[0] < t < blink[1] and math.sin(t * 22) > 0; r = h * .085 * s; lx = X + w * .95 * s; d.ellipse((lx - r, cy - r, lx + r, cy + r), fill=C.rgb("#FF4B3E" if on else "#39401F") + (255,))
        if on: g = Image.new("L", o.size, 0); ImageDraw.Draw(g).ellipse((lx - 4 * r, cy - 4 * r, lx + 4 * r, cy + 4 * r), fill=150); o.paste(C.rgb("#FF4B3E") + (255,), (0, 0), ImageChops.multiply(g.filter(ImageFilter.GaussianBlur(r)), Image.new("L", o.size, 200))); d.ellipse((lx - r, cy - r, lx + r, cy + r), fill=(255, 235, 230, 255))
        d.rounded_rectangle((0, 0, w * .22 * s, (h + 60) * s - 1), 16 * s, fill=C.rgb("#2C3122") + (255,), outline=C.rgb("#8E9385") + (255,), width=4 * s); put(cv, o.resize((W_, h + 60), Image.LANCZOS), x + (5 * math.sin(t * 50) if bad is not None and bad < t < bad + .5 else 0), y, min(1, q / .15))
    return part(f, at, until)
def COPY(x, y, w, K, at=0, until=None, title="Copying files", done="Copy complete", hidden=None, fail=None):
    """window with a copy in progress; K = [(time, 0..1), ..]; hidden = (time, K2) second bar: what really happened; fail = time of the failure"""
    def f(cv, t, q, ink):
        v = key(t, K); h = 330 + (170 if hidden and t > hidden[0] else 0); bad = fail is not None and t > fail; o = Image.new("RGBA", (w, h), C.rgb("#FBFCF7") + (255,)); d = ImageDraw.Draw(o); d.rectangle((0, 0, w, 84), fill=C.rgb(RED if bad else "#E6EADB") + (255,)); i = ico("folder", 54, WHITE if bad else INK); o.alpha_composite(i, (30, 15)); m = line("*File corrupt*" if bad else "*" + (done if v >= .995 else title) + "*", 44, WHITE if bad else INK, .6); o.alpha_composite(m, (102, 42 - m.height // 2))
        def bar(yy, vv, c, lab):
            l = line(lab, 40, INK, .6); o.alpha_composite(l, (36, yy - 58)); d.rounded_rectangle((36, yy, w - 36, yy + 54), 27, fill=(214, 219, 203, 255)); L = max(54, (w - 72) * vv); d.rounded_rectangle((36, yy, 36 + L, yy + 54), 27, fill=C.rgb(c) + (255,)); n = line(f"*{round(vv * 100)}%*", 40, INK, .3); o.alpha_composite(n, (w - 40 - n.width, yy - 58))
        bar(190, v, RED if bad else LIME, "Windows")
        if hidden and t > hidden[0]: bar(360, key(t, hidden[1]), RED if bad else ORANGE, "Asal mein (background)")
        C.comp(cv, win_shadow(w, h, 40), round(x - w / 2) - 60, round(y - 165) - 50); X, Y = round(x - w / 2), round(y - 165 + (1 - ease(q / .35)) * 90); cv.paste(o, (X, Y), mask(w, h, 40))
    return part(f, at, until)
def COVER(bg_, at=0, until=None, top=(225, 285), bottom=(1560, 1615)):
    """soft edge above and below a zoomed screen (put it behind PHONE in the list): keeps the series tag and the label readable; bg_ = background of the scene"""
    @lru_cache(None)
    def lay():
        y = np.arange(H, dtype=float); a = np.maximum(np.clip((top[1] - y) / (top[1] - top[0]), 0, 1), np.clip((y - bottom[0]) / (bottom[1] - bottom[0]), 0, 1)); o = back(bg_).convert("RGBA").resize((W, H)).copy(); o.putalpha(Image.fromarray(np.repeat((a * 255).astype("uint8")[:, None], W, 1))); return o
    return part(lambda cv, t, q, ink: C.comp(cv, lay(), 0, 0), at, until)
# ------------------------------------------------ parts that are the same in the whole series
def SERIES(t0, n, icon, tn, sub, ts, t1=None, name="iPHONE MYTHS"):
    """opening card of the series: S(t0, "lime", ..); name = ANDROID MYTHS, WINDOWS MYTHS, .."""
    return S(t0, "lime", [IC(icon, 540, 640, 330, at=t0 + .05, w="fill"), BG_(name, 960, 190, at=t0 + .3), DISC(str(n), 540, 1230, 260, at=tn, fill=INK, color=LIME), TX(sub, 1500, 72, at=ts)], tr="wipe")
def ASK(t0, icon, l1, b, t1, l2, t2, tc, size=170):
    """question at the end"""
    return S(t0, "lime", [IC(icon, 540, 600, 330, at=t0 + .05, w="fill"), TX(l1, 920, 88, at=t0 + .3), BG_(b, 1080, size, at=t1), *([TX(l2, 1230, 78, at=t2)] if l2 else []), PL("*Comment* mein batana", 1410, 84, at=tc, fill=INK, color=LIME)], tr="wipe")
def EARLY(L, lim=1.4):
    """the first big icon of every scene comes in with the scene, not with its word (scenes looked empty for a second)"""
    for s in L:
        v = [p for p in s.parts if getattr(p, "vis", 0)]
        if v and s.at + .2 < min(p.at for p in v) < s.at + lim: min(v, key=lambda p: p.at).at = s.at + .12
    return L
# ------------------------------------------------ scenes
class S:
    """S(start, background, parts, tr): background dark | pale | lime | black | studio | (top, bottom); tr = zoom | up | left | wipe (how it comes in)"""
    def __init__(s, at, bg_, parts, tr=None, ink=None):
        s.at, s.bg, s.tr = at, bg_, tr; s.parts = [q for p in parts for q in (p if isinstance(p, list) else [p])]; s.ink = ink or (WHITE if bg_ in ("dark", "black", "studio") or (isinstance(bg_, tuple) and sum(C.rgb(bg_[0])) < 380) else INK)
        if s.parts and min(p.at for p in s.parts) > at + .2: min(s.parts, key=lambda p: p.at).at = at + .1   # a scene never starts empty
@lru_cache(None)
def back(c): return plate(top="#3A3F33", bottom="#12140F", tube=.9).resize((1200, 1920), Image.BICUBIC).crop((60, 0, 1140, 1920)).filter(ImageFilter.GaussianBlur(6)).convert("RGBA") if c == "studio" else Z_.bg(c)
@lru_cache(None)
def tagimg(txt, dark): x = C.rich(txt, 42, WHITE, bold="bold", light="medium"); o = Image.new("RGBA", (x.width + 60, 76), (0, 0, 0, 0)); ImageDraw.Draw(o).rounded_rectangle((1, 1, o.width - 2, 74), 37, fill=(24, 26, 20, 225), outline=(255, 255, 255, 70) if dark else (17, 17, 17, 90), width=2); o.alpha_composite(x, (30, (76 - x.height) // 2)); return o      # always dark, so it can be read over white screens too
class Film:
    def __init__(s): s.m = Z_.load(); s.sc = s.m.SCENES; s.dur = Z_.VOICE; s.wp = np.array(json.loads(Path('warp.json').read_text())) if Path('warp.json').exists() else np.array([[0., 0.], [s.dur, s.dur]]); s.end = float(s.wp[-1, 1]); s.st = [0] + [x.at for x in s.sc[1:]] + [s.end + TAILV]; s.total = float(s.wp[-1, 0]) + TAILV   # warp.json (breath.py): scene times are those of the voice before the breaths were cut; frames run along [new time, old time]
    def old(s, t): return t - s.wp[-1, 0] + s.end if t >= s.wp[-1, 0] else float(np.interp(t, s.wp[:, 0], s.wp[:, 1]))
    def new(s, t): return t - s.end + s.wp[-1, 0] if t >= s.end else float(np.interp(t, s.wp[:, 1], s.wp[:, 0]))
    def paint(s, i, t, tn=None):
        tn = s.new(t) if tn is None else tn; sc = s.sc[i]; cv = back(sc.bg).copy()
        if sc.bg in ("dark", "studio", "pale"):          # the light in the background moves slowly
            g = Image.new("L", (W // 12, H // 12), 0); X, Y = W * (.5 + .34 * math.sin(t * .5 + i)), H * (.42 + .2 * math.cos(t * .37 + i * 2)); ImageDraw.Draw(g).ellipse(((X - 380) / 12, (Y - 430) / 12, (X + 380) / 12, (Y + 430) / 12), fill=26 if sc.bg != "pale" else 60); cv.paste(C.rgb(LIME if sc.bg != "pale" else WHITE) + (255,), (0, 0), g.filter(ImageFilter.GaussianBlur(15)).resize((W, H), Image.BICUBIC))
        for p in sc.parts:
            t0 = max(p.at or 0, s.st[i])
            if t > t0 and not (p.until is not None and t >= p.until): p.draw(cv, t, tn - s.new(t0) + 1e-6, sc.ink)      # movements keep their speed also where the voice was shortened
        tg = getattr(s.m, "TAG", None)
        if tg: m = tagimg(tg, sc.ink == WHITE); C.comp(cv, m, (W - m.width) // 2, 128)
        return cv
    def frame(s, t, tn=None):
        tn = s.new(t) if tn is None else tn; i = max(k for k in range(len(s.sc)) if t >= s.st[k] - 1e-6); q = tn - s.new(s.st[i]); cv = s.paint(i, t, tn); D = .3
        if i and q < D:
            tr = s.sc[i].tr or ("zoom", "up", "left")[i % 3]; e = ease(q / D)
            if tr == "zoom": z = 1 + .16 * (1 - e); w, h = W / z, H / z; cv = cv.convert("RGB").resize((W, H), Image.BICUBIC, box=((W - w) / 2, (H - h) / 2, (W + w) / 2, (H + h) / 2)); q < .1 and (cv := Image.blend(s.paint(i - 1, s.st[i] - .001).convert("RGB"), cv, q / .1))
            else:
                o = s.paint(i - 1, s.st[i] - .001)
                if tr == "up": d = round(H * (1 - e)); o.paste(o.copy(), (0, -round(H * .25 * e))); o.paste(cv, (0, d)); cv = o
                elif tr == "left": d = round(W * (1 - e)); n = Image.new("RGBA", (W, H)); n.paste(o, (d - W, 0)); n.paste(cv, (d, 0)); cv = n
                else:
                    X = -500 + (W + 1000) * io2(q / D); k = Image.new("L", (W, H), 0); ImageDraw.Draw(k).polygon([(-600, 0), (X, 0), (X - 260, H), (-600, H)], fill=255); o.paste(cv, (0, 0), k); ImageDraw.Draw(o).polygon([(X, 0), (X + 210, 0), (X - 50, H), (X - 260, H)], fill=C.rgb(LIME) + (255,)); cv = o
        cv = cv.convert("RGB"); d = ImageDraw.Draw(cv); d.rectangle((0, 0, W, 9), fill=(120, 126, 108)); d.rectangle((0, 0, round(W * min(1, t / s.end)), 9), fill=LIME); return cv
def shotv(x): t, p = x; Film().frame(t).save(p, quality=92)
def chunkv(x):
    n, a, b = x; F = Film(); wr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-threads", "1", "-pix_fmt", "yuv420p", f"part_{n:02d}.mp4"], stdin=subprocess.PIPE)
    for f in range(a, b): wr.stdin.write(F.frame(F.old(f / FPS), f / FPS).tobytes())
    wr.stdin.close(); assert wr.wait() == 0
def prep(F):
    for sc in F.sc:
        for p in sc.parts:
            if hasattr(p, "clip"): clip(*p.clip)
def render(out, only):
    F = Film(); prep(F); n = int(F.total * FPS); k = 12; b = [n * i // k for i in range(k + 1)]
    with Pool(4) as p: p.map(chunkv, [(i, b[i], b[i + 1]) for i in (only or range(k))], chunksize=1)
    Path("parts.txt").write_text("".join(f"file 'part_{i:02d}.mp4'\n" for i in range(k))); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "parts.txt", "-c", "copy", "silent.mp4"], check=True); sound(F, out)
def sound(F, out):
    """voice is already finished (voice.py): no filter on it; light beat (music2.py) about 12 dB under the voice, gently ducked (user, 26 December: "background music, light"), one soft whoosh per scene change; -14 LUFS"""
    tag = Z_.TAG_ if hasattr(Z_, "TAG_") else getattr(F.m, "TAG", ""); mood = getattr(F.m, "MUSIC", "android" if "Android" in tag else "windows" if "Windows" in tag else "tips" if "Tips" in tag else "iphone"); subprocess.run([sys.executable, str(SK / "scripts/music2.py"), "bed.wav", f"{F.total + 1:.2f}", mood], check=True); c = [F.new(x) for x in F.st[1:-1]]; m = len(c)
    fc = (f"[1:a]apad=whole_dur={F.total:.2f},aformat=channel_layouts=stereo,asplit=2[v][k];[3:a]aresample=48000,volume=-21dB,aformat=channel_layouts=stereo,asplit={m}" + "".join(f"[w{i}]" for i in range(m)) + ";" + "".join(f"[w{i}]adelay={max(0, int(x * 1000) - 30)}:all=1[x{i}];" for i, x in enumerate(c)) +
          f"[2:a]aresample=48000,atrim=0:{F.total:.2f},volume={MUSIC_DB}dB,afade=t=out:st={F.total - 1.2:.2f}:d=1.2[b];[b][k]sidechaincompress=threshold=0.05:ratio=1.35:attack=40:release=450[bd];[v][bd]" + "".join(f"[x{i}]" for i in range(m)) + f"amix=inputs={m + 2}:normalize=0:duration=first")
    cmd = lambda end, o: ["ffmpeg", "-y", "-v", "info", "-nostats", "-i", "silent.mp4", "-i", "voice.wav", "-i", "bed.wav", "-i", str(SK / "sfx/whoosh.wav"), "-filter_complex", fc + end + "[a]"] + o
    L = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(cmd(",ebur128", ["-map", "[a]", "-f", "null", "-"]), capture_output=True, text=True).stderr)[-1])
    subprocess.run(cmd(f",volume={-14 - L:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=disabled:latency=1", ["-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "224k", "-ar", "48000", "-t", f"{F.total:.2f}", "-movflags", "+faststart", out]), check=True, capture_output=True)
if __name__ == "__main__":
    sys.modules["vo"] = sys.modules["__main__"]; c = sys.argv[1]
    if c == "shots":
        F = Film(); prep(F); o = Path(sys.argv[2]); o.mkdir(exist_ok=True)
        with Pool(4) as p: p.map(shotv, [(float(x), o / f"{i:02d}.jpg") for i, x in enumerate(sys.argv[3:], 1)], chunksize=1)
    elif c == "render": render(sys.argv[2], [int(x) for x in sys.argv[3:]])
    elif c == "sound": sound(Film(), sys.argv[2])
