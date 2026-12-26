from vo import *
TAG = "Android *Myths*  #1"
SCENES = [
 S(0, "dark", [TX("Android mein alag se", 330, 88, at=.2), IC("android-logo", 540, 700, 420, at=.05, color=GREEN, w="fill"), BG_("ANTIVIRUS?", 1080, 230, LIME, at=1.2), PL("*Zyada tar* logon ke liye", 1290, 80, at=2.3), ST("ZAROORI NAHI", 540, 1530, at=3.2, size=130)]),
 SERIES(3.85, 1, "android-logo", 6.0, "", 99, name="ANDROID MYTHS"),
 S(6.4, "studio", [TX("Aap ka phone *khud ko*", 330, 88, at=6.8), IC("shield-check", 540, 850, 520, at=6.5, color=LIME, w="fill", pulse=.05), BG_("PROTECT", 1290, 260, at=8.7), TX("kaise karta hai?", 1450, 84, at=9.1)], tr="zoom"),
 S(9.45, "pale", [TX("Android mein pehle se", 330, 84, at=9.6), PHOTO("priv.jpg", 540, 800, 940, 760, [(9.5, (1150, 760, 1700)), (12.3, (1300, 760, 1300))], at=9.5), PL("*Google Play Protect*", 1330, 92, at=10.4, fill=INK, color=LIME), TX("naam ka feature hai", 1480, 76, at=11.4)], tr="left"),
 S(12.35, "dark", [TX("*Play Store* ki apps", 330, 92, at=12.6), TI("google-play-logo", 540, 650, 320, at=12.45, style="white"), FRAME(540, 650, 480, at=13.3, color=LIME), PL("*SCAN*", 965, 92, at=13.6), TI("download-simple", 540, 1240, 270, at=14.6, style="orange"), FRAME(540, 1240, 400, at=16.3, color=LIME), TX("*Bahar* se install wali bhi", 1550, 80, at=15.0)], tr="up"),
 S(17.05, "pale", [TI("google-chrome-logo", 540, 520, 300, at=17.15, style="blue"), TX("*Chrome* bhi", 740, 88, at=17.7), QUOTE("qa1c", 540, 1010, 940, at=18.1, mark_=(18.8, "warns you about dangerous websites"), src_="How-To Geek"), PL("Open karne se pehle *warning*", 1450, 76, at=19.3, fill=RED, color=WHITE), IC("warning", 540, 1610, 150, at=19.8, color=ORANGE, w="fill")], tr="left"),
 S(20.6, "studio", [TX("To *asal security*", 330, 96, at=20.75), BG_("KAHAN SE?", 520, 230, LIME, at=21.3), PHOTO("upd.jpg", 540, 1060, 860, 760, [(20.6, (956, 400, 900)), (23.9, (956, 400, 720))], at=20.8), PL("*Security updates* se", 1530, 88, at=22.7)], tr="zoom"),
 S(23.95, "pale", [QUOTE("qa1", 540, 560, 960, at=24.0, mark_=(25.2, "monthly security updates to all Pixel phones"), src_="How-To Geek"), TX("*Pixel* + naye *Samsung flagship*", 1080, 70, at=25.1), IC("calendar-check", 540, 1290, 260, at=27.4, w="fill"), PL("*Har mahine* update", 1510, 92, at=27.6, fill=INK, color=LIME)], tr="left"),
 S(28.95, "dark", [TX("*Samsung* ke kai aur phones", 330, 80, at=29.3), BG_("3 MAHINE", 660, 270, LIME, at=30.6), TX("baad, ya", 850, 80, at=31.1), BG_("SAAL MEIN 2", 1080, 210, at=31.5), PL("dafa update milti hai", 1290, 80, at=32.0), IC("clock", 540, 1520, 190, at=31.2, color=WHITE, w="fill")], tr="up"),
 S(32.55, "lime", [TX("Lekin *kuch logon* ko", 380, 92, at=32.7), IC("shield-check", 540, 820, 440, at=32.65, w="fill"), BG_("FAIDA HAI", 1240, 250, at=34.0)], tr="wipe"),
 S(34.75, "dark", [DISC("1", 540, 400, 150, at=34.85), IC("device-mobile", 480, 830, 480, at=34.9, color=WHITE), TI("calendar-x", 730, 1010, 210, at=35.7, style="red"), TX("Phone *itna purana*", 1240, 88, at=35.4), PL("Updates *band* ho chuki hain", 1410, 80, at=36.4, fill=RED, color=WHITE)], tr="left"),
 S(37.4, "pale", [DISC("2", 540, 400, 150, at=37.5, fill=INK, color=LIME), TI("download-simple", 540, 800, 420, at=37.6, style="orange"), TX("*Daily* bahar se", 1190, 92, at=38.0), PL("*apps install* karte hain", 1350, 84, at=38.6, fill=INK, color=LIME)], tr="up"),
 S(39.35, "studio", [TX("To *well-known* company ki", 330, 80, at=39.6), IC("seal-check", 540, 800, 440, at=39.5, color=LIME, w="fill"), BG_("ANTIVIRUS", 1190, 240, at=40.8), TX("app rakh sakte hain", 1360, 82, at=41.4)], tr="zoom"),
 S(42.05, "dark", [TX("*Baqi sab* ke liye", 330, 100, LIME, at=42.15), *LIST([(43.9, "Play Protect *ON*"), (45.1, "Updates *time par*"), (46.5, "*Unknown* website", False)], 650, dy=280, size=84, x=250), TX("se app *install na* karein", 1400, 78, at=47.6)], tr="up"),
 ASK(48.6, "android-logo", "Kya phone mein", "ANTIVIRUS HAI?", 49.9, "to *naam* kya hai?", 50.8, 51.5, 170),
]
EARLY(SCENES)
