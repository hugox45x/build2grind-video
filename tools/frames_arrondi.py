import math
import frames3
from frames3 import *

# L'arrondi : ≈ 30 €/mois de petite monnaie placés à 7 %/an pendant 30 ans
PMA = 30.0
fva = lambda y: fvm(PMA, y * 12)
puta = lambda y: PMA * 12 * y
VAMAX = fva(30) * 1.04
HEADA = "L'ARRONDI MAGIQUE"
DISCA = "Hypothèse : ≈ 30 €/mois d'arrondis, 7 %/an, non garanti. Pas un conseil financier."


def yeara(t):
    return 1 + 29 * clamp((t - 8) / 10) ** 1.4


def crossa(y):
    return 8 + 10 * ((y - 1) / 29) ** (1 / 1.4)


CAPSA = [
    (0.25, 3.0, ["Ta petite monnaie", "peut valoir *%s*." % fmt_eur(fva(30))]),
    (3.1, 5.5, ["Arrondis chaque achat", "à *l'euro supérieur*."]),
    (5.6, 8.0, ["≈ *30 € par mois*."]),
    (8.1, crossa(10), ["Placés à *7 %* par an…"]),
    (crossa(10), crossa(20), ["10 ans : *%s*" % fmt_eur(fva(10))]),
    (crossa(20), 18.0, ["20 ans : *%s*" % fmt_eur(fva(20))]),
    (18.55, 21.6, ["30 ans : *%s*" % fmt_eur(fva(30))]),
    (21.7, 24.0, ["Avec ta *petite monnaie*."]),
]
VOA = [
    (0.25, 3.0, "Ta petite monnaie peut valoir trente-six mille euros.", None),
    (3.1, 5.5, "Arrondis chaque achat à l'euro supérieur.", None),
    (5.6, 8.0, "Environ trente euros par mois.", None),
    (8.1, crossa(10), "Placés à sept pour cent par an,", None),
    (crossa(10) + 0.05, crossa(20), "Dix ans : cinq mille deux cents.", None),
    (crossa(20) + 0.05, 18.0, "Vingt ans : quinze mille six cents.", None),
    (18.55, 21.6, "Trente ans : trente-six mille six cents euros !", None),
    (21.7, 24.0, "Avec ta petite monnaie.", None),
    (24.3, 25.9, "Les petites sommes", None),
    (26.0, 27.6, "font les grosses fortunes.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]
LEGA = [("Ta monnaie", GREY), ("Si tu la places", GOLD)]


def ticket(im, cx, cy, s, t):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = 460 * s, 560 * s
    d.rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=(240, 240, 232, 255))
    for k in range(12):
        x = cx - w / 2 + k * w / 12
        d.polygon([(x, cy + h / 2), (x + w / 24, cy + h / 2 + 24 * s), (x + w / 12, cy + h / 2)], fill=(240, 240, 232, 255))
    for k in range(4):
        d.rectangle([cx - w / 2 + 40 * s, cy - h / 2 + (60 + k * 55) * s, cx + w / 2 - 40 * s - (k % 2) * 90 * s,
                     cy - h / 2 + (78 + k * 55) * s], fill=(190, 190, 180, 255))
    im.alpha_composite(layer)
    if s > 0.3:
        text(im, "TOTAL", cx - 110 * s, cy + 140 * s, 44 * s, fill=(40, 40, 50), weight=800)
        swap = t > 1.2
        text(im, "5,00 €" if swap else "4,30 €", cx + 90 * s, cy + 140 * s, 64 * s,
             fill=(30, 130, 70) if swap else (40, 40, 50), weight=900)


def coin(im, cx, cy, r, alpha=1.0):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD + (255,), outline=GOLD2 + (255,), width=max(2, int(r * 0.15)))
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    im.alpha_composite(layer)


def framea(t):
    if t < 3.0:
        im = BG_NAVY.copy()
        header(im, HEADA, ease_out((t - 0.1) / 0.3))
        ticket(im, 540, 640, max(0.02, ease_out_back(t / 0.6)), t)
        if t > 1.2:
            text(im, "+ 0,70 € de côté", 540, 300, 64, fill=GOLD, weight=900, scale=ease_out_back((t - 1.2) / 0.4))
        text(im, fmt_eur(fva(30)), 540, 1130, 160, fill=GOLD, weight=900, scale=ease_out_back((t - 1.6) / 0.5),
             max_w=980)
    elif t < 8.0:
        im = BG_NAVY.copy()
        header(im, HEADA)
        tt = t - 3
        for k in range(7):
            tz = tt - k * 0.25
            if tz > 0:
                yy = min(330 + tz * 600, 520 + (k % 3) * 18)
                coin(im, 360 + k * 60, yy, 34)
        text(im, "≈ 30 €", 540, 780, 230, fill=WHITE, weight=900, scale=ease_out_back((tt - 2.5) / 0.5))
        text(im, "par mois", 540, 950, 70, fill=MUTED, weight=600, alpha=ease_out((tt - 3.0) / 0.4))
        text(im, "tu ne les sens même pas", 540, 1080, 56, fill=MUTED, weight=700, alpha=ease_out((tt - 3.4) / 0.4))
    elif t < 18.0:
        y = yeara(t)
        yi = int(math.floor(y + 1e-9))
        im = BG_NAVY.copy()
        tint(im, clamp((t - 11) / 7) * 0.9, (255, 120, 20))
        header(im, HEADA)
        pulse = 1.0
        for my in (10, 20):
            tc = crossa(my)
            if 0 <= t - tc < 0.8:
                pulse = 1 + 0.22 * math.exp(-(t - tc) * 7)
        text(im, "ANNÉE", 540, 300, 38, fill=MUTED, weight=600)
        text(im, str(yi), 540, 410, 180, fill=WHITE, weight=900)
        glow_text(im, fmt_eur(fva(yi)), 540, 640, 140, GOLD, radius=30, strength=0.55, weight=900,
                  scale=pulse, max_w=960 if pulse <= 1 else 1000)
        text(im, "mis de côté : " + fmt_eur(puta(yi)), 540, 790, 46, fill=GREY, weight=700)
        graph(im, (1, 30), VAMAX, [(puta, GREY, 8, 1), (fva, GOLD, 11, 1)], y,
              [1, 10, 20, 30], "ans", legend=LEGA)
    elif t < 24.0:
        tt = t - 18
        if tt < 0.5:
            im = BG_BLACK.copy()
            text(im, "ANNÉE 30", 540, 900, 130, fill=WHITE, weight=900, alpha=ease_out(tt / 0.2))
        else:
            im = BG_GLOW.copy()
            flash(im, tt)
            text(im, "ANNÉE 30", 540, 450, 64, fill=MUTED, weight=700)
            glow_text(im, fmt_eur(fva(30)), 540, 650, 160, GOLD, radius=36, strength=0.9, weight=900,
                      scale=max(0.001, ease_out_back((tt - 0.5) / 0.55)), max_w=980)
            text(im, "tu as mis " + fmt_eur(puta(30)), 540, 810, 62, fill=GREY, weight=800,
                 alpha=ease_out((tt - 1.1) / 0.4))
            draw_sparks(im, tt - 0.5, 540, 650)
            graph(im, (1, 30), VAMAX, [(puta, GREY, 8, 1), (fva, GOLD, 11, 1)], 30,
                  [1, 10, 20, 30], "ans", alpha=ease_out((tt - 1.4) / 0.6), legend=LEGA)
    else:
        im = BG_NAVY.copy()
        header(im, HEADA)
        outro(im, t - 24, "Les petites sommes", "font les grosses fortunes.", "2 h de cours par semaine = ?")
    if t >= 8.0:
        disclaimer(im, DISCA)
    draw_caps(im, t, CAPSA)
    return im.convert("RGB")


frames3.VIDEOS["arrondi"] = dict(frame=framea, vo=VOA, final="Arrondir tes achats 36599 euros.mp4",
                                 shown=lambda t: int(yeara(t)) if 8 <= t < 18 else None,
                                 milestones=[crossa(10), crossa(20)], down=False)
