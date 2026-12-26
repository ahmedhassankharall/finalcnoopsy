from vo import *
TAG = "iPhone *Making*"
def V3(n, ss=0): return CLIP(n + ".mp4", 540, 960, 1080, 1920, ss, 0, None, 0)
def D(t0, n, L, tr="left", ss=0): return S(t0, "dark", [V3(n, ss)] + L, tr=tr)
K = dict(fill=INK, color=LIME)
SCENES = [
 S(0, "dark", [V3("a01"), PL("*Ek country* mein nahi banta", 290, 82, at=.7, **K)]),
 D(1.75, "c02", [PL("Parts *alag countries* se", 1615, 86, at=2.2, **K), PL("Kaunsa *part* kahan se?", 1745, 88, at=4.9)], "zoom"),
 D(6.2, "c03", [PL("Sab se important: *processor*", 290, 78, at=6.4, **K)]),
 D(7.95, "c04", [PL("Apple ka *design*", 1500, 96, at=8.2, **K)], "up", ss=.45),
 D(9.55, "c05", [PL("banati hai *TSMC*", 1390, 100, at=10.0, **K), PL("*Latest* technology", 1530, 82, at=13.3), PL("Taiwan se *bahar nahi*", 1660, 88, at=14.4, fill=RED, color=WHITE), PL("*law* ijazat nahi deta", 1790, 72, at=16.1)]),
 D(17.4, "c06", [PL("*Screen* yahan se", 1500, 100, at=17.8, **K)], "up", ss=.45),
 D(18.95, "c07", [PL("Sab se zyada screens *Samsung* ki", 256, 74, at=19.4, until=22.6, **K), PL("iPhone ka sab se bara *competitor*", 256, 74, at=22.7, **K), PL("wohi us ki *screen* bhi banata hai", 1730, 74, at=24.7)]),
 D(26.15, "c06", [PL("Kuch screens *LG* bhi", 1500, 92, at=26.3, **K)], "up", ss=.9),
 D(27.95, "c08", [PL("*Camera* sensor", 290, 100, at=28.1, **K)]),
 D(28.9, "c09", [PL("banata hai *Sony*", 1500, 100, at=29.6, **K)], "up", ss=.45),
 D(30.65, "c10", [PL("Sensor: *light* ko *photo* banata hai", 1730, 74, at=31.0)]),
 D(33.4, "c11", [PL("*Battery*", 290, 110, at=33.5, **K)], "up"),
 D(34.4, "c12", [PL("zyada tar *yahan* se", 1500, 92, at=34.5, **K)], ss=.6),
 D(35.55, "c13", [PL("*RAM*", 268, 92, at=35.65, **K), PL("*Samsung, SK Hynix, Micron*", 1720, 76, at=36.1)], "up"),
 D(38.05, "c16", [PL("Purane iPhones ka *strong glass*", 1490, 76, at=38.5, **K), PL("company: *Corning*", 1640, 92, at=40.6)]),
 D(41.8, "c14", [PL("Phir *Apple* kya karta hai?", 256, 84, at=42.1, **K), PL("*Phone design*", 1580, 78, at=43.5), PL("*Chip design*", 1700, 78, at=44.7), PL("*iOS*", 1820, 78, at=45.8)], "up"),
 D(46.6, "c15", [PL("Sab parts ko *ek saath* chalana", 256, 78, at=47.0, **K), PL("*Asal kaam* yehi hai", 1700, 92, at=48.7)]),
 D(49.5, "c16", [PL("Agli dafa koi kahe", 1470, 80, at=50.0, **K), PL('*"American phone hai"*', 1610, 92, at=50.95)], "zoom", ss=.8),
 D(51.85, "c02", [PL("us ko ye *video* dikha dein", 1640, 82, at=52.0)], "up", ss=2.6),
 S(53.1, "lime", [IC("globe", 540, 580, 330, at=53.15, w="fill"), TX("Sab se *hairan* karne wali", 890, 82, at=53.7), BG_("BAAT KAUNSI?", 1050, 190, at=54.7), PL("*Comment* mein batana", 1300, 84, at=55.4, fill=INK, color=LIME)], tr="wipe"),
]
EARLY(SCENES)
