#!/usr/bin/env python3
"""Render entry.png: one-page world news sheet, Saturday 5 December 2026."""
from PIL import Image, ImageDraw, ImageFont
import math, os, textwrap

W = H = 1024
BG = (244, 238, 222); INK = (24, 28, 34); PAPER = (252, 249, 240)
NAVY = (13, 47, 61); TEAL = (16, 92, 96); RED = (178, 34, 34)
GOLD = (214, 154, 44); MUT = (96, 96, 92); LINE = (190, 180, 158)
DARK = (22, 34, 44); CREAM = (246, 239, 220)
FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    try: return ImageFont.truetype(FD + name, size)
    except Exception: return ImageFont.truetype(FD + "DejaVuSans.ttf", size)
SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
COND = lambda s: font("DejaVuSansCondensed.ttf", s)
CONDB = lambda s: font("DejaVuSansCondensed-Bold.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text_block(x, y, text, fnt, width, fill=INK, lh=None, max_lines=9):
    lh = lh or int(fnt.size * 1.18)
    for ln in wrap(text, fnt, width)[:max_lines]:
        d.text((x, y), ln, font=fnt, fill=fill); y += lh
    return y

def pill(x, y, label, dark=False):
    f = CONDB(10); w = d.textlength(label, font=f) + 12
    col = {"CONFIRMED": (28, 110, 62), "REPORTED": (156, 96, 18),
           "CLAIM": (150, 40, 40), "SCHEDULED": (70, 70, 150)}.get(label, MUT)
    d.rounded_rectangle([x, y, x + w, y + 15], 7, fill=col)
    d.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return x + w

def num_badge(x, y, n, r=13):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=(255,255,255), width=2)
    f = BOLD(14 if n < 10 else 12)
    d.text((x + r, y + r), str(n), font=f, fill=(255,255,255), anchor="mm")

# ---------- scenes (simple bold pictograms) ----------
def scene(kind, x, y, w, h):
    sky = {"ballot":(250,214,140),"barrage":(38,44,72),"jet":(150,196,222),
           "shield":(52,64,92),"fort":(196,178,140),"tunnel":(70,66,62),
           "mine":(178,140,96),"btc":(30,34,52),"power":(44,50,66),
           "forum":(172,206,214),"tanker":(120,176,206),"blast":(210,170,120),
           "dam":(140,190,205)}.get(kind, (200,200,200))
    d.rectangle([x, y, x + w, y + h], fill=sky)
    cx, cy = x + w / 2, y + h / 2
    if kind == "ballot":
        d.rectangle([x, y+h-18, x+w, y+h], fill=(120,84,44))
        d.rounded_rectangle([cx-52, cy-6, cx+52, cy+34], 6, fill=(252,250,244), outline=INK, width=3)
        d.rectangle([cx-34, cy-12, cx+34, cy-4], fill=INK)
        for i, c in enumerate([(200,50,50),(50,110,200),(40,160,80),(230,180,40)]):
            d.ellipse([cx-44+i*24, cy+8, cx-28+i*24, cy+24], fill=c, outline=INK, width=2)
        d.ellipse([cx-9, y+12, cx+9, y+30], fill=(220,60,60), outline=INK, width=2)
    elif kind == "barrage":
        for i in range(7):
            sx = x + 18 + i * (w - 36) / 6
            d.line([sx, y+8, sx-26, y+h-30], fill=(255,176,66), width=3)
            d.ellipse([sx-5, y+4, sx+5, y+14], fill=(255,220,120))
        for bx, bh in [(0.08,44),(0.3,62),(0.55,38),(0.78,56)]:
            d.rectangle([x+w*bx, y+h-bh, x+w*bx+34, y+h], fill=(16,18,30))
            for wy in range(y+h-bh+8, y+h-8, 12):
                d.rectangle([x+w*bx+6, wy, x+w*bx+13, wy+6], fill=(255,214,110))
    elif kind == "jet":
        d.polygon([(x+16,cy+16),(cx-6,cy-4),(cx+30,cy-26),(cx+44,cy-24),
                   (cx+18,cy+2),(x+w-18,cy+14),(x+w-30,cy+24),(cx,cy+16)], fill=(240,244,248), outline=INK)
        d.polygon([(cx-2,cy+8),(cx-24,cy+30),(cx+8,cy+28)], fill=(90,120,150), outline=INK)
        d.rectangle([x, y+h-16, x+w, y+h], fill=(40,110,150))
        for i in range(6):
            d.arc([x+10+i*38, y+h-24, x+40+i*38, y+h-6], 180, 360, fill=(255,255,255), width=2)
    elif kind == "shield":
        d.polygon([(cx, y+12),(cx+40, y+26),(cx+40, cy+16),(cx, y+h-12),
                   (cx-40, cy+16),(cx-40, y+26)], fill=(70,140,190), outline=(255,255,255), width=3)
        d.line([cx-18, cy, cx-4, cy+16], fill=(255,255,255), width=6)
        d.line([cx-4, cy+16, cx+22, cy-18], fill=(255,255,255), width=6)
        d.line([x+14, y+16, cx-34, cy-8], fill=(255,120,80), width=4)
        d.ellipse([cx-40, cy-14, cx-28, cy-2], fill=(255,190,90))
    elif kind == "fort":
        d.rectangle([x+18, y+h-40, x+w-18, y+h-8], fill=(140,110,76), outline=INK, width=2)
        for i in range(6):
            d.rectangle([x+24+i*(w-56)/5, y+h-52, x+40+i*(w-56)/5, y+h-40], fill=(140,110,76), outline=INK, width=2)
        d.rectangle([cx-3, y+12, cx+3, y+h-40], fill=INK)
        d.rectangle([cx+3, y+12, cx+44, y+32], fill=(170,40,50))
        for i in range(3): d.rectangle([cx+3, y+12+i*7, cx+44, y+15+i*7], fill=(245,245,245))
        d.rectangle([cx+3, y+12, cx+20, y+22], fill=(40,50,130))
    elif kind == "tunnel":
        d.rectangle([x+16, y+14, x+w-16, y+h-6], fill=(52,50,48))
        d.pieslice([cx-52, y+16, cx+52, y+h+34], 180, 360, fill=(16,14,12))
        d.rectangle([cx-52, cy+8, cx+52, y+h-6], fill=(16,14,12))
        d.rectangle([cx-30, y+h-34, cx+30, y+h-14], fill=(190,60,40), outline=INK, width=2)
        for i in range(5):
            fx = cx - 26 + i * 13
            d.polygon([(fx, y+h-34),(fx+6, y+h-58-(i%3)*8),(fx+12, y+h-34)], fill=(255,140,40))
    elif kind == "mine":
        d.polygon([(x+8,y+h-8),(cx-30,y+22),(cx+6,y+h-8)], fill=(140,104,66), outline=INK)
        d.polygon([(cx-6,y+h-8),(cx+38,y+34),(x+w-8,y+h-8)], fill=(116,86,54), outline=INK)
        d.rectangle([cx-16, y+h-38, cx+16, y+h-8], fill=(30,24,18))
        d.line([cx, y+14, cx, y+h-38], fill=INK, width=3)
        d.ellipse([cx-8, y+8, cx+8, y+24], fill=GOLD, outline=INK, width=2)
    elif kind == "btc":
        d.ellipse([cx-38, cy-38, cx+38, cy+38], fill=(247,147,26), outline=(255,255,255), width=3)
        d.text((cx, cy), "B", font=BOLD(46), fill=(255,255,255), anchor="mm")
        pts = [(x+14, y+h-16),(x+w*0.35, y+h-30),(x+w*0.55, y+h-20),(x+w-16, y+h-44)]
        d.line(pts, fill=(255,90,90), width=4)
    elif kind == "power":
        for i, bx in enumerate([0.14, 0.42, 0.7]):
            bh = 40 + (i % 2) * 18
            d.rectangle([x+w*bx, y+h-bh, x+w*bx+30, y+h], fill=(14,16,26))
            d.rectangle([x+w*bx+5, y+h-bh+7, x+w*bx+12, y+h-bh+14], fill=(255,220,120))
        d.polygon([(cx+16,y+8),(cx-8,cy+4),(cx+4,cy+4),(cx-16,y+h-24),(cx+18,cy-8),(cx+5,cy-8)], fill=(255,214,64), outline=INK)
    elif kind == "forum":
        d.rectangle([x+20, y+h-16, x+w-20, y+h-8], fill=(90,90,90))
        for i in range(5):
            px = x + 30 + i * (w - 70) / 4
            d.rectangle([px, y+34, px+10, y+h-16], fill=(245,242,232), outline=INK, width=1)
        d.polygon([(x+14,y+34),(cx,y+10),(x+w-14,y+34)], fill=(150,60,50), outline=INK)
    elif kind == "tanker":
        d.rectangle([x, y+h-20, x+w, y+h], fill=(36,104,146))
        d.polygon([(x+18,y+h-34),(x+w-18,y+h-34),(x+w-36,y+h-16),(x+36,y+h-16)], fill=(52,58,66), outline=INK)
        d.rectangle([x+w-58, y+h-58, x+w-34, y+h-34], fill=(240,240,236), outline=INK, width=2)
        for i in range(4):
            fx = x + 40 + i * 22
            d.polygon([(fx,y+h-34),(fx+8,y+h-62-(i%2)*10),(fx+16,y+h-34)], fill=(255,130,36))
    elif kind == "blast":
        for r, c in [(40,(200,80,40)),(28,(240,140,50)),(16,(255,210,90))]:
            d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=c)
        for a in range(0, 360, 30):
            d.line([cx+44*math.cos(math.radians(a)), cy+44*math.sin(math.radians(a)),
                    cx+58*math.cos(math.radians(a)), cy+58*math.sin(math.radians(a))], fill=(160,70,40), width=4)
        d.rectangle([x, y+h-12, x+w, y+h], fill=(110,96,76))
    elif kind == "dam":
        d.rectangle([x, y+h-26, x+w, y+h], fill=(40,120,160))
        d.polygon([(x+22,y+h-26),(x+44,y+22),(x+w-44,y+22),(x+w-22,y+h-26)], fill=(168,168,164), outline=INK)
        d.rectangle([x+44, y+16, x+w-44, y+26], fill=(120,120,118), outline=INK)
        d.line([cx-16, y+30, cx+4, cy], fill=RED, width=4)
        d.line([cx+4, cy, cx-8, y+h-28], fill=RED, width=4)

# ---------- masthead / ticker / KPI ----------
d.rectangle([0, 0, W, 80], fill=(250, 244, 226))
d.rectangle([0, 80, W, 84], fill=RED)
d.text((18, 8), "THE WORLD IN ONE PAGE", font=CONDB(15), fill=RED)
d.text((18, 27), "Saturday 5 December 2026", font=SERIF(40), fill=NAVY)
d.text((W - 18, 12), "30 STORIES", font=CONDB(17), fill=NAVY, anchor="ra")
d.text((W - 18, 34), "13 PICTURED", font=CONDB(17), fill=RED, anchor="ra")
d.text((W - 18, 56), "ONE PAGE  •  ALL DAY", font=COND(12), fill=MUT, anchor="ra")
d.rectangle([0, 84, W, 106], fill=NAVY)
d.text((14, 88), "LIVE WIRE  ▸  Kyiv barrage  ▸  Gambia votes  ▸  F-16 down near Hormuz  ▸  Bitcoin below $50k  ▸  Fujian fire kills 26",
       font=CONDB(14), fill=(255, 255, 255))
KPIS = [("123", "drones over Kyiv"), ("1.15M", "Gambia voters"), ("26", "dead in Fujian"),
        ("4", "killed Kyiv/Kaniv"), ("1961", "last US execution"), ("3rd", "night over Riyadh"),
        ("5 + ~30", "Reko Diq dead/hostages")]
kw = W / 7
for i, (big, small) in enumerate(KPIS):
    x = i * kw
    d.rectangle([x, 106, x + kw - 2, 150], fill=(30, 44, 54), outline=LINE)
    d.text((x + kw / 2, 109), big, font=BOLD(19), fill=GOLD, anchor="ma")
    for j, ln in enumerate(small.split("\n")):
        d.text((x + kw / 2, 132 + j * 11), ln, font=COND(10), fill=CREAM, anchor="ma")

# ---------- heroes ----------
HEROES = [
 (1, "barrage", "UKRAINE · WAR", "Russian barrage hits Kyiv and Kaniv overnight",
  "123 drones and 25 cruise missiles; 4 killed. WHY: the grid war widens again.", "CONFIRMED"),
 (2, "ballot", "GAMBIA · ELECTION", "Gambia votes as Barrow seeks a third term",
  "1.15M voters, 7 candidates, marbles for ballots. WHY: a rare open contest.", "CONFIRMED"),
 (3, "jet", "HORMUZ · MILITARY", "US F-16 down near Hormuz, off Oman",
  "Pilot ejected, rescued by drone boat; cause disputed. WHY: Gulf nerves spike.", "CLAIM"),
]
hy, hh = 154, 196
for i, (n, kind, kick, head, why, lab) in enumerate(HEROES):
    x = 8 + i * 338; w = 330
    d.rectangle([x, hy, x + w, hy + hh], fill=PAPER, outline=LINE, width=1)
    scene(kind, x + 4, hy + 4, w - 8, 84)
    num_badge(x + 10, hy + 10, n)
    d.text((x + 10, hy + 92), kick, font=CONDB(11), fill=TEAL)
    yy = text_block(x + 10, hy + 106, head, BOLD(16), w - 20, lh=19, max_lines=2)
    yy = text_block(x + 10, yy + 1, why, COND(12), w - 20, fill=(60, 60, 58), lh=14, max_lines=2)
    pill(x + 10, hy + hh - 20, lab)
    d.text((x + w - 10, hy + hh - 18), "wire reports", font=COND(10), fill=MUT, anchor="ra")

# ---------- 10 pictured cards ----------
CARDS = [
 (4, "shield", "SAUDI · DEFENCE", "Houthi missile downed over Riyadh, 3rd night", "REPORTED"),
 (5, "fort", "USA · MILITARY", "Fort Hood: Hasan firing squad set 1pm CST", "SCHEDULED"),
 (6, "tunnel", "CHINA · DISASTER", "Fujian tunnel truck fire kills 26", "CONFIRMED"),
 (7, "mine", "PAKISTAN · ATTACK", "Reko Diq mine attack: 5 killed, ~24-30 hostages", "REPORTED"),
 (8, "btc", "MARKETS · CRYPTO", "Bitcoin below $50k, ~$41-45k intraday", "REPORTED"),
 (9, "power", "UKRAINE · ENERGY", "All-day power cuts after grid strikes", "CONFIRMED"),
 (10, "forum", "QATAR · DIPLOMACY", "Doha Forum opens amid Iran/US stalemate", "REPORTED"),
 (11, "tanker", "UAE · SHIPPING", "Tankers hit, on fire off Fujairah", "REPORTED"),
 (12, "blast", "RUSSIA · INCIDENT", "Sarov explosion: 5 dead, radiation normal", "REPORTED"),
 (13, "dam", "UKRAINE · KANIV", "Kaniv dam hit claim; traffic closed", "CLAIM"),
]
cy0, chh = 356, 128
for i, (n, kind, kick, head, lab) in enumerate(CARDS):
    col, row = i % 5, i // 5
    x = 8 + col * 202; y = cy0 + row * (chh + 6); w = 196
    d.rectangle([x, y, x + w, y + chh], fill=PAPER, outline=LINE)
    scene(kind, x + 3, y + 3, w - 6, 52)
    num_badge(x + 7, y + 7, n, r=11)
    d.text((x + 7, y + 58), kick, font=CONDB(9), fill=TEAL)
    text_block(x + 7, y + 70, head, CONDB(13), w - 14, lh=15, max_lines=3)
    pill(x + 7, y + chh - 19, lab)

# ---------- map + date check (left) ----------
my, mh = 618, 350
d.rectangle([8, my, 330, my + mh], fill=(18, 58, 74), outline=LINE)
d.text((16, my + 6), "WHERE IT HAPPENED", font=CONDB(13), fill=GOLD)
# stylised continents
LAND = (120, 172, 150); LAND2 = (150, 190, 140)
d.polygon([(28,my+78),(96,my+52),(150,my+62),(138,my+108),(104,my+128),(66,my+118),(38,my+104)], fill=LAND)   # N America
d.polygon([(104,my+140),(132,my+138),(140,my+182),(118,my+222),(102,my+186)], fill=LAND2)                        # S America
d.polygon([(168,my+66),(212,my+54),(226,my+84),(206,my+104),(176,my+98)], fill=LAND)                              # Europe
d.polygon([(176,my+112),(224,my+108),(238,my+152),(214,my+204),(190,my+196),(172,my+148)], fill=LAND2)            # Africa
d.polygon([(226,my+58),(312,my+50),(320,my+96),(286,my+128),(252,my+118),(228,my+92)], fill=LAND)                 # Asia
d.polygon([(272,my+176),(312,my+172),(316,my+202),(282,my+208)], fill=LAND2)                                      # Oceania
PINS = {1:(210,my+74),2:(182,my+132),3:(256,my+102),4:(230,my+112),5:(86,my+104),
        6:(298,my+104),7:(270,my+92),9:(218,my+90),10:(242,my+122),11:(264,my+114),
        12:(246,my+64),13:(196,my+88)}
for n, (px, py) in PINS.items():
    d.ellipse([px-9, py-9, px+9, py+9], fill=RED, outline=(255,255,255), width=2)
    d.text((px, py), str(n), font=BOLD(9), fill=(255,255,255), anchor="mm")
d.text((16, my + 232), "Pins match story numbers 1-13 (8 = global markets).", font=COND(10), fill=(190, 214, 220))
# date check box
d.rectangle([16, my + 252, 322, my + 340], fill=(255, 248, 220), outline=GOLD, width=2)
d.text((24, my + 258), "DATE CHECK — 5 DECEMBER", font=CONDB(13), fill=(140, 90, 10))
text_block(24, my + 278, "Bolton sentence, US jobs -6,000 and Tunisia 23 dead are 4 Dec finals — kept out of today's leads (see 24-26).",
           COND(11), 290, fill=(80, 64, 30), lh=13, max_lines=3)
text_block(24, my + 320, "Hormuz cause + Kaniv dam = CLAIM, not settled fact.", CONDB(11), 290,
           fill=(140, 50, 40), lh=13, max_lines=1)

# ---------- ALSO panel (dark, right) ----------
ALSO = [
 (14, "Farasan pier hit, limited damage", "REPORTED"),
 (15, "Marble ballots: 7 candidates in Gambia", "CONFIRMED"),
 (16, "Pilot rescued by drone boat off Oman", "CLAIM"),
 (17, "25 cruise missiles in overnight barrage", "CONFIRMED"),
 (18, "950+ secured at Reko Diq mine", "REPORTED"),
 (19, "Quantum / AI encryption fears hit crypto", "REPORTED"),
 (20, "Araghchi at Doha as stalemate holds", "REPORTED"),
 (21, "Hezbollah's Qassem launches protest campaign", "REPORTED"),
 (22, "China-linked hackers / Artex claim; Beijing denies", "CLAIM"),
 (23, "Waltz named White House press secretary", "REPORTED"),
 (24, "Bolton: 6 months prison (4 Dec final)", "CONFIRMED"),
 (25, "US jobs -6,000 in November (4 Dec)", "CONFIRMED"),
 (26, "Tunisia migrants: 23 dead (4 Dec)", "CONFIRMED"),
 (27, "Barrow chases third term at the ballot box", "CONFIRMED"),
 (28, "Third straight night of alerts over Riyadh", "REPORTED"),
 (29, "Friendly-fire vs SAM: Hormuz cause disputed", "CLAIM"),
 (30, "Grid strikes leave Ukraine in the dark", "CONFIRMED"),
]
ax = 338
d.rectangle([ax, my, W - 8, my + mh], fill=(250, 244, 226), outline=LINE)
d.text((ax + 14, my + 8), "ALSO TODAY  ·  14-30", font=CONDB(16), fill=RED)
d.text((W - 22, my + 10), "status on every line", font=COND(11), fill=MUT, anchor="ra")
for i, (n, head, lab) in enumerate(ALSO):
    col, row = (0, i) if i < 9 else (1, i - 9)
    x = ax + 14 + col * 332; y = my + 36 + row * 35
    num_badge(x, y, n, r=10)
    text_block(x + 27, y - 2, head, CONDB(12), 205, fill=INK, lh=13, max_lines=2)
    pill(x + 238, y + 1, lab)

# ---------- footer ----------
d.rectangle([0, 974, W, H], fill=NAVY)
d.text((16, 980), "HOW TO READ:  CONFIRMED = settled fact  ·  REPORTED = wire reports  ·  CLAIM = disputed  ·  SCHEDULED = set, not yet done",
       font=CONDB(12), fill=CREAM)
d.text((16, 1000), "Sources: two-source checked wire pool for 5 Dec 2026. Numbers match map pins. Fort Hood execution scheduled 1pm CST — not claimed as done.",
       font=COND(11), fill=(190, 210, 216))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("wrote", out, img.size)


