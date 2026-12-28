#!/usr/bin/env python3
"""Draw the '21 November 2026 world news in one image' poster with PIL.

Run locally (PIL is only a build-time tool; the submitted program main.py
uses the standard library alone and copies the finished entry.png).
Output: ../entry.png  (1024x1024, PNG, well under 1 MiB)

Stories are the day's reporting of Saturday 21 November 2026; see README.md
for the story list and sources.
"""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "entry.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")

W = H = 1024
PAPER = (247, 243, 234)
INK = (18, 22, 33)
MUTED = (92, 96, 108)
RULE = (18, 22, 33)
RED = (178, 34, 44)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 12], fill=RED)
d.text((48, 30), "THE WORLD IN ONE IMAGE", font=font(BOLD, 30), fill=RED)
d.text((46, 62), "21 NOVEMBER 2026", font=font(SERIF_B, 74), fill=INK)
d.text((48, 148), "SATURDAY  •  THE DAY'S BIGGEST STORIES, ON ONE PAGE",
       font=font(BOLD, 25), fill=MUTED)
d.line([48, 192, W - 48, 192], fill=RULE, width=5)
d.line([48, 202, W - 48, 202], fill=RULE, width=2)

# ---------- panels ----------
# (accent, kicker, headline, body, icon)
PANELS = [
    ((26, 110, 66), "CLIMATE • COP31, ANTALYA",
     "COP31 runs into overtime, still no deal",
     "Talks pass Friday's close with no consensus; a third draft is awaited amid rows over fossil fuels & finance.", "leaf"),
    ((38, 64, 128), "WAR • UKRAINE",
     "Kyiv toll rises to 6 in huge barrage",
     "400+ drones & 110 missiles hit 3 Dnipro bridges & the grid; 2 more die in Lviv, missiles fall in Poland.", "missile"),
    ((196, 108, 20), "MIDDLE EAST • HORMUZ",
     "Tanker ablaze after hitting mine",
     "Iran's navy says a tanker hit a sea mine east of Hormuz; UK agency: 2 tankers hit by projectiles off Oman.", "tanker"),
    ((150, 40, 60), "WAR • GAZA",
     "Israeli strike on car kills 3 in Gaza",
     "Air strike hits a vehicle in Tel al-Hawa, Gaza City; a fourth man is shot dead in Jabalia the same day.", "burst"),
    ((178, 34, 44), "MARKETS • WALL STREET",
     "$4 trillion wiped off Nasdaq in AI rout",
     "Nasdaq falls 5.3% on Friday, its worst week since 2020; Anthropic drops 8.5% and Nvidia 14%.", "crash"),
    ((96, 52, 138), "JUSTICE • NEW YORK",
     "235 months for Pannun murder plot",
     "US court jails India's Nikhil Gupta for the foiled murder-for-hire plot against separatist Gurpatwant Pannun.", "scales"),
    ((200, 90, 10), "SOUTH ASIA • BANGLADESH",
     "Fresh arson attacks rock Bangladesh",
     "Petrol bombs & fires amid unrest over ex-PM Hasina's planned return; 124 arrested in Dhaka.", "flame"),
    ((30, 90, 160), "EUROPE • PROTESTS",
     "Young protesters rally across Europe",
     "Youth marches protest high living costs and rising military spending.", "crowd"),
]

GX, GY = 48, 216          # grid origin
GW, GH = 456, 164         # panel size
GAP = 14

for i, (accent, kicker, head, body, icon) in enumerate(PANELS):
    col, row = i % 2, i // 2
    x0 = GX + col * (GW + GAP)
    y0 = GY + row * (GH + GAP)
    x1, y1 = x0 + GW, y0 + GH
    d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=(255, 255, 255),
                        outline=(205, 200, 188), width=2)
    d.rounded_rectangle([x0, y0, x0 + 14, y1], radius=6, fill=accent)
    tx = x0 + 30
    d.text((tx, y0 + 12), kicker, font=font(BOLD, 19), fill=accent)
    hl = wrap(d, head, font(BOLD, 25), GW - 118)
    hy = y0 + 36
    for ln in hl[:2]:
        d.text((tx, hy), ln, font=font(BOLD, 25), fill=INK)
        hy += 28
    bl = wrap(d, body, font(REG, 18), GW - 48)
    by = hy + 4
    for ln in bl[:3]:
        d.text((tx, by), ln, font=font(REG, 18), fill=(52, 56, 68))
        by += 22
    # small icon, top-right
    cx, cy = x1 - 44, y0 + 42
    if icon == "leaf":
        d.ellipse([cx - 16, cy - 14, cx + 16, cy + 14], fill=accent)
        d.line([cx - 12, cy + 12, cx + 14, cy - 12], fill=(255, 255, 255), width=3)
    elif icon == "missile":
        d.polygon([(cx - 6, cy + 16), (cx + 14, cy - 16), (cx + 18, cy - 4), (cx + 2, cy + 20)], fill=accent)
        d.line([cx - 18, cy + 18, cx - 6, cy + 8], fill=accent, width=5)
    elif icon == "tanker":
        d.polygon([(cx - 20, cy + 4), (cx + 20, cy + 4), (cx + 13, cy + 15), (cx - 13, cy + 15)], fill=accent)
        d.rectangle([cx - 10, cy - 8, cx + 8, cy + 4], fill=accent)
        d.polygon([(cx, cy - 22), (cx - 6, cy - 10), (cx + 6, cy - 10)], fill=(200, 60, 30))
    elif icon == "burst":
        pts = []
        import math
        for k in range(16):
            r = 20 if k % 2 == 0 else 8
            a = math.pi * k / 8
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        d.polygon(pts, fill=accent)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 255, 255))
    elif icon == "crash":
        for j, hh in enumerate([26, 18, 9]):
            d.rectangle([cx - 18 + j * 13, cy + 16 - hh, cx - 9 + j * 13, cy + 16], fill=accent)
        d.line([cx - 20, cy - 14, cx + 18, cy + 12], fill=accent, width=4)
        d.polygon([(cx + 18, cy + 12), (cx + 6, cy + 10), (cx + 14, cy + 2)], fill=accent)
    elif icon == "scales":
        d.line([cx, cy - 16, cx, cy + 14], fill=accent, width=5)
        d.line([cx - 16, cy - 10, cx + 16, cy - 10], fill=accent, width=4)
        d.polygon([(cx - 16, cy - 10), (cx - 24, cy + 4), (cx - 8, cy + 4)], fill=accent)
        d.polygon([(cx + 16, cy - 10), (cx + 8, cy + 4), (cx + 24, cy + 4)], fill=accent)
    elif icon == "flame":
        d.polygon([(cx, cy - 20), (cx + 7, cy - 6), (cx + 13, cy + 2),
                   (cx + 10, cy + 14), (cx, cy + 19), (cx - 10, cy + 14),
                   (cx - 13, cy + 2), (cx - 7, cy - 6)], fill=accent)
        d.polygon([(cx, cy + 2), (cx + 5, cy + 9), (cx + 3, cy + 15),
                   (cx, cy + 17), (cx - 3, cy + 15), (cx - 5, cy + 9)], fill=(245, 190, 40))
    elif icon == "crowd":
        for dx in (-15, 0, 15):
            d.ellipse([cx + dx - 6, cy - 14, cx + dx + 6, cy - 2], fill=accent)
            d.polygon([(cx + dx - 8, cy + 16), (cx + dx + 8, cy + 16),
                       (cx + dx + 5, cy), (cx + dx - 5, cy)], fill=accent)
        d.line([cx - 20, cy - 20, cx + 20, cy - 20], fill=accent, width=4)

# ---------- footer ticker ----------
fy = GY + 4 * (GH + GAP) - GAP + 14
d.line([48, fy, W - 48, fy], fill=RULE, width=3)
ticker = ("ALSO SATURDAY:  Anthropic researcher claims Claude proved the Riemann Hypothesis  •  "
          "M5.8 quake hits Qinghai, China  •  Air Niugini jet lands safely in the Philippines, "
          "all 146 aboard safe  •  FBI probes suspected breach of US crime database")
tl = wrap(d, ticker, font(BOLD, 19), W - 96)
ty = fy + 12
for ln in tl[:3]:
    d.text((48, ty), ln, font=font(BOLD, 19), fill=INK)
    ty += 26

img.save(OUT, format="PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes", img.size)
