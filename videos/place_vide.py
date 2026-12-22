"""La place vide (format : histoire racontée avec voix off et personnages). Histoire inventée."""
import pickle
import soundfile as sf
from persos import *
from voix import dire, mots, SR

# (texte, silence après en s) ; une liste = une scène
SCENES = [
    [("À la cantine, il y avait un garçon qui gardait toujours une place vide à côté de lui.", .3), ("Tous les jours, avec son sac posé dessus.", .45)],
    [("Quand quelqu'un voulait s'asseoir, il disait : désolé, c'est pris.", .5)],
    [("Mais personne ne venait jamais.", .7)],
    [("Alors les autres ont commencé à rire. Ils disaient qu'il mangeait avec un fantôme.", .5)],
    [("Lui, il ne répondait pas. Il regardait juste la porte.", .8)],
    [("Moi, je suis arrivé dans cette école un mardi, en plein hiver.", .45)],
    [("Je ne connaissais personne. J'avais mon plateau dans les mains, et toutes les tables étaient pleines.", .35),
     ("J'ai cru que j'allais manger tout seul, debout, dans un coin.", .7)],
    [("Et là, il a levé la main.", .6)],
    [("Il a enlevé son sac, et il a dit : c'est bon, elle est pour toi.", .7)],
    [("Je lui ai demandé : tu m'attendais ?", .5)],
    [("Il a souri. Il m'a dit : l'année dernière, le nouveau, c'était moi.", .3), ("Et personne ne m'a fait de place.", .8)],
    [("Alors depuis, j'en garde une. Au cas où.", .9)],
    [("Le lendemain, à notre table, on a gardé deux places.", 1.6)],
]
FIN = 3.4


def prepare():
    """Voix (mise en cache), début de chaque ligne, coupes calées sur l'image."""
    if not os.path.exists("place_vide.pkl"):
        pickle.dump(dire([l for s in SCENES for l, _ in s]), open("place_vide.pkl", "wb"))
    pistes = pickle.load(open("place_vide.pkl", "rb"))
    t, i, cuts, lignes = .25, 0, [0], []
    for s in SCENES:
        for l, pause in s:
            d = len(pistes[i]) / SR; lignes.append((l, t, d)); t += d + pause; i += 1
        cuts.append(round((t - .12) * FPS) / FPS)
    cuts.append(round((cuts[-1] + FIN) * FPS) / FPS)
    return pistes, lignes, cuts


PISTES, LIGNES, CUTS = prepare()
MOTS = [(w, a + t0, b + t0, j) for j, (l, t0, d) in enumerate(LIGNES) for w, a, b in mots(l, d)]
GROUPES, g = [], []                                    # 3 ou 4 mots à la fois, coupés à la ponctuation
for m in MOTS:
    if g and (len(g) == 4 or g[-1][3] != m[3] or g[-1][0][-1] in ".," or sum(len(x[0]) for x in g) + len(m[0]) > 19): GROUPES.append(g); g = []
    g.append(m)
GROUPES.append(g)


def quand(mot, apres=0.): return next(a for w, a, b, j in MOTS if a >= apres and w.lower().strip(".,") == mot)


def cam(c, t, i, z0, z1, x=540, y=960):
    """Lent mouvement de caméra sur la scène i."""
    q = smooth(prog(t, 0, CUTS[i + 1] - CUTS[i])); z = z0 + (z1 - z0) * q
    c.translate(540, 960); c.scale(z, z); c.translate(-540 - (x - 540) * q, -960 - (y - 960) * q)


def parle(t, i, mot, fin=None):
    """Ouverture de bouche pendant une réplique qui commence à `mot`."""
    T = t + CUTS[i]; a = quand(mot, CUTS[i]); b = fin or CUTS[i + 1] - .7
    return abs(math.sin(T * 13)) * .75 if a <= T <= b else 0


def s0(c, t):
    cam(c, t, 0, 1, 1.12, 560, 1000); cantine(c, t)
    chaise(c, 730, 1235, 1.15); sac(c, 730, 1200, 1.05)
    perso(c, 330, 850, .98, SACHA, t, regard=(.8 * smooth(prog(t, 2.5, 3)), .1), bouche=-.1)
    table(c, 1190); plateau(c, 330, 1180, .95)


def s1(c, t):
    cam(c, t, 1, 1.08, 1.16); cantine(c, t, monde=.9)
    q = out(prog(t, .1, 1.0)); r = smooth(prog(t, CUTS[2] - CUTS[1] - .9, CUTS[2] - CUTS[1]))
    perso(c, 1180 - 330 * q + 330 * r, 730, .95, AUTRES[1], t, regard=(-1 + 2 * (r > .2), .2), bouche=.5 - .9 * (t > quand("désolé") - CUTS[1]), pose="plateau")
    chaise(c, 730, 1245, 1.15); sac(c, 730, 1210, 1.05)
    p = parle(t, 1, "désolé")
    perso(c, 330, 850, 1.05, SACHA, t, regard=(.9, -.4), bouche=.1, ouverte=p, sourcil=.7)
    table(c, 1200); plateau(c, 330, 1190, .95)


def s2(c, t):
    cam(c, t, 2, 1.1, 1.0); d = CUTS[3] - CUTS[2]
    cantine(c, t, sombre=.35 * prog(t, 0, d), monde=1 - smooth(prog(t, .5, d * .8)))
    c.arc(540, 330, 105, 0, TAU); plein(c, WHITE, 13)
    for v, l, e in ((9, 78, 10), (.75, 50, 14)): a = t * v; trait(c, 540, 330, 540 + l * math.cos(a), 330 + l * math.sin(a), e, N)
    chaise(c, 730, 1235, 1.15); sac(c, 730, 1200, 1.05)
    perso(c, 330, 850, .98, SACHA, t, regard=(.7, .5), bouche=-.6, sourcil=.8); table(c, 1190)


def s3(c, t):
    cam(c, t, 3, 1, 1.08); cantine(c, t, sombre=.25, monde=0)
    q = back(prog(t, quand("disaient") - CUTS[3], quand("disaient") - CUTS[3] + .35))
    if q > 0:                                          # bulle : le fantôme à table
        c.save(); c.translate(540, 480); c.scale(q, q)
        for x, y, r in ((-60, 235, 24), (-105, 285, 14)): c.arc(x, y, r, 0, TAU); plein(c, WHITE)
        nuage(c, [(-270, 10, 130), (-130, -70, 150), (60, -90, 160), (230, -20, 150), (130, 80, 140), (-60, 90, 150), (-190, 80, 110)], (1, 1, 1), 11)
        f = 10 * math.sin(t * 3); c.save(); c.translate(105, f)
        c.move_to(-85, 95); c.line_to(-85, -60); c.curve_to(-85, -165, 85, -165, 85, -60); c.line_to(85, 95)
        for k in range(3): x0 = 85 - 56.7 * k; c.curve_to(x0 - 14, 60, x0 - 42, 60, x0 - 56.7, 95)
        plein(c, (.86, .9, 1)); disc(c, -26, -58, 13, N); disc(c, 30, -58, 13, N); disc(c, 2, -18, 12, N); c.restore()
        perso(c, -140, -20, .5, SACHA, t, corps=False, bouche=.1); bloc(c, -250, 95, 480, 26, 12, (.8, .58, .4), 8); c.restore()
    for i, (x, k) in enumerate(((190, 1), (890, 2), (540, 3))):
        perso(c, x, 1060 + 14 * abs(math.sin(t * 9 + i)), 1.0, AUTRES[k], t, regard=((540 - x) / 500, -.5), ouverte=.55 + .45 * math.sin(t * 9 + i), sourcil=.1)


def s4(c, t):
    q = smooth(prog(t, quand("regardait") - CUTS[4] - .2, quand("regardait") - CUTS[4] + .4))
    cam(c, t, 4, 1.0, 1.1, 580, 940); cantine(c, t, sombre=.3, monde=0)
    porte(c, 860, 1010, 1.15, 0, t)
    perso(c, 390, 900, 1.55, SACHA, t, regard=(-.2 + 1.3 * q, .5 - .6 * q), bouche=-.45, sourcil=.6); table(c, 1330)


FLOCONS = np.random.default_rng(5).random((90, 3))


def neige(c, t):
    for x, y, z in FLOCONS: disc(c, (x * 1240 + 40 * math.sin(t + z * 9)) - 80, (y * 2000 + t * (110 + 130 * z)) % 2000, 5 + 9 * z, WHITE, .9)


def s5(c, t):
    cam(c, t, 5, 1.0, 1.1)
    g = cairo.LinearGradient(0, 0, 0, 1100); g.add_color_stop_rgb(0, .56, .68, .84); g.add_color_stop_rgb(1, .86, .91, .97); c.set_source(g); c.paint()
    bloc(c, 90, 430, 900, 720, 12, (.86, .62, .48), 12)
    c.move_to(50, 440); c.line_to(540, 220); c.line_to(1030, 440); c.close_path(); plein(c, (.95, .97, 1), 12)
    for x in (160, 300, 690, 830):
        for y in (510, 740): bloc(c, x, y, 92, 130, 8, (1, .9, .6), 9)
    c.arc(540, 365, 48, 0, TAU); plein(c, WHITE, 9); trait(c, 540, 365, 540, 335, 7, N); trait(c, 540, 365, 562, 372, 7, N)
    bloc(c, 412, 490, 256, 78, 10, WHITE, 9); text(c, "ÉCOLE", 540, 529, 56, N)
    porte(c, 540, 1140, 1.0, 0, t)
    c.rectangle(-200, 1140, 1500, 1200); c.set_source_rgb(.95, .97, 1); c.fill()
    perso(c, 540, 1010, .95, NINO, t, regard=(.7 * math.sin(t * 1.4), -.3), bouche=-.3, sourcil=.8)
    for k in range(3):
        b = (t * .5 + k / 3) % 1; disc(c, 600 + 90 * b, 1085 - 50 * b, 14 + 26 * b, WHITE, .55 * (1 - b))
    neige(c, t)


def s6(c, t):
    p = smooth(prog(t, LIGNES[8][1] - CUTS[6] - .2, LIGNES[8][1] - CUTS[6] + 1.2))
    cam(c, t, 6, 1.0, 1.16, 540, 1020); cantine(c, t, sombre=p)
    perso(c, 540, 960, 1.3, NINO, t, regard=(1.1 * math.sin(t * 1.7) * (1 - p), .1 + .7 * p), bouche=-.5 - .4 * p, sourcil=1, pose="plateau")


def s7(c, t):
    cam(c, t, 7, 1.0, 1.12, 560, 900); cantine(c, t, sombre=.15, monde=.5)
    a = quand("levé") - CUTS[7]; q = back(prog(t, a - .1, a + .35))
    if q > .5:
        for i in range(9):
            an = -TAU / 4 + (i - 4) * .3; r = 130 + 25 * math.sin(t * 8)
            trait(c, 770 + r * math.cos(an), 690 + r * math.sin(an), 770 + (r + 60) * math.cos(an), 690 + (r + 60) * math.sin(an), 13, (1, .84, .25), prog(t, a + .2, a + .4))
    perso(c, 440, 840, 1.35, SACHA, t, regard=(.3, -.2), bouche=.9 * prog(t, a, a + .3), sourcil=-.2, pose="leve", main=max(0, q)); table(c, 1290)


def s8(c, t):
    cam(c, t, 8, 1.05, 1.12, 580, 1000); cantine(c, t, monde=.5)
    a = quand("enlevé") - CUTS[8]; q = smooth(prog(t, a - .1, a + .8))
    chaise(c, 740, 1245, 1.2)
    if q >= 1:
        for i in range(8):
            an = i * TAU / 8 + t; r = 175 + 14 * math.sin(t * 6)
            trait(c, 740 + r * math.cos(an), 1080 + r * .9 * math.sin(an), 740 + (r + 36) * math.cos(an), 1080 + (r + 36) * .9 * math.sin(an), 11, (1, .84, .25))
    sac(c, 740 - 690 * q, 1210 - 330 * math.sin(math.pi * q) + 260 * q, 1.05)
    perso(c, 330, 850, 1.05, SACHA, t, regard=(.7, -.4), bouche=.8, ouverte=parle(t, 8, "c'est")); table(c, 1200)


def duo(c, t, i, ouvN=0, ouvS=0, bS=.6, bN=.2, sN=0):
    cam(c, t, i, 1.0, 1.08); cantine(c, t, monde=.45)
    perso(c, 290, 880, 1.12, SACHA, t, regard=(.9, 0), bouche=bS, ouverte=ouvS)
    perso(c, 780, 895, 1.12, NINO, t, regard=(-.9, 0), bouche=bN, ouverte=ouvN, sourcil=sN); table(c, 1240)
    plateau(c, 290, 1230, .9); plateau(c, 790, 1230, .9)


def s9(c, t): duo(c, t, 9, ouvN=parle(t, 9, "tu"), sN=.5)


def s10(c, t):
    a = quand("l'année") - CUTS[10] - .15
    if t < a: return duo(c, t, 10, bS=.4 + .6 * prog(t, 0, .4))
    u = t - a; d = CUTS[11] - CUTS[10] - a                # souvenir, en bleu
    c.save(); z = 1.12 - .12 * smooth(u / d); c.translate(540, 960); c.scale(z, z); c.translate(-540, -960)
    cantine(c, t, sombre=.35); perso(c, 540, 1000, 1.0, SACHA, t, regard=(1.1 * math.sin(u * 1.5), .3), bouche=-.8, sourcil=1, pose="plateau")
    c.set_source_rgba(.16, .3, .66, .42); c.paint(); c.restore()
    if u < .35: c.set_source_rgba(1, 1, 1, 1 - u / .35); c.paint()


def s11(c, t):
    cam(c, t, 11, 1.0, 1.14, 540, 920); cantine(c, t, sombre=.12, monde=0)
    perso(c, 540, 890, 1.6, SACHA, t, regard=(.15, .25 - .3 * prog(t, 1, 1.6)), bouche=.2 + .75 * smooth(prog(t, 1.2, 2.2)), sourcil=.35); table(c, 1330)


def s12(c, t):
    d = CUTS[13] - CUTS[12]; o = smooth(prog(t, d - 1.7, d - .8))
    cam(c, t, 12, 1.12, 1.0); cantine(c, t, monde=.55)
    c.rectangle(560, 568, 460, 440); c.set_source_rgb(.55, .78, .74); c.fill(); porte(c, 790, 1010, .95, o, t)
    if o > 0:
        c.move_to(700, 620); c.line_to(880, 620); c.line_to(1160, 1500); c.line_to(380, 1500); c.close_path(); c.set_source_rgba(1, .93, .6, .34 * o); c.fill()
        perso(c, 790, 830, .42 * o, AUTRES[4], t, regard=(-.4, .2), bouche=-.2, sourcil=.9, pose="plateau")
    for k, (x, col) in enumerate(((655, (.86, .3, .3)), (905, (.3, .46, .85)))):
        chaise(c, x, 1250, .92); q = back(prog(t, quand("deux") - CUTS[12] - .3 + .25 * k, quand("deux") - CUTS[12] + .1 + .25 * k))
        if q > 0: sac(c, x, 1225 - 260 * (1 - min(q, 1)), .85 * min(1.1, q), col)
    perso(c, 170, 905, .85, SACHA, t, regard=(.9, -.3 * o), bouche=.95); perso(c, 430, 915, .85, NINO, t, regard=(.8, -.3 * o), bouche=.95)
    table(c, 1210); plateau(c, 170, 1200, .72); plateau(c, 430, 1200, .72)


def s13(c, t):
    c.set_source_rgb(.13, .11, .22); c.paint()
    text(c, "ET TOI,", 540, 520, 110, WHITE, t, .1)
    text(c, "QUI T'A FAIT", 540, 650, 104, (1, .84, .25), t, .4)
    text(c, "UNE PLACE ?", 540, 770, 112, (1, .84, .25), t, .6)
    q = back(prog(t, .8, 1.2))
    if q > 0: c.save(); c.translate(540, 1190); c.scale(q, q); chaise(c, 0, 0, 1.4); c.restore()
    text(c, "DIS-LE EN COMMENTAIRE", 540, 1390, 62, WHITE, t, 1.3)


def scene(i, f):
    def g(c, t):
        c.save(); f(c, t); c.restore(); T = t + CUTS[i]
        if i == 0 and t < 2.6:
            a = 1 - prog(t, 2.3, 2.6); c.push_group(); bloc(c, 170, 235, 740, 170, 40, (1, .84, .25), 12); text(c, "LA PLACE VIDE", 540, 320, 92, N); c.pop_group_to_source(); c.paint_with_alpha(a)
        if i < 13:
            for gr in GROUPES:
                if gr[0][1] - .06 <= T < gr[-1][2] + .22 and gr[0][1] < CUTS[i + 1]:
                    act = [k for k, m in enumerate(gr) if m[1] - .06 <= T]; dernier = gr
            if "dernier" in locals(): sous_titre(c, [m[0].upper() for m in dernier], act[-1])
    return g


def bande(chemin):
    """Voix au premier plan, piano doux et nappe derrière."""
    n = int(CUTS[-1] * SR); vx = np.zeros(n + SR); mus = np.zeros(n + 6 * SR); r = np.random.default_rng(2)
    for p, (_, t0, d) in zip(PISTES, LIGNES): k = int(t0 * SR); vx[k:k + len(p)] += p * (.16 / np.sqrt(np.mean(p[np.abs(p) > .02] ** 2)))
    vx = vx[:n]
    def note(t, f, v, d=3.2):
        x = np.arange(int(d * SR)) / SR; k = int(t * SR)
        s = sum(a * np.sin(TAU * f * h * x * (1 + .0004 * h * h)) * np.exp(-x * (1.1 + .9 * h)) for h, a in ((1, 1), (2, .34), (3, .12), (4, .05))) * np.minimum(x * 160, 1)
        mus[k:k + len(s)] += v * s[:len(mus) - k]
    bas = CUTS[7]                                        # avant la main levée : mineur ; après : majeur
    min_ = [(220, 261.6, 329.6), (174.6, 220, 261.6), (196, 233.1, 293.7), (164.8, 207.7, 246.9)]
    maj = [(261.6, 329.6, 392), (196, 246.9, 293.7), (220, 261.6, 329.6), (174.6, 220, 261.6)]
    t, i = 0., 0
    while t < CUTS[-1] - .5:
        ac = (min_ if t < bas - .3 else maj)[i % 4]; note(t, ac[0] / 2, .5, 4)
        for q, k in enumerate((0, 1, 2, 1, 2, 1)): note(t + .5 * q, ac[k] * (2 if q in (2, 4) else 1), .3 + .08 * r.random())
        x = np.arange(int(3.4 * SR)) / SR; k0 = int(t * SR); nap = sum(np.sin(TAU * f * x + f) for f in ac) * np.sin(np.pi * x / 3.4) ** 2 * .05; mus[k0:k0 + len(nap)] += nap
        t += 3; i += 1
    ir = r.standard_normal(int(1.6 * SR)) * np.exp(-np.arange(int(1.6 * SR)) / SR * 4); ir /= np.sqrt((ir ** 2).sum()); L = len(mus) + len(ir)
    mus = (mus + .3 * np.fft.irfft(np.fft.rfft(mus, L) * np.fft.rfft(ir, L), L)[:len(mus)])[:n]
    env = np.convolve(np.abs(vx), np.ones(SR // 3) / (SR // 3), "same"); mus *= .075 / np.sqrt(np.mean(mus ** 2)) * (1 - .5 * np.clip(env / .06, 0, 1))
    y = vx + mus; f = int(1.2 * SR); y[-f:] *= np.linspace(1, 0, f)
    sf.write(chemin, np.tanh(y * 1.1), SR, subtype="PCM_16")


if __name__ == "__main__":
    fs = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
    M = [(CUTS[i] + CUTS[i + 1]) / 2 for i in range(14)]
    print("durée", CUTS[-1], [round(x, 1) for x in CUTS])
    lancer("la-place-vide", [scene(i, f) for i, f in enumerate(fs)], CUTS, [(0, 0, 0)] * 14,
           [0] + M[:4] + [M[4] + .8] + M[5:7] + [CUTS[7] - 1] + [CUTS[8] - .5, CUTS[9] - 1, M[9], CUTS[10] + .4, CUTS[11] - 1.5, CUTS[12] - 1, M[12], CUTS[13] - .3, CUTS[14] - .5],
           fond=(33, 28, 56), halo=0, deco=None, lueur=False, zoom=False, son=bande)
