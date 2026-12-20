from frames_kit import *

# Voiture neuve vs occasion : 15 000 € d'écart (hypothèse) placés une fois, 7 %/an composés annuellement, 30 ans
GAP = 15000.0
v = lambda y: GAP * 1.07 ** y
xt, cross = make_x(0, 30)
HEAD = "LE VRAI PRIX DU NEUF"
assert round(v(30)) == 114184 and round(v(10)) == 29507 and round(v(20)) == 58045


def hook(im, t):
    car(im, 540, 700, max(0.02, ease_out_back(t / 0.6)))
    tag(im, 760, 440, ease_out_back((t - 0.5) / 0.4), "NEUVE", GOLD)
    text(im, fmt_eur(v(30)), 540, 1150, 160, fill=GOLD, weight=900, scale=ease_out_back((t - 0.9) / 0.5), max_w=980)


def start(im, tt):
    text(im, "Neuve", 540, 400, 110, fill=RED, weight=900, scale=ease_out_back(tt / 0.5))
    text(im, "VS", 540, 520, 60, fill=MUTED, weight=800, alpha=ease_out((tt - 0.4) / 0.3))
    text(im, "Occasion", 540, 640, 110, fill=WHITE, weight=900, scale=ease_out_back((tt - 0.7) / 0.5))
    text(im, "écart supposé", 540, 800, 60, fill=GREY, weight=700, alpha=ease_out((tt - 1.6) / 0.4))
    glow_text(im, fmt_eur(GAP), 540, 980, 150, GOLD, radius=30, strength=0.55, weight=900,
              scale=max(0.001, ease_out_back((tt - 2.0) / 0.5)), max_w=980)


CAPS = [
    (0.25, 3.0, ["Acheter neuf plutôt qu'occasion", "peut te coûter *%s*." % fmt_eur(v(30))]),
    (3.1, 8.0, ["Disons *%s* d'écart." % fmt_eur(GAP)]),
    (8.1, cross(10), ["Placés une fois à *7 %* par an…"]),
    (cross(10), cross(20), ["10 ans : *%s*" % fmt_eur(v(10))]),
    (cross(20), 18.0, ["20 ans : *%s*" % fmt_eur(v(20))]),
    (18.55, 21.6, ["30 ans : *%s*" % fmt_eur(v(30))]),
    (21.7, 24.0, ["Sans rien ajouter."]),
]
VO = [
    (0.25, 3.0, "Acheter neuf plutôt qu'occasion peut te coûter cent quatorze mille euros.",
     "Acheter neuf peut te coûter cent quatorze mille euros."),
    (3.1, 8.0, "Disons quinze mille euros d'écart entre la neuve et l'occasion.", None),
    (8.1, cross(10), "Placés une fois, à sept pour cent par an,", None),
    (cross(10) + 0.05, cross(20), "Dix ans : vingt-neuf mille cinq cents.", "Dix ans : vingt-neuf mille."),
    (cross(20) + 0.05, 18.0, "Vingt ans : cinquante-huit mille.", None),
    (18.55, 21.6, "Trente ans : cent quatorze mille euros !", None),
    (21.7, 24.0, "Sans rien ajouter.", None),
    (24.3, 25.9, "Une voiture perd de la valeur.", None),
    (26.0, 27.6, "Ton argent peut en gagner.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]

build("voiture", dict(
    head=HEAD, disc="Hypothèse : 15 000 € d'écart placés une fois, 7 %/an, non garanti. Pas un conseil financier.",
    final="Voiture neuve 114184 euros.mp4", hook=hook, start=start, xt=xt, cross=cross,
    label="ANNÉE", val=v, sub=lambda y: "placé une fois : " + fmt_eur(GAP),
    xr=(0, 30), vmax=v(30) * 1.04, curves=[(lambda y: GAP, GREY, 8, 0), (v, GOLD, 11, 0)],
    ticks=[0, 10, 20, 30], unit="ans", legend=[("Écart placé", GREY), ("Avec 7 %/an", GOLD)],
    milestones=[cross(10), cross(20)], rlabel="ANNÉE 30", rval=fmt_eur(v(30)),
    rsub="placé : " + fmt_eur(GAP), out1="Une voiture perd de la valeur.", out2="Ton argent peut en gagner.",
    teaser="1 000 € à 18 ans = 24 046 €", caps=CAPS, vo=VO))
