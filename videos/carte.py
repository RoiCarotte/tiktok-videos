"""La carte du monde te ment (format : vraies formes, tailles à la même échelle). Contours : Natural Earth, domaine public."""
import json
from moteur import *

PAYS = json.load(open("pays.json"))
CREME, CORAIL, MENTHE, OR, MER = (.97, .92, .8), (1, .47, .36), (.35, .88, .7), (1, .8, .28), (.05, .22, .36)
R = 6371


def merc(lon, lat):
    lat = max(-60, min(83.6, lat)); return math.radians(lon) * R, -math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) * R


def vrai(lon0, lat0):
    """Projection azimutale équivalente (surfaces exactes), centrée sur le pays."""
    a0, s0, c0 = math.radians(lon0), math.sin(math.radians(lat0)), math.cos(math.radians(lat0))
    def f(lon, lat):
        a, s, k = math.radians(lon) - a0, math.sin(math.radians(lat)), math.cos(math.radians(lat))
        q = math.sqrt(2 / (1 + s0 * s + c0 * k * math.cos(a))) * R
        return q * k * math.sin(a), -q * (c0 * s - s0 * k * math.cos(a))
    return f


def forme(nom, proj):
    """Points projetés, recentrés sur le milieu de la boîte."""
    rs = [np.array([proj(*p) for p in r]) for r in PAYS[nom]]
    t = np.concatenate(rs); m = (t.min(0) + t.max(0)) / 2
    return [r - m for r in rs]


CENTRE = dict(afrique=(18, 2), groenland=(-41, 72), usa=(-103, 44), chine=(104, 36), inde=(80, 22), france=(2.5, 46.5), texas=(-99, 31.3))
VRAI = {k: forme(k, vrai(*v)) for k, v in CENTRE.items()}
MERC = {k: forme(k, merc) for k in ("afrique", "groenland")}
MONDE = forme("monde", merc)


def dessine(c, rs, x, y, k, col, a=1, bord=3):
    c.save(); c.translate(x, y); c.scale(k, k); c.new_path()
    for r in rs:
        c.move_to(*r[0]); [c.line_to(*p) for p in r[1:]]; c.close_path()
    c.restore()
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*col, a); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    if a < 1: c.fill()
    else: c.fill_preserve(); c.set_line_width(bord); c.stroke()


def melange(nom, q): return [(1 - q) * a + q * b for a, b in zip(MERC[nom], VRAI[nom])]


def quadrillage(c, a=.1):
    for i in range(12): trait(c, 90 * i + 45, 0, 90 * i + 45, H, 2, WHITE, a)
    for i in range(22): trait(c, 0, 90 * i + 30, W, 90 * i + 30, 2, WHITE, a)


def accroche(c, t):
    t += 1.1; quadrillage(c)
    k = 1.0 + .03 * t
    c.save(); c.translate(540, 610); c.scale(k, k); dessine(c, MONDE, 0, 0, .0248, CREME, bord=1); c.restore()
    text(c, "LA CARTE", 540, 1040, 122, WHITE)
    text(c, "DU MONDE", 540, 1165, 122, WHITE)
    text(c, "TE MENT", 540, 1315, 168, CORAIL, t, .4)


def groenland(c, t):
    quadrillage(c); badge(c, 1, OR, t, "N°")
    m = 2.9
    if t < m: titre(c, t, [("SUR LA CARTE :", 78, WHITE), ("PRESQUE PAREILS", 94, OR)], y=420)
    else: titre(c, t, [("EN VRAI, L'AFRIQUE EST", 72, WHITE), ("14 FOIS PLUS GRANDE", 80, CORAIL)], y=420, t0=m + .5)
    a = back(prog(t, .4, .8))
    if a <= 0: return
    q = smooth(prog(t, m, m + 1.1)); v = smooth(prog(t, m + 2, m + 2.9)); k = .052
    dessine(c, melange("afrique", q), 285 + 255 * v, 930 + 60 * v, k * a * (1 + .5 * v), CORAIL)
    dessine(c, melange("groenland", q), 800 - 300 * v, 930 - 60 * v, k * a * (1 + .5 * v), CREME)
    e = 1 - prog(t, m + 1.8, m + 2.1)
    if e > 0:
        text(c, "AFRIQUE", 285, 1265, 62, CORAIL, t, .7) if e == 1 else None
        text(c, "GROENLAND", 800, 1265, 58, CREME, t, .9) if e == 1 else None
    text(c, "30,4 contre 2,2 millions de km²", 540, 1450, 52, WHITE, t, m + 2.7)


def texas(c, t):
    quadrillage(c); badge(c, 2, OR, t, "N°")
    m = 2.9
    if t < m: titre(c, t, [("LEQUEL EST", 92, WHITE), ("LE PLUS GRAND ?", 100, OR)], y=420, pas=.2)
    else: titre(c, t, [("LE TEXAS !", 128, CORAIL), ("PLUS GRAND QUE LA FRANCE", 62, WHITE)], y=420, t0=m, pas=.25)
    a = back(prog(t, .3, .7))
    if a <= 0: return
    k = .36; r = back(prog(t, m, m + .35))
    dessine(c, VRAI["france"], 285, 930, k * a, MENTHE); dessine(c, VRAI["texas"], 775, 930, k * a * (1 + .06 * r), CORAIL)
    text(c, "FRANCE", 285, 1200, 68, MENTHE, t, .6); text(c, "TEXAS", 775, 1200, 68, CORAIL, t, .8)
    p = prog(t, 1.0, m)
    if 0 < p < 1: boite(c, 190, 1360, 700, 26, 13, WHITE, .2); boite(c, 190, 1360, 700 * (1 - p), 26, 13, OR)
    text(c, "552 000 km²", 285, 1300, 56, WHITE, t, m + .3); text(c, "696 000 km²", 775, 1300, 56, WHITE, t, m + .5)
    text(c, "France métropolitaine, à la même échelle", 540, 1430, 42, WHITE, t, m + .8)


def afrique(c, t):
    quadrillage(c); badge(c, 3, OR, t, "N°")
    titre(c, t, [("DANS L'AFRIQUE,", 88, WHITE), ("TU FAIS RENTRER...", 82, OR)], y=410, pas=.25)
    k = .034
    for nom, x, col, t0, lab, km2 in (("usa", 235, MENTHE, 1.0, "USA", "9,9"), ("chine", 580, OR, 1.6, "CHINE", "9,6"), ("inde", 865, (.75, .62, 1), 2.2, "INDE", "3,3")):
        p = back(prog(t, t0, t0 + .35))
        if p > 0: dessine(c, VRAI[nom], x, 720, k * p, col); text(c, lab, x, 845, 46, col, t, t0); text(c, km2, x, 895, 42, WHITE, t, t0)
    a = back(prog(t, 3.0, 3.5))
    if a > 0: dessine(c, VRAI["afrique"], 330, 1175, .062 * a, CORAIL)
    text(c, "22,8", 750, 1040, 104, WHITE, t, 3.3); text(c, "contre", 750, 1125, 46, WHITE, t, 3.6)
    text(c, "30,4", 750, 1225, 140, CORAIL, t, 3.8); text(c, "millions de km²", 750, 1325, 46, WHITE, t, 3.8)
    text(c, "ET IL RESTE DE LA PLACE !", 540, 1475, 64, OR, t, 4.5)


def fin(c, t):
    quadrillage(c)
    text(c, "TON PAYS EST", 540, 560, 100, WHITE, t, .05)
    text(c, "PLUS GRAND OU", 540, 685, 96, WHITE, t, .25)
    text(c, "PLUS PETIT", 540, 820, 134, CORAIL, t, .45)
    text(c, "QUE TU CROYAIS ?", 540, 945, 86, WHITE, t, .65)
    p = back(prog(t, .9, 1.3))
    if p > 0: dessine(c, MONDE, 540, 1270, .0185 * p, CREME, bord=1)


C = [0, 2.5, 9, 15, 21.5, 24]
if __name__ == "__main__":
    lancer("la-carte-te-ment", [accroche, groenland, texas, afrique, fin], C, [(1, 1, 1)] * 5,
           [0, 1.9, 4.8, 5.9, 6.6, 8.6, 10.8, 12.5, 14.5, 17.5, 21, 23.5], fond=(13, 58, 92), halo=16, deco=None, lueur=False,
           chocs=[5.4, 11.9, 18.0], tics=[10 + .48 * i for i in range(4)] + [16, 16.6, 17.2], ton=1.06)
