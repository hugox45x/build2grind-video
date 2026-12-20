"""Kit commun (semaine du 21/12/2026) : construit un Short « prompt short » à partir d'une config.
Scènes 0-3 et 3-8 dessinées par la config (hook, start), 8-18 compteur + courbe,
18-24 révélation, 24-30 leçon + ABONNE-TOI + teaser."""
import math
import frames3
from frames3 import *


def make_x(x0, x1, p=1.4):
    xt = lambda t: x0 + (x1 - x0) * clamp((t - 8) / 10) ** p
    cross = lambda x: 8 + 10 * ((x - x0) / (x1 - x0)) ** (1 / p)
    return xt, cross


def car(im, cx, cy, s, col=(220, 60, 70)):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([cx - 330 * s, cy - 40 * s, cx + 330 * s, cy + 110 * s], radius=50 * s, fill=col + (255,))
    d.polygon([(cx - 190 * s, cy - 40 * s), (cx - 110 * s, cy - 170 * s), (cx + 130 * s, cy - 170 * s),
               (cx + 220 * s, cy - 40 * s)], fill=col + (255,))
    d.polygon([(cx - 150 * s, cy - 50 * s), (cx - 95 * s, cy - 145 * s), (cx + 5 * s, cy - 145 * s),
               (cx + 5 * s, cy - 50 * s)], fill=(150, 200, 255, 255))
    d.polygon([(cx + 25 * s, cy - 50 * s), (cx + 25 * s, cy - 145 * s), (cx + 120 * s, cy - 145 * s),
               (cx + 180 * s, cy - 50 * s)], fill=(150, 200, 255, 255))
    for wx in (-190, 190):
        d.ellipse([cx + (wx - 75) * s, cy + 40 * s, cx + (wx + 75) * s, cy + 190 * s], fill=(25, 25, 30, 255))
        d.ellipse([cx + (wx - 35) * s, cy + 80 * s, cx + (wx + 35) * s, cy + 150 * s], fill=(170, 175, 190, 255))
    d.ellipse([cx + 280 * s, cy - 10 * s, cx + 325 * s, cy + 30 * s], fill=(255, 240, 180, 255))
    gl = layer.filter(ImageFilter.GaussianBlur(40))
    gl.putalpha(gl.getchannel("A").point(lambda v: int(v * 0.3)))
    im.alpha_composite(gl)
    im.alpha_composite(layer)


def tag(im, cx, cy, s, label, col, fg=(20, 20, 40)):
    if s <= 0.02:
        return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f = font(54 * s, 900)
    w = f.getlength(label) + 60 * s
    ImageDraw.Draw(layer).rounded_rectangle([cx - w / 2, cy - 45 * s, cx + w / 2, cy + 45 * s], radius=20 * s,
                                            fill=col + (255,))
    im.alpha_composite(layer)
    text(im, label, cx, cy, 54 * s, fill=fg, weight=900)


def cake(im, cx, cy, s, label="18"):
    if s <= 0.02:
        return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([cx - 260 * s, cy - 20 * s, cx + 260 * s, cy + 170 * s], radius=30 * s, fill=(120, 70, 50, 255))
    d.rounded_rectangle([cx - 260 * s, cy - 20 * s, cx + 260 * s, cy + 40 * s], radius=30 * s, fill=(255, 235, 240, 255))
    d.rounded_rectangle([cx - 190 * s, cy - 160 * s, cx + 190 * s, cy - 10 * s], radius=26 * s, fill=(150, 90, 65, 255))
    d.rounded_rectangle([cx - 190 * s, cy - 160 * s, cx + 190 * s, cy - 110 * s], radius=26 * s, fill=(255, 235, 240, 255))
    for k, x in enumerate((-60, 60)):
        d.rectangle([cx + (x - 10) * s, cy - 260 * s, cx + (x + 10) * s, cy - 160 * s], fill=(120, 190, 255, 255))
        d.ellipse([cx + (x - 16) * s, cy - 310 * s, cx + (x + 16) * s, cy - 262 * s], fill=GOLD + (255,))
    gl = layer.filter(ImageFilter.GaussianBlur(40))
    gl.putalpha(gl.getchannel("A").point(lambda v: int(v * 0.3)))
    im.alpha_composite(gl)
    im.alpha_composite(layer)
    text(im, label, cx, cy + 105 * s, 90 * s, fill=GOLD, weight=900)


def board(im, cx, cy, size, lit=0, s=1.0, alpha=1.0):
    """Échiquier 8x8 ; les `lit` premières cases (ordre de lecture) sont dorées."""
    if s <= 0.02:
        return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    sz = size * s
    c = sz / 8
    x0, y0 = cx - sz / 2, cy - sz / 2
    d.rectangle([x0 - 14 * s, y0 - 14 * s, x0 + sz + 14 * s, y0 + sz + 14 * s], fill=(90, 60, 35, 255))
    for i in range(64):
        r, q = divmod(i, 8)
        light = (r + q) % 2 == 0
        col = (235, 215, 180) if light else (120, 80, 50)
        if i < lit:
            col = GOLD
        d.rectangle([x0 + q * c, y0 + r * c, x0 + (q + 1) * c, y0 + (r + 1) * c], fill=col + (255,))
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    im.alpha_composite(layer)


def build(name, cfg):
    """cfg : head, disc, final, hook(im,t), start(im,tt), xt, cross, label, val, fmt, sub(xi)|None,
    xr, vmax, curves, ticks, unit, legend, tint, milestones, rlabel, rval, rsub, rextra(im,tt)|None,
    out1, out2, teaser, caps, vo"""
    fmt = cfg.get("fmt", fmt_eur)

    def frame(t):
        if t < 3.0:
            im = BG_NAVY.copy()
            header(im, cfg["head"], ease_out((t - 0.1) / 0.3))
            cfg["hook"](im, t)
        elif t < 8.0:
            im = BG_NAVY.copy()
            header(im, cfg["head"])
            cfg["start"](im, t - 3)
        elif t < 18.0:
            x = cfg["xt"](t)
            xi = int(math.floor(x + 1e-9))
            im = BG_NAVY.copy()
            tint(im, clamp((t - 11) / 7) * 0.9, (255, 120, 20))
            header(im, cfg["head"])
            pulse = 1.0
            for tc in cfg["milestones"]:
                if 0 <= t - tc < 0.8:
                    pulse = 1 + 0.22 * math.exp(-(t - tc) * 7)
            text(im, cfg["label"], 540, 300, 38, fill=MUTED, weight=600)
            text(im, str(xi), 540, 410, 180, fill=WHITE, weight=900)
            glow_text(im, fmt(cfg["val"](xi)), 540, 640, 140, GOLD, radius=30, strength=0.55, weight=900,
                      scale=pulse, max_w=960 if pulse <= 1 else 1000)
            if cfg.get("sub"):
                text(im, cfg["sub"](xi), 540, 790, 46, fill=GREY, weight=700, max_w=980)
            graph(im, cfg["xr"], cfg["vmax"], cfg["curves"], x, cfg["ticks"], cfg["unit"], legend=cfg.get("legend"))
        elif t < 24.0:
            tt = t - 18
            if tt < 0.5:
                im = BG_BLACK.copy()
                text(im, cfg["rlabel"], 540, 900, 130, fill=WHITE, weight=900, alpha=ease_out(tt / 0.2), max_w=980)
            else:
                im = BG_GLOW.copy()
                flash(im, tt)
                text(im, cfg["rlabel"], 540, 450, 64, fill=MUTED, weight=700)
                glow_text(im, cfg["rval"], 540, 650, cfg.get("rsize", 160), GOLD, radius=36, strength=0.9, weight=900,
                          scale=max(0.001, ease_out_back((tt - 0.5) / 0.55)), max_w=1000)
                if cfg.get("rsub"):
                    text(im, cfg["rsub"], 540, 810, 62, fill=GREY, weight=800, alpha=ease_out((tt - 1.1) / 0.4),
                         max_w=980)
                draw_sparks(im, tt - 0.5, 540, 650)
                if cfg.get("rextra"):
                    cfg["rextra"](im, tt)
                else:
                    graph(im, cfg["xr"], cfg["vmax"], cfg["curves"], cfg["xr"][1], cfg["ticks"], cfg["unit"],
                          alpha=ease_out((tt - 1.4) / 0.6), legend=cfg.get("legend"))
        else:
            im = BG_NAVY.copy()
            header(im, cfg["head"])
            outro(im, t - 24, cfg["out1"], cfg["out2"], cfg["teaser"])
        if t >= 3.0:
            disclaimer(im, cfg["disc"])
        draw_caps(im, t, cfg["caps"])
        return im.convert("RGB")

    frames3.VIDEOS[name] = dict(frame=frame, vo=cfg["vo"], final=cfg["final"],
                                shown=lambda t: int(cfg["xt"](t)) if 8 <= t < 18 else None,
                                milestones=cfg["milestones"], down=False)
    return frame
