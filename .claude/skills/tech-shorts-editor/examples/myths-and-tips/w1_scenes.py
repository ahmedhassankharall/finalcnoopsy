from vo import *
TAG = "Windows *Myths*  #1"
SCENES = [
 S(0, "dark", [TX("*USB* remove karne se pehle", 330, 82, at=.2), USB(540, 760, 520, [(0, 0), (.7, 0), (1.3, 1)], at=.05), IC("eject", 540, 1120, 210, at=1.7, color=WHITE, w="fill"), BG_("HAR DAFA EJECT?", 1330, 170, LIME, at=1.5), ST("ZAROORI NAHI", 540, 1530, at=2.5, size=120)]),
 SERIES(3.05, 1, "windows-logo", 4.8, "", 99, name="WINDOWS MYTHS"),
 S(5.2, "studio", [TX("Ye *rule*", 330, 100, at=6.1), IC("usb", 540, 820, 480, at=5.3, color=LIME, w="fill"), BG_("KAB CHANGE HUA?", 1260, 170, at=6.6)], tr="zoom"),
 S(7.4, "pale", [PL("*Pehle*", 330, 100, at=7.5, fill=INK, color=LIME), TX("USB mein file *copy*", 480, 84, at=8.3), COPY(540, 740, 900, [(7.6, 0), (10.2, 1)], at=7.7), MK(True, 540, 1110, 180, at=10.2), TX('Windows: *"Complete"*', 1300, 88, at=10.3)], tr="left"),
 S(11.35, "dark", [TX("Lekin file ka *kuch part*", 330, 82, at=11.9), COPY(540, 660, 900, [(11.3, 1)], at=11.45, hidden=(12.0, [(12, .55), (14.4, .8)])), PL("*background* mein copy", 1180, 84, at=12.9, fill=ORANGE), TX("ho raha hota tha", 1320, 80, at=13.8)], tr="up"),
 S(14.45, "pale", [TX("Usi time *USB nikali*", 330, 88, at=14.8), USB(540, 620, 480, [(14.4, 0), (15.5, 0), (15.9, 1)], at=14.55, bad=16.3), IC("file-x", 540, 1000, 330, at=16.2, color=RED, w="fill"), ST("FILE CORRUPT", 540, 1390, at=16.5, size=130)], tr="left"),
 S(17.15, "dark", [TX("Is liye *Eject* button", 330, 88, at=17.4), TI("eject", 540, 820, 460, at=17.25, style="lime"), PL("*zaroori* tha", 1240, 110, at=18.1)], tr="up"),
 S(18.65, "studio", [BG_("OCT 2018", 520, 250, LIME, at=18.8), IC("windows-logo", 540, 900, 380, at=19.7, color=WHITE, w="fill"), TX("*Microsoft* ne setting", 1210, 86, at=19.9), PL("*CHANGE* kar di", 1370, 100, at=20.9)], tr="zoom"),
 S(21.5, "pale", [TX("Windows *10* aur *11*", 310, 92, at=21.7), PHOTO("policy.png", 540, 720, 980, 420, [(21.6, (730, 311, 1440)), (24.7, (560, 250, 1060))], at=21.55, r=30), QUOTE("qw1", 540, 1190, 940, at=23.2, mark_=(23.7, "default policy is Quick removal"), src_="Microsoft"), PL("Quick Removal *default ON*", 1510, 80, at=23.8, fill=INK, color=LIME)], tr="left"),
 S(24.75, "dark", [TX("Matlab: copy *complete*", 330, 84, at=25.1), COPY(540, 660, 900, [(24.8, .3), (26.5, 1)], at=24.85, hidden=(24.9, [(24.8, .3), (26.5, 1)])), IC("file", 540, 1170, 230, at=27.2, color=LIME, w="fill"), TX("File *waqai poori* copy", 1390, 84, at=27.4), MK(True, 540, 1560, 150, at=28.4)], tr="up"),
 S(28.95, "studio", [TX("Ek *nuqsan*", 330, 100, at=29.3), GAUGE(540, 880, 360, [(29, .8), (30.8, .45)], at=29.05), PL("Copy speed *thori slow*", 1220, 88, at=30.3), TX("ho sakti hai", 1370, 80, at=31.3)], tr="zoom"),
 S(31.75, "black", [IC("warning", 540, 600, 360, at=31.85, color=RED, w="fill", pulse=.1), TX("Ek *mistake*", 930, 104, at=32.2), ST("KABHI NA KAREIN", 540, 1220, at=32.8, size=110)], tr="zoom"),
 S(33.25, "dark", [TX("File *copy* ho rahi ho", 330, 86, at=33.6), COPY(540, 600, 860, [(33.3, .1), (36.4, .6)], at=33.35), TX("ya *light blink* kare", 960, 86, at=35.0), USB(540, 1180, 480, [(33, 0)], at=34.7, blink=(34.8, 38)), ST("REMOVE NA KAREIN", 540, 1520, at=37.3, size=100)], tr="up"),
 S(37.9, "pale", [TI("file-x", 300, 660, 330, at=38.0, style="red"), TX("File *corrupt*", 900, 72, x=300, at=38.6), TI("usb", 780, 660, 330, at=39.5, style="red"), TX("USB *kharab*", 900, 72, x=780, at=40.0), BG_("DONO KA NUQSAN", 1200, 170, RED, at=40.1)], tr="left"),
 S(40.75, "lime", [TX("Meri *recommendation*", 330, 88, at=41.0), USB(540, 700, 500, [(42, 0), (44.1, 0), (44.6, 1)], at=40.85, body="#FFFFFF"), PL("Normal USB: copy *complete*", 1080, 76, at=42.2, fill=INK, color=LIME), BG_("DIRECT REMOVE", 1270, 180, at=43.9), MK(True, 540, 1470, 170, at=44.4)], tr="wipe"),
 S(44.75, "dark", [TX("*External hard drive?*", 330, 90, at=45.6), IC("hard-drives", 540, 700, 360, at=45.0, color=WHITE, w="fill"), TX("*Important data* hai to", 980, 82, at=46.6), IC("eject", 540, 1190, 200, at=48.5, color=LIME, w="fill"), BG_("2 SECOND EJECT", 1380, 180, LIME, at=47.9), PL("*behtar* hai", 1560, 80, at=49.3)], tr="up"),
 ASK(49.75, "usb", "Aap USB", "EJECT", 50.7, "ya *direct remove?*", 51.6, 52.7, 260),
]
EARLY(SCENES)
