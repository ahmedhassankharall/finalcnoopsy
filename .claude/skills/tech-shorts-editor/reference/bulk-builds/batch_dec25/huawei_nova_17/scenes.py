import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
PLATE = dict(kind="slats", top="#363B30", bottom="#11130E", tube=.90)
LEAK = lambda x, y, at=None, dark=True: P("Leak", y, 42, x=x, at=at, fill=WHITE if dark else INK, color=INK if dark else WHITE)
OLD = lambda t, x, y, at=None: P(t, y, 40, x=x, at=at, fill=INK, color=WHITE)
def LL(t, y, size, x0, at=None, mw=.6):
    """a line of text with a fixed left edge"""
    return X(lambda cv, q, ink: (lambda im: put(cv, wipe(im, q / .35), x0 + im.width / 2, y))(line(t, size, ink, mw)), at)
SCENES = [
 scene(128.63, "stage", "dark", [I("trio.png", 540, 700, sway=.3, w=880), B("NOVA 17 SERIES", 118, 180, LIME), P("*Launch date* confirm", 745, 78, at=130.4)]),
 scene(131.85, "full", "dark", [B("5 JANUARY", 210, 260, LIME, at=132.35), L("*China* mein launch", 400, 100, at=133.75), SHOT("poster.jpg", 540, 1180, 830, r=48, marks=[("row", 133.0, (366, 1646, 914, 1704))])]),
 scene(135.28, "stage", "lime", [L("Is series mein", 185, 104), B("KAUN SE PHONES?", 390, 210, at=136.9), P("aa sakte hain", 600, 88, at=137.8, fill=INK, color=LIME)], z=.05),
 scene(138.78, "stage", "pale", [SHOT("weibo.png", 540, 300, 940, r=36, crop=(0, 0, 1218, 646), marks=[("row", 139.7, (518, 130, 816, 174))]), L("Huawei ne sirf *date* batayi", 632, 84, at=139.4), P("*Colours* khaas honge", 755, 78, at=141.75)]),
 scene(152.48, "stage", "dark", [L("Baqi sab kuch", 175, 100), B("LEAKS", 385, 290, LIME, at=153.55), L("se *pata chala* hai", 595, 98, at=153.75)], z=.05),
 scene(154.55, "split", "pale", [MUL("n16.jpg", 486, 470, 760), OLD("Purana model: *Nova 16*", 486, 80)], cap=[("Leaks: *3 phones* honge", 155.9), ("1. Normal *Nova 17*", 157.0)]),
 scene(159.35, "split", "pale", [MUL("n16se.jpg", 486, 470, 760), OLD("Purana model: *Nova 16 SE*", 486, 80)], cap=[("2. Ek *sasta* model", 159.6), ("Naam *SE* ya *Air*", 160.95)]),
 scene(173.17, "stage", "lime", [L("Is saste model mein", 150, 88), L("*Huawei* ke har phone se", 275, 92, at=175.0), B("BARI BATTERY", 445, 230, at=176.3), P("Exact number *abhi nahi* aaya", 632, 78, at=177.5, fill=INK, color=LIME), P("Leak: *Fixed Focus Digital*", 756, 42, at=176.6, fill=WHITE, color=INK)], z=.05),
 scene(185.20, "full", "pale", [L("3. Sab se *dilchasp*", 165, 100, at=185.6), B("NOVA 17 VIEW", 380, 210, at=187.3), MUL("hand.jpg", 580, 1200, 1620)]),
 scene(189.57, "full", "dark", [L("Nova 17 View ki *body*", 165, 96), I("trio.png", 540, 1190, sway=.4, w=1000), P("Aam phones se *zyada chauri*", 1800, 84, at=190.3), *LINES([(192.15, [(735, 846), (735, 480), (640, 480)])]), L("*Camera design* alag", 390, 100, at=192.25)]),
 scene(194.16, "split", "pale", [MUL("hand.jpg", 540, 432, 1250)], cap=[("*Video* dekhne ke liye", 194.5), ("Aur *parhne* ke liye behtar", 195.35)]),
 scene(225.68, "stage", "dark", [L("Huawei ka apna *Kirin* chipset", 112, 84), L("Nova 17 aur SE", 245, 78, at=227.2), B("KIRIN 9010S", 358, 180, LIME, at=228.3), L("Nova 17 View", 512, 78, at=229.95), B("KIRIN 9015S", 625, 180, LIME, at=230.7), P("Leak: *Weibo blogger*", 757, 42, at=228.6, fill=WHITE, color=INK)]),
 scene(233.63, "stage", "lime", [L("Lene se *pehle*", 190, 104), B("YAAD RAKHEIN", 395, 220, at=235.4)], z=.05),
 scene(236.49, "stage", "dark", [L("Huawei ke phones mein", 180, 92), B("GOOGLE APPS", 385, 235, LIME, at=237.2), P("*Pehle se nahi* hotin", 600, 90, at=237.9)], z=.05),
 scene(239.36, "circle", "dark", [I("play.png", 230, 330, 239.4, w=230, sway=.3), LL("*Play Store*", 330, 120, 385, 239.9), I("gmail.png", 230, 640, 240.35, w=230, sway=.3), LL("*Gmail*", 640, 120, 385, 240.4), I("youtube.png", 230, 950, 240.8, w=230, sway=.3), LL("*YouTube*", 950, 120, 385, 240.85), P("*Roz* use karte hain?", 1210, 84, at=241.1)], cy=1620),
 scene(248.43, "stage", "pale", [L("Pehle *check* kar lein", 170, 98), B("ZAROORI APPS", 370, 220, at=249.5), L("chalti hain *ya nahi?*", 580, 98, at=250.85)], z=.05),
 scene(257.95, "stage", "dark", [L("Google apps ke *baghair*", 175, 92), B("USE KARENGE?", 380, 220, LIME, at=259.6), P("*Comment* karna", 605, 88, at=260.6)], z=.05),
]
SHEET = dict(title="Huawei Nova 17", image="a/trio.png", badges=["a/priceoye_badge.png"], rows=["Nova 17 | Kirin 9010S (leak)", "SE ya Air | Bari Battery (leak)", "Nova 17 View | Kirin 9015S (leak)", "View: Chauri Body", "Google Apps: Pehle Se Nahi", "China: 5 January 2027"], icons=["chip", "battery", "chip", "display", "dot", "dot"], price="Price: Confirm Nahi", note="")
