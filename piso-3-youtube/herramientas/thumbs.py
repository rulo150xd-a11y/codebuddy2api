#!/usr/bin/env python3
"""Miniaturas aprobadas: «NUNCA VOLVIERON» (océano) y «¿TU CIUDAD?» (¿Qué pasaría si…?)."""
import json, math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ANTON = ImageFont.truetype(os.path.join(D, "Anton-Regular.ttf"), 10)
land = json.load(open(os.path.join(D, "land50.geojson")))
def rings():
    for f in land["features"]:
        g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            for r in poly: yield r
W, H = 1280, 720

def outlined_text(img, xy, text, size, fill, stroke=8):
    d = ImageDraw.Draw(img); f = ANTON.font_variant(size=size)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.text((xy[0] + 6, xy[1] + 8), text, font=f, fill=(0, 0, 0, 180), stroke_width=stroke, stroke_fill=(0, 0, 0, 180))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d.text(xy, text, font=f, fill=fill, stroke_width=stroke, stroke_fill="#000000")

def waves(d, base, line):
    for y in range(0, H, 2):
        k = y / H; d.line([(0, y), (W, y)], fill=tuple(int(base[i] * (1.0 - 0.35 * k)) for i in range(3)))
    for y in range(40, H, 46):
        pts = [(x, y + 6 * math.sin(x / 55 + y)) for x in range(0, W + 20, 20)]
        d.line(pts, fill=line, width=2)

# ---------- 1. NUNCA VOLVIERON ----------
img = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(img)
waves(d, (10, 26, 47), (16, 40, 66))
lon0, lon1, lat0, lat1 = -100, -58, 10, 37
P = lambda lo, la: ((lo - lon0) / (lon1 - lon0) * W, (lat1 - la) / (lat1 - lat0) * H)
mp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dm = ImageDraw.Draw(mp)
for r in rings():
    if any(lon0 - 5 < x < lon1 + 5 and lat0 - 5 < y < lat1 + 5 for x, y in r):
        dm.polygon([P(x, y) for x, y in r], fill=(45, 226, 230, 38), outline=(45, 226, 230, 110))
img.alpha_composite(mp)
tri = [P(-80.19, 25.77), P(-64.78, 32.30), P(-66.10, 18.47)]
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(glow)
dg.polygon(tri, outline=(255, 43, 43, 255), width=26); img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(18)))
fill = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(fill).polygon(tri, fill=(255, 43, 43, 70)); img.alpha_composite(fill)
d = ImageDraw.Draw(img); d.polygon(tri, outline=(255, 70, 70, 255), width=9)
for x, y in tri: d.ellipse([x - 11, y - 11, x + 11, y + 11], fill="#ffffff")
# avión (silueta de torpedero) cayendo dentro del triángulo
cx, cy = (sum(p[0] for p in tri) / 3 + 10, sum(p[1] for p in tri) / 3 + 5)
pl = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); dp = ImageDraw.Draw(pl)
dp.polygon([(70, 200), (330, 186), (360, 200), (330, 214), (70, 206)], fill="#ffffff")           # fuselaje
dp.polygon([(170, 196), (230, 60), (262, 60), (250, 196)], fill="#ffffff")                        # ala superior
dp.polygon([(170, 206), (230, 340), (262, 340), (250, 206)], fill="#ffffff")                      # ala inferior
dp.polygon([(70, 198), (40, 140), (62, 140), (100, 196)], fill="#ffffff")                         # cola
dp.polygon([(70, 208), (40, 262), (62, 262), (100, 210)], fill="#ffffff")
dp.ellipse([336, 184, 368, 216], fill="#d9d9d9")
pl = pl.rotate(-32, resample=Image.BICUBIC, expand=False).resize((260, 260), Image.LANCZOS)
trail = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(trail).line([(cx - 190, cy - 140), (cx - 20, cy - 15)], fill=(255, 255, 255, 120), width=10)
img.alpha_composite(trail.filter(ImageFilter.GaussianBlur(5)))
img.alpha_composite(pl, (int(cx - 130), int(cy - 130)))
outlined_text(img, (48, 40), "NUNCA", 170, "#ffffff")
outlined_text(img, (48, 230), "VOLVIERON", 150, "#ffffff")
img.convert("RGB").save(os.path.join(OUT, "miniatura_oceano_nunca_volvieron.jpg"), quality=90)

# ---------- 2. ¿TU CIUDAD? ----------
img = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(img)
waves(d, (14, 79, 122), (22, 98, 146))
S = 5.6; ox, oy = 560, 52; lonA, latA = -120, 50
P = lambda lo, la: (ox + (lo - lonA) * S, oy + (latA - la) * S)
keep = lambda r: any(-125 < x < 12 and -58 < y < 52 for x, y in r)
mp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dm = ImageDraw.Draw(mp)
red = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(red)
for r in rings():
    if not keep(r): continue
    pts = [P(x, y) for x, y in r if -125 < x < 15]
    if len(pts) < 3: continue
    dm.polygon(pts, fill=(233, 201, 139, 255))
    dr.line(pts + [pts[0]], fill=(255, 59, 48, 200), width=9, joint="curve")
img.alpha_composite(red.filter(ImageFilter.GaussianBlur(3))); img.alpha_composite(mp)
img.alpha_composite(red.filter(ImageFilter.GaussianBlur(1)).point(lambda v: v) if False else Image.new("RGBA", (W, H), (0, 0, 0, 0)))
d = ImageDraw.Draw(img)
# alfiler sobre el Río de la Plata
px, py = P(-58.4, -34.6)
pin = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dpn = ImageDraw.Draw(pin)
dpn.ellipse([px - 40 + 6, py - 118 + 8, px + 40 + 6, py - 38 + 8], fill=(0, 0, 0, 120)); img.alpha_composite(pin.filter(ImageFilter.GaussianBlur(6)))
d.polygon([(px - 30, py - 70), (px + 30, py - 70), (px, py)], fill="#ffffff")
d.ellipse([px - 40, py - 118, px + 40, py - 38], fill="#ffffff"); d.ellipse([px - 16, py - 94, px + 16, py - 62], fill="#ff3b30")
# Hipo con flotador junto al alfiler
hx, hy = px + 95, py - 10
d.ellipse([hx - 44, hy + 12, hx + 44, hy + 44], fill="#ff3b30", outline="#ffffff", width=5)
d.ellipse([hx - 30, hy - 40, hx + 30, hy + 20], fill="#ff7a1a", outline="#7a3200", width=3)
d.ellipse([hx - 15, hy - 25, hx + 15, hy + 5], fill="#22a7ff", outline="#0b2a4a", width=3); d.ellipse([hx - 5, hy - 18, hx + 3, hy - 10], fill="#ffffff")
d.line([(hx, hy - 40), (hx + 6, hy - 62)], fill="#333333", width=3); d.ellipse([hx + 1, hy - 70, hx + 13, hy - 58], fill="#ffd23f")
outlined_text(img, (44, 70), "¿TU", 190, "#ffffff")
outlined_text(img, (44, 300), "CIUDAD?", 170, "#ffffff")
img.convert("RGB").save(os.path.join(OUT, "miniatura_qps_tu_ciudad.jpg"), quality=90)
for n in os.listdir(OUT):
    Image.open(os.path.join(OUT, n)).resize((160, 90), Image.LANCZOS).save(os.path.join(OUT, "_movil_" + n.replace(".jpg", ".png")))
print("ok")
