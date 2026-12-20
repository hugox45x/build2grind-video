from frames_kit import *

# 1 000 € placés une fois à 18 ans, 7 %/an composés annuellement, jusqu'à 65 ans (47 ans)
P = 1000.0
v = lambda a: P * 1.07 ** (a - 18)
xt, cross = make_x(18, 65, p=1.0)
HEAD = "LE CADEAU DE TES 18 ANS"
assert round(v(48)) == 7612 and round(v(58)) == 14974 and round(v(65)) == 24046


def hook(im, t):
    cake(im, 540, 560, max(0.02, ease_out_back(t / 0.6)))
    banknote(im, 540, 960, max(0.02, ease_out_back((t - 0.5) / 0.5)) * 0.8, label="1 000 €")
    text(im, fmt_eur(v(65)), 540, 1250, 150, fill=GOLD, weight=900, scale=ease_out_back((t - 1.0) / 0.5), max_w=980)


def start(im, tt):
    banknote(im, 540, 560, max(0.02, ease_out_back(tt / 0.5)) * 0.9, label="1 000 €")
    text(im, "placés une seule fois", 540, 820, 70, fill=WHITE, weight=900, alpha=ease_out((tt - 0.8) / 0.4),
         max_w=980)
    glow_text(im, "et on n'y touche plus", 540, 940, 64, GOLD, radius=24, strength=0.5, weight=900,
              scale=max(0.001, ease_out_back((tt - 2.4) / 0.5)), max_w=980)


CAPS = [
    (0.25, 3.0, ["*1 000 €* à 18 ans", "peuvent devenir *%s*." % fmt_eur(v(65))]),
    (3.1, 8.0, ["Placés *une seule fois*.", "Et on n'y touche plus."]),
    (8.1, cross(48), ["À *7 %* par an,", "ça grossit chaque année."]),
    (cross(48), cross(58), ["48 ans : *%s*" % fmt_eur(v(48))]),
    (cross(58), 18.0, ["58 ans : *%s*" % fmt_eur(v(58))]),
    (18.55, 21.6, ["65 ans : *%s*" % fmt_eur(v(65))]),
    (21.7, 24.0, ["Sans rien ajouter."]),
]
VO = [
    (0.25, 3.0, "Mille euros à dix-huit ans : vingt-quatre mille.", None),
    (3.1, 8.0, "Tu les places une seule fois. Et tu n'y touches plus.", None),
    (8.1, cross(48), "À sept pour cent par an, chaque année, ça grossit un peu plus.", "À sept pour cent par an,"),
    (cross(48) + 0.05, cross(58), "Quarante-huit ans : sept mille six cents.", "À quarante-huit ans : sept mille six cents."),
    (cross(58) + 0.05, 18.0, "Cinquante-huit ans : quinze mille.", None),
    (18.55, 21.6, "Soixante-cinq ans : vingt-quatre mille euros !", None),
    (21.7, 24.0, "Sans rien ajouter.", None),
    (24.3, 25.9, "Ton meilleur atout,", None),
    (26.0, 27.6, "c'est ton âge.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]

build("cadeau18", dict(
    head=HEAD, disc="Hypothèse : 1 000 € placés une fois à 18 ans, 7 %/an, non garanti. Pas un conseil financier.",
    final="Cadeau 18 ans 24046 euros.mp4", hook=hook, start=start, xt=xt, cross=cross,
    label="ÂGE", val=v, sub=lambda a: "placé une fois : " + fmt_eur(P),
    xr=(18, 65), vmax=v(65) * 1.04, curves=[(lambda a: P, GREY, 8, 18), (v, GOLD, 11, 18)],
    ticks=[18, 30, 48, 65], unit="âge", legend=[("Placé", GREY), ("Avec 7 %/an", GOLD)],
    milestones=[cross(48), cross(58)], rlabel="À 65 ANS", rval=fmt_eur(v(65)),
    rsub="placé : " + fmt_eur(P), out1="Ton meilleur atout,", out2="c'est ton âge.",
    teaser="Millionnaire avec 264 €/mois", caps=CAPS, vo=VO))
