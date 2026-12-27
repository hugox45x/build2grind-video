from frames_kit import *

# Prime de fin d'année : 1 000 € placés chaque fin d'année, 7 %/an composés annuellement, 30 ans
P = 1000.0
v = lambda y: P * (1.07 ** y - 1) / 0.07
put = lambda y: P * y
xt, cross = make_x(0, 30)
HEAD = "LA PRIME DE FIN D'ANNÉE"
assert round(v(10)) == 13816 and round(v(20)) == 40995 and round(v(30)) == 94461 and put(30) == 30000


def hook(im, t):
    tag(im, 540, 420, ease_out_back(t / 0.4), "PRIME", GOLD)
    banknote(im, 540, 700, max(0.02, ease_out_back((t - 0.3) / 0.5)) * 0.9, label="1 000 €")
    text(im, fmt_eur(v(30)), 540, 1100, 150, fill=GOLD, weight=900, scale=ease_out_back((t - 0.9) / 0.5), max_w=980)


def start(im, tt):
    text(im, "Chaque fin d'année", 540, 460, 84, fill=WHITE, weight=900, scale=ease_out_back(tt / 0.5), max_w=980)
    glow_text(im, "1 000 €", 540, 680, 160, GOLD, radius=30, strength=0.55, weight=900,
              scale=max(0.001, ease_out_back((tt - 1.0) / 0.5)), max_w=980)
    text(im, "de côté au lieu de les dépenser", 540, 880, 56, fill=GREY, weight=800,
         alpha=ease_out((tt - 2.2) / 0.4), max_w=980)


CURVES = [(put, GREY, 8, 0), (v, GOLD, 11, 0)]
LEG = [("Primes gardées", GREY), ("Avec 7 %/an", GOLD)]
CAPS = [
    (0.25, 3.0, ["Ta prime de fin d'année", "peut valoir *%s*." % fmt_eur(v(30))]),
    (3.1, 8.0, ["*1 000 €* de côté", "à chaque fin d'année."]),
    (8.1, cross(10), ["Placés à *7 %* par an…"]),
    (cross(10), cross(20), ["10 ans : *%s*" % fmt_eur(v(10))]),
    (cross(20), 18.0, ["20 ans : *%s*" % fmt_eur(v(20))]),
    (18.55, 21.0, ["30 ans : *%s*" % fmt_eur(v(30))]),
    (21.1, 24.0, ["Tu en as mis *%s*." % fmt_eur(put(30))]),
]
VO = [
    (0.25, 3.0, "Ta prime de fin d'année : quatre-vingt-quatorze mille euros.",
     "Ta prime : quatre-vingt-quatorze mille euros."),
    (3.1, 8.0, "Chaque fin d'année, tu mets mille euros de côté au lieu de les dépenser.", None),
    (8.1, cross(10), "Placés à sept pour cent par an,", None),
    (cross(10) + 0.05, cross(20), "Dix ans : quatorze mille.", None),
    (cross(20) + 0.05, 18.0, "Vingt ans : quarante et un mille.", None),
    (18.55, 21.0, "Trente ans : quatre-vingt-quatorze mille euros !", None),
    (21.1, 24.0, "Tu en as mis trente mille.", None),
    (24.3, 25.9, "Le bonus d'aujourd'hui,", None),
    (26.0, 27.6, "c'est ta liberté demain.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]

build("prime", dict(
    head=HEAD, disc="Hypothèse : 1 000 € placés chaque fin d'année, 7 %/an, 30 ans, non garanti. Pas un conseil financier.",
    final="Prime de fin d annee 94461 euros.mp4", hook=hook, start=start, xt=xt, cross=cross,
    label="ANNÉE", val=v, sub=lambda y: "primes gardées : " + fmt_eur(put(y)),
    xr=(0, 30), vmax=v(30) * 1.04, curves=CURVES, ticks=[0, 10, 20, 30], unit="ans", legend=LEG,
    milestones=[cross(10), cross(20)], rlabel="APRÈS 30 ANS", rval=fmt_eur(v(30)),
    rsub="primes gardées : " + fmt_eur(put(30)), out1="Le bonus d'aujourd'hui,", out2="c'est ta liberté demain.",
    teaser="Le défi des 52 semaines", caps=CAPS, vo=VO))
