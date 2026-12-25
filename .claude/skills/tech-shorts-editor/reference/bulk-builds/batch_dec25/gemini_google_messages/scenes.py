import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL, STEPS
PLATE = dict(kind="slats", top="#34392F", bottom="#10120D", tube=.90)
def LL(t, y, size, x0, at=None, mw=.6):
    """a line of text with a fixed left edge"""
    return X(lambda cv, q, ink: (lambda im: put(cv, wipe(im, q / .35), x0 + im.width / 2, y))(line(t, size, ink, mw)), at)
SCENES = [
 scene(115.88, "stage", "dark", [B("GEMINI + MESSAGES", 118, 160, LIME), I("gemini.png", 330, 430, w=330, sway=.5), I("messages.png", 750, 430, 115.95, w=330, sway=.5), L("*+*", 430, 150), P("*Purani chats* mein search", 725, 82, at=117.5)]),
 scene(120.84, "stage", "pale", [L("Is video mein *dekhein*", 145, 96), *CHECK([(122.0, "1", "Kaise *kaam* karta hai?"), (123.5, "2", "*On* kaise karna hai?")], 355, 215, 104)]),
 scene(133.63, "split", "pale", [SHOT("chat.png", 486, 452, 640, r=40, crop=(0, 0, 912, 1060))], cap=[("2 hafte pehle ka *address*", 134.9), ("Ab *scroll* ki zaroorat nahi", 137.95)]),
 scene(139.06, "circle", "dark", [L("*Gemini* se poochein", 135, 100), P("“*Dost* ne kaun sa", 268, 78, at=140.5), P("*address* bheja tha?”", 408, 78, at=141.2), SHOT("gm1.png", 330, 1150, 590, r=44, crop=(0, 430, 903, 1884)), P("Chat mein se", 900, 50, x=845, at=143.2, fill=INK, color=WHITE), P("*dhoond* dega", 1005, 54, x=845, at=143.6)], cx=845, cy=1640),
 scene(145.02, "stage", "lime", [L("Aap ye bhi *pooch sakte* hain", 145, 88), *CHECK([(145.5, True, "*Flight* ki details"), (147.1, True, "Lambi chat ki *summary*")], 355, 215, 104)]),
 scene(161.52, "full", "dark", [L("Aur bhi *kaam ki baat*", 180, 100), B("DOOSRI APPS", 390, 230, LIME, at=162.9), L("ke saath *mil kar* kaam", 590, 98, at=163.8), *[I(n, x, y, t, w=250, sway=.4) for n, x, y, t in (("gmail.png", 210, 900, 161.6), ("calendar.png", 540, 900, 161.75), ("photos.png", 870, 900, 161.9), ("maps.png", 375, 1230, 162.05), ("youtube.png", 705, 1230, 162.2))], P("*Google* apps", 1560, 100, at=163.3)]),
 scene(165.00, "stage", "pale", [L("Bas *keh dein*", 145, 100), P("“*Appointment* ka time dhoondo”", 330, 72, at=166.7), P("“Is ka *reminder* laga do”", 500, 78, at=168.45, fill=INK, color=LIME)], z=.05),
 scene(179.02, "full", "dark", [L("*On* karne ka tareeqa", 150, 100), I("gemini.png", 540, 1000, w=460, sway=.5, until=180.7), *STEPS([(180.7, "*Gemini* app kholein", SHOT("gm1.png", 540, 1130, 700, r=44)), (181.75, "*Menu* mein jayein", SHOT("gm1.png", 540, 1130, 980, r=44, crop=(0, 0, 903, 1290), marks=[("ring", 181.9, (62, 45, 172, 140))])), (182.7, "*Customize*", SHOT("gm2.png", 540, 1130, 980, r=44, crop=(0, 0, 909, 1290), marks=[("ring", 182.9, (24, 470, 372, 588))])), (183.5, "*Connectors*", SHOT("gm3.png", 540, 1130, 980, r=44, crop=(0, 0, 912, 1290), marks=[("ring", 183.7, (262, 140, 536, 266))])), (184.7, "*Google Messages* connect", SHOT("c1.jpg", 540, 1130, 940, r=44, crop=(0, 0, 1280, 1704)))], 300, 84)]),
 scene(191.86, "stage", "pale", [L("Chats *sync* hone mein", 180, 98), B("KUCH GHANTE", 385, 230, at=193.7), P("lag sakte hain", 600, 90, at=194.1)], z=.05),
 scene(201.31, "stage", "dark", [L("Ek baat *yaad rakhein*", 130, 92), *CHECK([(203.0, "1", "Abhi *beta* mein hai"), (204.0, "2", "Sirf *English* mein"), (205.5, "3", "*Android 17* flagship")], 310, 165, 98)]),
 scene(212.52, "split", "pale", [SHOT("c2.jpg", 486, 420, 920, r=36, crop=(40, 20, 1260, 592), marks=[("row", 214.3, (68, 52, 1246, 103)), ("row", 214.55, (68, 105, 1200, 156))])], cap=[("*Google* ka kehna hai", 213.3), ("Messages *private* rehte hain", 214.7)]),
 scene(215.45, "stage", "lime", [L("Chats mein *bank* details", 150, 90), L("ya *password* hain?", 268, 90, at=217.2), B("SOCH LEIN", 445, 260, at=219.55), P("On karne se *pehle*", 655, 86, at=219.0, fill=INK, color=LIME)], z=.05),
 scene(225.75, "stage", "dark", [L("Kya *Gemini* ko", 170, 104), B("CHATS PARHNE", 330, 210, LIME, at=227.3), B("DENGE?", 510, 210, LIME, at=227.8), P("*Comment* karna", 705, 84, at=228.85)], z=.05),
]
