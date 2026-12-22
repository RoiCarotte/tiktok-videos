"""3 faits fous sur l'espace - TikTok 1080x1920.
python3 espace.py stills | python3 espace.py render"""
import math, os, subprocess, sys, wave
from multiprocessing import Pool
import cairocffi as cairo, cv2, numpy as np

W, H, FPS = 1080, 1920, 30
CUTS = [0, 2.5, 8.5, 13.5, 18.5, 21]
PINK, AMBER, CYAN, VIOLET = (1, .25, .55), (1, .69, .2), (.2, .92, 1), (.72, .6, 1)
WHITE, DIM = (1, 1, 1), (.62, .62, .74)
ACC = [PINK, AMBER, CYAN, VIOLET, PINK]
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


def badge(c, n, col, t):
    p = back(prog(t, .05, .35))
    if p <= 0: return
    c.save(); c.translate(540, 285); c.scale(p, p)
    rrect(c, -125, -44, 250, 88, 44); c.set_source_rgb(*col); c.fill()
    text(c, f"FAIT {n}", 0, 0, 50, (.03, .02, .08))
    c.restore()


# ---------- scenes (t = seconds since scene start) ----------
def hook(c, t):
    t += .35                       # frame 0 is already readable: it is the cover
    for i, (rx, ry) in enumerate([(400, 120), (460, 150)]):
        c.save(); c.translate(540, 640); c.rotate(-.32); c.scale(rx, ry)
        c.arc(0, 0, 1, 0, TAU); c.restore()
        c.set_source_rgba(*PINK, .75 - .4 * i); c.set_line_width(7 - 3 * i); c.stroke()
    text(c, "3", 540, 640, 640 * (1 + .03 * math.sin(t * TAU * 2)), WHITE)
    c.save(); c.translate(540, 640); c.rotate(-.32)
    a = t * 2.6
    disc(c, 400 * math.cos(a), 120 * math.sin(a), 34, AMBER)
    c.restore()
    text(c, "FAITS SUR L'ESPACE", 540, 1040, 82, PINK)
    text(c, "QUI VONT TE", 540, 1170, 72, WHITE, t, .55)
    text(c, "RETOURNER", 540, 1290, 124, WHITE, t, .8, TAU * back(prog(t, 1.25, 1.85)))
    text(c, "LE CERVEAU", 540, 1410, 98, WHITE, t, 1.05)


def venus(c, t):
    badge(c, 1, AMBER, t)
    text(c, "SUR VÉNUS", 540, 415, 84, WHITE, t, .2)
    text(c, "UN JOUR", 540, 535, 138, AMBER, t, .5)
    text(c, "EST PLUS LONG", 540, 655, 84, WHITE, t, .8)
    text(c, "QU'UNE ANNÉE", 540, 755, 98, WHITE, t, 1.1)
    a = out(prog(t, .9, 1.3))
    if a <= 0: return
    # one orbit = 225 days, one spin = 243 days: pause at 225 so the gap is visible
    d = 225 * smooth(prog(t, 1.5, 3.5)) + 18 * smooth(prog(t, 3.9, 4.7))
    cx, cy, R = 540, 1075, 172 * a
    c.set_line_width(4); c.set_source_rgba(1, 1, 1, .25); c.arc(cx, cy, R, 0, TAU); c.stroke()
    ang = -TAU / 4 - TAU * d / 225
    c.set_line_width(12); c.set_source_rgb(*AMBER)
    c.arc_negative(cx, cy, R, -TAU / 4, max(ang, -TAU / 4 - TAU + 1e-3)) if d > 0 else None
    c.stroke()
    disc(c, cx, cy, (68 + 3 * math.sin(t * 7)) * a, (1, .9, .5))
    vx, vy = cx + R * math.cos(ang), cy + R * math.sin(ang)
    c.save(); c.translate(vx, vy); c.rotate(TAU * d / 243)      # retrograde: opposite to orbit
    disc(c, 0, 0, 50 * a, (.86, .5, .16)); c.save(); c.arc(0, 0, 50 * a, 0, TAU); c.clip()
    c.set_source_rgba(1, .85, .55, .5)
    for y in (-38, -4, 28): c.rectangle(-70, y, 140, 13); c.fill()
    c.restore()
    c.set_source_rgb(1, 1, 1); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, 0); c.line_to(0, -68 * a); c.stroke(); disc(c, 0, -68 * a, 10, WHITE)
    c.restore()
    for y, name, m, col, end in ((1375, "1 ANNÉE", 225, WHITE, 3.5), (1490, "1 JOUR", 243, AMBER, 4.7)):
        text(c, name, 130, y - 38, 42, col, t, 1.2, align="l")
        text(c, f"{min(d, m):.0f} jours terrestres", 950, y - 38, 42, col, t, 1.2, align="r")
        rrect(c, 130, y, 820, 26, 13); c.set_source_rgba(1, 1, 1, .13 * a); c.fill()
        w = 820 * min(d, m) / 243
        if w > 26:
            k = 8 * math.sin(math.pi * prog(t, end, end + .3))
            rrect(c, 130, y - k / 2, w, 26 + k, 13); c.set_source_rgb(*col); c.fill()


def neutron(c, t):
    hit = 2.5
    if t > hit:
        s = 22 * math.exp(-7 * (t - hit)); c.translate(s * math.sin(t * 90), s * math.cos(t * 77))
    badge(c, 2, CYAN, t)
    text(c, "UNE PETITE CUILLÈRE", 540, 415, 74, WHITE, t, .2)
    text(c, "D'ÉTOILE À NEUTRONS", 540, 515, 74, CYAN, t, .5)
    text(c, "PÈSE ENVIRON", 540, 610, 58, WHITE, t, .8)
    n = 10 ** (9 * smooth(prog(t, 1.1, hit)))
    big = 1 + .18 * math.exp(-6 * (t - hit)) if t > hit else 1
    text(c, fr(n), 540, 730, 116 * min(big, 1.1), CYAN if t > hit else WHITE, t, 1.0)
    text(c, "TONNES", 540, 845, 84, WHITE, t, 1.0)
    a = prog(t, .8, 1.1)
    if a <= 0: return
    tilt = .2 * out(a) if t < hit else .2 * math.exp(-4 * (t - hit)) * math.cos(13 * (t - hit))
    px, py = 540, 1290
    c.move_to(px, py); c.line_to(px - 85, py + 130); c.line_to(px + 85, py + 130); c.close_path()
    c.set_source_rgba(.45, .43, .66, a); c.fill()
    c.save(); c.translate(px, py); c.rotate(tilt)
    rrect(c, -390, -12, 780, 24, 12); c.set_source_rgba(1, 1, 1, a); c.fill()
    # mountain
    pts = [(95, -12), (165, -110), (195, -88), (250, -215), (300, -120), (322, -138), (385, -12)]
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgba(.45, .43, .72, a); c.fill()
    c.move_to(250, -215); [c.line_to(*p) for p in ((219, -143), (240, -158), (256, -138), (274, -160), (284, -149))]
    c.close_path(); c.set_source_rgba(1, 1, 1, a); c.fill()
    # spoon falls from the sky and lands at `hit`
    p = prog(t, hit - .45, hit)
    if p > 0:
        c.translate(-235, -44 - 260 * (1 - p * p)); c.push_group()
        disc(c, 0, -14, 40 + 3 * math.sin(t * 25), CYAN); disc(c, 0, -14, 25, WHITE)
        c.save(); c.scale(74, 34); c.arc(0, 0, 1, 0, TAU / 2); c.close_path(); c.restore()
        c.set_source_rgb(.86, .88, .95); c.fill()
        c.set_source_rgb(.86, .88, .95); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(66, 3); c.curve_to(110, -20, 130, -60, 190, -92); c.stroke()
        c.pop_group_to_source(); c.paint_with_alpha(clamp(p * 3))
    c.restore()
    text(c, "AUTANT QUE L'EVEREST", 540, 1490, 64, WHITE, t, hit + .5)


def boot(c):
    """Boot sole, about 200x430, centred on 0,0."""
    def path():
        c.move_to(-62, 205)
        c.curve_to(-95, 120, -62, 70, -78, 10); c.curve_to(-120, -110, -85, -215, 5, -215)
        c.curve_to(100, -215, 118, -100, 82, 10); c.curve_to(64, 70, 92, 120, 62, 205)
        c.curve_to(35, 228, -35, 228, -62, 205); c.close_path()
    path(); c.set_source_rgb(.2, .18, .3); c.fill()
    path(); c.save(); c.clip(); c.set_source_rgb(.52, .49, .66); c.set_line_width(14)
    for y in range(-185, 215, 34): c.move_to(-130, y); c.line_to(130, y)
    c.stroke(); c.restore()
    path(); c.set_source_rgb(.93, .91, 1); c.set_line_width(8); c.stroke()


CRATERS = [(-215, -120, 48), (205, -170, 36), (225, 90, 58), (-190, 150, 40), (-90, -255, 24), (110, 262, 30), (-262, 25, 20)]


def moon(c, t):
    hit = 1.5
    if t > hit:
        s = 20 * math.exp(-7 * (t - hit)); c.translate(s * math.sin(t * 90), s * math.cos(t * 77))
    badge(c, 3, VIOLET, t)
    text(c, "LES TRACES DE PAS", 540, 415, 80, WHITE, t, .2)
    text(c, "SUR LA LUNE", 540, 530, 122, VIOLET, t, .5)
    text(c, "SONT TOUJOURS LÀ", 540, 645, 80, WHITE, t, .8)
    a = back(prog(t, .3, .7))
    c.save(); c.translate(540, 1015); c.scale(a, a) if a > 0 else c.scale(.001, .001)
    disc(c, 0, 0, 310, (.54, .52, .65))
    for x, y, r in CRATERS: disc(c, x, y, r, (.42, .4, .53)); disc(c, x + r * .12, y + r * .14, r * .8, (.48, .46, .59))
    if t > hit:                                   # dust ring kicked up by the step
        q = prog(t, hit, hit + .6)
        for i in range(26):
            an = i * TAU / 26 + .3 * (i % 3); r = 120 + (200 + 40 * (i % 4)) * out(q)
            disc(c, r * math.cos(an), r * math.sin(an), 13 * (1 - q), WHITE, 1 - q)
    p = prog(t, hit - .2, hit)
    if p > 0:
        c.rotate(.2); k = 2.6 - 1.6 * p * p; c.scale(k, k); c.push_group(); boot(c); c.pop_group_to_source(); c.paint_with_alpha(p)
    c.restore()
    if t < 3.0:
        text(c, "PAS DE VENT.", 540, 1390, 76, WHITE, t, 1.9)
        text(c, "PAS DE PLUIE.", 540, 1485, 76, WHITE, t, 2.3)
    else:
        text(c, "ET POUR AU MOINS", 540, 1385, 58, WHITE, t, 3.0)
        text(c, "1 MILLION D'ANNÉES", 540, 1480, 82, VIOLET, t, 3.2)


def outro(c, t):
    text(c, "LEQUEL T'A LE", 540, 520, 92, WHITE, t, .05)
    text(c, "PLUS CHOQUÉ ?", 540, 640, 104, PINK, t, .25)
    for i, col in enumerate((AMBER, CYAN, VIOLET)):
        p = back(prog(t, .5 + .15 * i, .8 + .15 * i))
        if p <= 0: continue
        x, y = 240 + 300 * i, 940 - 26 * abs(math.sin((t - .15 * i) * TAU))
        c.set_line_width(10); c.set_source_rgb(*col); c.arc(x, y, 122 * p, 0, TAU); c.stroke()
        text(c, str(i + 1), x, y, 170, col, t, .5 + .15 * i)
    text(c, "DIS-LE EN", 540, 1230, 72, WHITE, t, 1.0)
    text(c, "COMMENTAIRE", 540, 1335, 100, WHITE, t, 1.15)


SCENES = [hook, venus, neutron, moon, outro]


# ---------- background ----------
def backgrounds():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.exp(-(((xx - 540) / 620) ** 2 + ((yy - 980) / 760) ** 2))
    noise = np.random.default_rng(1).random((H, W, 1), np.float32) * 1.6     # dither against banding
    res = []
    for col in ACC:
        im = np.array([20, 7, 9], np.float32) + g[..., None] * np.array(col[::-1], np.float32) * 42 + noise
        res.append(np.dstack([im, np.zeros((H, W), np.float32)]).clip(0, 255).astype(np.uint8))
    return res


rng = np.random.default_rng(7)
STARS = np.column_stack([rng.uniform(-1.5, 1.5, 420), rng.uniform(-2.4, 2.4, 420), rng.random(420)])


def travel(t): return .06 * t + sum(.7 * smooth(prog(t, k - .3, k + .3)) for k in CUTS[1:-1])


def stars(c, t):
    d0, d1 = travel(t), travel(t - 1 / FPS)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for x, y, z in STARS:
        z0 = (z - d0) % 1 + .06
        z1 = z0 + (d0 - d1) * 1.5
        c.set_source_rgba(.85, .88, 1, clamp(1.15 - z0) * .8)
        c.set_line_width(1.5 + 3 * (1 - z0) ** 2)
        c.move_to(540 + 300 * x / z1, 960 + 300 * y / z1); c.line_to(540.5 + 300 * x / z0, 960 + 300 * y / z0); c.stroke()


BG = None


def frame(t):
    global BG
    BG = BG or backgrounds()
    i = max(k for k in range(5) if t >= CUTS[k] - 1e-6)
    a, b = CUTS[i], CUTS[i + 1]
    buf = BG[i].copy()
    if i and t < a + .3: buf = cv2.addWeighted(BG[i - 1], 1 - (t - a) / .3, buf, (t - a) / .3, 0)
    c = cairo.Context(cairo.ImageSurface.create_for_data(memoryview(buf.reshape(-1)), cairo.FORMAT_RGB24, W, H))
    stars(c, t)
    e = prog(t, b - .18, b) if i < 4 else 0           # exit: fly through the text
    c.save()
    if e:
        k = 1 + .6 * e * e; c.translate(540, 960); c.scale(k, k); c.translate(-540, -960); c.push_group()
    SCENES[i](c, t - a)
    if e: c.pop_group_to_source(); c.paint_with_alpha(1 - e)
    c.restore()
    s = cv2.subtract(cv2.resize(buf, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (70, 70, 70, 0))
    glow = cv2.addWeighted(cv2.GaussianBlur(s, (0, 0), 5), .4, cv2.GaussianBlur(s, (0, 0), 18), .5, 0)
    return cv2.add(buf, cv2.resize(glow, (W, H), interpolation=cv2.INTER_LINEAR))


def render(i):
    name, tmp = f"s{i}.mp4", f"s{i}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(round(CUTS[i] * FPS), round(CUTS[i + 1] * FPS)): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    os.replace(tmp, name)


# ---------- sound: everything is synthesised, so no rights issue ----------
def audio(path):
    sr = 44100; N = int(CUTS[-1] * sr); mix = np.zeros(N + sr * 3); r = np.random.default_rng(3)
    def add(t, s, v): k = int(t * sr); mix[k:k + len(s)] += v * s[:len(mix) - k]
    T = lambda d: np.arange(int(d * sr)) / sr
    x = T(.35); kick = np.sin(TAU * (48 * x + 9 * (1 - np.exp(-x * 28)))) * np.exp(-x * 11)
    x = T(.06); hat = np.diff(r.standard_normal(len(x) + 1)) * np.exp(-x * 80)
    x = T(.2); clap = np.diff(r.standard_normal(len(x) + 1)) * np.exp(-x * 24)
    x = T(1.6); boom = np.sin(TAU * (34 * x + 14 * (1 - np.exp(-x * 9)))) * np.exp(-x * 2.8)
    x = T(.6); whoosh = np.convolve(r.standard_normal(len(x)), np.ones(12) / 12, "same") * np.sin(np.pi * x / .6) ** 3
    x = T(.09); tick = np.sin(TAU * 1400 * x) * np.exp(-x * 60)
    notes = [55, 55, 43.65, 49]                      # A A F G, one per bar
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
    add(0, boom, .5); add(CUTS[2] + 2.5, boom, 1); add(CUTS[3] + 1.5, boom, .9)
    for i in range(3): add(CUTS[4] + .5 + .15 * i, tick, .3)
    for e in (3.5, 4.7): add(CUTS[1] + e, tick, .4)
    mix = np.tanh(mix[:N] * .9); mix[-int(.25 * sr):] *= np.linspace(1, 0, int(.25 * sr))
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 30000).astype("<i2").tobytes())


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = [1.2, 4.3, 5.2, 7.6, 10.8, 10.95, 14.95, 15.2, 17.9, 20.4]
        sheet = [cv2.resize(frame(t)[..., :3], (540, 960), interpolation=cv2.INTER_AREA) for t in ts]
        cv2.imwrite("stills.jpg", np.vstack([np.hstack(sheet[:5]), np.hstack(sheet[5:])]))
    else:
        with Pool(2) as p: p.map(render, range(5), chunksize=1)
        audio("son.wav")
        open("l.txt", "w").write("".join(f"file 's{i}.mp4'\n" for i in range(5)))
        subprocess.run("ffmpeg -y -v error -f concat -i l.txt -i son.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -movflags +faststart 3-faits-fous-espace.mp4", shell=True, check=True)
