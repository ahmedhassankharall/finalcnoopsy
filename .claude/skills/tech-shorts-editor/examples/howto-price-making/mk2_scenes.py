from vo import *
TAG = "iPhone *Making*"
def V3(n, ss=0): return CLIP(n + ".mp4", 540, 960, 1080, 1920, ss, 0, None, 0)
def D(t0, n, L, tr="left", ss=0): return S(t0, "dark", [V3(n, ss)] + L, tr=tr)
K = dict(fill=INK, color=LIME)
SCENES = [
 S(0, "dark", [V3("b01"), FLAG("cn", 540, 350, 290, at=.02), PL("*1 din* mein is factory mein", 1480, 82, at=1.3, **K), BG_("500,000+", 1640, 230, LIME, at=1.85), PL("*iPhones*", 1790, 84, at=2.7)]),
 D(3.4, "a10", [PL("iPhone *kahan* assemble hota hai?", 290, 76, at=3.6, **K)], "zoom"),
 D(6.1, "b03", [PL("Apple China se *bahar kyun?*", 1720, 80, at=6.7)]),
 D(8.6, "b04", [PL("*Zhengzhou* city", 1490, 100, at=9.0, **K), PL("company: *Foxconn*", 1640, 96, at=10.5)], "up"),
 D(11.3, "b05", [PL("Source: *Android Authority*", 1790, 54, at=11.4, fill=WHITE), BG_("300,000+", 330, 230, LIME, at=12.9), PL("log yahan *kaam* karte hain", 500, 78, at=13.9, **K), PL("ek *poori city* jitne log", 1640, 86, at=16.1)]),
 D(17.4, "b01", [PL("Sab kuch *ek country* mein?", 290, 84, at=17.7, **K), ST("RISKY", 540, 1600, at=18.9, size=160)], "up"),
 D(19.45, "b07", [PL("Factory *band* ho jaye", 290, 88, at=19.9, **K), PL("ya *tax* barh jaye", 440, 88, at=20.9, **K), PL("Poori duniya mein iPhone *shortage*", 1640, 72, at=22.0, fill=RED, color=WHITE)]),
 D(24.05, "b08", [PL("USA ne China par *tax* barhaya", 1500, 78, at=24.6, fill=RED, color=WHITE)], "zoom"),
 D(26.35, "b09", [PL("Apple ne kaam *shift* karna shuru kiya", 1720, 70, at=26.9)]),
 D(29.9, "b10", [PL("Sab se zyada faida: *India*", 256, 82, at=30.4, **K), PL("*4 mein se 1* iPhone India ka", 1690, 80, at=33.9), PL("Source: *AppleInsider*", 1810, 54, at=31.9, fill=WHITE)], "up"),
 D(35.7, "b11", [PL("*AirPods, iPad, Apple Watch*", 330, 74, at=36.0, **K), PL("kaafi kaam *Vietnam* gaya", 1690, 82, at=38.1)]),
 D(39.15, "b12", [PL("India wale ki *quality kam?*", 256, 82, at=39.6, **K), ST("NAHI", 540, 960, at=41.45, size=150), PL("*Parts* wahi", 1765, 92, at=42.0, until=43.15), PL("*Design* wahi", 1765, 92, at=43.2, until=44.25), PL("*Test* bhi Apple ke rules par", 1765, 76, at=44.3)], "up"),
 D(46.4, "b04", [PL("Abhi bhi sab se *aage*", 1540, 90, at=47.4, **K), PL("zyada tar iPhone *yahin* bante hain", 1690, 72, at=48.4)], ss=.6),
 S(50.0, "lime", [IC("package", 540, 580, 330, at=50.05, w="fill"), TX("Aap ka phone *kahan bana?*", 890, 82, at=50.3), BG_("BOX DEKHO", 1050, 200, at=51.5), FLAG("cn", 330, 1250, 190, at=50.7), FLAG("in", 750, 1250, 190, at=50.9), PL("*Comment* karo", 1470, 88, at=52.5, fill=INK, color=LIME)], tr="wipe"),
]
EARLY(SCENES)
