import math
import frames3
from frames3 import *

# Garder son téléphone 3 ans au lieu de 1 : ≈ 600 €/an d'écart (hypothèse) = 50 €/mois, 7 %/an, 30 ans
PMS = 50.0
fvs = lambda y: fvm(PMS, y * 12)
puts = lambda y: PMS * 12 * y
VSMAX = fvs(30) * 1.04
HEADS = "LE PRIX DE LA NOUVEAUTÉ"
DISCS = "Hypothèse : 600 €/an d'écart, 7 %/an, non garanti. Pas un conseil financier."


def years_(t):
    return 1 + 29 * clamp((t - 8) / 10) ** 1.4


def crosss(y):
    return 8 + 10 * ((y - 1) / 29) ** (1 / 1.4)


CAPSS = [
    (0.25, 3.0, ["Un téléphone neuf chaque année", "te coûte *%s*." % fmt_eur(fvs(30))]),
    (3.1, 5.5, ["Le garder *3 ans* au lieu d'*1*…"]),
    (5.6, 8.0, ["≈ *50 € par mois* économisés."]),
    (8.1, crosss(10), ["Placés à *7 %* par an…"]),
    (crosss(10), crosss(20), ["10 ans : *%s*" % fmt_eur(fvs(10))]),
    (crosss(20), 18.0, ["20 ans : *%s*" % fmt_eur(fvs(20))]),
    (18.55, 21.6, ["30 ans : *%s*" % fmt_eur(fvs(30))]),
    (21.7, 24.0, ["Pour un téléphone *moins récent*."]),
]
VOS = [
    (0.25, 3.0, "Un téléphone neuf chaque année te coûte soixante et un mille euros.",
     "Un téléphone neuf par an : soixante et un mille euros."),
    (3.1, 5.5, "Le garder trois ans au lieu d'un,", None),
    (5.6, 8.0, "c'est environ cinquante euros par mois.", None),
    (8.1, crosss(10), "Placés à sept pour cent par an,", None),
    (crosss(10) + 0.05, crosss(20), "Dix ans : huit mille sept cents.", None),
    (crosss(20) + 0.05, 18.0, "Vingt ans : vingt-six mille.", None),
    (18.55, 21.6, "Trente ans : soixante et un mille euros !", None),
    (21.7, 24.0, "Pour un téléphone un peu moins récent.", None),
    (24.3, 25.9, "Le dernier modèle", None),
    (26.0, 27.6, "coûte plus que son prix.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]
LEGS = [("Économisé", GREY), ("Si tu le places", GOLD)]


def phone(im, cx, cy, s):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = 300 * s, 600 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=48 * s,
                        fill=(25, 28, 40, 255), outline=(200, 205, 225, 255), width=int(10 * s))
    d.rounded_rectangle([cx - w / 2 + 22 * s, cy - h / 2 + 60 * s, cx + w / 2 - 22 * s, cy + h / 2 - 40 * s],
                        radius=20 * s, fill=(60, 110, 200, 255))
    d.rounded_rectangle([cx - 45 * s, cy - h / 2 + 22 * s, cx + 45 * s, cy - h / 2 + 40 * s], radius=9 * s,
                        fill=(200, 205, 225, 255))
    gl = layer.filter(ImageFilter.GaussianBlur(40))
    gl.putalpha(gl.getchannel("A").point(lambda v: int(v * 0.3)))
    im.alpha_composite(gl)
    im.alpha_composite(layer)


def tag(im, cx, cy, s, label, col):
    if s <= 0.02:
        return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f = font(54 * s, 900)
    w = f.getlength(label) + 60 * s
    ImageDraw.Draw(layer).rounded_rectangle([cx - w / 2, cy - 45 * s, cx + w / 2, cy + 45 * s], radius=20 * s,
                                            fill=col + (255,))
    im.alpha_composite(layer)
    text(im, label, cx, cy, 54 * s, fill=(20, 20, 40), weight=900)


def frames_(t):
    if t < 3.0:
        im = BG_NAVY.copy()
        header(im, HEADS, ease_out((t - 0.1) / 0.3))
        phone(im, 540, 660, max(0.02, ease_out_back(t / 0.6)))
        tag(im, 720, 430, ease_out_back((t - 0.5) / 0.4), "NEUF", RED)
        text(im, fmt_eur(fvs(30)), 540, 1150, 160, fill=GOLD, weight=900, scale=ease_out_back((t - 0.9) / 0.5),
             max_w=980)
    elif t < 8.0:
        im = BG_NAVY.copy()
        header(im, HEADS)
        tt = t - 3
        text(im, "1 an", 270, 520, 120, fill=RED, weight=900, scale=ease_out_back(tt / 0.5))
        text(im, "VS", 540, 520, 60, fill=MUTED, weight=800, alpha=ease_out((tt - 0.4) / 0.3))
        text(im, "3 ans", 810, 520, 120, fill=WHITE, weight=900, scale=ease_out_back((tt - 0.7) / 0.5))
        text(im, "≈ 600 € / an d'écart", 540, 760, 74, fill=GREY, weight=800, scale=ease_out_back((tt - 2.3) / 0.5),
             max_w=980)
        glow_text(im, "= 50 € / mois", 540, 930, 130, GOLD, radius=30, strength=0.55, weight=900,
                  scale=max(0.001, ease_out_back((tt - 2.8) / 0.5)), max_w=980)
    elif t < 18.0:
        y = years_(t)
        yi = int(math.floor(y + 1e-9))
        im = BG_NAVY.copy()
        tint(im, clamp((t - 11) / 7) * 0.9, (255, 120, 20))
        header(im, HEADS)
        pulse = 1.0
        for my in (10, 20):
            tc = crosss(my)
            if 0 <= t - tc < 0.8:
                pulse = 1 + 0.22 * math.exp(-(t - tc) * 7)
        text(im, "ANNÉE", 540, 300, 38, fill=MUTED, weight=600)
        text(im, str(yi), 540, 410, 180, fill=WHITE, weight=900)
        glow_text(im, fmt_eur(fvs(yi)), 540, 640, 140, GOLD, radius=30, strength=0.55, weight=900,
                  scale=pulse, max_w=960 if pulse <= 1 else 1000)
        text(im, "économisé : " + fmt_eur(puts(yi)), 540, 790, 46, fill=GREY, weight=700)
        graph(im, (1, 30), VSMAX, [(puts, GREY, 8, 1), (fvs, GOLD, 11, 1)], y,
              [1, 10, 20, 30], "ans", legend=LEGS)
    elif t < 24.0:
        tt = t - 18
        if tt < 0.5:
            im = BG_BLACK.copy()
            text(im, "ANNÉE 30", 540, 900, 130, fill=WHITE, weight=900, alpha=ease_out(tt / 0.2))
        else:
            im = BG_GLOW.copy()
            flash(im, tt)
            text(im, "ANNÉE 30", 540, 450, 64, fill=MUTED, weight=700)
            glow_text(im, fmt_eur(fvs(30)), 540, 650, 160, GOLD, radius=36, strength=0.9, weight=900,
                      scale=max(0.001, ease_out_back((tt - 0.5) / 0.55)), max_w=980)
            text(im, "économisé : " + fmt_eur(puts(30)), 540, 810, 62, fill=GREY, weight=800,
                 alpha=ease_out((tt - 1.1) / 0.4))
            draw_sparks(im, tt - 0.5, 540, 650)
            graph(im, (1, 30), VSMAX, [(puts, GREY, 8, 1), (fvs, GOLD, 11, 1)], 30,
                  [1, 10, 20, 30], "ans", alpha=ease_out((tt - 1.4) / 0.6), legend=LEGS)
    else:
        im = BG_NAVY.copy()
        header(im, HEADS)
        outro(im, t - 24, "Le dernier modèle", "coûte plus que son prix.", "ton Uber Eats du vendredi = 132 164 €")
    if t >= 3.0:
        disclaimer(im, DISCS)
    draw_caps(im, t, CAPSS)
    return im.convert("RGB")


frames3.VIDEOS["smartphone"] = dict(frame=frames_, vo=VOS, final="Changer de smartphone 60999 euros.mp4",
                                    shown=lambda t: int(years_(t)) if 8 <= t < 18 else None,
                                    milestones=[crosss(10), crosss(20)], down=False)
