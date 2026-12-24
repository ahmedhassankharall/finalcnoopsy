import sys; sys.path.insert(0, ".")
from common import *
PLATE = dict(kind="slats", top="#34392F", bottom="#10120D", tube=.90)
K = (0, 0, 1017, 1192); PH = dict(crop=K, r=66)
def cam(cv, q, ink): pass
X0, Y0, HH = 540, 1210, 1080; WW = HH * 1017 / 1192
lens = lambda u, v: (X0 + (u - .5) * WW, Y0 + (v - .5) * HH)
LIFT = 1.14
SCENES = [
 scene(1.87, "stage", "dark", [B("vivo V80", 160, 210, LIME), I("orange.png", 540, 490, sway=.5, h=385, **PH), P("*Portrait* photos ki tareef", 752, 58, at=3.0)], z=.05),
 scene(4.64, "split", "lime", [N(50, "{}MP", 330, 330, INK, 486, at=5.3, mw=.8), L("Front *camera*", 590, 92, x=486, at=4.9)], cap=("Selfie ke liye *50MP*", 5.7)),
 scene(6.45, "full", "pale", [I("orange.png", X0, Y0, sway=0, h=HH, **PH), L("*Ultrawide*", 200, 100, at=6.6), B("SIRF 8MP", 360, 210, at=7.3), LINES([(7.3, [lens(.268, .226), lens(.326, .165), (lens(.326, .165)[0], 500), (540, 500)])])]),
 scene(9.28, "stage", "dark", [L("Kam *roshni* mein", 200, 100), M(False, 540, 390, 150, at=10.3), L("photo itni *saaf nahi* aati", 590, 82, at=10.4)], z=.06),
 scene(26.60, "circle", "dark", [L("Chipset", 200, 90, SOFT), B("Snapdragon", 340, 170, at=26.95), ART(chipart("Snapdragon", "7 Gen 4", 720), 540, 880, 27.2)], cy=1620),
 scene(28.55, "stage", "pale", CHECK([(28.6, True, "*Rozana* ka kaam"), (30.3, False, "*Gaming* phone")], 270, 230, 110)),
 scene(44.50, "split", "dark", [L("BGMI", 190, 100, SOFT, 486, at=44.8), N(60, "{} FPS", 430, 300, LIME, 486, at=45.4, mw=.82)], cap=("*60 FPS* se upar nahi jati", 46.0)),
 scene(46.74, "circle", "pale", [L("*Updates* mein acha", 190, 100), D("4", 260, 540, 330, 48.8), L("saal *Android*", 490, 90, x=735, at=49.0, mw=.5), L("updates", 600, 80, x=735, at=49.6, mw=.55), D("6", 260, 980, 330, 50.5), L("saal *Security*", 930, 90, x=735, at=50.7, mw=.5), L("updates", 1040, 80, x=735, at=51.4, mw=.55)], cy=1620),
 scene(61.88, "stage", "pale", CHECK([(63.3, True, "*Patla* phone"), (63.9, True, "Acha *portrait*"), (64.9, True, "Lambi *updates*")], 210, 185, 104)),
 scene(67.57, "stage", "lime", [L("Asal kaam *gaming* hai?", 210, 88), B("YE NAHI", 420, 260, at=68.9)], z=.06),
 scene(75.64, "full", "dark", [I("kv.png", 540, 480, 75.7, sway=0, rise=120, w=960, r=50), I("kvfe.png", 540, 1100, 77.3, sway=0, rise=120, w=960, r=50), P("*YA*", 790, 84, at=77.2), P("*Comment* karna", 1560, 92, at=79.2)]),
]
SHEET = dict(title="vivo V80", image="a/orange.png", badges=["a/vivo_badge.png", "a/priceoye_badge.png"], rows=['6.59" 1.5K 144Hz AMOLED', "Snapdragon 7 Gen 4", "50MP Main | 50MP Telephoto", "8MP Ultrawide | 50MP Front", "7200mAh Battery | 90W", "4 Android | 6 Security Years", "IP68 | IP69"], icons=["display", "chip", "camera", "camera", "battery", "os", "water"], price="Almost Rs 210,000")
