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
TAG = lambda t, x, y, at=None: P(t, y, 38, x=x, at=at, fill=INK, color=WHITE)            # says which real phone the picture shows
SCENES = [
 scene(661.33, "stage", "dark", [I("rear.png", 540, 900, sway=.3, w=520), B("OPPO RENO 18 PRO", 118, 160, LIME), P("Picture: *Reno 17*", 236, 34, x=895, fill=WHITE, color=INK), P("*Leaks* aa gayi hain", 745, 82, at=662.2)]),
 scene(663.17, "stage", "lime", [L("Is baar OPPO ka *phone*", 180, 92), B("CHOTA", 355, 270, at=664.2), P("lekin *chaura*", 580, 110, at=664.75, fill=INK, color=LIME)], z=.05),
 scene(666.62, "stage", "pale", [L("Is video mein *dekhein*", 175, 98), B("KYA KYA HOGA?", 385, 215, at=667.85)], z=.05),
 scene(689.05, "full", "dark", [L("Sab se alag: *screen*", 150, 98), B('6.35"', 340, 280, LIME, at=693.75), P("Leak", 540, 42, at=693.9, fill=WHITE, color=INK), I("front17.png", 262, 1140, sway=.3, h=980), P("*Lambe* phones", 1745, 56, x=262, at=691.25), I("xview.png", 795, 1181, 692.6, h=898, sway=.3), P("*Chaura* phone", 1745, 56, x=795, at=692.8)]),
 scene(700.58, "stage", "dark", [L("Screen ka *shape*", 175, 100), B("16:9", 370, 340, LIME, at=701.0), P("Leak", 748, 42, at=701.5, fill=WHITE, color=INK), P("*Purane phones* jaisa", 612, 90, at=702.95)], z=.05),
 scene(704.88, "full", "pale", [L("*Faida* kya hai?", 150, 104), I("youtube.png", 540, 370, 705.9, w=250, sway=.4), MUL("land.jpg", 585, 1010, 1600), TAG("Misaal: *Huawei Nova 17 View*", 540, 610), B("POORI SCREEN", 1560, 210, at=706.7), P("Side par *kaali patti nahi*", 1760, 88, at=708.6)]),
 scene(716.80, "full", "dark", [L("*Main camera*", 150, 104), B("200MP", 350, 330, LIME, at=719.0), P("*Gimbal* jaisi stabilisation", 590, 84, at=720.8), P("Chalte hue video *kam hilegi*", 745, 80, at=723.2, fill=INK, color=LIME), P("Leak", 885, 42, at=719.4, fill=WHITE, color=INK), I("cam.png", 555, 1420, sway=0, w=1260), TAG("Picture: *Reno 17*", 540, 1820)]),
 scene(730.39, "stage", "dark", [L("Baqi *cameras*", 135, 98), *CHECK([(730.75, "1", "*50MP* telephoto"), (732.35, "2", "*Ultrawide* camera"), (734.1, "3", "*68MP* front")], 310, 165, 104)]),
 scene(746.70, "circle", "dark", [L("*Dimensity 8600*", 132, 112, at=747.6), I("chip.png", 540, 660, w=780, sway=.4), P("*3nm* par bana hoga", 1170, 92, at=750.05), P("Leak", 264, 42, at=748.3, fill=WHITE, color=INK)], cy=1620),
 scene(751.48, "stage", "pale", [L("*RAM* aur storage", 150, 98), *CHECK([(751.8, "1", "RAM *16GB* tak"), (753.2, "2", "Storage *512GB* tak")], 345, 205, 108), P("Leak", 720, 42, at=752.2, fill=INK, color=WHITE)]),
 scene(760.10, "stage", "dark", [B("BATTERY?", 170, 260, LIME, at=760.3), L("Abhi kuch *pata nahi*", 385, 96, at=761.05), P("Sab se *bara sawal*", 570, 96, at=763.6)], z=.05),
 scene(769.24, "split", "pale", [SHOT("q0.png", 486, 400, 920, r=36, marks=MARK("q0", "Debayan Roy", 776.5) + MARK("q0", "Oppo Reno 18 Pro", 777.4)), TAG("Source: *Digit*", 486, 690)], cap=[("Leak: *Debayan Roy*", 776.5), ("China: *May ya June 2027*", 778.85)]),
 scene(781.35, "stage", "lime", [L("OPPO ne abhi", 175, 104), B("CONFIRM NAHI", 385, 225, at=782.35), P("*Naam* bhi badal sakta hai", 600, 84, at=784.2, fill=INK, color=LIME)], z=.05),
 scene(802.83, "full", "pale", [L("Is ki *shape* sab se", 150, 98), B("INTERESTING", 340, 220, at=804.2), P("*Chote phones* bohat kam hain", 530, 80, at=805.4), MUL("wide.jpg", 640, 1317, 1072), TAG("Misaal: *Huawei Pura X View*", 540, 1850)]),
 scene(811.45, "stage", "dark", [B("LAMBA", 150, 220, LIME), P("*YA*", 320, 70, at=813.2), B("CHAURA?", 475, 230, WHITE, at=813.4), P("*Comment* karna", 700, 84, at=813.9)], z=.05),
]
SHEET = dict(title="OPPO Reno 18 Pro (leak)", image="a/oppo.png", badges=["a/priceoye_badge.png"], rows=['6.35" Screen | 16:9', "Dimensity 8600 | 3nm", "200MP Main Camera", "50MP Telephoto | Ultrawide", "68MP Front Camera", "16GB RAM | 512GB tak", "China: May ya June 2027"], icons=["display", "chip", "camera", "camera", "camera", "storage", "dot"], price="Price: Confirm Nahi", note="")
