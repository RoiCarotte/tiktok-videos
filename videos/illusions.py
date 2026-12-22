"""Ton cerveau te ment (format : test d'illusions d'optique, tout est construit à dimensions exactement égales)."""
from moteur import *

E, ROUGE, BLEU, ORANGE, VERT = ENCRE, (.93, .2, .3), (.12, .35, .9), (1, .5, .1), (.05, .62, .4)
REP = 3.2


def rebours(c, t):
    p = prog(t, 1.2, REP)
    if 0 < p < 1:
        boite(c, 190, 1440, 700, 26, 13, E, .15); boite(c, 190, 1440, 700 * (1 - p), 26, 13, ROUGE)


def accroche(c, t):
    t += 1.3
    # spirale hypnotique
    for i in range(16, 0, -1):
        disc(c, 540 + 9 * i * math.cos(t * 3 + i * .35) * .5, 560 + 9 * i * math.sin(t * 3 + i * .35) * .5, 19 * i, E if i % 2 else (1, .97, .9))
    disc(c, 540, 560, 16, ROUGE)
    text(c, "TON CERVEAU", 540, 1000, 112, E)
    text(c, "TE MENT", 540, 1140, 158, ROUGE, t, .5)
    text(c, "3 TESTS POUR LE PROUVER", 540, 1290, 62, E, t, 1.0)


def lignes(c, t):
    badge(c, 1, BLEU, t, "TEST", WHITE)
    if t < REP: titre(c, t, [("QUELLE LIGNE EST", 88, E), ("LA PLUS LONGUE ?", 96, BLEU)], y=450, t0=.1, pas=.2)
    else: titre(c, t, [("AUCUNE.", 120, ROUGE), ("ELLES SONT ÉGALES", 86, E)], y=450, t0=REP, pas=.25)
    a = out(prog(t, .3, .7)); f = 1 - smooth(prog(t, REP + .5, REP + 1.1))
    if a <= 0: return
    L, R = 280, 800
    for y, s in ((900, -1), (1180, 1)):
        m = 540; x0, x1 = m + (L - m) * a, m + (R - m) * a
        for x, d in ((x0, -1), (x1, 1)):
            for k in (-1, 1): trait(c, x, y, x + s * d * 95, y + 85 * k, 20, E, f)
        trait(c, x0, y, x1, y, 20, BLEU)
    g = smooth(prog(t, REP + .8, REP + 1.4))
    if g > 0:
        c.set_dash([22, 26])
        for x in (L, R): trait(c, x, 830, x, 830 + 420 * g, 9, ROUGE)
        c.set_dash([])
    rebours(c, t)


def ronds(c, t):
    badge(c, 2, ORANGE, t, "TEST", WHITE)
    if t < REP: titre(c, t, [("QUEL ROND ORANGE", 86, E), ("EST LE PLUS GRAND ?", 82, ORANGE)], y=450, t0=.1, pas=.2)
    else: titre(c, t, [("MÊME TAILLE !", 112, ROUGE), ("AU PIXEL PRÈS", 80, E)], y=450, t0=REP, pas=.25)
    a = back(prog(t, .3, .7)); f = 1 - smooth(prog(t, REP + .4, REP + .9)); g = smooth(prog(t, REP + .9, REP + 1.5))
    if a <= 0: return
    r = 66                                    # le même rayon pour les deux
    for x, x2, n, rr, d in ((318, 474, 6, 76, 158), (775, 606, 9, 22, 104)):
        for i in range(n):
            an = i * TAU / n + t * .25
            disc(c, x + d * math.cos(an), 1050 + d * math.sin(an), rr * min(a, 1), (.3, .33, .5), f)
        disc(c, x + (x2 - x) * g, 1050, r * a, ORANGE)
    if g >= 1:
        q = out(prog(t, REP + 1.5, REP + 1.9))
        for y in (1050 - r, 1050 + r): trait(c, 540 - 330 * q, y, 540 + 330 * q, y, 7, ROUGE)
    rebours(c, t)


def degrade(c, t):
    badge(c, 3, VERT, t, "TEST", WHITE)
    if t < REP: titre(c, t, [("CETTE BARRE CHANGE", 78, E), ("DE COULEUR ?", 112, VERT)], y=450, t0=.1, pas=.2)
    else: titre(c, t, [("NON. UNE SEULE", 100, ROUGE), ("ET MÊME COULEUR", 88, E)], y=450, t0=REP, pas=.25)
    a = prog(t, .3, .6)
    if a <= 0: return
    q = smooth(prog(t, REP + .5, REP + 1.5))
    lo, hi = .06 + q * .84, .95 - q * .05     # le fond dégradé devient uni
    g = cairo.LinearGradient(110, 0, 970, 0); g.add_color_stop_rgba(0, lo, lo, lo, a); g.add_color_stop_rgba(1, hi, hi, hi, a)
    rrect(c, 110, 800, 860, 500, 36); c.set_source(g); c.fill()
    c.rectangle(190, 995, 700, 110); c.set_source_rgba(.5, .5, .5, a); c.fill()      # gris fixe
    rebours(c, t)


def fin(c, t):
    text(c, "TU T'ES FAIT AVOIR", 540, 600, 84, E, t, .05)
    text(c, "COMBIEN DE FOIS ?", 540, 710, 86, ROUGE, t, .25)
    for i, col in enumerate((BLEU, ORANGE, VERT)):
        p = back(prog(t, .5 + .15 * i, .8 + .15 * i))
        if p > 0:
            c.save(); c.translate(240 + 300 * i, 950 - 24 * abs(math.sin((t - .15 * i) * TAU))); c.scale(p, p)
            disc(c, 0, 0, 116, col); text(c, str(i + 1), 0, 0, 150, WHITE); c.restore()
    text(c, "ENVOIE ÇA À UN AMI", 540, 1200, 78, E, t, 1.0)
    text(c, "POUR LE TESTER", 540, 1300, 78, BLEU, t, 1.15)


C = [0, 2.5, 8.5, 14.5, 20.5, 23]
lancer("illusions-cerveau", [accroche, lignes, ronds, degrade, fin], C, [(1, 1, 1)] * 5,
       [0, 1.9, 4.5, 6.1, 7.8, 10.5, 12.4, 14.0, 16.5, 18.5, 20.1, 22.4], fond=(255, 236, 170), halo=0, deco=None, lueur=False,
       chocs=[k + REP for k in C[1:4]], tics=[k + 1.2 + .5 * j for k in C[1:4] for j in range(4)], ton=1.26)
