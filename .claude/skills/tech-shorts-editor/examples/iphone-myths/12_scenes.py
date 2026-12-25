from vo import *
TAG = "iPhone *Myths*  #12"
def FADE(y0, y1, dim, t0, t1, at=0):
    """photo fades into the black below y1; from t0 to t1 it gets darker (the display goes to its always-on look)"""
    def f(cv, t, q, ink):
        g = np.clip((np.arange(H) - y0) / (y1 - y0), 0, 1) ** 1.3; d = dim * io2((t - t0) / (t1 - t0)); m = Image.fromarray(np.uint8(np.repeat((255 * (1 - (1 - g) * (1 - d)))[:, None], W, 1))); m.paste(0, (0, 0, W, 440)); cv.paste((0, 0, 0, 255), (0, 0), m)
    return FN(f, at=at)
SCENES = [
 S(0, "black", [PHOTO("lock.jpg", 540, 1010, 1080, 1000, [(0, (934, 700, 900)), (4.8, (934, 700, 780))], r=0), FADE(1080, 1490, .5, .9, 1.7), TX("*Always On Display*", 280, 104, at=.3), BAT(540, 1620, 440, [(1.6, 88), (3.0, 18)], at=1.5), ST("100% SACH NAHI", 540, 1330, at=4.0, size=105)]),
 SERIES(4.8, 12, "sun", 6.6, "", 99),
 S(7.0, "studio", [IC("device-mobile", 540, 700, 400, at=7.1, color=LIME, w="fill"), TX("Always On Display", 1050, 96, at=8.1), BG_("HOTA KYA HAI?", 1210, 200, LIME, at=8.8)], tr="zoom"),
 S(9.5, "black", [PHOTO("m12_aod.jpg", 540, 720, 1080, 720, [(9.5, (570, 380, 900)), (15.9, (570, 390, 680))], r=0), PL("Lock ke baad bhi screen *off nahi*", 290, 68, at=11.0), TI("clock", 230, 1240, 220, at=12.8, style="dark"), TI("image", 540, 1240, 220, at=13.5, style="dark"), TI("squares-four", 850, 1240, 220, at=14.1, style="dark"), TX("*Time*", 1410, 54, x=230, at=12.9), TX("*Wallpaper*", 1410, 54, x=540, at=13.6), TX("*Widgets*", 1410, 54, x=850, at=14.2), PL("*Low brightness* mein", 1590, 78, at=14.6)], tr="up"),
 S(15.9, "dark", [TX("Logon ko lagta hai", 330, 88, LIME, at=16.0), TX("Screen *ON* hai to", 480, 88, at=17.2), BAT(540, 830, 720, [(16, 90), (17.8, 90), (19.1, 30)], at=16.2), TX('battery bhi *"full use"* ho rahi hogi', 1180, 72, at=17.9), IC("question", 540, 1430, 230, at=18.8, color=WHITE, w="fill")], tr="left"),
 S(19.25, "pale", [TX("Asal mein screen", 330, 88, at=19.4), IC("device-mobile", 540, 640, 380, at=19.5, until=20.7, w="fill"), NUM(1, "{} Hz", 640, 420, at=20.7, dur=.01, v0=1), TX("par chalti hai", 860, 84, at=21.3), QUOTE("q12", 540, 1220, 940, at=20.9, mark_=(21.4, "dim 1Hz mode that barely consumes any power."), src_="Macworld")], tr="zoom"),
 S(21.95, "dark", [TX("Ek second mein *refresh*", 330, 86, at=22.6), BAR("Always On Display", .0083, "1 dafa", 640, at=22.4), BAR("Normal use", 1.0, "120 dafa", 940, at=24.9, color=ORANGE, dur=1.6), IC("battery-full", 540, 1220, 250, at=27.6, color=LIME, w="fill"), PL("Power bohat *kam* use hoti hai", 1440, 74, at=27.9)], tr="up"),
 S(29.15, "studio", [IC("lightbulb", 540, 700, 360, at=29.25, color=LIME, w="fill"), BG_("SMART FEATURE", 1080, 190, at=29.5)], tr="zoom"),
 S(30.35, ("#0B1030", "#1C2A5E"), [IC("moon-stars", 540, 480, 260, at=30.45, color=LIME, w="fill"), TX("Aap ke *sleep time* par", 780, 90, at=30.9), TI("device-mobile", 540, 1100, 340, at=31.6, until=32.9, style="white"), TI("device-mobile-slash", 540, 1100, 340, at=32.9, style="grey"), PL("Screen khud *OFF*", 1420, 90, at=32.7)], tr="left"),
 S(33.5, "pale", [TX("*Macworld* ke mutabiq", 330, 88, at=33.7), TX("Off karne se ek din mein", 520, 80, at=35.0), BAT(540, 840, 720, [(33.6, 90), (36.2, 90), (37.4, 94)], at=33.9, dark=False), PL("Sirf *kuch percent* save", 1190, 84, at=36.3, fill=INK, color=LIME)], tr="up"),
 S(38.0, "lime", [IC("clock", 540, 560, 300, at=38.1, w="fill"), TX("Time dekhna *pasand* hai?", 830, 84, at=38.5), TOG(540, 1040, 330, [(40.3, 0), (40.6, 1)], at=39.6, color=INK), BG_("ON REHNE DEIN", 1300, 180, at=40.4)], tr="wipe"),
 S(41.05, "dark", [IC("battery-low", 540, 560, 320, at=41.15, color=ORANGE, w="fill"), TX("*Evening* tak battery low?", 830, 84, at=41.8), TOG(540, 1040, 330, [(43.6, 1), (43.9, 0)], at=43.0), BG_("OFF KAR DEIN", 1300, 190, LIME, at=43.6)], tr="left"),
 S(44.15, "pale", [TX("Kahan se *off* karein?", 330, 88, at=44.25), PL("*1.* Settings", 560, 88, at=44.4, fill=INK, color=LIME), TI("gear", 540, 780, 230, at=44.5, style="grey"), IC("arrow-fat-down", 540, 960, 80, at=45.0, w="fill"), PL("*2.* Display & Brightness", 1080, 78, at=45.1, fill=INK, color=LIME), TI("sun", 540, 1290, 230, at=45.2, style="blue"), IC("arrow-fat-down", 540, 1470, 80, at=46.8, w="fill"), PL("*3.* Always On Display", 1590, 78, at=47.0)], tr="up"),
 S(47.65, "dark", [TX("*Always On Display*", 480, 100, at=47.7), TOG(540, 900, 460, [(48.0, 1), (48.35, 0)], at=47.75), BG_("OFF", 1290, 330, LIME, at=48.1)], tr="left"),
 ASK(48.75, "toggle-right", "Aap Always On Display", "ON YA OFF?", 49.9, "rakhte hain", 50.3, 51.0, 230),
]
