from vo import *
TAG = "Android *Myths*  #2"
SCENES = [
 S(0, "dark", [TX("*Android* phone", 330, 96, at=.1), PHOTO("fold.jpg", 540, 800, 900, 700, [(0, (1290, 460, 800)), (3.6, (1310, 460, 560))], at=.05), BG_("2 SAAL", 1280, 260, LIME, at=.7), ST("BAAD USELESS?", 540, 1560, at=1.2, size=120)]),
 SERIES(3.55, 2, "android-logo", 5.3, "", 99, name="ANDROID MYTHS"),
 S(5.7, "studio", [TX("Aaj isi baat ko", 330, 86, at=5.9), IC("chart-bar", 540, 790, 440, at=5.8, color=LIME, w="fill"), BG_("NUMBERS SE", 1180, 230, at=6.6), PL("*check* karte hain", 1370, 88, at=7.1)], tr="zoom"),
 S(7.65, "dark", [PHOTO("upd.jpg", 540, 880, 1080, 1000, [(7.65, (956, 410, 1050)), (9.2, (956, 470, 850))], r=0), PL("Pehle *updates* ki baat", 300, 84, at=8.0)], tr="left"),
 S(9.15, "pale", [TX("*10 saal* pehle", 330, 100, at=9.3), TI("android-logo", 540, 660, 300, at=9.25, style="green"), TX("Zyada tar phones ko sirf", 920, 76, at=10.3), BG_("2 SAAL", 1130, 330, at=11.4), PL("updates milti thin", 1370, 84, at=11.9, fill=INK, color=LIME)], tr="up"),
 S(12.4, "dark", [TX("Ab *Samsung* aur *Google*", 320, 84, at=12.7), PHOTO("backs.jpg", 540, 700, 960, 620, [(12.4, (810, 390, 760)), (15.5, (810, 350, 640))], at=12.45), QUOTE("qa2b", 540, 1200, 940, at=13.7, mark_=(14.2, "seven years of updates"), src_="Android Authority"), BG_("7 SAAL", 1580, 210, LIME, at=14.3)], tr="left"),
 S(15.55, "studio", [PHOTO("op.jpg", 540, 640, 860, 640, [(15.6, (930, 480, 1050)), (20, (930, 440, 800))], at=15.6), TX("*Oppo  ·  OnePlus  ·  Honor*", 1050, 72, at=15.75), TX("*Xiaomi  ·  vivo*", 1160, 72, at=17.1), PL("*Mehnge* phones", 1300, 80, at=17.9), BG_("5 SAAL", 1500, 260, LIME, at=18.8)], tr="zoom"),
 S(20.0, "pale", [TX("*Update* ke saal", 330, 92, at=20.1), BAR("Samsung / Google", 1, "7", 590, at=20.15, color=GREEN, h=110), BAR("Apple iPhone", 6 / 7, "~6", 880, at=20.7, color=LIME, h=110), BAR("Oppo, OnePlus, Honor ..", 5 / 7, "5", 1170, at=21.0, color=ORANGE, h=110), PL("Farq *bohat kam* reh gaya", 1440, 84, at=23.4, fill=INK, color=LIME)], tr="left"),
 S(24.55, "dark", [TX("Ab *battery* ki baat", 330, 92, at=24.7), BAT(540, 860, 800, [(24.6, 20), (25.7, 100)], at=24.6, bolt=True)], tr="up"),
 S(25.75, "pale", [QUOTE("qa2", 540, 560, 960, at=25.8, mark_=(28.9, "80% effective capacity after 1,600 charging cycles"), src_="Android Authority"), NUM(1600, "{}", 1090, 360, at=29.1, dur=.9), TX("dafa *full charge*", 1290, 84, at=29.7), PL("phir bhi *80%* battery health", 1450, 78, at=30.7, fill=INK, color=LIME)], tr="left"),
 S(32.65, "dark", [TX("Full charges tak *80%*", 330, 84, at=32.8), BAR("OnePlus, realme, vivo, Oppo", 1, "1600", 620, at=32.75, color=GREEN, h=140), BAR("iPhone 15 aur baad", 1000 / 1600, "1000", 980, at=33.2, color=LIME, h=140), BG_("1000", 1330, 320, LIME, at=35.1)], tr="up"),
 S(35.7, "studio", [TX("Lekin *har Android*", 330, 92, at=36.2), IC("android-logo", 540, 780, 420, at=35.8, color=WHITE, w="fill"), ST("TRUE NAHI", 540, 1250, at=37.4, size=150)], tr="zoom"),
 S(37.85, "pale", [PL("*Budget* phones", 330, 100, at=38.6, fill=INK, color=LIME), TI("coins", 540, 680, 330, at=37.95, style="orange"), TX("Kuch companies: ab bhi sirf", 960, 72, at=39.3), BG_("2 – 3", 1180, 380, at=39.8), TX("saal updates", 1420, 90, at=40.4)], tr="left"),
 S(41.25, "dark", [TX("Phone lene *se pehle*", 330, 90, at=41.7), TI("globe", 540, 680, 340, at=41.4, style="blue"), PL("Company ki *website* par", 960, 84, at=42.5), IC("magnifying-glass", 540, 1210, 240, at=43.4, color=LIME, w="fill"), TX("*Kitne saal* updates milengi?", 1450, 78, at=44.6)], tr="up"),
 S(45.95, "lime", [BG_("4+ SAAL", 560, 290, at=46.2), PL("updates milti hain?", 760, 80, at=47.4, fill=INK, color=LIME), MK(True, 540, 1050, 260, at=47.9), TX("Phone *long time* tak", 1330, 92, at=48.0), TX("chalega", 1450, 92, at=48.8)], tr="wipe"),
 ASK(49.15, "android-logo", "Aap ka Android", "KITNE SAAL", 50.2, "*purana* hai?", 50.7, 51.1, 210),
]
EARLY(SCENES)
