from vo import *
TAG = "Windows *Tips*  RAM"
SCENES = [
 S(0, "dark", [TX("PC *slow* hai?", 330, 100, at=.1), GAUGE(540, 760, 330, [(0, .7), (.6, .12)], at=.02), TX("Nayi RAM lene se *pehle*", 1080, 82, at=1.2), DISC("4", 540, 1290, 210, at=3.1), PL("*kaam* try karein", 1500, 88, at=3.5)]),
 S(4.2, "studio", [IC("memory", 540, 640, 440, at=4.25, color=LIME, w="fill"), TX("RAM aaj kal", 330, 88, at=4.4), BG_("MEHNGI HAI", 1010, 220, RED, at=5.1), IC("coins", 540, 1290, 210, at=6.6, color=LIME, w="fill"), PL("Aap ke *paise bach* jayein", 1500, 82, at=6.8)], tr="zoom"),
 S(7.75, "pale", [DISC("1", 540, 380, 160, at=7.8, fill=INK, color=LIME), IC("magnifying-glass", 540, 780, 400, at=8.1, w="fill"), TX("RAM *kahan use* ho rahi?", 1150, 90, at=8.9)], tr="left"),
 S(10.0, "dark", [TX("Keyboard par *ek saath*", 330, 86, at=10.1), KEYS([(10.6, "Ctrl"), (11.0, "Shift"), (11.4, "Esc")], 760), IC("arrow-fat-down", 540, 1010, 120, at=12.3, color=WHITE, w="fill"), PL("*Task Manager* khul jayega", 1220, 86, at=12.5)], tr="up"),
 S(13.55, "pale", [PL("*Memory* par click", 320, 92, at=13.65, fill=INK, color=LIME), TASKS([("game-controller", "Game", 1.1), ("music-note", "Music app", .6), ("globe", "Browser", 4.2), ("chat-circle-dots", "Chat app", .9), ("video-camera", "Video editor", 2.3)], 880, at=13.6, sort=14.9, hot=15.9), TX("Zyada RAM wali app *upar*", 1470, 82, at=15.6)], tr="left"),
 S(16.75, "studio", [DISC("2", 540, 380, 160, at=16.8), TI("globe", 540, 740, 340, at=17.2, style="blue"), BG_("BROWSER", 1070, 260, LIME, at=17.3)], tr="zoom"),
 S(17.85, "dark", [TX("Chrome mein *30 tabs?*", 330, 90, at=18.2), *[TI("browser", 180 + 180 * (i % 5), 600 + 150 * (i // 5), 130, at=18.3 + i * .05, style="grey") for i in range(20)], BG_("KAI GB RAM", 1300, 220, RED, at=19.7), TX("le sakta hai", 1460, 80, at=20.4)], tr="up"),
 S(20.85, "pale", [TI("game-controller", 310, 620, 310, at=20.95, style="orange"), TI("video-camera", 770, 620, 310, at=21.6, style="blue"), TX("Gaming / editing *se pehle*", 930, 80, at=21.9), TI("globe", 540, 1170, 230, at=22.4, style="grey"), MK(False, 640, 1270, 110, at=23.0), PL("Browser *poora close*", 1450, 92, at=22.7, fill=INK, color=LIME)], tr="left"),
 S(23.85, "studio", [DISC("3", 540, 380, 160, at=23.9), IC("arrow-clockwise", 540, 780, 440, at=24.3, color=LIME, w="fill", spin=90), BG_("RESTART", 1160, 270, at=24.5)], tr="zoom"),
 S(25.0, "dark", [TX("Kuch apps *RAM* leti rehti hain", 330, 78, at=25.2), RING(540, 830, 300, [(25.2, .2), (27.6, .94)], at=25.1, color=RED, text=lambda v: f"{round(v * 100)}%", size=150), PL("aur *release* nahi karti", 1270, 88, at=27.7, fill=RED, color=WHITE)], tr="up"),
 S(28.5, "pale", [TX("PC *restart* karo", 330, 92, at=28.8), RING(540, 800, 300, [(28.7, .94), (30.2, .24)], at=28.55, color=GREEN, text=lambda v: f"{round(v * 100)}%", size=150), BG_("RAM FREE", 1230, 250, at=29.9), TX("Kai *weeks* se on hai? Zaroor karein", 1430, 70, at=31.4)], tr="left"),
 S(33.7, "dark", [DISC("4", 540, 380, 160, at=33.75), TI("rocket-launch", 540, 740, 340, at=34.1, style="orange"), TX("*Startup apps*", 1030, 104, at=34.4), TOG(540, 1230, 340, [(35.2, 1), (35.6, 0)], at=34.8), PL("PC on hote hi *RAM na lein*", 1470, 78, at=36.2)], tr="up"),
 S(37.55, "studio", [TX("*Free* tareeqon ki bhi", 330, 88, at=37.9), BG_("LIMIT HAI", 500, 230, LIME, at=38.7), RING(540, 960, 290, [(39.4, .5), (41.8, .92)], at=39.3, color=RED, text=lambda v: f"{round(v * 100)}%", size=150), TX("Phir bhi *90% se upar?*", 1360, 82, at=41.4)], tr="zoom"),
 S(42.75, "pale", [IC("memory", 540, 680, 440, at=42.85, w="fill"), TX("To aap ko *waqai*", 1010, 92, at=43.4), BG_("ZYADA RAM", 1150, 240, at=44.1), PL("chahiye", 1330, 92, at=44.6, fill=INK, color=LIME)], tr="left"),
 S(44.85, "dark", [TX("*RAM cleaner* apps", 330, 96, at=45.4), TI("broom", 540, 700, 360, at=45.0, style="grey"), IC("money", 830, 860, 200, at=46.8, color=GREEN, w="fill"), ST("PAISA WASTE", 540, 1150, at=47.3, size=140), TX("Koi *khaas faida* nahi", 1440, 84, at=48.7)], tr="up"),
 ASK(49.65, "memory", "Aap ke PC mein", "KITNI RAM?", 50.7, "", 99, 51.4, 220),
]
EARLY(SCENES)
