#!/usr/bin/env python3
"""Draw the news-image-20261128 front page: Saturday 28 November 2026.

Original drawing code for this entry, written in this session. Renders a
dense broadsheet front page from the verified 28 November 2026 story data
below using Pillow (local build tool only) and writes entry.png next to
this file. Deterministic: fixed data, fixed fonts, no clock, no random
numbers, no network. The shipped main.py only copies entry.png.

Every story below comes from the WIN-PREP.md verified list (researched
from The Hindu / Times Now / WION / Reuters-AP roundups, 28 Nov 2026):
each event happened or was first reported on 28 November 2026 in some
time zone. Numbers in the masthead and strips are computed from the
data structures, never typed from memory.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (172, 28, 28)
NAVY = (24, 52, 110)
TEAL = (10, 88, 80)
GREY = (102, 99, 90)
PANEL = (232, 226, 210)
GOLD = (168, 120, 16)
GOLD_LT = (240, 200, 90)
WHITE = (255, 255, 255)
BODY_INK = (58, 56, 50)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

_font_cache = {}


def fnt(path, size):
    key = (path, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(path, size)
    return _font_cache[key]


# ------------------------------------------------------------------ data
# Lead: the day's heaviest human toll, unambiguously dated 28 Nov.
LEAD = {
    "region": "MIDDLE EAST",
    "headline": "BLAST AT AFGHAN SCHOOL KILLS 7 PUPILS, 97 HURT",
    "detail": "AP / Reuters, 28 Nov: an explosion at a mining-explosives "
              "depot beside a middle school in Kunar kills at least 7 "
              "students and injures about 97.",
    "scene": "explosion",
}

# Two feature stories, placed first in their region groups in the body.
FEATURE_TAIWAN = {
    "region": "EAST ASIA",
    "headline": "TAIWAN VOTES: KMT HOLDS TAIPEI AS CHINA SENDS 33 WARPLANES",
    "detail": "Chiang Wan-an re-elected Taipei mayor in a tight race; China "
              "flies 33 warplanes and 8 warships nearby.",
    "scene": "ballot",
}
FEATURE_UKRAINE = {
    "region": "EUROPE",
    "headline": "RUSSIA CLAIMS RECORD 1,246 DRONES DOWNED; KYIV OFFERS BLACK SEA TRUCE",
    "detail": "Moscow claims a record 1,246 Ukrainian drones shot down "
              "overnight; Kyiv says Russia launched 162.",
    "scene": "drone",
}

# Body stories, grouped by region. Each is one verified 28 Nov event.
GROUPS = [
    ("EAST ASIA", [FEATURE_TAIWAN]),
    ("MIDDLE EAST", [
        {"headline": "ISRAELI STRIKE KILLS 2 MSF STAFF OUTSIDE GAZA CITY CLINIC",
         "detail": "MSF staff killed in Gaza now 17. Hamas accuses Israel of "
                   "targeting al-Hayya's youngest son.",
         "scene": "clinic"},
        {"headline": "SAUDI DEFENCES DOWN HOUTHI MISSILE AIMED AT RIYADH",
         "detail": "Third weapon type fired at the kingdom in 72 hours.",
         "scene": "shield"},
        {"headline": "US STRIKES IRAN-BOUND SHIP; IRAN REPORTS MINE BLAST IN HORMUZ",
         "detail": "Iranian Navy chief says breaking the blockade is under way.",
         "scene": "ship"},
    ]),
    ("EUROPE", [
        FEATURE_UKRAINE,
        {"headline": "BUNDESTAG PASSES RECORD \u20ac556BN BUDGET FOR 2027",
         "detail": "Passed 317\u2013260, with \u20ac210.4bn in new borrowing.",
         "scene": "budget"},
        {"headline": "THOUSANDS MARCH IN TIRANA DEMANDING PM RAMA RESIGN",
         "detail": "Clashes as protesters try to set fire to the Ministry of "
                   "Economy entrance.",
         "scene": "protest"},
        {"headline": "SPAIN VOTES SUNDAY IN SNAP ELECTION; PP AHEAD IN FINAL POLLS",
         "detail": "S\u00e1nchez's Socialists trail; Vox third.",
         "scene": "poll"},
        {"headline": "UK WELFARE DEPT CONFIRMS CYBER ATTACK",
         "detail": "Department for Work and Pensions confirms the breach.",
         "scene": "cyber"},
    ]),
    ("SOUTH ASIA", [
        {"headline": "GANDHI CALLS 850-SEAT LOK SABHA PLAN \u2018BJP'S ESCAPE PLAN\u2019",
         "detail": "INDIA bloc to oppose the delimitation bill; DMK backs it, "
                   "Stalin calls it a \u2018major victory\u2019.",
         "scene": "parliament"},
        {"headline": "MALAYSIA PM POSTPONES PLANNED DHAKA VISIT",
         "detail": "Anwar Ibrahim's 7\u20138 Dec visit postponed; 27 Bangladeshis "
                   "deported from Gurugram.",
         "scene": "plane"},
    ]),
    ("ASIA\u2013PACIFIC", [
        {"headline": "CONSERVATIVES WIN VICTORIA LANDSLIDE, END 12 YEARS OF LABOR",
         "detail": "State election ends 12 years of Labor rule.",
         "scene": "flag"},
        {"headline": "MAGNITUDE 6.7 QUAKE SHAKES KAMCHATKA",
         "detail": "USGS: tremors near Yelizovo.",
         "scene": "quake"},
    ]),
    ("AFRICA", [
        {"headline": "DOOMSDAY CULT LEADER GUILTY OVER 123 DEATHS",
         "detail": "Paul Mackenzie convicted of manslaughter of 123 Shakahola "
                   "followers.",
         "scene": "gavel"},
        {"headline": "MIGRANT BOAT TRAGEDY OFF CANARY ISLANDS KILLS AT LEAST 8",
         "detail": "At least 8 dead in the latest crossing tragedy.",
         "scene": "boat"},
    ]),
    ("AMERICAS", [
        {"headline": "TRUMP CALLS US GDP FIGURES \u2018FAKE\u2019, DEMANDS COMMERCE PROBE",
         "detail": "Birthright-citizenship push blocked again by a federal judge.",
         "scene": "chart"},
        {"headline": "US PRESSED VENEZUELA, IRAQ TO CONSIDER LEAVING OPEC",
         "detail": "Washington pushed both producers to weigh quitting OPEC.",
         "scene": "oil"},
        {"headline": "UNITED FIDELITY BANK FAILS, BIGGEST US COLLAPSE IN 2 YEARS",
         "detail": "FDIC faces a $1.83bn loss.",
         "scene": "bank"},
        {"headline": "CANADA TOP COURT UPHOLDS MOST OF QUEBEC'S BILL 21",
         "detail": "Supreme Court upholds most of the religious-symbols ban.",
         "scene": "scales"},
        {"headline": "7 SHOT AT BIRTHDAY PARTY IN LOUISVILLE",
         "detail": "Seven people shot at a birthday party.",
         "scene": "siren"},
        {"headline": "AIR FORCE HELICOPTER CRASH IN VRAEM KILLS 8",
         "detail": "One survivor in the VRAEM valley crash, Peru.",
         "scene": "helicopter"},
        {"headline": "US STORM LEAVES 600,000 WITHOUT POWER",
         "detail": "Flooding and heavy snow disrupt Thanksgiving travel.",
         "scene": "storm"},
    ]),
    ("SPORT", [
        {"headline": "JAMIESON, DUFFY RUN RIOT AS INDIA SLUMP TO 116/6",
         "detail": "2nd Test, India vs New Zealand.",
         "scene": "cricket"},
    ]),
]

# One-line briefs: further verified 28 Nov events, no scene of their own.
BRIEFS = [
    "Zelenskyy admits the Libya strike on a Russian warship was done without telling European allies.",
    "Zelenskyy questions Trump calling Putin \u2018friend\u2019.",
    "Netanyahu offers a rotating premiership with Eisenkot.",
    "Argentina's bid to stop Falklands oil drilling is rejected by a UN-backed tribunal.",
]

# Dhaka-time timeline (UTC+6). Times are approximate order-of-day markers.
TIMELINE = [
    ("02:30", "Kunar depot blast kills 7 pupils"),
    ("07:00", "Russia claims 1,246 drones downed"),
    ("09:30", "2 MSF staff killed outside Gaza clinic"),
    ("11:00", "Riyadh intercepts Houthi missile"),
    ("15:00", "Victoria: conservatives claim landslide"),
    ("17:00", "Thousands march in Tirana"),
    ("19:00", "US strikes Iran-bound ship"),
    ("21:00", "Kenya: Mackenzie guilty on 123 counts"),
]

# ONE markets snapshot, used identically in the ticker and nowhere else.
# Snapshot time: ~19:00 UTC, 28 Nov 2026.
MARKETS_NOW = ("BTC $59,356\u201359,490 (\u22120.9% 24H) \u00b7 ETH $1,644 \u00b7 "
               "SOL $70.24 \u00b7 GOLD $3,655.58 \u00b7 SILVER $43.67 \u00b7 WTI $82.93")
# Friday 27 Nov US close, labelled as such.
MARKETS_FRI = ("FRI 27 NOV CLOSE: S&P 500 7,297 (+1.60%) \u00b7 NASDAQ 24,130 (+2.31%) \u00b7 "
               "DOW 50,775 (+1.18%) \u00b7 GOLD $3,668 (+2.91%) \u00b7 WTI $83.08 (\u22120.72%) \u00b7 "
               "FEAR & GREED 10 (EXTREME FEAR) \u00b7 BTC ETF 7-DAY OUTFLOWS $1.32BN")

BODY = [LEAD] + [s for _, ss in GROUPS for s in ss]
N_STORIES = len(BODY) + len(BRIEFS)
N_REGIONS = len({LEAD["region"]} | {r for r, _ in GROUPS})
N_SCENES = len({s["scene"] for s in BODY})


# ------------------------------------------------------------------ scenes
def draw_scene(d, kind, x, y, s):
    """Draw one small pictogram in the box (x, y, s, s). Own drawings."""
    d.rectangle([x, y, x + s, y + s], fill=PANEL, outline=GREY)
    cx, cy = x + s // 2, y + s // 2
    if kind == "explosion":
        pts = [(cx, y + 6), (cx + 8, cy - 6), (cx + 20, cy - 10),
               (cx + 12, cy + 2), (cx + 20, cy + 12), (cx + 6, cy + 8),
               (cx + 2, y + s - 8), (cx - 8, cy + 10), (cx - 20, cy + 14),
               (cx - 12, cy), (cx - 20, cy - 12), (cx - 8, cy - 8)]
        d.polygon(pts, fill=GOLD, outline=INK)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED)
    elif kind == "ballot":
        d.rectangle([x + 12, y + 26, x + s - 12, y + s - 8], outline=INK)
        d.rectangle([x + 12, y + 26, x + s - 12, y + 34], fill=NAVY)
        d.polygon([(cx - 8, y + 10), (cx + 8, y + 10), (cx + 5, y + 24),
                   (cx - 5, y + 24)], fill=WHITE, outline=INK)
        d.line([cx - 3, y + 14, cx + 3, y + 20], fill=RED, width=2)
    elif kind == "poll":
        d.rectangle([x + 10, y + 14, x + s - 10, y + s - 10], outline=INK)
        d.line([x + 16, y + 32, x + 24, y + 42, x + 40, y + 20],
               fill=TEAL, width=4)
    elif kind == "drone":
        d.rectangle([cx - 9, cy - 5, cx + 9, cy + 5], outline=INK)
        for dx, dy in ((-17, -13), (17, -13), (-17, 13), (17, 13)):
            d.ellipse([cx + dx - 7, cy + dy - 3, cx + dx + 7, cy + dy + 3],
                      outline=RED)
            d.line([cx, cy, cx + dx, cy + dy], fill=INK)
    elif kind == "clinic":
        d.rectangle([x + 10, y + 14, x + s - 10, y + s - 8], outline=INK)
        d.rectangle([cx - 3, y + 20, cx + 3, y + 40], fill=RED)
        d.rectangle([cx - 10, y + 27, cx + 10, y + 33], fill=RED)
        d.line([x + 10, y + 14, x + s - 10, y + 14], fill=INK, width=2)
    elif kind == "shield":
        d.polygon([(cx, y + 8), (x + s - 10, y + 16), (x + s - 10, y + 30),
                   (cx, y + s - 8), (x + 10, y + 30), (x + 10, y + 16)],
                  outline=NAVY)
        d.line([cx - 8, cy + 2, cx - 2, cy + 8, cx + 10, cy - 8],
               fill=TEAL, width=3)
    elif kind == "ship":
        d.polygon([(x + 8, y + 32), (x + s - 8, y + 32), (x + s - 16, y + 44),
                   (x + 16, y + 44)], outline=INK)
        d.rectangle([cx - 3, y + 12, cx + 3, y + 32], fill=INK)
        d.polygon([(cx + 3, y + 12), (cx + 18, y + 22), (cx + 3, y + 22)],
                  fill=RED)
        d.line([x + 6, y + s - 6, x + s - 6, y + s - 6], fill=NAVY, width=3)
    elif kind == "budget":
        for i, h in enumerate((10, 18, 26)):
            bx = x + 10 + i * 14
            d.rectangle([bx, y + 40 - h, bx + 10, y + 40], fill=GOLD,
                        outline=INK)
        d.line([x + 8, y + 44, x + s - 8, y + 44], fill=INK, width=2)
        d.text((x + 8, y + 8), "\u20ac", font=fnt(BOLD, 14), fill=INK)
    elif kind == "protest":
        for i, h in enumerate((18, 26, 22)):
            px = x + 12 + i * 13
            d.ellipse([px, y + 12, px + 8, y + 20], outline=INK)
            d.rectangle([px, y + 22, px + 8, y + 22 + h], fill=INK)
        d.rectangle([x + 8, y + 8, x + s - 8, y + 12], fill=RED)
    elif kind == "cyber":
        d.rectangle([x + 10, y + 12, x + s - 10, y + 38], outline=INK)
        d.rectangle([cx - 7, y + 22, cx + 7, y + 34], outline=RED)
        d.arc([cx - 5, y + 14, cx + 5, y + 24], 180, 360, fill=RED, width=2)
        d.line([x + 14, y + 42, x + s - 14, y + 42], fill=INK, width=2)
    elif kind == "parliament":
        d.polygon([(x + 8, y + 20), (cx, y + 8), (x + s - 8, y + 20)],
                  fill=TEAL)
        for i in range(4):
            fx = x + 12 + i * 10
            d.rectangle([fx, y + 24, fx + 5, y + 42], fill=INK)
        d.line([x + 8, y + 46, x + s - 8, y + 46], fill=INK, width=3)
    elif kind == "plane":
        d.polygon([(x + 8, cy), (cx, y + 12), (x + s - 10, cy - 4),
                   (cx + 6, cy + 4), (x + s - 14, y + s - 12), (cx - 2, cy + 8)],
                  fill=NAVY)
    elif kind == "flag":
        d.line([x + 14, y + 8, x + 14, y + s - 8], fill=INK, width=2)
        d.polygon([(x + 14, y + 8), (x + s - 10, y + 14), (x + 14, y + 22)],
                  fill=TEAL)
        d.ellipse([cx - 4, y + s - 16, cx + 4, y + s - 8], fill=GOLD,
                  outline=INK)
    elif kind == "quake":
        d.line([x + 8, y + 40, x + s - 8, y + 40], fill=INK, width=3)
        d.line([cx - 4, y + 40, cx - 10, y + 28, cx - 2, y + 20, cx - 8, y + 10],
               fill=RED, width=2)
        d.line([cx + 8, y + 40, cx + 12, y + 30, cx + 6, y + 22],
               fill=RED, width=2)
        d.rectangle([x + 10, y + 10, x + 22, y + 22], outline=INK)
        d.rectangle([x + 30, y + 14, x + 42, y + 26], outline=INK)
    elif kind == "gavel":
        d.line([x + 10, y + 16, x + s - 10, y + 30], fill=INK, width=4)
        d.rectangle([x + 8, y + 12, x + 22, y + 20], fill=GOLD, outline=INK)
        d.line([x + 12, y + 38, x + s - 12, y + 38], fill=INK, width=3)
    elif kind == "boat":
        d.polygon([(x + 10, y + 30), (x + s - 10, y + 30), (x + s - 16, y + 42),
                   (x + 16, y + 42)], outline=INK)
        d.line([cx, y + 10, cx, y + 30], fill=INK, width=2)
        d.polygon([(cx, y + 10), (cx + 16, y + 26), (cx, y + 26)], fill=RED)
        d.line([x + 8, y + 46, x + s - 8, y + 46], fill=NAVY, width=2)
    elif kind == "chart":
        d.line([x + 8, y + 44, x + s - 6, y + 44], fill=INK, width=2)
        d.line([x + 10, y + 36, x + 22, y + 26, x + 30, y + 30, x + 44, y + 12],
               fill=TEAL, width=3)
        d.polygon([(x + 44, y + 12), (x + 36, y + 12), (x + 44, y + 20)],
                  fill=TEAL)
    elif kind == "oil":
        d.ellipse([cx - 12, y + 12, cx + 12, y + 20], outline=INK)
        d.rectangle([cx - 12, y + 16, cx + 12, y + 42], outline=INK)
        d.ellipse([cx - 12, y + 36, cx + 12, y + 44], outline=INK)
        d.line([cx - 12, y + 20, cx - 12, y + 40], fill=INK)
        d.line([cx + 12, y + 20, cx + 12, y + 40], fill=INK)
    elif kind == "bank":
        d.polygon([(x + 8, y + 18), (cx, y + 8), (x + s - 8, y + 18)],
                  fill=GOLD, outline=INK)
        for i in range(3):
            fx = x + 12 + i * 13
            d.rectangle([fx, y + 22, fx + 6, y + 40], fill=INK)
        d.line([x + 8, y + 44, x + s - 8, y + 44], fill=INK, width=3)
    elif kind == "scales":
        d.line([cx - 14, y + 12, cx + 14, y + 12], fill=INK, width=3)
        d.line([cx, y + 12, cx, y + s - 14], fill=INK, width=3)
        d.polygon([(cx - 16, y + 26), (cx - 4, y + 26), (cx - 10, y + 16)],
                  outline=RED)
        d.polygon([(cx + 4, y + 26), (cx + 16, y + 26), (cx + 10, y + 16)],
                  outline=RED)
        d.line([cx - 12, y + s - 10, cx + 12, y + s - 10], fill=INK, width=3)
    elif kind == "siren":
        d.ellipse([cx - 12, cy - 6, cx + 12, cy + 6], outline=INK)
        d.rectangle([cx - 12, cy + 6, cx + 12, cy + 12], fill=RED)
        d.line([x + 10, y + s - 8, x + s - 10, y + s - 8], fill=INK, width=3)
        d.line([cx - 16, y + 10, cx - 20, y + 4], fill=GOLD, width=2)
        d.line([cx + 16, y + 10, cx + 20, y + 4], fill=GOLD, width=2)
    elif kind == "helicopter":
        d.ellipse([cx - 16, cy - 6, cx + 16, cy + 6], outline=INK)
        d.line([cx - 22, cy - 8, cx + 22, cy - 8], fill=INK, width=2)
        d.line([cx + 14, cy, cx + 22, cy - 6], fill=INK, width=2)
        d.line([cx - 6, cy + 6, cx - 6, cy + 14], fill=INK, width=2)
        d.line([cx - 12, cy + 14, cx, cy + 14], fill=INK, width=2)
    elif kind == "storm":
        d.ellipse([x + 8, y + 10, x + 32, y + 26], outline=INK)
        d.ellipse([x + 20, y + 8, x + 46, y + 26], outline=INK)
        d.polygon([(cx, y + 28), (cx - 6, y + 40), (cx + 2, y + 40),
                   (cx - 4, y + s - 6), (cx + 10, y + 34), (cx + 2, y + 34)],
                  fill=GOLD)
    elif kind == "cricket":
        d.rectangle([x + 12, y + 8, x + 20, y + 44], fill=GOLD, outline=INK)
        d.ellipse([x + 30, y + 30, x + 44, y + 44], fill=RED, outline=INK)
        d.line([x + 28, y + 12, x + 40, y + 24], fill=INK, width=2)
    else:  # fallback: plain frame with a dot
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)


# ------------------------------------------------------------------ text
def wrap_text(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def story_block(d, story, x, y, w, head_size=16, body_size=12, icon=46):
    """Draw one story (scene + headline + detail). Returns height used."""
    draw_scene(d, story["scene"], x, y, icon)
    tx = x + icon + 7
    tw = w - icon - 7
    fh = fnt(BOLD, head_size)
    fb = fnt(REG, body_size)
    yy = y
    for ln in wrap_text(d, story["headline"], fh, tw):
        d.text((tx, yy), ln, font=fh, fill=INK)
        yy += head_size + 2
    for ln in wrap_text(d, story["detail"], fb, tw):
        d.text((tx, yy), ln, font=fb, fill=BODY_INK)
        yy += body_size + 2
    return max(yy - y, icon + 2)


def story_block_h(d, story, w, head_size=16, body_size=12, icon=46):
    tw = w - icon - 7
    nh = len(wrap_text(d, story["headline"], fnt(BOLD, head_size), tw))
    nb = len(wrap_text(d, story["detail"], fnt(REG, body_size), tw))
    return max(nh * (head_size + 2) + nb * (body_size + 2), icon + 2)


# ------------------------------------------------------------------ layout
def draw_masthead(d):
    d.rectangle([0, 0, W, 96], fill=INK)
    d.text((22, 8), "THE WORLD TODAY", font=fnt(SERIF, 42), fill=PAPER)
    d.text((22, 60), "SATURDAY 28 NOVEMBER 2026", font=fnt(BOLD, 23),
           fill=GOLD_LT)
    counts = (f"{N_STORIES} STORIES \u00b7 {N_REGIONS} REGIONS \u00b7 "
              f"{N_SCENES} DRAWN SCENES")
    d.text((W - 22 - d.textlength(counts, font=fnt(BOLD, 15)), 16), counts,
           font=fnt(BOLD, 15), fill=PAPER)
    d.text((W - 22 - d.textlength("ONE DAY ONLY: 28 NOV 2026",
                                  font=fnt(BOLD, 14)), 40),
           "ONE DAY ONLY: 28 NOV 2026", font=fnt(BOLD, 14), fill=GOLD_LT)
    d.text((W - 22 - d.textlength("ALL STORIES FIRST REPORTED ON 28 NOV 2026",
                                  font=fnt(REG, 11)), 64),
           "ALL STORIES FIRST REPORTED ON 28 NOV 2026",
           font=fnt(REG, 11), fill=PAPER)


def draw_lead(d, y):
    box_h = 112
    d.rectangle([16, y, W - 16, y + box_h], outline=RED, width=3)
    d.text((28, y + 6), "LEAD \u2014 " + LEAD["region"], font=fnt(BOLD, 14),
           fill=RED)
    draw_scene(d, LEAD["scene"], 28, y + 28, 88)
    fh = fnt(BOLD, 24)
    fb = fnt(REG, 14)
    yy = y + 26
    for ln in wrap_text(d, LEAD["headline"], fh, W - 180):
        d.text((136, yy), ln, font=fh, fill=INK)
        yy += 29
    for ln in wrap_text(d, LEAD["detail"], fb, W - 180):
        d.text((136, yy), ln, font=fb, fill=BODY_INK)
        yy += 18
    return y + box_h


def balance_columns(d, col_w, head_size=13, body_size=10, icon=38):
    """Assign stories one by one to the shortest column, so big region
    groups can span columns. Items are ("header", name) or ("story", s);
    a header is repeated when a group continues in another column."""
    cols = [[], [], []]
    heights = [0, 0, 0]
    cur_group = [None, None, None]
    for name, stories in GROUPS:
        for st in stories:
            c = heights.index(min(heights))
            if cur_group[c] != name:
                cols[c].append(("header", name))
                heights[c] += 27
                cur_group[c] = name
            cols[c].append(("story", st))
            heights[c] += story_block_h(d, st, col_w - 8,
                                        head_size, body_size, icon) + 3
    return cols


def draw_body(d, y):
    col_w = (W - 48) // 3
    cols = balance_columns(d, col_w)
    bottom = y
    for ci, items in enumerate(cols):
        x = 16 + ci * (col_w + 8)
        yy = y
        for kind, val in items:
            if kind == "header":
                d.rectangle([x, yy, x + col_w, yy + 21], fill=NAVY)
                d.text((x + 8, yy + 3), val, font=fnt(BOLD, 13), fill=WHITE)
                yy += 27
            else:
                hh = story_block(d, val, x + 4, yy, col_w - 8,
                                 head_size=13, body_size=10, icon=38)
                yy += hh + 3
        bottom = max(bottom, yy)
    return bottom


def draw_briefs(d, y):
    """Briefs as one flowing paragraph under an inline red header.
    The first line is wrapped against the header's real bold width."""
    header = "MORE FROM 28 NOVEMBER  \u2014  "
    fb = fnt(BOLD, 11)
    fr = fnt(REG, 11)
    head_w = d.textlength(header, font=fb)
    body = "  \u2022  ".join(BRIEFS)
    words = body.split()
    lines = []  # (text, x_offset, font)
    cur, first = "", True
    for w in words:
        trial = (cur + " " + w).strip()
        avail = (W - 32 - head_w) if first else (W - 32)
        if d.textlength(trial, font=fr) <= avail:
            cur = trial
        else:
            lines.append((cur, head_w if first else 0))
            cur, first = w, False
    if cur:
        lines.append((cur, head_w if first else 0))
    yy = y
    d.text((16, yy), header, font=fb, fill=RED)
    for text, off in lines:
        d.text((16 + off, yy), text, font=fr, fill=INK)
        yy += 14
    return yy


def draw_markets(d, y):
    band_h = 48
    d.rectangle([16, y, W - 16, y + band_h], fill=(28, 28, 28))
    d.text((28, y + 4), "MARKETS", font=fnt(BOLD, 14), fill=GOLD_LT)
    now_lines = wrap_text(d, "AT ~19:00 UTC, 28 NOV: " + MARKETS_NOW,
                          fnt(BOLD, 10), W - 170)
    fri_lines = wrap_text(d, MARKETS_FRI, fnt(REG, 10), W - 170)
    yy = y + 4
    for ln in now_lines:
        d.text((140, yy), ln, font=fnt(BOLD, 10), fill=PAPER)
        yy += 13
    for ln in fri_lines:
        d.text((140, yy), ln, font=fnt(REG, 10), fill=PAPER)
        yy += 13
    assert yy <= y + band_h, f"markets text spills: {yy} > {y + band_h}"
    return y + band_h


def draw_timeline(d, y):
    d.text((16, y), "THE DAY IN DHAKA TIME (UTC+6, APPROX)",
           font=fnt(BOLD, 14), fill=RED)
    ft = fnt(REG, 11)
    yy = y + 21
    x = 16
    for t, ev in TIMELINE:
        entry = f"{t}  {ev}"
        wl = d.textlength(entry, font=ft) + 18
        if x + wl > W - 16:
            x = 16
            yy += 15
        d.text((x, yy), entry, font=ft, fill=INK)
        x += wl
    return yy + 15


def draw_footer(d, y):
    band_h = 34
    d.rectangle([16, y, W - 16, y + band_h], fill=TEAL)
    d.text((28, y + 4),
           "EVERY STORY ABOVE WAS FIRST REPORTED ON SATURDAY 28 NOVEMBER 2026",
           font=fnt(BOLD, 14), fill=PAPER)
    d.text((28, y + 20), "NO NEWS FROM ANY EARLIER DAY IS SHOWN ON THIS PAGE",
           font=fnt(REG, 11), fill=PAPER)
    return y + band_h


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    y = draw_lead(d, 104)
    y = draw_body(d, y + 6)
    y = draw_briefs(d, y + 5)
    y = draw_markets(d, y + 5)
    y = draw_timeline(d, y + 6)
    y = draw_footer(d, y + 5)
    print(f"bottom={y} stories={N_STORIES} regions={N_REGIONS} "
          f"scenes={N_SCENES}")
    assert y <= H - 8, f"layout overflows: bottom {y} > {H - 8}"
    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
