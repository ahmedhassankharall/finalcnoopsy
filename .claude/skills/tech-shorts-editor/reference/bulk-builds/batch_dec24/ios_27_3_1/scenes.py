from short import *
PLATE = dict(kind="slats", top="#3A3F33", bottom="#12140F", tube=.90)
F_ = lambda n, s: C.font(n, s)
LC, WC, GC = C.rgb(LIME) + (255,), (255, 255, 255, 255), (150, 156, 140, 255)

@lru_cache(None)
def art(kind, w=700, h=700):
    """line icons, drawn at 3x"""
    k = 3; m = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(m); X_ = lambda *a: [v * k for v in a]
    def phone(x, y, a=230, b=460, c=WC, t=12): d.rounded_rectangle(X_(x, y, x + a, y + b), 44 * k, outline=c, width=t * k); d.rounded_rectangle(X_(x + a / 2 - 34, y + 26, x + a / 2 + 34, y + 44), 9 * k, fill=c)
    if kind == "backup":
        phone(235, 210); q = 350
        for e in ((210, 40, 370, 200), (300, 5, 480, 185), (400, 60, 520, 200)): d.ellipse(X_(*e), fill=LC)
        d.rounded_rectangle(X_(230, 120, 510, 200), 40 * k, fill=LC); d.line(X_(q, 480, q, 330), fill=LC, width=22 * k); d.polygon(X_(q - 55, 350, q + 55, 350, q, 270), fill=LC)
    if kind == "shield":
        d.polygon(X_(350, 40, 610, 140, 600, 380, 520, 540, 350, 650, 180, 540, 100, 380, 90, 140), fill=LC); d.rounded_rectangle(X_(240, 320, 460, 490), 26 * k, fill=C.rgb(INK) + (255,)); d.arc(X_(275, 200, 425, 420), 180, 360, fill=C.rgb(INK) + (255,), width=30 * k); d.ellipse(X_(330, 380, 370, 420), fill=LC)
    if kind == "phone": phone(200, 60, 300, 590, WC, 14)
    return m.resize((w, h), Image.LANCZOS)

def icon(kind, x, y, h, at=None): return X(lambda cv, q, ink: pop(cv, art(kind).resize((h, h), Image.LANCZOS), x, y, q), at)

CODE = ["$ backup.restore", "> open file.sqlite", "> inject code", "> run ...", "ACCESS GRANTED"]
def hacker(cv, q, ink):
    e = ease(q / .4); x, y = 180, 720 + int(200 * (1 - e)); d = ImageDraw.Draw(cv)
    d.rounded_rectangle((x, y, x + 720, y + 820), 60, fill=(14, 17, 12, 255), outline=LC, width=6)
    for i, c in enumerate(((255, 95, 87), (255, 189, 46), (40, 201, 64))): d.ellipse((x + 50 + i * 50, y + 45, x + 80 + i * 50, y + 75), fill=c + (255,))
    n = int(max(0, q - .5) * 34)
    for i, t in enumerate(CODE):
        s = t[:max(0, n)]; n -= len(t); d.text((x + 60, y + 150 + i * 118), s, font=F_("bold" if i == 4 else "medium", 58), fill=LC if i == 4 else (225, 230, 215, 255))

def ipbox(cv, x, y, w, title, ip, hidden, q, ink):
    d = ImageDraw.Draw(cv); d.rounded_rectangle((x, y, x + w, y + 330), 40, fill=(255, 255, 255, 255)); d.rounded_rectangle((x, y, x + w, y + 90), 40, fill=(228, 232, 218, 255)); d.rectangle((x, y + 50, x + w, y + 90), fill=(228, 232, 218, 255))
    for i in range(3): d.ellipse((x + 34 + i * 42, y + 32, x + 60 + i * 42, y + 58), fill=(170, 176, 158, 255))
    d.text((x + 180, y + 45), title, font=F_("semibold", 40), fill=(70, 74, 62, 255), anchor="lm"); d.text((x + 50, y + 165), "Aap ka IP address", font=F_("medium", 42), fill=(90, 95, 80, 255), anchor="lm")
    if hidden: [d.ellipse((x + 52 + i * 52, y + 225, x + 88 + i * 52, y + 261), fill=C.rgb(INK) + (255,)) for i in range(9)]
    else: d.text((x + 50, y + 245), ip, font=F_("bold", 84), fill=C.rgb(INK) + (255,), anchor="lm")

def relay(cv, q, ink):
    e = ease(q / .4)
    if e > 0: ipbox(cv, 130, int(1010 + 160 * (1 - e)), 820, "website.com", "", True, q, ink)
def leak(cv, q, ink):
    ipbox(cv, 90, 150, 792, "website.com", "203.0.113.7", q < 1.6, q, ink)
    if q >= 1.6: pop(cv, mark(False, 120), 800, 395, q - 1.6)

def steps(cv, q, ink): pass
def row(n, text, y, at):
    def f(cv, q, ink):
        e = ease(q / .3); x = 90 - int(60 * (1 - e)); m = Image.new("RGBA", (900, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
        d.rounded_rectangle((0, 0, 899, 169), 44, fill=(255, 255, 255, 255)); d.ellipse((34, 30, 144, 140), fill=LC); d.text((89, 86), str(n), font=F_("bold", 62), fill=C.rgb(INK) + (255,), anchor="mm"); d.text((184, 86), text, font=F_("semibold", 62), fill=C.rgb(INK) + (255,), anchor="lm")
        if n < 4: d.line((828, 62, 852, 86, 828, 110), fill=(150, 155, 140, 255), width=9, joint="curve")
        cv.alpha_composite(C.with_alpha(m, e), (max(0, x), y))
    return X(f, at)

SCENES = [
 scene(1.63, "stage", "dark", [B("iOS 27.3.1", 190, 210, LIME), L("Update *aaj hi* kar lein", 380, 92, at=4.45), P("*iPhone* users", 560, 70, at=1.95)], z=.05),
 scene(5.80, "full", "black", [Z("lock.jpg", 540, 1330, w=1500, feather=70), L("Is update mein", 210, 84, SOFT), B("3", 480, 460, LIME, at=7.8), L("*Security* problems theek", 760, 92, at=8.1)]),
 scene(12.87, "stage", "pale", [D("2", 250, 400, at=13.2), L("ka *zaroor*", 330, 120, x=700, at=13.95, mw=.55), L("pata hona chahiye", 480, 74, x=710, at=14.3, mw=.55)], z=.06),
 scene(15.42, "split", "dark", [icon("backup", 486, 420, 760, 15.5)], cap=("Problem *1*: iPhone Backup", 15.9)),
 scene(17.52, "full", "black", [B("HACKER", 230, 230, LIME, at=18.2), L("apna *code* chala sakta tha", 430, 84, at=19.3), X(hacker, 17.6)]),
 scene(21.91, "stage", "pale", [L("*Apple* ka kehna hai", 220, 92), P("Kuch logon ko", 400, 84, at=23.7), P("*nuqsaan* hua hoga", 560, 84, at=24.6)]),
 scene(37.70, "stage", "lime", [L("Problem *2*", 210, 92), B("PRIVACY", 420, 230, at=38.4)], z=.06),
 scene(39.60, "circle", "dark", [icon("shield", 540, 690, 460, 40.0), L("*Private Relay*", 230, 120, LIME, at=40.0), L("website se *IP address* chhupata hai", 400, 66, at=41.7), X(relay, 41.9)], cy=1640),
 scene(53.16, "split", "dark", [X(leak)], cap=("Website *IP address* dekh sakti thi", 55.6)),
 scene(62.63, "stage", "pale", [L("Aisa attack hone ka chance", 230, 80), B("BOHAT KAM", 430, 210, at=64.0), P("Ghabrane ki zaroorat *nahi*", 640, 60, at=65.8)], z=.05),
 scene(75.76, "stage", "lime", [L("Update bilkul", 210, 92), B("FREE", 430, 330, at=76.4), L("to risk kyun lena?", 650, 72, at=77.0)], z=.06),
 scene(82.62, "full", "pale", [B("iPhone 11", 250, 230, at=83.3), L("aur us ke baad ke *tamam* models", 440, 76, at=84.1), I("line.png", 540, 1080, 82.7, w=1000, key=True), P("Sab ko ye *update* milegi", 1560, 66, at=85.0)]),
 scene(86.20, "circle", "dark", [L("Update *kaise* karein?", 200, 96, LIME), row(1, "Settings kholein", 330, 86.3), row(2, "General", 530, 86.85), row(3, "Software Update", 730, 87.6), row(4, "Update install karein", 930, 89.1)], cy=1600),
 scene(101.10, "split", "pale", [X(lambda cv, q, ink: [pop(cv, art("phone").resize((430, 430)).point(lambda v: v) if False else pic(i), 190 + i * 296, 420, q - .15 * i) for i in range(3)]), *[M(True, 190 + i * 296, 420, 130, at=102.3 + .15 * i) for i in range(3)]], cap=("*Ghar walon* ke iPhone bhi check karein", 101.8)),
 scene(116.08, "stage", "dark", [L("Aap ke iPhone mein", 200, 88), B("KAUN SI iOS?", 370, 190, LIME, at=117.2), P("*Comment* karna", 590, 92, at=118.4)], z=.05),
]
@lru_cache(None)
def pic(i):
    k = 3; m = Image.new("RGBA", (250 * k, 520 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(m); d.rounded_rectangle((0, 0, 250 * k - 1, 520 * k - 1), 50 * k, fill=C.rgb(INK) + (255,)); d.rounded_rectangle((12 * k, 12 * k, 238 * k, 508 * k), 40 * k, fill=((236, 240, 225), (214, 224, 190), (200, 206, 188))[i] + (255,)); d.rounded_rectangle((90 * k, 26 * k, 160 * k, 46 * k), 10 * k, fill=C.rgb(INK) + (255,)); return m.resize((250, 520), Image.LANCZOS)
