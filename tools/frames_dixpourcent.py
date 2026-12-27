from frames_kit import *

# Règle des 10 % : 160 €/mois (10 % d'une paie de 1 600 €) de 20 à 60 ans, 7 %/an (taux mensuel 7 %/12)
PAY, M = 1600.0, 160.0
v = lambda a: fvm(M, (a - 20) * 12)
put = lambda a: M * 12 * (a - 20)
xt, cross = make_x(20, 60)
HEAD = "LA RÈGLE DES 10 %"
assert M == PAY * 0.10
assert round(v(60)) == 419970 and round(put(60)) == 76800 and round(v(40)) == 83348 and round(v(50)) == 195195


def hook(im, t):
    banknote(im, 540, 600, max(0.02, ease_out_back(t / 0.6)) * 0.9, label="1 600 €")
    glow_text(im, "10 %", 540, 900, 170, GOLD, radius=34, strength=0.8, weight=900,
              scale=max(0.001, ease_out_back((t - 0.6) / 0.5)))
    text(im, fmt_eur(v(60)), 540, 1150, 130, fill=GOLD, weight=900, scale=ease_out_back((t - 1.1) / 0.5), max_w=980)


def start(im, tt):
    text(im, "Paie : 1 600 €", 540, 480, 100, fill=WHITE, weight=900, scale=ease_out_back(tt / 0.5), max_w=980)
    text(im, "tu mets de côté", 540, 640, 64, fill=GREY, weight=800, alpha=ease_out((tt - 0.9) / 0.4))
    glow_text(im, "160 € / mois", 540, 800, 140, GOLD, radius=30, strength=0.55, weight=900,
              scale=max(0.001, ease_out_back((tt - 1.4) / 0.5)), max_w=980)
    text(im, "le reste, tu le vis", 540, 970, 64, fill=WHITE, weight=800, alpha=ease_out((tt - 2.8) / 0.4))


CURVES = [(put, GREY, 8, 20), (v, GOLD, 11, 20)]
LEG = [("Ce que tu mets", GREY), ("Ce que tu as", GOLD)]
CAPS = [
    (0.25, 3.0, ["Garder *10 %* de ta paie", "peut valoir *%s*." % fmt_eur(v(60))]),
    (3.1, 8.0, ["Sur *1 600 €*, tu gardes *160 €*.", "Le reste, tu le vis."]),
    (8.1, cross(40), ["Placés à *7 %* par an,", "pendant *40 ans*…"]),
    (cross(40), cross(50), ["40 ans : *%s*" % fmt_eur(v(40))]),
    (cross(50), 18.0, ["50 ans : *%s*" % fmt_eur(v(50))]),
    (18.55, 21.0, ["60 ans : *%s*" % fmt_eur(v(60))]),
    (21.1, 24.0, ["Tu en as mis *%s*." % fmt_eur(put(60))]),
]
VO = [
    (0.25, 3.0, "Garder dix pour cent de ta paie peut valoir quatre cent vingt mille euros.",
     "Dix pour cent de ta paie : quatre cent vingt mille euros."),
    (3.1, 8.0, "Sur mille six cents euros, tu gardes cent soixante euros. Le reste, tu le vis.", None),
    (8.1, cross(40), "Placés à sept pour cent par an, pendant quarante ans,", "À sept pour cent par an,"),
    (cross(40) + 0.05, cross(50), "Quarante ans : quatre-vingt-trois mille.", None),
    (cross(50) + 0.05, 18.0, "Cinquante ans : cent quatre-vingt-quinze mille.", "Cinquante ans : cent quatre-vingt-quinze mille."),
    (18.55, 21.0, "Soixante ans : quatre cent vingt mille euros !", None),
    (21.1, 24.0, "Tu en as mis soixante-dix-sept mille.", None),
    (24.3, 25.9, "Paie-toi en premier.", None),
    (26.0, 27.6, "Toujours.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]

build("dixpourcent", dict(
    head=HEAD, disc="Hypothèse : 160 €/mois de 20 à 60 ans, 7 %/an, non garanti. Pas un conseil financier.",
    final="Regle des 10 pourcent 419970 euros.mp4", hook=hook, start=start, xt=xt, cross=cross,
    label="ÂGE", val=v, sub=lambda a: "mis de côté : " + fmt_eur(put(a)),
    xr=(20, 60), vmax=v(60) * 1.04, curves=CURVES, ticks=[20, 40, 50, 60], unit="âge", legend=LEG,
    milestones=[cross(40), cross(50)], rlabel="À 60 ANS", rval=fmt_eur(v(60)), rsize=150,
    rsub="mis de côté : " + fmt_eur(put(60)), out1="Paie-toi en premier.", out2="Toujours.",
    teaser="Ta prime de fin d'année = 94 461 €", caps=CAPS, vo=VO))
