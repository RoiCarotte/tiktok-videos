"""Trouve l'intrus, spécial Noël (format : jeu d'observation chronométré, 3 niveaux)."""
from moteur import *

ROUGE, VERT, OR, NEIGE, NUIT = (.86, .16, .2), (.14, .56, .34), (1, .82, .32), (.95, .98, 1), (.05, .16, .13)
CHERCHE, REP = .9, 5.0


def plein(c, col, ep=6): c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*NUIT); c.set_line_width(ep); c.stroke()


def etoile(c, x, y, r, col=OR):
    for i in range(10): a = -TAU / 4 + i * TAU / 10; q = r if i % 2 == 0 else r * .45; (c.move_to if i == 0 else c.line_to)(x + q * math.cos(a), y + q * math.sin(a))
    c.close_path(); plein(c, col, 5)


def sapin(c, s, intrus):
    boite(c, -.12 * s, .62 * s, .24 * s, .3 * s, 4, (.48, .3, .18))
    for y, l in ((.66, .78), (.22, .62), (-.2, .45)): c.move_to(-l * s, y * s); c.line_to(0, (y - .62) * s); c.line_to(l * s, y * s); c.close_path(); plein(c, VERT)
    for x, y, col in ((-.35, .5, ROUGE), (.22, .46, OR), (-.1, .1, OR), (.24, .02, ROUGE), (-.05, -.36, ROUGE)): disc(c, x * s, y * s, .085 * s, col)
    if not intrus: etoile(c, 0, -.86 * s, .26 * s)


def bonnet(c, s, intrus):
    if intrus: c.scale(-1, 1)
    c.move_to(-.62 * s, .42 * s); c.curve_to(-.6 * s, -.4 * s, -.1 * s, -.8 * s, .3 * s, -.62 * s); c.curve_to(.62 * s, -.5 * s, .78 * s, -.2 * s, .8 * s, .02 * s)
    c.curve_to(.6 * s, -.2 * s, .5 * s, -.16 * s, .46 * s, -.05 * s); c.line_to(.62 * s, .42 * s); c.close_path(); plein(c, ROUGE)
    rrect(c, -.76 * s, .36 * s, 1.52 * s, .36 * s, .17 * s); plein(c, NEIGE); c.new_sub_path(); c.arc(.8 * s, .1 * s, .19 * s, 0, TAU); plein(c, NEIGE)


def bonhomme(c, s, intrus):
    for y, r in ((.45, .5), (-.3, .38)): c.new_sub_path(); c.arc(0, y * s, r * s, 0, TAU); plein(c, NEIGE)
    boite(c, -.4 * s, -.68 * s, .8 * s, .11 * s, 4, NUIT); boite(c, -.25 * s, -1.02 * s, .5 * s, .38 * s, 5, NUIT); boite(c, -.25 * s, -.79 * s, .5 * s, .09 * s, 0, ROUGE)
    for x in (-.13, .13): disc(c, x * s, -.38 * s, .05 * s, NUIT)
    c.move_to(0, -.3 * s); c.line_to(.3 * s, -.22 * s); c.line_to(0, -.18 * s); c.close_path(); c.set_source_rgb(1, .52, .12); c.fill()
    boite(c, -.32 * s, 0, .64 * s, .14 * s, 6, ROUGE); boite(c, .08 * s, .04 * s, .15 * s, .4 * s, 5, ROUGE)
    for y in ((.3, .52, .74) if not intrus else (.3, .52)): disc(c, -.06 * s, y * s, .055 * s, NUIT)


FL = np.random.default_rng(9).random((60, 3))


def neige(c, t):
    for x, y, z in FL: disc(c, x * W + 26 * math.sin(t + z * 9), (y * 1960 + t * (60 + 90 * z)) % 1960 - 20, 4 + 7 * z, NEIGE, .5)


def accroche(c, t):
    t += 1.1; neige(c, t)
    for i in range(3): c.save(); c.translate(260 + 280 * i, 600 + 12 * math.sin(t * 4 + i)); (sapin, bonnet, bonhomme)[i](c, 135, False); c.restore()
    text(c, "TROUVE L'INTRUS", 540, 930, 104, WHITE)
    text(c, "EN 4 SECONDES", 540, 1060, 112, OR, t, .3)
    text(c, "SPÉCIAL NOËL", 540, 1190, 84, (1, .5, .5), t, .8)
    text(c, "LE NIVEAU 3 EST DUR...", 540, 1330, 66, WHITE, t, 1.3)


def niveau(n, dessin, cols, ligs, cible, s, indice):
    def f(c, t):
        neige(c, t + n); badge(c, n, OR, t, "NIVEAU")
        px, py = 820 / cols, 800 / ligs; r = prog(t, REP, REP + .3)
        if t < REP: titre(c, t, [("OÙ EST L'INTRUS ?", 98, WHITE)], y=430, t0=.1)
        else: titre(c, t, [(indice, 98 if len(indice) < 16 else 78, OR)], y=430, t0=REP)
        for i in range(cols * ligs):
            p = back(prog(t, .2 + .012 * i, .45 + .012 * i))
            if p <= 0: continue
            x, y = 130 + px * (i % cols + .5), 560 + py * (i // cols + .5)
            c.push_group(); c.save(); c.translate(x, y); c.scale(p * (1 + .3 * back(r) * (i == cible)), p * (1 + .3 * back(r) * (i == cible))); dessin(c, s, i == cible); c.restore()
            c.pop_group_to_source(); c.paint_with_alpha(1 if i == cible else 1 - .72 * r)
        if r > 0:
            x, y = 130 + px * (cible % cols + .5), 560 + py * (cible // cols + .5)
            c.set_source_rgb(*OR); c.set_line_width(13); c.arc(x, y, s * 1.6 * (1.6 - .6 * out(r)), -TAU / 4, -TAU / 4 + TAU * r); c.stroke()
        q = prog(t, CHERCHE, REP)
        if 0 < q < 1:
            boite(c, 190, 1425, 600, 32, 16, WHITE, .2); boite(c, 190, 1425, 600 * (1 - q), 32, 16, OR if q < .7 else (1, .4, .4))
            text(c, str(4 - int(q * 4)), 870, 1440, 96, WHITE)
    return f


def fin(c, t):
    neige(c, t)
    text(c, "TU LES AS TOUS", 540, 560, 104, WHITE, t, .05); text(c, "TROUVÉS ?", 540, 700, 140, OR, t, .25)
    for i in range(3):
        p = back(prog(t, .5 + .15 * i, .8 + .15 * i))
        if p > 0: c.save(); c.translate(260 + 280 * i, 960 - 20 * abs(math.sin((t - .15 * i) * TAU))); c.scale(p, p); (sapin, bonnet, bonhomme)[i](c, 110, False); c.restore()
    text(c, "DÉFIE TA FAMILLE !", 540, 1210, 88, WHITE, t, 1.0)
    text(c, "JOYEUX NOËL", 540, 1330, 82, (1, .5, .5), t, 1.2)


C = [0, 2.5, 9.25, 16, 22.75, 25.25]
if __name__ == "__main__":
    lancer("trouve-intrus-noel", [accroche, niveau(1, sapin, 5, 5, 17, 74, "PAS D'ÉTOILE !"), niveau(2, bonnet, 6, 6, 10, 60, "À L'ENVERS !"), niveau(3, bonhomme, 7, 7, 37, 51, "UN BOUTON EN MOINS"), fin],
           C, [(1, 1, 1)] * 5, [0, 1.9, 5, 8.5, 9.6, 12, 15.5, 19, 20.5, 22.2, 24, 25], fond=(12, 62, 48), halo=26, deco=None, lueur=False,
           chocs=[k + REP for k in C[1:4]], tics=[k + CHERCHE + 1.025 * j for k in C[1:4] for j in range(4)], ton=1.19)
