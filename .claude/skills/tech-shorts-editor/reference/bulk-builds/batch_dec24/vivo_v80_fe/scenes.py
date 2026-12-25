import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
PLATE = dict(kind="slats", top="#34392F", bottom="#10120D", tube=.90)
SCENES = [
 scene(1.09, "stage", "dark", [B("vivo V80 FE", 128, 190, LIME), I("pairf.png", 540, 465, sway=.5, h=470), P("*Rs 1,59,999*", 738, 80, at=4.15)], z=.05),
 scene(8.50, "stage", "pale", [L("Ye phone", 150, 100), *CHECK([(9.95, True, "*Kis ko* lena chahiye?"), (10.5, False, "Kis ko *nahi*?")], 345, 205, 108)]),
 scene(11.20, "split", "pale", [L("Sab se pehle *battery*", 170, 92, x=486, at=11.3), MUL("batt.png", 486, 520, 900, at=11.6)], cap=("Yehi cheez *dekhne wali* hai", 13.45)),
 scene(21.73, "full", "dark", [N(7000, "{}", 250, 370, LIME, at=21.95), L("*mAh* Battery", 455, 108, at=22.45), SHOT("thin.jpg", 540, 1010, 980, crop=(130, 200, 1536, 1000), at=21.8, r=52), P("Phir bhi sirf *7.76mm* patla", 1480, 84, at=24.3)]),
 scene(26.92, "circle", "dark", [L("*Digit* ka battery test", 165, 92), B("26 GHANTE", 345, 230, LIME, at=28.4), B("20 MINUTE", 545, 180, WHITE, at=29.2), I("fe.png", 420, 1060, at=26.95, sway=.5, h=720)], cy=1620),
 scene(37.89, "split", "dark", [L("Box mein *90W charger*", 115, 84, x=486, at=38.2), SHOT("charger.jpg", 486, 470, 900, r=44, crop=(60, 110, 1140, 730))], cap=("Full charge: *1 ghanta 7 minute*", 40.55)),
 scene(42.88, "full", "pale", [L("Ab *camera* dekhte hain", 190, 100, until=44.1), I("pair.png", 540, 1290, sway=0, h=1260, crop=(850, 0, 2282, 1500)), *CHECK([(44.15, True, "*50MP* Main camera"), (45.8, True, "*50MP* Ultrawide")], 205, 180, 110)]),
 scene(53.03, "split", "dark", [I("fe.png", 235, 440, sway=0, h=740, crop=(178, 1, 441, 565), r=54), L("*Front* camera", 235, 76, x=690, at=53.3, mw=.46), B("50MP", 400, 200, LIME, x=690, at=53.75, mw=.46), P("*4K video*", 590, 76, x=690, at=56.0, mw=.4)], cap=("Teeno cameron se *4K video*", 55.55)),
 scene(57.12, "stage", "lime", [L("Lekin is mein", 170, 92), M(False, 540, 335, 150, at=57.85), L("*Telephoto* camera nahi", 515, 98, at=57.9), P("Yani *optical zoom* nahi milta", 680, 70, at=59.75, fill=INK, color=LIME)], z=.05),
 scene(65.74, "full", "dark", [L("Screen", 165, 92, SOFT), B('6.59" AMOLED', 335, 210, LIME, at=66.05), N(120, "{}Hz", 560, 250, WHITE, at=67.9), I("pairf.png", 540, 1250, sway=.4, w=1050)]),
 scene(70.14, "split", "pale", [L("Paani se *protection*", 160, 92, x=486), B("IP68", 380, 260, x=486, at=71.2), B("IP69", 640, 260, x=486, at=72.05)], cap=("Dono *rating* mili hain", 72.7)),
 scene(74.34, "circle", "dark", [L("Ab is ki", 150, 92, SOFT), B("KAMZORI", 310, 230, LIME, at=74.65), I("d7400.png", 540, 800, 75.6, sway=.5, h=600), P("*Dimensity 7400* Turbo", 1230, 84, at=76.6)], cy=1620),
 scene(86.09, "stage", "dark", [L("*Digit* ke mutabiq is price mein", 200, 84, at=86.25), B("PERFORMANCE", 390, 200, WHITE, at=87.6), B("KAM HAI", 590, 210, LIME, at=88.1)], z=.05),
 scene(94.51, "stage", "pale", [L("*Seedhi baat*", 140, 104), *CHECK([(96.1, True, "*Camera* aur *battery*"), (99.05, False, "Zyada *gaming*")], 320, 190, 108), P("Koi *aur phone* dekh lein", 705, 72, at=100.1)]),
 scene(108.32, "stage", "lime", [L("Is price mein", 190, 96, at=108.6), B("KAUN SA PHONE?", 385, 190, at=109.1), P("*Comment* karna", 600, 88, at=109.8, fill=INK, color=LIME)], z=.05),
]
SHEET = dict(title="vivo V80 FE", image="a/fe.png", badges=["a/vivo_badge.png", "a/priceoye_badge.png"], rows=['6.59" AMOLED | 120Hz', "Dimensity 7400 Turbo", "50MP Main | 50MP Ultrawide", "50MP Front Camera", "7000mAh Battery | 90W", "7.76mm Slim", "IP68 | IP69"], icons=["display", "chip", "camera", "camera", "battery", "dot", "water"], price="Rs 1,59,999")
