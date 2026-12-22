"""3 animaux qui défient la nature (format : 3 faits)."""
from moteur import *

CORAIL, SABLE, MENTHE, ROSE = (1, .45, .35), (1, .8, .42), (.4, 1, .75), (1, .5, .8)


def meduse(c, x, y, k, t, col=ROSE):
    p = 1 + .1 * math.sin(t * 5)
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(7):
        a = -120 + 40 * i
        c.move_to(a * p, 0)
        c.curve_to(a + 30 * math.sin(t * 4 + i), 90, a - 30 * math.sin(t * 4 + i), 170, a * .8 + 24 * math.sin(t * 3 + i), 250 - 12 * abs(i - 3))
        c.set_line_width(11); c.set_source_rgba(*col, .75); c.stroke()
    c.save(); c.scale(170 * p, 170 / p); c.arc(0, 0, 1, math.pi, TAU); c.close_path(); c.restore()
    c.set_source_rgba(*col, .92); c.fill()
    for i in range(4): disc(c, -75 + 50 * i, -60 - 22 * (i in (1, 2)), 17, (1, .85, .95), .8)
    c.restore()


def polype(c, x, y, k, t):
    c.save(); c.translate(x, y); c.scale(k, k)
    trait(c, 0, 0, 0, -150, 34, MENTHE)
    for i in range(7):
        a = -TAU / 4 + (i - 3) * .36 + .07 * math.sin(t * 5 + i)
        trait(c, 0, -165, 105 * math.cos(a), -165 + 105 * math.sin(a), 12, MENTHE)
    disc(c, 0, -165, 34, MENTHE); boite(c, -80, -8, 160, 24, 12, (.3, .6, .55))
    c.restore()


def accroche(c, t):
    t += 1.1
    meduse(c, 540, 560 + 16 * math.sin(t * 3), 1.35, t)
    text(c, "CET ANIMAL", 540, 1050, 110, WHITE)
    text(c, "PEUT TRICHER", 540, 1180, 100, ROSE, t, .5)
    text(c, "AVEC LA MORT", 540, 1300, 100, WHITE, t, .8)
    text(c, "RÉPONSE EN N°3", 540, 1430, 58, MENTHE, t, 1.3)


def poulpe(c, t):
    badge(c, 1, CORAIL, t, "N°")
    titre(c, t, [("LE POULPE", 100, WHITE), ("A 3 CŒURS", 134, CORAIL), ("ET LE SANG BLEU", 84, (.45, .75, 1))])
    a = back(prog(t, .5, .9))
    if a <= 0: return
    c.save(); c.translate(540, 1000); c.scale(a, a); c.translate(-540, -1000)
    P = (.62, .36, .86)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(8):
        d = (i - 3.5) / 3.5; w = 26 * math.sin(t * 3 + i * 1.3)
        c.move_to(540 + 120 * d, 1130)
        c.curve_to(540 + 220 * d, 1230 + w, 540 + 330 * d - w, 1300 - 90 * abs(d), 540 + 380 * d + w, 1420 - 170 * abs(d))
        c.set_line_width(40); c.set_source_rgb(*P); c.stroke()
    c.save(); c.translate(540, 985); c.scale(190, 205); c.arc(0, 0, 1, 0, TAU); c.restore(); c.set_source_rgb(*P); c.fill()
    for x in (470, 610): disc(c, x, 1115, 33, WHITE); disc(c, x + 6 * math.sin(t * 2), 1118, 16, (.08, .05, .15))
    for i, (x, y, s) in enumerate(((540, 895, 62), (440, 1000, 40), (640, 1000, 40))):
        q = back(prog(t, 1.4 + .4 * i, 1.65 + .4 * i))
        if q > 0:
            coeur(c, x, y, s * q * battement(t - .12 * i), (.3, .62, 1))
    c.restore()


def cube(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot)
    u, v = s * .87, s * .5
    for pts, col in (([(0, 0), (-u, -v), (0, -s), (u, -v)], (.66, .47, .3)), ([(0, 0), (-u, -v), (-u, v), (0, s)], (.5, .34, .2)),
                     ([(0, 0), (u, -v), (u, v), (0, s)], (.38, .25, .15))):
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgb(*col); c.fill()
    c.restore()


def wombat(c, t):
    badge(c, 2, SABLE, t, "N°")
    titre(c, t, [("LE WOMBAT FAIT", 88, WHITE), ("DES CROTTES", 100, WHITE), ("EN CUBES", 138, SABLE)])
    trait(c, 90, 1300, 960, 1300, 8, (.45, .6, .5), prog(t, .4, .7))
    a = back(prog(t, .5, .9))
    B, F = (.62, .5, .42), (.5, .39, .33)
    pouss = 8 * math.exp(-8 * ((t - 1.5) % .4)) if 1.5 < t < 3.9 else 0
    if a > 0:
        c.save(); c.translate(390, 1300); c.scale(a, a * (1 - pouss / 200))
        for x in (-130, -50, 70, 140): boite(c, x - 30, -80, 60, 80, 24, F)
        c.save(); c.translate(10, -160); c.scale(220, 128); c.arc(0, 0, 1, 0, TAU); c.restore(); c.set_source_rgb(*B); c.fill()
        disc(c, -185, -262, 30, F); disc(c, -100, -272, 30, F)
        disc(c, -150, -195, 100, B)
        boite(c, -262, -205, 70, 48, 22, (.2, .15, .14))
        disc(c, -165, -222, 13, (.08, .05, .05)); disc(c, -161, -226, 4, WHITE)
        c.restore()
    places = [(700, 1262), (785, 1262), (870, 1262), (742, 1196), (828, 1196), (785, 1130)]
    for i, (x, y) in enumerate(places):
        p = prog(t, 1.5 + .4 * i, 1.8 + .4 * i)
        if p > 0: cube(c, 620 + (x - 620) * p, 1180 + (y - 1180) * p * p - 90 * math.sin(math.pi * p), 40, 5 * (1 - p))
    text(c, f"JUSQU'À {int(100 * smooth(prog(t, 1.5, 3.9)))} PAR JOUR", 540, 1420, 76, SABLE, t, 1.4)


def immortelle(c, t):
    badge(c, 3, ROSE, t, "N°")
    titre(c, t, [("CETTE MÉDUSE PEUT", 80, WHITE), ("REDEVENIR", 104, WHITE), ("UN BÉBÉ", 140, ROSE)])
    # adulte -> boule -> polype -> adulte
    k1, k2 = 1 - smooth(prog(t, 1.7, 2.3)), smooth(prog(t, 3.9, 4.5))
    adulte = max(k1 if t < 3 else 0, k2) * back(prog(t, .5, .9))
    poly = back(prog(t, 2.4, 2.8)) * (1 - smooth(prog(t, 3.7, 4.0)))
    if .05 < 1 - k1 and t < 2.6: disc(c, 540, 1060, 70 * prog(t, 1.7, 2.2) * (1 - prog(t, 2.35, 2.6)), ROSE)
    if adulte > .02: meduse(c, 540, 1000, adulte, t)
    if poly > .02: polype(c, 540, 1200, 1.15 * poly, t)
    c.set_line_width(9); c.set_source_rgba(1, 1, 1, .22); c.arc(540, 1065, 300, 0, TAU); c.stroke()
    q = prog(t, 1.7, 4.5)
    if q > 0:
        c.set_source_rgb(*MENTHE); c.arc_negative(540, 1065, 300, -TAU / 4, -TAU / 4 - TAU * q * .999); c.stroke()
        a = -TAU / 4 - TAU * q; disc(c, 540 + 300 * math.cos(a), 1065 + 300 * math.sin(a), 20, MENTHE)
    if t < 1.7: text(c, "ADULTE", 540, 1445, 76, WHITE, t, .8)
    elif t < 2.6: text(c, "BLESSÉE OU STRESSÉE", 540, 1445, 70, WHITE, t, 1.7)
    elif t < 3.9: text(c, "RETOUR À L'ENFANCE", 540, 1445, 72, MENTHE, t, 2.6)
    else: text(c, "ET ELLE RECOMMENCE", 540, 1445, 72, ROSE, t, 3.9)


def fin(c, t):
    text(c, "TU VOUDRAIS QUEL", 540, 620, 82, WHITE, t, .05)
    text(c, "SUPER-POUVOIR ?", 540, 735, 92, ROSE, t, .25)
    coeur(c, 250, 950, 78 * back(prog(t, .5, .8)) * battement(t), (.3, .62, 1)) if t > .5 else None
    if t > .65: cube(c, 540, 950, 74 * back(prog(t, .65, .95)))
    if t > .8: meduse(c, 830, 930, .5 * back(prog(t, .8, 1.1)), t)
    text(c, "DIS-LE EN", 540, 1180, 72, WHITE, t, 1.0)
    text(c, "COMMENTAIRE", 540, 1285, 100, WHITE, t, 1.15)


lancer("3-animaux-incroyables", [accroche, poulpe, wombat, immortelle, fin], [0, 2.5, 8, 13.5, 19, 21.5], [ROSE, CORAIL, SABLE, ROSE, MENTHE],
       [0, 2.0, 4.2, 7.5, 9.6, 13, 14.8, 15.4, 16.5, 17.7, 18.7, 21], fond=(3, 26, 40), halo=34, deco="bulles",
       chocs=[3.9, 4.3, 4.7, 16.0], tics=[9.8 + .4 * i for i in range(6)], ton=1.122)
