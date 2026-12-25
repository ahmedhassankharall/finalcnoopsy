import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
PLATE = dict(kind="slats", top="#34392F", bottom="#10120D", tube=.90)
TAG = lambda t, x, y, at=None, dark=False: P(t, y, 38, x=x, at=at, fill=WHITE if dark else INK, color=INK if dark else WHITE)      # says which real phone the picture shows
SCENES = [
 scene(6.44, "stage", "dark", [I("orange.png", 540, 860, sway=.3, w=760), B("TURBO 6 PRO MAX", 118, 165, LIME), TAG("Picture: *Turbo 5 Max*", 800, 236, dark=True), P("Leak: *10,000mAh* se bari battery", 748, 68, at=8.85)]),
 scene(23.51, "stage", "lime", [L("Is video mein *dekhein*", 180, 98), B("AUR KYA MILEGA?", 390, 205, at=24.8)], z=.05),
 scene(25.95, "full", "dark", [L("Pehle *battery* aur *screen*", 130, 92), B("10,000mAh+", 300, 230, LIME, at=28.65), I("front.png", 305, 1245, h=1040, sway=.3), I("back.png", 775, 1245, 26.3, h=1040, sway=.3), B('7" SCREEN', 500, 220, LIME, at=31.3), P("Leak", 648, 42, at=28.9, fill=WHITE, color=INK), TAG("Picture: *Turbo 5 Max*", 540, 1845)]),
 scene(39.75, "stage", "pale", [L("Ye *kin logon* ke liye?", 145, 98), *CHECK([(41.55, True, "Zyada *video* dekhna"), (42.7, True, "Lambi *gaming*")], 355, 215, 108)]),
 scene(44.30, "stage", "dark", [L("Lekin *ek haath* se", 175, 104), B("CHALANA MUSHKIL", 385, 205, LIME, at=46.1), P("ho *sakta* hai", 595, 92, at=46.7)], z=.05),
 scene(55.23, "circle", "dark", [L("*Dimensity 9* series", 132, 104, at=56.4), P("Leak", 264, 42, at=57.4, fill=WHITE, color=INK), I("chip.png", 540, 660, w=780, sway=.4), P("MediaTek ki *top series*", 1130, 84, at=59.65), P("Exact model *clear nahi*", 1275, 76, at=67.7, fill=INK, color=LIME)], cy=1630),
 scene(77.87, "full", "dark", [L("Camera mein *2 lens*", 150, 100, at=78.3), B("200MP", 345, 320, LIME, at=79.95), L("ka *main camera*", 545, 100, at=80.9), P("Leak", 665, 40, at=80.3, fill=WHITE, color=INK), I("orange.png", 560, 1420, sway=.3, w=1000), TAG("Picture: *Turbo 5 Max*", 640, 1840)]),
 scene(82.25, "stage", "pale", [L("*Body* kaisi hogi?", 145, 100), *CHECK([(82.7, True, "*Metal* ka frame"), (83.7, True, "*Paani* se protection")], 345, 205, 108), P("Leak", 720, 40, at=83.0, fill=INK, color=WHITE)]),
 scene(92.78, "stage", "dark", [L("*Fingerprint* sensor", 175, 104), B("ULTRASONIC", 385, 240, LIME, at=93.55), P("*Geele haath* se bhi behtar", 605, 80, at=94.45), P("Leak", 740, 40, at=93.9, fill=WHITE, color=INK)], z=.05),
 scene(97.77, "stage", "lime", [L("*China* mein launch", 160, 98), B("JANUARY 2027", 355, 220, at=99.15), P("*Global:* koi khabar nahi", 590, 82, at=101.95, fill=INK, color=LIME), P("Leak", 738, 42, at=99.5, fill=WHITE, color=INK)], z=.05),
 scene(122.36, "split", "pale", [SHOT("dcs.png", 486, 400, 930, r=30, marks=[("row", 122.9, (194, 36, 552, 86)), ("row", 124.45, (482, 230, 1146, 278)), ("row", 124.8, (858, 290, 1192, 338))]), TAG("Source: *XimiTimes*", 486, 640)], cap=[("Leak: *Digital Chat Station*", 122.9), ("In ki leaks *aksar sahi*", 124.45)]),
 scene(125.68, "stage", "dark", [L("Lekin *Xiaomi* ne abhi", 145, 98), *CHECK([(127.15, False, "Kuch *confirm nahi*"), (132.2, False, "*Naam* bhi nahi")], 355, 215, 112)]),
 scene(135.71, "stage", "pale", [L("*Mere khayal* mein asal faisla", 160, 78), B("PRICE", 350, 330, at=137.0), P("karegi", 590, 100, at=137.02)], z=.05),
 scene(137.80, "stage", "lime", [L("Agar *Redmi* ne", 145, 98, until=139.85), L("Agar *price kam* rakhi", 145, 98, at=139.95), P("yehi *battery* aur *chipset*", 300, 78, at=138.5, until=141.05), B("BAQI BRANDS", 355, 235, at=141.25), P("ke liye *mushkil*", 575, 96, at=142.0, fill=INK, color=LIME)], z=.05),
 scene(147.50, "stage", "dark", [L("Aap ke khayal mein *price*", 160, 88), B("KYA HO?", 365, 290, LIME, at=149.0), P("*Comment* karna", 600, 90, at=150.6)], z=.05),
]
SHEET = dict(title="Redmi Turbo 6 Pro Max", image="a/old.png", badges=["a/priceoye_badge.png"], rows=["10,000mAh+ Battery (leak)", '7" Screen (leak)', "Dimensity 9 Series (leak)", "200MP Main | 2 Lens", "Metal Frame | Water Protection", "Ultrasonic Fingerprint", "China: January 2027 (leak)"], icons=["battery", "display", "chip", "camera", "water", "dot", "dot"], price="Price: Confirm Nahi", note="")
