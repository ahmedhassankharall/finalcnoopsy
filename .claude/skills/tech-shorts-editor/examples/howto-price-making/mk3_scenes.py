from vo import *
TAG = "iPhone *Making*"
def V3(n, ss=0): return CLIP(n + ".mp4", 540, 960, 1080, 1920, ss, 0, None, 0)
def D(t0, n, L, tr="left", ss=0): return S(t0, "dark", [V3(n, ss)] + L, tr=tr)
K = dict(fill=INK, color=LIME)
SCENES = [
 S(0, "dark", [V3("a01"), PL("iPhone banate hain *robots?*", 290, 80, at=.35, **K), ST("NAHI", 540, 1640, at=.95, size=130, until=1.5), PL("zyada tar *haath se*", 1640, 100, at=1.55)]),
 D(3.05, "a02", [PL("*Idea* se aap ke *haath* tak", 290, 82, at=4.4, **K), PL("*Kaise* banta hai?", 1660, 100, at=6.0)], "zoom"),
 D(6.95, "a03", [PL("Sab se pehle *idea*", 290, 88, at=7.3, **K), PL("phir *design*", 1740, 100, at=8.4)]),
 D(9.15, "a04", [PL("Phir ek *dummy* phone", 290, 88, at=9.4, **K), PL("ye *work nahi* karta", 1690, 84, at=10.8, until=11.6, fill=RED, color=WHITE), PL("sirf check: haath mein *kaisa feel* hai", 1640, 70, at=12.1)], "up"),
 D(14.3, "a05", [PL("Phir *real working* model", 290, 88, at=14.6, **K)]),
 D(16.15, "a06", [PL("Model ka *test*", 290, 100, at=16.5, **K), PL("*Giraya* jata hai", 1660, 100, at=17.7)], "up"),
 D(18.7, "a07", [PL("*Paani* mein dala jata hai", 256, 80, at=18.8, **K), PL("*Damage* kahan se hota hai?", 1730, 82, at=20.3)]),
 D(22.0, "a08", [PL("Problem? *Fix* karo", 290, 96, at=22.3, **K)], "zoom"),
 D(24.0, "a09", [PL("Design *final*", 260, 92, at=24.3, **K), BG_("200+", 1665, 220, LIME, at=25.6), PL("*companies* se parts", 1810, 76, at=26.3)], "up"),
 D(27.5, "a10", [BG_("94", 420, 380, LIME, at=29.6), PL("*production lines*", 640, 92, at=30.1, **K), PL("Source: *Discovery UK*", 1770, 54, at=27.9, fill=WHITE)]),
 D(31.9, "a11", [PL("Har worker ka *ek kaam*", 290, 88, at=32.2, **K), PL("koi sirf *screw* lagata hai", 1700, 84, at=33.7)], "up"),
 D(34.85, "a12", [PL("koi sirf *camera*", 290, 96, at=35.3, **K), PL("*poora din* wahi kaam", 1700, 92, at=36.4)]),
 D(37.9, "a13", [PL("End mein *battery*", 290, 96, at=37.95, **K)], "up"),
 D(39.05, "a14", [PL("Har phone *on kar ke test*", 290, 86, at=39.4, **K)]),
 D(40.9, "a15", [PL("phir *box* mein pack", 290, 92, at=41.4, **K)], "up"),
 D(42.85, "a16", [PL("Hum *1 minute* mein nikal lete hain", 1700, 72, at=43.8)]),
 D(45.25, "a17", [PL("Is ke peeche *hazaron* logon ka kaam", 960, 70, at=45.7)], "up"),
 S(47.3, "lime", [IC("hand", 540, 600, 330, at=47.35, w="fill"), TX("Kya aap ko *pata tha?*", 920, 88, at=47.6), BG_("HAATH SE BANTA HAI", 1080, 170, at=48.7), PL("*Comment* mein batana", 1410, 84, at=49.9, fill=INK, color=LIME)], tr="wipe"),
]
EARLY(SCENES)
