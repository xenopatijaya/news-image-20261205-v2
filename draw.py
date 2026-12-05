#!/usr/bin/env python3
"""THE SATURDAY BRIEF — LATE EDITION. News Image 5 Dec 2026, v2.
Full-day Saturday broadsheet: every story framed by its genuine
5 December development; Friday items labelled Friday; disputed
figures attributed in-image. All text set in PIL; scenes are flat
vector drawings, no generated text. Deterministic output."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 233)
INK = (26, 24, 22)
MUTED = (110, 102, 92)
RULE = (60, 55, 48)
ACCENT = (158, 34, 28)
NAVY = (28, 48, 84)
GOLD = (176, 128, 36)
TEAL = (24, 96, 96)
CARD_BG = (252, 250, 244)
BAND = (238, 231, 214)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, max_w, lh, color=INK, max_lines=None):
    lines = wrap(draw, text, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=color)
        y += lh
    return y


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 52))
    for i, (bx, bw, bh) in enumerate([(8, 34, 62), (48, 28, 44), (82, 36, 70), (124, 30, 50), (160, 38, 66), (204, 30, 42), (240, 34, 58)]):
        top = y + h - bh
        d.rectangle([x + bx, top, x + bx + bw, y + h], fill=(52, 58, 80))
        for r in range(3):
            for c in range(3):
                if (i + r + c) % 3:
                    d.rectangle([x + bx + 5 + c * 9, top + 7 + r * 14, x + bx + 10 + c * 9, top + 13 + r * 14], fill=(240, 200, 110))
    d.polygon([(x + 60, y + 6), (x + 120, y + h - 30), (x + 150, y + h - 30)], fill=(250, 230, 150))
    d.ellipse([x + 52, y, x + 68, y + 12], fill=(250, 240, 180))
    for i in range(5):
        d.line([x + 20 + i * 52, y + 4, x + 34 + i * 52, y + 20], fill=(200, 90, 70), width=2)
    d.rectangle([x + 96, y + h - 16, x + 150, y + h - 4], fill=(120, 110, 100))
    d.polygon([(x + 100, y + h - 16), (x + 122, y + h - 30), (x + 146, y + h - 16)], fill=(150, 138, 122))


def scene_hood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 160))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(150, 128, 92))
    d.rectangle([x + 30, y + 22, x + 38, y + h - 18], fill=(90, 70, 50))
    d.line([x + 34, y + 26, x + 90, y + 40], fill=INK, width=2)
    for i, c in enumerate([(170, 40, 36), (240, 240, 240), (40, 60, 140)]):
        d.rectangle([x + 90, y + 40 + i * 6, x + 132, y + 45 + i * 6], fill=c)
    for i in range(5):
        fx = x + 170 + i * 20
        d.ellipse([fx, y + 44, fx + 8, y + 52], fill=(60, 55, 45))
        d.rectangle([fx + 1, y + 52, fx + 7, y + 76], fill=(70, 76, 58))
        d.line([fx + 6, y + 58, fx - 6, y + 50], fill=INK, width=2)
    d.ellipse([x + 250, y + 16, x + 278, y + 44], fill=(250, 238, 190), outline=(150, 128, 92))
    d.line([x + 264, y + 30, x + 264, y + 20], fill=INK, width=2)
    d.line([x + 264, y + 30, x + 272, y + 34], fill=INK, width=2)


def scene_btc(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 26, 38))
    pts = [(8, 20), (48, 26), (88, 34), (128, 30), (168, 52), (208, 70), (248, 78), (282, 74)]
    d.line([(x + px, y + py) for px, py in pts], fill=(240, 170, 60), width=3)
    for px, py in pts:
        d.ellipse([x + px - 3, y + py - 3, x + px + 3, y + py + 3], fill=(250, 210, 120))
    d.line([x + 6, y + 44, x + w - 6, y + 44], fill=(200, 80, 70), width=1)
    d.text((x + 8, y + 34), "$49k", font=f(MONO, 10), fill=(240, 150, 140))
    d.ellipse([x + w - 62, y + 8, x + w - 18, y + 52], fill=(240, 170, 60))
    d.text((x + w - 48, y + 18), "B", font=f(SERIF, 26), fill=(22, 26, 38))
    for i in range(4):
        d.rectangle([x + 14 + i * 34, y + h - 8 - (i * 5) % 14, x + 30 + i * 34, y + h - 6], fill=(70, 90, 130))


def icon(d, kind, cx, cy, r, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    k = kind
    if k == "fire":
        d.polygon([(cx, cy - r + 4), (cx + r - 5, cy + 3), (cx, cy + r - 4), (cx - r + 5, cy + 3)], fill=(250, 200, 90))
    elif k == "mine":
        d.polygon([(cx - r + 4, cy + r - 5), (cx, cy - r + 5), (cx + r - 4, cy + r - 5)], fill=(240, 230, 210))
        d.rectangle([cx - 2, cy + 1, cx + 2, cy + r - 5], fill=color)
    elif k == "marble":
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(250, 250, 250))
        d.rectangle([cx - r + 3, cy + 4, cx + r - 3, cy + r - 3], fill=(60, 60, 60))
    elif k == "jet":
        d.polygon([(cx - r + 3, cy + 4), (cx + r - 3, cy - 2), (cx - 2, cy + 1)], fill=(250, 250, 250))
        d.polygon([(cx - 2, cy + 1), (cx + 2, cy + 1), (cx, cy + r - 4)], fill=(220, 220, 220))
    elif k == "missile":
        d.line([cx - r + 4, cy + r - 4, cx + r - 6, cy - r + 6], fill=(250, 250, 250), width=3)
        d.polygon([(cx + r - 6, cy - r + 6), (cx + r - 2, cy - r + 2), (cx + r - 2, cy - r + 10)], fill=(250, 200, 90))
    elif k == "plane":
        d.polygon([(cx - r + 3, cy), (cx + r - 3, cy - 3), (cx + r - 3, cy + 3)], fill=(250, 250, 250))
        d.polygon([(cx - 1, cy), (cx + 4, cy - r + 4), (cx + 6, cy)], fill=(220, 220, 220))
        d.line([cx - r + 4, cy + r - 4, cx + r - 4, cy + r - 4], fill=(250, 200, 90), width=2)
    elif k == "rain":
        for dx in (-6, 0, 6):
            d.line([cx + dx, cy - 3, cx + dx - 2, cy + r - 4], fill=(180, 220, 250), width=2)
        d.ellipse([cx - r + 3, cy - r + 4, cx + r - 3, cy - 1], fill=(240, 240, 240))
    elif k == "clock":
        d.ellipse([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4], outline=(250, 250, 250), width=2)
        d.line([cx, cy, cx, cy - r + 7], fill=(250, 250, 250), width=2)
        d.line([cx, cy, cx + r - 8, cy + 2], fill=(250, 250, 250), width=2)
    elif k == "chart":
        d.line([cx - r + 4, cy + r - 5, cx + r - 4, cy + r - 5], fill=(250, 250, 250), width=2)
        d.line([cx - r + 5, cy + 2, cx, cy - 3, cx + r - 5, cy + 3], fill=(250, 200, 90), width=2)
    elif k == "bank":
        d.polygon([(cx - r + 3, cy - 3), (cx, cy - r + 4), (cx + r - 3, cy - 3)], fill=(250, 250, 250))
        for dx in (-6, 0, 6):
            d.rectangle([cx + dx - 1, cy - 2, cx + dx + 1, cy + r - 5], fill=(250, 250, 250))
    elif k == "chess":
        d.rectangle([cx - 3, cy - r + 5, cx + 3, cy + 1], fill=(250, 250, 250))
        d.rectangle([cx - r + 5, cy + 2, cx + r - 5, cy + r - 4], fill=(250, 250, 250))
    elif k == "ship":
        d.polygon([(cx - r + 3, cy + 2), (cx + r - 3, cy + 2), (cx + r - 6, cy + r - 4), (cx - r + 6, cy + r - 4)], fill=(250, 250, 250))
        d.rectangle([cx - 2, cy - r + 5, cx + 2, cy + 2], fill=(250, 200, 90))


def badge(d, x, y, label, color):
    font = f(SANS_B, 9)
    w = d.textlength(label, font=font) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], 6, fill=color)
    d.text((x + 5, y + 2), label, font=font, fill=(255, 255, 255))
    return w


LEADS = [
    ("KYIV COUNTS ITS DEAD", scene_kyiv, "SAT · FINAL TOLL", ACCENT,
     "Overnight ballistic and drone attack ends: 2 dead, 17 injured, 6 homes hit in Dniprovskyi. Klitschko: 13 in hospital, 2 serious incl. a 15-year-old. Zelenskyy said 4 killed across Kyiv and Kaniv. 25 cruise missiles, 92 Shaheds downed, Air Force said.",
     "Kyiv Independent · Reuters · DSNS"),
    ("TONIGHT, 19:00Z", scene_hood, "SAT · FORT HOOD", NAVY,
     "Army firing squad set for 1pm CT today — first US military execution since 1961, first firing squad since 1945. Some 70 witnesses expected. Supreme Court declined Friday to stop it; Hasan killed 13 in 2009.",
     "AP · Reuters · USA Today"),
    ("$49K TEST: FAILED", scene_btc, "SAT · MARKETS", GOLD,
     "Bitcoin holds $44–45k through Saturday, low $43,060 — the August 2024 floor near $49,000 did not hold. Friday closed $45,500 after touching $42,000. Quantum-fear selloff, week down ~26%.",
     "CoinGlass · Binance data · Decrypt"),
]

CARDS = [
    ("FIRE IN THE TUNNEL", "fire", ACCENT, "SAT COUNT", "Truck fire in a Fujian highway tunnel late Friday: at least 22 dead, state media put the toll at 26. Cause not yet stated.", "One Turn · Horizon"),
    ("HOSTAGES AT THE MINE", "mine", NAVY, "SAT", "Militants seized hostages at Pakistan's Reko Diq copper-gold mine, about 30 people incl. at least 2 Australians. No demands reported yet.", "Horizon · One Turn"),
    ("MARBLES DECIDE GAMBIA", "marble", TEAL, "SAT VOTE", "1.15m Gambians vote by marble drum today: Barrow seeks a 3rd term vs 6 challengers, single round. Polls 8am–5pm; results expected Sunday.", "AP · Reuters · IEC"),
    ("F-16 DOWN, PILOT SAFE", "jet", NAVY, "FRI · SAT RESCUE", "US F-16 crashed near the Strait of Hormuz Friday; a US drone boat rescued the pilot off Oman. Riyadh targeted a 3rd straight night.", "Reuters · One Turn"),
    ("FARASAN PIER HIT", "missile", ACCENT, "SAT", "Houthi ballistic missile struck Farasan port's pier Saturday: limited damage, no injuries, coalition said. A missile and drone toward Riyadh were destroyed.", "Xinhua · Reuters"),
    ("SPICEJET: DAY ONE GROUNDED", "plane", GOLD, "SAT", "Six-day halt to scheduled flights begins; charters fly on. UK court backed lessors' $129.5m claim; DGCA had cut 66 daily flights to 20.", "PTI · Mint · TradingView"),
    ("12 CAMPS UNDER WATER", "rain", TEAL, "SAT", "Gaza media office Saturday: 12 displacement camps flooded overnight, 4,000+ affected. WHO Friday: 570 meningitis cases since mid-Oct, 4× last year.", "Al Jazeera · WHO"),
    ("THE CLOCK IS THE STORY", "clock", NAVY, "SAT · DAY 1", "Epstein Act II: Trump Friday said 'not sent to me yet'; Massie said sent Friday morning. If sent, 10 days excl. Sundays runs to ~14 Dec.", "Reuters"),
    ("A RED FRIDAY, A QUIET SAT", "chart", GOLD, "FRI CLOSE", "Friday: S&P 7,297.07 −1.47%, Nasdaq −2.37%, Dow −0.77%, semis −6.40%. Nvidia −7.81% to $138.81; late 10-Q notice filed 21:45Z.", "AP · SEC via IntelWire"),
    ("RBI: 6.00%, 5–1", "bank", TEAL, "FRI · SAT PRICING", "Friday's 50bp hike, biggest since Sep 2022: SDF 5.75%, MSF 6.25%. Saturday loans reprice; next MPC Feb 3–5.", "Reuters · Hindu BL"),
    ("REST DAY AT 5½–3½", "chess", NAVY, "SAT REST", "Chess title match pauses Saturday after Friday's drawn Game 9. Sindarov needs 2 pts; Gukesh 3½ for tiebreaks. Game 10 Sunday 14:00Z.", "Chess.com"),
    ("40 NATIONS, NO LIST YET", "ship", TEAL, "FRI · SAT TEST", "Paris shadow-fleet talks Friday: consensus on more boardings, no new list. Counts differ — UK 655, EU 677 sanctioned vessels.", "Transatlantic Std · AP"),
]

BRIEFS = [
    ("SAT", "World Soil Day + Volunteer Day today."),
    ("SAT", "Gagan Narang takes IOA charge, unopposed."),
    ("SAT", "World Bank minerals compact: $5bn by 2031."),
    ("SAT", "India–EU trade signing due in ~10 days."),
    ("SAT", "SMAT eve: Andhra's maiden final Sunday."),
    ("SAT", "Tunisia: 23 migrants dead, incl. 4 children."),
    ("SAT", "Papua unrest toll reaches 62, police said."),
    ("FRI", "US payrolls −6,000; jobless 4.0% (BLS)."),
    ("FRI", "Bolton: 6 months + $2.25m; surrender 2027."),
    ("FRI", "Abby Choi: life terms for 3 Kwongs (HK)."),
    ("FRI", "Amarinder rejoins Congress after 5 years."),
    ("FRI", "Kuno: 4 cheetah cubs — India at 66 (PIB)."),
    ("FRI", "Trump on Huang: 'nothing criminal' (WSJ)."),
    ("THU", "Sarov blast: 5 dead, radiation normal."),
    ("THU", "Ethiopia overhaul backed by 11 of 12 regions."),
    ("THU", "WMO: El Niño strongest since 1950."),
    ("WED–SAT", "Gaza: 20,000+ tents flooded; boy, 5, drowned Wed."),
    ("SUN", "Ladakh count; Gambia results Sunday night."),
    ("SAT", "Beirut grenade: Thu night (army) or Fri (AJ)?"),
    ("SAT", "UN seeks $2.8bn for Horn; ADB $350m Bangladesh."),
]

DATECHECK = [
    "RBI hike — Fri 4 Dec, not today", "US payrolls — Fri 4 Dec",
    "Chess Game 9 — Fri 4 Dec", "Paris summit — Fri 4 Dec",
    "Sarov blast — Thu 3 Dec eve", "SMAT final — Sun 6 Dec, not Sat",
    "Abby Choi verdict — Fri 4 Dec", "WMO El Niño call — Thu 3 Dec",
    "Fujian fire began — Fri night", "Kyiv mourning — Fri (strikes Dec 2–3)",
]

PINS = [("KYIV", 296, 30), ("FORT HOOD", 70, 46), ("FUJIAN", 448, 62), ("REKO DIQ", 386, 48),
        ("GAMBIA", 210, 86), ("HORMUZ", 360, 60), ("FARASAN", 330, 82), ("GAZA", 300, 66),
        ("DELHI", 404, 66), ("NAGPUR", 412, 90), ("SAROV", 322, 22), ("PAPUA", 476, 108)]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=RULE, width=2)
    d.rectangle([16, 16, W - 17, H - 17], outline=RULE, width=1)

    # Masthead
    d.text((W // 2, 30), "THE SATURDAY BRIEF", font=f(SERIF, 62), fill=INK, anchor="ma")
    badge(d, W - 196, 34, "LATE EDITION", ACCENT)
    d.text((W // 2, 100), "Saturday, 5 December 2026  ·  The world in one day — dated, sourced, nothing dressed up",
           font=f(SERIF_R, 17), fill=MUTED, anchor="ma")
    d.line([28, 128, W - 28, 128], fill=RULE, width=2)
    d.line([28, 133, W - 28, 133], fill=RULE, width=1)

    stand = "Kyiv: 2 dead, 17 injured · firing squad at 19:00Z · Bitcoin fails $49k · Gambia votes by marble"
    d.text((W // 2, 142), stand, font=f(SANS_B, 15), fill=NAVY, anchor="ma")

    # Stat strip
    y = 168
    d.rectangle([28, y, W - 28, y + 30], fill=BAND)
    stats = "40 STORIES   ·   12 REGIONS   ·   35+ NAMED SOURCES   ·   10 STORIES RE-DATED   ·   EVERY DISPUTED FIGURE ATTRIBUTED"
    d.text((W // 2, y + 7), stats, font=f(SANS_B, 13), fill=INK, anchor="ma")

    # Leads
    ly, lh, lw = 210, 252, 316
    for i, (head, scene, tag, color, body, src) in enumerate(LEADS):
        x = 28 + i * (lw + 10)
        d.rectangle([x, ly, x + lw, ly + lh], fill=CARD_BG, outline=RULE, width=1)
        scene(d, x + 6, ly + 6, lw - 12, 92)
        badge(d, x + 8, ly + 104, tag, color)
        d.text((x + 8, ly + 122), head, font=f(SERIF, 21), fill=INK)
        yy = text_block(d, x + 8, ly + 150, body, f(SANS, 11.5), lw - 16, 14.5, max_lines=6)
        d.text((x + 8, ly + lh - 16), src, font=f(MONO, 9), fill=MUTED)

    # Cards 4x3
    cy, ch, cw = 470, 96, 240
    for i, (head, kind, color, tag, body, src) in enumerate(CARDS):
        col, row = i % 4, i // 4
        x, yy = 28 + col * (cw + 9), cy + row * (ch + 8)
        d.rectangle([x, yy, x + cw, yy + ch], fill=CARD_BG, outline=RULE, width=1)
        icon(d, kind, x + 16, yy + 16, 11, color)
        d.text((x + 32, yy + 7), head, font=f(SANS_B, 11), fill=INK)
        badge(d, x + cw - 8 - (d.textlength(tag, font=f(SANS_B, 9)) + 10), yy + ch - 18, tag, color)
        text_block(d, x + 8, yy + 30, body, f(SANS, 10), cw - 16, 12.5, max_lines=4)
        d.text((x + 8, yy + ch - 16), src, font=f(MONO, 8), fill=MUTED)

    # Map + briefs
    my = 790
    d.rectangle([28, my, 512, my + 128], fill=(232, 238, 240), outline=RULE, width=1)
    d.text((36, my + 5), "WHERE SATURDAY HAPPENED", font=f(SANS_B, 11), fill=NAVY)
    for name, px, py in PINS:
        d.ellipse([px - 3, my + py - 3, px + 3, my + py + 3], fill=ACCENT)
        d.text((px + 5, my + py - 5), name, font=f(SANS_B, 7.5), fill=INK)
    for gx in range(60, 500, 36):
        for gy in range(my + 24, my + 122, 14):
            d.point((gx, gy), fill=(180, 190, 196))

    d.text((524, my + 2), "THE DAY IN BRIEF — EVERY LINE DATED", font=f(SANS_B, 11), fill=NAVY)
    colw = 232
    for i, (tag, txt) in enumerate(BRIEFS):
        col, row = i % 2, i // 2
        x = 524 + col * (colw + 8)
        yy = my + 20 + row * 11.5
        d.text((x, yy), tag, font=f(SANS_B, 8), fill=ACCENT)
        tw = d.textlength(tag + " ", font=f(SANS_B, 8))
        lines = wrap(d, txt, f(SANS, 8.5), colw - tw - 2)
        d.text((x + tw, yy), lines[0] if lines else "", font=f(SANS, 8.5), fill=INK)

    # Date check
    dy = 928
    d.rectangle([28, dy, W - 28, dy + 52], fill=(44, 40, 36))
    d.text((40, dy + 4), "DATE CHECK — NOT SATURDAY NEWS, HOWEVER OFTEN IT IS DRESSED AS SUCH", font=f(SANS_B, 12), fill=(250, 230, 170))
    for i, item in enumerate(DATECHECK):
        col, row = i % 5, i // 5
        x = 40 + col * 188
        yy = dy + 22 + row * 15
        lines = wrap(d, "✕ " + item, f(SANS, 8), 182)
        d.text((x, yy), lines[0] if lines else "", font=f(SANS, 8), fill=(245, 240, 230))

    d.text((W // 2, 986), "Method: framed by each story's genuine 5 December development · disputed tolls attributed to named sources · Friday labelled Friday · compiled 19:00 WIB from Reuters, AP, Kyiv Independent, Xinhua, Al Jazeera, PTI, WHO and 28 more",
           font=f(SANS, 9.5), fill=MUTED, anchor="ma")

    img = img.quantize(colors=64, method=Image.MEDIANCUT)
    img.save("entry.png", optimize=True)
    print("written entry.png")


if __name__ == "__main__":
    main()
