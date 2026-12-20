from frames_kit import *

# 264 €/mois de 20 à 65 ans à 7 %/an (taux mensuel 7 %/12, comme les autres Shorts) ; départ à 30 ans : 555 €/mois
M20, M30 = 264.0, 555.0
v = lambda a: fvm(M20, (a - 20) * 12)
put = lambda a: M20 * 12 * (a - 20)
v30 = fvm(M30, 35 * 12)
xt, cross = make_x(20, 65)
HEAD = "OBJECTIF MILLION"
assert round(v(65)) == 1001245 and round(v30) == 999585 and M30 / M20 > 2
assert round(v(40)) == 137525 and round(v(50)) == 322072


def hook(im, t):
    glow_text(im, "1 000 000 €", 540, 640, 170, GOLD, radius=36, strength=0.8, weight=900,
              scale=max(0.001, ease_out_back(t / 0.6)), max_w=1000)
    text(im, "avec 264 € / mois", 540, 900, 90, fill=WHITE, weight=900, scale=ease_out_back((t - 0.8) / 0.5),
         max_w=980)


def start(im, tt):
    text(im, "Tu as 20 ans", 540, 520, 110, fill=WHITE, weight=900, scale=ease_out_back(tt / 0.5), max_w=980)
    glow_text(im, "264 € / mois", 540, 760, 140, GOLD, radius=30, strength=0.55, weight=900,
              scale=max(0.001, ease_out_back((tt - 1.6) / 0.5)), max_w=980)
    text(im, "jusqu'à 65 ans", 540, 930, 70, fill=GREY, weight=800, alpha=ease_out((tt - 2.4) / 0.4))


def rextra(im, tt):
    a = ease_out((tt - 3.0) / 0.4)
    if a <= 0:
        graph(im, (20, 65), v(65) * 1.04, CURVES, 65, [20, 40, 50, 65], "âge", alpha=ease_out((tt - 1.4) / 0.6),
              legend=LEG)
        return
    text(im, "Départ à 30 ans ?", 540, 1030, 80, fill=WHITE, weight=900, alpha=a)
    glow_text(im, "%s / mois" % fmt_eur(M30), 540, 1180, 120, RED, radius=26, strength=0.5, weight=900,
              scale=max(0.001, ease_out_back((tt - 3.3) / 0.5)), max_w=980)
    text(im, "(%s à 65 ans)" % fmt_eur(v30), 540, 1320, 46, fill=GREY, weight=700, alpha=ease_out((tt - 3.8) / 0.4))


CURVES = [(put, GREY, 8, 20), (v, GOLD, 11, 20)]
LEG = [("Versé", GREY), ("Avec 7 %/an", GOLD)]
CAPS = [
    (0.25, 3.0, ["Devenir *millionnaire*", "avec *264 € par mois*."]),
    (3.1, 8.0, ["*20 ans*, *264 €* placés", "chaque mois."]),
    (8.1, cross(40), ["À *7 %* par an, pendant *45 ans*…"]),
    (cross(40), cross(50), ["40 ans : *%s*" % fmt_eur(v(40))]),
    (cross(50), 18.0, ["50 ans : *%s*" % fmt_eur(v(50))]),
    (18.55, 21.0, ["65 ans : *%s*" % fmt_eur(v(65))]),
    (21.1, 24.0, ["Départ à 30 ans ?", "*%s par mois*." % fmt_eur(M30)]),
]
VO = [
    (0.25, 3.0, "Devenir millionnaire avec deux cent soixante-quatre euros par mois.", None),
    (3.1, 8.0, "Tu as vingt ans. Tu places deux cent soixante-quatre euros par mois.", None),
    (8.1, cross(40), "À sept pour cent par an, pendant quarante-cinq ans,", "À sept pour cent par an,"),
    (cross(40) + 0.05, cross(50), "Quarante ans : cent trente-sept mille.", None),
    (cross(50) + 0.05, 18.0, "Cinquante ans : trois cent vingt-deux mille.", None),
    (18.55, 21.0, "Soixante-cinq ans : un million !", None),
    (21.1, 24.0, "Et si tu commences à trente ans ? Plus du double.", "À trente ans ? Plus du double."),
    (24.3, 25.9, "Le temps vaut", None),
    (26.0, 27.6, "plus que l'argent.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]

build("millionnaire", dict(
    head=HEAD, disc="Hypothèse : 7 %/an, de 20 à 65 ans, non garanti. Pas un conseil financier.",
    final="Millionnaire 264 euros par mois.mp4", hook=hook, start=start, xt=xt, cross=cross,
    label="ÂGE", val=v, sub=lambda a: "versé : " + fmt_eur(put(a)),
    xr=(20, 65), vmax=v(65) * 1.04, curves=CURVES, ticks=[20, 40, 50, 65], unit="âge", legend=LEG,
    milestones=[cross(40), cross(50)], rlabel="À 65 ANS", rval=fmt_eur(v(65)), rsize=150,
    rsub="versé : " + fmt_eur(put(65)), rextra=rextra, out1="Le temps vaut", out2="plus que l'argent.",
    teaser="La légende de l'échiquier", caps=CAPS, vo=VO))
