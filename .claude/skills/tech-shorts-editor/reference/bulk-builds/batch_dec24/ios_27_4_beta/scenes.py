import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
PLATE = dict(kind="slats", top="#363B30", bottom="#11130E", tube=.90)
SCENES = [
 scene(2.58, "stage", "black", [Z("lock.jpg", 540, 590, w=1010, feather=60), B("iOS 27.4", 125, 230, LIME), P("Pehla *beta* aa gaya", 735, 80, at=4.15)]),
 scene(9.59, "stage", "pale", [L("Is video mein *dekhein*", 145, 96), *CHECK([(10.8, "1", "Naye *features* kya hain?"), (11.95, "2", "Aap ko *kab* milenge?")], 345, 210, 104)]),
 scene(24.42, "stage", "lime", [L("Sab se bara feature", 200, 104), B("SIRI RECAP", 420, 230, at=25.2)], z=.05),
 scene(26.52, "circle", "dark", [L("*Din bhar ki baat* sunta hai", 120, 86, until=28.45), L("Choti si *summary* bana deta hai", 120, 82, at=28.5), SHOT("recap1.png", 540, 790, 830, r=2, marks=[("row", 29.2, (66, 408, 402, 516))])], cy=1630),
 scene(32.17, "split", "dark", [SHOT("recap2.png", 486, 424, 880, crop=(58, 272, 478, 640), r=40, sharp=90, marks=[("row", 33.55, (70, 290, 284, 366))])], cap=[("Meeting mein *4 kaam* tay hue", 33.55), ("Baad mein *summary* dekh lein", 35.65)]),
 scene(41.95, "stage", "pale", [L("*Apple* ke mutabiq", 155, 100), *CHECK([(43.0, False, "*Audio save* nahi hoti"), (44.9, True, "*Khud on* karna parta hai")], 360, 215, 108)]),
 scene(52.62, "split", "dark", [I("s12.png", 250, 385, 52.65, sway=.4, h=590), I("u4.png", 720, 385, 53.95, sway=.4, h=610), P("*Series 12*", 745, 64, x=250, at=53.75, mw=.36), P("*Ultra 4*", 745, 64, x=720, at=54.45, mw=.36)], cap=("Ye *Apple Watch* chahiye", 54.95)),
 scene(58.65, "circle", "dark", [L("Doosra feature", 115, 88, SOFT), B("SAFARI", 265, 230, LIME, at=59.4), SHOT("search.png", 540, 880, 700, r=56, bezel=14, marks=[("ring", 63.0, (34, 110, 410, 392))]), P("*Image search* aa gaya", 1330, 80, x=430, at=63.6, mw=.7)], cx=850, cy=1640),
 scene(70.46, "full", "pale", [L("Teesra feature", 130, 96), B("AI SEARCH", 290, 230, at=71.1), SHOT("ask_music.png", 285, 1040, 460, at=71.0, r=46, bezel=12), SHOT("ask_store.png", 795, 1040, 460, at=71.15, r=46, bezel=12), P("*Apple Music*", 1585, 60, x=285, at=71.95, mw=.42), P("*App Store*", 1585, 60, x=795, at=72.75, mw=.42), P("Abhi sirf *kuch users* ko mili", 1745, 78, at=75.1, fill=INK, color=LIME)]),
 scene(91.60, "circle", "dark", [L("*Siri* ki nayi voices", 105, 104, at=91.95), SHOT("voices.png", 540, 795, 730, crop=(70, 330, 790, 1440), r=52, bezel=12, marks=[("ring", 93.45, (232, 572, 640, 650)), ("ring", 93.6, (232, 822, 640, 900)), ("ring", 93.75, (232, 906, 640, 984))]), P("*3 aur* languages mein", 1330, 80, x=430, at=93.5, mw=.7)], cx=850, cy=1640),
 scene(95.24, "stage", "lime", [L("Update *kab* aaye gi?", 330, 108, at=95.3, until=96.95), L("*9to5Mac* ka andaza", 130, 96, at=96.98), B("JANUARY END", 300, 200, at=98.8), P("*YA*", 455, 66, at=99.65, fill=INK, color=LIME), B("FEBRUARY START", 610, 190, at=99.85)]),
 scene(105.95, "stage", "dark", [L("Lekin *Apple* ne abhi tak", 200, 92), B("DATE NAHI DI", 410, 220, LIME, at=106.95)], z=.05),
 scene(115.55, "stage", "pale", [L("*Mera mashwara*", 145, 104), M(False, 540, 335, 160, at=116.75), L("*Main iPhone* par beta", 520, 96, at=116.8), L("install *na karein*", 650, 96, at=117.75)]),
 scene(130.79, "stage", "dark", [B("1 MAHINA", 200, 240, LIME, at=130.85), L("ka *intezar* hai", 390, 104, at=131.4), P("Phir *final update* mil jaye gi", 600, 78, at=132.1)], z=.05),
 scene(140.82, "stage", "lime", [L("In mein se kaun sa *feature*", 200, 92, at=140.9), B("KAAM KA LAGA?", 410, 200, at=142.2), P("*Comment* karna", 625, 90, at=142.95, fill=INK, color=LIME)], z=.05),
]
