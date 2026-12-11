import math
from frames import *

BLUE = (110, 185, 255)
ICE = (150, 210, 255)
RED = (255, 100, 100)
GREY = (150, 165, 205)
R = 0.07 / 12


def fvm(m, n):
    return m * ((1 + R) ** n - 1) / R if n > 0 else 0.0


BG_COLD = make_bg((10, 20, 38), (3, 6, 14))
BG_ICE = make_bg((8, 14, 26), (2, 4, 8), glow=(540, 760, 900, (70, 150, 255), 0.55))


def header(im, label, alpha=1.0, col=GOLD):
    f = font(34, 700)
    w = f.getlength(label) + 90
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle([540 - w / 2, 150, 540 + w / 2, 232], radius=41,
                                            fill=col + (38,), outline=col + (150,), width=3)
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    im.alpha_composite(layer)
    text(im, label, 540, 191, 34, fill=col, weight=700, alpha=alpha)


def left_text(im, s, x, cy, size, col, alpha=1.0, weight=700):
    w = font(size, weight).getlength(s)
    text(im, s, x + w / 2, cy, size, fill=col, weight=weight, alpha=alpha)


def tint(im, amount, col):
    if amount <= 0:
        return
    gl = Image.new("RGBA", (W, H), col + (255,))
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-300, 900, W + 300, H + 700], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(220))
    gl.putalpha(mask.point(lambda m: int(m * amount * 0.4)))
    im.alpha_composite(gl)


def graph(im, xr, vmax, curves, x_now, ticks, unit, alpha=1.0, legend=None):
    x0, x1 = xr
    gx = lambda x: GX0 + (x - x0) / (x1 - x0) * (GX1 - GX0)
    gy = lambda v: GY1 - v / vmax * (GY1 - GY0)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    dr.line([(GX0, GY1), (GX1, GY1)], fill=(120, 135, 175, 200), width=4)
    dr.line([(GX0, GY0 - 30), (GX0, GY1)], fill=(120, 135, 175, 120), width=3)
    for tk in ticks:
        dr.line([(gx(tk), GY1), (gx(tk), GY1 + 14)], fill=(120, 135, 175, 220), width=4)
    ends = []
    for f, col, w, xs in curves:
        if x_now <= xs + 1e-6:
            continue
        n = max(2, int((x_now - xs) / ((x1 - x0) / 300)))
        pts = [(gx(xs + (x_now - xs) * i / n), gy(f(xs + (x_now - xs) * i / n))) for i in range(n + 1)]
        dr.line(pts, fill=col + (255,), width=w, joint="curve")
        ends.append((pts[-1], col))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for (px, py), col in ends:
        dr.ellipse([px - 16, py - 16, px + 16, py + 16], fill=(255, 255, 255, 255))
        gd.ellipse([px - 40, py - 40, px + 40, py + 40], fill=col + (170,))
    glow = glow.filter(ImageFilter.GaussianBlur(24))
    if legend:
        x = GX0
        for lab, col in legend:
            dr.ellipse([x, 888, x + 22, 910], fill=col + (255,))
            x += 36 + font(30, 700).getlength(lab) + 50
    if alpha < 1:
        for L in (layer, glow):
            L.putalpha(L.getchannel("A").point(lambda v: int(v * alpha)))
    im.alpha_composite(glow)
    im.alpha_composite(layer)
    for tk in ticks:
        text(im, str(tk), gx(tk), GY1 + 46, 32, fill=MUTED, weight=600, alpha=alpha)
    text(im, unit, GX1 - 10, GY1 + 94, 28, fill=MUTED, weight=500, alpha=alpha)
    if legend:
        x = GX0
        for lab, col in legend:
            left_text(im, lab, x + 36, 899, 30, col, alpha)
            x += 36 + font(30, 700).getlength(lab) + 50


def disclaimer(im, s):
    text(im, s, 540, 1760, 27, fill=MUTED, weight=500, alpha=0.8, max_w=980)


def button(im, tt, y=1100):
    a3 = ease_out_back((tt - 3.3) / 0.5)
    if a3 > 0:
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        w2, h2 = 720 * a3, 150 * a3
        ImageDraw.Draw(layer).rounded_rectangle([540 - w2 / 2, y - h2 / 2, 540 + w2 / 2, y + h2 / 2],
                                                radius=75 * a3, fill=GOLD + (255,))
        im.alpha_composite(layer)
        text(im, "ABONNE-TOI", 540, y, 70, fill=(20, 20, 40), weight=900, scale=a3)


def outro(im, tt, l1, l2, teaser, col2=GOLD):
    a1 = ease_out((tt - 0.25) / 0.45)
    a2 = ease_out((tt - 1.9) / 0.45)
    text(im, l1, 540, 560 + (1 - a1) * 30, 92, fill=WHITE, alpha=a1, max_w=980)
    text(im, l2, 540, 760 + (1 - a2) * 30, 100, fill=col2, alpha=a2, max_w=980)
    button(im, tt)
    a4 = ease_out((tt - 4.0) / 0.5)
    text(im, "Prochain Short :", 540, 1290, 46, fill=MUTED, weight=600, alpha=a4)
    text(im, teaser, 540, 1365, 54, fill=WHITE, weight=800, alpha=a4, max_w=980)


def flash(im, tt):
    f = math.exp(-(tt - 0.5) * 9)
    if f > 0.02:
        im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * f))))


def draw_caps(im, t, caps):
    for t0, t1, lines in caps:
        if t0 <= t < t1:
            caption(im, lines, t0, t, y=1600 if len(lines) == 1 else 1560)


# =========== 1. Attendre 10 ans ===========
E40, L30 = fvm(100, 480), fvm(100, 360)
V1MAX = E40 * 1.04
early = lambda a: fvm(100, (a - 20) * 12)
late = lambda a: fvm(100, (a - 30) * 12)


def age1(t):
    if t < 8:
        return 20 + 10 * clamp((t - 3.3) / 4.5)
    u = (t - 8) / 10
    return 30 + 30 * u ** 1.3


CAPS1 = [
    (0.25, 3.0, ["Attendre *10 ans* te coûte", "*140 000 €*."]),
    (3.1, 5.5, ["*100 € par mois*, placés à *7 %*."]),
    (5.6, 8.0, ["À 30 ans : déjà *%s*." % fmt_eur(fvm(100, 120))]),
    (8.1, 11.0, ["Ton ami commence", "*10 ans plus tard*…"]),
    (11.1, 14.5, ["Mêmes *100 €*. Même *7 %*."]),
    (14.6, 18.0, ["Mais l'écart *explose*…"]),
    (18.55, 21.6, ["*%s* contre" % fmt_eur(E40), "*%s*" % fmt_eur(L30)]),
    (21.7, 24.0, ["Écart : *%s*." % fmt_eur(E40 - L30)]),
]
VO1 = [
    (0.25, 3.0, "Attendre dix ans te coûte cent quarante mille euros.", None),
    (3.1, 5.5, "Cent euros par mois, placés à sept pour cent.", None),
    (5.6, 8.0, "À trente ans, déjà dix-sept mille euros.", None),
    (8.1, 11.0, "Ton ami, lui, commence dix ans plus tard.", None),
    (11.1, 14.5, "Mêmes cent euros. Même sept pour cent.", None),
    (14.6, 18.0, "Mais l'écart explose.", None),
    (18.55, 21.6, "Deux cent soixante-deux mille, contre cent vingt-deux mille !", "Deux cent soixante-deux mille, contre cent vingt-deux !"),
    (21.7, 24.0, "Dix ans d'attente : cent quarante mille euros.", "Dix ans : cent quarante mille euros."),
    (24.3, 25.9, "Le meilleur moment, c'était hier.", None),
    (26.0, 27.6, "Le deuxième, c'est maintenant.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]
DISC1 = "Hypothèse : 7 %/an, non garanti. Pas un conseil financier."
HEAD1 = "LE PRIX DE L'ATTENTE"


def frame1(t):
    if t < 3.0:
        im = BG_NAVY.copy()
        header(im, HEAD1, ease_out((t - 0.1) / 0.3))
        text(im, "20 ans", 540, 560, 170, fill=GOLD, weight=900, scale=ease_out_back(t / 0.5))
        text(im, "VS", 540, 730, 64, fill=MUTED, weight=800, alpha=ease_out((t - 0.4) / 0.3))
        text(im, "30 ans", 540, 900, 170, fill=BLUE, weight=900, scale=ease_out_back((t - 0.6) / 0.5))
        text(im, "100 € / mois · 7 % / an", 540, 1130, 60, fill=WHITE, weight=700,
             alpha=ease_out((t - 1.3) / 0.4), max_w=960)
    elif t < 18.0:
        a = age1(t)
        ai = int(math.floor(a + 1e-9))
        im = BG_NAVY.copy()
        tint(im, clamp((t - 12) / 6) * 0.9, (255, 120, 20))
        header(im, HEAD1)
        pulse = 1 + 0.15 * math.exp(-(t - 8) * 8) if t >= 8 else 1
        text(im, "ÂGE", 540, 290, 38, fill=MUTED, weight=600)
        text(im, str(ai), 540, 400, 170, fill=WHITE, weight=900)
        text(im, "COMMENCÉ À 20 ANS", 540, 540, 34, fill=GOLD, weight=700)
        glow_text(im, fmt_eur(early(ai)), 540, 625, 112, GOLD, radius=26, strength=0.5, weight=900,
                  scale=pulse, max_w=960)
        a2 = ease_out((t - 8.1) / 0.4)
        text(im, "COMMENCÉ À 30 ANS", 540, 735, 34, fill=BLUE, weight=700, alpha=a2)
        text(im, fmt_eur(late(ai)), 540, 815, 84, fill=BLUE, weight=900, alpha=a2)
        graph(im, (20, 60), V1MAX, [(early, GOLD, 11, 20), (late, BLUE, 9, 30)], a,
              [20, 30, 40, 50, 60], "âge")
    elif t < 24.0:
        tt = t - 18
        if tt < 0.5:
            im = BG_BLACK.copy()
            text(im, "À 60 ANS", 540, 900, 130, fill=WHITE, weight=900, alpha=ease_out(tt / 0.2))
        else:
            im = BG_GLOW.copy()
            flash(im, tt)
            h = ease_out_back((tt - 0.5) / 0.55)
            text(im, "À 60 ANS", 540, 330, 60, fill=MUTED, weight=700)
            glow_text(im, fmt_eur(E40), 540, 470, 130, GOLD, radius=34, strength=0.9, weight=900,
                      scale=max(h, 0.001), max_w=980)
            a = ease_out((tt - 0.9) / 0.4)
            text(im, "contre " + fmt_eur(L30), 540, 610, 70, fill=BLUE, weight=800, alpha=a)
            a = ease_out_back((tt - 1.6) / 0.5)
            text(im, "+ " + fmt_eur(E40 - L30), 540, 760, 96, fill=WHITE, weight=900, scale=a, max_w=980)
            draw_sparks(im, tt - 0.5, 540, 470)
            graph(im, (20, 60), V1MAX, [(early, GOLD, 11, 20), (late, BLUE, 9, 30)], 60,
                  [20, 30, 40, 50, 60], "âge", alpha=ease_out((tt - 1.4) / 0.6))
    else:
        im = BG_NAVY.copy()
        header(im, HEAD1)
        outro(im, t - 24, "Le meilleur moment, c'était hier.", "Le 2e ? Maintenant.",
              "ton argent double tous les 10 ans")
    if t >= 3.0:
        disclaimer(im, DISC1)
    draw_caps(im, t, CAPS1)
    return im.convert("RGB")


# =========== 2. Règle de 72 ===========
v2 = lambda y: 10000 * 1.07 ** y
V2MAX = v2(30) * 1.04


def year2(t):
    return 30 * clamp((t - 8) / 10) ** 1.2


def cross2(y):
    return 8 + 10 * (y / 30) ** (1 / 1.2)


CAPS2 = [
    (0.25, 3.0, ["Ton argent peut *doubler*…", "*tout seul*."]),
    (3.1, 6.0, ["La *règle de 72* : 72 ÷ 7…"]),
    (6.1, 8.0, ["≈ *10 ans* pour doubler."]),
    (8.1, cross2(10), ["*10 000 €* placés à *7 %* par an…"]),
    (cross2(10), cross2(20), ["10 ans : *%s*. *×2*" % fmt_eur(v2(10))]),
    (cross2(20), 18.0, ["20 ans : *%s*. *×4*" % fmt_eur(v2(20))]),
    (18.55, 21.6, ["30 ans : *%s*" % fmt_eur(v2(30))]),
    (21.7, 24.0, ["Sans ajouter *un seul euro*."]),
]
VO2 = [
    (0.25, 3.0, "Ton argent peut doubler. Tout seul.", None),
    (3.1, 6.0, "La règle de soixante-douze : soixante-douze divisé par sept,", "Règle de soixante-douze : soixante-douze divisé par sept,"),
    (6.1, 8.0, "environ dix ans pour doubler.", None),
    (8.1, cross2(10), "Dix mille euros, placés à sept pour cent par an.", None),
    (cross2(10) + 0.05, cross2(20), "Dix ans : vingt mille.", None),
    (cross2(20) + 0.05, 18.0, "Vingt ans : près de quarante mille.", None),
    (18.55, 21.6, "Trente ans : soixante-seize mille euros !", None),
    (21.7, 24.0, "Sans ajouter un seul euro.", None),
    (24.3, 25.9, "Tu ne travailles pas plus.", None),
    (26.0, 27.6, "Ton argent travaille.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]
HEAD2 = "LA RÈGLE DE 72"


def banknote(im, cx, cy, s, label="10 000 €", alpha=1.0):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = 560 * s, 280 * s
    for k in (2, 1, 0):
        ox, oy = k * 18 * s, -k * 18 * s
        d.rounded_rectangle([cx - w / 2 + ox, cy - h / 2 + oy, cx + w / 2 + ox, cy + h / 2 + oy],
                            radius=24 * s, fill=(46, 120, 80, 255), outline=(140, 220, 160, 255), width=int(6 * s))
    d.rounded_rectangle([cx - w / 2 + 26 * s, cy - h / 2 + 26 * s, cx + w / 2 - 26 * s, cy + h / 2 - 26 * s],
                        radius=16 * s, outline=(160, 230, 180, 200), width=int(4 * s))
    d.ellipse([cx - 70 * s, cy - 70 * s, cx + 70 * s, cy + 70 * s], outline=(160, 230, 180, 220), width=int(6 * s))
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    gl = layer.filter(ImageFilter.GaussianBlur(40))
    gl.putalpha(gl.getchannel("A").point(lambda v: int(v * 0.3)))
    im.alpha_composite(gl)
    im.alpha_composite(layer)
    if s > 0.3:
        text(im, label, cx, cy, 90 * s, fill=WHITE, weight=900, alpha=alpha, stroke=int(5 * s), stroke_fill=(20, 60, 40))


def frame2(t):
    if t < 3.0:
        im = BG_NAVY.copy()
        header(im, HEAD2, ease_out((t - 0.1) / 0.3))
        banknote(im, 540, 680, max(0.02, ease_out_back(t / 0.6)))
        text(im, "× 2", 540, 1060, 190, fill=GOLD, weight=900, scale=ease_out_back((t - 0.8) / 0.5))
        text(im, "sans rien faire", 540, 1210, 62, fill=MUTED, weight=600, alpha=ease_out((t - 1.3) / 0.4))
    elif t < 8.0:
        im = BG_NAVY.copy()
        header(im, HEAD2)
        tt = t - 3
        text(im, "72 ÷ 7", 540, 620, 200, fill=WHITE, weight=900, scale=ease_out_back(tt / 0.5))
        text(im, "≈ 10 ans", 540, 880, 160, fill=GOLD, weight=900, scale=ease_out_back((tt - 3.0) / 0.5))
        text(im, "pour doubler ton argent", 540, 1040, 58, fill=MUTED, weight=600, alpha=ease_out((tt - 3.5) / 0.4))
    elif t < 18.0:
        y = year2(t)
        yi = int(math.floor(y + 1e-9))
        im = BG_NAVY.copy()
        tint(im, clamp((t - 11) / 7) * 0.9, (255, 120, 20))
        header(im, HEAD2)
        pulse = 1.0
        badge = None
        for my, lab in ((10, "×2"), (20, "×4")):
            tc = cross2(my)
            if 0 <= t - tc < 0.8:
                pulse = 1 + 0.22 * math.exp(-(t - tc) * 7)
            if t >= tc:
                badge = (lab, tc)
        text(im, "ANNÉE", 540, 300, 38, fill=MUTED, weight=600)
        text(im, str(yi), 540, 410, 180, fill=WHITE, weight=900)
        glow_text(im, fmt_eur(v2(yi)), 540, 640, 140, GOLD, radius=30, strength=0.55, weight=900,
                  scale=pulse, max_w=960 if pulse <= 1 else 1000)
        if badge:
            text(im, badge[0], 540, 800, 90, fill=WHITE, weight=900, scale=ease_out_back((t - badge[1]) / 0.4))
        graph(im, (0, 30), V2MAX, [(lambda x: 10000, GREY, 8, 0), (v2, GOLD, 11, 0)], max(y, 0.01),
              [0, 10, 20, 30], "ans", legend=[("Ce que tu mets", GREY), ("Ce que tu as", GOLD)])
    elif t < 24.0:
        tt = t - 18
        if tt < 0.5:
            im = BG_BLACK.copy()
            text(im, "ANNÉE 30", 540, 900, 130, fill=WHITE, weight=900, alpha=ease_out(tt / 0.2))
        else:
            im = BG_GLOW.copy()
            flash(im, tt)
            text(im, "ANNÉE 30", 540, 450, 64, fill=MUTED, weight=700)
            glow_text(im, fmt_eur(v2(30)), 540, 650, 150, GOLD, radius=36, strength=0.9, weight=900,
                      scale=max(0.001, ease_out_back((tt - 0.5) / 0.55)), max_w=980)
            text(im, "× 7,6", 540, 810, 90, fill=WHITE, weight=900, scale=ease_out_back((tt - 1.1) / 0.5))
            draw_sparks(im, tt - 0.5, 540, 650)
            graph(im, (0, 30), V2MAX, [(lambda x: 10000, GREY, 8, 0), (v2, GOLD, 11, 0)], 30,
                  [0, 10, 20, 30], "ans", alpha=ease_out((tt - 1.4) / 0.6),
                  legend=[("Ce que tu mets", GREY), ("Ce que tu as", GOLD)])
    else:
        im = BG_NAVY.copy()
        header(im, HEAD2)
        outro(im, t - 24, "Tu ne travailles pas plus.", "Ton argent travaille.", "l'argent qui dort te vole")
    if t >= 8.0:
        disclaimer(im, DISC1)
    draw_caps(im, t, CAPS2)
    return im.convert("RGB")


# =========== 3. Inflation ===========
v3 = lambda y: 10000 / 1.02 ** y
V3MAX = 10000 * 1.12


def year3(t):
    return 20 * clamp((t - 8) / 10)


CAPS3 = [
    (0.25, 3.0, ["*10 000 €* sous ton matelas ?"]),
    (3.1, 5.4, ["Les prix montent de *2 %* par an."]),
    (5.5, 8.0, ["Tes courses à *100 €*", "coûteront *%s*." % fmt_eur(100 * 1.02 ** 20)]),
    (8.1, 11.5, ["Ton billet, lui, *ne bouge pas*…"]),
    (11.6, 14.8, ["Mais il achète *de moins en moins*."]),
    (14.9, 18.0, ["Chaque année, *il fond*."]),
    (18.55, 21.6, ["20 ans : *%s*" % fmt_eur(v3(20)), "de pouvoir d'achat"]),
    (21.7, 24.0, ["Perdu : *%s*. Sans rien faire." % fmt_eur(10000 - v3(20))]),
]
VO3 = [
    (0.25, 3.0, "Dix mille euros sous ton matelas ?", None),
    (3.1, 5.4, "Les prix montent de deux pour cent par an.", None),
    (5.5, 8.0, "Tes courses à cent euros en coûteront cent quarante-neuf.", "Tes courses à cent euros : cent quarante-neuf."),
    (8.1, 11.5, "Ton billet, lui, ne bouge pas.", None),
    (11.6, 14.8, "Mais il achète de moins en moins.", None),
    (14.9, 18.0, "Chaque année, il fond un peu plus.", None),
    (18.55, 21.6, "Vingt ans : six mille sept cents euros.", None),
    (21.7, 24.0, "Tu as perdu plus de trois mille euros.", None),
    (24.3, 25.9, "Ne rien faire,", None),
    (26.0, 27.6, "c'est déjà perdre.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]
HEAD3 = "L'ARGENT QUI DORT"
DISC3 = "Hypothèse : 2 %/an d'inflation, non garanti. Pas un conseil financier."


def frame3(t):
    if t < 3.0:
        im = BG_COLD.copy()
        header(im, HEAD3, ease_out((t - 0.1) / 0.3), col=ICE)
        banknote(im, 540, 700, max(0.02, ease_out_back(t / 0.6)))
        for k in range(3):
            tz = t - 0.6 - k * 0.35
            if tz > 0:
                a = clamp(1 - (tz % 1.5) / 1.5)
                y = 480 - (tz % 1.5) * 120 - k * 60
                text(im, "z", 760 + k * 55, y, 60 + k * 22, fill=ICE, weight=900, alpha=a)
        text(im, "sous le matelas", 540, 1080, 70, fill=WHITE, weight=800, alpha=ease_out((t - 1.0) / 0.4))
    elif t < 8.0:
        im = BG_COLD.copy()
        header(im, HEAD3, col=ICE)
        tt = t - 3
        text(im, "+2 %", 540, 520, 200, fill=RED, weight=900, scale=ease_out_back(tt / 0.5))
        text(im, "de prix chaque année", 540, 680, 60, fill=MUTED, weight=600, alpha=ease_out((tt - 0.5) / 0.4))
        a = ease_out_back((tt - 2.5) / 0.5)
        text(im, "Courses : 100 €", 540, 900, 80, fill=WHITE, weight=800, scale=a)
        a = ease_out_back((tt - 3.2) / 0.5)
        text(im, "dans 20 ans : " + fmt_eur(100 * 1.02 ** 20), 540, 1020, 72, fill=RED, weight=900, scale=a, max_w=980)
    elif t < 18.0:
        y = year3(t)
        yi = int(math.floor(y + 1e-9))
        im = BG_COLD.copy()
        tint(im, clamp((t - 10) / 8) * 0.9, (40, 110, 255))
        header(im, HEAD3, col=ICE)
        step = cross_step = 8 + yi * 0.5
        pulse = 1 + 0.08 * math.exp(-(t - step) * 12)
        text(im, "ANNÉE", 540, 300, 38, fill=MUTED, weight=600)
        text(im, str(yi), 540, 410, 180, fill=WHITE, weight=900)
        text(im, "CE QUE TON BILLET VAUT VRAIMENT", 540, 545, 32, fill=ICE, weight=700)
        glow_text(im, fmt_eur(v3(yi)), 540, 650, 140, ICE, radius=28, strength=0.45, weight=900,
                  scale=pulse, max_w=960)
        text(im, "sur le papier : 10 000 €", 540, 790, 44, fill=GREY, weight=600)
        graph(im, (0, 20), V3MAX, [(lambda x: 10000, GREY, 8, 0), (v3, RED, 11, 0)], max(y, 0.01),
              [0, 5, 10, 15, 20], "ans", legend=[("Sur le papier", GREY), ("Pouvoir d'achat", RED)])
    elif t < 24.0:
        tt = t - 18
        if tt < 0.5:
            im = BG_BLACK.copy()
            text(im, "DANS 20 ANS", 540, 900, 120, fill=WHITE, weight=900, alpha=ease_out(tt / 0.2))
        else:
            im = BG_ICE.copy()
            flash(im, tt)
            text(im, "DANS 20 ANS", 540, 430, 64, fill=MUTED, weight=700)
            glow_text(im, fmt_eur(v3(20)), 540, 620, 160, ICE, radius=36, strength=0.9, weight=900,
                      scale=max(0.001, ease_out_back((tt - 0.5) / 0.55)), max_w=980)
            a = ease_out_back((tt - 1.2) / 0.5)
            text(im, "− " + fmt_eur(10000 - v3(20)), 540, 790, 96, fill=RED, weight=900, scale=a)
            graph(im, (0, 20), V3MAX, [(lambda x: 10000, GREY, 8, 0), (v3, RED, 11, 0)], 20,
                  [0, 5, 10, 15, 20], "ans", alpha=ease_out((tt - 1.4) / 0.6),
                  legend=[("Sur le papier", GREY), ("Pouvoir d'achat", RED)])
    else:
        im = BG_COLD.copy()
        header(im, HEAD3, col=ICE)
        outro(im, t - 24, "Ne rien faire,", "c'est déjà perdre.", "l'abonnement oublié = 18 000 €", col2=RED)
    if t >= 3.0:
        disclaimer(im, DISC3)
    draw_caps(im, t, CAPS3)
    return im.convert("RGB")


VIDEOS = {
    "attente": dict(frame=frame1, vo=VO1, final="Attendre 10 ans coute 140000 euros.mp4",
                    shown=lambda t: int(age1(t)) if 3 <= t < 18 else None, milestones=[8.0], down=False),
    "regle72": dict(frame=frame2, vo=VO2, final="Ton argent double tous les 10 ans.mp4",
                    shown=lambda t: int(year2(t)) if 8 <= t < 18 else None, milestones=[cross2(10), cross2(20)], down=False),
    "inflation": dict(frame=frame3, vo=VO3, final="L argent qui dort te vole.mp4",
                      shown=lambda t: int(year3(t)) if 8 <= t < 18 else None, milestones=[], down=True),
}
