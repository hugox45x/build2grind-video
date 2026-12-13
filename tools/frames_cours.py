import math
import frames3
from frames3 import *

# Angle « gagner de l'argent concrètement » : cours particuliers pendant les études.
# Fourchette étudiant primaire/collège : 15 à 20 €/h (tarifs 2026 affichés par Pass-Éducation).
# Hypothèse basse : 15 €/h, 2 h/semaine, 36 semaines/an (année scolaire) pendant 5 ans,
# chaque gain placé à 7 %/an (capitalisation mensuelle), puis on n'y touche plus jusqu'à l'année 30.
RATE_C, HOURS_C, WEEKS_C, YEARS_C = 15, 2, 36, 5
YEAR_EARN_C = RATE_C * HOURS_C * WEEKS_C          # 1 080 €/an
PMC = YEAR_EARN_C / 12                            # 90 €/mois
V5C = fvm(PMC, YEARS_C * 12)


def fvc(y):
    if y <= YEARS_C:
        return fvm(PMC, y * 12)
    return V5C * (1 + R) ** ((y - YEARS_C) * 12)


earnc = lambda y: YEAR_EARN_C * min(y, YEARS_C)
VCMAX = fvc(30) * 1.04
HEADC = "COURS PARTICULIERS"
DISCC = "Hypothèse : 15 €/h, 2 h/sem., 36 sem./an, 7 %/an, non garanti. Revenus à déclarer. Pas un conseil financier."


def yearc(t):
    return 1 + 29 * clamp((t - 8) / 10) ** 1.4


def crossc(y):
    return 8 + 10 * ((y - 1) / 29) ** (1 / 1.4)


CAPSC = [
    (0.25, 3.0, ["Donner des cours, étudiant :", "*15 à 20 €* de l'heure."]),
    (3.1, 5.5, ["*2 h* par semaine à *15 €*."]),
    (5.6, 8.0, ["= *%s* par an." % fmt_eur(YEAR_EARN_C)]),
    (8.1, 11.0, ["Tu le fais *5 ans*,", "pendant tes études."]),
    (11.1, 14.5, ["Tu places tout à *7 %* par an."]),
    (14.6, 18.0, ["Puis tu arrêtes.", "Tu *n'y touches plus*."]),
    (18.55, 21.6, ["30 ans plus tard :", "*%s*" % fmt_eur(fvc(30))]),
    (21.7, 24.0, ["Avec *%s* de cours." % fmt_eur(earnc(30))]),
]
VOC = [
    (0.25, 3.0, "Donner des cours quand on est étudiant : quinze à vingt euros de l'heure.",
     "Cours particuliers : quinze à vingt euros de l'heure."),
    (3.1, 5.5, "Deux heures par semaine, à quinze euros.", None),
    (5.6, 8.0, "Ça fait mille quatre-vingts euros par an.", None),
    (8.1, 11.0, "Tu le fais cinq ans, pendant tes études.", None),
    (11.1, 14.5, "Tu places tout à sept pour cent par an.", None),
    (14.6, 18.0, "Puis tu arrêtes. Et tu n'y touches plus.", None),
    (18.55, 21.6, "Trente ans plus tard : près de trente-sept mille euros !",
     "Trente ans plus tard : trente-sept mille euros !"),
    (21.7, 24.0, "Avec cinq mille quatre cents euros de cours.", None),
    (24.3, 25.9, "Ton temps libre", None),
    (26.0, 27.6, "a un prix.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]
LEGC = [("Ce que tu gagnes", GREY), ("Si tu le places", GOLD)]


def board(im, cx, cy, s):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = 640 * s, 400 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=18 * s,
                        fill=(28, 70, 52, 255), outline=(150, 105, 60, 255), width=int(18 * s))
    d.line([(cx - 220 * s, cy + 60 * s), (cx - 40 * s, cy + 60 * s)], fill=(230, 235, 230, 200), width=int(8 * s))
    d.line([(cx + 20 * s, cy + 60 * s), (cx + 200 * s, cy + 60 * s)], fill=(230, 235, 230, 200), width=int(8 * s))
    im.alpha_composite(layer)
    if s > 0.3:
        text(im, "2 h × 15 €", cx, cy - 40 * s, 88 * s, fill=(240, 245, 240), weight=800)


def framec(t):
    if t < 3.0:
        im = BG_NAVY.copy()
        header(im, HEADC, ease_out((t - 0.1) / 0.3))
        board(im, 540, 620, max(0.02, ease_out_back(t / 0.6)))
        glow_text(im, "15 – 20 € / h", 540, 1000, 130, GOLD, radius=30, strength=0.6, weight=900,
                  scale=max(0.001, ease_out_back((t - 0.8) / 0.5)), max_w=980)
        text(im, "tarif étudiant (primaire, collège)", 540, 1130, 48, fill=MUTED, weight=600,
             alpha=ease_out((t - 1.3) / 0.4), max_w=980)
    elif t < 8.0:
        im = BG_NAVY.copy()
        header(im, HEADC)
        tt = t - 3
        text(im, "2 h / semaine", 540, 470, 130, fill=WHITE, weight=900, scale=ease_out_back(tt / 0.5), max_w=980)
        text(im, "à 15 € de l'heure", 540, 610, 64, fill=MUTED, weight=700, alpha=ease_out((tt - 0.5) / 0.4))
        text(im, "36 semaines (année scolaire)", 540, 720, 48, fill=MUTED, weight=600, alpha=ease_out((tt - 1.0) / 0.4))
        glow_text(im, "= " + fmt_eur(YEAR_EARN_C) + " / an", 540, 920, 130, GOLD, radius=30, strength=0.55,
                  weight=900, scale=max(0.001, ease_out_back((tt - 2.6) / 0.5)), max_w=980)
    elif t < 18.0:
        y = yearc(t)
        yi = int(math.floor(y + 1e-9))
        im = BG_NAVY.copy()
        tint(im, clamp((t - 11) / 7) * 0.9, (255, 120, 20))
        header(im, HEADC)
        tc5 = crossc(YEARS_C + 1)
        pulse = 1 + 0.22 * math.exp(-(t - tc5) * 7) if 0 <= t - tc5 < 0.8 else 1.0
        text(im, "ANNÉE", 540, 300, 38, fill=MUTED, weight=600)
        text(im, str(yi), 540, 410, 180, fill=WHITE, weight=900)
        glow_text(im, fmt_eur(fvc(yi)), 540, 640, 140, GOLD, radius=30, strength=0.55, weight=900,
                  scale=pulse, max_w=960 if pulse <= 1 else 1000)
        if yi <= YEARS_C:
            text(im, "tu donnes des cours · gagné : " + fmt_eur(earnc(yi)), 540, 790, 44, fill=GREY, weight=700,
                 max_w=980)
        else:
            text(im, "STOP · tu n'ajoutes plus rien", 540, 790, 46, fill=WHITE, weight=800,
                 scale=ease_out_back((t - tc5) / 0.4), max_w=980)
        graph(im, (1, 30), VCMAX, [(earnc, GREY, 8, 1), (fvc, GOLD, 11, 1)], y,
              [1, 5, 10, 20, 30], "ans", legend=LEGC)
    elif t < 24.0:
        tt = t - 18
        if tt < 0.5:
            im = BG_BLACK.copy()
            text(im, "ANNÉE 30", 540, 900, 130, fill=WHITE, weight=900, alpha=ease_out(tt / 0.2))
        else:
            im = BG_GLOW.copy()
            flash(im, tt)
            text(im, "ANNÉE 30", 540, 450, 64, fill=MUTED, weight=700)
            glow_text(im, fmt_eur(fvc(30)), 540, 650, 160, GOLD, radius=36, strength=0.9, weight=900,
                      scale=max(0.001, ease_out_back((tt - 0.5) / 0.55)), max_w=980)
            text(im, "tu as gagné " + fmt_eur(earnc(30)) + " en cours", 540, 810, 58, fill=GREY, weight=800,
                 alpha=ease_out((tt - 1.1) / 0.4), max_w=980)
            draw_sparks(im, tt - 0.5, 540, 650)
            graph(im, (1, 30), VCMAX, [(earnc, GREY, 8, 1), (fvc, GOLD, 11, 1)], 30,
                  [1, 5, 10, 20, 30], "ans", alpha=ease_out((tt - 1.4) / 0.6), legend=LEGC)
    else:
        im = BG_NAVY.copy()
        header(im, HEADC)
        outro(im, t - 24, "Ton temps libre", "a un prix.", "ton smartphone te coûte 60 999 €")
    if t >= 3.0:
        disclaimer(im, DISCC)
    draw_caps(im, t, CAPSC)
    return im.convert("RGB")


frames3.VIDEOS["cours"] = dict(frame=framec, vo=VOC, final="2h de cours par semaine 36891 euros.mp4",
                               shown=lambda t: int(yearc(t)) if 8 <= t < 18 else None,
                               milestones=[crossc(YEARS_C + 1)], down=False)
