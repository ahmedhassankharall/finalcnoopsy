import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, STEPS
PLATE = dict(kind="slats", top="#363B30", bottom="#11130E", tube=.90)
SCENES = [
 scene(533.05, "stage", "dark", [I("s23fe.png", 290, 465, sway=.5, h=600), L("Aap ke paas", 200, 72, SOFT, x=782, mw=.42), L("Samsung *Galaxy*", 315, 84, x=782, at=533.6, mw=.42), B("S23 FE", 440, 190, LIME, x=782, at=534.2, mw=.41), P("*Achi khabar* hai", 620, 72, x=782, at=535.45, mw=.38)], z=.05),
 scene(536.55, "full", "dark", [SHOT("update.png", 540, 930, 820, crop=(0, 0, 1080, 1250), r=60, bezel=14, open_=70, marks=[("ring", 537.6, (45, 625, 495, 750))]), B("ONE UI 9", 220, 250, LIME, at=537.2), P("*Beta* update aa gayi hai", 1580, 88, at=538.2)]),
 scene(539.60, "stage", "pale", [L("Is video mein *dekhein*", 140, 84), *CHECK([(540.8, "1", "Naya *feature* kya hai?"), (542.6, "2", "Aap ko *kab* milegi?")], 360, 220, 100)]),
 scene(551.20, "stage", "lime", [L("Ye update", 200, 88), B("ANDROID 17", 390, 210, at=551.55), L("par bani hai", 570, 88, at=552.1)], z=.06),
 scene(553.02, "circle", "dark", [B("Quick Panel", 165, 170, LIME, at=553.2), L("pehle se *behtar*", 310, 96, at=554.0), SHOT("qp.jpg", 470, 935, 790, r=48)], cx=820, cy=1640),
 scene(558.56, "split", "dark", [Z("qpopen.jpg", 486, 432, zoom=.04, w=985, until=561.05), Z("qpedit.jpg", 486, 432, 560.9, zoom=.05, w=985)], cap=[("Upar se *swipe* karein", 559.0), ("Buttons *apni marzi* se set karein", 561.3)]),
 scene(567.90, "full", "pale", [L("Lock screen ka", 150, 92), B("CLOCK", 310, 260, at=568.6), SHOT("lock.png", 540, 1045, 560, r=54, bezel=13, until=569.05), SHOT("clock.png", 540, 1045, 566, at=568.85, r=54, bezel=13, rise=0, marks=[("ring", 569.4, (60, 1610, 1040, 1815))]), P("*Customize* karein", 1750, 84, at=569.1)]),
 scene(570.82, "split", "lime", [SHOT("tape.png", 262, 425, 400, r=44), SHOT("pens.png", 716, 425, 446, at=571.2, r=46)], cap=("*Samsung Notes* mein naye tools", 571.6)),
 scene(580.74, "stage", "dark", [L("Abhi beta *sirf*", 180, 88), B("INDIA", 340, 220, LIME, at=581.5), B("SOUTH KOREA", 570, 200, WHITE, at=582.0)], z=.05),
 scene(598.72, "circle", "dark", [L("Beta *kaise* milega?", 150, 100, LIME), STEPS([
  (598.72, "*Samsung Members* app kholein", SHOT("members.png", 540, 820, 720, crop=(44, 118, 592, 711), r=52, open_=60, sharp=60)),
  (601.30, "*Beta banner* par tap karein", SHOT("members.png", 540, 820, 720, crop=(44, 118, 592, 711), r=52, open_=60, sharp=60, rise=0, marks=[("ring", 601.5, (62, 286, 574, 560))])),
  (602.70, "*Register* kar lein", SHOT("members.png", 540, 702, 760, crop=(702, 118, 1250, 500), r=54, open_=60, sharp=60, rise=60)),
  (604.40, "Settings: *Software update*", SHOT("swupdate.png", 540, 820, 800, crop=(20, 118, 625, 711), r=44, sharp=60, rise=60, until=None) ),
  (605.95, "*Download* karein", SHOT("update.png", 540, 905, 480, r=44, bezel=12, rise=60, marks=[("ring", 606.35, (545, 2035, 1062, 2190))]))], 325, 60)], cx=820, cy=1620),
 scene(612.52, "split", "pale", [L("Download size", 180, 90, x=486), N(3.4, "{} GB", 430, 300, INK, 486, at=613.1, mw=.84, dec=1)], cap=("Beta update ka *size*", 613.8)),
 scene(614.55, "stage", "lime", [L("Baaqi *mulkon* ko", 200, 92), B("INTEZAR", 400, 260, at=616.0), L("final update ka", 600, 80, at=615.4)], z=.05),
 scene(620.66, "stage", "dark", [L("Ho sakta hai", 140, 88, SOFT), B("2027", 360, 340, LIME, at=621.4), L("ke *start* mein aaye", 610, 92, at=622.1)], z=.05),
 scene(627.24, "stage", "pale", [L("Ek *mashwara*", 160, 88, at=627.5), *CHECK([(628.6, False, "Beta mein *bugs*"), (630.0, False, "Kuch *apps* kharab")], 350, 190, 100)]),
 scene(631.40, "stage", "lime", [L("Ye aap ka *main phone* hai?", 200, 80), B("RUK JAYEIN", 400, 210, at=633.0), P("*Final* update ka intezar", 610, 72, at=633.4, fill=INK, color=LIME)], z=.05),
 scene(635.28, "split", "dark", [L("Phir bhi *install* karna hai?", 430, 80, x=486, until=636.35, mw=.84), SHOT("cloud.png", 486, 436, 500, at=636.4, r=2)], cap=("Install se pehle *backup* banayein", 637.0)),
 scene(644.82, "stage", "dark", [B("BETA", 185, 230, LIME, at=645.0), P("*YA*", 355, 58, at=646.2), B("FINAL?", 520, 220, WHITE, at=646.4), P("*Comment* karna", 725, 78, at=648.1)], z=.05),
]
