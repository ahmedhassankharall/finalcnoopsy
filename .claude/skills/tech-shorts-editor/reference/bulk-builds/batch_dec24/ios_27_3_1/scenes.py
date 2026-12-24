from short import *
from real import SHOT, STEPS
PLATE = dict(kind="slats", top="#3A3F33", bottom="#12140F", tube=.90)
SCENES = [
 scene(1.63, "stage", "dark", [B("iOS 27.3.1", 118, 180, LIME), SHOT("up2731.png", 540, 492, 760, r=2, open_=46, marks=[("row", 2.9, (246, 552, 428, 612))]), P("Update *aaj hi* kar lein", 786, 62, at=4.45)], z=.05),
 scene(5.80, "full", "black", [Z("lock.jpg", 540, 1330, w=1500, feather=70), L("Is update mein", 210, 84, SOFT), B("3", 480, 460, LIME, at=7.8), L("*Security* problems theek", 760, 92, at=8.1)]),
 scene(12.87, "stage", "pale", [D("2", 250, 400, at=13.05), L("ka *zaroor*", 330, 110, x=735, at=13.7, mw=.5), L("pata hona chahiye", 470, 70, x=740, at=14.0, mw=.5)], z=.06),
 scene(15.42, "split", "dark", [SHOT("backup.png", 486, 575, 700, r=2, marks=[("row", 16.1, (58, 342, 322, 396))])], cap=("Problem *1*: iPhone Backup", 15.9)),
 scene(17.52, "full", "black", [B("HACKER", 210, 230, LIME, at=18.2), L("apna *code* chala sakta tha", 405, 84, at=19.3), SHOT("doc1.png", 540, 1060, 940, r=40, marks=[("row", 19.2, (457, 621, 942, 695)), ("row", 19.45, (64, 696, 426, 770))]), P("*Apple* ki security report", 1680, 72, at=17.9)]),
 scene(21.91, "stage", "pale", [L("*Apple* ka kehna hai", 105, 88), SHOT("mb2.png", 540, 430, 930, r=36, marks=[("row", 23.3, (397, 259, 1032, 333)), ("row", 23.6, (64, 334, 1028, 408)), ("row", 23.9, (64, 409, 719, 483))]), P("*Kuch logon* ko nuqsaan hua hoga", 762, 60, at=24.4)]),
 scene(37.70, "stage", "lime", [L("Problem *2*", 210, 92), B("PRIVACY", 420, 230, at=38.4)], z=.06),
 scene(39.60, "circle", "dark", [SHOT("relay.png", 540, 930, 840, crop=(0, 150, 1200, 1700), r=58, bezel=14, marks=[("row", 41.7, (176, 892, 912, 960))]), L("*Private Relay*", 140, 120, LIME, at=39.8), L("website se *IP address* chhupata hai", 285, 68, at=41.7)], cy=1640),
 scene(53.16, "split", "dark", [SHOT("relay.png", 486, 170, 870, crop=(55, 1452, 1145, 1608), r=38), SHOT("wk.png", 486, 520, 880, at=54.7, r=36, marks=[("row", 55.5, (64, 231, 1036, 305)), ("row", 55.8, (64, 306, 435, 380))]), M(False, 860, 400, 130, at=55.7)], cap=[("Feature *on* hone ke baad bhi", 53.6), ("Website *IP address* dekh sakti thi", 55.6)]),
 scene(62.63, "stage", "pale", [L("Aisa attack hone ka chance", 230, 80), B("BOHAT KAM", 430, 210, at=64.0), P("Ghabrane ki zaroorat *nahi*", 640, 60, at=65.8)], z=.05),
 scene(75.76, "stage", "lime", [L("Update bilkul", 210, 92), B("FREE", 430, 330, at=76.4), L("to risk kyun lena?", 650, 72, at=77.0)], z=.06),
 scene(82.62, "full", "pale", [B("iPhone 11", 250, 230, at=83.3), L("aur us ke baad ke *tamam* models", 440, 76, at=84.1), SHOT("av11.png", 540, 640, 920, at=84.4, r=22, marks=[("row", 84.8, (366, 8, 812, 74))]), I("line.png", 540, 1080, 82.7, w=1000, key=True), P("Sab ko ye *update* milegi", 1560, 66, at=85.0)]),
 scene(86.20, "circle", "dark", [L("Update *kaise* karein?", 150, 96, LIME), STEPS([
  (86.20, "*Settings* kholein", SHOT("home.png", 540, 890, 860, crop=(0, 815, 1200, 2005), r=54, bezel=14, marks=[("ring", 86.4, (900, 1705, 1125, 1990))])),
  (86.85, "*General*", SHOT("settings.png", 540, 890, 860, crop=(0, 940, 1200, 2130), r=54, bezel=14, rise=0, marks=[("row", 87.1, (72, 1925, 1140, 2062))])),
  (87.60, "*Software Update*", SHOT("general.png", 540, 890, 860, crop=(0, 330, 1200, 1520), r=54, bezel=14, rise=0, marks=[("row", 87.9, (62, 1195, 1143, 1338))])),
  (88.90, "Update *install* karein", SHOT("up2731.png", 540, 800, 860, r=2, open_=40, rise=60, marks=[("row", 89.05, (246, 552, 428, 612))]) + SHOT("updatenow.png", 540, 1235, 680, r=44, rise=60, marks=[("ring", 89.5, (22, 12, 530, 100))]))], 335)], cy=1610),
 scene(101.10, "split", "pale", [*[SHOT(f"ip{n}.jpg", 172 + i * 314, 415, 296, crop=(130, 60, 650, 790), r=38, rise=80, at=101.1 + .12 * i) for i, n in enumerate((16, 17, 18))], *[M(True, 172 + i * 314, 612, 120, at=102.3 + .15 * i) for i in range(3)]], cap=("*Ghar walon* ke iPhone bhi check karein", 101.8)),
 scene(116.08, "stage", "dark", [L("Aap ke iPhone mein", 200, 88), B("KAUN SI iOS?", 370, 190, LIME, at=117.2), P("*Comment* karna", 590, 92, at=118.4)], z=.05),
]
