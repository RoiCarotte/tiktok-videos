"""Vrai ou faux sur le corps humain (format : quiz avec compte à rebours)."""
from moteur import *

VERT, ROUGE, JAUNE, LILAS = (.25, .95, .5), (1, .3, .36), (1, .86, .25), (.8, .7, 1)
REP = 3.3          # instant de la réponse dans chaque question


def boutons(c, t, bonne, t0=.9):
    """VRAI / FAUX : la mauvaise réponse s'efface à REP."""
    for i, (mot, col) in enumerate((("VRAI", VERT), ("FAUX", ROUGE))):
        p = back(prog(t, t0 + .12 * i, t0 + .3 + .12 * i))
        if p <= 0: continue
        juste = (i == 0) == bonne
        r = prog(t, REP, REP + .25)
        a = 1 if juste else 1 - .82 * r
        k = p * (1 + (.1 * back(r) if juste else -.08 * r))
        c.save(); c.translate(315 + 450 * i, 790); c.scale(k, k)
        boite(c, -195, -62, 390, 124, 62, col, a)
        text(c, mot, 0, 0, 78, (.05, .03, .1) if a > .5 else WHITE)
        c.restore()


def compte(c, t):
    p = prog(t, 1.3, REP)
    if not 0 < p < 1: return
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(26)
    c.set_source_rgba(1, 1, 1, .15); c.arc(540, 1130, 190, 0, TAU); c.stroke()
    c.set_source_rgb(*JAUNE); c.arc(540, 1130, 190, -TAU / 4 + TAU * p, TAU * .75); c.stroke()
    n = 3 - int(p * 3); f = (p * 3) % 1
    text(c, str(n), 540, 1130, 250 * (1 + .25 * math.exp(-8 * f)), WHITE)


def question(c, t, n, lignes, bonne):
    if t > REP: secousse(c, t, REP, 14)
    badge(c, n, JAUNE, t, "QUESTION") if n else None
    titre(c, t, lignes, y=430, t0=.15, pas=.2)
    boutons(c, t, bonne); compte(c, t)


def cerveau(c, x, y, k, t, actif=1.0):
    ROSE = (1, .6, .72)
    c.save(); c.translate(x, y); c.scale(k, k)
    for dx, dy, r in ((-120, -10, 95), (-60, -75, 95), (30, -90, 98), (110, -45, 95), (130, 30, 80), (40, 40, 105), (-60, 45, 100)):
        disc(c, dx, dy, r, ROSE)
    boite(c, 30, 90, 62, 110, 28, (.9, .48, .6))
    c.set_line_width(10); c.set_source_rgb(.85, .4, .54)
    for x0, y0, x1, y1, h in ((-160, -20, -40, -60, 60), (-60, -120, 60, -60, 50), (40, -110, 160, -30, 60), (-130, 60, 20, 40, 60), (20, 20, 170, 40, -50), (-30, 0, 70, 0, 45)):
        c.move_to(x0, y0); c.curve_to(x0 + 30, y0 + h, x1 - 40, y1 - h, x1, y1); c.stroke()
    for i in range(14):                      # étincelles : tout le cerveau travaille
        a = i * 2.4; r = 30 + 9.5 * i; f = max(0, math.sin(t * 6 + i * 1.9)) * actif
        disc(c, r * math.cos(a) * 1.05, r * math.sin(a) * .75 - 15, 11 * f, JAUNE)
    c.restore()


def accroche(c, t):
    t += 1.1
    cerveau(c, 540, 560, 1.35, t)
    text(c, "VRAI OU FAUX ?", 540, 960, 108, JAUNE)
    text(c, "TON CORPS TE CACHE", 540, 1090, 78, WHITE, t, .45)
    text(c, "DES CHOSES...", 540, 1190, 88, WHITE, t, .7)
    text(c, "TU FERAS 3 SUR 3 ?", 540, 1340, 82, LILAS, t, 1.1)


def q1(c, t):
    question(c, t, 1, [("TU ES PLUS GRAND", 88, WHITE), ("LE MATIN QUE LE SOIR", 78, WHITE)], True)
    if t < REP: return
    p = smooth(prog(t, REP + .5, REP + 1.7))
    bas, vert, d = 1385, 46, 26 - 13 * p
    haut = bas
    for i in range(6):
        y = bas - (i + 1) * vert - i * d
        boite(c, 330, y, 230, vert, 16, (.96, .93, .86), prog(t, REP, REP + .2))
        if i < 5: boite(c, 350, y - d, 190, d, 10, (.4, .75, 1), prog(t, REP, REP + .2))
        haut = y
    y0 = bas - 6 * vert - 5 * 26
    c.set_dash([18, 14]); trait(c, 250, y0, 760, y0, 6, JAUNE); c.set_dash([])
    if p > .3: trait(c, 650, y0, 650, haut, 10, ROUGE)
    text(c, "MATIN" if p < .5 else "SOIR", 800, 1120, 74, JAUNE if p < .5 else LILAS)
    text(c, "≈ 1 CM", 800, 1220, 74, ROUGE, t, REP + 1.2)
    text(c, "TON DOS SE TASSE DANS LA JOURNÉE", 540, 1465, 46, WHITE, t, REP + .3)


def q2(c, t):
    question(c, t, 2, [("ON N'UTILISE QUE", 88, WHITE), ("10 % DE SON CERVEAU", 78, WHITE)], False)
    if t < REP: return
    k = back(prog(t, REP, REP + .35))
    if k > 0: cerveau(c, 540, 1080, .95 * k, t)
    text(c, "IL TRAVAILLE EN ENTIER", 540, 1335, 66, WHITE, t, REP + .4)
    text(c, "ET BRÛLE 20 % DE TON ÉNERGIE", 540, 1435, 54, JAUNE, t, REP + .9)


CELL = np.random.default_rng(4).random((46, 4))


def q3(c, t):
    question(c, t, 3, [("TU FABRIQUES 2 MILLIONS", 68, WHITE), ("DE GLOBULES ROUGES", 80, WHITE), ("PAR SECONDE", 88, WHITE)], True)
    if t < REP: return
    a = prog(t, REP, REP + .2)
    c.save(); c.rectangle(0, 940, W, 300); c.clip()
    c.set_source_rgba(.45, .05, .12, a); c.paint()
    for x, y, v, z in CELL:
        X = (x * 1300 + (t - REP) * (500 + 380 * v)) % 1300 - 110; Y = 975 + 230 * y + 10 * math.sin(t * 5 + z * 9)
        c.save(); c.translate(X, Y); c.rotate(z * 6 + t * (z - .5) * 3); c.scale(1, .55 + .4 * z)
        disc(c, 0, 0, 50, (.93, .2, .24), a); disc(c, 0, 0, 25, (.68, .08, .14), a); c.restore()
    c.restore()
    text(c, "DEPUIS LA RÉPONSE, TU EN AS FAIT", 540, 1300, 46, WHITE, t, REP + .2)
    text(c, fr(2_000_000 * (t - REP)), 540, 1410, 112, JAUNE)


def fin(c, t):
    text(c, "TON SCORE ?", 540, 560, 124, JAUNE, t, .05)
    for i, col in enumerate((ROUGE, JAUNE, VERT)):
        p = back(prog(t, .4 + .15 * i, .7 + .15 * i))
        if p <= 0: continue
        x, y = 240 + 300 * i, 860 - 24 * abs(math.sin((t - .15 * i) * TAU))
        c.save(); c.translate(x, y); c.scale(p, p); boite(c, -118, -118, 236, 236, 50, col)
        text(c, f"{i + 1}/3", 0, 0, 110, (.05, .03, .1)); c.restore()
    text(c, "ÉCRIS-LE EN", 540, 1140, 74, WHITE, t, .9)
    text(c, "COMMENTAIRE", 540, 1245, 100, WHITE, t, 1.05)


if __name__ == "__main__":
    C = [0, 2.5, 8.5, 14.5, 20.5, 23]
    lancer("quiz-corps-humain", [accroche, q1, q2, q3, fin], C, [LILAS, LILAS, LILAS, LILAS, LILAS],
           [0, 2.0, 4.6, 6.0, 8.1, 10.6, 12.1, 14.1, 16.7, 18.2, 20.1, 22.4], fond=(38, 18, 92), halo=52, deco=None,
           chocs=[k + REP for k in C[1:4]], tics=[k + 1.3 + j * 2 / 3 for k in C[1:4] for j in range(3)], ton=.944)
