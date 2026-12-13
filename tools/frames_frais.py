import math
import frames3
from frames3 import *

# Le 1 % de frais : 150 €/mois pendant 30 ans, 7 %/an contre 6 %/an (capitalisation mensuelle)
PMF = 150.0
R6 = 0.06 / 12


def fv7f(y):
    return fvm(PMF, y * 12)


def fv6f(y):
    n = y * 12
    return PMF * ((1 + R6) ** n - 1) / R6 if n > 0 else 0.0


gapf = lambda y: fv7f(y) - fv6f(y)
VFMAX = fv7f(30) * 1.04
HEADF = "LES FRAIS CACHÉS"
DISCF = "Hypothèse : 7 %/an sans frais vs 6 %/an avec 1 % de frais, non garanti. Pas un conseil financier."


def yearf(t):
    return 30 * clamp((t - 8) / 10) ** 1.2


def crossf(y):
    return 8 + 10 * (y / 30) ** (1 / 1.2)


CAPSF = [
    (0.25, 3.0, ["*1 %* de frais :", "*%s* envolés." % fmt_eur(gapf(30))]),
    (3.1, 5.5, ["*2 placements*. *150 €* par mois."]),
    (5.6, 8.0, ["L'un prend *1 %* de frais."]),
    (8.1, crossf(10), ["Au début, tu ne vois *rien*…"]),
    (crossf(10), crossf(20), ["10 ans : *− %s*" % fmt_eur(gapf(10))]),
    (crossf(20), 18.0, ["20 ans : *− %s*" % fmt_eur(gapf(20))]),
    (18.55, 21.6, ["*%s* contre" % fmt_eur(fv7f(30)), "*%s*" % fmt_eur(fv6f(30))]),
    (21.7, 24.0, ["*%s* partis en frais." % fmt_eur(gapf(30))]),
]
VOF = [
    (0.25, 3.0, "Un pour cent de frais. Trente-deux mille euros envolés.", None),
    (3.1, 5.5, "Deux placements. Cent cinquante euros par mois.", None),
    (5.6, 8.0, "L'un prend un pour cent de frais.", None),
    (8.1, crossf(10), "Au début, tu ne vois rien.", None),
    (crossf(10) + 0.05, crossf(20), "Dix ans : mille quatre cents euros d'écart.", "Dix ans : mille quatre cents d'écart."),
    (crossf(20) + 0.05, 18.0, "Vingt ans : près de neuf mille.", None),
    (18.55, 21.6, "Cent quatre-vingt-trois mille, contre cent cinquante et un mille !",
     "Cent quatre-vingt-trois mille, contre cent cinquante et un !"),
    (21.7, 24.0, "Trente-deux mille euros, partis en frais.", None),
    (24.3, 25.9, "Lis les frais.", None),
    (26.0, 27.6, "Toujours.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]
LEGF = [("Sans frais (7 %)", GOLD), ("Avec 1 % de frais", RED)]


def framef(t):
    if t < 3.0:
        im = BG_NAVY.copy()
        header(im, HEADF, ease_out((t - 0.1) / 0.3))
        glow_text(im, "1 %", 540, 640, 360, RED, radius=40, strength=0.6, weight=900,
                  scale=max(0.001, ease_out_back(t / 0.55)))
        text(im, "de frais", 540, 900, 80, fill=WHITE, weight=800, alpha=ease_out((t - 0.5) / 0.4))
        text(im, "− " + fmt_eur(gapf(30)), 540, 1110, 140, fill=GOLD, weight=900,
             scale=ease_out_back((t - 0.9) / 0.5), max_w=980)
    elif t < 8.0:
        im = BG_NAVY.copy()
        header(im, HEADF)
        tt = t - 3
        text(im, "150 € / mois", 540, 480, 150, fill=WHITE, weight=900, scale=ease_out_back(tt / 0.5), max_w=980)
        text(im, "pendant 30 ans", 540, 630, 60, fill=MUTED, weight=600, alpha=ease_out((tt - 0.5) / 0.4))
        text(im, "Placement A : 0 % de frais", 540, 860, 66, fill=GOLD, weight=800,
             scale=ease_out_back((tt - 1.2) / 0.5), max_w=980)
        text(im, "Placement B : 1 % de frais", 540, 990, 66, fill=RED, weight=800,
             scale=ease_out_back((tt - 2.7) / 0.5), max_w=980)
    elif t < 18.0:
        y = yearf(t)
        yi = int(math.floor(y + 1e-9))
        im = BG_NAVY.copy()
        tint(im, clamp((t - 11) / 7) * 0.9, (255, 80, 40))
        header(im, HEADF)
        pulse = 1.0
        for my in (10, 20):
            tc = crossf(my)
            if 0 <= t - tc < 0.8:
                pulse = 1 + 0.22 * math.exp(-(t - tc) * 7)
        text(im, "ANNÉE", 540, 290, 38, fill=MUTED, weight=600)
        text(im, str(yi), 540, 395, 160, fill=WHITE, weight=900)
        text(im, "SANS FRAIS", 300, 520, 32, fill=GOLD, weight=700)
        text(im, fmt_eur(fv7f(yi)), 300, 590, 70, fill=GOLD, weight=900, max_w=460)
        text(im, "AVEC 1 %", 780, 520, 32, fill=RED, weight=700)
        text(im, fmt_eur(fv6f(yi)), 780, 590, 70, fill=RED, weight=900, max_w=460)
        glow_text(im, "écart : − " + fmt_eur(gapf(yi)), 540, 740, 84, WHITE, radius=24, strength=0.4, weight=900,
                  scale=pulse, max_w=980)
        graph(im, (0, 30), VFMAX, [(fv6f, RED, 9, 0), (fv7f, GOLD, 11, 0)], max(y, 0.01),
              [0, 10, 20, 30], "ans", legend=LEGF)
    elif t < 24.0:
        tt = t - 18
        if tt < 0.5:
            im = BG_BLACK.copy()
            text(im, "ANNÉE 30", 540, 900, 130, fill=WHITE, weight=900, alpha=ease_out(tt / 0.2))
        else:
            im = BG_GLOW.copy()
            flash(im, tt)
            text(im, "ANNÉE 30", 540, 330, 60, fill=MUTED, weight=700)
            glow_text(im, fmt_eur(fv7f(30)), 540, 470, 130, GOLD, radius=34, strength=0.9, weight=900,
                      scale=max(0.001, ease_out_back((tt - 0.5) / 0.55)), max_w=980)
            text(im, "contre " + fmt_eur(fv6f(30)), 540, 610, 70, fill=RED, weight=800,
                 alpha=ease_out((tt - 0.9) / 0.4))
            text(im, "− " + fmt_eur(gapf(30)), 540, 760, 110, fill=WHITE, weight=900,
                 scale=ease_out_back((tt - 1.6) / 0.5), max_w=980)
            draw_sparks(im, tt - 0.5, 540, 470)
            graph(im, (0, 30), VFMAX, [(fv6f, RED, 9, 0), (fv7f, GOLD, 11, 0)], 30,
                  [0, 10, 20, 30], "ans", alpha=ease_out((tt - 1.4) / 0.6), legend=LEGF)
    else:
        im = BG_NAVY.copy()
        header(im, HEADF)
        outro(im, t - 24, "Lis les frais.", "Toujours.", "arrondir tes achats = 36 599 €")
    if t >= 3.0:
        disclaimer(im, DISCF)
    draw_caps(im, t, CAPSF)
    return im.convert("RGB")


frames3.VIDEOS["frais"] = dict(frame=framef, vo=VOF, final="Le 1 pourcent qui te ruine 32318 euros.mp4",
                               shown=lambda t: int(yearf(t)) if 8 <= t < 18 else None,
                               milestones=[crossf(10), crossf(20)], down=False)
