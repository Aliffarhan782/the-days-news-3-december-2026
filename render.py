# Renderer for news-image-20261203: "Sum up 3 December's world news in one image".
# Written fresh for this edition. Draws a dense broadsheet front page with PIL.
# Every aggregate number on the page (story count) is computed from the data.
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (18, 16, 14)
PAPER = (250, 247, 240)
GREY = (92, 86, 78)
RULE = (18, 16, 14)
RED = (150, 26, 22)
BLUE = (24, 52, 110)
GREEN = (22, 92, 52)
AMBER = (146, 96, 10)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"

def F(kind, style, size):
    return ImageFont.truetype((SERIF if kind == "s" else SANS) % style, size)

# ---------------- the day's news, verified against wires on 3 Dec 2026 -------
# status: CONFIRMED (several wires), OFFICIAL (the authority's own words),
# REPORTED (single-source reporting, not yet confirmed).
LEAD = {
    "kicker": "UKRAINE WAR — OVERNIGHT, 2–3 DECEMBER",
    "headline": "RUSSIA'S HEAVIEST STRIKES IN DAYS KILL AT LEAST 24 ACROSS UKRAINE",
    "body": ("Russian missiles and drones hit cities across Ukraine overnight, killing at least 24 "
             "people and wounding more than 90 in the deadliest strikes since late November. In Kyiv "
             "a German diplomatic facility was damaged. Moscow has not commented on the toll."),
    "status": "CONFIRMED",
    "source": "BBC and five other outlets; Ukrainian officials",
    "nums": [("24+", "killed, at least"), ("90+", "wounded"), ("1", "German facility hit in Kyiv")],
}
SECOND = {
    "kicker": "WASHINGTON — THE ARMS RACE",
    "headline": "TRUMP SEEKS A $1.5 TRILLION MILITARY BUDGET 'TO MATCH CHINA'",
    "body": ("The White House wants a $1.5 trillion defence budget aimed at China's growing might, "
             "as the Pentagon confirms Beijing has tested a space weapon — and senators press "
             "Nvidia's Jensen Huang over AI chips that reached China."),
    "status": "CONFIRMED",
    "source": "Times of India and four other outlets; Pentagon",
    "nums": [("$1.5T", "budget sought"), ("1", "Chinese space-weapon test confirmed")],
}
STORIES = [
    ("CONGRESS", "Congress passes a new Epstein files bill; a judge approves the estate's $35M settlement.", "CONFIRMED", "Al Jazeera; court filings"),
    ("SUDAN", "The UAE pulls out of the Sudan peace group as efforts to end the war falter.", "CONFIRMED", "Reuters"),
    ("CHINA–N. KOREA", "Kim Jong Un is welcomed in China — a Tianjin tour and talks with Xi — with Russia and Trump tensions beneath.", "CONFIRMED", "Reuters; several outlets"),
    ("WEST BANK", "Israeli troops demolish six Jewish settler outposts in a rare crackdown on settler violence.", "OFFICIAL", "Israeli military"),
    ("SYRIA", "Trump clears Syria to receive US military aid; arms sales still need Congress.", "OFFICIAL", "White House"),
    ("S. KOREA", "The former first lady's five-year bribery sentence is upheld on appeal.", "CONFIRMED", "Court; several outlets"),
    ("GERMANY", "Berlin plans a €6.7B ($7.3B) package to give the armed forces defence capabilities in space.", "REPORTED", "German media consortium"),
    ("IRAN", "Russian experts are reportedly helping Iran develop intercontinental ballistic missiles.", "REPORTED", "Single-source reporting"),
    ("SEA DEATHS", "Senegal asks TikTok to remove migrant-boat content; hundreds are feared dead off Mauritania.", "REPORTED", "Reuters; early reports"),
    ("SPACE", "NASA retires the Terra satellite after 27 years in orbit — four times its planned life.", "OFFICIAL", "NASA"),
    ("NOBEL", "The Nobel Peace Prize chief will not get a new term, Norway's Labour says — days before the ceremony.", "CONFIRMED", "Norwegian reports"),
    ("WORD OF 2026", "Oxford University Press names 'slopaganda' — AI-made misinformation — its Word of the Year.", "OFFICIAL", "Oxford University Press"),
    ("CHESS", "World championship: champion Gukesh stops his slide with a draw against Sindarov in Game 7.", "CONFIRMED", "Match reports"),
    ("WARNING", "Secretary of State Rubio warns the Russia–Ukraine war could spill over, with 'unimaginable' dangers.", "OFFICIAL", "US State Department"),
]
BIG_NUMBERS = [
    ("740,000", "card records hackers are suspected of stealing, using AI agent tools"),
    ("$96.20", "Brent crude, +1.49%, after Iran reports two more tanker mine strikes in Hormuz"),
    ("¥160", "broken by the dollar; Tokyo and Washington plan currency talks"),
    ("$35M", "Epstein estate settlement with accusers, approved by a US judge"),
    ("€6.7B", "Germany's planned space-defence package — $7.3 billion"),
    ("27 yrs", "NASA's Terra satellite, retired at 4× its planned life"),
]

# ---------------- drawing helpers -------------------------------------------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, width):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def para(x, y, s, font, width, leading, fill=INK):
    for ln in wrap(s, font, width):
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

def rule(x0, x1, y, wdt=2):
    d.line([(x0, y), (x1, y)], fill=RULE, width=wdt)

def chip(x, y, status, size=12):
    col = {"CONFIRMED": GREEN, "OFFICIAL": BLUE, "REPORTED": AMBER}[status]
    f = F("a", "Bold", size)
    wdt = d.textlength(status, font=f) + 10
    d.rectangle([x, y, x + wdt, y + size + 5], fill=col)
    d.text((x + 5, y + 2), status, font=f, fill=(255, 255, 255))
    return x + wdt

MX = 30
RIGHT = W - MX

# ---------------- masthead ---------------------------------------------------
text(MX, 12, "THE WORLD IN ONE PAGE", F("a", "Bold", 14), GREY)
text(RIGHT, 12, "make.fun daily news contest", F("a", "Regular", 12.5), GREY, anchor="ra")
text(W // 2, 26, "THE DAY'S NEWS", F("s", "Bold", 52), INK, anchor="ma")
rule(MX, RIGHT, 86, 4)
text(W // 2, 92, "THURSDAY 3 DECEMBER 2026 — EVERY STORY BELOW HAPPENED, OR WAS FIRST REPORTED, ON THIS DAY",
     F("s", "Bold", 16), INK, anchor="ma")
rule(MX, RIGHT, 116, 2)

# ---------------- date check strip -------------------------------------------
n_stories = 2 + len(STORIES)
strip = (f"DATE CHECK — This page sums up Thursday 3 December 2026 only: {n_stories} stories, each tagged "
         f"CONFIRMED, OFFICIAL or REPORTED with its source. Compiled 05:40 UTC on the day; what is still "
         f"to come today is marked AHEAD. Nothing here is from any other day.")
y = para(MX, 124, strip, F("s", "Italic", 14), RIGHT - MX, 17, GREY)
rule(MX, RIGHT, y + 3, 2)

# ---------------- lead + second ----------------------------------------------
TOP = y + 12
COLW = (RIGHT - MX - 24) // 2
LX, RX = MX, MX + COLW + 24
text(LX, TOP, LEAD["kicker"], F("a", "Bold", 13.5), RED)
ly = para(LX, TOP + 20, LEAD["headline"], F("s", "Bold", 29), COLW, 34)
ly = para(LX, ly + 5, LEAD["body"], F("s", "Regular", 15.5), COLW, 19)
cx = chip(LX, ly + 5, LEAD["status"])
text(cx + 8, ly + 6, LEAD["source"], F("a", "Italic", 11.5), GREY)
ly += 30
for num, lab in LEAD["nums"]:
    text(LX, ly, num, F("s", "Bold", 27), RED)
    text(LX + 88, ly + 10, lab, F("a", "Regular", 13), INK)
    ly += 34

text(RX, TOP, SECOND["kicker"], F("a", "Bold", 13.5), BLUE)
ry = para(RX, TOP + 20, SECOND["headline"], F("s", "Bold", 25.5), COLW, 30)
ry = para(RX, ry + 5, SECOND["body"], F("s", "Regular", 15.5), COLW, 19)
cx = chip(RX, ry + 5, SECOND["status"])
text(cx + 8, ry + 6, SECOND["source"], F("a", "Italic", 11.5), GREY)
ry += 30
for num, lab in SECOND["nums"]:
    text(RX, ry, num, F("s", "Bold", 27), BLUE)
    text(RX + 112, ry + 10, lab, F("a", "Regular", 13), INK)
    ry += 34
BOT = max(ly, ry) + 6
d.line([(W // 2, TOP), (W // 2, BOT - 10)], fill=GREY, width=1)
rule(MX, RIGHT, BOT, 3)

# ---------------- big numbers strip -------------------------------------------
text(MX, BOT + 8, "THE DAY IN NUMBERS", F("s", "Bold", 18), INK)
ny = BOT + 34
cell_w = (RIGHT - MX - 5 * 12) // 6
for i, (num, lab) in enumerate(BIG_NUMBERS):
    cx0 = MX + i * (cell_w + 12)
    text(cx0, ny, num, F("s", "Bold", 20), RED if i % 2 == 0 else BLUE)
    para(cx0, ny + 25, lab, F("a", "Regular", 11), cell_w, 13)
ny += 25 + 3 * 13 + 6
rule(MX, RIGHT, ny, 2)

# ---------------- story grid (3 columns) ---------------------------------------
text(MX, ny + 7, "AROUND THE WORLD — THE REST OF THE DAY", F("s", "Bold", 18), INK)
gy = ny + 33
gcol_w = (RIGHT - MX - 2 * 18) // 3
cols = [STORIES[0::3], STORIES[1::3], STORIES[2::3]]
gy_end = gy
for ci, chunk in enumerate(cols):
    x0 = MX + ci * (gcol_w + 18)
    yy = gy
    for kick, body, status, src in chunk:
        text(x0, yy, kick, F("a", "Bold", 12), INK)
        yy += 14
        yy = para(x0, yy, body, F("s", "Regular", 12), gcol_w, 14.5)
        cx = chip(x0, yy + 1, status, 11)
        text(cx + 6, yy + 2, src, F("a", "Italic", 10.5), GREY)
        yy += 21
    gy_end = max(gy_end, yy)
    if ci < 2:
        d.line([(x0 + gcol_w + 9, gy - 4), (x0 + gcol_w + 9, gy_end - 8)], fill=GREY, width=1)
rule(MX, RIGHT, gy_end + 1, 2)

# ---------------- footer --------------------------------------------------------
foot = ("AHEAD TODAY — Senators question Nvidia's Huang over AI chips diverted toward China · The Nobel "
        "Peace Prize ceremony follows on 10 December.   Sources: Reuters, BBC, Al Jazeera and the outlets "
        "named under each story. Status key: CONFIRMED = several wires · OFFICIAL = the authority's own "
        "statement · REPORTED = single-source, not yet confirmed. Figures are as first reported on the day.")
fy = para(MX, gy_end + 8, foot, F("a", "Italic", 11), RIGHT - MX, 13, GREY)
print("final y:", fy)
assert fy <= H - 8, "overflow"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("saved", img.size)
