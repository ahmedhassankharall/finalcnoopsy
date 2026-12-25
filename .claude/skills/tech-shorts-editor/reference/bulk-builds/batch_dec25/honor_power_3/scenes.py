import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
PLATE = dict(kind="slats", top="#363B30", bottom="#11130E", tube=.90)
KX, KS = -110, 1.10                                    # the close-up (1200 x 900) on the full black scene
cl = lambda x, y: (KX + x * KS, 700 + y * KS)
LEAK = lambda x, y, at=None, dark=True: P("Leak", y, 42, x=x, at=at, fill=WHITE if dark else INK, color=INK if dark else WHITE)
def AT(parts, dx, dy, size=(972, 864)):
    """draw parts made for the split panel somewhere on the full screen"""
    def one(p):
        def g(cv, q, ink): t = Image.new("RGBA", size, (0, 0, 0, 0)); p.draw(t, q, ink); cv.alpha_composite(t, (dx, dy))
        return X(g, p.at, p.until)
    return [one(p) for p in parts]
SCENES = [
 scene(2.08, "stage", "black", [I("top.png", 540, 760, sway=.3, w=600), B("HONOR POWER 3", 118, 190, LIME), P("Ek nahi, *2 flash lights*", 745, 76, at=5.2)]),
 scene(7.50, "stage", "pale", [L("Is video mein *dekhein*", 145, 96), *CHECK([(9.42, "1", "*Confirm* kya hai?"), (10.3, "2", "Abhi *leaks* kya hain?")], 355, 220, 108)]),
 scene(22.26, "full", "dark", [L("Pehle *confirm* baatein", 165, 98), I("phone.png", 540, 1130, sway=.4, h=1180), B("BURGUNDY", 370, 240, LIME, at=23.9), P("Yani *gehra laal* rang", 1780, 88, at=25.8)]),
 scene(27.26, "full", "black", [Z("close.jpg", KX + 600 * KS, 700 + 450 * KS, w=round(1200 * KS), feather=40, zoom=0), L("Chaura *camera island*", 190, 96, until=29.2), L("*3*", 270, 200, x=270, at=29.25, mw=.4), L("lens", 420, 96, x=270, at=29.4, mw=.4), L("*2*", 270, 200, x=800, at=31.6, mw=.4), L("flash lights", 420, 88, x=800, at=31.8, mw=.46), *LINES([(29.35, [cl(450, 292), (cl(450, 292)[0], 510), (230, 510)]), (31.75, [cl(822, 513), (cl(822, 513)[0], 510), (880, 510)])])]),
 scene(32.60, "stage", "dark", [SHOT("stage.jpg", 540, 270, 960, r=40, marks=[("row", 34.3, (398, 420, 1070, 520))]), B("14 JANUARY", 590, 200, LIME, at=34.2), P("China mein *reservation* start", 745, 70, at=35.0)]),
 scene(42.97, "stage", "lime", [L("Ab *leaks* ki baat", 190, 104), B("ASAL MAZA", 395, 240, at=44.6), P("yehi hai", 605, 88, at=44.76, fill=INK, color=LIME)], z=.05),
 scene(45.57, "full", "dark", [L("*Leak* ke mutabiq", 140, 92), N(14000, "{}", 355, 370, LIME, at=46.55), L("*mAh* battery", 565, 120, at=47.3), P("Leak: *Digital Chat Station*", 685, 42, at=47.6, fill=WHITE, color=INK), I("top.png", 540, 1510, sway=.4, w=860)]),
 scene(48.90, "full", "black", [L("Pichla *Honor Power 2*", 160, 100), Z("power2.jpg", 540, 560, w=1080, feather=40, zoom=0), *AT(BARS([(50.1, "Power 2", "10,080mAh", .72, False), (51.7, "Power 3 (leak)", "14,000mAh", 1.0, True)]), 54, 810), P("*Bohat bara* farq hai", 1700, 96, at=52.7)]),
 scene(60.88, "circle", "dark", [N(90, "{}W", 330, 400, LIME, at=61.4), L("*fast* charging", 560, 120, at=61.95), I("phone.png", 330, 1090, sway=.4, h=820), LEAK(850, 720, 61.7)], cy=1620),
 scene(63.05, "stage", "pale", [L("Screen ho sakti hai", 190, 98), B('7" OLED', 400, 280, at=63.5), LEAK(540, 640, 64.3, dark=False)], z=.05),
 scene(72.22, "circle", "dark", [L("*Dimensity 8000* series", 160, 96, at=72.3), LEAK(540, 275, 72.8), I("chip.png", 540, 690, 72.4, sway=.5, h=680), P("Rozana ka kaam + *gaming*", 1150, 82, at=74.6)], cy=1620),
 scene(81.11, "stage", "pale", [L("Honor ne *confirm nahi* kiya", 130, 88), *CHECK([(81.95, False, "*Battery*"), (82.35, False, "*Chipset*"), (82.8, False, "*Price*")], 300, 165, 104)]),
 scene(85.01, "stage", "dark", [L("Ye *details* kab?", 190, 100), B("RESERVATION", 390, 210, LIME, at=86.6), L("ke *qareeb* batayi jayengi", 590, 92, at=87.25)], z=.05),
 scene(102.98, "stage", "lime", [L("Yaad rakhein: *filhal*", 190, 94, at=103.1), B("CHINESE MODEL", 395, 200, at=105.15), P("*Global launch* ka elaan nahi hua", 600, 72, at=106.0, fill=INK, color=LIME)], z=.05),
 scene(112.49, "full", "dark", [L("Agar *14000mAh* sach nikli", 145, 92), B("2027", 340, 330, LIME, at=115.5), L("ke sab se *strong*", 540, 92, at=116.2), L("battery phones mein *ek*", 660, 92, at=116.8), I("top.png", 540, 1560, sway=.4, w=860)]),
 scene(118.62, "stage", "dark", [L("Aap ka phone", 170, 98), B("1 CHARGE", 360, 250, LIME, at=119.2), L("mein *kitna chalta* hai?", 560, 94, at=119.85), P("*Comment* karna", 705, 84, at=120.8)], z=.05),
]
SHEET = dict(title="Honor Power 3", image="a/phone.png", badges=["a/honor_badge.png", "a/priceoye_badge.png"], rows=["Burgundy Colour", "3 Cameras | 2 Flash Lights", "14,000mAh Battery (leak)", "90W Fast Charging (leak)", '7" OLED (leak)', "Dimensity 8000 Series (leak)", "China: 14 January"], icons=["dot", "camera", "battery", "battery", "display", "chip", "dot"], price="Price: Confirm Nahi", note="")
