"""Baie ou pas baie ? (format : jeu rapide). Baie au sens botanique : fruit charnu issu d'un seul ovaire."""
from moteur import *

E, OUI, NON, ROSE, VERT = ENCRE, (.1, .68, .36), (.93, .22, .3), (1, .36, .5), (.25, .62, .3)
DUREE, REP = 2.75, 1.45


def plein(c, col, ep=10):
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*E); c.set_line_width(ep); c.stroke()


def rond(c, x, y, r, col, ep=10): c.new_sub_path(); c.arc(x, y, r, 0, TAU); plein(c, col, ep)


def feuilles(c, y, n=5, l=95):
    for i in range(n):
        a = -math.pi * (i + .5) / n; c.save(); c.translate(0, y); c.rotate(a)
        c.move_to(0, 0); c.curve_to(l * .3, -34, l * .8, -26, l, 0); c.curve_to(l * .8, 26, l * .3, 34, 0, 0); plein(c, VERT, 8); c.restore()


def fraise(c):
    c.move_to(0, 200); c.curve_to(-120, 130, -215, -20, -160, -110); c.curve_to(-110, -175, -40, -150, 0, -125); c.curve_to(40, -150, 110, -175, 160, -110); c.curve_to(215, -20, 120, 130, 0, 200); c.close_path(); plein(c, (.95, .2, .27))
    for x, y in ((-95, -60), (-30, -70), (40, -65), (105, -55), (-110, 5), (-50, 0), (15, 5), (80, 10), (-70, 65), (-10, 70), (50, 65), (-25, 125), (22, 125)):
        c.save(); c.translate(x, y); c.scale(7, 12); c.arc(0, 0, 1, 0, TAU); c.restore(); c.set_source_rgb(1, .88, .45); c.fill()
    feuilles(c, -125)


def banane(c):
    c.move_to(-190, -110); c.curve_to(-170, 90, 20, 200, 205, 95); c.curve_to(225, 80, 215, 45, 190, 50); c.curve_to(60, 80, -80, 10, -125, -125); c.curve_to(-135, -165, -195, -160, -190, -110); c.close_path(); plein(c, (1, .85, .25))
    c.move_to(-160, -95); c.curve_to(-120, 60, 30, 140, 180, 80); c.set_source_rgb(.88, .68, .12); c.set_line_width(9); c.stroke()
    boite(c, -180, -190, 44, 62, 10, (.45, .32, .16)); disc(c, 206, 72, 17, (.35, .25, .14))


def framboise(c):
    rs = [(-2, 4), (-1, 5), (0, 5), (1, 4), (2, 3), (3, 1)]
    for l, n in rs:
        for i in range(n): x = (i - (n - 1) / 2) * 72; y = l * 52 - 5; rond(c, x, y, 43, (.9, .22, .42), 9); disc(c, x - 12, y - 13, 9, (1, .68, .78))
    feuilles(c, -135)


def pasteque(c):
    c.arc(0, -70, 225, 0, math.pi); c.close_path(); plein(c, (.16, .55, .28), 12)
    for r, col in ((198, (.86, .95, .7)), (180, (.96, .27, .33))): c.arc(0, -70, r, 0, math.pi); c.close_path(); c.set_source_rgb(*col); c.fill()
    for a, r in ((.35, 125), (.85, 135), (1.35, 125), (1.85, 135), (2.35, 125), (2.8, 130), (.75, 65), (1.55, 65), (2.35, 60)):
        c.save(); c.translate(r * math.cos(a), -70 + r * math.sin(a) + 8); c.rotate(a - TAU / 4); c.scale(10, 16); c.arc(0, 0, 1, 0, TAU); c.restore(); c.set_source_rgb(*E); c.fill()


def cerise(c):
    for x0, x1, y in ((10, -95, 70), (20, 110, 90)): c.move_to(x0, -190); c.curve_to(x0 + (x1 > 0) * 60, -120, x1, -40, x1, y - 60); c.set_source_rgb(*E); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*VERT); c.set_line_width(11); c.stroke()
    for x, y in ((-95, 70), (110, 90)): rond(c, x, y, 98, (.82, .1, .2)); disc(c, x - 32, y - 36, 19, (1, .6, .65))
    c.move_to(20, -185); c.curve_to(70, -250, 160, -235, 200, -180); c.curve_to(140, -140, 70, -145, 20, -185); plein(c, VERT, 8)


def tomate(c):
    c.save(); c.scale(1.08, .94); c.arc(0, 20, 185, 0, TAU); c.restore(); plein(c, (.94, .25, .17)); disc(c, -90, -50, 28, (1, .62, .52))
    for i in range(5):
        a = -TAU / 4 + (i - 2) * .75; c.save(); c.translate(0, -135); c.rotate(a + (.35 if i != 2 else 0) * (1 if i > 2 else -1)); c.move_to(0, -18); c.line_to(105, 0); c.line_to(0, 18); c.close_path(); plein(c, VERT, 8); c.restore()


FRUITS = [("LA BANANE", banane, True), ("LA FRAMBOISE", framboise, False), ("LA PASTÈQUE", pasteque, True), ("LA CERISE", cerise, False), ("LA TOMATE", tomate, True), ("LA FRAISE", fraise, False)]


def rayons(c, t, a=.35):
    for i in range(12):
        an = i * TAU / 12 + t * .12; c.move_to(540, 930); c.line_to(540 + 1500 * math.cos(an), 930 + 1500 * math.sin(an)); c.line_to(540 + 1500 * math.cos(an + .26), 930 + 1500 * math.sin(an + .26)); c.close_path()
    c.set_source_rgba(1, 1, 1, a); c.fill()


def fruit(c, f, x, y, k, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.new_path(); f(c); c.restore()


def accroche(c, t):
    t += 1.1; rayons(c, t)
    fruit(c, fraise, 540, 610 + 14 * math.sin(t * 4), 1.45, .1 * math.sin(t * 3))
    text(c, "LA FRAISE", 540, 1040, 130, E)
    text(c, "EST UNE BAIE ?", 540, 1165, 104, ROSE, t, .3)
    text(c, "6 FRUITS, 6 PIÈGES", 540, 1310, 76, E, t, 1.2)


def jeu(i, nom, dessin, oui):
    def f(c, t):
        rayons(c, t + i); secousse(c, t, REP, 13)
        text(c, "BAIE OU PAS BAIE ?", 540, 300, 72, E)
        for k in range(6): disc(c, 390 + 60 * k, 385, 15, E if k <= i else WHITE)
        p = back(prog(t, 0, .3)); r = back(prog(t, REP, REP + .25))
        fruit(c, dessin, 540, 800, 1.35 * max(p, .01) * (1 + .06 * r), (1 - p) * -1.2 + .05 * math.sin(t * 5))
        text(c, nom, 540, 1165, 112, E, t, .15)
        q = prog(t, .45, REP)
        if 0 < q < 1: boite(c, 190, 1330, 700, 30, 15, WHITE); boite(c, 190, 1330, 700 * (1 - q), 30, 15, ROSE)
        if r > 0:
            c.save(); c.translate(540, 1360); c.rotate(-.05); c.scale(r, r); boite(c, -330, -88, 660, 176, 88, OUI if oui else NON); text(c, "BAIE !" if oui else "PAS BAIE !", 0, 0, 108, WHITE); c.restore()
    return f


def fin(c, t):
    rayons(c, t)
    text(c, "UNE BAIE, C'EST UN FRUIT", 540, 380, 62, E, t, .05); text(c, "CHARNU NÉ D'UN SEUL OVAIRE", 540, 455, 54, E, t, .2)
    for i, (n, f, o) in enumerate(FRUITS):
        p = back(prog(t, .4 + .08 * i, .7 + .08 * i)); x, y = 240 + 300 * (i % 3), 690 + 260 * (i // 3)
        if p > 0: disc(c, x, y, 118 * p, OUI if o else NON); fruit(c, f, x, y + 4, .4 * p)
    text(c, "TON SCORE SUR 6 ?", 540, 1230, 90, ROSE, t, 1.1)
    text(c, "DIS-LE EN COMMENTAIRE", 540, 1340, 66, E, t, 1.4)


C = [0, 2.5] + [2.5 + DUREE * (i + 1) for i in range(6)] + [22.5]
if __name__ == "__main__":
    lancer("baie-ou-pas-baie", [accroche] + [jeu(i, *f) for i, f in enumerate(FRUITS)] + [fin], C, [(1, 1, 1)] * 8,
           [0, 2] + [C[1 + i] + (2.2 if i % 2 == 0 else 1.0) for i in range(6)] + [C[2] + 2.2, C[4] + 2.2, C[6] + 2.2, 21.8], fond=(255, 214, 120), halo=0, deco=None, lueur=False,
           chocs=[k + REP for k in C[1:7]], tics=[k + .5 + .32 * j for k in C[1:7] for j in range(3)], ton=1.33)
