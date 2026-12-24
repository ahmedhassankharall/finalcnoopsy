import sys; sys.path.insert(0, ".")
from common import *
PLATE = dict(kind="slats", top="#363B30", bottom="#11130E", tube=.90)
def rr(d, b, r, f): d.rounded_rectangle(b, r, fill=f)
@lru_cache(None)
def phone(kind, h=900, step=0):
    k = 2; H_ = 900; W_ = 430; m = Image.new("RGBA", (W_ * k, H_ * k), (0, 0, 0, 0)); d = ImageDraw.Draw(m); s = lambda *a: [v * k for v in a]
    rr(d, s(0, 0, W_, H_), 62 * k, (17, 17, 17, 255)); g = C.gradient(W_ * k, H_ * k, "#4B5A2A", "#151A0E").convert("RGBA"); kk = Image.new("L", m.size, 0); ImageDraw.Draw(kk).rounded_rectangle(s(12, 12, W_ - 12, H_ - 12), 52 * k, fill=255); m.paste(g, (0, 0), kk); d.ellipse(s(203, 28, 227, 52), fill=(5, 5, 5, 255))
    if kind == "panel":
        d.text(s(36, 82), "10:08", font=F_("bold", 44 * k), fill=(255, 255, 255, 255)); T_ = [("WiFi", 1), ("BT", 1), ("5G", 0), ("Torch", 0), ("Dark", 1), ("DND", 0), ("NFC", 0), ("Rotate", 1)]
        if step: T_ = T_[4:] + T_[:4]
        for i, (t, on) in enumerate(T_[:2]): rr(d, s(30 + i * 190, 150, 210 + i * 190, 240), 34 * k, LC if on else (70, 78, 58, 255)); d.text(s(120 + i * 190, 195), t, font=F_("bold", 30 * k), fill=IC if on else (255, 255, 255, 255), anchor="mm")
        for i, (t, on) in enumerate(T_[2:]):
            x, y = 88 + (i % 3) * 127, 318 + (i // 3) * 138; d.ellipse(s(x - 46, y - 46, x + 46, y + 46), fill=LC if on else (70, 78, 58, 255)); d.text(s(x, y), t, font=F_("bold", 22 * k), fill=IC if on else (255, 255, 255, 255), anchor="mm")
        rr(d, s(30, 560, 400, 640), 34 * k, (70, 78, 58, 255)); rr(d, s(30, 560, 280, 640), 34 * k, (255, 255, 255, 255)); rr(d, s(30, 664, 400, 744), 34 * k, (70, 78, 58, 255)); rr(d, s(30, 664, 200, 744), 34 * k, LC)
    if kind == "lock":
        f, c = (("bold", (255, 255, 255, 255)), ("italic", LC), ("serif", (255, 255, 255, 255)))[step]; d.text(s(215, 250), "10:08", font=F_(f, (138, 128, 158)[step] * k), fill=c, anchor="mm"); d.text(s(215, 356), "Thu, 24 December", font=F_("medium", 28 * k), fill=(230, 235, 220, 255), anchor="mm")
    if kind == "notes":
        rr(d, s(26, 90, 404, 850), 30 * k, (252, 252, 246, 255)); d.text(s(52, 118), "Notes", font=F_("bold", 44 * k), fill=IC)
        for i, w in enumerate((300, 260, 320, 210, 290)): rr(d, s(52, 210 + i * 62, 52 + w, 226 + i * 62), 8 * k, (196, 201, 184, 255))
        rr(d, s(52, 334, 300, 356), 10 * k, (202, 242, 62, 190)); rr(d, s(60, 540, 370, 770), 20 * k, (228, 234, 214, 255)); d.polygon(s(40, 560, 170, 510, 182, 546, 52, 596), fill=(202, 242, 62, 235)); d.line(s(110, 720, 170, 640, 230, 700, 320, 610), fill=IC, width=9 * k, joint="curve")
    return m.resize((round(W_ * h / H_), h), Image.LANCZOS)
def PH(kind, x, y, h, at=None, seq=None):
    def f(cv, q, ink):
        e = ease(q / .4); n = 0
        for i, dt in enumerate(seq or []): n = i + 1 if q > dt else n
        put(cv, phone(kind, h, n), x, y + 200 * (1 - e), e)
    return X(f, at)
def row(n, text, y, at):
    def f(cv, q, ink):
        e = ease(q / .3); m = Image.new("RGBA", (900, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(m); rr(d, (0, 0, 899, 159), 44, (255, 255, 255, 255)); d.ellipse((30, 26, 138, 134), fill=LC); d.text((84, 81), str(n), font=F_("bold", 60), fill=IC, anchor="mm"); w = fit(text, 58, "semibold", 690); d.text((176, 81), text, font=F_("semibold", w), fill=IC, anchor="lm"); cv.alpha_composite(C.with_alpha(m, e), (90 - int(60 * (1 - e)), y))
    return X(f, at)
LIFT = 1.14
@lru_cache(None)
def backup():
    k = 2; m = Image.new("RGBA", (700 * k, 700 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(m); s = lambda *a: [v * k for v in a]
    d.rounded_rectangle(s(235, 210, 465, 670), 44 * k, outline=(255, 255, 255, 255), width=12 * k); d.ellipse(s(338, 236, 362, 260), fill=(255, 255, 255, 255))
    for e in ((210, 40, 370, 200), (300, 5, 480, 185), (400, 60, 520, 200)): d.ellipse(s(*e), fill=LC)
    d.rounded_rectangle(s(230, 120, 510, 200), 40 * k, fill=LC); d.line(s(350, 480, 350, 340), fill=LC, width=22 * k); d.polygon(s(295, 355, 405, 355, 350, 275), fill=LC); return m.resize((760, 760), Image.LANCZOS)
SCENES = [
 scene(533.05, "stage", "dark", [I("s23fe.png", 290, 465, sway=.5, h=600), L("Aap ke paas", 200, 72, SOFT, x=782, mw=.42), L("Samsung *Galaxy*", 315, 84, x=782, at=533.6, mw=.42), B("S23 FE", 440, 190, LIME, x=782, at=534.2, mw=.41), P("*Achi khabar* hai", 620, 72, x=782, at=535.45, mw=.38)], z=.05),
 scene(536.55, "full", "dark", [I("ui.png", 540, 900, sway=0, rise=140, w=1000, r=50, crop=(180, 40, 1420, 860)), B("ONE UI 9", 250, 260, LIME, at=537.3), P("*Beta* update aa gayi hai", 1430, 88, at=538.2)]),
 scene(539.60, "stage", "pale", [L("Is video mein *dekhein*", 140, 84), *CHECK([(540.8, "1", "Naya *feature* kya hai?"), (542.6, "2", "Aap ko *kab* milegi?")], 360, 220, 100)]),
 scene(551.20, "stage", "lime", [L("Ye update", 200, 88), B("ANDROID 17", 390, 210, at=551.55), L("par bani hai", 570, 88, at=552.1)], z=.06),
 scene(553.02, "circle", "dark", [B("Quick Panel", 210, 170, LIME, at=553.2), L("pehle se *behtar*", 360, 96, at=554.0), PH("panel", 370, 1010, 1040)], cx=820, cy=1640),
 scene(558.56, "split", "dark", [X(lambda cv, q, ink: put(cv, phone("panel", 1180, 1 if q > 2.6 else 0), 486, 590))], cap=[("Upar se *swipe* karein", 559.0), ("Buttons *apni marzi* se set karein", 561.3)]),
 scene(567.90, "full", "pale", [L("Lock screen ka", 190, 92), B("CLOCK", 350, 270, at=568.6), PH("lock", 540, 1060, 1030, 568.0, (.9, 1.7)), P("*Customize* karein", 1700, 84, at=569.1)]),
 scene(570.82, "split", "lime", [X(lambda cv, q, ink: put(cv, phone("notes", 1150), 486, 640 - int(60 * min(1, q / 2))))], cap=("*Samsung Notes* mein naye tools", 571.6)),
 scene(580.74, "stage", "dark", [L("Abhi beta *sirf*", 180, 88), B("INDIA", 340, 220, LIME, at=581.5), B("SOUTH KOREA", 570, 200, WHITE, at=582.0)], z=.05),
 scene(598.72, "circle", "dark", [L("Beta *kaise* milega?", 190, 100, LIME), row(1, "Samsung Members app", 320, 599.9), row(2, "One UI 9 beta banner", 510, 601.3), row(3, "Register kar lein", 700, 602.7), row(4, "Settings: Software update", 890, 604.4), row(5, "Download karein", 1080, 606.4)], cy=1590),
 scene(612.52, "split", "pale", [L("Download size", 180, 90, x=486), N(3.4, "{} GB", 430, 300, INK, 486, at=613.1, mw=.84, dec=1)], cap=("Beta update ka *size*", 613.8)),
 scene(614.55, "stage", "lime", [L("Baaqi *mulkon* ko", 200, 92), B("INTEZAR", 400, 260, at=616.0), L("final update ka", 600, 80, at=615.4)], z=.05),
 scene(620.66, "stage", "dark", [L("Ho sakta hai", 140, 88, SOFT), B("2027", 360, 340, LIME, at=621.4), L("ke *start* mein aaye", 610, 92, at=622.1)], z=.05),
 scene(627.24, "stage", "pale", [L("Ek *mashwara*", 160, 88, at=627.5), *CHECK([(628.6, False, "Beta mein *bugs*"), (630.0, False, "Kuch *apps* kharab")], 350, 190, 100)]),
 scene(631.40, "stage", "lime", [L("Ye aap ka *main phone* hai?", 200, 80), B("RUK JAYEIN", 400, 210, at=633.0), P("*Final* update ka intezar", 610, 72, at=633.4, fill=INK, color=LIME)], z=.05),
 scene(635.28, "split", "dark", [L("Phir bhi *install* karna hai?", 430, 80, x=486, until=636.35, mw=.84), ART(backup(), 486, 430, 636.4)], cap=("Install se pehle *backup* banayein", 637.0)),
 scene(644.82, "stage", "dark", [B("BETA", 185, 230, LIME, at=645.0), P("*YA*", 355, 58, at=646.2), B("FINAL?", 520, 220, WHITE, at=646.4), P("*Comment* karna", 725, 78, at=648.1)], z=.05),
]
