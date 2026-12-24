import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
import json
PLATE = dict(kind="slats", top="#363B30", bottom="#11130E", tube=.90)
WORDS = json.load(open("words.json"))
def MARK(name, phrase, t, dt=.22):
    """lime marker over the words of the article, line after line"""
    w = WORDS[name]; k = phrase.split(); i = next(i for i in range(len(w)) if [x[0].strip(".,") for x in w[i:i + len(k)]] == [x.strip(".,") for x in k]); rows = {}
    for x in w[i:i + len(k)]: rows.setdefault(x[2], []).append(x)
    return [("row", t + n * dt, (r[0][1] - 8, y - 2, r[-1][3] + 8, r[0][4] + 4)) for n, (y, r) in enumerate(sorted(rows.items()))]
CONCEPT = lambda x, y, at=None: P("Concept photo", y, 34, x=x, at=at, fill=INK, color=WHITE)
SCENES = [
 scene(148.11, "stage", "black", [Z("hand.jpg", 500, 520, w=1240, feather=50), B("iPhone 20 PRO", 118, 190, LIME), CONCEPT(890, 330), P("*Nayi report* aa gayi", 742, 78, at=150.05)]),
 scene(151.40, "stage", "lime", [L("Apple ka *sab se bara plan*", 200, 92, at=151.45), B("CHOTA HO GAYA", 415, 210, at=153.7)], z=.05),
 scene(159.10, "stage", "pale", [L("Is video mein *dekhein*", 145, 96), *CHECK([(160.3, "1", "*Pehle plan* kya tha?"), (161.5, "2", "*Ab phone* kaisa hoga?")], 345, 210, 104)]),
 scene(169.91, "full", "black", [Z("colors.jpg", 540, 1080, w=1960, feather=60), B("2027", 230, 380, LIME, at=170.05), L("iPhone ke *20 saal*", 465, 112, at=171.05), P("Apple ka *khaas iPhone*", 1640, 90, at=173.85)]),
 scene(175.86, "full", "black", [Z("burg.jpg", 540, 1250, w=1130, feather=40), L("*Mark Gurman* ke mutabiq", 160, 92), P("Pehla *plan*", 300, 76, at=178.0), *LINES([(179.6, [(172, 1330), (172, 560), (300, 560)])]), L("*Metal* ke hisse", 560, 88, x=640, at=179.75, mw=.56), P("Kuch *glass* ke banane the", 1770, 84, at=181.4)]),
 scene(183.15, "stage", "pale", [L("Masla: glass ke *hisse*", 190, 96, at=183.25), B("KAISE JOREIN?", 405, 220, at=185.6)], z=.05),
 scene(196.64, "split", "dark", [SHOT("q0.png", 486, 265, 890, r=36, marks=MARK("q0", "Screws may have caused the glass on", 198.0) + MARK("q0", "crack during assembly", 199.0)), B("GLASS TOOTA", 610, 190, LIME, x=486, at=199.1, mw=.82)], cap=[("MacRumors: *Gurman ka ishara*", 197.2), ("Is liye design *chhor diya*", 200.5)]),
 scene(208.72, "full", "black", [Z("hand.jpg", 460, 1290, w=2100, feather=60), SHOT("q1a.png", 540, 290, 980, r=36, marks=MARK("q1a", "narrow strip of metal between the front and rear glass panels", 211.4)), P("Source: *MacRumors*", 500, 48, fill=INK, color=WHITE), *LINES([(212.1, [(287, 930), (287, 700), (420, 700)])]), L("*Metal* ki patli strip", 700, 84, x=745, at=212.1, mw=.54), CONCEPT(880, 1800)]),
 scene(213.73, "split", "dark", [Z("front.jpg", 486, 432, w=1000), CONCEPT(815, 62)], cap=[("Screen ke *bezels*", 214.7), ("*Mushkil se* nazar aayenge", 216.4)]),
 scene(222.83, "stage", "pale", [SHOT("q1b.png", 540, 335, 960, r=36, marks=MARK("q1b", "glass curving over the top bottom and sides", 223.5)), P("Aaj ke iPhone se *kaafi alag*", 690, 74, at=226.0)]),
 scene(232.47, "stage", "lime", [L("iPhone 20 Pro aur *Pro Max*", 190, 88), B("SEPTEMBER 2027", 400, 210, at=233.95), P("aane ki *umeed* hai", 605, 82, at=235.1, fill=INK, color=LIME)], z=.05),
 scene(235.92, "stage", "dark", [L("Yaad rakhein", 180, 100), B("SIRF REPORTS", 385, 220, LIME, at=237.35), P("*Apple* ne confirm nahi kiya", 595, 80, at=238.7)], z=.05),
 scene(256.34, "stage", "pale", [L("*Mere khayal* mein", 145, 104), *CHECK([(258.3, True, "Dekhne mein *acha*"), (260.25, False, "Girne par *toot* jaye ga")], 355, 210, 104)]),
 scene(268.43, "stage", "dark", [B("GLASS", 155, 230, LIME, at=268.5), P("*YA*", 330, 70, at=270.0), B("METAL?", 485, 220, WHITE, at=270.1), P("*Comment* karna", 705, 82, at=270.7)], z=.05),
]
