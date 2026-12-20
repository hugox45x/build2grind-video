from frames_kit import *

# Légende de l'échiquier : case n = 2^(n-1) grains de riz (calcul exact en entiers)
g = lambda n: 2 ** (int(n) - 1)
gf = lambda n: 2.0 ** (n - 1)
fmtg = lambda v: f"{int(v):,}".replace(",", " ")
xt, cross = make_x(6, 63, p=1.0)
HEAD = "LA LÉGENDE DE L'ÉCHIQUIER"
assert g(20) == 524288 and g(40) == 549755813888 and g(64) == 9223372036854775808
assert sum(g(n) for n in range(1, 65)) == 18446744073709551615


def hook(im, t):
    board(im, 540, 640, 640, lit=1 if t > 0.9 else 0, s=max(0.02, ease_out_back(t / 0.6)))
    text(im, "1 grain de riz", 540, 1110, 90, fill=GOLD, weight=900, scale=ease_out_back((t - 0.9) / 0.5),
         max_w=980)


SEQ = [1, 2, 4, 8, 16]


def start(im, tt):
    k = min(5, 1 + int(tt / 0.9))
    board(im, 540, 560, 600, lit=k)
    s = "  ".join(str(x) for x in SEQ[:k]) + ("…" if k == 5 else "")
    glow_text(im, s, 540, 1000, 110, GOLD, radius=26, strength=0.5, weight=900, max_w=980)
    text(im, "grains par case", 540, 1130, 52, fill=GREY, weight=700)


def rextra(im, tt):
    graph(im, (1, 64), gf(64) * 1.04, [(gf, GOLD, 11, 1)], 64, [1, 20, 40, 64], "case",
          alpha=ease_out((tt - 1.4) / 0.6))


CAPS = [
    (0.25, 3.0, ["*Un grain de riz*", "a ruiné un roi."]),
    (3.1, 8.0, ["*1* grain, puis *2*, puis *4*, *8*…"]),
    (8.1, cross(20), ["Chaque case *double*."]),
    (cross(20), cross(40), ["Case 20 : *%s*" % fmtg(g(20))]),
    (cross(40), 18.0, ["Case 40 : *%s*" % fmtg(g(40))]),
    (18.55, 21.6, ["Case 64 : plus de", "*9 milliards de milliards*"]),
    (21.7, 24.0, ["Le roi n'a jamais pu payer."]),
]
VO = [
    (0.25, 3.0, "Un grain de riz a ruiné un roi.", None),
    (3.1, 8.0, "Un grain sur la première case. Deux sur la deuxième. Puis quatre, huit,", None),
    (8.1, cross(20), "Chaque case double.", None),
    (cross(20) + 0.05, cross(40), "Case vingt : plus d'un demi-million.", None),
    (cross(40) + 0.05, 18.0, "Case quarante : plus de cinq cents milliards.", None),
    (18.55, 21.6, "Case soixante-quatre : plus de neuf milliards de milliards !",
     "Neuf milliards de milliards !"),
    (21.7, 24.0, "Le roi n'a jamais pu payer.", None),
    (24.3, 25.9, "Doubler, c'est lent,", None),
    (26.0, 27.6, "puis c'est infini.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]

build("echiquier", dict(
    head=HEAD, disc="Légende : 1 grain, puis 2 fois plus à chaque case. Calcul exact. Pas un conseil financier.",
    final="Legende de l echiquier.mp4", hook=hook, start=start, xt=xt, cross=cross,
    label="CASE", val=g, fmt=fmtg, sub=lambda n: "grains sur cette case",
    xr=(1, 64), vmax=gf(64) * 1.04, curves=[(gf, GOLD, 11, 1)], ticks=[1, 20, 40, 64], unit="case",
    milestones=[cross(20), cross(40)], rlabel="CASE 64", rval=fmtg(g(64)), rsize=120,
    rsub="grains de riz", rextra=rextra, out1="Doubler, c'est lent…", out2="puis c'est infini.",
    teaser="Épargne 10 % de ta paie = 419 970 €", caps=CAPS, vo=VO))
