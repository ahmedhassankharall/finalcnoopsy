import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
import json
PLATE = dict(kind="slats", top="#34392F", bottom="#10120D", tube=.90)
WORDS = json.load(open("words.json"))
def MARK(name, phrase, t, dt=.22):
    """lime marker over the words of the article, line after line"""
    w = WORDS[name]; k = phrase.split(); i = next(i for i in range(len(w)) if [x[0].strip(".,") for x in w[i:i + len(k)]] == [x.strip(".,") for x in k]); rows = {}
    for x in w[i:i + len(k)]: rows.setdefault(x[2], []).append(x)
    return [("row", t + n * dt, (r[0][1] - 8, y - 2, r[-1][3] + 8, r[0][4] + 4)) for n, (y, r) in enumerate(sorted(rows.items()))]
SCENES = [
 scene(2.10, "stage", "dark", [I("open.png", 540, 830, sway=.3, h=1130), B("iPHONE DUO 2", 118, 190, LIME), P("Picture: *iPhone Duo*", 236, 36, x=835, fill=WHITE, color=INK), P("*Pehli* bari leaks", 745, 82, at=3.24)]),
 scene(4.62, "stage", "pale", [L("Kya *badal* raha hai?", 145, 98), *CHECK([(5.25, "1", "*Camera* ka design"), (6.3, "2", "*Hinge*")], 355, 215, 112)]),
 scene(12.49, "stage", "dark", [L("Is video mein *dekhein*", 145, 96), *CHECK([(13.7, "1", "*Leaks* kya kehti hain?"), (15.1, "2", "Kitna *yaqeen* karein?")], 355, 215, 104)]),
 scene(21.30, "full", "dark", [L("Pehle *camere* ki baat", 170, 100), L("Abhi wale *iPhone Duo* mein", 330, 84, at=23.1), B("2 CAMERE", 530, 270, LIME, at=24.3), I("cam.png", 730, 1605, sway=0, rise=120, w=1500, sh=False), *LINES([(25.6, [(363, 1683), (363, 1060)]), (25.8, [(822, 1683), (822, 1060)])]), P("*48MP*", 990, 110, x=363, at=25.65), P("*48MP*", 990, 110, x=822, at=25.85)]),
 scene(27.40, "full", "black", [Z("pro.jpg", 540, 960, w=1080, feather=0, zoom=.03), L("*Leak:* Duo 2 ka camera", 160, 94), B("18 PRO JAISA", 330, 220, LIME, at=30.0), P("*Bara* camera hissa", 520, 88, at=30.5), P("Picture: *iPhone 18 Pro*", 1840, 38, fill=WHITE, color=INK)]),
 scene(36.07, "stage", "dark", [L("Logon ko lag raha hai", 150, 88), B("TELEPHOTO?", 335, 235, LIME, at=38.75), L("Yani *teesra camera*", 520, 92, at=38.2), P("Leaker ne *confirm nahi* kiya", 690, 76, at=41.15)], z=.05),
 scene(42.69, "full", "dark", [L("*Mark Gurman* (Bloomberg)", 150, 88), SHOT("q0.png", 540, 400, 980, r=36, marks=MARK("q0", "Mark Gurman", 43.45) + MARK("q0", "dedicated Telephoto lens", 46.05) + MARK("q0", "future Duo models", 46.75)), P("Source: *iGeeksBlog*", 610, 44, fill=INK, color=WHITE), P("Shayad *3rd generation* tak", 770, 84, at=48.1), I("open.png", 540, 1560, sway=.4, h=1330), P("Picture: *iPhone Duo*", 1845, 38, fill=INK, color=WHITE)]),
 scene(60.92, "full", "dark", [L("Doosri tabdeeli", 170, 100), B("HINGE", 360, 290, LIME, at=61.6), P("Leak: *Fixed Focus Digital*", 548, 42, at=61.9, fill=WHITE, color=INK), I("laptop.png", 540, 1010, sway=0, w=1040), *LINES([(63.2, [(971, 1228), (971, 1545), (900, 1545)])]), L("Yahan se *fold* hota hai", 1545, 84, x=470, at=63.3, mw=.76), P("Apple ne *badal diya* hai", 1740, 88, at=65.6)]),
 scene(66.79, "stage", "lime", [L("Ye *nahi bataya* ke", 185, 100), B("NAYA KYA HAI?", 390, 225, at=68.05)], z=.05),
 scene(74.60, "stage", "dark", [B("KITNA YAQEEN?", 155, 205, LIME, at=74.75), L("Ye leak kis ki hai?", 330, 88, at=75.8), P("*Fixed Focus Digital*", 480, 92, at=76.26), L("Ek *Chinese* leaker", 630, 88, at=77.6)], z=.05),
 scene(79.39, "circle", "dark", [L("Phone abhi hai", 165, 100), B("PROTOTYPE", 345, 230, LIME, at=79.78), L("Final design *alag*", 530, 96, at=81.04), L("bhi *ho sakta* hai", 650, 96, at=82.4), I("closed.png", 360, 1210, 79.4, sway=.4, h=920), P("Picture: *iPhone Duo*", 1735, 38, x=360, fill=WHITE, color=INK)], cy=1620),
 scene(89.90, "stage", "lime", [L("*Launch* ki umeed", 180, 100), B("2027", 385, 300, at=90.4), P("ke *end* tak", 610, 92, at=91.09, fill=INK, color=LIME)], z=.05),
 scene(92.09, "split", "pale", [I("open.png", 486, 660, sway=.3, h=1080)], cap=[("Abhi *iPhone Duo* lena hai?", 92.6), ("Faisla *na badlein*", 95.65)]),
 scene(97.26, "stage", "pale", [L("*Zoom camera* lazmi chahiye?", 170, 88), B("INTEZAAR KAREIN", 380, 210, at=99.65), P("*Samajhdari* hai", 600, 90, at=100.38)], z=.05),
 scene(106.68, "stage", "dark", [L("*Foldable* iPhone", 175, 108), B("LENA HAI?", 385, 270, LIME, at=108.45), P("*Comment* karna", 610, 90, at=109.85)], z=.05),
]
