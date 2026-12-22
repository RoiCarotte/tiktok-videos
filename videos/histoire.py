"""Ta vision de l'histoire est fausse (format : frise sur papier clair)."""
from moteur import *

E, BRIQUE, BLEU, OR, VERT = ENCRE, (.8, .24, .16), (.1, .32, .62), (.85, .56, .08), (.1, .5, .38)


def pyramide(c, x, y, s, a=1):
    c.move_to(x - s, y); c.line_to(x, y - s * 1.15); c.line_to(x + s * .25, y); c.close_path(); c.set_source_rgba(*OR, a); c.fill()
    c.move_to(x + s, y); c.line_to(x, y - s * 1.15); c.line_to(x + s * .25, y); c.close_path(); c.set_source_rgba(.62, .38, .05, a); c.fill()


def lune(c, x, y, r):
    disc(c, x, y, r, (.5, .54, .64))
    for dx, dy, k in ((-.35, -.3, .22), (.3, .1, .28), (-.2, .42, .16)): disc(c, x + dx * r, y + dy * r, k * r, (.38, .42, .52))


def reine(c, x, y, s):
    """Buste stylisé : coiffe, visage, collier."""
    c.save(); c.translate(x, y); c.scale(s, s)
    boite(c, -.62, -1.55, 1.24, 1.5, .5, (.12, .16, .3)); disc(c, 0, -.95, .42, (.78, .52, .34))
    boite(c, -.5, -1.42, 1, .2, .08, OR); disc(c, 0, -1.5, .13, BRIQUE)
    boite(c, -.72, -.42, 1.44, .42, .2, OR); boite(c, -.55, -.3, 1.1, .1, .05, BLEU)
    for dx in (-.16, .16): disc(c, dx, -.98, .06, E)
    c.restore()


def universite(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); S = (.72, .6, .42)
    boite(c, -1, -.14, 2, .14, .02, S)
    for i in range(5): boite(c, -.86 + .39 * i, -.95, .17, .82, .03, S)
    boite(c, -1, -1.08, 2, .14, .02, S)
    c.move_to(-1.05, -1.08); c.line_to(0, -1.62); c.line_to(1.05, -1.08); c.close_path(); c.set_source_rgb(.58, .46, .3); c.fill()
    c.restore()


def temple(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(5): boite(c, -1 + .17 * i, -.24 * (i + 1), 2 - .34 * i, .25, .02, (.2 + .05 * i, .5 + .03 * i, .4))
    boite(c, -.16, -1.2, .32, 1.2, .01, (.12, .36, .28)); boite(c, -.3, -1.5, .6, .32, .03, BRIQUE)
    c.restore()


def cadran(c, x, y, r, minutes):
    disc(c, x, y, r + 16, E); disc(c, x, y, r, (1, .99, .95))
    if minutes > 0:
        c.move_to(x, y); c.arc(x, y, r * .94, -TAU / 4, -TAU / 4 + TAU * minutes / 60); c.close_path(); c.set_source_rgba(*BRIQUE, .8); c.fill()
    for i in range(12):
        a = i * TAU / 12; k = .8 if i % 3 else .74
        trait(c, x + r * k * math.cos(a), y + r * k * math.sin(a), x + r * .9 * math.cos(a), y + r * .9 * math.sin(a), 9 if i % 3 else 14, E)
    a = -TAU / 4 + TAU * minutes / 60; h = -TAU / 4 + TAU * (9 + minutes / 60) / 12
    trait(c, x, y, x + r * .5 * math.cos(h), y + r * .5 * math.sin(h), 20, E)
    trait(c, x, y, x + r * .76 * math.cos(a), y + r * .76 * math.sin(a), 13, E); disc(c, x, y, 20, E)


def accroche(c, t):
    t += 1.1
    cadran(c, 540, 560, 230, (-t * 40) % 60)
    text(c, "TA VISION", 540, 950, 124, E)
    text(c, "DE L'HISTOIRE", 540, 1075, 108, E, t, .4)
    text(c, "EST FAUSSE", 540, 1215, 136, BRIQUE, t, .8)
    text(c, "3 PREUVES", 540, 1370, 74, BLEU, t, 1.3)


def cleopatre(c, t):
    badge(c, 1, BRIQUE, t, "PREUVE", WHITE)
    titre(c, t, [("CLÉOPÂTRE EST PLUS", 78, E), ("PROCHE DE NOUS", 98, BRIQUE), ("QUE DES PYRAMIDES", 82, E)])
    # frise à l'échelle : -2560, -30, 1969
    X = lambda an: 150 + 770 * (an + 2560) / 4529
    y = 1180
    trait(c, 150, y, 150 + 770 * max(.001, smooth(prog(t, .9, 1.5))), y, 14, E) if t > .9 else None
    for an, t0, lab in ((-2560, 1.3, "2560 AV. J.-C."), (-30, 1.8, "30 AV. J.-C."), (1969, 2.3, "1969")):
        p = back(prog(t, t0, t0 + .3))
        if p <= 0: continue
        x = X(an); disc(c, x, y, 20 * p, BRIQUE)
        if an == -2560: pyramide(c, x + 45, y - 45, 105 * p)
        elif an == -30: reine(c, x, y - 40, 120 * p)
        else: lune(c, x - 20, y - 115, 78 * p)
        text(c, lab, x + (60 if an < -2000 else -10 if an > 0 else 0), y + 62, 40, E, t, t0)
    for a, b, t0, col, lab in ((-2560, -30, 3.0, OR, "2 500 ANS"), (-30, 1969, 3.7, BLEU, "2 000 ANS")):
        p = smooth(prog(t, t0, t0 + .5))
        if p <= 0: continue
        boite(c, X(a) + 8, 1310, (X(b) - X(a) - 16) * p, 38, 19, col)
        text(c, lab, (X(a) + X(b)) / 2, 1405, 62, col, t, t0 + .2)


def oxford(c, t):
    badge(c, 2, BLEU, t, "PREUVE", WHITE)
    titre(c, t, [("L'UNIVERSITÉ D'OXFORD", 70, E), ("EST PLUS VIEILLE", 98, BLEU), ("QUE L'EMPIRE AZTÈQUE", 72, E)])
    y = 1170
    trait(c, 110, y, 970, y, 14, E, prog(t, .7, 1))
    an = 1096 + 229 * smooth(prog(t, 1.7, 3.3))
    p = back(prog(t, 1.1, 1.5))
    if p > 0: universite(c, 300, y - 8, 165 * p)
    q = back(prog(t, 3.3, 3.7))
    if q > 0: temple(c, 780, y - 8, 165 * q)
    text(c, "PREMIERS COURS", 300, y + 60, 42, E, t, 1.2); text(c, "1096", 300, y + 135, 86, BLEU, t, 1.3)
    text(c, "TENOCHTITLAN", 780, y + 60, 42, E, t, 3.4); text(c, f"{an:.0f}", 780, y + 135, 86, VERT, t, 1.7)
    text(c, "229 ANS D'ÉCART", 540, 1430, 84, BRIQUE, t, 3.9)


def guerre(c, t):
    badge(c, 3, OR, t, "PREUVE")
    titre(c, t, [("LA GUERRE LA PLUS", 82, E), ("COURTE DE L'HISTOIRE", 72, E), ("A DURÉ 40 MINUTES", 86, BRIQUE)], pas=.35)
    m = 40 * smooth(prog(t, 1.4, 3.6)); a = back(prog(t, .7, 1.1))
    if a > 0:
        c.save(); c.translate(540, 1055); c.scale(a, a); cadran(c, 0, 0, 245, m); c.restore()
    text(c, "ZANZIBAR, 27 AOÛT 1896", 540, 1385, 62, E, t, 1.6)
    text(c, "ENTRE 38 ET 45 MIN SELON LES SOURCES", 540, 1470, 42, (.4, .34, .36), t, 3.7)


def fin(c, t):
    text(c, "TU EN SAVAIS", 540, 640, 104, E, t, .05)
    text(c, "COMBIEN ?", 540, 775, 136, BRIQUE, t, .25)
    for i, (n, col) in enumerate((("0", BRIQUE), ("1", OR), ("2", BLEU), ("3", VERT))):
        p = back(prog(t, .5 + .12 * i, .8 + .12 * i))
        if p > 0:
            c.save(); c.translate(195 + 230 * i, 1000 - 22 * abs(math.sin((t - .12 * i) * TAU))); c.scale(p, p)
            disc(c, 0, 0, 96, col); text(c, n, 0, 0, 120, WHITE); c.restore()
    text(c, "DIS-LE EN COMMENTAIRE", 540, 1230, 68, E, t, 1.05)


C = [0, 2.5, 8.5, 14, 19.5, 22]
if __name__ == "__main__":
    lancer("histoire-fausse", [accroche, cleopatre, oxford, guerre, fin], C, [(1, 1, 1)] * 5,
           [0, 1.9, 4.6, 5.6, 7.9, 9.8, 11.4, 13.5, 15.2, 17, 19.1, 21.3], fond=(236, 222, 192), halo=14, deco=None, lueur=False,
           chocs=[4.8, 11.8, 17.6], tics=[3.8, 4.3, 5.5, 6.2] + [15.4 + .25 * i for i in range(9)], ton=.84)
