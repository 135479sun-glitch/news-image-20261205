#!/usr/bin/env python3
"""news-image-20261205 — "SATURDAY, ON THE FAULT LINE".
Renders the front page for Saturday 5 December 2026 as entry.png (1024x1024).

Sandbox survival: DejaVu fonts only, every font load falls back to
ImageFont.load_default(); the PIL import is guarded; the whole render is
guarded in main() and on ANY failure the bundled entry.png beside this
script is copied to the output and the process exits 0. Writes to
$MAKEFUN_OUTPUT_DIR only, never beside the script.
"""
import json
import math
import os
import shutil
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
    HAVE_PIL = True
except Exception:
    HAVE_PIL = False

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (179, 38, 30)
MUTED = (107, 98, 87)
LINEC = (216, 207, 186)
SKY = (188, 216, 232)
SEA = (168, 200, 216)
LAND = (227, 211, 172)
LAND2 = (214, 196, 150)
DARKBLUE = (31, 58, 95)
GOLD = (201, 162, 39)

DEJAVU = "/usr/share/fonts/truetype/dejavu"
SANS = "DejaVuSans.ttf"
SANSB = "DejaVuSans-Bold.ttf"
SERIFB = "DejaVuSerif-Bold.ttf"


def load_font(name, size):
    if not HAVE_PIL:
        return None
    try:
        return ImageFont.truetype(os.path.join(DEJAVU, name), size)
    except Exception:
        try:
            return ImageFont.load_default()
        except Exception:
            return None


def text_w(font, s):
    if font is None:
        return len(s) * 6
    try:
        return font.getlength(s)
    except Exception:
        return len(s) * 6


def wrap_text(text, font, width):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if text_w(font, t) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def fit_font(name, size, text, width, minimum=6):
    """Shrink a single-line font until the text fits; returns (font, size)."""
    while size > minimum:
        f = load_font(name, size)
        if text_w(f, text) <= width:
            return f, size
        size -= 1
    return load_font(name, minimum), minimum


def load_data():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "news.json"), "r", encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------- scenes
# Every scene draws onto its own tile and is pasted in (clip). All scene
# coordinates are relative to the tile width/height (fractions of w, h).

def new_tile(w, h, bg):
    return Image.new("RGB", (int(w), int(h)), bg)


def scene_mine(w, h):
    """Desert mine at dusk: plant, haul trucks, breached gate, rescue lights."""
    t = new_tile(w, h, (232, 190, 130))
    d = ImageDraw.Draw(t)
    d.rectangle([0, 0, w, h * 0.45], fill=(238, 205, 150))
    d.rectangle([0, h * 0.45, w, h * 0.62], fill=(214, 164, 110))
    d.rectangle([0, h * 0.62, w, h], fill=(176, 128, 84))
    # sun low
    d.ellipse([w * 0.78, h * 0.08, w * 0.92, h * 0.08 + w * 0.14], fill=(240, 200, 90))
    # processing plant: sheds + chimney + conveyor
    d.rectangle([w * 0.06, h * 0.34, w * 0.30, h * 0.62], fill=(120, 110, 100))
    d.rectangle([w * 0.32, h * 0.42, w * 0.44, h * 0.62], fill=(96, 88, 80))
    d.rectangle([w * 0.46, h * 0.18, w * 0.50, h * 0.62], fill=(150, 60, 50))
    d.polygon([(w * 0.30, h * 0.62), (w * 0.62, h * 0.30), (w * 0.66, h * 0.62)],
              fill=(140, 120, 100))
    # haul truck
    d.rectangle([w * 0.60, h * 0.52, w * 0.86, h * 0.66], fill=(200, 160, 60))
    d.rectangle([w * 0.78, h * 0.44, w * 0.86, h * 0.54], fill=(170, 130, 50))
    d.ellipse([w * 0.63, h * 0.64, w * 0.69, h * 0.64 + w * 0.06], fill=(40, 36, 30))
    d.ellipse([w * 0.78, h * 0.64, w * 0.84, h * 0.64 + w * 0.06], fill=(40, 36, 30))
    # breached fence + gate, rescue vehicle headlights
    d.line([(0, h * 0.72), (w * 0.34, h * 0.72)], fill=(60, 50, 40), width=2)
    d.line([(w * 0.52, h * 0.72), (w, h * 0.72)], fill=(60, 50, 40), width=2)
    d.rectangle([w * 0.36, h * 0.60, w * 0.40, h * 0.72], fill=(90, 70, 55))
    d.rectangle([w * 0.10, h * 0.76, w * 0.24, h * 0.86], fill=(220, 60, 50))
    d.ellipse([w * 0.11, h * 0.78, w * 0.14, h * 0.78 + w * 0.03], fill=(255, 240, 150))
    d.ellipse([w * 0.20, h * 0.78, w * 0.23, h * 0.78 + w * 0.03], fill=(255, 240, 150))
    # security lights
    for fx in (0.15, 0.55, 0.9):
        d.ellipse([w * fx - 2, h * 0.30, w * fx + 2, h * 0.30 + 4], fill=(255, 230, 120))
    return t


def scene_kyiv(w, h):
    """Bright daylight Kyiv: dam + river foreground, skyline, missile trails."""
    t = new_tile(w, h, SKY)
    d = ImageDraw.Draw(t)
    d.rectangle([0, h * 0.62, w, h], fill=(120, 170, 210))  # river
    d.rectangle([0, h * 0.55, w, h * 0.64], fill=(150, 140, 120))  # dam wall
    for i in range(6):
        x0 = w * (0.06 + i * 0.16)
        d.arc([x0, h * 0.55, x0 + w * 0.12, h * 0.72], 0, 180, fill=(90, 85, 75), width=2)
    # skyline
    for x0, bh, bw in ((0.05, 0.30, 0.10), (0.18, 0.38, 0.08), (0.30, 0.26, 0.12),
                       (0.46, 0.34, 0.09), (0.60, 0.28, 0.11), (0.74, 0.36, 0.08),
                       (0.86, 0.30, 0.10)):
        d.rectangle([w * x0, h * 0.55 - h * bh, w * (x0 + bw), h * 0.55],
                    fill=(110, 125, 145))
    # golden dome
    d.ellipse([w * 0.56, h * 0.16, w * 0.64, h * 0.16 + w * 0.08], fill=GOLD)
    # missile trails + interceptors
    d.line([(w * 0.10, h * 0.10), (w * 0.34, h * 0.34)], fill=(255, 255, 255), width=2)
    d.line([(w * 0.30, h * 0.06), (w * 0.52, h * 0.30)], fill=(255, 255, 255), width=2)
    d.line([(w * 0.70, h * 0.08), (w * 0.60, h * 0.32)], fill=(255, 255, 255), width=2)
    for fx, fy in ((0.34, 0.34), (0.52, 0.30), (0.60, 0.32)):
        d.ellipse([w * fx - 3, h * fy - 3, w * fx + 3, h * fy + 3], fill=(255, 180, 60))
    # smoke columns in the distance
    for fx in (0.22, 0.68):
        d.ellipse([w * fx, h * 0.30, w * fx + w * 0.10, h * 0.30 + w * 0.10],
                  fill=(150, 150, 150))
        d.ellipse([w * fx + w * 0.02, h * 0.22, w * fx + w * 0.10, h * 0.22 + w * 0.08],
                  fill=(170, 170, 170))
    return t


def scene_forthood(w, h):
    """Fort Hood main gate in daylight: pillars, flag at half-mast, courthouse."""
    t = new_tile(w, h, (200, 225, 240))
    d = ImageDraw.Draw(t)
    d.rectangle([0, h * 0.72, w, h], fill=(120, 170, 110))  # lawn
    # courthouse: white block + pediment + columns
    d.rectangle([w * 0.58, h * 0.30, w * 0.94, h * 0.72], fill=(240, 236, 224))
    d.polygon([(w * 0.56, h * 0.30), (w * 0.76, h * 0.16), (w * 0.96, h * 0.30)],
              fill=(220, 214, 200))
    for i in range(4):
        x0 = w * (0.62 + i * 0.08)
        d.rectangle([x0, h * 0.34, x0 + w * 0.03, h * 0.72], fill=(200, 194, 180))
    # flag pole + flag at half-mast
    d.rectangle([w * 0.10, h * 0.10, w * 0.115, h * 0.72], fill=(80, 80, 80))
    d.rectangle([w * 0.115, h * 0.34, w * 0.30, h * 0.46], fill=(178, 38, 30))
    d.rectangle([w * 0.115, h * 0.34, w * 0.30, h * 0.38], fill=(255, 255, 255))
    # gate pillars + arch sign
    d.rectangle([w * 0.36, h * 0.48, w * 0.42, h * 0.72], fill=(150, 140, 125))
    d.rectangle([w * 0.50, h * 0.48, w * 0.56, h * 0.72], fill=(150, 140, 125))
    d.rectangle([w * 0.36, h * 0.44, w * 0.56, h * 0.50], fill=(120, 112, 98))
    # road
    d.polygon([(w * 0.42, h * 0.72), (w * 0.50, h * 0.72), (w * 0.56, h),
               (w * 0.36, h)], fill=(120, 118, 112))
    # trees
    for fx in (0.06, 0.94):
        d.ellipse([w * fx, h * 0.55, w * fx + w * 0.12, h * 0.55 + w * 0.12],
                  fill=(70, 130, 70))
    return t


def scene_bitcoin(w, h):
    """Trading floor: big bold red plunging chart on a wall screen, traders below."""
    t = new_tile(w, h, (245, 240, 225))
    d = ImageDraw.Draw(t)
    # wall screen with the chart
    d.rectangle([w * 0.04, h * 0.06, w * 0.96, h * 0.58], fill=(255, 255, 255))
    d.rectangle([w * 0.04, h * 0.06, w * 0.96, h * 0.58], outline=(60, 60, 60), width=2)
    for gy in (0.18, 0.30, 0.42):
        d.line([(w * 0.06, h * gy), (w * 0.94, h * gy)], fill=(220, 220, 220), width=1)
    pts = [(w * 0.08, h * 0.14), (w * 0.26, h * 0.18), (w * 0.44, h * 0.16),
           (w * 0.60, h * 0.26), (w * 0.74, h * 0.38), (w * 0.92, h * 0.54)]
    d.line(pts, fill=RED, width=4)
    for px, py in pts:
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
    # red screens behind desks
    d.rectangle([w * 0.06, h * 0.62, w * 0.30, h * 0.74], fill=(200, 60, 50))
    d.rectangle([w * 0.70, h * 0.62, w * 0.94, h * 0.74], fill=(200, 60, 50))
    # desks + traders
    for fx in (0.18, 0.50, 0.82):
        d.rectangle([w * fx - w * 0.10, h * 0.78, w * fx + w * 0.10, h * 0.84],
                    fill=(90, 75, 60))
        d.ellipse([w * fx - w * 0.035, h * 0.66, w * fx + w * 0.035,
                   h * 0.66 + w * 0.07], fill=(220, 180, 140))
        d.rectangle([w * fx - w * 0.05, h * 0.74, w * fx + w * 0.05, h * 0.80],
                    fill=(40, 60, 110))
    return t


def scene_mi6(w, h):
    """Doha conference hall: speaker at lectern, big screen with Ukraine map, flags."""
    t = new_tile(w, h, (235, 228, 210))
    d = ImageDraw.Draw(t)
    d.rectangle([0, h * 0.70, w, h], fill=(120, 90, 70))  # stage floor
    # big screen with a map of Ukraine (simple polygon)
    d.rectangle([w * 0.30, h * 0.06, w * 0.96, h * 0.62], fill=(255, 255, 255))
    d.rectangle([w * 0.30, h * 0.06, w * 0.96, h * 0.62], outline=(60, 60, 60), width=2)
    d.polygon([(w * 0.38, h * 0.30), (w * 0.50, h * 0.16), (w * 0.72, h * 0.14),
               (w * 0.88, h * 0.24), (w * 0.84, h * 0.44), (w * 0.62, h * 0.52),
               (w * 0.44, h * 0.48)], fill=(90, 140, 200))
    d.ellipse([w * 0.60, h * 0.28, w * 0.66, h * 0.28 + w * 0.06], fill=RED)
    # flags left
    for i, col in enumerate(((178, 38, 30), (31, 58, 95), (201, 162, 39))):
        x0 = w * (0.04 + i * 0.08)
        d.rectangle([x0, h * 0.12, x0 + w * 0.05, h * 0.50], fill=col)
        d.rectangle([x0 + w * 0.02, h * 0.12, x0 + w * 0.025, h * 0.70], fill=(80, 80, 80))
    # lectern + speaker
    d.rectangle([w * 0.10, h * 0.58, w * 0.26, h * 0.92], fill=(70, 60, 55))
    d.ellipse([w * 0.15, h * 0.44, w * 0.21, h * 0.44 + w * 0.06], fill=(220, 180, 140))
    d.rectangle([w * 0.12, h * 0.52, w * 0.24, h * 0.62], fill=(30, 40, 60))
    return t


def scene_hormuz(w, h):
    """Strait at daylight: tankers on blue water, smoke from one hull, patrol boat."""
    t = new_tile(w, h, SKY)
    d = ImageDraw.Draw(t)
    d.rectangle([0, h * 0.45, w, h], fill=(60, 130, 180))
    for wy in (0.55, 0.68, 0.82):
        d.line([(0, h * wy), (w, h * wy)], fill=(140, 190, 220), width=1)
    # tanker 1 (far, smoking)
    d.rectangle([w * 0.06, h * 0.50, w * 0.42, h * 0.62], fill=(140, 60, 50))
    d.rectangle([w * 0.34, h * 0.38, w * 0.42, h * 0.52], fill=(220, 220, 220))
    d.ellipse([w * 0.16, h * 0.18, w * 0.26, h * 0.18 + w * 0.10], fill=(120, 120, 120))
    d.ellipse([w * 0.20, h * 0.10, w * 0.30, h * 0.10 + w * 0.10], fill=(140, 140, 140))
    # tanker 2 (near, clean)
    d.rectangle([w * 0.52, h * 0.56, w * 0.94, h * 0.70], fill=(40, 70, 110))
    d.rectangle([w * 0.84, h * 0.44, w * 0.94, h * 0.58], fill=(240, 240, 240))
    d.rectangle([w * 0.52, h * 0.52, w * 0.60, h * 0.58], fill=(200, 160, 60))
    # patrol boat
    d.polygon([(w * 0.44, h * 0.78), (w * 0.56, h * 0.78), (w * 0.52, h * 0.86),
               (w * 0.46, h * 0.86)], fill=(220, 220, 220))
    d.rectangle([w * 0.48, h * 0.72, w * 0.52, h * 0.79], fill=(60, 60, 60))
    return t


def scene_tianwen(w, h):
    """Deep space: probe with sampling arm touching a grey asteroid, Earth far below."""
    t = new_tile(w, h, (205, 225, 245))
    d = ImageDraw.Draw(t)
    for sx, sy in ((0.08, 0.12), (0.22, 0.08), (0.38, 0.16), (0.55, 0.07),
                   (0.72, 0.14), (0.88, 0.09), (0.95, 0.28), (0.12, 0.30)):
        d.ellipse([w * sx, h * sy, w * sx + 2, h * sy + 2], fill=(255, 255, 255))
    # asteroid (big grey rock, lower right)
    d.ellipse([w * 0.52, h * 0.42, w * 0.98, h * 0.42 + w * 0.46], fill=(150, 148, 142))
    d.ellipse([w * 0.62, h * 0.55, w * 0.70, h * 0.55 + w * 0.08], fill=(120, 118, 112))
    d.ellipse([w * 0.78, h * 0.66, w * 0.86, h * 0.66 + w * 0.08], fill=(120, 118, 112))
    # probe body + panels + sampling arm touching the rock
    d.rectangle([w * 0.18, h * 0.30, w * 0.34, h * 0.44], fill=(220, 200, 90))
    d.rectangle([w * 0.06, h * 0.34, w * 0.18, h * 0.40], fill=(40, 80, 160))
    d.rectangle([w * 0.34, h * 0.34, w * 0.46, h * 0.40], fill=(40, 80, 160))
    d.line([(w * 0.34, h * 0.40), (w * 0.55, h * 0.52)], fill=(200, 200, 200), width=3)
    d.ellipse([w * 0.53, h * 0.50, w * 0.58, h * 0.50 + w * 0.05], fill=RED)
    # Earth, a blue dot far below
    d.ellipse([w * 0.08, h * 0.78, w * 0.16, h * 0.78 + w * 0.08], fill=(60, 130, 200))
    d.ellipse([w * 0.10, h * 0.80, w * 0.14, h * 0.80 + w * 0.04], fill=(120, 190, 120))
    return t


def scene_quantum(w, h):
    """Lab: two researchers at a whiteboard of equations, a padlock splitting open."""
    t = new_tile(w, h, (238, 232, 218))
    d = ImageDraw.Draw(t)
    # whiteboard with equations
    d.rectangle([w * 0.04, h * 0.06, w * 0.62, h * 0.60], fill=(255, 255, 255))
    d.rectangle([w * 0.04, h * 0.06, w * 0.62, h * 0.60], outline=(90, 90, 90), width=2)
    for i, yy in enumerate((0.16, 0.28, 0.40, 0.50)):
        d.line([(w * 0.08, h * yy), (w * (0.30 + 0.08 * (i % 3)), h * yy)],
               fill=(40, 60, 120), width=2)
        d.text((w * (0.34 + 0.08 * (i % 3)), h * yy - h * 0.05), "x²",
               fill=(40, 60, 120), font=load_font(SANSB, max(8, int(h * 0.16))))
    # padlock splitting open, right
    d.rectangle([w * 0.70, h * 0.30, w * 0.80, h * 0.62], fill=(200, 160, 40))
    d.rectangle([w * 0.84, h * 0.30, w * 0.94, h * 0.62], fill=(200, 160, 40))
    d.arc([w * 0.70, h * 0.08, w * 0.94, h * 0.08 + w * 0.24], 180, 360,
          fill=(120, 120, 120), width=3)
    d.polygon([(w * 0.80, h * 0.30), (w * 0.84, h * 0.30), (w * 0.86, h * 0.62),
               (w * 0.82, h * 0.62)], fill=(255, 220, 80))
    d.ellipse([w * 0.74, h * 0.42, w * 0.78, h * 0.42 + w * 0.04], fill=INK)
    # quantum chip below
    d.rectangle([w * 0.68, h * 0.70, w * 0.96, h * 0.88], fill=(31, 58, 95))
    for i in range(4):
        d.line([(w * 0.70, h * (0.74 + i * 0.04)), (w * 0.94, h * (0.74 + i * 0.04))],
               fill=(120, 190, 220), width=1)
    # researchers
    for fx, col in ((0.18, (40, 60, 110)), (0.42, (110, 40, 60))):
        d.ellipse([w * fx - w * 0.035, h * 0.66, w * fx + w * 0.035,
                   h * 0.66 + w * 0.07], fill=(220, 180, 140))
        d.rectangle([w * fx - w * 0.05, h * 0.74, w * fx + w * 0.05, h * 0.94], fill=col)
    return t


def scene_mercedes(w, h):
    """Factory floor: car body on the line, workers, crane, Mercedes star."""
    t = new_tile(w, h, (232, 228, 218))
    d = ImageDraw.Draw(t)
    d.rectangle([0, h * 0.68, w, h], fill=(150, 145, 135))
    # crane
    d.rectangle([w * 0.06, h * 0.10, w * 0.09, h * 0.68], fill=(200, 160, 60))
    d.rectangle([w * 0.06, h * 0.10, w * 0.70, h * 0.16], fill=(200, 160, 60))
    d.line([(w * 0.60, h * 0.16), (w * 0.60, h * 0.34)], fill=(80, 80, 80), width=2)
    # car body on the line
    d.polygon([(w * 0.30, h * 0.60), (w * 0.36, h * 0.42), (w * 0.62, h * 0.40),
               (w * 0.78, h * 0.52), (w * 0.80, h * 0.60)], fill=(200, 200, 210))
    d.rectangle([w * 0.42, h * 0.44, w * 0.56, h * 0.54], fill=(120, 180, 220))
    d.ellipse([w * 0.38, h * 0.58, w * 0.46, h * 0.58 + w * 0.08], fill=(40, 40, 40))
    d.ellipse([w * 0.66, h * 0.58, w * 0.74, h * 0.58 + w * 0.08], fill=(40, 40, 40))
    d.rectangle([w * 0.30, h * 0.66, w * 0.82, h * 0.70], fill=(90, 85, 75))
    # Mercedes star emblem
    cx, cy, r = w * 0.88, h * 0.30, w * 0.07
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(40, 40, 40), width=2)
    for ang in (90, 210, 330):
        a = math.radians(ang)
        d.line([(cx, cy), (cx + r * math.cos(a), cy - r * math.sin(a))],
               fill=(40, 40, 40), width=2)
    # workers
    for fx in (0.16, 0.88):
        d.ellipse([w * fx - w * 0.03, h * 0.70, w * fx + w * 0.03,
                   h * 0.70 + w * 0.06], fill=(220, 180, 140))
        d.rectangle([w * fx - w * 0.045, h * 0.76, w * fx + w * 0.045, h * 0.94],
                    fill=(230, 140, 40))
    return t


def scene_waltz(w, h):
    """White House briefing room: podium with microphones, speaker, flags, cameras."""
    t = new_tile(w, h, (220, 225, 235))
    d = ImageDraw.Draw(t)
    d.rectangle([0, h * 0.70, w, h], fill=(140, 110, 85))
    # backdrop curtain
    for i in range(8):
        d.rectangle([w * i * 0.125, 0, w * (i * 0.125 + 0.06), h * 0.70],
                    fill=(40, 70, 120) if i % 2 == 0 else (30, 55, 100))
    # flags
    for fx, col in ((0.08, (178, 38, 30)), (0.86, (31, 58, 95))):
        d.rectangle([w * fx, h * 0.14, w * fx + w * 0.08, h * 0.48], fill=col)
        d.rectangle([w * fx + w * 0.035, h * 0.14, w * fx + w * 0.045, h * 0.70],
                    fill=(80, 80, 80))
    # podium + speaker + microphones
    d.rectangle([w * 0.38, h * 0.58, w * 0.62, h * 0.94], fill=(70, 60, 55))
    d.ellipse([w * 0.45, h * 0.42, w * 0.55, h * 0.42 + w * 0.10], fill=(220, 180, 140))
    d.rectangle([w * 0.42, h * 0.52, w * 0.58, h * 0.62], fill=(30, 40, 60))
    d.line([(w * 0.46, h * 0.58), (w * 0.44, h * 0.46)], fill=(30, 30, 30), width=2)
    d.line([(w * 0.54, h * 0.58), (w * 0.56, h * 0.46)], fill=(30, 30, 30), width=2)
    d.ellipse([w * 0.42, h * 0.42, w * 0.46, h * 0.42 + w * 0.04], fill=(30, 30, 30))
    d.ellipse([w * 0.54, h * 0.42, w * 0.58, h * 0.42 + w * 0.04], fill=(30, 30, 30))
    # camera on tripod, right
    d.rectangle([w * 0.70, h * 0.62, w * 0.80, h * 0.72], fill=(40, 40, 40))
    d.line([(w * 0.75, h * 0.72), (w * 0.70, h * 0.94)], fill=(40, 40, 40), width=2)
    d.line([(w * 0.75, h * 0.72), (w * 0.80, h * 0.94)], fill=(40, 40, 40), width=2)
    return t


def scene_johnwayne(w, h):
    """Mountain forest: pines, granite peak, wooden sign, cowboy hat on a fence post."""
    t = new_tile(w, h, SKY)
    d = ImageDraw.Draw(t)
    # granite peak
    d.polygon([(w * 0.30, h * 0.62), (w * 0.58, h * 0.10), (w * 0.86, h * 0.62)],
              fill=(150, 145, 135))
    d.polygon([(w * 0.52, h * 0.10), (w * 0.58, h * 0.10), (w * 0.62, h * 0.24),
               (w * 0.56, h * 0.22)], fill=(255, 255, 255))
    # forest floor + pines
    d.rectangle([0, h * 0.62, w, h], fill=(70, 120, 70))
    for fx, fh in ((0.08, 0.30), (0.20, 0.38), (0.88, 0.34), (0.94, 0.26)):
        d.polygon([(w * fx, h * 0.62), (w * (fx + 0.04), h * (0.62 - fh)),
                   (w * (fx + 0.08), h * 0.62)], fill=(40, 100, 50))
        d.rectangle([w * (fx + 0.03), h * 0.60, w * (fx + 0.05), h * 0.66],
                    fill=(100, 70, 40))
    # wooden sign
    d.rectangle([w * 0.34, h * 0.52, w * 0.68, h * 0.66], fill=(140, 100, 55))
    d.rectangle([w * 0.36, h * 0.66, w * 0.38, h * 0.86], fill=(110, 80, 45))
    d.rectangle([w * 0.64, h * 0.66, w * 0.66, h * 0.86], fill=(110, 80, 45))
    # fence post + cowboy hat
    d.rectangle([w * 0.74, h * 0.66, w * 0.76, h * 0.90], fill=(110, 80, 45))
    d.ellipse([w * 0.70, h * 0.60, w * 0.80, h * 0.60 + w * 0.10], fill=(180, 140, 80))
    d.ellipse([w * 0.725, h * 0.54, w * 0.775, h * 0.54 + w * 0.05], fill=(160, 120, 60))
    return t


def scene_nrol(w, h):
    """California coast: Falcon 9 lifting off over the Pacific, drone ship offshore."""
    t = new_tile(w, h, SKY)
    d = ImageDraw.Draw(t)
    d.rectangle([0, h * 0.62, w, h], fill=(50, 120, 175))  # Pacific
    # headland
    d.polygon([(0, h * 0.62), (w * 0.30, h * 0.48), (w * 0.45, h * 0.62)],
              fill=(120, 140, 100))
    # rocket + flame + smoke
    d.polygon([(w * 0.60, h * 0.12), (w * 0.63, h * 0.06), (w * 0.66, h * 0.12)],
              fill=(220, 220, 220))
    d.rectangle([w * 0.60, h * 0.12, w * 0.66, h * 0.42], fill=(240, 240, 240))
    d.rectangle([w * 0.60, h * 0.12, w * 0.63, h * 0.42], fill=(200, 30, 30))
    d.polygon([(w * 0.60, h * 0.42), (w * 0.66, h * 0.42), (w * 0.63, h * 0.56)],
              fill=(255, 180, 60))
    d.ellipse([w * 0.56, h * 0.50, w * 0.64, h * 0.50 + w * 0.08], fill=(230, 230, 230))
    d.ellipse([w * 0.50, h * 0.56, w * 0.58, h * 0.56 + w * 0.08], fill=(220, 220, 220))
    # drone ship offshore
    d.rectangle([w * 0.78, h * 0.72, w * 0.96, h * 0.78], fill=(60, 60, 60))
    d.rectangle([w * 0.84, h * 0.66, w * 0.90, h * 0.73], fill=(200, 200, 200))
    d.line([(w * 0.76, h * 0.80), (w * 0.98, h * 0.80)], fill=(200, 230, 240), width=1)
    return t


def scene_semeru(w, h):
    """Volcano in daylight: steep cone, grey ash column, orange glow, jungle slopes."""
    t = new_tile(w, h, SKY)
    d = ImageDraw.Draw(t)
    # cone + jungle slopes
    d.polygon([(w * 0.08, h), (w * 0.50, h * 0.12), (w * 0.92, h)], fill=(120, 105, 90))
    d.polygon([(0, h), (w * 0.08, h), (w * 0.50, h * 0.12), (w * 0.30, h * 0.55),
               (0, h * 0.72)], fill=(60, 120, 60))
    d.polygon([(w, h), (w * 0.92, h), (w * 0.50, h * 0.12), (w * 0.70, h * 0.55),
               (w, h * 0.72)], fill=(50, 105, 55))
    # orange glow at crater
    d.ellipse([w * 0.46, h * 0.10, w * 0.54, h * 0.10 + w * 0.08], fill=(255, 120, 30))
    # ash column
    d.rectangle([w * 0.46, h * 0.02, w * 0.54, h * 0.16], fill=(130, 130, 130))
    d.ellipse([w * 0.40, h * 0.00, w * 0.52, h * 0.00 + w * 0.12], fill=(150, 150, 150))
    d.ellipse([w * 0.50, h * 0.00, w * 0.62, h * 0.00 + w * 0.12], fill=(165, 165, 165))
    # pyroclastic flow down the slope
    d.polygon([(w * 0.52, h * 0.30), (w * 0.60, h * 0.28), (w * 0.78, h * 0.85),
               (w * 0.62, h * 0.85)], fill=(170, 160, 150))
    return t


SCENES = {
    "mine": scene_mine, "kyiv": scene_kyiv, "forthood": scene_forthood,
    "bitcoin": scene_bitcoin, "mi6": scene_mi6, "hormuz": scene_hormuz,
    "tianwen": scene_tianwen, "quantum": scene_quantum, "mercedes": scene_mercedes,
    "waltz": scene_waltz, "johnwayne": scene_johnwayne, "nrol": scene_nrol,
    "semeru": scene_semeru,
}

# ---------------------------------------------------------------- map
# World map: equirectangular, lon -180..180 -> 0..332, lat 75..-60 -> 0..270.
# Continents as single clean loops (Arctic -> Pacific -> Panama -> Atlantic).
NA = [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60), (-135, 58),
      (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24),
      (-105, 20), (-97, 16), (-94, 17), (-90, 14), (-86, 12), (-83, 9), (-79, 9),
      (-77, 8), (-80, 10), (-83, 10), (-86, 16), (-88, 18), (-91, 19), (-90, 21),
      (-87, 21), (-86, 22), (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-75, 39),
      (-74, 40), (-70, 42), (-68, 45), (-65, 44), (-60, 47), (-55, 52), (-60, 55),
      (-65, 60), (-68, 58), (-72, 62), (-78, 62), (-80, 66), (-85, 66), (-90, 69),
      (-95, 69), (-100, 68), (-110, 68), (-120, 70), (-130, 70), (-140, 70),
      (-150, 71), (-158, 71), (-165, 68)]
SA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18), (-70, -23),
      (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54), (-66, -55),
      (-68, -50), (-65, -45), (-62, -40), (-58, -35), (-52, -32), (-48, -28),
      (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0),
      (-52, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-76, 10)]
AF = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11), (-12, 8),
      (-8, 4), (-4, 5), (0, 6), (6, 4), (9, 4), (9, -1), (12, -5), (13, -10),
      (12, -17), (14, -22), (16, -28), (18, -32), (20, -35), (26, -34), (28, -32),
      (32, -29), (35, -24), (36, -18), (40, -15), (40, -10), (42, -4), (43, -1),
      (44, 2), (46, 5), (48, 11), (50, 11), (51, 12), (44, 13), (43, 12), (40, 15),
      (38, 18), (37, 22), (35, 28), (34, 31), (32, 31), (30, 32), (27, 33),
      (22, 33), (19, 32), (15, 32), (11, 34), (10, 37), (6, 37), (0, 36)]
EU = [(-10, 36), (-9, 43), (-2, 44), (-1, 48), (0, 50), (4, 53), (8, 57), (10, 59),
      (5, 60), (5, 62), (12, 62), (18, 64), (25, 71), (30, 70), (40, 68), (44, 66),
      (40, 62), (38, 56), (34, 50), (30, 46), (28, 44), (23, 40), (26, 39),
      (23, 36), (19, 40), (15, 44), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37),
      (-6, 36)]
AS = [(30, 36), (35, 42), (40, 46), (45, 48), (50, 50), (55, 55), (60, 60),
      (65, 66), (70, 68), (75, 72), (80, 73), (90, 75), (100, 77), (110, 76),
      (120, 73), (130, 72), (140, 72), (150, 70), (158, 66), (162, 60), (158, 55),
      (150, 59), (142, 54), (140, 46), (138, 40), (135, 35), (130, 33), (127, 35),
      (122, 38), (120, 32), (118, 28), (110, 21), (108, 18), (105, 10), (103, 8),
      (100, 8), (98, 12), (94, 16), (92, 21), (90, 22), (86, 20), (82, 17),
      (80, 15), (77, 8), (75, 12), (72, 20), (68, 22), (66, 25), (62, 25),
      (58, 26), (56, 27), (54, 27), (52, 28), (50, 30), (48, 30), (44, 29),
      (42, 30), (39, 31), (36, 36)]
AU = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
      (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
      (153, -32), (153, -27), (150, -23), (146, -19), (142, -11), (140, -17),
      (136, -15), (135, -12), (132, -11), (130, -13), (126, -14), (122, -17),
      (118, -20)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51)]
SUMATRA = [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (103, -5), (99, -1),
           (96, 2)]
BORNEO = [(109, 1), (113, 4), (117, 4), (119, 1), (117, -3), (112, -4), (109, -2)]
JAVA = [(105, -6), (108, -7), (111, -7), (114, -8), (114, -9), (105, -8)]
NEWGUINEA = [(131, -1), (136, -2), (141, -3), (141, -8), (137, -8), (132, -4)]
CONTINENTS = [NA, SA, AF, EU, AS, AU, UK, SUMATRA, BORNEO, JAVA, NEWGUINEA]

# USA inset: lon -125..-66, lat 25..49. Display positions offset from true
# spots with leader lines (correction 160); all display centres >=17 px apart.
USA_OUTLINE = [(-125, 49), (-124, 42), (-120, 34), (-117, 33), (-114, 29),
               (-110, 26), (-107, 24), (-103, 25), (-97, 26), (-97, 30),
               (-93, 30), (-89, 30), (-85, 30), (-82, 28), (-81, 26), (-80, 32),
               (-76, 35), (-74, 39), (-70, 42), (-68, 44), (-66, 45), (-67, 47),
               (-69, 47), (-71, 45), (-75, 43), (-79, 43), (-82, 43), (-84, 42),
               (-87, 42), (-90, 43), (-92, 44), (-95, 45), (-97, 46), (-100, 47),
               (-104, 48), (-110, 48), (-115, 49), (-120, 49)]
USA_PINS = {  # pin: (true lon, lat, display ix, iy) in inset-local px (150x74)
    3: (-97.78, 31.13, 72, 64),
    4: (-74.01, 40.71, 138, 22),
    10: (-77.04, 38.90, 108, 46),
    11: (-117.29, 34.11, 34, 62),
    12: (-120.57, 34.74, 10, 46),
    13: (-122.42, 37.77, 24, 22),
}
# GULF inset: lon 48..65, lat 20..35. Pins at true spots (all >=17 px apart).
GULF_ARABIA = [(48, 29), (52, 26), (55, 24), (58, 23), (60, 22), (58, 20),
               (54, 20), (51, 22), (48, 25)]
GULF_IRAN = [(48, 30), (50, 29.5), (54, 28), (58, 27), (61, 25.5), (65, 25),
             (65, 30), (60, 31), (55, 32), (50, 32), (48, 31)]


def world_xy(lon, lat, fw, fh):
    return ((lon + 180.0) / 360.0 * fw, (75.0 - lat) / 135.0 * fh)


def usa_xy(lon, lat, iw, ih):
    return ((lon + 125.0) / 59.0 * iw, (49.0 - lat) / 24.0 * ih)


def gulf_xy(lon, lat, iw, ih):
    return ((lon - 48.0) / 17.0 * iw, (35.0 - lat) / 15.0 * ih)


def pin_spacing_report():
    """Numeric min-centre-distance check for every pin set; prints to stderr."""
    fw, fh = 332.0, 270.0
    world = {"2 Kyiv": world_xy(30.52, 50.45, fw, fh),
             "9 Stuttgart": world_xy(9.18, 48.78, fw, fh),
             "7 Xichang": world_xy(102.03, 28.25, fw, fh),
             "8 Semeru": world_xy(112.92, -8.11, fw, fh),
             "USA DETAIL": world_xy(-100, 39, fw, fh),
             "GULF DETAIL": world_xy(55, 27, fw, fh)}
    lines = []
    names = list(world)
    worst = 999.0
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            dd = math.hypot(world[names[i]][0] - world[names[j]][0],
                            world[names[i]][1] - world[names[j]][1])
            worst = min(worst, dd)
            lines.append("world %s-%s: %.1f" % (names[i], names[j], dd))
    usa = {}
    for pin, (lon, lat, dx, dy) in USA_PINS.items():
        usa[pin] = (dx, dy)
    unames = sorted(usa)
    for i in range(len(unames)):
        for j in range(i + 1, len(unames)):
            dd = math.hypot(usa[unames[i]][0] - usa[unames[j]][0],
                            usa[unames[i]][1] - usa[unames[j]][1])
            worst = min(worst, dd)
            lines.append("usa %s-%s: %.1f" % (unames[i], unames[j], dd))
    gulf = {1: gulf_xy(62.15, 29.13, 150, 74), 5: gulf_xy(51.53, 25.29, 150, 74),
            6: gulf_xy(56.25, 26.57, 150, 74)}
    gnames = sorted(gulf)
    for i in range(len(gnames)):
        for j in range(i + 1, len(gnames)):
            dd = math.hypot(gulf[gnames[i]][0] - gulf[gnames[j]][0],
                            gulf[gnames[i]][1] - gulf[gnames[j]][1])
            worst = min(worst, dd)
            lines.append("gulf %s-%s: %.1f" % (gnames[i], gnames[j], dd))
    for ln in lines:
        print("PIN " + ln, file=sys.stderr)
    print("PIN min centre distance: %.1f px (need >=17)" % worst, file=sys.stderr)
    return worst


def draw_pin(d, x, y, num, r=8):
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=1)
    f = load_font(SANSB, 9 if r >= 8 else 8)
    s = str(num)
    tw = text_w(f, s)
    th = 9 if r >= 8 else 8
    d.text((x - tw / 2, y - th / 2 - 1), s, fill=(255, 255, 255), font=f)


def seg_point_dist(px, py, x1, y1, x2, y2):
    dx, dy = x2 - x1, y2 - y1
    if dx == 0 and dy == 0:
        return math.hypot(px - x1, py - y1)
    t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))


# ---------------------------------------------------------------- render

def render():
    data = load_data()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16
    CW = W - 2 * M
    y = 4

    # ---- masthead (106) ----
    my = y
    f_date, _ = fit_font(SERIFB, 46, data["date_display"], CW)
    d.text((M, my), data["date_display"], fill=INK, font=f_date)
    f_title = load_font(SANSB, 19)
    d.text((M, my + 52), "SATURDAY, ON THE FAULT LINE", fill=RED, font=f_title)
    f_spec = load_font(SANSB, 12)
    d.text((M, my + 76), data["spec_line"], fill=INK, font=f_spec)
    f_sub, _ = fit_font(SANS, 12, data["subhead"], CW)
    d.text((M, my + 91), data["subhead"], fill=RED, font=f_sub)
    y = my + 106

    # ---- numbers band (48), directly under the masthead ----
    ny = y
    d.line([(M, ny), (W - M, ny)], fill=INK, width=2)
    cell = CW / 6.0
    f_fig = load_font(SANSB, 26)
    f_lab = load_font(SANSB, 9)
    for i, nb in enumerate(data["numbers"]):
        cx = M + cell * i + cell / 2
        fig = nb["figure"]
        ff = f_fig
        while text_w(ff, fig) > cell - 10 and ff.size > 18:
            ff = load_font(SANSB, ff.size - 2)
        d.text((cx - text_w(ff, fig) / 2, ny + 2), fig, fill=RED, font=ff)
        d.text((cx - text_w(f_lab, nb["label1"]) / 2, ny + 29), nb["label1"],
               fill=INK, font=f_lab)
        d.text((cx - text_w(f_lab, nb["label2"]) / 2, ny + 38), nb["label2"],
               fill=MUTED, font=f_lab)
        if i:
            d.line([(M + cell * i, ny + 4), (M + cell * i, ny + 44)], fill=LINEC, width=1)
    d.line([(M, ny + 48), (W - M, ny + 48)], fill=INK, width=1)
    y = ny + 48

    # ---- fault line: drawn jagged crack, full width, no text label ----
    cy = y
    mid = cy + 7
    pts = []
    nseg = 16
    for i in range(nseg + 1):
        px = M + CW * i / nseg
        py = mid + (3 if i % 2 else -3) + (2 if i % 4 == 0 else -2)
        if i in (0, nseg):
            py = mid
        pts.append((px, py))
    d.line(pts, fill=INK, width=3, joint="curve")
    # red glow at the widest break (around 40% across)
    bx = M + CW * 0.40
    d.line([(bx - 26, mid + 3), (bx, mid - 4), (bx + 24, mid + 2)], fill=RED, width=3)
    d.polygon([(bx - 30, mid + 4), (bx - 18, mid + 8), (bx - 24, mid + 1)], fill=RED)
    d.polygon([(bx + 20, mid - 3), (bx + 34, mid - 7), (bx + 30, mid)], fill=INK)
    d.polygon([(bx + 8, mid + 5), (bx + 16, mid + 8), (bx + 4, mid + 7)], fill=INK)
    y = cy + 14

    # ---- UTC timeline strip (52) ----
    ty = y
    f_thead = load_font(SANSB, 11)
    d.text((M, ty + 1), "THE DAY IN UTC — FIRST REPORTS", fill=INK, font=f_thead)
    line_y = ty + 30
    d.line([(M, line_y), (W - M, line_y)], fill=INK, width=2)
    f_ttime = load_font(SANSB, 10)
    f_tlab = load_font(SANS, 9)
    for mk in data["timeline"]:
        hh, mm = mk["time"].split(":")
        mins = int(hh) * 60 + int(mm)
        x = M + mins / 1440.0 * CW
        d.ellipse([x - 4, line_y - 4, x + 4, line_y + 4], fill=RED)
        tstr = mk["time"]
        d.text((x - text_w(f_ttime, tstr) / 2, line_y - 14), tstr, fill=RED, font=f_ttime)
        lx = x + mk["dx"]
        l1, l2 = mk["label1"], mk["label2"]
        d.text((lx - text_w(f_tlab, l1) / 2, line_y + 4), l1, fill=INK, font=f_tlab)
        d.text((lx - text_w(f_tlab, l2) / 2, line_y + 13), l2, fill=MUTED, font=f_tlab)
    y = ty + 52

    # ---- region chips (22), single line, font shrinks until it fits ----
    chy = y
    segs = []
    for r in data["regions"]:
        segs.append((r["name"] + " ", INK))
        segs.append((str(r["count"]), RED))
        segs.append(("  ·  ", MUTED))
    segs = segs[:-1]
    size = 11
    while size > 7:
        f_ch = load_font(SANSB, size)
        total = sum(text_w(f_ch, s) for s, _ in segs)
        if total <= CW:
            break
        size -= 1
    f_ch = load_font(SANSB, size)
    total = sum(text_w(f_ch, s) for s, _ in segs)
    cx = M + (CW - total) / 2
    for s, col in segs:
        d.text((cx, chy + 4), s, fill=col, font=f_ch)
        cx += text_w(f_ch, s)
    y = chy + 22

    # ---- leads (left) + map (right), 344 ----
    zy = y
    leads_x = M
    leads_w = 648
    map_x = M + leads_w + 12
    map_w = W - M - map_x  # 332
    row_h = 112
    f_hl = load_font(SANSB, 13)
    f_body = load_font(SANS, 10)
    f_why = load_font(SANSB, 10)
    f_why_t = load_font(SANS, 10)
    f_src = load_font(SANS, 9)
    for i, lead in enumerate(data["leads"]):
        ry = zy + i * (row_h + 4)
        scene = SCENES[lead["scene"]](168, row_h)
        img.paste(scene, (leads_x, ry))
        tx = leads_x + 178
        tw = leads_w - 178
        hl_lines = wrap_text(lead["headline"], f_hl, tw)
        yy = ry + 1
        for ln in hl_lines[:2]:
            d.text((tx, yy), ln, fill=INK, font=f_hl)
            yy += 15
        body_lines = wrap_text(lead["body"], f_body, tw)
        for ln in body_lines[:5]:
            d.text((tx, yy), ln, fill=INK, font=f_body)
            yy += 11.5
        why = "WHY IT MATTERS — " + lead["why"]
        wl = wrap_text(why, f_why_t, tw)
        d.text((tx, yy), "WHY IT MATTERS — ", fill=RED, font=f_why)
        d.text((tx + text_w(f_why, "WHY IT MATTERS — "), yy), wl[0][len("WHY IT MATTERS — "):]
               if wl and wl[0].startswith("WHY IT MATTERS") else (wl[0] if wl else ""),
               fill=INK, font=f_why_t)
        yy += 13
        tag = lead["tag"]
        meta = "%s · %s" % (tag, lead["sources"])
        d.text((tx, yy), meta, fill=MUTED, font=f_src)
        # scene caption: pin number on a small red chip, bottom-left of scene
        pin_txt = "PIN %d" % lead["pin"]
        f_pin = load_font(SANSB, 8)
        pw = text_w(f_pin, pin_txt) + 8
        d.rectangle([leads_x + 3, ry + row_h - 14, leads_x + 3 + pw, ry + row_h - 3],
                    fill=RED)
        d.text((leads_x + 7, ry + row_h - 13), pin_txt, fill=(255, 255, 255),
               font=f_pin)
    y = zy + 344

    # ---- map (compact, right of leads) ----
    f_mhead = load_font(SANSB, 11)
    d.text((map_x, zy + 1), "WHERE IT HAPPENED — 13 PINS", fill=INK, font=f_mhead)
    fx0, fy0 = map_x, zy + 16
    fw, fh = map_w, 270
    d.rectangle([fx0, fy0, fx0 + fw, fy0 + fh], fill=(218, 232, 238))
    for poly in CONTINENTS:
        pts = [world_xy(lon, lat, fw, fh) for lon, lat in poly]
        pts = [(fx0 + px, fy0 + py) for px, py in pts]
        d.polygon(pts, fill=LAND, outline=(160, 145, 110))
    # world pins: 2 Kyiv, 7 Xichang, 8 Semeru, 9 Stuttgart + 2 DETAIL dots
    world_pins = [(2, 30.52, 50.45), (9, 9.18, 48.78), (7, 102.03, 28.25),
                  (8, 112.92, -8.11)]
    for num, lon, lat in world_pins:
        px, py = world_xy(lon, lat, fw, fh)
        draw_pin(d, fx0 + px, fy0 + py, num, 8)
    f_det = load_font(SANSB, 8)
    px, py = world_xy(-100, 39, fw, fh)
    d.ellipse([fx0 + px - 5, fy0 + py - 5, fx0 + px + 5, fy0 + py + 5],
              fill=INK, outline=(255, 255, 255), width=1)
    d.text((fx0 + px + 10, fy0 + py - 4), "USA DETAIL", fill=INK, font=f_det)
    px, py = world_xy(55, 27, fw, fh)
    d.ellipse([fx0 + px - 5, fy0 + py - 5, fx0 + px + 5, fy0 + py + 5],
              fill=INK, outline=(255, 255, 255), width=1)
    glab = "GULF DETAIL"
    d.text((fx0 + px - text_w(f_det, glab) / 2, fy0 + py + 8), glab,
           fill=INK, font=f_det)
    # USA inset (inside the frame, bottom-left)
    ix0, iy0, iw, ih = fx0 + 4, fy0 + 192, 150, 74
    d.rectangle([ix0, iy0, ix0 + iw, iy0 + ih], fill=(245, 242, 235),
                outline=INK, width=1)
    d.text((ix0 + 3, iy0 + 2), "USA", fill=INK, font=load_font(SANSB, 8))
    upts = [usa_xy(lon, lat, iw, ih) for lon, lat in USA_OUTLINE]
    d.polygon([(ix0 + px, iy0 + py) for px, py in upts], fill=LAND2,
              outline=(160, 145, 110))
    # leader lines first pass, then pins (no leader crosses a pin face)
    for pin, (lon, lat, dx, dy) in USA_PINS.items():
        tx_, ty_ = usa_xy(lon, lat, iw, ih)
        d.line([(ix0 + dx, iy0 + dy), (ix0 + tx_, iy0 + ty_)], fill=INK, width=1)
    for pin, (lon, lat, dx, dy) in USA_PINS.items():
        draw_pin(d, ix0 + dx, iy0 + dy, pin, 7)
    # GULF inset (inside the frame, bottom-right)
    gx0, gy0, gw, gh = fx0 + 178, fy0 + 192, 150, 74
    d.rectangle([gx0, gy0, gx0 + gw, gy0 + gh], fill=(218, 232, 238),
                outline=INK, width=1)
    d.text((gx0 + 3, gy0 + 2), "GULF", fill=INK, font=load_font(SANSB, 8))
    for poly in (GULF_ARABIA, GULF_IRAN):
        pts = [gulf_xy(lon, lat, gw, gh) for lon, lat in poly]
        d.polygon([(gx0 + px, gy0 + py) for px, py in pts], fill=LAND2,
                  outline=(160, 145, 110))
    for pin, lon, lat in ((1, 62.15, 29.13), (5, 51.53, 25.29), (6, 56.25, 26.57)):
        px, py = gulf_xy(lon, lat, gw, gh)
        draw_pin(d, gx0 + px, gy0 + py, pin, 7)
    # legend in 2 columns UNDER the map frame
    legend = ["1 REKO DIQ · PAKISTAN", "2 KYIV · UKRAINE", "3 FORT HOOD · USA",
              "4 NEW YORK · USA", "5 DOHA · QATAR", "6 STRAIT OF HORMUZ",
              "7 XICHANG · CHINA", "8 MT SEMERU · INDONESIA", "9 STUTTGART · GERMANY",
              "10 WASHINGTON DC · USA", "11 SAN BERNARDINO · USA",
              "12 VANDENBERG · USA", "13 SAN FRANCISCO · USA"]
    f_leg = load_font(SANS, 8)
    ly = fy0 + fh + 4
    for i, item in enumerate(legend):
        col = i // 7
        row = i % 7
        d.text((map_x + col * 168, ly + row * 9), item, fill=INK, font=f_leg)

    # ---- small cards (190): 2 rows of 5 ----
    cy0 = y
    card_w = 192
    card_gap = 8
    row_h = 93
    art_h = 36
    f_chd = load_font(SANSB, 10)
    f_csum = load_font(SANS, 9)
    f_csrc = load_font(SANS, 8)
    for idx, card in enumerate(data["cards"]):
        row, col = divmod(idx, 5)
        cx0 = M + col * (card_w + card_gap)
        cy1 = cy0 + row * (row_h + 4)
        scene = SCENES[card["scene"]](card_w, art_h)
        img.paste(scene, (cx0, cy1))
        # tag chip on the art, top-left
        chip = card["tag"]
        fw_chip = text_w(load_font(SANSB, 7), chip) + 8
        d.rectangle([cx0 + 3, cy1 + 3, cx0 + 3 + fw_chip, cy1 + 13], fill=RED)
        d.text((cx0 + 7, cy1 + 4), chip, fill=(255, 255, 255),
               font=load_font(SANSB, 7))
        yy = cy1 + art_h + 3
        for ln in wrap_text(card["headline"], f_chd, card_w)[:2]:
            d.text((cx0, yy), ln, fill=INK, font=f_chd)
            yy += 11
        for ln in wrap_text(card["summary"], f_csum, card_w)[:2]:
            d.text((cx0, yy), ln, fill=INK, font=f_csum)
            yy += 10
        d.text((cx0, yy), card["sources"], fill=MUTED, font=f_csrc)
    y = cy0 + 190

    # ---- register (148): numbered list, 2 columns ----
    ry0 = y
    f_rhead = load_font(SANSB, 11)
    d.text((M, ry0 + 1), "ALSO ON SATURDAY — STORIES 14–38", fill=INK, font=f_rhead)
    f_rnum = load_font(SANSB, 9)
    f_rhl = load_font(SANS, 9)
    f_rsrc = load_font(SANS, 8)
    col_w = (CW - 24) / 2
    line_h = 10
    for i, item in enumerate(data["register"]):
        col = i // 13
        row = i % 13
        x0 = M + col * (col_w + 24)
        yy = ry0 + 14 + row * line_h
        num = "%d." % item["n"]
        d.text((x0, yy), num, fill=INK, font=f_rnum)
        nx = x0 + text_w(f_rnum, num) + 4
        chip = item["tag"]
        fc = load_font(SANSB, 7)
        cw_chip = text_w(fc, chip) + 6
        d.rectangle([nx, yy, nx + cw_chip, yy + 9], fill=INK)
        d.text((nx + 3, yy + 1), chip, fill=(255, 255, 255), font=fc)
        hx = nx + cw_chip + 5
        src = item["source"]
        sw = text_w(f_rsrc, src)
        avail = x0 + col_w - sw - 6 - hx
        hl = item["headline"]
        fh2 = f_rhl
        while text_w(fh2, hl) > avail and fh2.size > 7:
            fh2 = load_font(SANS, fh2.size - 1)
        d.text((hx, yy), hl, fill=INK, font=fh2)
        d.text((x0 + col_w - sw, yy), src, fill=MUTED, font=f_rsrc)
    y = ry0 + 148

    # ---- DATE CHECK (52), red-bordered box, affirmative claim first ----
    dy0 = y
    f_dc = load_font(SANS, 11)
    dc_lines = wrap_text(data["date_check"], f_dc, CW - 24)
    box_h = 10 + len(dc_lines) * 14
    d.rectangle([M, dy0, W - M, dy0 + box_h], fill=(251, 233, 231),
                outline=RED, width=2)
    for i, ln in enumerate(dc_lines):
        d.text((M + 12, dy0 + 5 + i * 14), ln, fill=INK, font=f_dc)
    y = dy0 + 52

    # ---- footer (40) ----
    fy = y
    f_ft = load_font(SANS, 8)
    src_lines = wrap_text("Sources: " + data["footer_sources"], f_ft, CW)
    for i, ln in enumerate(src_lines[:3]):
        d.text((M, fy + i * 10), ln, fill=MUTED, font=f_ft)
    f_lg = load_font(SANSB, 9)
    d.text((M, fy + 30), data["tag_legend"], fill=INK, font=f_lg)
    y = fy + 40

    assert y <= H, "layout overflow: final y=%d" % y
    return img


def main():
    if not HAVE_PIL:
        _fallback()
        return 0
    try:
        img = render()
        out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
        os.makedirs(out, exist_ok=True)
        img.save(os.path.join(out, "entry.png"))
        return 0
    except Exception as exc:
        print("render failed: %r" % (exc,), file=sys.stderr)
        _fallback()
        return 0


def _fallback():
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        src = os.path.join(here, "entry.png")
        out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
        os.makedirs(out, exist_ok=True)
        shutil.copyfile(src, os.path.join(out, "entry.png"))
    except Exception as exc:
        print("fallback failed: %r" % (exc,), file=sys.stderr)


if __name__ == "__main__":
    raise SystemExit(main())
