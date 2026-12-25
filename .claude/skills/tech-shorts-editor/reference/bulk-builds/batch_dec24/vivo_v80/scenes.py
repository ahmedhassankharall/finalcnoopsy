import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
PLATE = dict(kind="slats", top="#34392F", bottom="#10120D", tube=.90)
A = lambda t: t - 248                                  # first half: clip 4, second half: clip 1 (join.sh)
Z2 = lambda t: t + 56.2
X0, Y0, HH = 540, 1210, 1080; WW = HH * 1017 / 1192
lens = lambda u, v: (X0 + (u - .5) * WW, Y0 + (v - .5) * HH)
PX, PY, PS = -30, 700, 1.31                            # right phone of the pair, big: place of its picture
pl = lambda x, y: (PX + (x - 560) * PS, PY + y * PS)
SCENES = [
 scene(A(248.23), "stage", "dark", [B("vivo V80", 128, 215, LIME), I("pairf.png", 540, 465, sway=.5, h=470), P("*Rs 2,09,999* se start", 742, 76, at=A(249.5))], z=.05),
 scene(A(252.10), "stage", "pale", [L("Is price mein", 145, 100), *CHECK([(A(253.75), "1", "*Kya kya* milta hai?"), (A(254.95), "2", "*Kis ko* lena chahiye?")], 345, 210, 104)]),
 scene(A(260.22), "full", "pale", [L("Pehle *design* dekhein", 300, 104, until=A(261.9)), B("7.69mm", 300, 330, at=A(261.95)), L("Sirf itna *patla*", 520, 104, at=A(263.3)), I("hand.png", 555, 1110, sway=0, w=1062), P("Weight *203g*", 1600, 96, at=A(264.4))]),
 scene(A(265.75), "split", "pale", [L("Itne patle phone mein", 130, 88, x=486), MUL("batt.png", 486, 500, 910)], cap=("*7200mAh* battery", A(267.45))),
 scene(A(274.15), "circle", "dark", [L("*90W* charger", 150, 140, LIME, at=A(274.3)), SHOT("charger.jpg", 540, 630, 950, r=52, crop=(60, 110, 1140, 730)), P("*Box* mein hi milta hai", 1100, 92, at=A(275.5))], cy=1600),
 scene(A(277.03), "full", "dark", [L("Screen", 150, 92, SOFT), B('6.59" AMOLED', 315, 210, LIME, at=A(277.3)), N(144, "{}Hz", 545, 260, WHITE, at=A(279.0)), I("pairf.png", 540, 1230, sway=.4, w=1080)]),
 scene(A(280.55), "stage", "lime", [L("Peak *brightness*", 120, 92, at=A(280.7)), N(5000, "{}", 325, 340, INK, at=A(281.6)), L("*nits*", 525, 112, at=A(282.0)), P("Dhoop mein bhi *saaf*", 690, 84, at=A(282.95), fill=INK, color=LIME)]),
 scene(A(295.93), "stage", "dark", [L("Ab *camera* par aate hain", 185, 94), B("ASLI KHOOBI", 395, 220, LIME, at=A(297.4))], z=.05),
 scene(A(298.30), "full", "pale", [Part(None, lambda cv, q, ink: put(cv, im("pair.png", w=round(891 * PS), crop=(560, 0, 1451, 969)), PX + 891 * PS / 2, PY + 969 * PS / 2, min(1, q / .25))), L("*50MP*", 270, 130, x=285, at=A(298.5), mw=.44), L("Main", 400, 88, x=285, at=A(299.35)), L("*50MP*", 270, 130, x=790, at=A(300.25), mw=.44), L("*3x* Telephoto", 400, 84, x=790, at=A(301.15), mw=.46), *LINES([(A(299.3), [pl(788, 124), (pl(788, 124)[0], 500), (170, 500)]), (A(301.1), [pl(835, 304), (720, 760), (720, 500), (850, 500)])])]),
 scene(Z2(1.84), "stage", "dark", [L("*PhoneWorld* ke review mein", 170, 88), B("PORTRAIT", 365, 230, LIME, at=Z2(2.95)), L("photos ki khaas *tareef*", 565, 92, at=Z2(3.6))], z=.05),
 scene(Z2(4.60), "split", "lime", [N(50, "{}MP", 330, 330, INK, 486, at=Z2(5.3), mw=.8), L("Front *camera* bhi", 110, 88, x=486, at=Z2(4.65))], cap=("Selfie ke liye *50MP*", Z2(5.7))),
 scene(Z2(6.40), "full", "pale", [I("orange_c.png", X0, Y0, sway=0, h=HH), L("*Ultrawide*", 200, 104, at=Z2(6.5)), B("SIRF 8MP", 360, 210, at=Z2(7.35)), *LINES([(Z2(7.4), [lens(.268, .226), lens(.326, .165), (lens(.326, .165)[0], 500), (540, 500)])])]),
 scene(Z2(9.17), "stage", "dark", [L("Kam *roshni* mein", 195, 104), M(False, 540, 390, 150, at=Z2(10.45)), L("photo itni *saaf nahi* aati", 590, 84, at=Z2(10.5))], z=.06),
 scene(Z2(26.60), "circle", "dark", [L("Phone mein *chipset*", 160, 96), I("sd7g4.png", 540, 680, Z2(26.8), sway=.5, h=680), P("*Snapdragon 7 Gen 4*", 1170, 88, at=Z2(27.0))], cy=1620),
 scene(Z2(28.52), "stage", "pale", CHECK([(Z2(28.6), True, "*Rozana* ka kaam"), (Z2(30.4), False, "*Gaming* phone")], 270, 230, 112)),
 scene(Z2(44.50), "split", "dark", [L("BGMI", 180, 110, SOFT, 486, at=Z2(44.7)), N(60, "{} FPS", 430, 300, LIME, 486, at=Z2(45.4), mw=.82)], cap=("*60 FPS* se upar nahi jati", Z2(46.05))),
 scene(Z2(46.68), "circle", "pale", [L("*Updates* mein acha", 180, 104), D("4", 260, 530, 330, Z2(48.85)), L("saal *Android*", 480, 90, x=735, at=Z2(49.2), mw=.5), L("updates", 590, 80, x=735, at=Z2(50.0), mw=.55), D("6", 260, 970, 330, Z2(50.6)), L("saal *Security*", 920, 90, x=735, at=Z2(51.0), mw=.5), L("updates", 1030, 80, x=735, at=Z2(51.6), mw=.55)], cy=1620),
 scene(Z2(61.84), "stage", "pale", [L("*Mera mashwara*", 120, 96), *CHECK([(Z2(63.4), True, "*Patla* phone"), (Z2(64.0), True, "Acha *portrait*"), (Z2(65.0), True, "Lambi *updates*")], 280, 170, 100)]),
 scene(Z2(67.51), "stage", "lime", [L("Asal kaam *gaming* hai?", 210, 92), B("YE NAHI", 425, 270, at=Z2(68.95))], z=.06),
 scene(Z2(75.62), "full", "dark", [I("kv.png", 540, 490, Z2(75.65), sway=0, rise=120, w=980, r=50), I("kvfe.png", 540, 1130, Z2(77.3), sway=0, rise=120, w=980, r=50), P("*YA*", 810, 88, at=Z2(77.2)), P("*Comment* karna", 1600, 96, at=Z2(79.2))]),
]
SHEET = dict(title="vivo V80", image="a/orange_c.png", badges=["a/vivo_badge.png", "a/priceoye_badge.png"], rows=['6.59" AMOLED | 144Hz', "Snapdragon 7 Gen 4", "50MP Main | 50MP Telephoto", "8MP Ultrawide | 50MP Front", "7200mAh Battery | 90W", "4 Android | 6 Security Years", "IP68 | IP69"], icons=["display", "chip", "camera", "camera", "battery", "os", "water"], price="Rs 2,09,999")
