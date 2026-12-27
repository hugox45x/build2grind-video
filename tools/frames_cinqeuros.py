from frames_kit import *

# 5 €/jour = 1 825 €/an = 152,08 €/mois, placés chaque mois à 7 %/an (taux mensuel 7 %/12) pendant 30 ans
DAY = 5.0
M = DAY * 365 / 12
v = lambda y: fvm(M, y * 12)
put = lambda y: DAY * 365 * y
xt, cross = make_x(0, 30)
HEAD = "LA RÉSOLUTION À 5 €"
assert round(v(30)) == 185537 and put(30) == 54750
assert round(v(10)) == 26323 and round(v(20)) == 79224


def hook(im, t):
    glow_text(im, "5 € / jour", 540, 600, 160, WHITE, radius=30, strength=0.5, weight=900,
              scale=max(0.001, ease_out_back(t / 0.6)), max_w=1000)
    text(im, fmt_eur(v(30)), 540, 860, 150, fill=GOLD, weight=900, scale=ease_out_back((t - 0.9) / 0.5), max_w=980)


def start(im, tt):
    text(im, "5 € par jour", 540, 460, 100, fill=WHITE, weight=900, scale=ease_out_back(tt / 0.5))
    text(im, "= 1 825 € par an", 540, 620, 80, fill=GREY, weight=800, alpha=ease_out((tt - 1.0) / 0.4))
    glow_text(im, "≈ 152 € / mois", 540, 800, 130, GOLD, radius=30, strength=0.55, weight=900,
              scale=max(0.001, ease_out_back((tt - 2.0) / 0.5)), max_w=980)


CURVES = [(put, GREY, 8, 0), (v, GOLD, 11, 0)]
LEG = [("Ce que tu mets", GREY), ("Avec 7 %/an", GOLD)]
CAPS = [
    (0.25, 3.0, ["*5 €* par jour", "peuvent valoir *%s*." % fmt_eur(v(30))]),
    (3.1, 8.0, ["*5 €* par jour = *1 825 €* par an,", "environ *152 €* par mois."]),
    (8.1, cross(10), ["Placés à *7 %* par an…"]),
    (cross(10), cross(20), ["10 ans : *%s*" % fmt_eur(v(10))]),
    (cross(20), 18.0, ["20 ans : *%s*" % fmt_eur(v(20))]),
    (18.55, 21.0, ["30 ans : *%s*" % fmt_eur(v(30))]),
    (21.1, 24.0, ["Tu en as mis *%s*." % fmt_eur(put(30))]),
]
VO = [
    (0.25, 3.0, "Cinq euros par jour : cent quatre-vingt-cinq mille euros.",
     "Cinq euros par jour : cent quatre-vingt-cinq mille."),
    (3.1, 8.0, "Cinq euros par jour, c'est mille huit cent vingt-cinq euros par an. Environ cent cinquante par mois.",
     "Cinq euros par jour, c'est environ cent cinquante euros par mois."),
    (8.1, cross(10), "Placés à sept pour cent par an,", None),
    (cross(10) + 0.05, cross(20), "Dix ans : vingt-six mille.", None),
    (cross(20) + 0.05, 18.0, "Vingt ans : soixante-dix-neuf mille.", None),
    (18.55, 21.0, "Trente ans : cent quatre-vingt-cinq mille euros !", None),
    (21.1, 24.0, "Tu en as mis cinquante-cinq mille.", None),
    (24.3, 25.9, "Une petite résolution,", None),
    (26.0, 27.6, "un grand résultat.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]

build("cinqeuros", dict(
    head=HEAD, disc="Hypothèse : 5 €/jour placés chaque mois, 7 %/an, 30 ans, non garanti. Pas un conseil financier.",
    final="5 euros par jour 185537 euros.mp4", hook=hook, start=start, xt=xt, cross=cross,
    label="ANNÉE", val=v, sub=lambda y: "mis de côté : " + fmt_eur(put(y)),
    xr=(0, 30), vmax=v(30) * 1.04, curves=CURVES, ticks=[0, 10, 20, 30], unit="ans", legend=LEG,
    milestones=[cross(10), cross(20)], rlabel="APRÈS 30 ANS", rval=fmt_eur(v(30)),
    rsub="mis de côté : " + fmt_eur(put(30)), out1="Une petite résolution,", out2="un grand résultat.",
    teaser="Ton forfait mobile trop cher = 30 499 €", caps=CAPS, vo=VO))
