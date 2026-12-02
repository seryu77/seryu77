#!/usr/bin/env python3
"""Generate the pixel arcade SVG assets for the seryu77 profile README.

Run from the repo root:  python3 scripts/gen.py
All art is drawn from scratch as pixel rects. Animations are plain CSS
inside each SVG, so they play when GitHub shows the SVG as an image.
"""
import math
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- palette
BG = "#000000"
WALL = "#2121DE"
DOT = "#FFB897"
PAC = "#FFFF00"
WHITE = "#DEDEFF"
RED = "#FF0000"
PINK = "#FFB8FF"
CYAN = "#00FFFF"
ORANGE = "#FFB852"
GHOSTS = [RED, PINK, CYAN, ORANGE]

# ---------------------------------------------------------------- 5x7 font
F = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".####"],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#.#.#", "#..##", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["#####", "...#.", "..#..", "...#.", "....#", "#...#", ".###."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": ["..##.", ".#...", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "...#.", ".##.."],
    " ": ["....."] * 7,
    ".": [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    ",": [".....", ".....", ".....", ".....", ".##..", "..#..", ".#..."],
    ":": [".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."],
    "-": [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    "/": ["....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."],
    "&": [".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"],
    "!": ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    "?": [".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."],
    ">": [".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."],
    "<": ["...#.", "..#..", ".#...", "#....", ".#...", "..#..", "...#."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "(": ["...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."],
    ")": [".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."],
    "'": ["..#..", "..#..", ".#...", ".....", ".....", ".....", "....."],
    "=": [".....", ".....", "#####", ".....", "#####", ".....", "....."],
}


def glyph_path(ch, x, y, p):
    rows = F[ch.upper()]
    d = []
    for j, row in enumerate(rows):
        i = 0
        while i < 5:
            if row[i] == "#":
                k = i
                while k < 5 and row[k] == "#":
                    k += 1
                d.append(f"M{x+i*p:g} {y+j*p:g}h{(k-i)*p:g}v{p:g}h{-(k-i)*p:g}z")
                i = k
            else:
                i += 1
    return "".join(d)


def text_w(s, p):
    return len(s) * 6 * p - p


def text(s, x, y, p, fill, cls="", per_char=False, attrs=""):
    """Pixel text. Returns svg markup. per_char wraps each glyph in its own <path>."""
    c = f' class="{cls}"' if cls else ""
    if per_char:
        out = []
        for i, ch in enumerate(s):
            d = glyph_path(ch, x + i * 6 * p, y, p)
            if d:
                out.append(f'<path class="{cls}{i}" fill="{fill}" d="{d}"/>')
        return f"<g{c} {attrs}>" + "".join(out) + "</g>"
    d = "".join(glyph_path(ch, x + i * 6 * p, y, p) for i, ch in enumerate(s))
    return f'<path{c} {attrs} fill="{fill}" d="{d}"/>'


def text_c(s, cx, y, p, fill, **kw):
    return text(s, cx - text_w(s, p) / 2, y, p, fill, **kw)


# ---------------------------------------------------------------- sprites
def bitmap_path(rows, p, ox, oy, ch="#"):
    d = []
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c == ch:
                d.append(f"M{ox+i*p:g} {oy+j*p:g}h{p:g}v{p:g}h{-p:g}z")
    return "".join(d)


def pac_rows(mouth_deg):
    n, r = 13, 6.6
    rows = []
    for j in range(n):
        row = ""
        for i in range(n):
            dx, dy = i - 6, j - 6
            inside = dx * dx + dy * dy <= r * r
            if inside and mouth_deg > 0 and dx > 0:
                ang = abs(math.degrees(math.atan2(dy, dx)))
                if ang < mouth_deg:
                    inside = False
            row += "#" if inside else "."
        rows.append(row)
    return rows


def pacman(p, cls="pac"):
    """Centered pacman with a 4 frame chomp. Use .chomp classes."""
    o = -6.5 * p
    frames = [pac_rows(48), pac_rows(24), pac_rows(0), pac_rows(24)]
    g = "".join(
        f'<path class="q{k}" fill="{PAC}" d="{bitmap_path(fr, p, o, o)}"/>'
        for k, fr in enumerate(frames)
    )
    return f'<g class="{cls}">{g}</g>'


GHOST_A = [
    ".....####.....",
    "...########...",
    "..##########..",
    ".############.",
    ".############.",
    "##############",
    "##############",
    "##############",
    "##############",
    "##############",
    "##############",
    "##############",
    "##.###..###.##",
    "#...##..##...#",
]
GHOST_B = GHOST_A[:12] + ["####.####.####", ".##...##...##."]
EYE_W = [
    "..............",
    "..............",
    "..............",
    "..##....##....",
    ".####..####...",
    ".####..####...",
    ".####..####...",
    "..##....##....",
]
PUPIL_R = [
    "..............",
    "..............",
    "..............",
    "..............",
    "..............",
    "...##....##...",
    "...##....##...",
]
FR_FACE = [
    "..............",
    "..............",
    "..............",
    "..............",
    "..............",
    "....##..##....",
    "....##..##....",
    "..............",
    "..............",
    ".##..##..##...",
    "#..##..##..#..",
]


def ghost(p, color, cls=""):
    o = -7 * p
    body_a = bitmap_path(GHOST_A, p, o, o)
    body_b = bitmap_path(GHOST_B, p, o, o)
    eyes = bitmap_path(EYE_W, p, o + p, o)
    pupils = bitmap_path(PUPIL_R, p, o + p, o)
    return (
        f'<g class="{cls}">'
        f'<path class="sk0" fill="{color}" d="{body_a}"/>'
        f'<path class="sk1" fill="{color}" d="{body_b}"/>'
        f'<path fill="{WHITE}" d="{eyes}"/><path fill="{WALL}" d="{pupils}"/></g>'
    )


def ghost_scared(p, cls=""):
    o = -7 * p
    body_a = bitmap_path(GHOST_A, p, o, o)
    body_b = bitmap_path(GHOST_B, p, o, o)
    face = bitmap_path(FR_FACE, p, o + p, o)
    return (
        f'<g class="{cls}">'
        f'<path class="sk0" fill="{WALL}" d="{body_a}"/>'
        f'<path class="sk1" fill="{WALL}" d="{body_b}"/>'
        f'<path class="fl" fill="{DOT}" d="{face}"/></g>'
    )


BASE_CSS = """
.q0{animation:q0 .32s steps(1) infinite}.q1{animation:q1 .32s steps(1) infinite}
.q2{animation:q2 .32s steps(1) infinite}.q3{animation:q3 .32s steps(1) infinite}
@keyframes q0{0%{opacity:1}25%,100%{opacity:0}}
@keyframes q1{0%,25%{opacity:0}25.01%{opacity:1}50%,100%{opacity:0}}
@keyframes q2{0%,50%{opacity:0}50.01%{opacity:1}75%,100%{opacity:0}}
@keyframes q3{0%,75%{opacity:0}75.01%,100%{opacity:1}}
.sk0{animation:sk0 .3s steps(1) infinite}.sk1{animation:sk1 .3s steps(1) infinite}
@keyframes sk0{0%{opacity:1}50%,100%{opacity:0}}
@keyframes sk1{0%{opacity:0}50%,100%{opacity:1}}
.blink{animation:blink 1s steps(1) infinite}
@keyframes blink{0%{opacity:1}50%,100%{opacity:0}}
.pellet{animation:pel .5s steps(1) infinite}
@keyframes pel{0%{opacity:1}50%,100%{opacity:.15}}
"""


def svg(w, h, body, css, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
        f"<title>{title}</title><style>{BASE_CSS}{css}</style>"
        f'<defs><clipPath id="in"><rect x="22" y="0" width="{w-44}" height="{h}"/></clipPath></defs>'
        f'<rect width="{w}" height="{h}" rx="12" fill="{BG}"/>{body}</svg>'
    )


def frame(w, h, inset=8):
    a = inset
    b = inset + 6
    return (
        f'<rect x="{a}" y="{a}" width="{w-2*a}" height="{h-2*a}" rx="12" fill="none" stroke="{WALL}" stroke-width="3"/>'
        f'<rect x="{b}" y="{b}" width="{w-2*b}" height="{h-2*b}" rx="8" fill="none" stroke="{WALL}" stroke-width="3"/>'
    )


def kf(name, stops):
    body = "".join(f"{pct:.3f}%{{{css}}}" for pct, css in stops)
    return f"@keyframes {name}{{{body}}}"


def pct(t, T):
    return max(0.0, min(100.0, t / T * 100))


# ---------------------------------------------------------------- chase lane
def chase_lane(w, lane_y, p, prefix, ghosts=4, speed=150, x_start=-30,
               pellet_x=None, dot_from=40, dot_step=25, show_scores=True):
    """Pacman eats dots to a power pellet, then turns and eats the ghosts.

    Returns (body, css, T, catch_times).
    """
    if pellet_x is None:
        pellet_x = w - 80
    gap = 50 * p / 3
    fast = speed * 2
    t_p = (pellet_x - x_start) / speed
    catches = [(i + 1) * gap / (fast - speed) for i in range(ghosts)]
    t_end = t_p + (pellet_x + 50) / fast
    T = t_end + 0.8

    css, body = [], []
    # dots
    x = dot_from
    k = 0
    while x < pellet_x - 20:
        te = (x - x_start) / speed
        a = pct(te, T)
        css.append(kf(f"{prefix}d{k}", [(0, "opacity:1"), (a, "opacity:1"), (a + 0.05, "opacity:0"),
                                         (96, "opacity:0"), (98, "opacity:1"), (100, "opacity:1")]))
        css.append(f".{prefix}d{k}{{animation:{prefix}d{k} {T:.3f}s linear infinite}}")
        s = max(2, p)
        body.append(f'<rect class="{prefix}d{k}" x="{x - s/2:g}" y="{lane_y - s/2:g}" width="{s:g}" height="{s:g}" fill="{DOT}"/>')
        x += dot_step
        k += 1
    # power pellet
    a = pct(t_p, T)
    css.append(kf(f"{prefix}pp", [(0, "opacity:1"), (a, "opacity:1"), (a + 0.05, "opacity:0"),
                                   (96, "opacity:0"), (98, "opacity:1"), (100, "opacity:1")]))
    css.append(f".{prefix}pp{{animation:{prefix}pp {T:.3f}s linear infinite}}")
    r = 2.5 * p
    body.append(f'<g class="{prefix}pp"><rect class="pellet" x="{pellet_x-r:g}" y="{lane_y-r:g}" width="{2*r:g}" height="{2*r:g}" rx="{p:g}" fill="{DOT}"/></g>')

    # ghosts
    for i in range(ghosts):
        off = gap * (i + 1)
        x0 = x_start - off
        x1 = pellet_x - off
        tc = t_p + catches[i]
        xc = pellet_x - fast * catches[i]
        a1, ac = pct(t_p, T), pct(tc, T)
        css.append(kf(f"{prefix}g{i}", [
            (0, f"transform:translate({x0:.1f}px,{lane_y}px);opacity:1"),
            (a1, f"transform:translate({x1:.1f}px,{lane_y}px);opacity:1"),
            (ac, f"transform:translate({xc:.1f}px,{lane_y}px);opacity:1"),
            (ac + 0.05, f"transform:translate({xc:.1f}px,{lane_y}px);opacity:0"),
            (100, f"transform:translate({xc:.1f}px,{lane_y}px);opacity:0"),
        ]))
        css.append(f".{prefix}g{i}{{animation:{prefix}g{i} {T:.3f}s linear infinite}}")
        css.append(kf(f"{prefix}n", [(0, "opacity:1"), (a1, "opacity:1"), (a1 + 0.05, "opacity:0"), (100, "opacity:0")]))
        css.append(kf(f"{prefix}f", [(0, "opacity:0"), (a1, "opacity:0"), (a1 + 0.05, "opacity:1"), (100, "opacity:1")]))
        body.append(
            f'<g class="{prefix}g{i}"><g class="{prefix}nn">{ghost(p, GHOSTS[i % 4])}</g>'
            f'<g class="{prefix}ff">{ghost_scared(p)}</g></g>'
        )
        if show_scores:
            val = str(200 * 2 ** i)
            sp = max(1, p - 1)
            css.append(kf(f"{prefix}s{i}", [(0, "opacity:0"), (ac, "opacity:0"), (ac + 0.05, "opacity:1"),
                                             (pct(tc + 0.7, T), "opacity:1"), (pct(tc + 0.7, T) + 0.05, "opacity:0"),
                                             (100, "opacity:0")]))
            css.append(f".{prefix}s{i}{{animation:{prefix}s{i} {T:.3f}s linear infinite}}")
            body.append(text_c(val, xc, lane_y - 3.5 * sp, sp, CYAN, cls=f"{prefix}s{i}"))
    css.append(f".{prefix}nn{{animation:{prefix}n {T:.3f}s linear infinite}}")
    css.append(f".{prefix}ff{{animation:{prefix}f {T:.3f}s linear infinite}}")
    css.append(f".{prefix}ff .fl{{animation:none}}")

    # pacman
    a1 = pct(t_p, T)
    ae = pct(t_end, T)
    css.append(kf(f"{prefix}pm", [
        (0, f"transform:translate({x_start}px,{lane_y}px) scale(1,1)"),
        (a1, f"transform:translate({pellet_x}px,{lane_y}px) scale(1,1)"),
        (a1 + 0.02, f"transform:translate({pellet_x}px,{lane_y}px) scale(-1,1)"),
        (ae, f"transform:translate(-50px,{lane_y}px) scale(-1,1)"),
        (100, f"transform:translate(-50px,{lane_y}px) scale(-1,1)"),
    ]))
    css.append(f".{prefix}pm{{animation:{prefix}pm {T:.3f}s linear infinite}}")
    body.append(f'<g class="{prefix}pm">{pacman(p)}</g>')
    return '<g clip-path="url(#in)">' + "".join(body) + "</g>", "".join(css), T, [t_p + c for c in catches]


def corridor(w, y_top, y_bot, x0=24):
    x1 = w - x0
    return (
        f'<path d="M{x0} {y_top}H{x1}M{x0} {y_top+6}H{x1}M{x0} {y_bot}H{x1}M{x0} {y_bot-6}H{x1}" '
        f'stroke="{WALL}" stroke-width="3" fill="none"/>'
    )


def typing(prefix, n, start, step, period, hold_until):
    """CSS for per-char reveal: chars .{prefix}{i} appear one by one."""
    css = []
    for i in range(n):
        t = start + i * step
        a = pct(t, period)
        b = pct(hold_until, period)
        css.append(kf(f"{prefix}{i}", [(0, "opacity:0"), (a, "opacity:0"), (a + 0.01, "opacity:1"),
                                        (b, "opacity:1"), (b + 0.01, "opacity:0"), (100, "opacity:0")]))
        css.append(f".{prefix}{i}{{animation:{prefix}{i} {period}s linear infinite}}")
    return "".join(css)


def fade_in(name, start, period, hold_until):
    a, b = pct(start, period), pct(hold_until, period)
    return (kf(name, [(0, "opacity:0;transform:translateY(6px)"), (a, "opacity:0;transform:translateY(6px)"),
                      (a + 3, "opacity:1;transform:translateY(0)"), (b, "opacity:1;transform:translateY(0)"),
                      (b + 1, "opacity:0;transform:translateY(0)"), (100, "opacity:0")])
            + f".{name}{{animation:{name} {period}s ease-out infinite}}")


def write(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)
    print(f"{name}: {len(content)/1024:.1f} KB")


# ================================================================= HEADER
def header(name, line1, line2):
    W, H = 900, 340
    body, css = [frame(W, H)], []

    # top HUD
    body.append(text("1UP", 44, 32, 2, RED, cls="blink"))
    body.append(text_c("HIGH SCORE", W / 2, 32, 2, WHITE))
    body.append(text_c("003000", W / 2, 52, 2, WHITE))
    body.append(text("CREDIT 01", W - 44 - text_w("CREDIT 01", 2), 32, 2, WHITE))

    # chase lane (built first so the score can follow its timing)
    lane, lane_css, T, catches = chase_lane(W, 274, 3, "h")
    body.append(corridor(W, 238, 310))
    body.append(lane)
    css.append(lane_css)

    # 1UP score that counts up as ghosts get eaten
    scores = ["000000", "000200", "000600", "001400", "003000"]
    times = [0] + catches + [T]
    for k, s in enumerate(scores):
        a, b = pct(times[k], T), pct(times[k + 1], T)
        css.append(kf(f"sc{k}", [(0, "opacity:0"), (a, "opacity:0"), (a + 0.01, "opacity:1"),
                                 (b, "opacity:1"), (b + 0.01, "opacity:0"), (100, "opacity:0")]
                      if k else [(0, "opacity:1"), (b, "opacity:1"), (b + 0.01, "opacity:0"), (100, "opacity:0")]))
        css.append(f".sc{k}{{animation:sc{k} {T:.3f}s linear infinite}}")
        body.append(text(s, 44, 52, 2, WHITE, cls=f"sc{k}"))

    # big name, typed
    P = 7
    period = 14
    nx = W / 2 - text_w(name, P) / 2
    body.append(text(name, nx, 92, P, PAC, cls="nm", per_char=True))
    css.append(typing("nm", len(name), 0.4, 0.12, period, period - 0.6))
    # glow shadow behind name
    # cursor follows the typing
    cur_end = 0.4 + 0.12 * len(name)
    stops = [(0, f"transform:translateX({nx:.1f}px)")]
    for i in range(len(name) + 1):
        stops.append((pct(0.4 + 0.12 * i, period), f"transform:translateX({nx + i * 6 * P:.1f}px)"))
    stops.append((100, f"transform:translateX({nx + len(name) * 6 * P:.1f}px)"))
    css.append(kf("cur", stops) + f".cur{{animation:cur {period}s steps(1) infinite}}")
    body.append(f'<g class="cur"><rect class="blink" x="0" y="92" width="{5*P}" height="{7*P}" fill="{PINK}" opacity=".9"/></g>')

    # subtitles
    body.append(text_c(line1, W / 2, 170, 3, WHITE, cls="s1"))
    body.append(text_c(line2, W / 2, 200, 3, CYAN, cls="s2"))
    css.append(fade_in("s1", cur_end + 0.2, period, period - 0.6))
    css.append(fade_in("s2", cur_end + 0.6, period, period - 0.6))

    # corner pellets
    for (x, y) in [(40, 80), (W - 50, 80), (40, 200), (W - 50, 200)]:
        body.append(f'<rect class="pellet" x="{x}" y="{y}" width="10" height="10" rx="3" fill="{DOT}"/>')

    write("header.svg", svg(W, H, "".join(body), "".join(css), f"{name} - {line1}"))


# ================================================================= DIVIDER
def divider():
    W, H = 900, 56
    lane, css, T, _ = chase_lane(W, 28, 2, "v", ghosts=2, speed=170, dot_step=18,
                                 pellet_x=W - 40, show_scores=False)
    write("divider.svg", svg(W, H, lane, css, "pixel divider"))


# ================================================================= TITLES
def title(fname, label, color=PAC):
    W, H = 900, 64
    P = 3
    body, css = [], []
    body.append(text(">", 24, 22, P, RED, cls="blink"))
    x0 = 24 + 3 * 6 * P
    body.append(text(label, x0, 22, P, color, cls="tt", per_char=True))
    period = 10
    css.append(typing("tt", len(label), 0.2, 0.06, period, period - 0.3))
    tx = x0 + text_w(label, P) + 24
    # dots that run to a ghost
    n = 0
    x = tx
    while x < W - 70:
        a = 0.2 + 0.06 * len(label) + n * 0.03
        css.append(kf(f"td{n}", [(0, "opacity:0"), (pct(a, period), "opacity:0"), (pct(a, period) + 0.1, "opacity:1"),
                                 (pct(period - 0.3, period), "opacity:1"), (pct(period - 0.3, period) + 0.1, "opacity:0"),
                                 (100, "opacity:0")]) + f".td{n}{{animation:td{n} {period}s linear infinite}}")
        body.append(f'<rect class="td{n}" x="{x}" y="31" width="4" height="4" fill="{DOT}"/>')
        x += 16
        n += 1
    body.append(f'<g class="bob">{ghost(3, PINK)}</g>')
    css.append(f".bob{{animation:bob 1.2s ease-in-out infinite}}@keyframes bob{{0%,100%{{transform:translate({W-40}px,33px)}}50%{{transform:translate({W-40}px,27px)}}}}")
    body.append(f'<path d="M24 56H{W-24}" stroke="{WALL}" stroke-width="3"/>')
    write(fname, svg(W, H, "".join(body), "".join(css), label))


# ================================================================= PLAYER CARD
def player(lines, xp_label="XP"):
    W, H = 900, 300
    body, css = [frame(W, H)], []
    # left: big chomping pacman with ghost eyes in a box
    body.append(f'<rect x="36" y="44" width="180" height="212" rx="6" fill="none" stroke="{WALL}" stroke-width="3"/>')
    body.append(text_c("PLAYER 1", 126, 58, 2, RED, cls="blink"))
    body.append(f'<g transform="translate(126 150)">{pacman(8)}</g>')
    body.append(text_c("READY!", 126, 226, 2, PAC))

    # right: stat lines typed one after another
    P = 2
    x = 250
    y = 52
    t = 0.3
    period = 16
    for li, (key, val, col) in enumerate(lines):
        s = f"{key:<8}: {val}"
        body.append(text(key, x, y, P, RED))
        body.append(text(":", x + 9 * 6 * P, y, P, WHITE))
        vx = x + 11 * 6 * P
        body.append(text(val, vx, y, P, col, cls=f"l{li}c", per_char=True))
        css.append(typing(f"l{li}c", len(val), t, 0.035, period, period - 0.5))
        t += len(val) * 0.035 + 0.25
        y += 30
    # XP bar
    y += 6
    body.append(text(xp_label, x, y, P, RED))
    bx = x + 11 * 6 * P
    bw = 300
    body.append(f'<rect x="{bx}" y="{y-3}" width="{bw}" height="20" fill="none" stroke="{WALL}" stroke-width="3"/>')
    body.append(f'<rect class="xp" x="{bx+5}" y="{y+2}" width="{bw-10}" height="10" fill="{PAC}"/>')
    css.append(f".xp{{transform-origin:{bx+5}px 0;animation:xp {period}s steps(40) infinite}}"
               f"@keyframes xp{{0%,{pct(t,period):.1f}%{{transform:scaleX(0)}}{pct(t+3,period):.1f}%,96%{{transform:scaleX(.86)}}100%{{transform:scaleX(0)}}}}")
    body.append(text("LEVELING UP", bx + bw + 14, y, P, CYAN, cls="blink"))
    write("player.svg", svg(W, H, "".join(body), "".join(css), "Player 1 card"))


# ================================================================= INVENTORY
def inventory(groups):
    W = 900
    P = 2
    row_h = 52
    H = 60 + len(groups) * row_h + 24
    body, css = [frame(W, H)], []
    body.append(text_c("SELECT YOUR ITEMS", W / 2, 34, 2, WHITE))
    y = 64
    n = 0
    total = sum(len(items) for _, items in groups)
    period = total * 0.18 + 1
    for label, items in groups:
        body.append(text(label, 40, y + 14, P, RED))
        x = 220
        for it in items:
            w = text_w(it, P) + 28
            if x + w > W - 36:
                break
            a = pct(n * 0.18, period)
            b = pct(n * 0.18 + 0.5, period)
            css.append(kf(f"iv{n}", [(0, f"stroke:{WALL}"), (a, f"stroke:{WALL}"), (a + 0.1, f"stroke:{PAC}"),
                                     (b, f"stroke:{PAC}"), (b + 0.1, f"stroke:{WALL}"), (100, f"stroke:{WALL}")])
                       + f".iv{n}{{animation:iv{n} {period:.2f}s linear infinite}}")
            body.append(f'<rect class="iv{n}" x="{x}" y="{y}" width="{w}" height="40" rx="4" fill="none" stroke="{WALL}" stroke-width="3"/>')
            body.append(f'<rect class="pellet" x="{x+8}" y="{y+18}" width="4" height="4" fill="{DOT}"/>')
            body.append(text(it, x + 18, y + 14, P, WHITE))
            x += w + 10
            n += 1
        y += row_h
    write("stack.svg", svg(W, H, "".join(body), "".join(css), "Tech stack inventory"))


# ================================================================= PROJECT CARD
def project(stage, name, lines, tags):
    W, H = 900, 320
    body, css = [frame(W, H)], []
    # left: mini radar map with pulsing alerts and a scan line
    mx, my, mw, mh = 40, 44, 210, 212
    body.append(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="6" fill="none" stroke="{WALL}" stroke-width="3"/>')
    grid = []
    for gx in range(mx + 30, mx + mw, 30):
        grid.append(f"M{gx} {my+6}V{my+mh-6}")
    for gy in range(my + 30, my + mh, 30):
        grid.append(f"M{mx+6} {gy}H{mx+mw-6}")
    body.append(f'<path d="{"".join(grid)}" stroke="{WALL}" stroke-opacity=".35" stroke-width="1"/>')
    # a blocky island shape
    isl = ["....######..........",
           "..##########....##..",
           ".############.####..",
           "..#########..#####..",
           "....#####.....###...",
           "..............##....",
           "......####..........",
           ".....#######...###..",
           "......#####...####..",
           "..............##...."]
    body.append(f'<path fill="{WALL}" fill-opacity=".55" d="{bitmap_path(isl, 10, mx+5, my+40)}"/>')
    alerts = [(95, 75, RED, 0), (160, 100, ORANGE, .6), (200, 160, PAC, 1.2), (120, 140, RED, 1.8), (85, 120, CYAN, 2.4)]
    for i, (ax, ay, col, d) in enumerate(alerts):
        body.append(f'<rect x="{ax-3}" y="{ay-3}" width="6" height="6" fill="{col}"/>')
        body.append(f'<rect class="ring" style="animation-delay:{d}s" x="{ax-3}" y="{ay-3}" width="6" height="6" fill="none" stroke="{col}" stroke-width="2"/>')
    css.append(".ring{transform-box:fill-box;transform-origin:center;animation:ring 3s ease-out infinite}"
               "@keyframes ring{0%{transform:scale(1);opacity:1}70%,100%{transform:scale(5);opacity:0}}")
    body.append(f'<rect class="scan" x="{mx+4}" y="{my+4}" width="{mw-8}" height="3" fill="{CYAN}" opacity=".7"/>')
    css.append(f".scan{{animation:scan 2.6s linear infinite}}@keyframes scan{{0%{{transform:translateY(0)}}100%{{transform:translateY({mh-12}px)}}}}")
    body.append(text_c("LIVE", mx + mw - 30, my + mh - 22, 2, RED, cls="blink"))

    # right side
    x = 280
    body.append(text(stage, x, 46, 2, RED))
    body.append(text(name, x, 66, 5, PAC, cls="pn", per_char=True))
    period = 12
    css.append(typing("pn", len(name), 0.2, 0.1, period, period - 0.4))
    y = 118
    for i, ln in enumerate(lines):
        body.append(text(ln, x, y, 2, WHITE, cls=f"pl{i}"))
        css.append(fade_in(f"pl{i}", 1.0 + i * 0.35, period, period - 0.4))
        y += 24
    tx = x
    ty = y + 10
    for i, tg in enumerate(tags):
        w = text_w(tg, 2) + 20
        if tx + w > W - 36:
            tx = x
            ty += 34
        body.append(f'<rect x="{tx}" y="{ty}" width="{w}" height="26" rx="3" fill="none" stroke="{GHOSTS[i % 4]}" stroke-width="2"/>')
        body.append(text(tg, tx + 10, ty + 6, 2, GHOSTS[i % 4]))
        tx += w + 8
    write("project-awasana.svg", svg(W, H, "".join(body), "".join(css), f"{stage} {name}"))


# ================================================================= FOOTER
def footer():
    W, H = 900, 200
    body, css = [frame(W, H)], []
    body.append(text_c("THANKS FOR PLAYING!", W / 2, 40, 4, PAC))
    body.append(text_c("INSERT COIN TO CONTINUE", W / 2, 86, 2, WHITE, cls="blink"))
    lane, lane_css, T, _ = chase_lane(W, 148, 2, "f", ghosts=4, speed=190, dot_step=20, pellet_x=W - 60)
    body.append(corridor(W, 122, 176))
    body.append(lane)
    css.append(lane_css)
    write("footer.svg", svg(W, H, "".join(body), "".join(css), "Thanks for playing"))


if __name__ == "__main__":
    import json
    cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "profile.json")))
    header(cfg["name"], cfg["line1"], cfg["line2"])
    divider()
    for fname, label in cfg["titles"]:
        title(fname, label)
    player([tuple(x) for x in cfg["player"]])
    inventory(cfg["stack"])
    project(**cfg["project"])
    footer()
