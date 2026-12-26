from vo import *
TAG = "iPhone *Myths*  #15"
def RAMBOX(at, until=None, y=880, h=640, label="RAM"):
    def f(cv, t, q, ink):
        e = ease(q / .4); w = int(860 * (.9 + .1 * e)); o = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle((4, 4, w, h), 60, fill=C.rgb("#1B2013") + (235,), outline=C.rgb(LIME) + (255,), width=9); put(cv, o, 540, y, e); put(cv, pill(label, 62, LIME, INK), 540, y - h / 2, e)
    return part(f, at, until)
SCENES = [
 S(0, "dark", [IC("memory", 540, 640, 420, at=.1, color=LIME, w="fill"), BG_("ZYADA RAM", 1010, 220, LIME, at=.2), BG_("= FAST PHONE?", 1200, 180, at=1.4), ST("HAMESHA NAHI", 540, 1470, at=2.0, size=116)]),
 S(2.6, "pale", [TX("*iPhone* is ki", 330, 92, at=2.7), PHOTO("i14_2up.jpg", 540, 880, 760, 940, [(2.6, (653, 900, 1306)), (4.2, (653, 760, 1050))], at=2.65), PL("*Best* example", 1480, 100, at=3.4, fill=INK, color=LIME)], tr="left"),
 SERIES(4.1, 15, "memory", 5.6, "", 99),
 S(6.15, "studio", [BG_("2 MYTHS", 520, 260, LIME, at=6.8), TI("memory", 320, 940, 330, at=6.3), TI("arrow-clockwise", 760, 940, 330, at=7.1), TX("RAM", 1200, 84, x=320, at=6.9), TX("Restart", 1200, 84, x=760, at=7.2), PL("Aaj *clear* karte hain", 1430, 84, at=7.4)], tr="zoom"),
 S(8.05, "dark", [DISC("1", 540, 380, 160, at=8.1), TX("Open *apps* yahan rehti hain", 1370, 80, at=10.6), RAMBOX(8.25), *[APP(n, x, y, 210, at=a) for n, x, y, a in (("messages", 270, 780, 10.0), ("safari", 540, 780, 10.3), ("camera", 810, 780, 10.6), ("music", 270, 1030, 10.9), ("photos", 540, 1030, 11.2), ("maps", 810, 1030, 11.5))]], tr="up"),
 S(12.0, "pale", [TX("Kai *Android* phones", 330, 88, at=12.2), TI("android-logo", 270, 600, 250, at=12.15, style="green"), BAR("", 1, "Zyada RAM", 830, at=13.3, color=GREEN, h=120), TI("apple-logo", 270, 1090, 250, at=13.0), BAR("", .55, "Kam RAM", 1320, at=13.7, color=LIME, h=120), PL("Android mein RAM *zyada*", 1540, 78, at=14.0, fill=INK, color=LIME)], tr="left"),
 S(14.55, "dark", [TX("Lekin *iPhone* phir bhi", 330, 88, at=14.8), GAUGE(540, 940, 390, [(14.6, .1), (15.9, .95)], at=14.6), BG_("FAST", 1330, 320, LIME, at=15.5)], tr="up"),
 S(16.3, "studio", [TX("*Reason?* Apple khud", 330, 88, at=16.6), TI("device-mobile", 210, 700, 260, at=16.45, style="white"), TI("cpu", 540, 700, 260, at=18.0, style="white"), TI("apple-logo", 870, 700, 260, at=18.5, style="white"), TX("Phone", 910, 72, x=210, at=17.65), TX("Chip", 910, 72, x=540, at=18.05), TX("iOS", 910, 72, x=870, at=18.6), BG_("TEENO", 1160, 250, LIME, at=19.1), PL("khud *design* karta hai", 1370, 86, at=19.5)], tr="zoom"),
 S(20.35, "black", [PHOTO("i15_chip.jpg", 540, 780, 1080, 1080, [(20.35, (653, 653, 1306)), (24.4, (653, 653, 1000))], r=0), PL("Ek doosre ke liye *optimize*", 330, 80, at=20.9), TX("*Kam RAM* mein bhi", 1430, 88, at=22.5), BG_("PERFORMANCE ACHI", 1580, 150, LIME, at=23.3)], tr="zoom"),
 S(24.4, "pale", [TX("Matlab *ye nahi* ke", 330, 86, at=24.9), IC("memory", 540, 740, 420, at=24.5, w="fill"), ST("RAM KA FAIDA NAHI", 540, 1130, at=26.1, size=92), MK(False, 540, 1420, 190, at=26.8)], tr="left"),
 S(26.95, "dark", [TX("New *AI features*", 330, 96, LIME, at=27.3), IC("robot", 540, 660, 330, at=27.05, color=WHITE, w="fill"), PL("ko *zyada RAM* chahiye", 960, 86, at=28.1), BAR("iPhone ki RAM", 1, "", 1230, at=29.3, color=LIME, h=120, dur=1.8), TX("Naye iPhones mein *barh rahi hai*", 1450, 74, at=30.2)], tr="up"),
 S(31.2, "studio", [DISC("2", 540, 380, 160, at=31.25), TX("Myth: *restart* karo", 560, 90, at=31.9), PHONE("restart.png", [(31.3, (1.35, 350, 290, 540, 1040))], at=31.4, sh_=False), TX("Daily, taake *RAM clear* ho", 1580, 78, at=33.3)], tr="zoom"),
 S(35.55, "pale", [TX("iPhone apni *RAM*", 330, 92, at=35.8), IC("gear-six", 540, 800, 460, at=35.65, w="fill", spin=40), BG_("KHUD MANAGE", 1200, 190, at=36.5), PL("Daily restart *zaroori nahi*", 1420, 80, at=37.7, fill=INK, color=LIME), MK(False, 540, 1600, 140, at=38.8)], tr="left"),
 S(39.2, "dark", [TX("*Haan*, agar", 330, 96, at=39.3), TI("circle-notch", 290, 740, 330, at=39.4, style="orange"), TX("Phone *hang*", 980, 62, x=290, at=39.9), TI("app-window", 790, 740, 330, at=40.8, style="red"), TX("App *open na* ho", 980, 54, x=790, at=41.2), IC("arrow-clockwise", 540, 1250, 260, at=42.7, color=LIME, w="fill", spin=160), PL("*1 dafa* restart = problem fix", 1510, 74, at=43.2)], tr="up"),
 S(45.05, "studio", [TX("*Next time* phone lete waqt", 330, 82, at=45.4), IC("shopping-bag", 540, 640, 280, at=45.15, color=WHITE, w="fill"), PL("Sirf RAM *number* na dekhein", 920, 76, at=46.8, fill=WHITE), *LIST([(48.1, "*Chipset*"), (48.7, "*Software*")], 1160, dy=190, size=110, x=320)], tr="zoom"),
 ASK(49.7, "memory", "Aap ke phone mein", "KITNI RAM?", 50.45, "", 99, 51.0, 220),
]
EARLY(SCENES)
