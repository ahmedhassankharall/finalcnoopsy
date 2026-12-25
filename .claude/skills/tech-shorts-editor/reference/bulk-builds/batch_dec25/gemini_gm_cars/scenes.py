import sys; sys.path.insert(0, ".")
from common import *
from real import SHOT, MUL
PLATE = dict(kind="slats", top="#34392F", bottom="#10120D", tube=.90)
SCENES = [
 scene(379.25, "stage", "black", [Z("hey.jpg", 540, 470, w=1040, feather=50), B("GEMINI GAARI MEIN", 118, 160, LIME), P("*General Motors* ki cars", 745, 80, at=381.45, until=382.85), P("*OnStar* assistant mein", 745, 80, at=382.85)]),
 scene(384.99, "stage", "pale", [L("Is video mein *dekhein*", 170, 98), B("DRIVING MEIN", 380, 220, at=386.1), P("*Kya kaam* aata hai?", 595, 88, at=387.1)], z=.05),
 scene(409.62, "stage", "dark", [L("Pehle ke *voice assistant*", 145, 92), *CHECK([(410.9, False, "Sirf *fixed command*"), (413.1, False, "Lafz badla to *fail*")], 355, 215, 104)]),
 scene(436.31, "split", "pale", [SHOT("screen.png", 486, 432, 940, r=34, zoom=.03)], cap=[("Ab *aam zuban* mein baat", 436.9), ("Jaise kisi *insaan* se", 439.1)]),
 scene(440.80, "stage", "lime", [L("Sab se *achi* baat", 180, 100), B("LIVE DATA", 385, 280, at=443.1), P("Aap ki *gaari* ka", 605, 90, at=442.4, fill=INK, color=LIME)], z=.05),
 scene(444.76, "full", "black", [Z("lyriqf.jpg", 540, 1330, w=1500, feather=60), L("Aap *pooch sakte* hain", 150, 98), *CHECK([(445.7, "1", "*Tyre* ka pressure"), (447.05, "2", "*Battery* kitni door tak"), (448.95, "3", "Kitni *energy* use")], 340, 175, 100)]),
 scene(455.33, "stage", "pale", [L("*Faida* kya hai?", 180, 104), B("SCREEN PAR", 370, 240, at=456.5), P("*dhoondna* nahi parta", 580, 92, at=457.1)], z=.05),
 scene(465.02, "stage", "dark", [B("SIGNAL GAYA?", 175, 225, LIME, at=465.3), L("Kuch *commands* phir bhi", 390, 90, at=466.75), P("*kaam* karte rahenge", 560, 90, at=467.5)], z=.05),
 scene(473.52, "full", "black", [L("*Use* kaise karein?", 170, 104), P("Bolein “*Hey OnStar*”", 350, 100, at=474.9), Z("hey.jpg", 540, 930, w=1640, feather=60), P("Ya *steering* ka voice button", 1520, 84, at=476.45), L("*daba* dein", 1670, 100, at=477.6)]),
 scene(478.39, "stage", "lime", [L("Alag *subscription*", 180, 104, at=478.6), B("NAHI CHAHIYE", 390, 220, at=479.65)], z=.05),
 scene(485.72, "full", "black", [Z("lyriq.jpg", 540, 1100, w=1240, feather=60), L("Filhal *2027* ki", 170, 104), B("CADILLAC LYRIQ", 370, 190, LIME, at=486.75), P("Ek *electric* gaari", 1760, 100, at=488.6)]),
 scene(490.13, "full", "black", [L("*Agle saal* in mein bhi", 150, 100), Z("silverado.jpg", 540, 610, 490.6, w=1040, feather=50), P("Chevrolet *Silverado*", 930, 84, at=491.7), Z("sierra.jpg", 540, 1370, 492.4, w=1040, feather=50), P("GMC *Sierra*", 1720, 84, at=492.6)]),
 scene(499.73, "stage", "dark", [L("AI ka *asal faida*", 145, 100), *CHECK([(502.35, False, "Screen ko *haath* lagana"), (504.8, True, "*Awaaz* se kaam: safe")], 355, 215, 104)]),
 scene(512.48, "stage", "dark", [L("Apni *gaari* mein", 170, 104), B("AI ASSISTANT?", 380, 215, LIME, at=513.5), P("*Comment* karna", 595, 90, at=515.05)], z=.05),
]
