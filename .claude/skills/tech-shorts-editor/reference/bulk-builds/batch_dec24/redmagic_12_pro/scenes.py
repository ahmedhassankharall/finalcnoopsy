import sys; sys.path.insert(0, ".")
from common import *
PLATE = dict(kind="slats", top="#4F5644", bottom="#1A1D16", tube=.90)
LIFT = 1.04
SCENES = [
 scene(84.28, "stage", "dark", [B("RedMagic 12 Pro", 170, 200, LIME), I("trio_c.png", 540, 474, sway=.5, h=424), P("Khaas *gaming* ke liye", 764, 62, at=85.2)], z=.05),
 scene(86.48, "stage", "lime", [I("one_c.png", 235, 440, tilt=-4, h=560, sway=.6), L("Price *start*", 230, 84, x=740, at=86.7, mw=.5), P("*$949*", 420, 150, x=740, at=87.1, fill=INK, color=LIME, mw=.5)]),
 scene(88.74, "stage", "pale", [L("Is video mein *dekhte hain*", 160, 84), *CHECK([(89.9, True, "Kitna *acha* hai?"), (91.5, False, "Kya *kamiyan* hain?")], 350, 200, 100)]),
 scene(98.88, "full", "black", [Z("chip.png", 540, 1210, w=1080, feather=60), L("*Performance*", 200, 90, SOFT), L("Snapdragon", 330, 140, WHITE, at=100.4), B("8 ELITE", 510, 250, LIME, at=101.0), L("Extreme *Gen 6*", 690, 90, at=101.6)]),
 scene(113.97, "split", "dark", [L("Gaming *test*", 130, 76, SOFT, 486), L("*PUBG* Mobile", 270, 110, x=486, at=114.8, mw=.84), N(111, "{} FPS", 510, 290, LIME, 486, at=115.8, mw=.84)], cap=("Average *111 FPS*", 116.4)),
 scene(117.30, "split", "dark", [L("*Genshin* Impact", 160, 104, x=486), I("genshin.png", 486, 510, sway=.3, rise=60, w=930)], cap=("High settings: *60 FPS*", 119.5)),
 scene(125.87, "full", "black", [V("fan.mp4", 540, 1240, 1080, 1360, r=0, ss=1.7, loop=True), L("Phone *thanda* rakhne ke liye", 200, 84, until=127.15), L("*Liquid cooling* ke saath", 200, 88, at=127.2), B("ASLI FAN", 400, 260, LIME, at=128.4)]),
 scene(130.36, "split", "black", [Z("trig.png", 486, 432, w=1300)], cap=[("2 *shoulder triggers*", 130.9), ("*Controller* ke button ki tarah", 132.6)]),
 scene(142.68, "circle", "black", [Z("hz.png", 540, 960, w=1200, feather=60), L("*Screen*", 200, 100, SOFT), B("185Hz", 380, 320, LIME, at=142.85)], cy=1620),
 scene(143.96, "split", "dark", [Z("screen.png", 486, 432, w=1080, feather=0)], cap=("Camera ka koi *hole nahi*", 145.2)),
 scene(148.97, "full", "black", [Z("batt.png", 540, 1130, w=1080, feather=50), N(8400, "{}", 260, 380, LIME, at=149.2), L("*mAh* Battery", 470, 110, at=149.6), P("WiFi test: *23 ghante*", 1640, 76, at=151.3)]),
 scene(152.52, "full", "black", [Z("w80.png", 540, 1050, w=1080, feather=50), P("Wire se *80W*", 300, 92, at=152.8), P("*Wireless* bhi 80W", 480, 92, at=160.5), L("Dono ki speed *same*", 1620, 84, at=162.4)]),
 scene(164.12, "stage", "lime", [L("Ab sun lein", 210, 88), B("KAMIYAN", 420, 240)], z=.06),
 scene(170.62, "split", "dark", BARS([(170.9, "Company ka dawa", "5000 nits", 1.0, False), (172.9, "Test mein", "1803 nits", .36, True)]), cap=("Brightness *kam* nikli", 173.6)),
 scene(175.31, "stage", "pale", [M(False, 540, 190, 150, at=175.8), B("CAMERA KAMZOR", 390, 190, at=175.6), P("*Raat* aur *zoom* mein", 580, 76, at=176.9)], z=.05),
 scene(178.98, "stage", "dark", [L("Company ka *wada*", 150, 84, SOFT), D("2", 250, 420, 320, 179.5), L("bari *Android*", 350, 110, x=740, at=179.9, mw=.5), L("updates *sirf*", 490, 100, x=740, at=180.6, mw=.5), P("Is price mein *bohat kam*", 690, 68, at=181.95)], z=.06),
 scene(199.25, "stage", "pale", [L("To baat *simple* hai", 210, 100, until=200.15), L("Roz ghanton *gaming*?", 210, 90, at=200.2), B("AAP KE LIYE", 420, 260, at=201.7)], z=.05),
 scene(202.60, "split", "pale", [L("*All-rounder* phone?", 170, 80, x=486), M(False, 190, 420, 150, at=204.7), L("Acha *camera*", 420, 92, x=600, at=204.8, mw=.52), M(True, 190, 640, 150, at=206.2), L("Behtar phones", 640, 86, x=600, at=206.3, mw=.52)], cap=("Isi price mein *mil jate hain*", 206.6)),
 scene(214.00, "stage", "dark", [L("Sab se zyada", 200, 88), B("KAUN SI GAME?", 380, 190, LIME, at=215.3), P("*Comment* karna", 600, 92, at=216.4)], z=.05),
]
SHEET = dict(title="RedMagic 12 Pro", image="a/trio.png", badges=["a/priceoye_badge.png"], rows=['6.85" 1.5K 185Hz OLED', "Snapdragon 8 Elite Extreme Gen 6", "Liquid Cooling + Fan", "8400mAh Battery", "80W Wired | 80W Wireless", "2 Shoulder Triggers", "2 Android Updates"], icons=["display", "chip", "dot", "battery", "battery", "dot", "os"], price="Starts $949")
