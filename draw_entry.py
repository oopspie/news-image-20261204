#!/usr/bin/env python3
"""Draw entry.png for make.fun news-image-20261204. Fresh original code.
1024x1024 newspaper front page, all illustrations drawn with Pillow.
Every story verified against a named source on 2026-12-04 ~10:00 UTC.
"""
from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (176, 42, 32)
BLUE = (31, 78, 121)
GREY = (110, 105, 92)
LGREY = (214, 208, 192)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_text(d, text, f, max_w):
    size = f.size
    while size > 7 and d.textlength(text, font=f) > max_w:
        size -= 1
        f = ImageFont.truetype(f.path, size)
    return f


def draw_lines(d, lines, x, y, f, fill=INK, lh=None, align="left", box_w=None):
    lh = lh or int(f.size * 1.28)
    for ln in lines:
        if align == "center":
            d.text((x + (box_w - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=fill)
        else:
            d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def tag_chip(d, x, y, tag):
    col = {"CONFIRMED": (34, 120, 60), "REPORTED": (176, 120, 20),
           "CLAIM": (176, 42, 32), "FORECAST": (31, 78, 121)}[tag]
    f = font(F_SANSB, 8)
    tw = d.textlength(tag, font=f)
    d.rounded_rectangle([x, y, x + tw + 8, y + 12], radius=2, fill=col)
    d.text((x + 4, y + 2), tag, font=f, fill=(255, 255, 255))
    return tw + 8


def src_line(d, x, y, source, tag):
    f = font(F_SANS, 8)
    tw = tag_chip(d, x, y, tag)
    d.text((x + tw + 5, y + 2), source, font=f, fill=GREY)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 24
CW = W - 2 * M

# ================= MASTHEAD (0-66) =================
d.rectangle([0, 0, W, 66], fill=INK)
d.text((M, 6), "THE WORLD ON ONE PAGE", font=font(F_SERIF, 32), fill=(247, 243, 232))
f_date = font(F_SANSB, 13)
d.text((W - M - d.textlength("FRIDAY 4 DECEMBER 2026", font=f_date), 10),
       "FRIDAY 4 DECEMBER 2026", font=f_date, fill=(240, 200, 90))
f_sub = font(F_SANS, 10)
d.text((W - M - d.textlength("39 STORIES  ·  EVERY ONE VERIFIED  ·  ALL TIMES UTC", font=f_sub), 32),
       "39 STORIES  ·  EVERY ONE VERIFIED  ·  ALL TIMES UTC", font=f_sub, fill=(200, 200, 200))
d.line([0, 66, W, 66], fill=RED, width=3)

# ================= UTC TIMELINE (70-114) =================
y = 70
d.text((M, y), "THE DAY IN UTC", font=font(F_SANSB, 10), fill=RED)
tl = [("DAWN", "Kim home after\nChina trip (4)"),
      ("MORNING", "Italy strike;\nRBI +50bp (2, 6)"),
      ("12:55 UTC", "Falcon 9 due\nwith radar sats (38)"),
      ("13:30 UTC", "US jobs report\ndue (37)"),
      ("14:00 UTC", "Chess Game 9\ndue in Geneva (13)"),
      ("14:30 UTC", "Bolton due\nfor sentence (9)")]
bw = CW / 6
for i, (t, txt) in enumerate(tl):
    x = M + i * bw
    d.rectangle([x + 2, y + 13, x + bw - 2, y + 42], outline=LGREY, width=1)
    d.text((x + 7, y + 15), t, font=font(F_SANSB, 9), fill=BLUE)
    draw_lines(d, txt.split("\n"), x + 7, y + 27, font(F_SANS, 8), lh=10)

# ================= NUMBERS BAR (118-172) =================
y = 118
d.text((M, y), "THE DAY IN NUMBERS", font=font(F_SANSB, 10), fill=RED)
nums = [("50bp", "RBI rate hike,\nto 6.00%"),
        ("\u20ac112bn", "EU extreme-\nweather bill 2026"),
        ("3,834", "flu patients a day\nin English hospitals"),
        ("13", "killed in Kyiv\nstrikes, Dec 2-3"),
        ("$52k", "Bitcoin, down ~10%\nin a day"),
        ("500", "ISF troops for Gaza\nwithin 60 days")]
for i, (n, lab) in enumerate(nums):
    x = M + i * bw
    d.rectangle([x + 2, y + 13, x + bw - 2, y + 50], fill=(238, 232, 214))
    d.text((x + 8, y + 15), n, font=font(F_SANSB, 16), fill=RED)
    draw_lines(d, lab.split("\n"), x + 8, y + 34, font(F_SANS, 8), lh=10)

# ================= LEAD STORIES (176-394) =================
y = 176
d.text((M, y), "TOP STORIES", font=font(F_SANSB, 11), fill=RED)
d.line([M + 95, y + 7, W - M, y + 7], fill=LGREY, width=1)
ly = y + 14          # 190
LEAD_H = 204
colw = (CW - 20) / 3

def lead_box(x, num, kicker, headline, body, source, tag, draw_art):
    d.rectangle([x, ly, x + colw, ly + LEAD_H], outline=INK, width=1)
    d.rectangle([x, ly, x + colw, ly + 20], fill=INK)
    d.text((x + 6, ly + 4), f"{num}. {kicker}", font=font(F_SANSB, 10), fill=(240, 200, 90))
    draw_art(x + 6, ly + 26, colw - 12, 84)
    f_h = font(F_SANSB, 13)
    hy = ly + 116
    hl = wrap(d, headline, f_h, colw - 12)
    hy = draw_lines(d, hl, x + 6, hy, f_h, lh=16)
    f_b = font(F_SANS, 9)
    bl = wrap(d, body, f_b, colw - 12)
    draw_lines(d, bl[:3], x + 6, hy + 2, f_b, lh=12)
    src_line(d, x + 6, ly + LEAD_H - 16, source, tag)

def art_venezuela(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 214, 235))
    # flag, left
    for i, c in enumerate([(255, 204, 0), (0, 51, 153), (204, 0, 0)]):
        d.rectangle([x + 8, y + 8 + i * 10, x + 62, y + 17 + i * 10], fill=c)
    # runway
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(90, 90, 90))
    d.line([x, y + h - 24, x + w, y + h - 24], fill=(255, 255, 255), width=2)
    # simple plane, right side, above runway
    px, py = x + w - 150, y + 26
    d.ellipse([px, py, px + 110, py + 14], fill=(245, 245, 245), outline=INK)
    d.polygon([(px + 104, py + 3), (px + 132, py + 7), (px + 104, py + 11)], fill=(245, 245, 245), outline=INK)
    d.polygon([(px + 40, py), (px + 52, py - 16), (px + 62, py)], fill=(210, 210, 210), outline=INK)
    d.polygon([(px + 70, py + 13), (px + 82, py + 24), (px + 90, py + 13)], fill=(210, 210, 210), outline=INK)
    # crowd dots on runway edge
    for i in range(13):
        cx = x + 12 + i * 21
        d.ellipse([cx, y + h - 21, cx + 7, y + h - 14], fill=RED if i % 3 == 0 else INK)
        d.rectangle([cx - 1, y + h - 14, cx + 8, y + h - 8], fill=BLUE if i % 2 else (60, 60, 60))

def art_rbi(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    f = font(F_SANSB, 11)
    d.text((x + 30, y + 6), "5.50%", font=f, fill=INK)
    d.rectangle([x + 20, y + 24, x + 90, y + h - 10], fill=(180, 180, 180))
    d.text((x + 138, y + 6), "6.00%", font=f, fill=RED)
    d.rectangle([x + 130, y + 24, x + 200, y + h - 10], fill=RED)
    d.line([x + 92, y + 30, x + 126, y + 14], fill=RED, width=3)
    d.polygon([(x + 126, y + 14), (x + 116, y + 16), (x + 123, y + 26)], fill=RED)
    d.text((x + 212, y + 30), "+50bp", font=font(F_SANSB, 12), fill=RED)
    d.text((x + 212, y + 48), "biggest hike\nsince Sep 2022", font=font(F_SANS, 9), fill=INK)

def art_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 38, 60))
    d.text((x + 8, y + 5), "DAY OF MOURNING", font=font(F_SANSB, 10), fill=(240, 200, 90))
    # skyline, low domes only (tops below y+24)
    for (bx, bw2, bh2) in [(10, 40, 26), (60, 30, 36), (100, 44, 22), (155, 34, 32), (200, 40, 24), (250, 34, 30)]:
        d.rectangle([x + bx, y + h - bh2, x + bx + bw2, y + h], fill=(70, 78, 100))
        d.ellipse([x + bx + bw2 / 2 - 7, y + h - bh2 - 10, x + bx + bw2 / 2 + 7, y + h - bh2 + 3], fill=(200, 170, 60))
    # candle, top right, clear of text
    cx = x + w - 30
    d.rectangle([cx, y + 30, cx + 8, y + 48], fill=(240, 230, 200))
    d.ellipse([cx - 3, y + 18, cx + 11, y + 32], fill=(255, 180, 40))

lead_box(M, 1, "VENEZUELA", "GONZALEZ HOME AFTER 27 MONTHS IN EXILE",
         "Edmundo Gonzalez, 77, lands at Maiquetia as Machado greets him; crowds chant \u201celections now\u201d. Rodriguez pledges all political prisoners free by year-end.",
         "AP", "CONFIRMED", art_venezuela)
lead_box(M + colw + 10, 2, "INDIA", "RBI SHOCKS WITH 50bp HIKE TO 6.00%",
         "Biggest single hike since Sep 2022; most economists expected 25bp. Oct inflation hit 6.09%; growth forecast raised to 7.5%.",
         "Reuters", "CONFIRMED", art_rbi)
lead_box(M + 2 * colw + 20, 3, "UKRAINE", "KYIV MOURNS 13 KILLED IN RUSSIAN STRIKES",
         "Day of mourning Fri for 13 civilians killed Dec 2-3, incl. a drone hit on the Oasis mall. Berlin summons Moscow's envoy, pledges more IRIS-T.",
         "AP / Euronews", "CONFIRMED", art_kyiv)

# ================= ILLUSTRATED GRID (400-636) =================
gy = ly + LEAD_H + 6     # 400
d.text((M, gy), "MORE TODAY", font=font(F_SANSB, 11), fill=RED)
d.line([M + 95, gy + 7, W - M, gy + 7], fill=LGREY, width=1)
gy += 14                  # 414
gw = (CW - 4 * 8) / 5
gh = 108

def art_train(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(230, 240, 250))
    d.rectangle([x + 14, y + 6, x + w - 14, y + h - 8], fill=BLUE)
    for i in range(4):
        d.rectangle([x + 24 + i * 32, y + 11, x + 44 + i * 32, y + 21], fill=(200, 225, 245))
    d.ellipse([x + 26, y + h - 14, x + 34, y + h - 8], fill=INK)
    d.ellipse([x + w - 34, y + h - 14, x + w - 26, y + h - 8], fill=INK)

def art_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 225, 240))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(40, 90, 140))
    d.polygon([(x + 20, y + h - 16), (x + 40, y + 18), (x + 150, y + 18), (x + 165, y + h - 16)], fill=(140, 40, 30))
    d.rectangle([x + 95, y + 6, x + 115, y + 18], fill=(240, 240, 240))
    mx, my = x + w - 22, y + 10
    d.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=INK)
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([mx, my, mx + 10 * math.cos(a), my + 10 * math.sin(a)], fill=INK, width=2)

def art_strike(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 240, 220))
    d.rectangle([x + 20, y + 3, x + w - 20, y + 22], fill=(255, 255, 255), outline=RED, width=2)
    d.text((x + 26, y + 6), "\u20ac12 / HR", font=font(F_SANSB, 13), fill=RED)
    d.text((x + 24, y + 25), "+20% PAY", font=font(F_SANSB, 9), fill=INK)

def art_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 235, 220))
    cx = x + w / 2
    d.ellipse([cx - 26, y + 2, cx + 26, y + 26], fill=(90, 120, 70))
    d.rectangle([cx - 34, y + 20, cx + 34, y + 27], fill=(70, 95, 55))
    d.text((x + 6, y + h - 13), "500", font=font(F_SANSB, 11), fill=RED)
    d.text((x + w - 46, y + h - 13), "RAFAH", font=font(F_SANSB, 10), fill=BLUE)

def art_ballot(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 240, 245))
    d.rectangle([x + 52, y + 10, x + w - 52, y + h - 4], fill=(200, 170, 90), outline=INK)
    d.rectangle([x + 76, y + 6, x + w - 76, y + 11], fill=INK)
    d.rectangle([x + 62, y - 0, x + 90, y + 8], fill=(255, 255, 255), outline=INK)
    d.text((x + 10, y + h - 14), "140 / 250", font=font(F_SANSB, 10), fill=BLUE)

def art_court(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 232, 225))
    d.polygon([(x + 14, y + 4), (x + w / 2, y - 4), (x + w - 14, y + 4)], fill=(120, 100, 80))
    for i in range(4):
        cx = x + 26 + i * 36
        d.rectangle([cx, y + 8, cx + 12, y + h - 8], fill=(200, 190, 170), outline=INK)
    d.rectangle([x + 14, y + h - 8, x + w - 14, y + h - 3], fill=(120, 100, 80))

def art_heat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 230, 180))
    cx, cy = x + 26, y + 16
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(255, 140, 0))
    for i in range(8):
        a = math.radians(i * 45)
        d.line([cx + 14 * math.cos(a), cy + 14 * math.sin(a), cx + 20 * math.cos(a), cy + 20 * math.sin(a)], fill=(255, 140, 0), width=2)
    d.rectangle([x + 96, y + 4, x + 106, y + h - 12], fill=(255, 255, 255), outline=INK)
    d.rectangle([x + 98, y + 10, x + 104, y + h - 16], fill=RED)
    d.ellipse([x + 92, y + h - 18, x + 110, y + h - 2], fill=RED)
    d.text((x + 116, y + 6), "40\u00b0C", font=font(F_SANSB, 11), fill=RED)

def art_chart(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    pts = [(x + 12, y + 26), (x + 45, y + 16), (x + 78, y + 22), (x + 110, y + 10), (x + 145, y + 18), (x + 172, y + 28)]
    d.line(pts, fill=BLUE, width=2)
    d.line([x + 8, y + h - 6, x + w - 8, y + h - 6], fill=INK, width=1)
    d.text((x + 10, y + 1), "62,000", font=font(F_SANSB, 10), fill=RED)
    d.text((x + w - 50, y + h - 16), "NIKKEI", font=font(F_SANSB, 8), fill=GREY)

def art_chess(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 242, 235))
    sq = 8
    ox, oy = x + 8, y + 3
    for r in range(4):
        for c in range(4):
            col = (240, 230, 210) if (r + c) % 2 == 0 else INK
            d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq], fill=col)
    d.text((x + 52, y + 4), "5-3", font=font(F_SANSB, 16), fill=BLUE)
    d.ellipse([x + w - 30, y + 4, x + w - 8, y + 26], fill=RED, outline=INK)
    d.text((x + w - 24, y + 7), "K", font=font(F_SANSB, 12), fill=(255, 255, 255))
    d.text((x + 52, y + 24), "GAME 9 TODAY", font=font(F_SANSB, 8), fill=GREY)

grid = [
    (4, "N. KOREA", "KIM HOME AFTER CHINA TRIP",
     "Returns at dawn after first state visit to China in 44 years; met Xi twice, toured Tianjin port.",
     "Reuters / KCNA", "CONFIRMED", art_train),
    (5, "HORMUZ", "THREE TANKERS \u2018HIT MINES\u2019",
     "IRGC says three tankers struck mines since Thu night; no ships named, no independent check.",
     "Reuters / IRGC", "CLAIM", art_tanker),
    (6, "ITALY", "ITALY STOPS FOR 24 HOURS",
     "Grassroots unions strike nationwide; trains halt 21:00 Thu-21:00 Fri; demand \u20ac12/hr wage.",
     "la Repubblica", "CONFIRMED", art_strike),
    (7, "GAZA", "500 TROOPS FOR GAZA IN 60 DAYS",
     "ISF chief Jeffers: first troops to Rafah; Morocco, Kosovo, Albania signed up; no US troops.",
     "Reuters", "CONFIRMED", art_gaza),
    (8, "SERBIA", "VUCIC'S PARTY TO SIT OUT VOTE",
     "SNS boycotts Dec 27 presidential poll, clearing the way for Student List's Saicic, 65.",
     "AP / Euronews", "CONFIRMED", art_ballot),
    (9, "USA", "BOLTON DUE TO BE SENTENCED",
     "Ex-adviser, 78, faces judge at 09:30 EST in Greenbelt; prosecutors seek 5 years, defence probation.",
     "AP", "FORECAST", art_court),
    (10, "EUROPE", "EU WEATHER BILL: \u20ac112bn",
     "Summer heat, drought and floods cost the EU \u20ac112bn in 2026 - over double last year's \u20ac43bn.",
     "Nature study", "CONFIRMED", art_heat),
    (11, "AUSTRALIA", "SYDNEY SIZZLES PAST 40\u00b0C",
     "First major heatwave of summer; total fire bans across Greater Sydney; relief due Sat.",
     "Reuters / BoM", "CONFIRMED", art_heat),
    (12, "MARKETS", "ASIA MARKETS SPLIT",
     "Nikkei tops 62,000, then slips; Kospi up ~2%, near a bull market; Sensex swings after RBI hike.",
     "Informist", "CONFIRMED", art_chart),
    (13, "CHESS", "SINDAROV LEADS GUKESH 5-3",
     "Game 9 due 15:00 Geneva today; Gukesh, with Black, must win to keep his title hopes alive.",
     "FIDE", "FORECAST", art_chess),
]

for idx, (num, kick, head, body, src, tag, art) in enumerate(grid):
    row, col = divmod(idx, 5)
    x = M + col * (gw + 8)
    yy = gy + row * (gh + 6)
    d.rectangle([x, yy, x + gw, yy + gh], outline=LGREY, width=1)
    d.text((x + 4, yy + 3), f"{num}. {kick}", font=font(F_SANSB, 8), fill=RED)
    art(x + 4, yy + 14, gw - 8, 38)
    f_h = font(F_SANSB, 9)
    hl = wrap(d, head, f_h, gw - 8)
    hy = draw_lines(d, hl[:2], x + 4, yy + 55, f_h, lh=10)
    f_b = font(F_SANS, 8)
    bl = wrap(d, body, f_b, gw - 8)
    draw_lines(d, bl[:2], x + 4, hy + 1, f_b, lh=9)
    src_line(d, x + 4, yy + gh - 13, src, tag)

# ================= BRIEFS (642-861) =================
by = gy + 2 * gh + 12   # 642
d.text((M, by), "ALSO ON FRIDAY 4 DECEMBER", font=font(F_SANSB, 11), fill=RED)
d.line([M + 195, by + 7, W - M, by + 7], fill=LGREY, width=1)
by += 14                  # 656

briefs = [
    (14, "FLU", "England: record 3,834 flu patients a day in hospital, double last year.", "NHS", "CONFIRMED"),
    (15, "DARFUR", "Drone hits CARE aid house in Nyala; UN condemns, no one hurt.", "UN", "CONFIRMED"),
    (16, "THE HAGUE", "Duterte trial, day 5: Ressa's testimony done; 2nd witness due Fri.", "ICC", "CONFIRMED"),
    (17, "SINGAPORE", "Jurong silo blast kills one worker, 24; five still in hospital.", "SCDF / MOM", "CONFIRMED"),
    (18, "SINGAPORE", "StarHub to sell 38.92% of Ensign to Temasek unit for S$330m.", "Reuters", "CONFIRMED"),
    (19, "INDIA", "Anthropic to open applied frontier AI lab in India, early 2027.", "Reuters", "CONFIRMED"),
    (24, "KOREA", "Seoul fines 15 foreign airlines 2m won each over hidden fares.", "Korea JoongAng", "CONFIRMED"),
    (27, "GANGES", "Bangladesh urges India to start talks before treaty expires Dec 12.", "UNB", "CONFIRMED"),
    (20, "NIGERIA", "Suspected Boko Haram IED kills at least nine travellers in Borno.", "Reuters", "CONFIRMED"),
    (28, "CULTURE", "UNESCO lists Algeria's zellige mosaics; Morocco row reignites.", "Al Jazeera", "CONFIRMED"),
    (23, "WEST BANK", "Israel razes six settler outposts; settlers swiftly return.", "Reuters", "CONFIRMED"),
    (31, "SAUDI ARABIA", "World's first purple-gold coin approved for 300th anniversary.", "SPA / SAMA", "CONFIRMED"),
    (39, "OIL", "Brent $92.94, WTI $84.36 after Thu falls of ~2.5% and 3%.", "Reuters", "CONFIRMED"),
    (22, "CRYPTO", "Trump-backed WLFI token at ~1 cent, down 97% from 46c; $1.84bn losses.", "Reuters", "REPORTED"),
    (34, "CANADA", "Human rights museum CEO Isha Khan quits over Nakba exhibit row.", "Al Jazeera", "CONFIRMED"),
    (35, "GOLF", "Tiger Woods returns after 867 days, shoots 77, last of 20.", "Reuters", "CONFIRMED"),
    (37, "US JOBS", "Nov report due 13:30 UTC: +90k payrolls forecast, jobless 4.1%.", "Reuters", "FORECAST"),
    (38, "SPACE", "Falcon 9 due 12:55 UTC with two Canadian MDA radar satellites.", "Spaceflight Now", "FORECAST"),
    (25, "AUSTRALIA", "Monash IVF hacked; patient health and bank data copied Dec 1-2.", "Reuters", "CONFIRMED"),
    (26, "TRADE", "NZ to chair UAE's CPTPP accession talks; Indonesia, Philippines too.", "Beehive", "CONFIRMED"),
    (21, "MARKETS", "Bitcoin tumbles to ~$52,000, down ~10% in a day on quantum fears.", "CoinGecko", "CONFIRMED"),
    (29, "SHADOW FLEET", "EU boards first suspected tanker in Arabian Sea; Paris talks Fri.", "AP", "CONFIRMED"),
    (30, "ESTONIA", "Russia border shut Dec 1 over GRU arson plots; property ban from Jan 1.", "AP / ERR", "CONFIRMED"),
    (32, "EU", "Asylum pool set at 30,000 relocations or \u20ac600m for 2027.", "Council", "CONFIRMED"),
    (33, "IRELAND", "Nov corporate tax \u20ac10.8bn, up 7.6%; 15% top-up paying off.", "Dept of Finance", "CONFIRMED"),
    (36, "MANCHESTER", "CS spray 'likely' used by thieves at Don Toliver gig; ~30 necklaces stolen.", "GMP", "REPORTED"),
]

col_w = (CW - 10) / 2
groups_a = [("EUROPE", [14, 16, 29, 30, 32, 33, 36]),
            ("ASIA", [17, 18, 19, 24, 27]),
            ("AFRICA", [15])]
groups_b = [("MIDDLE EAST", [23, 31, 39]),
            ("AMERICAS", [22, 34, 35, 37, 38]),
            ("OCEANIA + MARKETS", [25, 26, 21]),
            ("AFRICA", [20, 28])]
bmap = {n: (k, t, s, g) for (n, k, t, s, g) in briefs}

def draw_brief_col(x, groups, y0):
    y = y0
    f_k = font(F_SANSB, 8)
    for gname, nums in groups:
        d.text((x, y), gname, font=f_k, fill=BLUE)
        y += 11
        for n in nums:
            k, t, s, g = bmap[n]
            txt = f"{n}. {k} - {t}"
            f = font(F_SANS, 9)
            f = fit_text(d, txt + "  [" + s + " · " + g + "]", f, col_w - 70)
            d.text((x, y), txt, font=f, fill=INK)
            tag_chip(d, x + col_w - 66, y - 1, g)
            f_s = font(F_SANS, 8)
            sw = d.textlength(s, font=f_s)
            d.text((x + col_w - 66 - sw - 4, y + 1), s, font=f_s, fill=GREY)
            y += 13
        y += 2
    return y

end_a = draw_brief_col(M, groups_a, by)
end_b = draw_brief_col(M + col_w + 10, groups_b, by)
my = max(end_a, end_b) + 4

# ================= MAP + DATE CHECK =================
d.text((M, my), "WHERE IT HAPPENED", font=font(F_SANSB, 10), fill=RED)
map_x, map_y, map_w, map_h = M, my + 14, 360, 96
d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], outline=INK, width=1, fill=(232, 238, 244))

def proj(lon, lat):
    return (map_x + 6 + (lon + 170) / 360 * (map_w - 12),
            map_y + 4 + (75 - lat) / 130 * (map_h - 8))

continents = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-75, 62), (-65, 60), (-55, 47), (-65, 44), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-117, 32), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 10), (-75, 11), (-62, 10), (-52, 5), (-50, -5), (-40, -10), (-35, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -52), (-73, -50), (-70, -30), (-70, -18), (-80, -5), (-81, 0)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56), (21, 55), (24, 59), (30, 60), (30, 70), (25, 71), (18, 69), (12, 66), (5, 60), (-5, 58), (-10, 54), (-10, 44)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -18), (30, -26), (20, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 5), (-13, 8), (-17, 12)],
    [(30, 36), (35, 36), (43, 38), (48, 39), (54, 37), (57, 26), (60, 25), (66, 25), (72, 20), (77, 8), (80, 13), (85, 20), (89, 22), (92, 16), (95, 16), (100, 8), (103, 2), (100, -5), (105, -5), (110, -7), (115, -8), (120, -12), (125, -10), (130, -2), (132, 0), (135, 5), (140, 10), (142, 20), (140, 30), (135, 35), (130, 38), (127, 40), (122, 38), (120, 32), (122, 28), (115, 23), (108, 18), (105, 10), (100, 15), (95, 22), (90, 25), (85, 28), (80, 30), (75, 32), (70, 35), (65, 38), (60, 40), (55, 42), (50, 44), (45, 42), (40, 40), (35, 38)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32), (137, -35), (140, -38), (147, -39), (150, -37), (153, -27), (150, -22), (146, -19), (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]
for poly in continents:
    d.polygon([proj(lo, la) for lo, la in poly], fill=(200, 205, 190), outline=(150, 155, 140))

pins = [(1, -67, 10, 0, 0), (2, 73, 19, 0, 0), (3, 30, 50, 10, -10),
        (4, 126, 39, 0, 0), (5, 56, 26, 0, 0), (6, 12, 42, 8, 8),
        (7, 34, 31, 0, 0), (8, 20, 45, 12, 4), (9, -77, 39, 0, 0),
        (10, 4, 51, -14, -8), (11, 151, -34, 0, 0), (12, 139, 36, 0, 0),
        (13, 6, 46, 8, -12)]
f_pin = font(F_SANSB, 8)
for n, lo, la, dx, dy in pins:
    px, py = proj(lo, la)
    lx, ly2 = px + dx, py + dy
    d.line([px, py, lx, ly2], fill=RED, width=1)
    d.ellipse([lx - 7, ly2 - 7, lx + 7, ly2 + 7], fill=RED, outline=(255, 255, 255))
    t = str(n)
    d.text((lx - d.textlength(t, font=f_pin) / 2, ly2 - 5), t, font=f_pin, fill=(255, 255, 255))

d.text((map_x, map_y + map_h + 3),
       "Europe 12  ·  Asia 8  ·  Americas 7  ·  Middle East 5  ·  Africa 3  ·  Oceania 3  ·  Markets 1",
       font=font(F_SANS, 8), fill=GREY)

dx0 = M + map_w + 16
d.text((dx0, my), "DATE CHECK", font=font(F_SANSB, 10), fill=RED)
dc = ("NOT IN TODAY'S PAPER: the Epstein-files bill (House 1 Dec, Senate 2 Dec); "
      "Warren Buffett's death (3 Dec); Nvidia chief Huang's Senate hearing (3 Dec). "
      "The Gaza force outline, announced Thu 3 Dec, is No. 7 - it is today's deployment news. "
      "NOT YET HAPPENED at 10:00 UTC: Bolton sentence (14:30 UTC); US jobs report (13:30 UTC); "
      "Falcon 9 launch (12:55 UTC); Chess Game 9 (14:00 UTC).")
f_dc = font(F_SANS, 9)
dc_lines = wrap(d, dc, f_dc, W - M - dx0)
draw_lines(d, dc_lines, dx0, my + 14, f_dc, lh=12)

# ================= FOOTER =================
fy = H - 13
d.line([M, fy - 4, W - M, fy - 4], fill=LGREY, width=1)
d.text((M, fy), "Sources: AP, Reuters, AFP, KCNA, FIDE, NHS England, UN, ICC, Spaceflight Now, Council of the EU, Beehive, SPA. All stories verified 4 Dec 2026, ~10:00 UTC. No AI-generated news.",
       font=font(F_SANS, 7.5), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size, "map_y", my)
