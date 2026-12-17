#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Mirrors the real dark UI: golden dashed automation tags with a punched
hole and barcode, KPI cards and a priority ranking.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
GOLD = (245, 197, 66)
AMBER = (245, 158, 11)
CREAM = (255, 247, 224)
SOFT = (232, 207, 150)

TAGS = [("#1 Shipping label printing", "10.8", "score 77.8"),
        ("#2 Freight invoice checking", "6.0", "score 54.5"),
        ("#3 Delivery status emails", "5.1", "score 52.2"),
        ("#4 Route spreadsheet updates", "4.38", "score 44.5")]
CARDS = [("TASKS", "6"), ("SAVEABLE H/WEEK", "31.34"),
         ("SAVEABLE H/MONTH", "135.81"), ("COVERAGE", "76.4%")]


def font(size, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


def tag(d, x, y, w, h, name, big, sub, t):
    d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(245, 197, 66, 34),
                        outline=GOLD + (200,), width=2)
    # dashed inner edge
    for i in range(x + 8, x + w - 8, 18):
        d.line([(i, y + 8), (min(i + 9, x + w - 8), y + 8)], fill=GOLD + (150,), width=2)
        d.line([(i, y + h - 8), (min(i + 9, x + w - 8), y + h - 8)], fill=GOLD + (150,), width=2)
    d.ellipse([x + 16, y + 18, x + 38, y + 40], fill=(23, 17, 6), outline=GOLD, width=3)
    d.text((x + 52, y + 16), name, font=font(19, True), fill=CREAM)
    d.text((x + 52, y + 48), big, font=font(40, True), fill=GOLD)
    d.text((x + 52 + int(d.textlength(big, font=font(40, True))) + 10, y + 72),
           "h/week saveable", font=font(17), fill=SOFT)
    d.text((x + 52, y + 100), sub, font=font(17, True), fill=SOFT)
    # barcode, grows with t
    bx = x + 52
    widths = [3, 1, 5, 2, 1, 4, 2, 6, 1, 3, 2, 1, 5, 2, 3, 1, 4, 2]
    n = max(2, int(len(widths) * (0.35 + 0.65 * t)))
    for wd in widths[:n]:
        d.rectangle([bx, y + h - 42, bx + wd * 2, y + h - 18], fill=CREAM + (170,))
        bx += wd * 2 + 5


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (23, 17, 6))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(23 + int(14 * y / H), 17 + int(9 * y / H), 6))
    d.ellipse([-200, -240, 430, 300], fill=GOLD + (52,))
    d.ellipse([840, 430, 1380, 920], fill=AMBER + (42,))
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 244, 214, 18),
                        outline=GOLD + (90,))
    d.text((72, 50), "ARA 1218 · Logistics Assistant", font=font(26, True), fill=CREAM)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28,
                            fill=GOLD if i == 0 else (255, 244, 214, 20))
        d.text((x + 16, 52), lab, font=font(20, True),
               fill=(42, 28, 2) if i == 0 else SOFT)
    d.text((52, 116), "Automation tags · priority ranking", font=font(30, True), fill=CREAM)
    for i, (name, big, sub) in enumerate(TAGS):
        x = 48 + (i % 2) * 352
        y = 176 + (i // 2) * 218
        tag(d, x, y, 336, 198, name, big, sub, t)
    for i, (lab, val) in enumerate(CARDS):
        y = 176 + i * 112
        d.rounded_rectangle([768, y, 1152, y + 96], 26, fill=(255, 244, 214, 16),
                            outline=GOLD + (80,))
        d.text((796, y + 14), lab, font=font(17, True), fill=GOLD)
        d.text((796, y + 40), val, font=font(36, True), fill=CREAM)
    # ranking bar under KPIs
    d.rounded_rectangle([768, 640, 1152, 656], 8, fill=(255, 255, 255, 30))
    d.rounded_rectangle([768, 640, 768 + int(384 * (0.3 + 0.7 * t)), 656], 8, fill=GOLD)
    d.text((768, 664), "top priority: Shipping label printing", font=font(17), fill=SOFT)
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
