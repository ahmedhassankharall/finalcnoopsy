from short import *
from short import C, ImageDraw, ImageFilter, Image, lru_cache
LC = C.rgb(LIME) + (255,); IC = C.rgb(INK) + (255,)
F_ = lambda n, s: C.font(n, s)
@lru_cache(None)
def chipart(a, b, s=560):
    k = 2; m = Image.new("RGBA", (s * k, s * k), (0, 0, 0, 0)); d = ImageDraw.Draw(m); u = s * k / 560
    for i in range(7):
        p = (130 + i * 50) * u
        for q in ((p - 9 * u, 20 * u, p + 9 * u, 90 * u), (p - 9 * u, 470 * u, p + 9 * u, 540 * u), (20 * u, p - 9 * u, 90 * u, p + 9 * u), (470 * u, p - 9 * u, 540 * u, p + 9 * u)): d.rounded_rectangle(q, 6 * u, fill=(150, 156, 140, 255))
    d.rounded_rectangle((70 * u, 70 * u, 490 * u, 490 * u), 46 * u, fill=LC); d.rounded_rectangle((100 * u, 100 * u, 460 * u, 460 * u), 28 * u, outline=IC, width=int(6 * u))
    d.text((280 * u, 205 * u), a, font=F_("semibold", int(44 * u)), fill=IC, anchor="mm"); d.text((280 * u, 315 * u), b, font=F_("bold", int(76 * u)), fill=IC, anchor="mm"); return m.resize((s, s), Image.LANCZOS)
def ART(img, x, y, at=None): return X(lambda cv, q, ink: pop(cv, img, x, y, q), at)
def BARS(items):
    """[(raw time, label, value text, fraction, lime?)] inside a 972 x 864 panel"""
    def mk(i, at, a, b, f, hot):
        def g(cv, q, ink):
            y = 190 + i * 330; d = ImageDraw.Draw(cv); put(cv, wipe(line(a, 62, ink, .7), q / .3), 96 + line(a, 62, ink, .7).width / 2, y); d.rounded_rectangle((96, y + 60, 876, y + 160), 34, fill=(66, 72, 58, 255) if ink == WHITE else (214, 218, 204, 255))
            w = max(68, 780 * f * ease(q / .8)); d.rounded_rectangle((96, y + 60, 96 + w, y + 160), 34, fill=LC if hot else (190, 195, 178, 255)); tx = C.rich(b, 66, ink if f < .5 else INK, bold="bold"); put(cv, tx, 96 + w + tx.width / 2 + 24 if f < .5 else 96 + w - tx.width / 2 - 24, y + 110, min(1, max(0, q - .35) / .2))
        return X(g, at)
    return [mk(i, *v) for i, v in enumerate(items)]
def CHECK(items, y0=190, dy=175, size=98):
    """ticks (True), crosses (False) or numbers ("1") with text: one text size, one common left edge, the whole list in the middle of the screen"""
    sz = min(fit(t, size, "bold", W * .737) for _, _, t in items); ln = lambda t, ink: line(t, sz, ink, 1.0); x0 = round((W - 142 - max(ln(t, INK).width for _, _, t in items)) / 2)
    return [q for i, (at, ok, t) in enumerate(items) for q in ((D(ok, x0 + 58, y0 + i * dy, 128, at) if isinstance(ok, str) else M(ok, x0 + 58, y0 + i * dy, 116, at)), X(lambda cv, q, ink, t=t, i=i: put(cv, wipe(ln(t, ink), q / .35), x0 + 142 + ln(t, ink).width / 2, y0 + i * dy), at))]
