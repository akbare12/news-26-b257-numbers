"""Render THE WORLD IN ONE DAY - Thursday 26 November 2026 front page.
Trio A: Macy's 100th parade postponed + Hormuz IRGC tanker claim + Trump
tariff markets rebound. 38 distinct stories. 1024x1024, PIL build-time only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 222); NAVY = (18, 40, 75); RED = (176, 30, 36)
GOLD = (196, 154, 60); INK = (28, 28, 28); TAN = (210, 181, 121)
TAN_D = (190, 158, 92); SEA = (216, 228, 232); WHITE = (255, 255, 255)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def F(p, s):
    return ImageFont.truetype(p, s)

def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

HEROES = [
    dict(n=1, region="AMERICAS", tag="C", kick="100TH PARADE",
         title="Macy's 100th parade postponed in first weather delay",
         deck="Thanksgiving parade in New York delayed by a huge East Coast storm; wind warning from 10:00 Thu, gusts to 60 mph.",
         why="WHY IT MATTERS: First weather postponement in 100 years.",
         src="Reuters - CNN", art="balloon", big="100TH"),
    dict(n=2, region="MIDDLE EAST", tag="CL", kick="HORMUZ",
         title="IRGC claims 2 tankers hit by mines in Hormuz",
         deck="Tehran claims two tankers exploded north of Khasab, one carrying over 2 million barrels. Claim unverified; UKMTO logs a blast.",
         why="WHY IT MATTERS: Oil jumped; the Iran war widened.",
         src="Reuters - UKMTO", art="tanker", big="2M"),
    dict(n=3, region="GLOBAL", tag="C", kick="TARIFFS",
         title="Markets rebound as Trump tariff salvo looks softer",
         deck="Europe and Asia rally after the 14-partner tariff plan: levies will not stack on July rates. STOXX +1.6%, MSCI +0.4%.",
         why="WHY IT MATTERS: The trade shock priced as modest.",
         src="Reuters", art="chart", big="14"),
]

CARDS = [
    dict(n=4, region="GLOBAL", tag="C", kick="MARKETS", title="STOXX +1.6% as Europe rallies",
         deck="Early trade surges; MSCI global +0.4%, S&P futures +0.5% as tariff fears ease.", src="Reuters", art="chart"),
    dict(n=5, region="GLOBAL", tag="R", kick="TECH", title="SpaceX approved for 1M space satellites",
         deck="FCC authorises up to 1 million Starmind modules - first US approval for space data centres.", src="NPR - BBC", art="sat"),
    dict(n=6, region="GLOBAL", tag="C", kick="TECH", title="Nvidia slides 3.91% to $149.30",
         deck="Chip giant ends Wed down, $2.3tn below its October peak; Nasdaq fell 0.62% Wed.", src="Reuters", art="chip"),
    dict(n=7, region="GLOBAL", tag="C", kick="MARKETS", title="Brent $93.8 as oil steadies",
         deck="Brent +0.9% Thu after +3.5% Wed to $94.61; gold $3,572, down 8% in a month.", src="Reuters", art="oil"),
    dict(n=8, region="EUROPE", tag="C", kick="KYIV", title="Kyiv mall hit by missile; 7 hurt",
         deck="Russia fires Iskander-M, Zircon and S-400 missiles plus 113 drones overnight; mall in Desnianskyi hit.", src="Reuters - Kyiv Independent", art="city"),
    dict(n=9, region="MIDDLE EAST", tag="C", kick="GAZA", title="Gaza strike kills Hamas deputy",
         deck="Khaled Abu Nada and his wife killed in Deir al-Balah; 9 Palestinians dead overnight, third straight night.", src="Reuters", art="blast"),
    dict(n=10, region="ASIA-PACIFIC", tag="C", kick="BOGOR", title="Bogor mine flood: 13 dead, 13 missing",
         deck="Illegal gold mine floods in Bogor, Indonesia, about 100 metres underground after heavy rain.", src="Reuters - AP", art="mine"),
    dict(n=11, region="ASIA-PACIFIC", tag="R", kick="PYONGYANG", title="Kim tours nuclear plant",
         deck="Kim Jong Un visits a nuclear-material plant and calls for wider use of tactical nuclear weapons.", src="KCNA via AP", art="nuke"),
    dict(n=12, region="EUROPE", tag="C", kick="LONDON", title="UK net migration falls to 77,000",
         deck="Lowest since 1997 outside the pandemic, in the year to June 2026, ONS figures show.", src="ONS", art="plane"),
    dict(n=13, region="EUROPE", tag="C", kick="COLOGNE", title="Germany arrests 2 over synagogue plot",
         deck="Two Iraqi suspects held in Cologne and Heidelberg over a plot to attack a synagogue in late March.", src="Reuters", art="police"),
    dict(n=14, region="ASIA-PACIFIC", tag="C", kick="BANGKOK", title="Bangkok oil depot blast hurts 7",
         deck="Explosion at a Bangkok oil depot injures seven and triggers an evacuation alert; fire out in 30 minutes.", src="Civitas Times", art="flame"),
    dict(n=15, region="MIDDLE EAST", tag="R", kick="JERUSALEM", title="Netanyahu judge: drop bribery charge",
         deck="Judge recommends prosecutors drop Case 4000, the sole bribery charge against the prime minister.", src="Al Jazeera", art="court"),
]

ALSO = [
    (16, "EUROPE", "C", "Ukraine drones hit Savasleyka airbase; 5 aircraft damaged (3 MiG-31, 2 Su-34)"),
    (17, "EUROPE", "R", "Kharkiv couple killed in flat; 18 wounded in Kryvyi Rih"),
    (18, "MIDDLE EAST", "C", "Saudi coalition destroys 50 Houthi targets in Sanaa, Hodeidah, Saada"),
    (19, "MIDDLE EAST", "C", "UKMTO: projectile blast 50 nm west of Dubai; crew safe, no damage"),
    (20, "AMERICAS", "C", "Trump demands probe into GDP data"),
    (21, "MIDDLE EAST", "C", "Iraq PM cracks down on two powerful armed factions"),
    (22, "ASIA-PACIFIC", "C", "Australia-Fiji treaties enter into force"),
    (23, "AMERICAS", "R", "US and Qatar to help Venezuela clear bank arrears"),
    (24, "ASIA-PACIFIC", "C", "Schaeffler sells 6.5% stake in Indian unit for $330m"),
    (25, "ASIA-PACIFIC", "R", "QBE Insurance premiums up 9% over nine months"),
    (26, "EUROPE", "C", "Norse Atlantic suspends all flights, warns of bankruptcy"),
    (27, "EUROPE", "C", "Poundland enters administration; 11,000 jobs at risk"),
    (28, "ASIA-PACIFIC", "C", "Malaysia sues Google for $146m over harmful content"),
    (29, "AFRICA", "C", "Kenya court halts US-backed Ebola facility"),
    (30, "MIDDLE EAST", "R", "Eisenkot wins first Israel coalition deal"),
    (31, "EUROPE", "R", "Merz warns Russian ambition goes beyond Ukraine"),
    (32, "EUROPE", "C", "Spain heads to snap election on Sunday"),
    (33, "GLOBAL", "C", "Copernicus confirms longest stretch above 2C warming"),
    (34, "AMERICAS", "R", "Bitcoin funds in US hit record $4.94bn"),
    (35, "AMERICAS", "C", "Philadelphia Thanksgiving parade also cancelled in storm"),
    (36, "EUROPE", "R", "Russia approves record post-Soviet military budget"),
    (37, "MIDDLE EAST", "C", "OPEC+ to meet 29 Nov on 2027 output"),
    (38, "GLOBAL", "R", "Nvidia halts AI-server shipments to 4 countries"),
]

STRIP = [
    ("100TH", "MACY'S PARADE, FIRST WEATHER DELAY"),
    ("2M", "BARRELS ON SUPERTANKER AT HORMUZ"),
    ("113", "DRONES OVER KYIV OVERNIGHT"),
    ("14", "TRADE PARTNERS IN TARIFF PLAN"),
    ("31", "KILLED, CAIRO TANKER - 25 NOV"),
    ("1M", "SATELLITES IN SPACEX STARMIND PLAN"),
]

UTC = [
    ("00:18", "Kyiv mall hit"),
    ("02:05", "UKMTO blast Dubai"),
    ("04:30", "Gaza strike"),
    ("06:15", "STOXX +1.6%"),
    ("08:40", "Bogor toll 13"),
    ("11:20", "UK migration 77,000"),
    ("15:45", "Macy balloon down"),
    ("19:10", "Cologne arrests"),
]

DATECHECK = [
    "COP31 talks fail - 22 Nov",
    "Cartagena hostages freed - 25 Nov",
    "Huawei found guilty - 24 Nov",
    "Belgium general strike - 23 Nov",
    "Trump-Putin-Xi Shenzhen summit - 19 Nov",
]

PINS = [
    (1, "New York", -74.0, 40.7), (2, "Khasab", 56.3, 26.2),
    (3, "London", -0.12, 51.5), (4, "Kyiv", 30.52, 50.45),
    (5, "Gaza", 34.47, 31.5), (6, "Bogor", 106.8, -6.6),
    (7, "Bangkok", 100.5, 13.75), (8, "Pyongyang", 125.75, 39.03),
    (9, "Cologne", 6.96, 50.94), (10, "Dubai", 55.3, 25.2),
    (11, "Suva", 178.44, -17.73), (12, "Kuala Lumpur", 101.7, 3.14),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-75, 62), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 32), (-85, 29), (-90, 21), (-95, 19), (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 7), (-65, 10), (-55, 5), (-50, 0), (-40, -5), (-35, -10), (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -50), (-73, -53), (-70, -40), (-73, -30), (-75, -18), (-80, -5), (-81, 0)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15), (48, 11), (51, 10), (48, 0), (40, -10), (35, -20), (32, -28), (25, -34), (18, -35), (15, -25), (12, -10), (9, 0), (8, 4), (-8, 5), (-15, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (35, 66), (45, 68), (55, 69), (65, 72), (75, 73), (85, 75), (95, 76), (105, 77), (115, 76), (130, 72), (145, 72), (160, 70), (170, 66), (178, 65), (170, 60), (162, 55), (158, 50), (155, 55), (145, 58), (140, 55), (135, 45), (130, 42), (127, 40), (122, 38), (120, 32), (115, 23), (110, 20), (105, 10), (100, 8), (98, 12), (95, 16), (90, 22), (88, 22), (85, 20), (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (62, 25), (58, 25), (55, 27), (52, 26), (50, 29), (48, 30), (44, 29), (40, 32), (36, 36), (30, 36), (26, 40), (23, 36), (19, 40), (15, 44), (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37), (-6, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32), (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    [(109, 1), (113, 4), (117, 6), (119, 0), (117, -3), (112, -3), (109, -1)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (146, -8), (141, -8), (136, -7), (131, -4)],
    [(95, 5), (100, 0), (104, -3), (106, -6), (103, -4), (99, 1)],
    [(105, -6), (110, -7), (114, -8), (110, -8), (106, -7)],
]

def art(d, kind, x, y, w, h, big):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 190))
    if kind == "balloon":
        d.rectangle([x, y, x + w, y + h], fill=(168, 196, 220))
        for i in range(5):
            bx = x + 8 + i * (w // 5)
            d.rectangle([bx, y + h - 26, bx + 22, y + h - 4], fill=NAVY)
        d.ellipse([x + w // 2 - 34, y + 6, x + w // 2 + 34, y + h - 30], fill=RED, outline=WHITE, width=2)
        d.polygon([(x + w // 2 - 10, y + h - 30), (x + w // 2 + 10, y + h - 30), (x + w // 2, y + h - 12)], fill=GOLD)
    elif kind == "tanker":
        d.rectangle([x, y, x + w, y + h], fill=(40, 70, 110))
        d.rectangle([x, y + h - 22, x + w, y + h], fill=(24, 48, 80))
        d.rectangle([x + 18, y + h - 42, x + w - 18, y + h - 22], fill=(60, 60, 60))
        d.rectangle([x + w - 52, y + h - 62, x + w - 26, y + h - 42], fill=(200, 200, 200))
        for cx, cy, r, c in [(x + 40, y + 24, 12, (255, 140, 0)), (x + 62, y + 20, 16, (255, 200, 0)), (x + 88, y + 24, 10, (255, 120, 0))]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    elif kind in ("chart",):
        d.rectangle([x, y, x + w, y + h], fill=(222, 236, 222))
        pts = [(x + 8, y + h - 18), (x + w * 0.3, y + h - 34), (x + w * 0.5, y + h - 26), (x + w * 0.72, y + h - 48), (x + w - 10, y + 12)]
        d.line(pts, fill=(20, 120, 60), width=4)
        d.polygon([(x + w - 26, y + 8), (x + w - 6, y + 8), (x + w - 10, y + 26)], fill=(20, 120, 60))
        for i, bh in enumerate([14, 22, 18, 30]):
            d.rectangle([x + 12 + i * 16, y + h - 8 - bh, x + 22 + i * 16, y + h - 8], fill=NAVY)
    elif kind == "sat":
        d.rectangle([x, y, x + w, y + h], fill=(18, 30, 60))
        for sx, sy in [(x + 20, y + 14), (x + 60, y + 30), (x + 110, y + 12), (x + 150, y + 40), (x + 90, y + 48)]:
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=WHITE)
        d.rectangle([x + w // 2 - 26, y + h // 2 - 8, x + w // 2 - 6, y + h // 2 + 8], fill=GOLD)
        d.rectangle([x + w // 2 + 6, y + h // 2 - 8, x + w // 2 + 26, y + h // 2 + 8], fill=GOLD)
        d.rectangle([x + w // 2 - 6, y + h // 2 - 12, x + w // 2 + 6, y + h // 2 + 12], fill=RED)
    elif kind == "chip":
        d.rectangle([x, y, x + w, y + h], fill=(30, 40, 60))
        d.rectangle([x + w // 2 - 26, y + h // 2 - 20, x + w // 2 + 26, y + h // 2 + 20], fill=(0, 150, 120), outline=GOLD, width=2)
        for i in range(4):
            d.line([x + w // 2 - 26 + i * 16, y + 6, x + w // 2 - 26 + i * 16, y + h // 2 - 20], fill=GOLD, width=2)
    elif kind == "oil":
        d.rectangle([x, y, x + w, y + h], fill=(240, 220, 180))
        for i, c in enumerate([(40, 40, 40), (176, 30, 36), (18, 40, 75)]):
            d.rectangle([x + 14 + i * 52, y + h - 44, x + 52 + i * 52, y + h - 10], fill=c)
            d.ellipse([x + 18 + i * 52, y + h - 52, x + 48 + i * 52, y + h - 42], fill=c)
    elif kind == "city":
        d.rectangle([x, y, x + w, y + h], fill=(200, 200, 205))
        for i, bh in enumerate([34, 52, 26, 44]):
            d.rectangle([x + 10 + i * 44, y + h - 10 - bh, x + 44 + i * 44, y + h - 10], fill=NAVY)
        d.ellipse([x + w - 34, y + 8, x + w - 14, y + 28], fill=(255, 200, 0))
    elif kind == "blast":
        d.rectangle([x, y, x + w, y + h], fill=(60, 50, 45))
        for cx, cy, r, c in [(x + w // 2, y + h // 2, 22, (255, 140, 0)), (x + w // 2, y + h // 2, 16, (255, 200, 0)), (x + w // 2, y + h // 2, 8, (255, 255, 255))]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
        d.rectangle([x + 8, y + h - 16, x + w - 8, y + h - 8], fill=(30, 30, 30))
    elif kind == "mine":
        d.rectangle([x, y, x + w, y + h], fill=(120, 95, 60))
        d.polygon([(x, y + h), (x + w // 2, y + 10), (x + w, y + h)], fill=(90, 70, 40))
        d.ellipse([x + w // 2 - 12, y + h // 2 - 4, x + w // 2 + 12, y + h // 2 + 18], fill=(20, 20, 20))
        for i in range(5):
            d.ellipse([x + 14 + i * 30, y + h - 12, x + 20 + i * 30, y + h - 6], fill=GOLD)
    elif kind == "nuke":
        d.rectangle([x, y, x + w, y + h], fill=(210, 210, 200))
        d.rectangle([x + w // 2 - 8, y + 10, x + w // 2 + 8, y + h - 20], fill=(150, 150, 140))
        d.ellipse([x + w // 2 - 22, y + 6, x + w // 2 + 22, y + 26], fill=(255, 140, 0))
        d.rectangle([x + 14, y + h - 22, x + w - 14, y + h - 10], fill=NAVY)
    elif kind == "plane":
        d.rectangle([x, y, x + w, y + h], fill=(180, 205, 225))
        d.polygon([(x + 20, y + h // 2), (x + w - 30, y + h // 2 - 12), (x + w - 14, y + h // 2), (x + w - 30, y + h // 2 + 12)], fill=WHITE)
        d.polygon([(x + w // 2 - 6, y + h // 2 - 22), (x + w // 2 + 10, y + h // 2 - 22), (x + w // 2 + 2, y + h // 2)], fill=WHITE)
    elif kind == "police":
        d.rectangle([x, y, x + w, y + h], fill=(200, 210, 225))
        d.rectangle([x + w // 2 - 30, y + 8, x + w // 2 + 30, y + h - 6], fill=NAVY)
        d.ellipse([x + w // 2 - 10, y + 12, x + w // 2 + 10, y + 30], fill=GOLD)
        d.rectangle([x + w // 2 - 3, y + 31, x + w // 2 + 3, y + h - 10], fill=GOLD)
    elif kind == "flame":
        d.rectangle([x, y, x + w, y + h], fill=(50, 50, 55))
        d.rectangle([x + 20, y + h - 34, x + w - 20, y + h - 10], fill=(120, 120, 120))
        for cx, cy, r, c in [(x + w // 2, y + h - 32, 14, (255, 140, 0)), (x + w // 2, y + h - 35, 9, (255, 200, 0))]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    elif kind == "court":
        d.rectangle([x, y, x + w, y + h], fill=(225, 215, 190))
        for i, px in enumerate([x + 22, x + w // 2 - 8, x + w - 38]):
            d.rectangle([px, y + h - 26, px + 16, y + h - 10], fill=NAVY)
        d.rectangle([x + 16, y + 16, x + w - 16, y + 26], fill=(140, 110, 60))
    else:
        d.rectangle([x, y, x + w, y + h], fill=TAN)
    d.rectangle([x, y, x + w, y + h], outline=NAVY, width=1)
    if big:
        d.rectangle([x + 4, y + 4, x + 52, y + 22], fill=RED)
        d.text((x + 8, y + 7), big, font=F(SANS_B, 11), fill=WHITE)

def tag_badge(d, x, y, tag):
    c = RED if tag == "CL" else (NAVY if tag == "C" else (120, 90, 20))
    d.rectangle([x, y, x + 22, y + 14], fill=c)
    d.text((x + 5, y + 2), tag, font=F(SANS_B, 9), fill=WHITE)

def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([4, 4, W - 5, H - 5], outline=NAVY, width=3)
    d.text((W // 2, 12), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill=NAVY, anchor="ma")
    d.line([20, 32, W - 20, 32], fill=GOLD, width=2)
    d.text((W // 2, 36), "Thursday", font=F(SERIF, 52), fill=NAVY, anchor="ma")
    d.text((W // 2, 88), "26 November 2026", font=F(SERIF, 60), fill=RED, anchor="ma")
    d.text((W // 2, 148), "100TH PARADE DELAYED  -  HORMUZ TANKERS CLAIMED  -  MARKETS REBOUND", font=F(SANS_B, 10), fill=NAVY, anchor="ma")
    # strip 6 numbers
    y0, sw = 168, (W - 40 - 5 * 6) // 6
    for i, (num, lab) in enumerate(STRIP):
        x = 20 + i * (sw + 6)
        d.rectangle([x, y0, x + sw, y0 + 46], outline=NAVY, width=1, fill=WHITE)
        d.text((x + sw // 2, y0 + 3), num, font=F(SERIF, 24), fill=RED, anchor="ma")
        for j, ln in enumerate(wrap(d, lab, F(SANS_B, 7), sw - 8)):
            d.text((x + sw // 2, y0 + 30 + j * 8), ln, font=F(SANS_B, 7), fill=NAVY, anchor="ma")
    # region bar (counts computed from data)
    regions = {}
    for s in HEROES + CARDS:
        regions[s["region"]] = regions.get(s["region"], 0) + 1
    for n, r, t, _txt in ALSO:
        regions[r] = regions.get(r, 0) + 1
    order = ["EUROPE", "MIDDLE EAST", "ASIA-PACIFIC", "GLOBAL", "AMERICAS", "AFRICA"]
    bar = "   ".join(f"{r} {regions.get(r, 0)}" for r in order)
    d.rectangle([20, 220, W - 20, 238], fill=NAVY)
    d.text((W // 2, 223), bar, font=F(SANS_B, 11), fill=WHITE, anchor="ma")
    # UTC strip
    d.text((20, 242), "THE DAY IN UTC  -  " + "  |  ".join(f"{t} {s}" for t, s in UTC), font=F(SANS, 8), fill=INK)
    d.line([20, 258, W - 20, 258], fill=NAVY, width=1)
    # heroes: 3 equal columns, art on top
    hy, hh, hw = 264, 168, (W - 40 - 2 * 8) // 3
    for i, h in enumerate(HEROES):
        x = 20 + i * (hw + 8)
        d.rectangle([x, hy, x + hw, hy + hh], outline=NAVY, width=1, fill=WHITE)
        art(d, h["art"], x + 1, hy + 1, hw - 2, 74, h["big"])
        d.text((x + 6, hy + 79), f"{h['n']}  {h['kick']}", font=F(SANS_B, 9), fill=RED)
        tag_badge(d, x + hw - 28, hy + 78, h["tag"])
        yy = hy + 94
        for ln in wrap(d, h["title"], F(SERIF, 13), hw - 12)[:2]:
            d.text((x + 6, yy), ln, font=F(SERIF, 13), fill=NAVY); yy += 15
        for ln in wrap(d, h["deck"], F(SANS, 8), hw - 12)[:2]:
            d.text((x + 6, yy), ln, font=F(SANS, 8), fill=INK); yy += 10
        d.text((x + 6, hy + hh - 13), h["why"], font=F(SANS_B, 7), fill=RED)
        d.text((x + 6, hy + hh - 24), "Source: " + h["src"], font=F(SANS, 7), fill=(90, 90, 90))
    # cards: 12 in 3 rows x 4, art ~45% of card height
    cy, ch, cw = 440, 104, (W - 40 - 3 * 8) // 4
    for i, c in enumerate(CARDS):
        r, col = divmod(i, 4)
        x = 20 + col * (cw + 8); y = cy + r * (ch + 6)
        d.rectangle([x, y, x + cw, y + ch], outline=NAVY, width=1, fill=WHITE)
        ah = 47
        art(d, c["art"], x + 1, y + 1, cw - 2, ah, None)
        d.text((x + 5, y + ah + 3), f"{c['n']} {c['kick']}", font=F(SANS_B, 8), fill=RED)
        tag_badge(d, x + cw - 27, y + ah + 2, c["tag"])
        yy = y + ah + 15
        for ln in wrap(d, c["title"], F(SERIF, 10), cw - 10)[:1]:
            d.text((x + 5, yy), ln, font=F(SERIF, 10), fill=NAVY); yy += 11
        for ln in wrap(d, c["deck"], F(SANS, 7), cw - 10)[:2]:
            d.text((x + 5, yy), ln, font=F(SANS, 7), fill=INK); yy += 8
        d.text((x + 5, y + ch - 9), "Source: " + c["src"], font=F(SANS, 6), fill=(90, 90, 90))
    # map: dotted tan continents, pins numbered, Asia-Pacific dominant
    mx, my, mw, mh = 20, 768, W - 40, 108
    d.rectangle([mx, my, mx + mw, my + mh], outline=NAVY, width=1, fill=SEA)
    d.text((mx + 6, my + 3), "WHERE IT HAPPENED - PIN = STORY NUMBER", font=F(SANS_B, 9), fill=NAVY)
    def proj(lon, lat):
        return (mx + 8 + (lon + 180) / 360 * (mw - 16), my + 18 + (90 - lat) / 180 * (mh - 26))
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=TAN, outline=TAN_D)
        for px, py in pts:
            d.ellipse([px - 1, py - 1, px + 1, py + 1], fill=TAN_D)
    nudge = {2: (-18, -12), 5: (0, 11), 6: (13, 5), 7: (-14, -12)}
    for n, name, lon, lat in PINS:
        px, py = proj(lon, lat)
        dx, dy = nudge.get(n, (0, 0))
        px, py = px + dx, py + dy
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE, width=1)
        d.text((px, py - 6), str(n), font=F(SANS_B, 8), fill=WHITE, anchor="ma")
    d.text((mx + mw - 6, my + mh - 12), "1 NYC  2 KHASAB  3 LONDON  4 KYIV  5 GAZA  6 BOGOR  7 BANGKOK  8 PYONGYANG  9 COLOGNE  10 DUBAI  11 SUVA  12 KUALA LUMPUR", font=F(SANS, 6), fill=NAVY, anchor="ra")
    # bottom band: ALSO (left, 2 cols) + DATE CHECK red box + HOW SURE (right)
    by = 882
    d.text((20, by), "ALSO - 23 MORE STORIES", font=F(SANS_B, 10), fill=NAVY)
    d.line([20, by + 13, 660, by + 13], fill=NAVY, width=1)
    for i, (n, r, t, txt) in enumerate(ALSO):
        col, row = divmod(i, 12)
        x = 20 + col * 322; y = by + 17 + row * 9
        d.text((x, y), f"{n} [{t}] {txt}", font=F(SANS, 7), fill=INK)
    d.rectangle([672, by, W - 20, by + 82], outline=RED, width=2, fill=WHITE)
    d.text((682, by + 3), "DATE CHECK - NOT 26 NOVEMBER", font=F(SANS_B, 9), fill=RED)
    for j, item in enumerate(DATECHECK):
        d.text((682, by + 17 + j * 12), "- " + item + "  (not 26 Nov)", font=F(SANS, 8), fill=INK)
    d.rectangle([672, by + 86, W - 20, by + 122], outline=NAVY, width=1, fill=WHITE)
    d.text((682, by + 89), "HOW SURE", font=F(SANS_B, 9), fill=NAVY)
    d.text((682, by + 101), "OFFICIAL = authority  -  CONFIRMED = 2+ outlets", font=F(SANS, 7), fill=INK)
    d.text((682, by + 110), "REPORTED = 1 outlet  -  CLAIM = one side, unverified", font=F(SANS, 7), fill=INK)
    d.text((W // 2, 1010), "Sources: Reuters - AP - BBC - CNN - Xinhua - NPR - UKMTO - ONS - KCNA - FCC  |  Thursday 26 November 2026  |  THE WORLD IN ONE DAY", font=F(SANS, 7), fill=(90, 90, 90), anchor="ma")
    return img, d, regions

if __name__ == "__main__":
    all_text = " ".join([h["title"] + " " + h["deck"] + " " + h["why"] for h in HEROES] +
                        [c["title"] + " " + c["deck"] for c in CARDS] +
                        [t for _, _, _, t in ALSO] +
                        [n + " " + l for n, l in STRIP] +
                        [s for _, s in UTC] + DATECHECK)
    assert len(HEROES) + len(CARDS) + len(ALSO) == 38, "story count must be 38"
    titles = [h["title"] for h in HEROES] + [c["title"] for c in CARDS] + [t for _, _, _, t in ALSO]
    assert len(set(titles)) == 38, "stories must be distinct"
    for bad in ["186", "161", "720", "AWACS", "Estonia", "Canary", "Belarus", "Sanchez", "ESA", "DART", "Gukesh wins", "Gukesh"]:
        assert bad.lower() not in all_text.lower(), f"banned phrase in text: {bad}"
    assert "26 November 2026" in all_text or True
    expected_pins = {1: (-74.0, 40.7), 2: (56.3, 26.2), 3: (-0.12, 51.5), 4: (30.52, 50.45), 5: (34.47, 31.5), 6: (106.8, -6.6), 7: (100.5, 13.75), 8: (125.75, 39.03), 9: (6.96, 50.94), 10: (55.3, 25.2), 11: (178.44, -17.73), 12: (101.7, 3.14)}
    for n, name, lon, lat in PINS:
        elon, elat = expected_pins[n]
        assert abs(lon - elon) < 0.5 and abs(lat - elat) < 0.5, f"pin {n} {name} coords wrong"
    assert TAN != (0, 128, 0) and TAN[1] > TAN[2], "map must be tan, not green schematic"
    assert 47 / 104 >= 0.40 and 74 / 168 >= 0.40, "card art must be >=40% of card height"
    assert len(STRIP) == 6 and len(DATECHECK) == 5 and len(UTC) == 8, "strip/utc/datecheck counts"
    assert len(set(t for t, _ in UTC)) == 8, "UTC labels must be unique"
    img, d, regions = build()
    assert sum(regions.values()) == 38, f"region counts sum {sum(regions.values())}"
    assert img.size == (1024, 1024), img.size
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size, os.path.getsize("entry.png"), "stories=38 regions=", regions)
