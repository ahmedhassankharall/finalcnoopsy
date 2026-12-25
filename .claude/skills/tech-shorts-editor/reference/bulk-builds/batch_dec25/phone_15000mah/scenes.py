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
def AT(parts, dx, dy, size=(972, 864)):
    """draw parts made for the split panel somewhere on the full screen"""
    def one(p):
        def g(cv, q, ink): t = Image.new("RGBA", size, (0, 0, 0, 0)); p.draw(t, q, ink); cv.alpha_composite(t, (dx, dy))
        return X(g, p.at, p.until)
    return [one(p) for p in parts]
SCENES = [
 scene(521.37, "stage", "black", [Z("realme_wide.jpg", 540, 480, w=1080, feather=46), B("15,000mAh PHONE", 112, 165, LIME), P("Realme concept", 236, 36, x=880, fill=WHITE, color=INK), P("Leak: *2027* mein aa sakta hai", 752, 74, at=523.73)]),
 scene(525.11, "stage", "pale", [L("Ye kis ki baat hai?", 145, 96), *CHECK([(525.65, False, "*Power bank*"), (526.85, True, "*Phone* ki battery")], 355, 215, 112)]),
 scene(534.49, "stage", "dark", [L("Is video mein *dekhein*", 145, 96), *CHECK([(535.5, "1", "*Leak* kya kehti hai?"), (536.75, "2", "Lena *theek* hoga?")], 355, 215, 108)]),
 scene(541.14, "split", "pale", [SHOT("q0.png", 486, 360, 900, r=36, marks=MARK("q0", "Digital Chat Station", 541.65) + MARK("q0", "about 15,000mAh", 543.3)), P("Source: *Android Authority*", 600, 46, x=486, fill=INK, color=WHITE)], cap=[("Leak: *Digital Chat Station*", 541.7), ("Chinese phones ke *mashhoor* leaker", 543.6)]),
 scene(545.69, "full", "dark", [L("Company ka *naam nahi* bataya", 165, 88, at=545.9), SHOT("q1.png", 540, 420, 980, r=36, marks=MARK("q1", "hasn’t named the manufacturer", 546.7) + MARK("q1", "points to vivo", 548.7)), P("Source: *Android Authority*", 630, 46, fill=INK, color=WHITE), L("*Ishara* is taraf", 860, 110, at=548.61), I("vivo_badge.png", 540, 1290, 549.0, w=600, sway=.5)]),
 scene(554.78, "stage", "lime", [L("*Pichle mahine* kaha tha", 180, 92, at=554.9), B("11,970mAh", 385, 250, at=556.7), P("*Vivo* ki battery", 600, 92, at=558.1, fill=INK, color=LIME), P("Leak: *Digital Chat Station*", 740, 42, at=557.2, fill=WHITE, color=INK)], z=.05),
 scene(559.46, "full", "black", [L("Ye *number* samajh lein", 150, 98), Z("s26u.jpg", 540, 640, 559.6, w=820, feather=10, zoom=.02), *AT(BARS([(562.75, "Galaxy S26 Ultra", "5,000mAh", .34, False), (564.8, "Naya phone (leak)", "15,000mAh", 1.0, True)]), 54, 900), P("*3 guna* bari battery", 1790, 96, at=565.4)]),
 scene(575.64, "stage", "pale", [L("Is ka *matlab* ye nahi ke", 112, 80), L("phone *3 guna* chalega", 215, 88, at=577.1), *CHECK([(578.9, "1", "*Screen*"), (579.45, "2", "*Chipset*"), (579.95, "3", "*Software*")], 360, 140, 92), P("ye bhi battery *kharch* karte hain", 768, 62, at=580.5)]),
 scene(588.98, "stage", "dark", [L("Vivo *akela nahi* hai", 135, 100), I("honor_badge.png", 225, 385, 590.3, w=250, sway=.5), L("*Honor* bhi", 322, 96, x=700, at=590.4, mw=.56), L("*15,000mAh* par", 447, 84, x=700, at=591.6, mw=.56), P("*2027* ke liye kaam", 628, 84, at=593.0), P("Leak", 752, 42, at=591.9, fill=WHITE, color=INK)], z=.05),
 scene(593.96, "full", "black", [L("*Realme* ka concept phone", 170, 94), Z("realme_wide.jpg", 540, 580, w=1080, feather=46), SHOT("realme_hand.jpg", 540, 1230, 960, r=40, at=594.9), P("*Pehle* dikha chuka hai", 1700, 92, at=595.6)]),
 scene(612.93, "stage", "lime", [L("*2 sawal* abhi baqi", 175, 100, at=613.2), B("KITNA MOTA?", 385, 230, at=615.2), P("aur kitna *bhaari*", 600, 92, at=615.85, fill=INK, color=LIME)], z=.05),
 scene(617.28, "stage", "dark", [L("Kya *China se bahar*", 175, 100), B("AAYEGA?", 385, 270, LIME, at=619.1), P("*Jahaz* ke rules sakht hain", 610, 80, at=620.7)], z=.05),
 scene(631.04, "stage", "pale", [L("In ke liye *zabardast*", 145, 98), *CHECK([(632.05, True, "*Travel* karne wale"), (632.95, True, "*Delivery* wale")], 355, 215, 112)]),
 scene(635.93, "stage", "lime", [L("*Baqi* logon ke liye", 175, 100), B("7000-8000", 385, 240, at=636.7), P("*mAh* bhi kaafi hai", 600, 92, at=637.7, fill=INK, color=LIME)], z=.05),
 scene(643.91, "stage", "dark", [L("*15,000mAh* battery", 160, 104), L("ke liye thora", 310, 92, at=646.0), B("MOTA PHONE?", 485, 215, LIME, at=646.35), P("*Comment* karna", 700, 84, at=647.9)], z=.05),
]
