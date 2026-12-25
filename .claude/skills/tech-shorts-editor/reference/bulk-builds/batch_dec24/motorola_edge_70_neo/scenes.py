import sys; sys.path.insert(0, ".")
from common import *
PLATE = dict(kind="slats", top="#4F5644", bottom="#1A1D16", tube=.90)
KEY = dict(key=True)
LIFT = 1.04
SCENES = [
 scene(376.22, "stage", "dark", [L("motorola", 100, 84), B("EDGE 70 NEO", 222, 190, LIME, at=376.8), I("greencut.png", 540, 500, sway=.4, h=385), P("Bohat si *countries* mein", 770, 54, at=377.6)], z=.05),
 scene(379.10, "stage", "pale", [L("Is video mein *dekhte hain*", 150, 84), B("LENA CHAHIYE?", 330, 190, at=379.95), P("*YA*", 495, 66, at=381.05), L("is se *behtar option*?", 640, 92, at=381.2)], z=.06),
 scene(394.97, "full", "lime", [L("Sab se achi cheez", 180, 84), B("SCREEN", 340, 260, at=395.96), I("olive.png", 540, 1230, sway=.6, h=1080, **KEY), P('*6.8"* Curved AMOLED', 560, 78, at=396.6, fill=INK, color=LIME)]),
 scene(398.55, "split", "dark", [L("Screen chalti hai", 150, 84, SOFT, 486), N(144, "{}Hz", 380, 320, LIME, 486, at=398.7, mw=.84), P("Correct: *144Hz* hai, 120Hz nahi", 655, 58, x=486, at=399.3, mw=.78)], cap=("Colors *kaafi ache*", 400.7)),
 scene(404.80, "full", "dark", [N(7000, "{}", 250, 380, LIME, at=405.1), L("*mAh* Battery", 460, 110, at=405.5), I("blue.png", 540, 1120, sway=.6, h=1000, **KEY), P("Screen time *7 ghante+*", 1720, 84, at=407.9)]),
 scene(410.28, "split", "pale", [L("Charging", 170, 96, x=486), N(45, "{}W", 420, 330, INK, 486, at=410.9, mw=.8)], cap=("100% tak: *1 ghanta 8 minute*", 413.8)),
 scene(424.97, "circle", "dark", [N(50, "{}MP", 230, 300, LIME, at=425.1), L("Main camera, *din mein acha*", 420, 78, at=426.5), D("2", 270, 760, 330, 428.2), L("MP *macro*", 710, 100, x=745, at=428.45, mw=.5), L("camera sirf", 830, 80, x=745, at=428.7, mw=.5), I("pinkcut.png", 292, 1410, sway=.5, h=690)], cy=1500),
 scene(451.33, "stage", "pale", [L("*Ultrawide* camera", 200, 104), B("NAHI HAI", 380, 240, at=452.3), P("*Group photo*: peeche hona parega", 610, 66, at=453.2)], z=.05),
 scene(466.77, "circle", "dark", [L("Chipset", 200, 90, SOFT), B("Snapdragon", 340, 170, at=467.06), I("sd7s.png", 540, 850, 467.3, sway=.5, h=600), P("*7s Gen 3*", 1265, 92, at=467.7)], cy=1620),
 scene(468.66, "stage", "pale", CHECK([(468.7, True, "*Rozana* ka kaam"), (469.5, True, "Halki *gaming*"), (471.5, False, "Is se *tez* milte hain")], 210, 185, 100)),
 scene(478.18, "split", "dark", [I("wet.png", 486, 270, sh=False, sway=0, rise=0, w=1000), B("IP64", 712, 250, LIME, 486, at=479.2, mw=.8)], cap=[("*Paani* se protection", 478.45), ("Sirf *IP64* rating", 479.5)]),
 scene(480.66, "stage", "lime", [L("Sab se bada", 210, 96), B("MASLA", 420, 280, at=481.4)], z=.06),
 scene(482.16, "full", "pale", [L("Isi *price* mein", 180, 96, at=483.2), B("EDGE 70 FUSION", 350, 200, at=484.2), I("fusion.jpg", 540, 1080, 482.0, sway=.4, w=960, **KEY), P("*91mobiles* ke mutabiq", 1700, 70, at=482.6)]),
 scene(491.00, "stage", "dark", [L("Edge 70 *Fusion* mein", 140, 84, LIME), *CHECK([(491.4, True, "Naya *chipset*"), (492.3, True, "*Ultrawide* camera"), (493.4, True, "Tez *charging*")], 310, 170, 100)]),
 scene(501.68, "stage", "lime", [L("Mera *jawab* seedha hai", 210, 96, until=502.85), L("Phone *bura nahi*", 210, 104, at=502.9), P("Lekin *Edge 70 Fusion*", 420, 84, at=504.9, fill=INK, color=LIME), L("dekhna behtar hai", 600, 88, at=505.9)], z=.05),
 scene(507.38, "split", "pale", [L("Agar *Neo* ki price", 170, 84, x=486), B("KAM HO JAYE", 350, 180, x=486, at=508.4, mw=.84), M(True, 486, 610, 230, at=509.8)], cap=("To ye *acha option* hai", 510.0)),
 scene(516.84, "stage", "dark", [L("Kya aap", 180, 88), B("ULTRAWIDE", 340, 210, LIME, at=517.1), L("camera use karte hain?", 510, 80, at=517.8), P("*Comment* karna", 680, 80, at=518.9)], z=.05),
]
SHEET = dict(title="Motorola Edge 70 Neo", image="a/greencut.png", badges=["a/motorola_badge.png", "a/priceoye_badge.png"], rows=['6.8" Curved AMOLED | 144Hz', "Snapdragon 7s Gen 3", "8GB RAM | 128GB", "7000mAh Battery | 45W", "50MP Main | 2MP Macro", "No Ultrawide", "IP64"], icons=["display", "chip", "storage", "battery", "camera", "camera", "water"], price="India Rs 40,999")
