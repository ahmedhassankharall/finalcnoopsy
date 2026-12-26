from vo import *
TAG = "iPhone *Tips*  Back Tap"
def TAPS(x, y, T, r=120):
    """finger taps: rings at the times T"""
    def f(cv, t, q, ink):
        o = Image.new("RGBA", (4 * r, 4 * r), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        for a in T:
            u = t - a
            if 0 < u < .55: p = u / .55; R = r * (.3 + 1.6 * p); d.ellipse((2 * r - R, 2 * r - R, 2 * r + R, 2 * r + R), outline=C.rgb(LIME) + (int(255 * (1 - p)),), width=16)
        C.comp(cv, o, x - 2 * r, y - 2 * r); s = 250; k = min([abs(t - a) for a in T] + [1]); z = 1 - .16 * max(0, 1 - k / .14); m = ico("hand-tap", s, WHITE, "fill").resize((int(s * z), int(s * z)), Image.LANCZOS); sh = ico("hand-tap", s, INK, "fill").resize(m.size).filter(ImageFilter.GaussianBlur(6)); put(cv, sh, x + 34, y + 92, min(1, q / .2) * .8); put(cv, m, x + 30, y + 80, min(1, q / .2))
    return part(f, T[0] - .5, None)
def table_(cv, t, q, ink):
    o = Image.new("RGBA", (1600, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle((40, 10, 1560, 110), 36, fill=C.rgb("#9A6A3A") + (255,)); [d.rounded_rectangle((x, 100, x + 90, 680), 20, fill=C.rgb("#7C5229") + (255,)) for x in (170, 1340)]; put(cv, o.resize((800, 350), Image.LANCZOS), 540, 1110, min(1, q / .2))
def BACK(at, w=700, y=880, K=None, until=None): return PHOTO("ip17.jpg", 540, y, w, w, K or [(at, (372, 395, 740)), (at + 4, (372, 395, 620))], at=at, until=until)
SCENES = [
 S(0, "dark", [TX("iPhone ki *back* par", 330, 92, at=.3), BACK(.05), TAPS(540, 1000, (1.2, 1.5, 2.6)), BG_("HIDDEN BUTTON", 1390, 175, LIME, at=1.1)]),
 S(1.95, "lime", [TX("Is feature ka *naam*", 400, 92, at=2.0), IC("hand-tap", 540, 800, 460, at=2.05, w="fill"), BG_("BACK TAP", 1230, 250, at=2.65)], tr="wipe"),
 S(3.3, "studio", [*LIST([(4.4, "Ye *kya* karta hai?", "1"), (5.5, "*On* kaise karna hai?", "2")], 780, dy=300, size=84, x=250), TX("Is video mein", 420, 92, at=3.4)], tr="zoom"),
 S(6.35, "pale", [TX("Matlab: phone ki back par", 330, 80, at=7.1), BACK(6.4), TAPS(540, 1000, (9.0, 9.4, 9.7)), BG_("2 DAFA TAP", 1390, 200, at=8.8)], tr="left"),
 S(9.95, "dark", [TX("Phone *wo action* kar de", 330, 84, at=10.3), IC("lightning", 540, 800, 460, at=10.05, color=LIME, w="fill"), PL("jo aap ne *set* kiya hai", 1200, 88, at=11.2)], tr="up"),
 S(11.95, "studio", [TX("*Example:* 2 dafa tap", 330, 88, at=12.2), IC("hand-tap", 540, 610, 280, at=12.1, color=LIME, w="fill"), APP("camera", 310, 1030, 330, at=14.3), TX("Camera *open*", 1270, 62, x=310, at=14.5), TX("ya", 1030, 76, at=15.2), TI("device-mobile", 770, 1030, 330, at=15.4, style="blue"), TX("*Screenshot*", 1270, 66, x=770, at=15.6)], tr="zoom"),
 S(16.2, "pale", [BG_("3 DAFA TAP", 400, 210, at=16.5), IC("hand-tap", 540, 700, 330, at=16.3, w="fill"), PL("*Different* action", 1010, 92, at=17.5, fill=INK, color=LIME), TI("flashlight", 540, 1300, 300, at=18.9, style="orange"), TX("jaise *torch on*", 1540, 84, at=19.2)], tr="left"),
 S(19.9, "dark", [TX("*Asal faida* kab?", 330, 96, LIME, at=20.3), IC("shopping-bag", 540, 780, 440, at=20.0, color=WHITE, w="fill"), TX("Jab ek haath", 1120, 88, at=21.6), BG_("BUSY HO", 1290, 260, LIME, at=22.2)], tr="up"),
 S(22.7, "studio", [TX("Screen par *button*", 330, 88, at=23.2), IC("magnifying-glass", 540, 780, 420, at=22.8, color=WHITE, w="fill"), ST("DHOONDNA NAHI", 540, 1230, at=23.8, color=LIME, size=108)], tr="zoom"),
 S(24.85, "pale", [PHONE("tap1a.png", [(24.8, (.64, 575, 1162, 540, 990)), (26.0, (.64, 575, 1162, 540, 990)), (26.9, (.94, 575, 1070, 540, 960))], at=24.9, marks=[("ring", 26.6, (108, 1013, 1043, 1128))]), COVER("pale", at=24.85), PL("*Settings* kholein", 1690, 88, at=25.6, until=26.4, fill=INK, color=LIME), PL("*Accessibility*", 1690, 100, at=26.45, fill=INK, color=LIME)], tr="left"),
 S(27.45, "dark", [PHONE("tap1b.png", [(27.4, (.7, 575, 1162, 540, 990)), (28.3, (.94, 575, 1500, 540, 960))], at=27.5, marks=[("ring", 27.95, (108, 1447, 1047, 1560)), ("tap", 28.2, (108, 1447, 1047, 1560))]), COVER("dark", at=27.45), PL("*Touch* par tap", 1690, 100, at=27.8)], tr="up"),
 S(28.6, "pale", [PHONE("tap2a.png", [(28.6, (.7, 575, 1162, 540, 990)), (29.5, (.94, 575, 1900, 540, 1000))], at=28.65, marks=[("ring", 29.2, (100, 1893, 1047, 2006))]), COVER("pale", at=28.6), PL("End mein: *Back Tap*", 1690, 96, at=29.1, fill=INK, color=LIME)], tr="left"),
 S(30.05, "studio", [TX("Wahan *select* karein", 330, 88, at=30.15), TI("hand-tap", 310, 800, 340, at=30.3, style="lime"), TX("*Double* Tap", 1050, 76, x=310, at=30.5), TI("hand-tap", 770, 800, 340, at=30.9, style="white"), TX("*Triple* Tap", 1050, 76, x=770, at=31.0), DISC("2", 450, 950, 110, at=30.5, fill=INK, color=LIME), DISC("3", 910, 950, 110, at=31.0, fill=INK, color=LIME)], tr="zoom"),
 S(31.9, "dark", [PHONE("tap2b.png", [(31.9, (.8, 575, 1000, 540, 900)), (33.8, (.94, 575, 1400, 540, 920))], at=31.95, marks=[("ring", 33.2, (108, 1811, 1047, 1912))]), COVER("dark", at=31.9), PL("Pasand ka *action* chunein", 1690, 84, at=32.7)], tr="up"),
 S(34.1, "studio", [TX("Lekin ek *problem*", 330, 92, at=34.4), IC("warning", 540, 820, 460, at=34.2, color=ORANGE, w="fill", pulse=.06)], tr="zoom"),
 S(35.35, "pale", [TX("*Table* par rakhte waqt", 330, 84, at=36.2), FN(table_, 35.5), IC("device-mobile-camera", 540, 800, 300, at=35.45, w="fill", shake=.8), PL("*By mistake* on ho jata hai", 1420, 80, at=37.3, fill=RED, color=WHITE)], tr="left"),
 S(38.65, "dark", [TX("Is liye *Double Tap* par", 330, 84, at=39.1), TI("phone", 540, 760, 400, at=39.8, style="red"), MK(False, 700, 900, 160, at=40.6), TX("jaise kisi ko *call*", 1120, 84, at=41.8), ST("SET NA KAREIN", 540, 1360, at=40.4, size=120)], tr="up"),
 S(42.65, "lime", [TX("Mera *mashwara*", 330, 104, at=42.8), DISC("2x", 220, 650, 210, at=43.7, fill=INK, color=LIME), TL("*Screenshot*", 380, 650, 100, at=44.2, mw=.58), DISC("3x", 220, 980, 210, at=44.9, fill=INK, color=LIME), TL("*Torch*", 380, 980, 120, at=45.7, mw=.58), PL("Dono *roz* kaam aate hain", 1330, 84, at=46.7, fill=INK, color=LIME)], tr="wipe"),
 ASK(47.95, "hand-tap", "Aap Back Tap par", "KAUNSA KAAM", 48.95, "set karenge?", 49.5, 50.0, 180),
]
EARLY(SCENES)
