"""Personnages et décors originaux pour les histoires racontées (tête carrée-ronde, yeux ovales noirs, contour encre)."""
from moteur import *

N = (.13, .11, .22)                                     # encre des contours
SACHA = dict(peau=(.98, .82, .7), cheveux=(.93, .46, .16), coupe="boucles", haut=(.24, .62, .46))
NINO = dict(peau=(.62, .42, .3), cheveux=(.12, .09, .1), coupe="bonnet", bonnet=(.98, .78, .22), haut=(.25, .42, .82))
AUTRES = [dict(peau=(.96, .78, .64), cheveux=(.3, .19, .12), coupe="court", haut=(.8, .3, .32)),
          dict(peau=(.78, .56, .4), cheveux=(.1, .08, .1), coupe="long", haut=(.62, .42, .78)),
          dict(peau=(1, .86, .76), cheveux=(.95, .8, .42), coupe="court", haut=(.3, .55, .72)),
          dict(peau=(.45, .3, .22), cheveux=(.08, .06, .07), coupe="court", haut=(.95, .62, .3)),
          dict(peau=(.98, .84, .74), cheveux=(.52, .26, .16), coupe="long", haut=(.36, .66, .6))]


def plein(c, col, ep=9):
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.fill_preserve()
    c.set_source_rgb(*N); c.set_line_width(ep); c.stroke()


def bloc(c, x, y, w, h, r, col, ep=9): rrect(c, x, y, w, h, r); plein(c, col, ep)


def nuage(c, pts, col, ep=9):
    for x, y, r in pts: disc(c, x, y, r + ep / 2, N)
    for x, y, r in pts: disc(c, x, y, r - ep / 2, col)


def bras(c, pts, manche, peau):
    """Bras souple : épaule, coude, main."""
    (x0, y0), (x1, y1), (x2, y2) = pts
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    disc(c, x2, y2, 33, N); disc(c, x2, y2, 24, peau)
    for ep, col in ((62, N), (44, manche)):
        c.move_to(x0, y0); c.curve_to(x1, y1, x1, y1, x2 + (x1 - x2) * .18, y2 + (y1 - y2) * .18)
        c.set_line_width(ep); c.set_source_rgb(*col); c.stroke()


def perso(c, x, y, s, p, t, regard=(0, 0), bouche=0., ouverte=0., sourcil=0., pose="bas", main=0., corps=True):
    """(x, y) = centre de la tête. bouche -1 triste à 1 sourire ; sourcil 1 = inquiet ; pose bas | plateau | leve."""
    c.save(); c.translate(x, y + 3 * math.sin(t * 2.2 + x)); c.scale(s, s); c.new_path()
    peau, ch, coupe = p["peau"], p["cheveux"], p["coupe"]
    gx, gy = regard[0] * 20, regard[1] * 12
    if coupe == "long": bloc(c, -172, -120, 344, 330, 120, ch)
    if corps:
        for k in (-1, 1): bloc(c, k * 72 - 46, 420, 92, 270, 26, (.24, .28, .42)); bloc(c, k * 82 - 62, 660, 124, 58, 28, (.95, .94, .9))
        if pose != "leve": bras(c, [(112, 215), (178, 300), (150, 400) if pose == "bas" else (105, 322)], p["haut"], peau)
        c.move_to(-105, 150); c.curve_to(-150, 170, -165, 300, -165, 470); c.line_to(165, 470); c.curve_to(165, 300, 150, 170, 105, 150); c.close_path()
        plein(c, p["haut"])
        c.arc(0, 150, 52, 0, TAU / 2); c.close_path(); plein(c, peau, 7)
        bras(c, [(-112, 215), (-178, 300), (-150, 400) if pose == "bas" else (-105, 322)], p["haut"], peau)
        if pose == "leve": bras(c, [(112, 215), (250, 250 - 180 * main), (150 + 95 * main, 400 - 480 * main)], p["haut"], peau)
        if pose == "plateau": plateau(c, 0, 330, 1)
    for k in (-1, 1): c.arc(k * 150 + gx * .3, 15, 30, 0, TAU); plein(c, peau, 8)
    bloc(c, -150, -130, 300, 268, 118, peau)
    if coupe == "boucles": nuage(c, [(-128, -80, 50), (-88, -128, 56), (-26, -152, 60), (42, -148, 60), (100, -118, 54), (134, -70, 46), (-40, -98, 44), (30, -102, 44), (84, -90, 34)], ch)
    if coupe in ("court", "long"):
        c.move_to(-152, -20); c.curve_to(-170, -190, 170, -190, 152, -20); c.curve_to(120, -78, 60, -88, 10, -70); c.curve_to(-50, -92, -120, -80, -152, -20); plein(c, ch)
    if coupe == "bonnet":
        c.arc(0, -196, 34, 0, TAU); plein(c, (1, 1, 1), 8)
        c.move_to(-156, -62); c.curve_to(-165, -225, 165, -225, 156, -62); c.close_path(); plein(c, p["bonnet"])
        bloc(c, -168, -92, 336, 58, 26, tuple(v * .86 for v in p["bonnet"]))
    c.translate(gx, gy)
    ferme = 1 - .92 * math.exp(-((((t + x * .01) % 3.4) - 3.1) / .06) ** 2)      # clignement
    for k in (-1, 1):
        c.save(); c.translate(k * 60, 18); c.scale(1, ferme); c.save(); c.scale(23, 33); c.arc(0, 0, 1, 0, TAU); c.restore(); c.set_source_rgb(*N); c.fill()
        disc(c, 7, -12, 9, WHITE); disc(c, -6, 11, 5, WHITE, .8); c.restore()
        trait(c, k * 36, -40 - 15 * sourcil, k * 84, -40 + 13 * sourcil, 10, N)
        disc(c, k * 98 - gx * .4, 62, 21, (.95, .4, .38), .3)
    if ouverte > .05:
        c.save(); c.translate(0, 82); c.scale(27, 5 + 25 * ouverte); c.arc(0, 0, 1, 0, TAU); c.restore(); plein(c, (.55, .16, .2), 7)
    else:
        c.move_to(-30, 80 - 9 * bouche); c.curve_to(-14, 80 + 15 * bouche, 14, 80 + 15 * bouche, 30, 80 - 9 * bouche)
        c.set_line_width(9); c.set_source_rgb(*N); c.stroke()
    c.restore()


def plateau(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    nuage(c, [(-55, -22, 26), (-22, -34, 28), (12, -24, 26)], (.96, .84, .5), 7)      # purée
    bloc(c, 68, -74, 42, 66, 8, (.75, .9, 1), 7)
    bloc(c, -150, -10, 300, 30, 14, (.86, .5, .34), 8)
    c.restore()


def sac(c, x, y, s, col=(.86, .3, .3)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, -152, 28, math.pi, TAU); c.set_line_width(13); c.set_source_rgb(*N); c.stroke()
    bloc(c, -92, -152, 184, 200, 52, col); bloc(c, -62, -52, 124, 78, 22, tuple(v * .82 for v in col), 8)
    trait(c, -40, -98, 40, -98, 8, N); disc(c, 44, -98, 9, (1, .85, .3))
    c.restore()


def chaise(c, x, y, s, col=(.94, .68, .36)):
    c.save(); c.translate(x, y); c.scale(s, s)
    bloc(c, -105, -215, 210, 130, 34, col); bloc(c, -84, -88, 26, 110, 8, col, 8); bloc(c, 58, -88, 26, 110, 8, col, 8); bloc(c, -118, 10, 236, 36, 16, col)
    c.restore()


def table(c, y, x0=-60, x1=1140, col=(.8, .58, .4)):
    bloc(c, x0, y, x1 - x0, 58, 22, col); c.rectangle(x0 + 40, y + 60, x1 - x0 - 80, 900); c.set_source_rgb(*(v * .62 for v in col)); c.fill()


def cantine(c, t, sombre=0., monde=1., nuit=0.):
    c.set_source_rgb(.97, .91, .78); c.paint()
    c.rectangle(-200, 560, 1500, 460); c.set_source_rgb(.55, .78, .74); c.fill()
    for i in range(-1, 9): trait(c, i * 150, 566, i * 150, 1020, 4, (.44, .68, .65))
    for y in (715, 868): trait(c, -200, y, 1300, y, 4, (.44, .68, .65))
    trait(c, -200, 560, 1300, 560, 12, (.36, .56, .55))
    for x in (70, 420, 770):                                                          # fenêtres d'hiver
        bloc(c, x, 190, 250, 300, 18, (.7, .84, .94), 12)
        for k in range(9): disc(c, x + 25 + (k * 73) % 205, 205 + (k * 97 + t * 45) % 270, 5, WHITE)
        trait(c, x + 125, 196, x + 125, 484, 9, WHITE); trait(c, x + 6, 340, x + 244, 340, 9, WHITE)
    c.rectangle(-200, 1010, 1500, 1200); c.set_source_rgb(.84, .74, .62); c.fill()
    for i, x in enumerate((60, 235, 410, 585, 760, 935)):
        if monde > 0:
            c.push_group(); perso(c, x, 835 + 12 * (i % 2), .44, AUTRES[i % 5], t + i, regard=(math.sin(t * .8 + i * 2), .2), bouche=.7, ouverte=max(0, math.sin(t * 5 + i * 2.1)) * .5)
            c.pop_group_to_source(); c.paint_with_alpha(monde)
    bloc(c, -60, 945, 1200, 40, 16, (.9, .76, .58), 8)
    if sombre or nuit:
        c.set_source_rgba(.07, .07, .2, .62 * sombre); c.paint()
        c.set_source_rgba(.2, .34, .62, .42 * nuit); c.paint()


def porte(c, x, y, s, ouv, t):
    """Porte double à hublots ; ouv 0-1 laisse passer la lumière."""
    c.save(); c.translate(x, y); c.scale(s, s)
    bloc(c, -150, -430, 300, 440, 14, (1, .95, .72), 12)
    for k in (-1, 1):
        w = 142 * (1 - .72 * ouv); x0 = -146 if k < 0 else 146 - w
        bloc(c, x0, -424, w, 430, 8, (.42, .6, .8), 8)
        if w > 80: c.arc(x0 + w / 2, -300, 32 * w / 142, 0, TAU); plein(c, (.8, .92, 1), 8)
    c.restore()


def sous_titre(c, groupe, k):
    """groupe : mots affichés ensemble ; k : indice du mot prononcé."""
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(84)
    esp = 24; larg = [c.text_extents(w)[4] for w in groupe]; tot = sum(larg) + esp * (len(groupe) - 1)
    e = min(1, 880 / tot); c.save(); c.translate(540, 1420); c.scale(e, e); x = -tot / 2
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for passe in (0, 1):
        xx = x
        for i, w in enumerate(groupe):
            c.move_to(xx, 30); c.text_path(w)
            if passe == 0: c.set_line_width(24); c.set_source_rgb(*N); c.stroke()
            else: c.set_source_rgb(*((1, .84, .25) if i == k else WHITE)); c.fill()
            xx += larg[i] + esp
    c.restore()
