"""Si tu plies une feuille 42 fois... (format : une seule histoire qui monte). Épaisseur = 0,1 mm x 2^plis."""
from moteur import *
from histoire import lune

JAUNE, PAPIER, OMBRE, CIEL = (1, .88, .3), (.98, .97, .93), (.72, .76, .86), (.55, .85, 1)
km = lambda n: 1e-7 * 2 ** n
assert round(km(42)) == 439805 and km(42) > 384400 > km(41)      # la promesse de la vidéo


def ciel(c, haut, bas):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *haut); g.add_color_stop_rgb(1, *bas)
    c.set_source(g); c.rectangle(-300, -300, W + 600, H + 600); c.fill()


def etoiles(c, t, a):
    for i, (x, y, z) in enumerate(STARS[:150]):
        disc(c, 540 + 380 * x, 960 + 410 * y, 1.5 + 2.6 * z, WHITE, a * (.45 + .4 * math.sin(t * 3 + i)))


def feuille(c, x, y, w, h, ep):
    """Feuille en perspective avec une épaisseur ep."""
    d = h * .5
    c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x + w / 2 + d, y - h); c.line_to(x - w / 2 + d, y - h); c.close_path()
    c.set_source_rgb(*PAPIER); c.fill()
    boite(c, x - w / 2, y, w, ep, 1, OMBRE)
    c.move_to(x + w / 2, y); c.line_to(x + w / 2 + d, y - h); c.line_to(x + w / 2 + d, y - h + ep); c.line_to(x + w / 2, y + ep); c.close_path()
    c.set_source_rgb(.55, .6, .74); c.fill()


def accroche(c, t):
    t += 1.1
    ciel(c, (.08, .2, .62), (.16, .45, .95))
    feuille(c, 500, 690 + 14 * math.sin(t * 3), 440, 260, 10)
    text(c, "SI TU PLIES", 540, 930, 118, WHITE)
    text(c, "UNE FEUILLE", 540, 1055, 118, WHITE)
    text(c, "42 FOIS...", 540, 1205, 156, JAUNE, t, .4)
    text(c, "ELLE MONTE JUSQU'OÙ ?", 540, 1350, 68, WHITE, t, 1.6)


def double(c, t):
    ciel(c, (.08, .2, .62), (.16, .45, .95))
    titre(c, t, [("À CHAQUE PLI", 100, WHITE), ("L'ÉPAISSEUR DOUBLE", 80, JAUNE)], y=360, t0=.1)
    x = max(0, (t - .8) / .48); n = min(7, int(x)); f = smooth(clamp((x - n) * 1.6)) if n < 7 else 0
    w, h = 560 / 2 ** ((n + 1) // 2) + 40, 330 / 2 ** (n // 2) + 40
    if n % 2 == 0: w -= (w - 40) / 2 * f
    else: h -= (h - 40) / 2 * f
    ep = 5 * 2 ** ((n + f) * .72)
    feuille(c, 500, 1060 - ep / 2, w, h, ep)
    text(c, f"{n} PLI" + ("S" if n > 1 else ""), 540, 1300, 130, WHITE, t, .6)
    text(c, f"{.1 * 2 ** n:.1f} mm".replace(".", ","), 540, 1435, 92, JAUNE, t, .7)


def main_(c, h):
    P = (.96, .74, .56)
    boite(c, -.25 * h, -.58 * h, .5 * h, .58 * h, .14 * h, P)
    for i, l in enumerate((.32, .42, .38, .27)): boite(c, (-.25 + .13 * i) * h, -(.5 + l) * h, .11 * h, (l + .1) * h, .055 * h, P)
    c.save(); c.translate(.2 * h, -.3 * h); c.rotate(.75); boite(c, 0, -.34 * h, .12 * h, .4 * h, .06 * h, P); c.restore()


def personne(c, h):
    disc(c, 0, -.89 * h, .1 * h, (.96, .74, .56)); boite(c, -.13 * h, -.77 * h, .26 * h, .38 * h, .08 * h, (1, .4, .35))
    for s in (-1, 1): boite(c, s * .065 * h - .05 * h, -.42 * h, .1 * h, .42 * h, .04 * h, (.12, .16, .4)); boite(c, s * .17 * h - .035 * h, -.75 * h, .07 * h, .34 * h, .035 * h, (.96, .74, .56))


def immeuble(c, h):
    boite(c, -.2 * h, -h, .4 * h, h, 8, (.32, .4, .62))
    for i in range(11):
        for k in range(4): boite(c, (-.155 + .083 * k) * h, (-.95 + .083 * i) * h, .055 * h, .045 * h, 3, JAUNE if (i * 3 + k) % 4 else (.2, .26, .44))


def burj(c, h):
    for i, (w, b) in enumerate(((.26, .35), (.2, .55), (.14, .72), (.08, .86), (.02, 1))): boite(c, -w / 2 * h, -b * h, w * h, b * h, 4, (.6 + .07 * i, .68 + .06 * i, .8 + .04 * i))


def avion(c, h):
    c.save(); c.translate(0, -.9 * h); c.rotate(-.12); s = h * .3
    boite(c, -s, -.13 * s, 2 * s, .26 * s, .13 * s, WHITE)
    c.move_to(-.15 * s, 0); c.line_to(-.6 * s, .62 * s); c.line_to(-.35 * s, .62 * s); c.line_to(.35 * s, 0); c.close_path(); c.set_source_rgb(.75, .8, .9); c.fill()
    c.move_to(-.95 * s, -.05 * s); c.line_to(-1.1 * s, -.5 * s); c.line_to(-.85 * s, -.5 * s); c.line_to(-.6 * s, -.08 * s); c.close_path(); c.set_source_rgb(1, .4, .35); c.fill()
    for i in range(7): disc(c, (-.5 + .2 * i) * s, -.03 * s, .035 * s, (.2, .4, .7))
    c.restore()


def fusee(c, h):
    c.save(); c.translate(0, -.62 * h); s = h * .3
    c.move_to(-.16 * s, 1.05 * s); c.line_to(0, 1.75 * s); c.line_to(.16 * s, 1.05 * s); c.close_path(); c.set_source_rgb(1, .6, .15); c.fill()
    for k in (-1, 1):
        c.move_to(k * .28 * s, .4 * s); c.line_to(k * .62 * s, 1.1 * s); c.line_to(k * .25 * s, 1.0 * s); c.close_path(); c.set_source_rgb(1, .35, .35); c.fill()
    c.move_to(0, -1.15 * s); c.curve_to(.5 * s, -.5 * s, .35 * s, .5 * s, .26 * s, 1.05 * s); c.line_to(-.26 * s, 1.05 * s)
    c.curve_to(-.35 * s, .5 * s, -.5 * s, -.5 * s, 0, -1.15 * s); c.set_source_rgb(*WHITE); c.fill()
    disc(c, 0, -.2 * s, .16 * s, (.2, .5, .9)); c.restore()


# plis, épaisseur affichée, repère, dessin, hauteur relative du dessin par rapport à la pile
PAS = 1.75
ETAPES = [(10, "10 CM", "UNE MAIN", main_, .95), (14, "1,6 M", "UNE PERSONNE", personne, 1.02), (20, "105 M", "UN IMMEUBLE DE 35 ÉTAGES", immeuble, 1),
          (23, "839 M", "LA PLUS HAUTE TOUR DU MONDE", burj, .987), (27, "13 KM", "PLUS HAUT QUE LES AVIONS", avion, .86), (30, "107 KM", "L'ESPACE !", fusee, .95)]


def montee(c, t):
    k = min(5, int(t / PAS)); u = t - k * PAS; alt = (k + smooth(prog(u, 0, .4)) - 1 if k else 0) / 5
    mix = lambda a, b: tuple(p + (q - p) * alt for p, q in zip(a, b))
    ciel(c, mix((.08, .2, .62), (.02, .02, .08)), mix((.16, .45, .95), (.07, .1, .34)))
    if alt > .5: etoiles(c, t, (alt - .5) * 2)
    n, ep, nom, dessin, rel = ETAPES[k]
    n0 = ETAPES[k - 1][0] if k else 7
    text(c, f"{round(n0 + (n - n0) * prog(u, 0, .35))} PLIS", 540, 330, 122, WHITE)
    text(c, ep, 540, 480, 156, JAUNE, u, .3)
    h = 700
    trait(c, 100, 1330, 960, 1330, 8, WHITE, .5)
    p = out(prog(u, .1, .5))                                       # la pile grandit, le repère arrive
    boite(c, 240, 1330 - h * p, 200, h * p, 4, PAPIER)
    for i in range(int(h * p / 14)): trait(c, 246, 1322 - 14 * i, 434, 1322 - 14 * i, 2, OMBRE)
    q = back(prog(u, .35, .65))
    if q > 0: c.save(); c.translate(720, 1330); c.scale(q, q); dessin(c, h * rel); c.restore()
    text(c, nom, 540, 1430, 54 if len(nom) > 14 else 84, WHITE, u, .45)


def arrivee(c, t):
    ciel(c, (.02, .02, .08), (.05, .07, .24)); etoiles(c, t, 1)
    n = round(30 + 12 * prog(t, .1, 1.3))
    text(c, f"{n} PLIS", 540, 330, 122 if n < 42 else 122 * (1 + .12 * math.exp(-6 * max(0, t - 1.3))), WHITE)
    text(c, f"{fr(round(km(n)))} KM", 540, 480, 128, JAUNE)
    # échelle verticale : Terre en bas, Lune à 384 400 km, sommet de la pile à 439 805 km
    y0, y1 = 1330, 640; Y = lambda d: y0 + (y1 - y0) * d / km(42)
    g = smooth(prog(t, 1.2, 3.0))
    ht = 690 * g; boite(c, 235, y0 - ht, 70, ht + 130 * min(1, g * 20), 4, PAPIER)      # le pied passe derrière la Terre
    disc(c, 540, 1690, 390, (.16, .45, .9)); disc(c, 420, 1420, 90, (.25, .7, .4)); disc(c, 660, 1450, 120, (.25, .7, .4)); disc(c, 560, 1390, 40, (.25, .7, .4))
    lune(c, 730, Y(384400), 92)
    c.set_dash([16, 14]); trait(c, 235, Y(384400), 630, Y(384400), 6, CIEL); c.set_dash([])
    text(c, "384 400 KM", 760, Y(384400) + 140, 48, CIEL, t, .6)
    text(c, "TU DÉPASSES", 670, 1060, 76, WHITE, t, 3.0)
    text(c, "LA LUNE !", 670, 1165, 112, JAUNE, t, 3.2)


def fin(c, t):
    ciel(c, (.08, .2, .62), (.16, .45, .95))
    text(c, "EN VRAI, LE RECORD", 540, 560, 80, WHITE, t, .05)
    text(c, "EST DE 12 PLIS", 540, 680, 112, JAUNE, t, .3)
    if t > .5: feuille(c, 520, 900, 170 * back(prog(t, .5, .8)), 90, 60)
    text(c, "ET TOI, TU ARRIVES", 540, 1120, 80, WHITE, t, 1.0)
    text(c, "À COMBIEN ?", 540, 1240, 120, WHITE, t, 1.2)


C = [0, 2.5, 7.5, 18, 23.5, 26.5]
if __name__ == "__main__":
    lancer("feuille-pliee-42-fois", [accroche, double, montee, arrivee, fin], C, [(0, 0, 0)] * 5,
           [0, 2, 4, 6.5, 8.7, 10.6, 12.4, 14.1, 15.9, 17.5, 20.2, 22.5], fond=(20, 40, 120), halo=0, deco=None, lueur=False,
           chocs=[21.2], tics=[3.3 + .48 * i for i in range(1, 8)] + [7.8 + PAS * i for i in range(6)], ton=1.0)
