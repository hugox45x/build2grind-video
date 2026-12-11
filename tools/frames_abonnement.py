import math
import frames3
from frames3 import *

PM = 15.0
fv4 = lambda y: fvm(PM, y * 12)
put4 = lambda y: PM * 12 * y
V4MAX = fv4(30) * 1.04
HEAD4 = "L'ABONNEMENT OUBLIÉ"


def year4(t):
    return 1 + 29 * clamp((t - 8) / 10) ** 1.4


def cross4(y):
    return 8 + 10 * ((y - 1) / 29) ** (1 / 1.4)


CAPS4 = [
    (0.25, 3.0, ["Cet abonnement oublié", "te coûte *%s*." % fmt_eur(fv4(30))]),
    (3.1, 5.5, ["*15 € par mois*."]),
    (5.6, 8.0, ["Ça paraît *rien*…"]),
    (8.1, cross4(10), ["Mais placés à *7 %* par an…"]),
    (cross4(10), cross4(20), ["10 ans : *%s*" % fmt_eur(fv4(10))]),
    (cross4(20), 18.0, ["20 ans : *%s*" % fmt_eur(fv4(20))]),
    (18.55, 21.6, ["30 ans : *%s*" % fmt_eur(fv4(30))]),
    (21.7, 24.0, ["Pour un abonnement *oublié*."]),
]
VO4 = [
    (0.25, 3.0, "Cet abonnement que tu n'utilises plus te coûte dix-huit mille euros.",
     "Cet abonnement oublié te coûte dix-huit mille euros."),
    (3.1, 5.5, "Quinze euros par mois.", None),
    (5.6, 8.0, "Ça paraît rien.", None),
    (8.1, cross4(10), "Mais placés à sept pour cent par an,", None),
    (cross4(10) + 0.05, cross4(20), "Dix ans : deux mille six cents.", None),
    (cross4(20) + 0.05, 18.0, "Vingt ans : sept mille huit cents.", None),
    (18.55, 21.6, "Trente ans : dix-huit mille trois cents euros !", None),
    (21.7, 24.0, "Pour un abonnement oublié.", None),
    (24.3, 25.9, "Fais le tri.", None),
    (26.0, 27.6, "Place la différence.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]
LEG4 = [("Ce que tu paies", GREY), ("Si tu plaçais", GOLD)]


def tv(im, cx, cy, s, t):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = 620 * s, 380 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=30 * s,
                        fill=(20, 22, 36, 255), outline=(200, 205, 225, 255), width=int(10 * s))
    d.rectangle([cx - 60 * s, cy + h / 2, cx + 60 * s, cy + h / 2 + 50 * s], fill=(200, 205, 225, 255))
    d.rounded_rectangle([cx - 160 * s, cy + h / 2 + 44 * s, cx + 160 * s, cy + h / 2 + 64 * s], radius=10 * s,
                        fill=(200, 205, 225, 255))
    r = 62 * s
    d.ellipse([cx - r, cy - 70 * s - r, cx + r, cy - 70 * s + r], fill=(229, 9, 20, 255))
    d.polygon([(cx - 22 * s, cy - 104 * s), (cx - 22 * s, cy - 36 * s), (cx + 34 * s, cy - 70 * s)], fill=(255, 255, 255, 255))
    gl = layer.filter(ImageFilter.GaussianBlur(40))
    gl.putalpha(gl.getchannel("A").point(lambda v: int(v * 0.3)))
    im.alpha_composite(gl)
    im.alpha_composite(layer)
    if s > 0.3:
        text(im, "Continuer à regarder ?", cx, cy + 60 * s, 46 * s, fill=WHITE, weight=800)
        text(im, "15 € / mois", cx, cy + 125 * s, 40 * s, fill=RED, weight=800)


def frame4(t):
    if t < 3.0:
        im = BG_NAVY.copy()
        header(im, HEAD4, ease_out((t - 0.1) / 0.3))
        tv(im, 540, 680, max(0.02, ease_out_back(t / 0.6)), t)
        text(im, "18 300 €", 540, 1130, 170, fill=GOLD, weight=900, scale=ease_out_back((t - 0.8) / 0.5))
    elif t < 8.0:
        im = BG_NAVY.copy()
        header(im, HEAD4)
        tt = t - 3
        text(im, "15 €", 540, 560, 240, fill=WHITE, weight=900, scale=ease_out_back(tt / 0.5))
        text(im, "par mois", 540, 740, 70, fill=MUTED, weight=600, alpha=ease_out((tt - 0.5) / 0.4))
        a = ease_out_back((tt - 2.6) / 0.5)
        text(im, "= 180 € / an", 540, 920, 100, fill=GREY, weight=900, scale=a)
        text(im, "ça paraît rien…", 540, 1080, 60, fill=MUTED, weight=700, alpha=ease_out((tt - 3.0) / 0.4))
    elif t < 18.0:
        y = year4(t)
        yi = int(math.floor(y + 1e-9))
        im = BG_NAVY.copy()
        tint(im, clamp((t - 11) / 7) * 0.9, (255, 120, 20))
        header(im, HEAD4)
        pulse = 1.0
        for my in (10, 20):
            tc = cross4(my)
            if 0 <= t - tc < 0.8:
                pulse = 1 + 0.22 * math.exp(-(t - tc) * 7)
        text(im, "ANNÉE", 540, 300, 38, fill=MUTED, weight=600)
        text(im, str(yi), 540, 410, 180, fill=WHITE, weight=900)
        glow_text(im, fmt_eur(fv4(yi)), 540, 640, 140, GOLD, radius=30, strength=0.55, weight=900,
                  scale=pulse, max_w=960 if pulse <= 1 else 1000)
        text(im, "payé : " + fmt_eur(put4(yi)), 540, 790, 46, fill=GREY, weight=700)
        graph(im, (1, 30), V4MAX, [(put4, GREY, 8, 1), (fv4, GOLD, 11, 1)], y,
              [1, 10, 20, 30], "ans", legend=LEG4)
    elif t < 24.0:
        tt = t - 18
        if tt < 0.5:
            im = BG_BLACK.copy()
            text(im, "ANNÉE 30", 540, 900, 130, fill=WHITE, weight=900, alpha=ease_out(tt / 0.2))
        else:
            im = BG_GLOW.copy()
            flash(im, tt)
            text(im, "ANNÉE 30", 540, 450, 64, fill=MUTED, weight=700)
            glow_text(im, fmt_eur(fv4(30)), 540, 650, 160, GOLD, radius=36, strength=0.9, weight=900,
                      scale=max(0.001, ease_out_back((tt - 0.5) / 0.55)), max_w=980)
            text(im, "tu as payé " + fmt_eur(put4(30)), 540, 810, 62, fill=GREY, weight=800,
                 alpha=ease_out((tt - 1.1) / 0.4))
            draw_sparks(im, tt - 0.5, 540, 650)
            graph(im, (1, 30), V4MAX, [(put4, GREY, 8, 1), (fv4, GOLD, 11, 1)], 30,
                  [1, 10, 20, 30], "ans", alpha=ease_out((tt - 1.4) / 0.6), legend=LEG4)
    else:
        im = BG_NAVY.copy()
        header(im, HEAD4)
        outro(im, t - 24, "Fais le tri.", "Place la différence.", "le 1 % qui te ruine en silence")
    if t >= 8.0:
        disclaimer(im, DISC1)
    draw_caps(im, t, CAPS4)
    return im.convert("RGB")


frames3.VIDEOS["abonnement"] = dict(frame=frame4, vo=VO4, final="L abonnement oublie coute 18300 euros.mp4",
                                    shown=lambda t: int(year4(t)) if 8 <= t < 18 else None,
                                    milestones=[cross4(10), cross4(20)], down=False)
