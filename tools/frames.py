import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FPS = 30
FONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"

GOLD = (255, 200, 60)
GOLD2 = (255, 150, 30)
WHITE = (255, 255, 255)
MUTED = (150, 165, 200)

_fc = {}


def font(size, weight=800):
    key = (int(size), weight)
    if key not in _fc:
        f = ImageFont.truetype(FONT, int(size))
        f.set_variation_by_axes([weight])
        _fc[key] = f
    return _fc[key]


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_out_back(x):
    x = clamp(x)
    c1 = 1.9
    c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def fmt_eur(v):
    if v < 100:
        s = f"{v:,.2f}".replace(",", " ").replace(".", ",")
    else:
        s = f"{int(round(v)):,}".replace(",", " ")
    return s + " €"


# ---------- backgrounds ----------
def make_bg(top, bottom, glow=None):
    y = np.linspace(0, 1, H)[:, None, None]
    top = np.array(top, dtype=np.float32)[None, None, :]
    bottom = np.array(bottom, dtype=np.float32)[None, None, :]
    arr = top * (1 - y) + bottom * y
    arr = np.repeat(arr, W, axis=1)
    if glow:
        cx, cy, r, col, k = glow
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
        g = np.clip(1 - d, 0, 1) ** 2 * k
        arr = arr + g[:, :, None] * np.array(col, dtype=np.float32)[None, None, :]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")


BG_NAVY = make_bg((14, 18, 44), (6, 8, 22))
BG_BLACK = make_bg((6, 6, 10), (2, 2, 4))
BG_GLOW = make_bg((12, 12, 20), (3, 3, 6), glow=(540, 760, 900, (255, 160, 30), 0.55))


# ---------- text ----------
def text(im, s, cx, cy, size, fill=WHITE, alpha=1.0, weight=800, scale=1.0,
         stroke=0, stroke_fill=(0, 0, 0), max_w=None, anchor="mm"):
    if alpha <= 0.003 or scale <= 0.02:
        return
    size = max(4, size * scale)
    f = font(size, weight)
    if max_w:
        w = f.getlength(s)
        if w > max_w:
            size = size * max_w / w
            f = font(size, weight)
    l, t, r, b = f.getbbox(s, stroke_width=stroke, anchor="ls")
    pad = 8
    tw, th = int(r - l + 2 * pad), int(b - t + 2 * pad)
    layer = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.text((pad - l, pad - t), s, font=f, fill=fill + (255,), anchor="ls",
           stroke_width=stroke, stroke_fill=stroke_fill + (255,))
    if alpha < 1:
        a = layer.getchannel("A").point(lambda v: int(v * alpha))
        layer.putalpha(a)
    # centre on cx, cy (visual centre of bbox)
    x = int(cx - tw / 2)
    y = int(cy - th / 2)
    im.alpha_composite(layer, (x, y)) if (x >= 0 and y >= 0 and x + tw <= W and y + th <= H) else _paste_clip(im, layer, x, y)


def _paste_clip(im, layer, x, y):
    tmp = Image.new("RGBA", im.size, (0, 0, 0, 0))
    tmp.paste(layer, (x, y))
    im.alpha_composite(tmp)


def glow_text(im, s, cx, cy, size, color, radius=28, strength=0.9, **kw):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    text(layer, s, cx, cy, size, fill=color, **kw)
    g = layer.filter(ImageFilter.GaussianBlur(radius))
    a = g.getchannel("A").point(lambda v: min(255, int(v * strength * 2)))
    g.putalpha(a)
    im.alpha_composite(g)
    im.alpha_composite(layer)


def rich_line(im, segs, cy, size, alpha=1.0):
    """segs: list of (text, color). centred as one line."""
    f = font(size, 800)
    widths = [f.getlength(s) for s, _ in segs]
    total = sum(widths)
    scale = 1.0
    if total > 960:
        scale = 960 / total
        f = font(size * scale, 800)
        widths = [f.getlength(s) for s, _ in segs]
        total = sum(widths)
    x = (W - total) / 2
    for (s, col), w in zip(segs, widths):
        text(im, s, x + w / 2, cy, size * scale, fill=col, alpha=alpha, stroke=7, anchor="mm")
        x += w


def parse_caption(s):
    out, gold, cur = [], False, ""
    for ch in s:
        if ch == "*":
            if cur:
                out.append((cur, GOLD if gold else WHITE))
            cur = ""
            gold = not gold
        else:
            cur += ch
    if cur:
        out.append((cur, GOLD if gold else WHITE))
    return out


def caption(im, lines, t_in, t, y=1570):
    a = ease_out((t - t_in) / 0.18)
    off = (1 - a) * 24
    for i, ln in enumerate(lines):
        rich_line(im, parse_caption(ln), y + i * 92 + off, 74, alpha=a)


# ---------- graph ----------
GX0, GX1, GY0, GY1 = 90, 990, 930, 1420
VMAX = 0.01 * 2 ** 29


def f_val(d):
    return 0.01 * 2 ** (d - 1)


def gx(d):
    return GX0 + (d - 1) / 29 * (GX1 - GX0)


def gy(v):
    return GY1 - v / VMAX * (GY1 - GY0)


def draw_graph(im, d_now, alpha=1.0, color=GOLD):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    # frame / axis
    dr.line([(GX0, GY1), (GX1, GY1)], fill=(120, 135, 175, 200), width=4)
    dr.line([(GX0, GY0 - 30), (GX0, GY1)], fill=(120, 135, 175, 120), width=3)
    for dd in (1, 10, 20, 30):
        x = gx(dd)
        dr.line([(x, GY1), (x, GY1 + 14)], fill=(120, 135, 175, 220), width=4)
    for dd in (1, 10, 20, 30):
        pass
    pts = []
    n = max(2, int((d_now - 1) / 0.1))
    for i in range(n + 1):
        d = 1 + (d_now - 1) * i / n
        pts.append((gx(d), gy(f_val(d))))
    if len(pts) > 1:
        dr.line(pts, fill=color + (255,), width=11, joint="curve")
    # dot
    px, py = pts[-1]
    dr.ellipse([px - 17, py - 17, px + 17, py + 17], fill=(255, 255, 255, 255))
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    # soft glow behind dot
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([px - 40, py - 40, px + 40, py + 40], fill=color + (180,))
    glow = glow.filter(ImageFilter.GaussianBlur(24))
    if alpha < 1:
        glow.putalpha(glow.getchannel("A").point(lambda v: int(v * alpha)))
    im.alpha_composite(glow)
    im.alpha_composite(layer)
    for dd in (1, 10, 20, 30):
        text(im, str(dd), gx(dd), GY1 + 46, 32, fill=MUTED, weight=600, alpha=alpha)
    text(im, "jours", GX1 - 10, GY1 + 94, 28, fill=MUTED, weight=500, alpha=alpha, anchor="mm")


def header(im, alpha=1.0):
    # pill
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([210, 150, 870, 232], radius=41, fill=(255, 200, 60, 38),
                        outline=(255, 200, 60, 150), width=3)
    im.alpha_composite(layer)
    text(im, "L'EFFET BOULE DE NEIGE", 540, 191, 34, fill=GOLD, weight=700, alpha=alpha)


def day_value_block(im, day, value, pulse=1.0, color=GOLD, y_day=390, y_val=600):
    text(im, "JOUR", 540, y_day - 70, 38, fill=MUTED, weight=600)
    text(im, str(day), 540, y_day + 40, 190, fill=WHITE, weight=900, scale=1.0)
    glow_text(im, fmt_eur(value), 540, y_val + 130, 150, color, radius=30, strength=0.55,
              weight=900, scale=pulse, max_w=960 if pulse <= 1 else 1000)


# ---------- coin ----------
def draw_coin(im, cx, cy, r, alpha=1.0, spin=0.0):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # horizontal squash for a quick spin effect
    sx = abs(math.cos(spin)) * 0.92 + 0.08
    rx = r * sx
    d.ellipse([cx - rx - 10, cy - r - 10, cx + rx + 10, cy + r + 10], fill=(150, 80, 20, 255))
    d.ellipse([cx - rx, cy - r, cx + rx, cy + r], fill=(235, 150, 50, 255))
    d.ellipse([cx - rx * 0.86, cy - r * 0.86, cx + rx * 0.86, cy + r * 0.86],
              outline=(255, 205, 120, 255), width=8)
    d.ellipse([cx - rx * 0.78, cy - r * 0.78, cx + rx * 0.78, cy + r * 0.78], fill=(205, 115, 40, 255))
    # shine
    d.pieslice([cx - rx * 0.78, cy - r * 0.78, cx + rx * 0.78, cy + r * 0.78], 200, 260,
               fill=(255, 190, 110, 50))
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    gl = layer.filter(ImageFilter.GaussianBlur(40))
    gl.putalpha(gl.getchannel("A").point(lambda v: int(v * 0.45)))
    im.alpha_composite(gl)
    im.alpha_composite(layer)
    if sx > 0.55:
        text(im, "1¢", cx, cy + 4, r * 0.9 * sx, fill=(120, 60, 15), weight=900, alpha=alpha * clamp((sx - 0.55) * 3))


# ---------- sparkles ----------
_rng = random.Random(7)
SPARKS = []
for i in range(70):
    ang = _rng.uniform(0, math.tau)
    sp = _rng.uniform(250, 1100)
    SPARKS.append((ang, sp, _rng.uniform(5, 14), _rng.uniform(0, 0.25), _rng.choice([GOLD, GOLD2, WHITE])))


def draw_sparks(im, t, cx, cy):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for ang, sp, sz, delay, col in SPARKS:
        tt = t - delay
        if tt <= 0:
            continue
        dist = sp * (1 - math.exp(-tt * 2.6)) * 0.75
        x = cx + math.cos(ang) * dist
        y = cy + math.sin(ang) * dist + 220 * tt * tt  # gravity
        life = clamp(1 - tt / 1.9)
        if life <= 0:
            continue
        r = sz * (0.4 + life)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (int(255 * life),))
    im.alpha_composite(layer)


# ---------- timeline helpers ----------
def day_at(t):
    """Current day (int) and value at global time t (seconds)."""
    if t < 3.0:
        return 1
    if t < 8.0:
        return 1 + min(9, int((t - 3.0) / 0.38))
    if t < 18.0:
        u = (t - 8.0) / 10.0
        return int(math.floor(10 + 19 * (u ** 1.7) + 1e-9))
    return 30


def cross_time(day):
    u = ((day - 10) / 19) ** (1 / 1.7)
    return 8.0 + 10.0 * u


CAPTIONS = [
    (0.25, 1.95, ["1 centime *doublé* chaque jour…"]),
    (1.95, 3.0, ["combien au bout *d'un mois* ?"]),
    (3.0, 5.0, ["Devine. *100 €* ? *10 000 €* ?"]),
    (5.0, 6.4, ["Regarde…"]),
    (6.4, 8.0, ["Jour 10 : *5 €*.", "Rien du tout."]),
    (8.0, 14.4, ["Mais *le temps* travaille", "pour toi…"]),
    (14.4, 16.4, ["Jour 20 : *5 243 €*"]),
    (16.4, 18.0, ["Jour 25 : *167 772 €*"]),
    (21.8, 24.0, ["Avec *1 seul centime*."]),
]


def scene_frame(t):
    """Render global time t -> RGBA image."""
    # ---------------- Scene A: hook 0-3 ----------------
    if t < 3.0:
        im = BG_NAVY.copy()
        header(im, alpha=ease_out((t - 0.1) / 0.3))
        pop = ease_out_back((t - 0.0) / 0.55)
        spin = (1 - ease_out(t / 0.9)) * math.pi * 4
        draw_coin(im, 540, 600, 250 * max(pop, 0.001), spin=spin)
        text(im, "0,01 €", 540, 1000, 170, fill=GOLD, scale=ease_out_back((t - 0.5) / 0.5), weight=900)
        text(im, "x2 chaque jour", 540, 1180, 62, fill=WHITE, weight=700, alpha=ease_out((t - 1.1) / 0.4))
        text(im, "pendant 30 jours", 540, 1260, 62, fill=MUTED, weight=600, alpha=ease_out((t - 1.5) / 0.4))
        # baseline of graph preview
    # ---------------- Scene B: flat 3-8 ----------------
    elif t < 8.0:
        day = day_at(t)
        im = BG_NAVY.copy()
        header(im)
        v = f_val(day)
        step_t = 3.0 + (day - 1) * 0.38
        pulse = 1 + 0.12 * math.exp(-(t - step_t) * 14)
        day_value_block(im, day, v, pulse=pulse)
        draw_graph(im, day)
        if t > 6.45:
            a = ease_out((t - 6.45) / 0.3)
            text(im, "Presque rien…", 540, 880, 54, fill=MUTED, weight=700, alpha=a)
    # ---------------- Scene C: acceleration 8-18 ----------------
    elif t < 18.0:
        u = (t - 8.0) / 10.0
        d = 10 + 19 * (u ** 1.7)
        day = int(math.floor(d + 1e-9))
        v = f_val(day)
        # background heats up with progress
        im = BG_NAVY.copy()
        heat = clamp((u - 0.4) / 0.6) * 0.55
        if heat > 0:
            glow = Image.new("RGBA", (W, H), (255, 120, 20, int(70 * heat)))
            mask = Image.new("L", (W, H), 0)
            md = ImageDraw.Draw(mask)
            md.ellipse([-300, 900, W + 300, H + 700], fill=255)
            mask = mask.filter(ImageFilter.GaussianBlur(220))
            glow.putalpha(mask.point(lambda m: int(m * heat * 0.45)))
            im.alpha_composite(glow)
        header(im)
        pulse = 1.0
        for md_ in (20, 25):
            tc = cross_time(md_)
            if 0 <= t - tc < 0.7:
                pulse = 1 + 0.22 * math.exp(-(t - tc) * 7)
        day_value_block(im, day, v, pulse=pulse, color=GOLD if v < 1e5 else (255, 175, 40))
        draw_graph(im, d, color=GOLD)
    # ---------------- Scene D: reveal 18-24 ----------------
    elif t < 24.0:
        tt = t - 18.0
        if tt < 0.5:
            im = BG_BLACK.copy()
            a = ease_out(tt / 0.2)
            text(im, "JOUR 30", 540, 900, 130, fill=WHITE, weight=900, alpha=a)
        else:
            im = BG_GLOW.copy()
            h = ease_out_back((tt - 0.5) / 0.55)
            flash = math.exp(-(tt - 0.5) * 9)
            if flash > 0.02:
                fl = Image.new("RGBA", (W, H), (255, 255, 255, int(200 * flash)))
                im.alpha_composite(fl)
            text(im, "JOUR 30", 540, 470, 64, fill=MUTED, weight=700)
            glow_text(im, "5 368 709 €", 540, 760, 138, GOLD, radius=36, strength=0.9,
                      weight=900, scale=max(h, 0.001), max_w=980)
            text(im, "5,3 millions d'euros", 540, 930, 66, fill=WHITE, weight=800,
                 alpha=ease_out((tt - 1.1) / 0.4))
            draw_sparks(im, tt - 0.5, 540, 760)
            draw_graph(im, 30, alpha=ease_out((tt - 1.4) / 0.6))
    # ---------------- Scene E: lesson + CTA 24-30 ----------------
    else:
        tt = t - 24.0
        im = BG_NAVY.copy()
        header(im)
        a1 = ease_out((tt - 0.25) / 0.45)
        a2 = ease_out((tt - 1.9) / 0.45)
        text(im, "Au début,", 540, 520 + (1 - a1) * 30, 96, fill=WHITE, alpha=a1)
        text(im, "rien ne bouge.", 540, 640 + (1 - a1) * 30, 96, fill=MUTED, alpha=a1)
        text(im, "À la fin,", 540, 860 + (1 - a2) * 30, 96, fill=WHITE, alpha=a2)
        text(im, "tout explose.", 540, 980 + (1 - a2) * 30, 110, fill=GOLD, alpha=a2)
        # CTA
        a3 = ease_out_back((tt - 3.3) / 0.5)
        if a3 > 0:
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(layer)
            w2, h2 = 720 * a3, 150 * a3
            d.rounded_rectangle([540 - w2 / 2, 1230 - h2 / 2, 540 + w2 / 2, 1230 + h2 / 2],
                                radius=75 * a3, fill=GOLD + (255,))
            im.alpha_composite(layer)
            text(im, "ABONNE-TOI", 540, 1230, 70, fill=(20, 20, 40), weight=900, scale=a3)
        a4 = ease_out((tt - 4.0) / 0.5)
        text(im, "Prochain Short :", 540, 1410, 46, fill=MUTED, weight=600, alpha=a4)
        text(im, "ton café à 3 € = 110 000 €", 540, 1485, 54, fill=WHITE, weight=800, alpha=a4, max_w=980)
    # captions
    for t0, t1, lines in CAPTIONS:
        if t0 <= t < t1:
            caption(im, lines, t0, t, y=1600 if len(lines) == 1 else 1570)
    return im.convert("RGB")


def draw_graph_axis_only(im, alpha=1.0):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    dr.line([(GX0, GY1 + 120), (GX1, GY1 + 120)], fill=(120, 135, 175, int(160 * alpha)), width=4)
