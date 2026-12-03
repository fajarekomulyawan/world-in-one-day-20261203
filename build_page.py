#!/usr/bin/env python3
"""Draw the news-image-20261203 entry: one newspaper front page that
sums up Thursday 3 December 2026 in a single picture.

The sheet is 2048 x 3980 px, cream paper with ink text and one red
accent. Sixty stories ride on it: a boxed lead, two secondaries,
thirteen illustrated cards, a dotted world map with pins, a day in
numbers panel and a 44 line index. All artwork is flat geometry
drawn with Pillow; no photographs, no external assets.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_W = 2048
PAGE_H = 3980
EDGE = 64
SPAN = PAGE_W - 2 * EDGE

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 243, 233)
INK = (26, 24, 20)
RED = (154, 32, 38)
FAINT = (110, 102, 90)
RULE_SOFT = (214, 206, 188)
DOT = (178, 164, 128)

REGION_INK = {
    "EUROPE": (122, 44, 34),
    "MIDDLE EAST": (146, 64, 20),
    "US": (30, 58, 95),
    "ASIA": (24, 92, 80),
    "AMERICAS": (96, 62, 110),
    "AFRICA": (120, 84, 20),
    "WORLD": (70, 90, 40),
    "SPORT": (150, 90, 10),
}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_lines(d, text, fnt, maxw):
    out, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=fnt) <= maxw:
            cur = trial
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(d, x, y, text, fnt, fill, maxw, leading):
    for line in wrap_lines(d, text, fnt, maxw):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- art
def art_missiles(d, box):
    x0, y0, x1, y1 = box
    h = y1 - y0
    d.polygon([(x0 + 40, y1), (x0 + 150, y0 + 30), (x0 + 260, y1)], fill=(96, 92, 84))
    d.polygon([(x0 + 150, y1), (x0 + 250, y0 + 90), (x0 + 350, y1)], fill=(70, 66, 60))
    for fx, frac in ((150, 0.52), (225, 0.68)):
        fy = y0 + int(h * frac)
        d.polygon([(x0 + fx, fy + 18), (x0 + fx + 14, fy - 16),
                   (x0 + fx + 28, fy + 18), (x0 + fx + 20, fy + 32),
                   (x0 + fx + 8, fy + 32)], fill=(235, 120, 40))


def art_chart_down(d, box):
    x0, y0, x1, y1 = box
    bars = (0.55, 0.8, 0.45, 0.95, 0.35)
    bw = (x1 - x0) // 6
    for i, h in enumerate(bars):
        bx = x0 + 10 + i * bw
        d.rectangle([bx, y1 - int((y1 - y0) * h), bx + bw - 14, y1], fill=(178, 84, 76))
    pts = [(x0 + 10 + i * bw + bw // 2, y1 - int((y1 - y0) * h) - 8)
           for i, h in enumerate(bars)]
    d.line(pts, fill=RED, width=5)


def art_capitol(d, box):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    d.polygon([(cx - 60, y0 + 34), (cx, y0), (cx + 60, y0 + 34)], fill=(30, 58, 95))
    d.rectangle([cx - 78, y0 + 40, cx + 78, y0 + 52], fill=(30, 58, 95))
    for i in range(5):
        px = cx - 64 + i * 32
        d.rectangle([px, y0 + 58, px + 12, y1 - 26], fill=(30, 58, 95))
    d.rectangle([cx - 88, y1 - 22, cx + 88, y1 - 8], fill=(30, 58, 95))
    d.polygon([(cx + 78, y0 + 40), (cx + 112, y0 + 50), (cx + 78, y0 + 60)],
              fill=(70, 140, 70))


def art_ship(d, box):
    # LNG carrier: four spherical tanks on a long hull, castle aft
    x0, y0, x1, y1 = box
    d.polygon([(x0 + 8, y1 - 40), (x1 - 30, y1 - 40), (x1 - 4, y1 - 16),
               (x0 + 30, y1 - 16)], fill=(40, 60, 110))
    for i in range(4):
        cx = x0 + 62 + i * 52
        d.ellipse([cx - 24, y1 - 96, cx + 24, y1 - 48], fill=(206, 200, 188),
                  outline=INK, width=2)
    d.rectangle([x1 - 66, y1 - 84, x1 - 34, y1 - 40], fill=(160, 60, 50))
    d.line([x0 + 2, y1 - 10, x1 - 2, y1 - 10], fill=(70, 120, 170), width=6)
    d.line([x0 + 16, y1 - 4, x1 - 30, y1 - 4], fill=(70, 120, 170), width=3)


def art_protest(d, box):
    x0, y0, x1, y1 = box
    for i, px in enumerate((x0 + 50, x0 + 150, x0 + 250)):
        d.ellipse([px, y0 + 30, px + 34, y0 + 64], fill=(30, 58, 95))
        d.rectangle([px - 4, y0 + 68, px + 38, y1 - 20], fill=(30, 58, 95))
    d.rectangle([x0 + 120, y0 + 4, x0 + 230, y0 + 34], outline=INK, width=3)
    d.line([x0 + 175, y0 + 34, x0 + 175, y0 + 62], fill=INK, width=3)


def art_chip(d, box):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    half = min(x1 - x0, y1 - y0) // 3
    d.rectangle([cx - half, cy - half, cx + half, cy + half], fill=(24, 92, 80))
    d.rectangle([cx - half // 2, cy - half // 2, cx + half // 2, cy + half // 2],
                outline=(220, 220, 210), width=3)
    for t in range(-2, 3):
        off = t * (half // 2)
        d.line([cx - half - 22, cy + off, cx - half, cy + off], fill=INK, width=4)
        d.line([cx + half, cy + off, cx + half + 22, cy + off], fill=INK, width=4)
        d.line([cx + off, cy - half - 22, cx + off, cy - half], fill=INK, width=4)
        d.line([cx + off, cy + half, cx + off, cy + half + 22], fill=INK, width=4)


def art_globe(d, box):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    r = min(x1 - x0, y1 - y0) // 2 - 6
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(70, 90, 40), width=4)
    d.ellipse([cx - r // 3, cy - r, cx + r // 3, cy + r], outline=(70, 90, 40), width=3)
    d.line([cx - r, cy, cx + r, cy], fill=(70, 90, 40), width=3)
    d.polygon([(x1 - 26, y0 + 2), (x1 - 6, y0 + 34), (x1 - 46, y0 + 34)], fill=RED)


def art_probe(d, box):
    x0, y0, x1, y1 = box
    cx, cy = x0 + 90, (y0 + y1) // 2
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], outline=INK, width=4)
    d.line([cx + 40, cy, x1 - 90, cy], fill=INK, width=6)
    d.rectangle([x1 - 92, cy - 26, x1 - 30, cy + 26], fill=(196, 160, 60))
    for sx, sy in ((x1 - 70, y0 + 16), (x1 - 30, y0 + 44), (x1 - 110, y1 - 30)):
        d.line([sx - 8, sy, sx + 8, sy], fill=FAINT, width=3)
        d.line([sx, sy - 8, sx, sy + 8], fill=FAINT, width=3)


def art_quake(d, box):
    x0, y0, x1, y1 = box
    base = y1 - 26
    heights = (0.35, 0.6, 0.45, 0.75, 0.5)
    bw = (x1 - x0) // 6
    for i, h in enumerate(heights):
        bx = x0 + 12 + i * bw
        d.rectangle([bx, base - int((base - y0) * h), bx + bw - 16, base],
                    fill=(120, 112, 100))
    pts, steps = [], 26
    for i in range(steps + 1):
        px = x0 + (x1 - x0) * i // steps
        py = base + 10 + (14 if i % 5 == 2 else 0)
        pts.append((px, py))
    d.line(pts, fill=RED, width=4)


def art_ball(d, box):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    r = min(x1 - x0, y1 - y0) // 2 - 4
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=4)
    d.regular_polygon((cx, cy, r // 3), 5, fill=INK)
    for k in range(5):
        ang = math.radians(k * 72 - 90)
        px = cx + int(r * 0.78 * math.cos(ang))
        py = cy + int(r * 0.78 * math.sin(ang))
        d.line([cx, cy, px, py], fill=INK, width=3)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=INK)


def art_chess(d, box):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    d.ellipse([cx - 26, y0 + 8, cx + 26, y0 + 60], fill=INK)
    d.polygon([(cx - 16, y0 + 62), (cx + 16, y0 + 62),
               (cx + 30, y1 - 34), (cx - 30, y1 - 34)], fill=INK)
    d.rectangle([cx - 44, y1 - 32, cx + 44, y1 - 12], fill=INK)


ART = {
    "missiles": art_missiles, "chart_down": art_chart_down,
    "capitol": art_capitol, "ship": art_ship, "protest": art_protest,
    "chip": art_chip, "globe": art_globe, "probe": art_probe,
    "quake": art_quake, "ball": art_ball, "chess": art_chess,
}

# ------------------------------------------------------------- stories
CARDS = [
    ("MIDDLE EAST", "HORMUZ", "ship",
     "LNG carrier hit in the Strait of Hormuz",
     "The IRGC claims mines laid around tankers; Trump drops talk of an Iran deal."),
    ("MIDDLE EAST", "RIYADH", "missiles",
     "Houthi missile debris injures four in Riyadh",
     "Debris falls on the Saudi capital as cross-border fire intensifies."),
    ("MIDDLE EAST", "WEST BANK", "protest",
     "Israel dismantles six settler outposts",
     "Troops clear the outposts days after an arson attack on a church."),
    ("AFRICA", "MAURITANIA", "ship",
     "Migrant boat sinks off Mauritania; 100+ feared dead",
     "Another Atlantic crossing ends in disaster off the West African coast."),
    ("ASIA", "BEIJING", "globe",
     "Kim Jong Un meets Xi in Beijing",
     "A first state visit as Pyongyang and Beijing reset their ties."),
    ("ASIA", "BOUGAINVILLE", "protest",
     "PNG parliament rejects Bougainville independence",
     "Lawmakers vote down the breakaway bid despite its referendum result."),
    ("EUROPE", "BERLIN", "probe",
     "Germany bets €6.7bn on space",
     "Berlin's package backs launchers, satellites and a bigger role in orbit."),
    ("US", "TECH — WASHINGTON", "chip",
     "Huang tells Senate Nvidia chips reached China",
     "The CEO testifies as export-control evasion moves centre stage."),
    ("WORLD", "CHINA — ROBOTS", "chip",
     "China proposes limits on bonding with robots",
     "Draft rules would rein in humanoid robots built to form attachments."),
    ("AMERICAS", "CANADA", "probe",
     "Export-permit system offline after AI cyberattack",
     "Ottawa investigates the intrusion; US agencies get an emergency patch order."),
    ("ASIA", "INDONESIA — FLORES", "quake",
     "M5.3 quake strikes off Ende, Flores",
     "The offshore tremor brings no tsunami threat; an M5.7 also hits Alaska."),
    ("SPORT", "PREMIER LEAGUE", "ball",
     "Newcastle beat Man Utd 2–1, Barnes twice",
     "United's third straight loss under Pochettino; Chelsea edge Palace at the death."),
    ("SPORT", "CHESS — GENEVA", "chess",
     "Gukesh held by Sindarov in title game seven",
     "The world championship stays level; O'Sullivan beats Robertson 6–3 in snooker."),
]

INDEX = [
    "Rubio warns the Ukraine war could spill over borders",
    "NATO foreign ministers gather in Brussels",
    "Gaza storm floods 20,000 shelters",
    "UN finds evidence of Israeli war crimes in Lebanon",
    "UAE quits the Sudan Quad mediation group",
    "DR Congo: 350+ civilian deaths in the east in 3 months",
    "Nepal's August flood toll nearly doubles to 5,366",
    "Pentagon: China has tested a space-based weapon",
    "Slovak Roma settlement evacuated after a deadly fire",
    "US transport secretary: the air traffic system 'is breaking'",
    "Moscow fines Valve $72,000",
    "Ford ends Cologne plant production in June 2028",
    "UK probes AI cyberattack on the pensions department",
    "CISA orders emergency patches across US agencies",
    "Gambia votes with marbles on Saturday",
    "Norway's governing party ousts the Nobel Peace Prize chair",
    "Quebec lawmakers refuse the oath to King Charles",
    "Snowflake jumps 8.5% as Salesforce sinks 10%",
    "Nvidia slides 3.16% in the chip sell-off",
    "Bitcoin ETFs bleed $4.18bn over ten days",
    "Silver leaps 3.82% to $44.92 an ounce",
    "December Fed hike odds reach 94%",
    "Brent crude holds at $95.50 a barrel",
    "Chelsea 2–1 Crystal Palace: Colwill scores in the 94th",
    "Brentford 1–1 Arsenal: Ouattara equalises on 88 minutes",
    "Haaland's 100th home goal as City beat Leeds 2–0",
    "Barcelona 2–1 Atletico: Yamal settles it late",
    "Real Madrid cruise past Sociedad 4–0",
    "Abhishek Sharma blasts 140 off 52 balls for Punjab",
    "Punjab's 326/7 sets a record 582-run match aggregate",
    "Jamaica's women beat the USWNT for the first time, 1–0",
    "Verstappen to race at Daytona with his own GT3 team",
    "O'Sullivan beats Robertson 6–3 at the UK Championship",
    "Trump drops talk of a deal with Iran",
    "IRGC claims mines laid around tankers in Hormuz",
    "Kharkiv bus station strike kills six",
    "German embassy damaged in the Kyiv strikes",
    "Epstein files act passes the House 419–4",
    "Senate passes the Epstein files act unanimously",
    "Spotify Wrapped: Bad Bunny most-streamed, a record fifth year",
    "Houthi debris injures four in Riyadh",
    "Israel clears six settler outposts in the West Bank",
    "M5.7 earthquake strikes Adak, Alaska",
    "China drafts rules on humanoid robot attachment",
]

# continent blobs on a 92 x 40 grid: (centre x, centre y, radius x, radius y)
BLOBS = [
    (16, 7, 13, 6), (20, 13, 7, 4), (9, 4, 6, 3),
    (24, 25, 5, 9), (22, 18, 4, 3),
    (46, 4, 5, 3),
    (50, 18, 6, 8), (48, 11, 5, 2),
    (67, 5, 15, 5), (72, 13, 8, 4), (61, 12, 5, 4), (78, 20, 7, 2),
    (88, 17, 4, 3), (82, 26, 6, 4),
]

# one pin per card, same grid: Hormuz, Riyadh, West Bank, Mauritania,
# Beijing, Papua New Guinea, Berlin, Washington, China, Canada,
# Flores, Newcastle, Geneva
PINS = [(57, 5), (55, 7), (53, 4), (43, 10), (75, 4), (87, 16), (50, 2),
        (13, 3), (74, 7), (11, 2), (81, 21), (48, 1), (49, 3)]


def on_land(gx, gy):
    for cx, cy, rx, ry in BLOBS:
        if ((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2 <= 1.0:
            return True
    return False


# -------------------------------------------------------------- layout
def masthead(d):
    d.line([EDGE, 46, PAGE_W - EDGE, 46], fill=INK, width=3)
    small = font(F_SANS_B, 30)
    d.text((EDGE, 62), "THE WORLD'S NEWS IN ONE PICTURE", font=small, fill=INK)
    right = "60 STORIES · 6 CONTINENTS · ALL FROM THURSDAY"
    d.text((PAGE_W - EDGE - d.textlength(right, font=small), 62), right,
           font=small, fill=INK)
    title = "Thursday 3 December 2026"
    tf = font(F_SERIF_B, 118)
    d.text(((PAGE_W - d.textlength(title, font=tf)) / 2, 108), title, font=tf, fill=INK)
    d.line([EDGE, 262, PAGE_W - EDGE, 262], fill=INK, width=5)
    d.line([EDGE, 272, PAGE_W - EDGE, 272], fill=INK, width=2)


def ticker(d):
    stats = [("7,404", "S&P 500 HOLDS FLAT"), ("$3,692", "GOLD +1.8% ON THE DAY"),
             ("<$60k", "BITCOIN BREAKS BELOW"), ("-10%", "SALESFORCE AFTER HOURS"),
             ("51,257", "DOW JUMPS 0.63%"), ("94%", "DEC FED HIKE ODDS")]
    y = 292
    colw = SPAN // 6
    big_f, small_f = font(F_SERIF_B, 56), font(F_SANS_B, 17)
    for i, (big, small) in enumerate(stats):
        x = EDGE + i * colw
        d.text((x + (colw - d.textlength(big, font=big_f)) / 2, y), big,
               font=big_f, fill=INK)
        d.text((x + (colw - d.textlength(small, font=small_f)) / 2, y + 68),
               small, font=small_f, fill=FAINT)
        if i:
            d.line([x, y + 4, x, y + 92], fill=FAINT, width=2)
    d.line([EDGE, y + 108, PAGE_W - EDGE, y + 108], fill=INK, width=3)
    return y + 124


def lead(d, y):
    height = 496
    d.rectangle([EDGE, y, PAGE_W - EDGE, y + height], outline=INK, width=3)
    art_missiles(d, (EDGE + 30, y + 170, EDGE + 800, y + height - 26))
    d.rectangle([EDGE + 30, y + 22, EDGE + 420, y + 62], fill=RED)
    d.text((EDGE + 48, y + 30), "THE DAY'S BIGGEST STORY",
           font=font(F_SANS_B, 24), fill=(255, 255, 255))
    lx = EDGE + 850
    d.text((lx, y + 26), "1  EUROPE · UKRAINE WAR — KYIV",
           font=font(F_SANS_B, 26), fill=RED)
    hy = para(d, lx, y + 66,
              "Russian strikes kill 25 across Ukraine; German embassy hit",
              font(F_SERIF_B, 64), INK, PAGE_W - EDGE - lx - 26, 78)
    para(d, lx, hy + 10,
         "A wave of Russian strikes kills 25 people across Ukraine and damages "
         "Germany's embassy in Kyiv; a bus station in Kharkiv is hit, killing six. "
         "Rubio warns the war could spill over as NATO ministers meet in Brussels.",
         font(F_SERIF, 31), INK, PAGE_W - EDGE - lx - 26, 42)
    return y + height + 22


def secondaries(d, y):
    height = 400
    half = (SPAN - 22) // 2
    stories = [
        ("2  US · WASHINGTON — THE EPSTEIN FILES",
         "Epstein Files Transparency Act II clears Congress",
         "The House passes it 419-4 and the Senate follows unanimously, sending the "
         "disclosure bill to Trump's desk after months of pressure.", "capitol"),
        ("3  GLOBAL · MARKETS — THE $60K BREAK",
         "Bitcoin breaks below $60,000 on a quantum warning",
         "An NSA post-quantum warning spooks crypto: bitcoin ETFs bleed $4.18bn in ten "
         "days, while gold climbs 1.8% and Salesforce sinks 10% after hours.", "chart_down"),
    ]
    for i, (kick, head, deck, art) in enumerate(stories):
        x = EDGE + i * (half + 22)
        d.rectangle([x, y, x + half, y + height], outline=INK, width=3)
        ART[art](d, (x + half - 330, y + 16, x + half - 24, y + 150))
        d.text((x + 24, y + 20), kick, font=font(F_SANS_B, 24), fill=RED)
        hy = para(d, x + 24, y + 58, head, font(F_SERIF_B, 44), INK, half - 380, 54)
        para(d, x + 24, max(hy + 8, y + 168), deck, font(F_SERIF, 27), INK,
             half - 48, 36)
    return y + height + 22


def card_grid(d, y):
    rows = [CARDS[:5], CARDS[5:9], CARDS[9:]]
    num = 4
    for row in rows:
        n = len(row)
        cw = (SPAN - (n - 1) * 18) // n
        ch = 396
        for i, (region, place, art, head, deck) in enumerate(row):
            x = EDGE + i * (cw + 18)
            d.rectangle([x, y, x + cw, y + ch], outline=INK, width=2)
            ART[art](d, (x + 16, y + 10, x + cw - 16, y + 136))
            d.rectangle([x, y + 146, x + cw, y + 182], fill=REGION_INK[region])
            d.text((x + 14, y + 153), f"{region} · {place}",
                   font=font(F_SANS_B, 18), fill=(255, 255, 255))
            d.text((x + 14, y + 192), f"{num}", font=font(F_SANS_B, 24), fill=RED)
            hy = para(d, x + 54, y + 190, head, font(F_SERIF_B, 26), INK, cw - 68, 32)
            para(d, x + 14, hy + 4, deck, font(F_SERIF, 21), INK, cw - 28, 27)
            num += 1
        y += ch + 18
    return y


def map_and_numbers(d, y):
    band = 360
    d.line([EDGE, y, PAGE_W - EDGE, y], fill=INK, width=3)
    d.text((EDGE, y + 14), "WHERE IT HAPPENED", font=font(F_SANS_B, 28), fill=INK)
    cell = 7
    mx, my = EDGE + 6, y + 62
    for gy in range(40):
        for gx in range(92):
            if on_land(gx, gy):
                cx, cy = mx + gx * cell, my + gy * cell
                d.ellipse([cx, cy, cx + 4, cy + 4], fill=DOT)
    num_f = font(F_SANS_B, 17)
    for pi, (px, py) in enumerate(PINS):
        cx, cy = mx + px * cell, my + py * cell
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=RED)
        label = str(pi + 1)
        d.text((cx - d.textlength(label, font=num_f) / 2, cy - 10), label,
               font=num_f, fill=(255, 255, 255))
    d.text((EDGE, y + band - 8),
           "Pins mark the 13 illustrated stories above. One picture, one day — every story "
           "happened or was first reported on Thursday 3 December 2026.",
           font=font(F_SERIF, 21), fill=FAINT)
    nx = EDGE + 1090
    d.text((nx, y + 14), "THE DAY IN NUMBERS", font=font(F_SANS_B, 28), fill=INK)
    nums = [("25", "killed in Russia's strikes across Ukraine"),
            ("419-4", "the House vote for the Epstein files act"),
            ("$60k", "bitcoin breaks below it on quantum fears"),
            ("94%", "odds of a December Fed rate hike"),
            ("5,366", "Nepal's revised August flood toll"),
            ("100", "Haaland's home goals for Man City")]
    ny = y + 58
    for big, small in nums:
        d.text((nx, ny), big, font=font(F_SERIF_B, 40), fill=RED)
        d.text((nx + 240, ny + 12), small, font=font(F_SERIF, 24), fill=INK)
        ny += 46
    return y + band + 16


def index_block(d, y):
    d.line([EDGE, y, PAGE_W - EDGE, y], fill=INK, width=3)
    d.text((EDGE, y + 12), "ALSO ON THURSDAY 3 DECEMBER",
           font=font(F_SANS_B, 28), fill=INK)
    iy = y + 56
    colw = (SPAN - 40) // 2
    per = (len(INDEX) + 1) // 2
    for ci in range(2):
        x = EDGE + ci * (colw + 40)
        yy = iy
        for j, item in enumerate(INDEX[ci * per:(ci + 1) * per]):
            n = ci * per + j + 1
            d.text((x, yy), f"{n}.", font=font(F_SANS_B, 21), fill=RED)
            lines = wrap_lines(d, item, font(F_SERIF, 22), colw - 52)
            for li, line in enumerate(lines):
                d.text((x + 52, yy + li * 28), line, font=font(F_SERIF, 22), fill=INK)
            yy += 28 * len(lines) + 7
            d.line([x, yy - 3, x + colw, yy - 3], fill=RULE_SOFT, width=1)
    return iy + per * 35 + 30


def main():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    y = ticker(d)
    y = lead(d, y + 12)
    y = secondaries(d, y)
    y = card_grid(d, y)
    y = map_and_numbers(d, y)
    index_block(d, y)
    d.line([EDGE, PAGE_H - 64, PAGE_W - EDGE, PAGE_H - 64], fill=INK, width=2)
    foot = font(F_SERIF, 20)
    d.text((EDGE, PAGE_H - 52),
           "Compiled from the day's wire and public reports. Claims by officials are reported as claims.",
           font=foot, fill=FAINT)
    right = "Original drawings."
    d.text((PAGE_W - EDGE - d.textlength(right, font=foot), PAGE_H - 52), right,
           font=foot, fill=FAINT)
    out = os.path.join(HERE, "entry.png")
    img.save(out)
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
