import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
PLATE = dict(kind="slats", top="#34392F", bottom="#10120D", tube=.90)
UPDATE = lambda t, y, at, size=70: P("*Update:* " + t, y, size, at=at, fill=WHITE, color=INK)      # news of 24 December, after the recording
SCENES = [
 scene(268.06, "stage", "black", [Z("teaser.jpg", 540, 470, w=1060, feather=50), B("NAYA NOTHING PHONE", 112, 150, LIME), P("India: *25,000 rupay* se kam", 748, 74, at=271.25)]),
 scene(273.88, "stage", "lime", [L("Baqi *markets* ka?", 185, 100), B("PATA NAHI", 390, 260, at=274.9)], z=.05),
 scene(276.22, "stage", "pale", [L("Is video mein *dekhein*", 145, 96), *CHECK([(277.6, "1", "Kya *mil sakta* hai?"), (278.55, "2", "Kya *kam* hoga?")], 355, 215, 108)]),
 scene(287.50, "split", "pale", [SHOT("leak.png", 486, 432, 930, r=32, marks=[("row", 288.6, (24, 114, 1030, 164)), ("row", 289.6, (24, 210, 784, 260))])], cap=[("Khabar: *Yogesh Brar*", 288.0), ("India ke *mashhoor* tipster", 289.2)]),
 scene(296.94, "stage", "dark", [L("Launch *kab*?", 140, 104), *CHECK([(297.9, "1", "*Isi saal* ke end tak"), (300.55, "2", "Ya *2027* ka start")], 325, 180, 100), UPDATE("28 December (India)", 700, 299.6)]),
 scene(302.95, "stage", "lime", [L("Naam ho sakta hai", 165, 98), B("PHONE 5a LITE", 350, 215, at=303.45), UPDATE("Phone (4c)", 590, 304.1, 84)], z=.05),
 scene(315.35, "stage", "dark", [L("Naya model *A036*", 150, 100), P("*Online database* mein dikha", 340, 80, at=317.5, until=319.5), B('6.67"', 360, 290, LIME, at=319.6), P("*120Hz* screen", 590, 96, at=320.85), P("Leak", 738, 42, at=320.0, fill=WHITE, color=INK)], z=.05),
 scene(322.71, "full", "black", [L("*A036* ki details", 150, 98), B("5,200mAh", 345, 250, LIME, at=322.8), L("battery", 500, 100, at=323.9), P("Leak", 505, 42, x=880, at=323.3, fill=WHITE, color=INK), Z("teaser.jpg", 540, 1010, w=1500, feather=60), P("Picture: *Phone (4c)*", 700, 36, x=235, fill=WHITE, color=INK), B("50MP", 1530, 290, LIME, at=324.7), L("main camera", 1710, 104, at=325.75)]),
 scene(327.85, "circle", "dark", [L("*Dimensity 6300* series", 132, 96, at=328.4), P("Leak", 260, 42, at=329.2, fill=WHITE, color=INK), I("chip.png", 540, 670, 328.0, w=720, sway=.5), P("*Rozana* ke kaam ke liye theek", 1170, 74, at=330.3)], cy=1620),
 scene(332.37, "stage", "pale", [L("*2 cheezein* pasand nahi aayi", 145, 84, at=332.6), B("4GB RAM", 355, 270, at=335.35), P("Aaj ke hisaab se *kam*", 590, 86, at=336.95), P("Leak", 740, 42, at=335.8, fill=INK, color=WHITE)], z=.05),
 scene(338.55, "stage", "dark", [L("Zyada *apps* kholne par", 175, 94), B("PHONE SLOW", 385, 230, LIME, at=339.75), P("ho *sakta* hai", 600, 92, at=340.3)], z=.05),
 scene(352.47, "stage", "lime", [L("Doosri cheez: *screen*", 175, 98), B("SIRF HD+", 385, 280, at=353.35), P("*Full HD* nahi", 605, 96, at=354.2, fill=INK, color=LIME), P("Leak", 754, 42, at=353.7, fill=WHITE, color=INK)], z=.05),
 scene(355.05, "stage", "dark", [L("Ek baat *clear* kar dun", 165, 94), B("PAKKA NAHI", 360, 240, LIME, at=356.6), L("ke *A036* hi wo phone hai", 545, 86, at=357.4), P("jis ki baat *Yogesh Brar* kar rahe hain", 700, 60, at=359.9)], z=.05),
 scene(362.10, "full", "black", [L("Nothing ne *confirm* nahi kiya tha", 150, 80), SHOT("xpost.png", 540, 850, 1000, r=40, marks=[("row", 362.7, (14, 52, 172, 98)), ("row", 362.95, (14, 132, 196, 178))]), UPDATE("ab confirm hai", 1500, 362.6, 96)]),
 scene(364.20, "full", "pale", [L("*Mere khayal* mein", 150, 96), B("DESIGN", 345, 240, at=365.55), L("to sab ko *pasand* aata hai", 510, 88, at=366.0), I("p4a_blue.png", 250, 1130, 364.6, h=900, sway=.4), I("p4a_white.png", 540, 1130, 364.8, h=980, sway=.4), I("p4a_pink.png", 830, 1130, 365.0, h=900, sway=.4), P("Nothing Phone (4a)", 1680, 48, fill=INK, color=WHITE), P("Lekin log *RAM aur screen* bhi dekhte hain", 1800, 66, at=368.2)]),
 scene(380.23, "stage", "lime", [L("Agar *4GB RAM* sach nikli", 175, 88), B("BECHNA MUSHKIL", 380, 210, at=382.2), P("ho *jaye* ga", 595, 90, at=382.7, fill=INK, color=LIME)], z=.05),
 scene(386.61, "stage", "dark", [L("*Design* ke liye", 165, 104), B("KAM RAM?", 365, 280, LIME, at=387.6), L("phone *lenge ya nahi*?", 565, 92, at=388.4), P("*Comment* karna", 712, 84, at=389.9)], z=.05),
]
SHEET = dict(title="Nothing A036 (leak)", image="a/teaser_card.png", badges=["a/priceoye_badge.png"], rows=['6.67" HD+ | 120Hz', "Dimensity 6300", "4GB RAM", "5200mAh Battery", "50MP Main Camera", "Phone (4c) India: 28 December"], icons=["display", "chip", "storage", "battery", "camera", "dot"], price="India: Rs 25,000 se kam")
