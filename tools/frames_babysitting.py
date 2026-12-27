from frames_kit import *

# Angle « gagner de l'argent concrètement » : baby-sitting.
# Fourchette 2026 : 9 à 12 €/h (businessornot.fr sept. 2026 : 9-10 € net ; economiematin.fr nov. 2026 : 10-12 €).
# Exemple : 10 €/h, 2 soirs de 3 h par semaine, 36 semaines (année scolaire). Pas de placement : gains bruts d'exemple.
RATE, LO, HI, H_WEEK, WEEKS = 10, 9, 12, 6, 36
WEEK = RATE * H_WEEK
v = lambda w: WEEK * w
xt, cross = make_x(0, WEEKS, p=1.0)
fmt0 = lambda x: f"{int(round(x)):,}".replace(",", " ") + " €"
HEAD = "BABY-SITTING"
assert WEEK == 60 and v(12) == 720 and v(24) == 1440 and v(36) == 2160
assert LO * H_WEEK * WEEKS == 1944 and HI * H_WEEK * WEEKS == 2592


def hook(im, t):
    text(im, "2 soirs / semaine", 540, 560, 96, fill=WHITE, weight=900, scale=ease_out_back(t / 0.6), max_w=980)
    glow_text(im, fmt0(v(36)), 540, 800, 170, GOLD, radius=34, strength=0.8, weight=900,
              scale=max(0.001, ease_out_back((t - 0.8) / 0.5)), max_w=1000)
    text(im, "sur l'année scolaire", 540, 1000, 60, fill=GREY, weight=800, alpha=ease_out((t - 1.4) / 0.4))


def start(im, tt):
    text(im, "Tarif 2026 : 9 à 12 € / h", 540, 420, 72, fill=WHITE, weight=900, scale=ease_out_back(tt / 0.5),
         max_w=980)
    text(im, "Exemple : 10 € / h", 540, 560, 80, fill=GOLD, weight=900, alpha=ease_out((tt - 1.0) / 0.4))
    text(im, "2 soirs × 3 h = 6 h", 540, 700, 72, fill=WHITE, weight=800, alpha=ease_out((tt - 2.0) / 0.4))
    glow_text(im, "60 € / semaine", 540, 880, 130, GOLD, radius=30, strength=0.55, weight=900,
              scale=max(0.001, ease_out_back((tt - 3.0) / 0.5)), max_w=980)


def rextra(im, tt):
    a = ease_out((tt - 1.6) / 0.4)
    text(im, "Selon ton tarif (9 à 12 € / h) :", 540, 1030, 54, fill=WHITE, weight=800, alpha=a, max_w=980)
    glow_text(im, "%s à %s" % (fmt0(LO * H_WEEK * WEEKS), fmt0(HI * H_WEEK * WEEKS)), 540, 1170, 100, GOLD,
              radius=26, strength=0.5, weight=900, scale=max(0.001, ease_out_back((tt - 2.2) / 0.5)), max_w=980)


CURVES = [(v, GOLD, 11, 0)]
CAPS = [
    (0.25, 3.0, ["*2 soirs* de baby-sitting par semaine :", "*%s* sur l'année." % fmt0(v(36))]),
    (3.1, 8.0, ["En 2026 : *9 à 12 €* de l'heure.", "Exemple : *6 h* à *10 €* = *60 €*."]),
    (8.1, cross(12), ["Chaque semaine, *60 €* de plus…"]),
    (cross(12), cross(24), ["12 semaines : *%s*" % fmt0(v(12))]),
    (cross(24), 18.0, ["24 semaines : *%s*" % fmt0(v(24))]),
    (18.55, 21.0, ["36 semaines : *%s*" % fmt0(v(36))]),
    (21.1, 24.0, ["Selon ton tarif :", "*%s à %s*." % (fmt0(LO * H_WEEK * WEEKS), fmt0(HI * H_WEEK * WEEKS))]),
]
VO = [
    (0.25, 3.0, "Deux soirs de baby-sitting par semaine : deux mille euros sur l'année.",
     "Deux soirs par semaine : deux mille euros."),
    (3.1, 8.0, "En deux mille vingt-six, c'est neuf à douze euros de l'heure. Six heures à dix euros : soixante euros.",
     "Neuf à douze euros de l'heure. Six heures à dix euros : soixante euros."),
    (8.1, cross(12), "Chaque semaine, soixante euros de plus.", None),
    (cross(12) + 0.05, cross(24), "Douze semaines : sept cent vingt.", None),
    (cross(24) + 0.05, 18.0, "Vingt-quatre semaines : mille quatre cent quarante.", "Vingt-quatre semaines : mille quatre cents."),
    (18.55, 21.0, "Trente-six semaines : deux mille cent soixante euros !", None),
    (21.1, 24.0, "Selon ton tarif, entre mille neuf cents et deux mille six cents.", "Entre mille neuf cents et deux mille six cents."),
    (24.3, 25.9, "Tes soirées libres", None),
    (26.0, 27.6, "peuvent rapporter.", None),
    (27.7, 30.0, "Abonne-toi pour la suite !", None),
]

build("babysitting", dict(
    head=HEAD, disc="Hypothèse : 10 €/h (fourchette 9-12 €), 6 h/sem., 36 sem. Tarifs variables, revenus à déclarer. Pas un conseil financier.",
    final="Baby-sitting 2160 euros.mp4", hook=hook, start=start, xt=xt, cross=cross, fmt=fmt0,
    label="SEMAINE", val=v, sub=lambda w: "6 h × 10 € par semaine",
    xr=(0, 36), vmax=v(36) * 1.04, curves=CURVES, ticks=[0, 12, 24, 36], unit="sem.",
    legend=[("Ce que tu gagnes", GOLD)],
    milestones=[cross(12), cross(24)], rlabel="SUR L'ANNÉE", rval=fmt0(v(36)), rsize=170,
    rsub="36 semaines × 60 €", rextra=rextra, out1="Tes soirées libres", out2="peuvent rapporter.",
    teaser="5 € par jour = 185 537 €", caps=CAPS, vo=VO))
