"""Moteur commun des vidéos TikTok 1080x1920 : texte, formes, fond, son, rendu.
Une vidéo = un fichier qui définit ses scènes (c, t) et appelle lancer()."""
import math, os, subprocess, sys, wave
from multiprocessing import get_context
import cairocffi as cairo, cv2, numpy as np

W, H, FPS = 1080, 1920, 30
PINK, AMBER, CYAN, VIOLET = (1, .25, .55), (1, .69, .2), (.2, .92, 1), (.72, .6, 1)
WHITE, DIM = (1, 1, 1), (.62, .62, .74)
ENCRE = (.13, .1, .16)
FONT = "Poppins Black" if "Poppins Black" in subprocess.run(["fc-list"], capture_output=True, text=True).stdout else "Poppins"
TAU = math.tau


def clamp(x): return max(0., min(1., x))
def prog(t, a, b): return clamp((t - a) / (b - a))
def smooth(x): return x * x * (3 - 2 * x)
def out(x): return 1 - (1 - x) ** 3
def back(x): return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def fr(n): return f"{int(n):,}".replace(",", " ")


def text(c, s, x, y, size, col, t=9, t0=0, rot=0, align="c"):
    """Text centred vertically on y; pops in at t0."""
    p = prog(t, t0, t0 + .28)
    if p <= 0: return
    c.save()
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    w = c.text_extents(s)[4]
    assert w <= 900, (s, w)
    c.translate(x, y + 50 * (1 - out(p)))
    c.rotate(rot)
    k = .5 + .5 * back(p)
    c.scale(k, k)
    c.set_source_rgba(*col, clamp(p * 3))
    c.move_to({"c": -w / 2, "l": 0, "r": -w}[align], size * .35)
    c.show_text(s)
    c.new_path()                   # else the next arc() draws a line from here
    c.restore()


def disc(c, x, y, r, col, a=1):
    c.arc(x, y, max(r, 0), 0, TAU); c.set_source_rgba(*col, a); c.fill()


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -TAU / 4, 0); c.arc(x + w - r, y + h - r, r, 0, TAU / 4)
    c.arc(x + r, y + h - r, r, TAU / 4, TAU / 2); c.arc(x + r, y + r, r, TAU / 2, TAU * .75)
    c.close_path()


def badge(c, n, col, t, mot="FAIT", encre=(.03, .02, .08)):
    p = back(prog(t, .05, .35))
    if p <= 0: return
    c.save(); c.translate(540, 285); c.scale(p, p)
    w = 86 + 30 * len(f"{mot} {n}")
    rrect(c, -w / 2, -44, w, 88, 44); c.set_source_rgb(*col); c.fill()
    text(c, f"{mot} {n}", 0, 0, 46, encre)
    c.restore()


def titre(c, t, lignes, y=410, t0=.2, pas=.3):
    """Lignes (texte, taille, couleur) empilées, qui arrivent l'une après l'autre."""
    for i, (s, size, col) in enumerate(lignes):
        y += size * .5 if i else 0
        text(c, s, 540, y, size, col, t, t0 + pas * i)
        y += size * .5 + 16


def coeur(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, .9)
    c.curve_to(-1.5, -.1, -.8, -1.1, 0, -.4); c.curve_to(.8, -1.1, 1.5, -.1, 0, .9)
    c.restore(); c.set_source_rgb(*col); c.fill()


def battement(t, bpm=120): return 1 + .16 * math.exp(-9 * ((t * bpm / 60) % 1))


def secousse(c, t, hit, force=20):
    if t > hit:
        s = force * math.exp(-7 * (t - hit)); c.translate(s * math.sin(t * 90), s * math.cos(t * 77))


def trait(c, x0, y0, x1, y1, ep, col, a=1):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(ep); c.set_source_rgba(*col, a)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()


def boite(c, x, y, w, h, r, col, a=1):
    if w > 0 and h > 0: rrect(c, x, y, w, h, min(r, w / 2, h / 2)); c.set_source_rgba(*col, a); c.fill()


class V: pass          # réglages de la vidéo, hérités par les processus de rendu (fork)


def lancer(nom, scenes, cuts, acc, stills, fond=(9, 7, 20), halo=42, deco="etoiles", lueur=True, chocs=(), tics=(), ton=1.0, zoom=True, son=None):
    """zoom=False : coupes franches ; son(chemin) remplace la musique ; fond = RVB 0-255 ; deco = etoiles | bulles | None ; chocs, tics = instants (s) des sons."""
    V.nom, V.scenes, V.cuts, V.acc, V.fond, V.halo, V.deco, V.lueur, V.bg = nom, scenes, cuts, acc, fond, halo, deco, lueur, None
    V.chocs, V.tics, V.ton, V.zoom = chocs, tics, ton, zoom
    n = len(scenes)
    assert n == len(acc) == len(cuts) - 1
    if sys.argv[1:] == ["stills"]:
        im = [cv2.resize(frame(t)[..., :3], (432, 768), interpolation=cv2.INTER_AREA) for t in stills]
        im += [im[0] * 0] * (-len(im) % 6)
        cv2.imwrite("stills.jpg", np.vstack([np.hstack(im[k:k + 6]) for k in range(0, len(im), 6)]))
        return
    with get_context("fork").Pool(2) as p: p.map(render, range(n), chunksize=1)
    (son or audio)("son.wav")
    open("l.txt", "w").write("".join(f"file 's{i}.mp4'\n" for i in range(n)))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "l.txt", "-i", "son.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", nom + ".mp4"], check=True)


def fonds():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.exp(-(((xx - 540) / 620) ** 2 + ((yy - 980) / 760) ** 2))
    noise = np.random.default_rng(1).random((H, W, 1), np.float32) * 1.6
    return [np.dstack([np.array(V.fond[::-1], np.float32) + g[..., None] * np.array(col[::-1], np.float32) * V.halo + noise,
                       np.zeros((H, W), np.float32)]).clip(0, 255).astype(np.uint8) for col in V.acc]


rng = np.random.default_rng(7)
STARS = np.column_stack([rng.uniform(-1.5, 1.5, 420), rng.uniform(-2.4, 2.4, 420), rng.random(420)])


def travel(t): return .06 * t + sum(.7 * smooth(prog(t, k - .3, k + .3)) for k in V.cuts[1:-1])


def stars(c, t):
    d0, d1 = travel(t), travel(t - 1 / FPS)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for x, y, z in STARS:
        z0 = (z - d0) % 1 + .06
        z1 = z0 + (d0 - d1) * 1.5
        c.set_source_rgba(.85, .88, 1, clamp(1.15 - z0) * .8)
        c.set_line_width(1.5 + 3 * (1 - z0) ** 2)
        c.move_to(540 + 300 * x / z1, 960 + 300 * y / z1); c.line_to(540.5 + 300 * x / z0, 960 + 300 * y / z0); c.stroke()


def bulles(c, t):
    for x, y, z in STARS[:70]:
        yy = 1940 - (y * 400 + 960 + t * (60 + 90 * z)) % 1980
        c.arc(540 + 360 * x + 14 * math.sin(t * 2 + z * 9), yy, 4 + 13 * z, 0, TAU)
        c.set_source_rgba(.7, .95, 1, .1 + .16 * z); c.set_line_width(3); c.stroke()


def frame(t):
    V.bg = V.bg or fonds()
    BG, CUTS, n = V.bg, V.cuts, len(V.scenes)
    i = max(k for k in range(n) if t >= CUTS[k] - 1e-6)
    a, b = CUTS[i], CUTS[i + 1]
    buf = BG[i].copy()
    if i and t < a + .3: buf = cv2.addWeighted(BG[i - 1], 1 - (t - a) / .3, buf, (t - a) / .3, 0)
    c = cairo.Context(cairo.ImageSurface.create_for_data(memoryview(buf.reshape(-1)), cairo.FORMAT_RGB24, W, H))
    if V.deco == "etoiles": stars(c, t)
    if V.deco == "bulles": bulles(c, t)
    e = prog(t, b - .18, b) if V.zoom and i < n - 1 else 0           # exit: fly through the text
    c.save()
    if e:
        k = 1 + .6 * e * e; c.translate(540, 960); c.scale(k, k); c.translate(-540, -960); c.push_group()
    V.scenes[i](c, t - a)
    if e: c.pop_group_to_source(); c.paint_with_alpha(1 - e)
    c.restore()
    if not V.lueur: return buf
    s = cv2.subtract(cv2.resize(buf, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (70, 70, 70, 0))
    glow = cv2.addWeighted(cv2.GaussianBlur(s, (0, 0), 5), .4, cv2.GaussianBlur(s, (0, 0), 18), .5, 0)
    return cv2.add(buf, cv2.resize(glow, (W, H), interpolation=cv2.INTER_LINEAR))


def render(i):
    CUTS = V.cuts
    name, tmp = f"s{i}.mp4", f"s{i}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(round(CUTS[i] * FPS), round(CUTS[i + 1] * FPS)): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    os.replace(tmp, name)


# ---------- sound: everything is synthesised, so no rights issue ----------
def audio(path):
    CUTS = V.cuts
    sr = 44100; N = int(CUTS[-1] * sr); mix = np.zeros(N + sr * 3); r = np.random.default_rng(3)
    def add(t, s, v): k = int(t * sr); mix[k:k + len(s)] += v * s[:len(mix) - k]
    T = lambda d: np.arange(int(d * sr)) / sr
    x = T(.35); kick = np.sin(TAU * (48 * x + 9 * (1 - np.exp(-x * 28)))) * np.exp(-x * 11)
    x = T(.06); hat = np.diff(r.standard_normal(len(x) + 1)) * np.exp(-x * 80)
    x = T(.2); clap = np.diff(r.standard_normal(len(x) + 1)) * np.exp(-x * 24)
    x = T(1.6); boom = np.sin(TAU * (34 * x + 14 * (1 - np.exp(-x * 9)))) * np.exp(-x * 2.8)
    x = T(.6); whoosh = np.convolve(r.standard_normal(len(x)), np.ones(12) / 12, "same") * np.sin(np.pi * x / .6) ** 3
    x = T(.09); tick = np.sin(TAU * 1400 * x) * np.exp(-x * 60)
    notes = [n * V.ton for n in (55, 55, 43.65, 49)]                      # A A F G, one per bar
    for b in range(int(CUTS[-1] * 2)):
        t = b / 2; add(t, kick, .75); add(t + .25, hat, .09)
        if b % 2: add(t, clap, .13)
        f = notes[b // 4 % 4]
        for h in range(2):
            x = T(.23); add(t + h / 4, np.tanh(2 * np.sin(TAU * f * (1 + h) * x)) * np.exp(-x * 9) * np.minimum(x * 300, 1), .22)
        x = T(.45)
        for q, m in enumerate((4, 4.757, 5.993, 8)):  # minor arpeggio
            add(t + q / 8, np.sin(TAU * f * m * x) * np.exp(-x * 9) * np.minimum(x * 200, 1), .085)
    for k in CUTS[1:-1]: add(k - .35, whoosh, .9); add(k, boom, .35)
    add(0, boom, .5)
    for k in V.chocs: add(k, boom, .95)
    for k in V.tics: add(k, tick, .4)
    mix = np.tanh(mix[:N] * .9); mix[-int(.25 * sr):] *= np.linspace(1, 0, int(.25 * sr))
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 30000).astype("<i2").tobytes())
