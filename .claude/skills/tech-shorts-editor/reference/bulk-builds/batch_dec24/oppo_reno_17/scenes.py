import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
PLATE = dict(kind="slats", top="#34392F", bottom="#10120D", tube=.90)
SCENES = [
 scene(120.36, "stage", "dark", [B("OPPO RENO 17", 130, 190, LIME), I("back.png", 215, 515, tilt=0, sway=.6, h=560), P("*Global* launch", 400, 78, x=690, at=121.35, mw=.52), P("*8000mAh* battery", 570, 78, x=690, at=123.3, mw=.56)], z=.05),
 scene(124.62, "stage", "pale", [L("Kya ye *Reno 16* se", 190, 100, at=124.75), B("BEHTAR HAI?", 400, 230, at=126.2), P("Is video mein *dekhein*", 625, 78, at=127.5)]),
 scene(133.32, "split", "dark", BARS([(133.4, "*Reno 16*", "6700mAh", .796, False), (138.45, "*Reno 17*", "8000mAh", .95, True)]), cap=("Sab se bara farq: *battery*", 133.65)),
 scene(140.00, "full", "lime", [L("Is ke sath", 170, 96), N(80, "{}W", 390, 400, INK, at=140.55), L("*fast* charging", 620, 120, at=141.05), SHOT("batt.png", 540, 1230, 800, r=64)]),
 scene(159.48, "split", "pale", [I("r16.png", 260, 380, 159.6, sway=0, h=600), P('Reno 16: *6.32"*', 745, 54, x=243, at=161.8, mw=.36, fill=INK, color=WHITE), I("back.png", 715, 370, 163.25, sway=0, h=630), P('Reno 17: *6.56"*', 745, 54, x=729, at=164.25, mw=.36)], cap=("Doosra farq: *screen*", 160.05)),
 scene(166.24, "stage", "lime", [L("*Chota size* pasand tha?", 190, 96, at=166.35), B("THORA BARA", 395, 230, at=169.2), L("lage ga", 600, 100, at=169.55)], z=.05),
 scene(170.66, "full", "pale", [L("*Camera* ki baat karein", 230, 100, until=171.72), B("4 CAMERAS", 260, 250, at=171.75), L("charon *50MP*", 470, 120, at=172.9), I("cam.png", 540, 1450, sway=0, w=1250)]),
 scene(175.19, "circle", "dark", [L("Ek *periscope* camera", 170, 100, at=175.35), B("3.5x", 390, 340, LIME, at=176.95), L("*Optical* zoom", 610, 108, at=177.7), I("back.png", 330, 1090, sway=.5, h=740), P("Door ki cheez", 990, 72, x=780, at=185.15, mw=.42), P("bhi *saaf*", 1130, 72, x=780, at=186.2, mw=.42)], cy=1620),
 scene(191.62, "full", "dark", [L("*IP68* aur *IP69*", 190, 124, at=192.3), B("IP69K", 420, 340, LIME, at=193.75), SHOT("water.png", 540, 1080, 980, r=56), P("Paani aur dhool se *bachao*", 1580, 88, at=195.9)]),
 scene(199.56, "stage", "pale", [L("Lekin ek cheez", 190, 98), B("NAHI BADLI", 390, 230, at=200.45), P("Aur wo hai *chipset*", 610, 84, at=201.0)]),
 scene(201.90, "circle", "dark", [L("Wahi *Snapdragon 7 Gen 4*", 180, 92, at=202.2), I("sd7g4.png", 540, 640, 202.0, sway=.5, h=640), L("jo *Reno 16* mein tha", 1080, 88, at=204.45), P("Speed mein *bara farq nahi*", 1240, 80, at=205.8)], cy=1620),
 scene(224.16, "stage", "pale", [L("*Mera mashwara*", 140, 104), *CHECK([(225.8, False, "*Reno 16* hai? Upgrade nahi"), (229.2, True, "*Purana phone* hai? Le lein")], 345, 215, 100)]),
 scene(236.85, "stage", "lime", [L("Pakistan mein *official price*", 210, 90), B("ABHI NAHI AAYI", 410, 200, at=237.95)], z=.05),
 scene(239.03, "stage", "dark", [B("BATTERY", 160, 220, LIME, at=239.12), P("*YA*", 325, 70, at=240.6), B("CHOTA SIZE?", 480, 200, WHITE, at=240.8), P("*Comment* karna", 675, 84, at=241.4)], z=.05),
]
SHEET = dict(title="OPPO Reno 17", image="a/back.png", badges=["a/oppo_badge.png", "a/priceoye_badge.png"], rows=['6.56" AMOLED | 120Hz', "Snapdragon 7 Gen 4", "50MP x4 Cameras", "3.5x Optical Zoom", "8000mAh Battery | 80W", "IP68 | IP69 | IP69K"], icons=["display", "chip", "camera", "camera", "battery", "water"], price="Pakistan: Coming Soon", note="")
