from frames_kit import *

# Défi des 52 semaines : 1 € la semaine 1, 2 € la semaine 2 … 52 € la semaine 52 = 1 378 €/an.
# Refait chaque année, versé en fin d'année, 7 %/an composés annuellement, 30 ans.
YEAR = sum(range(1, 53))
v = lambda y: YEAR * (1.07 ** y - 1) / 0.07
put = lambda y: YEAR * y
xt, cross = make_x(0, 30)
HEAD = "LE DÉFI DES 52 SEMAINES"
assert YEAR == 1378 and round(v(10)) == 19039 and round(v(20)) == 56492 and round(v(30)) == 130167
assert put(30) == 41340


def hook(im, t):
    text(im, "1 €  2 €  3 €  …  52 €", 540, 560, 80, fill=WHITE, weight=900, scale=ease_out_back(t / 0.6), max_w=1000)
    glow_text(im, fmt_eur(v(30)), 540, 820, 150, GOLD, radius=34, strength=0.8, weight=900,
              scale=max(0.001, ease_out_back((t - 0.9) / 0.5)), max_w=1000)


def start(im, tt):
    for k, (lab, y) in enumerate((("Semaine 1 : 1 €", 400), ("Semaine 2 : 2 €", 500), ("…", 590),
                                   ("Semaine 52 : 52 €", 680))):
        text(im, lab, 540, y, 64, fill=WHITE, weight=800, alpha=ease_out((tt - 0.4 * k) / 0.3))
    text(im, "Total sur l'année", 540, 840, 60, fill=GREY, weight=700, alpha=ease_out((tt - 2.0) / 0.4))
    glow_text(im, fmt_eur(YEAR), 540, 1000, 150, GOLD, radius=30, strength=0.55, weight=900,
              scale=max(0.001, ease_out_back((tt - 2.3) / 0.5)), max_w=980)


CURVES = [(put, GREY, 8, 0), (v, GOLD, 11, 0)]
LEG = [("Ce que tu mets", GREY), ("Avec 7 %/an", GOLD)]
CAPS = [
    (0.25, 3.0, ["*1 €*, puis *2 €*, puis *3 €*…", "Ça peut faire *%s*." % fmt_eur(v(30))]),
    (3.1, 8.0, ["Semaine 52 : *52 €*.", "Total : *%s* par an." % fmt_eur(YEAR)]),
    (8.1, cross(10), ["Chaque année, placés à *7 %*…"]),
    (cross(10), cross(20), ["10 ans : *%s*" % fmt_eur(v(10))]),
    (cross(20), 18.0, ["20 ans : *%s*" % fmt_eur(v(20))]),
    (18.55, 21.0, ["30 ans : *%s*" % fmt_eur(v(30))]),
    (21.1, 24.0, ["Tu en as mis *%s*." % fmt_eur(put(30))]),
]
VO = [
    (0.25, 3.0, "Un euro, puis deux, puis trois… et ça finit à cent trente mille.",
     "Un euro, puis deux… cent trente mille."),
    (3.1, 8.0, "Une semaine un euro, la suivante deux euros, jusqu'à cinquante-deux. Mille trois cent soixante-dix-huit euros par an.",
     "Un euro de plus chaque semaine : mille trois cent soixante-dix-huit euros par an."),
    (8.1, cross(10), "Tu recommences chaque année, à sept pour cent,", "Chaque année, à sept pour cent,"),
    (cross(10) + 0.05, cross(20), "Dix ans : dix-neuf mille.", None),
    (cross(20) + 0.05, 18.0, "Vingt ans : cinquante-six mille.", None),
    (18.55, 21.0, "Trente ans : cent trente mille euros !", None),
    (21.1, 24.0, "Tu en as mis quarante et un mille.", None),
    (24.3, 25.9, "Commence cette semaine,", None),
    (26.0, 27.6, "avec un euro.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]

build("defi52", dict(
    head=HEAD, disc="Hypothèse : 1 378 €/an placés chaque fin d'année, 7 %/an, 30 ans, non garanti. Pas un conseil financier.",
    final="Defi 52 semaines 130167 euros.mp4", hook=hook, start=start, xt=xt, cross=cross,
    label="ANNÉE", val=v, sub=lambda y: "mis de côté : " + fmt_eur(put(y)),
    xr=(0, 30), vmax=v(30) * 1.04, curves=CURVES, ticks=[0, 10, 20, 30], unit="ans", legend=LEG,
    milestones=[cross(10), cross(20)], rlabel="APRÈS 30 ANS", rval=fmt_eur(v(30)),
    rsub="mis de côté : " + fmt_eur(put(30)), out1="Commence cette semaine,", out2="avec 1 €.",
    teaser="2 soirs de baby-sitting par semaine", caps=CAPS, vo=VO))
