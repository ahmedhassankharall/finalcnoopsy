import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
PLATE = dict(kind="slats", top="#34392F", bottom="#10120D", tube=.90)
SCENES = [
 scene(234.25, "stage", "black", [Z("spk.jpg", 540, 480, w=1040, feather=60), B("GEMINI FOR HOME", 118, 170, LIME), P("Ghar ki baatein *yaad* rakhega", 745, 74, at=236.8)]),
 scene(238.61, "stage", "lime", [L("Is video mein", 170, 100), B("3 FEATURES", 350, 250, at=239.6), P("*Sab se kaam* ke", 560, 92, at=239.95, fill=INK, color=LIME)], z=.05),
 scene(251.53, "circle", "dark", [L("1. *Yaad rakhna*", 150, 116, at=251.6), P("“*Passport* almari ke", 330, 82, at=254.7), P("upar wale *drawer* mein hai”", 465, 82, at=255.6), SHOT("spk.jpg", 540, 930, 940, r=48, crop=(130, 0, 1474, 800), zoom=.04), L("Google ko *bata dein*", 1390, 84, x=400, at=253.9, mw=.6)], cy=1650),
 scene(257.42, "stage", "pale", [L("Kuch *mahine baad*", 150, 100), P("“*Passport* kahan hai?”", 330, 88, at=258.7), B("BATA DEGA", 520, 220, at=260.3), P("Filhal sirf *America* mein", 708, 64, at=260.75, fill=INK, color=LIME)], z=.05),
 scene(266.95, "split", "pale", [SHOT("home3.png", 486, 420, 900, r=36, crop=(0, 462, 712, 1030))], cap=[("2. *Automation*", 267.55), ("Pehle *khud* banani parti thi", 269.4), ("Kaafi *mushkil* kaam tha", 271.15)]),
 scene(277.86, "stage", "dark", [I("home.png", 540, 260, w=300, sway=.5), B("HELP ME CREATE", 520, 200, LIME, at=279.2), P("par *tap* karein", 690, 90, at=280.1)], z=.05),
 scene(281.29, "full", "dark", [L("Bas baat *likh dein*", 150, 100), P("“*Raat 11 baje* saari lights", 320, 82, at=282.3), P("*band* kar do”", 455, 82, at=283.6), SHOT("prompt.png", 540, 960, 940, r=78, zoom=.04), P("Baaki setting *Gemini* khud", 1500, 84, at=284.25), L("banata hai", 1640, 92, at=285.3)]),
 scene(304.61, "stage", "black", [Z("cam.jpg", 540, 500, w=1000, feather=60), B("3. CAMERA", 118, 200, LIME, at=304.7), P("Ghar mein *security camera*", 745, 78, at=306.3)]),
 scene(308.45, "full", "dark", [L("“Aaj mera *kutta*", 140, 96, at=308.5), L("kya kar raha tha?”", 260, 96, at=309.6), I("plants.png", 540, 1050, sway=.3, h=1350), P("*Footage* mein se dhoond dega", 1800, 82, at=311.4)]),
 scene(317.24, "stage", "lime", [L("Ye wala feature *abhi*", 185, 98), B("SIRF AMERICA", 390, 230, at=318.4), P("mein hai", 600, 92, at=318.6, fill=INK, color=LIME)], z=.05),
 scene(320.13, "stage", "dark", [L("Ab *zaroori* baat", 150, 100), B("FREE NAHI", 340, 250, LIME, at=324.75), L("Subscription chahiye:", 530, 80, at=325.35), P("*Google Home Premium*", 660, 86, at=325.94)], z=.05),
 scene(341.61, "full", "black", [Z("intro.jpg", 540, 330, w=1080, feather=30), L("*Early access* ab yahan bhi", 720, 88, at=342.6), *CHECK([(343.35, True, "*India*"), (343.8, True, "*Brazil*"), (344.2, True, "*Singapore*"), (344.95, True, "*South Korea*")], 900, 165, 104), P("Total *6 naye markets*", 1640, 104, at=345.9)]),
 scene(359.43, "stage", "pale", [L("*Mere khayal* mein", 145, 98), B("AUTOMATION", 330, 220, at=360.05), P("Sab se *kaam ka* feature", 520, 84, at=360.9), L("Aam banda bhi *asaani se* kare", 680, 80, at=362.4)], z=.05),
 scene(368.88, "stage", "dark", [L("Aap ke *ghar* mein", 170, 100), B("SMART KYA HO?", 375, 210, LIME, at=370.9), P("*Comment* karna", 590, 90, at=372.3)], z=.05),
]
