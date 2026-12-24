"""Real screenshots and photos inside the scenes (user, 24 December 2026: never draw phone screens yourself, show the real ones).
SHOT   screenshot or photo as a card or with a phone bezel, optional open bottom (fades out) and highlights that appear on the word
STEPS  step by step guide: one real screen after the other with a numbered label
Highlights: ("row", raw time, box) paints the lime marker over dark text on a light screen, ("ring", raw time, box) draws a lime frame; boxes are pixels of the picture file."""
from short import *
from short import C, Image, ImageChops, ImageDraw, ImageFilter, lru_cache
from hero import ease

@lru_cache(None)
def card(name, crop, w, r, bezel, open_, sharp):
    """(picture with bezel and shadow, padding, scale)"""
    m = Image.open("a/" + name).convert("RGBA"); m = m.crop(crop) if crop else m; s = w / m.width; h = round(m.height * s); m = m.resize((w, h), Image.LANCZOS)
    if sharp: a = m.getchannel("A"); m = m.convert("RGB").filter(ImageFilter.UnsharpMask(1.6, sharp, 2)).convert("RGBA"); m.putalpha(a)
    k = 3; W2, H2 = w + 2 * bezel, h + (bezel if open_ else 2 * bezel); mk = Image.new("L", (W2 * k, H2 * k), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, W2 * k - 1, (H2 + (400 if open_ else 0)) * k), (r + bezel) * k, fill=255); mk = mk.resize((W2, H2), Image.LANCZOS)
    inner = Image.new("L", (w * k, h * k), 0); ImageDraw.Draw(inner).rounded_rectangle((0, 0, w * k - 1, (h + (400 if open_ else 0)) * k), r * k, fill=255); inner = inner.resize((w, h), Image.LANCZOS)
    o = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    if bezel:
        o.paste(Image.new("RGBA", (W2, H2), (12, 12, 13, 255)), (0, 0), mk); e = Image.new("L", (W2, H2), 0); d = ImageDraw.Draw(e); d.rounded_rectangle((1, 1, W2 - 2, H2 + (400 if open_ else -2)), r + bezel, outline=150, width=2); o.alpha_composite(C.with_alpha(Image.merge("RGBA", (*[Image.new("L", (W2, H2), 170)] * 3, e)), 1.0))
    a = ImageChops.multiply(m.getchannel("A"), inner); m.putalpha(a); o.alpha_composite(m, (bezel, bezel))
    if open_: f = Image.new("L", (W2, H2), 255); [ImageDraw.Draw(f).line((0, H2 - 1 - i, W2, H2 - 1 - i), fill=round(255 * min(1, i / open_))) for i in range(open_)]; o.putalpha(ImageChops.multiply(o.getchannel("A"), f))
    p = 90; sh = Image.new("RGBA", (W2 + 2 * p, H2 + 2 * p), (0, 0, 0, 0)); sh.paste((0, 0, 0, 120), (p, p + 18), o.getchannel("A")); sh = sh.filter(ImageFilter.GaussianBlur(26)); sh.alpha_composite(o, (p, p)); return sh, p + bezel, s

def SHOT(name, x, y, w, crop=None, at=None, until=None, r=44, bezel=0, open_=0, rise=140, marks=(), sharp=0, zoom=0.0):
    """x, y = middle of the picture; returns the parts"""
    def f(cv, q, ink):
        m, p, s = card(name, crop, w, r, bezel, open_, sharp); e = ease(q / .4); z = 1 + zoom * min(1, q / 4)
        if z > 1.001: m = m.resize((round(m.width * z), round(m.height * z)), Image.BICUBIC)
        C.comp(cv, C.with_alpha(m, min(1, q / .18)) if q < .18 else m, round(x - m.width / 2), round(y - m.height / 2 + rise * (1 - e)))
    out = [X(f, at, until)]
    for kind, t, box in marks:
        def g(cv, q, ink, kind=kind, box=box):
            m, p, s = card(name, crop, w, r, bezel, open_, sharp); c = crop or (0, 0); x0, y0 = round(x - m.width / 2) + p, round(y - m.height / 2) + p; b = [round((box[0] - c[0]) * s) + x0, round((box[1] - c[1]) * s) + y0, round((box[2] - c[0]) * s) + x0, round((box[3] - c[1]) * s) + y0]; e = ease(q / .35)
            if kind == "row":
                b[2] = b[0] + max(2, round((b[2] - b[0]) * e)); q_ = cv.crop(b).convert("RGB"); l = ImageChops.multiply(q_, Image.new("RGB", q_.size, LIME)); k = Image.new("L", q_.size, 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, q_.width - 1, q_.height - 1), min(14, q_.height // 3), fill=255); cv.paste(l, b[:2], k)
            else:
                g_ = round(16 * (1 - e)); L_ = Image.new("RGBA", (b[2] - b[0] + 80, b[3] - b[1] + 80), (0, 0, 0, 0)); ImageDraw.Draw(L_).rounded_rectangle((40 - g_, 40 - g_, L_.width - 40 + g_, L_.height - 40 + g_), 30, outline=C.rgb(LIME) + (255,), width=9); C.comp(cv, C.with_alpha(L_, e), b[0] - 40, b[1] - 40)
        out.append(X(g, t, until))
    return out

@lru_cache(None)
def white(name, crop, w):
    m = Image.open("a/" + name).convert("RGB"); m = m.crop(crop) if crop else m; return m.resize((w, round(m.height * w / m.width)), Image.LANCZOS)
def MUL(name, x, y, w, crop=None, at=None, until=None, rise=80):
    """official picture on white: its white takes the colour of the light background (only for pale / lime scenes)"""
    def f(cv, q, ink):
        m = white(name, crop, w); e = ease(q / .4); x0, y0 = round(x - w / 2), round(y - m.height / 2 + rise * (1 - e)); b = (max(0, x0), max(0, y0), min(cv.width, x0 + w), min(cv.height, y0 + m.height)); g = cv.crop(b).convert("RGB")
        r = ImageChops.multiply(g, m.crop((b[0] - x0, b[1] - y0, b[2] - x0, b[3] - y0))); cv.paste(Image.blend(g, r, min(1, q / .25)), b[:2])
    return [X(f, at, until)]

def STEPS(items, y_label, size=66):
    """[(raw start time, label, [parts of SHOT ..])]: numbered label on top, the label changes with the step"""
    o = []
    for i, (t, text, parts) in enumerate(items):
        nxt = items[i + 1][0] if i + 1 < len(items) else None
        for p in parts: p.at = max(p.at, t) if p.at is not None else t; p.until = nxt + .16 if nxt is not None else None
        o += parts
    for i, (t, text, _) in enumerate(items): o.append(X(lambda cv, q, ink, i=i, text=text: pop(cv, pill(f"*{i + 1}.*  {text}", size), 540, y_label, q + .08), t, items[i + 1][0] if i + 1 < len(items) else None))
    return o
