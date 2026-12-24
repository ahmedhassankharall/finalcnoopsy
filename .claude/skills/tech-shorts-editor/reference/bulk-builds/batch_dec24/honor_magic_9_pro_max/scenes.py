import sys; sys.path.insert(0, ".")
from common import *
PLATE = dict(kind="slats", top="#4F5644", bottom="#1A1D16", tube=.90)
HX, HY, HH = 540, 1235, 1290; HW = HH * 1010 / 2574
lens = lambda u, v: (HX + (u - .5) * HW, HY + (v - .5) * HH)
def halves(cv, q, ink):
    from PIL import ImageEnhance
    m = im("day.png", w=972).crop((0, 130, 972, 994)).convert("RGB"); r = ImageEnhance.Color(ImageEnhance.Contrast(m.filter(ImageFilter.UnsharpMask(4, 260, 0))).enhance(1.2)).enhance(1.9)
    cv.paste(m, (0, 0)); w = int(486 * ease(q / .5)); cv.paste(r.crop((972 - w, 0, 972, 864)), (972 - w, 0)); ImageDraw.Draw(cv).line((972 - w, 0, 972 - w, 864), fill=LC, width=8)
    pop(cv, pill("Natural", 50, INK, WHITE), 243, 90, q - .3); pop(cv, pill("*Zyada tez*", 50), 729, 90, q - .5); put(cv, pill("Misaal ke liye", 34, INK, WHITE), 486, 770, min(1, max(0, q - .7) / .2))
LIFT = 1.04
SCENES = [
 scene(224.36, "stage", "dark", [B("MAGIC 9 PRO MAX", 160, 190, LIME), I("back.png", 540, 520, sway=.5, h=560), P("*200MP* x2", 470, 62, x=210, at=225.7, mw=.3), P("*8000mAh*", 470, 62, x=872, at=227.5, mw=.3)], z=.05),
 scene(229.35, "stage", "pale", [L("Is video mein *dekhte hain*", 160, 84), *CHECK([(230.4, True, "Kya *acha* nikla?"), (231.1, False, "Kya *bura*?")], 350, 200, 110)]),
 scene(241.75, "full", "pale", [I("back.png", HX, HY, sway=0, h=HH), L("Sab se pehle *camera*", 250, 104, until=243.35), LINES([(245.0, [lens(.62, .173), (lens(.62, .173)[0], 500), (260, 500)]), (243.4, [lens(.855, .122), (lens(.855, .122)[0], 500), (820, 500)])]), L("*200MP*", 230, 130, x=820, at=243.6, mw=.4), L("Main", 380, 76, x=820, at=243.9), L("*200MP*", 230, 130, x=260, at=245.3, mw=.4), L("*3.5x* Telephoto", 380, 66, x=260, at=245.7, mw=.42)]),
 scene(253.02, "split", "dark", [I("night.png", 486, 432, sh=False, sway=0, rise=0, w=1010, until=253.95), I("scene.png", 486, 432, 253.95, sh=False, sway=0, rise=0, w=1010)], cap=("Telephoto: *sab se achi* photos", 253.6)),
 scene(254.84, "circle", "black", [B("ARRI", 240, 330, LIME, at=255.6), L("ke *cinema filters*", 430, 90, at=256.3), I("arri.png", 540, 960, 254.9, sway=0, rise=120, w=820, r=50)], cy=1620),
 scene(267.44, "stage", "dark", [L("*ARRI*", 190, 130, LIME), L("filmon ke professional", 390, 86, at=268.3), L("*cameras* banati hai", 520, 92, at=269.4)], z=.05),
 scene(270.20, "full", "black", [Z("chip.png", 540, 1220, w=1900, feather=60), L("Performance bhi *strong*", 200, 80, SOFT), L("Snapdragon", 340, 140, WHITE, at=272.4), B("8 ELITE", 520, 250, LIME, at=273.0), L("Extreme *Gen 6*", 700, 90, at=273.5)]),
 scene(282.22, "split", "dark", [L("*Gaming*", 190, 110, SOFT, 486), N(60, "{} FPS", 430, 300, LIME, 486, at=283.0, mw=.82)], cap=("*Badi games* bhi smooth", 282.55)),
 scene(284.10, "full", "lime", [I("front.png", 540, 1250, tilt=6, h=1250), L("Screen", 180, 90), B('6.8" INCH', 340, 230, at=284.4), L("Dhoop mein bhi *saaf*", 520, 84, at=285.6)]),
 scene(292.28, "full", "black", [Z("batt.png", 540, 1130, w=1900, feather=60), N(8000, "{}", 260, 380, LIME, at=292.5), L("*mAh* Battery", 470, 110, at=293.0), P("Taqreeban *2 din*", 1600, 92, at=295.0)]),
 scene(296.87, "stage", "lime", [L("Lekin kuch cheezein", 210, 88), B("PASAND NAHI", 420, 210, at=297.7)], z=.06),
 scene(313.36, "split", "pale", [X(halves)], cap=("Zyada *sharp*, tez *colors*", 314.6)),
 scene(323.45, "stage", "pale", [L("Software mein", 190, 88), B("FALTU APPS", 370, 220, at=323.9), P("*Delete* ho sakti hain", 590, 76, at=326.8)], z=.05),
 scene(338.27, "full", "dark", [N(233, "{}g", 270, 380, WHITE, at=338.4), L("Wazan", 480, 100, SOFT, at=339.4), I("back.png", 540, 1140, tilt=-8, h=1080), P("Ek haath se *mushkil*", 1760, 80, at=340.7)]),
 scene(349.02, "stage", "lime", [I("back.png", 200, 440, tilt=-5, h=620, sway=.6), L("*Malaysia* price", 200, 76, x=710, at=349.7, mw=.56), L("512GB model", 320, 66, x=710, at=350.4, mw=.56), P("*RM 5,999*", 500, 104, x=710, at=351.7, fill=INK, color=LIME, mw=.56)]),
 scene(353.62, "stage", "pale", [L("*Mera khayal*", 160, 92), *CHECK([(354.5, True, "Lambi *battery*"), (355.0, True, "Zabardast *zoom*")], 350, 200, 110)]),
 scene(357.14, "split", "dark", [I("night.png", 486, 432, sh=False, sway=0, rise=0, w=1010)], cap=[("*Natural* photos pasand hain?", 357.5), ("Pehle *sample photos* dekh lein", 359.6)]),
 scene(366.80, "stage", "dark", [L("*Natural* photos", 190, 110, at=366.95), P("*YA*", 340, 66, at=368.4), L("*Tez colors*?", 490, 120, LIME, at=368.6), P("*Comment* karna", 670, 80, at=369.4)], z=.05),
]
SHEET = dict(title="Honor Magic 9 Pro Max", image="a/back.png", badges=["a/honor_badge.png", "a/priceoye_badge.png"], rows=['6.8" Bright Display', "Snapdragon 8 Elite Extreme Gen 6", "200MP Main | 200MP Telephoto", "3.5x Zoom | ARRI Filters", "8000mAh Battery", "512GB Storage", "233g"], icons=["display", "chip", "camera", "camera", "battery", "storage", "dot"], price="Malaysia RM 5,999")
