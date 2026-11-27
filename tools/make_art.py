#!/usr/bin/env python3
"""Draws the profile art into assets/: the cafe sign header and the back-room project cards.

Run from the repo root:  python tools/make_art.py
To add a project, add an entry to CARDS at the bottom and add its <img> to README.md.
Every SVG carries a light (kraft menu) and dark (chalkboard) palette and follows the
viewer's colour scheme. Letters are drawn as pixels, so no fonts are needed for them.
"""
import os
import textwrap
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

# 5x7 pixel font. Each glyph is 7 rows of 5 columns; '#' is a lit pixel.
FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".####"],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
    ".": [".....", ".....", ".....", ".....", ".....", ".....", "..#.."],
    ",": [".....", ".....", ".....", ".....", ".....", "..#..", ".#..."],
    ":": [".....", "..#..", ".....", ".....", ".....", "..#..", "....."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "-": [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    "/": ["....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."],
    "'": ["..#..", "..#..", ".....", ".....", ".....", ".....", "....."],
    "!": ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    ">": [".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."],
    "&": [".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"],
    "@": [".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".####"],
}

# kraft menu (light) and chalkboard (dark)
LIGHT = dict(frame="#b58a5e", board="#f2e7d3", ticket="#fffaf1", ink="#2a201b", muted="#7a6656", crema="#a3591f",
             neon="#cf3560", arcade="#0d7a82", ice="#2f74ad", served="#3d7a37", steam="#9a8878",
             cupline="#2a201b", cup="#fbf6ee", coffee="#6b3f22", saucer="#d6c3a2")
DARK = dict(frame="#4a3324", board="#1b2420", ticket="#26322d", ink="#eee6d9", muted="#9ea89f", crema="#e3a662",
            neon="#ff6f8e", arcade="#62e0e6", ice="#8cc8ff", served="#93d48d", steam="#cfc6b8",
            cupline="#a48c74", cup="#eee6d9", coffee="#8a5530", saucer="#6b5a4a")

STYLE = """<style>
svg{LIGHT_VARS}
@media (prefers-color-scheme: dark){svg{DARK_VARS}}
.frame{fill:var(--frame)}.board{fill:var(--board)}.ink{fill:var(--ink)}.muted{fill:var(--muted)}
.crema{fill:var(--crema)}.neon{fill:var(--neon)}.arcade{fill:var(--arcade)}.ice{fill:var(--ice)}
.served{fill:var(--served)}.steamc{fill:var(--steam)}.cupline{fill:var(--cupline)}.cup{fill:var(--cup)}
.coffee{fill:var(--coffee)}.saucer{fill:var(--saucer)}.ticket{fill:var(--ticket)}
.serif-sm{font-family:Georgia,'Times New Roman',serif;font-size:16px;fill:var(--ink)}
@keyframes chase{0%,30%{opacity:1}34%,100%{opacity:.2}}
.chase{animation:chase 3s steps(1) infinite}.c1{animation-delay:1s}.c2{animation-delay:2s}
.tube{fill:none;stroke:var(--neon);stroke-width:3}
.serif{font-family:Georgia,'Times New Roman',serif;font-size:18px;fill:var(--ink)}
.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;fill:var(--muted)}
@keyframes rise{0%{transform:translateY(0);opacity:0}25%{opacity:.9}100%{transform:translateY(-60px);opacity:0}}
@keyframes flicker{0%,16%,22%,61%,65%,100%{opacity:1}18%,20%,63%{opacity:.25}}
@keyframes blink{0%,55%{opacity:1}56%,100%{opacity:0}}
.steam{opacity:0;animation:rise 3.6s steps(10) infinite}.d1{animation-delay:1.2s}.d2{animation-delay:2.4s}
.flicker{animation:flicker 5s infinite}.blink{animation:blink 1.2s steps(1) infinite}
.slowblink{animation:blink 2.4s steps(1) infinite}
@media (prefers-reduced-motion: reduce){.steam,.flicker,.blink,.slowblink,.chase{animation:none}.steam{opacity:.6}}
</style>""".replace(
    "LIGHT_VARS", ";".join(f"--{k}:{v}" for k, v in LIGHT.items())).replace(
    "DARK_VARS", ";".join(f"--{k}:{v}" for k, v in DARK.items()))

GLOW = ('<defs><filter id="glow" x="-20%" y="-40%" width="140%" height="180%">'
        '<feGaussianBlur stdDeviation="3.5" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')


def n(v):
    return f"{v:g}"


def px(x, y, s):
    return f"M{n(x)} {n(y)}h{n(s)}v{n(s)}h-{n(s)}z"


def text_width(s, scale):
    return (len(s) * 6 - 1) * scale


def pixel_text(s, x, y, scale, cls, extra=""):
    d = []
    for i, ch in enumerate(s.upper()):
        glyph = FONT.get(ch, FONT[" "])
        for r, row in enumerate(glyph):
            for c, v in enumerate(row):
                if v == "#":
                    d.append(px(x + (i * 6 + c) * scale, y + r * scale, scale))
    return f'<path class="{cls}{(" " + extra) if extra else ""}" d="{"".join(d)}"/>'


def sprite(rows, x, y, scale, colours):
    """rows of characters; colours maps a character to a CSS class. Returns <path> elements."""
    by_cls = {}
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in colours:
                by_cls.setdefault(colours[ch], []).append(px(x + c * scale, y + r * scale, scale))
    return "".join(f'<path class="{cls}" d="{"".join(d)}"/>' for cls, d in by_cls.items())


def svg(w, h, body, label, glow=False):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label)}" shape-rendering="crispEdges">'
            f'<title>{escape(label)}</title>{STYLE}{GLOW if glow else ""}{body}</svg>\n')


def frame(w, h, t=12):
    return (f'<rect class="frame" width="{w}" height="{h}" rx="20"/>'
            f'<rect class="board" x="{t}" y="{t}" width="{w - 2 * t}" height="{h - 2 * t}" rx="12"/>')


# --- header -----------------------------------------------------------------------------

MUG = [
    ".oooooooooooo.....",
    ".occcccccccco.....",
    ".owwwwwwwwwwoooo..",
    ".owwwpwwwwwwo..o..",
    ".owwpppwbwbwo..o..",
    ".owwwpwwwwwwoooo..",
    "..owwwwwwwwo......",
    "...oooooooo.......",
    "ssssssssssssss....",
    ".ssssssssssss.....",
]
MUG_COLOURS = {"o": "cupline", "c": "coffee", "w": "cup", "p": "arcade", "b": "neon", "s": "saucer"}


def header():
    W, H = 1200, 330
    s = 12
    mx, my = 60, 150
    body = [frame(W, H)]
    body.append(pixel_text("GAME CAFE", 60, 44, 3, "arcade"))
    # steam: three wisps rising off the coffee
    for i, col in enumerate((3, 6, 9)):
        d = "".join(px(mx + (col + dx) * s, my - (2 + dy) * s, s) for dx, dy in ((0, 0), (1, 1), (0, 2), (1, 3)))
        body.append(f'<g class="steam{" d" + str(i) if i else ""}"><path class="steamc" d="{d}"/></g>')
    body.append(sprite(MUG, mx, my, s, MUG_COLOURS))
    # neon OPEN sign
    body.append('<g class="flicker" filter="url(#glow)">'
                '<rect class="tube" x="1008" y="38" width="142" height="60" rx="10"/>'
                + pixel_text("OPEN", 1022, 51, 5, "neon") + "</g>")
    x = 320
    body.append(pixel_text("ARYAN BHATIA", x, 60, 7, "ink"))
    body.append(pixel_text("CONTRACT SWE + AI ENGINEER", x, 128, 3, "crema"))
    for y, left, right, cls in ((182, "THE COUNTER", "CONTRACT WORK", "crema"),
                                (216, "THE BACK ROOM", "GAMES + AI TOOLS", "arcade")):
        dots = "." * (44 - len(left) - len(right) - 2)
        body.append(pixel_text(left, x, y, 3, "ink"))
        body.append(pixel_text(" " + dots + " ", x + len(left) * 18, y, 3, "muted"))
        body.append(pixel_text(right, x + (44 - len(right)) * 18, y, 3, cls))
    body.append(pixel_text("> PRESS START TO ORDER", x, 266, 3, "neon", "blink"))
    loc = "ATLANTA, GA"
    body.append(pixel_text(loc, W - 50 - text_width(loc, 2), 284, 2, "muted"))
    return svg(W, H, "".join(body), "Aryan Bhatia. Game cafe. Contract SWE and AI engineer. "
               "The counter: contract work. The back room: games and AI tools.", glow=True)


# --- cards ------------------------------------------------------------------------------

ICONS = {
    "cup": ["..#..#..", ".#..#...", "........", "#######.", "######.#", "#######.", ".#####.."],
    "ice": ["#######", "#.....#", "#.##..#", "#.#...#", "#.....#", "#.....#", "#######"],
    "check": ["......#", ".....##", "#...##.", "##.##..", ".###...", "..#....", "......."],
    "star": ["...#...", "...#...", "#######", ".#####.", "..###..", ".##.##.", "##...##"],
    "ticket": ["#######", "#.....#", "#.###.#", "#.....#", "#.###.#", "#.....#", "#######"],
    "flask": ["..###..", "..#.#..", "..#.#..", ".#...#.", "#.....#", "#######", ".#####."],
    "bell": ["...#...", "..###..", ".#####.", ".#####.", "#######", ".......", "#######"],
}


def icon(name, x, y, s, cls):
    rows = ICONS[name]
    if name == "cup":  # the top two rows are steam and pulse
        return (f'<g class="slowblink">{sprite(rows[:2], x, y, s, {"#": cls})}</g>'
                + sprite(rows[2:], x, y + 2 * s, s, {"#": cls}))
    return sprite(rows, x, y, s, {"#": cls})


def badge(text, x, y, cls):
    w = text_width(text, 2) + 16
    return (f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="4" fill="none" '
            f'style="stroke:var(--{cls});stroke-width:2"/>' + pixel_text(text, x + 8, y + 6, 2, cls))


def card(state, state_cls, icon_name, kind, title, desc, link):
    W, H = 600, 250
    body = [frame(W, H, 8)]
    body.append(badge(state, 28, 26, state_cls))
    body.append(pixel_text(kind, W - 28 - text_width(kind, 2), 32, 2, "muted"))
    body.append(icon(icon_name, 28, 76, 5, state_cls))
    body.append(pixel_text(title, 80, 76, 5, "ink"))
    for i, line in enumerate(textwrap.wrap(desc, 62)[:3]):
        body.append(f'<text class="serif" x="28" y="{150 + i * 25}">{escape(line)}</text>')
    body.append(f'<text class="mono" x="28" y="{H - 24}">{escape(link)}</text>')
    return svg(W, H, "".join(body), f"{title}. {state}. {kind}. {desc}")


def specials(title, desc):
    W, H = 1200, 160
    body = [frame(W, H, 8)]
    body.append(badge("COMING SOON", 28, 26, "neon"))
    body.append(pixel_text("GAME", W - 28 - text_width("GAME", 2), 32, 2, "muted"))
    body.append(icon("star", 28, 72, 5, "neon"))
    body.append(pixel_text(title, 80, 72, 5, "ink"))
    body.append(f'<text class="serif" x="28" y="{H - 30}">{escape(desc)}</text>')
    coin = "INSERT COIN"
    body.append(pixel_text(coin, W - 40 - text_width(coin, 4), 84, 4, "arcade", "blink"))
    return svg(W, H, "".join(body), f"{title}. Coming soon. {desc}")


# --- the counter ------------------------------------------------------------------------

STEPS = [
    ("ticket", "ORDER", "crema", "You approve a written scope before any work starts."),
    ("cup", "BREW", "crema", "I build it on its own branch, away from your main code."),
    ("flask", "TASTE TEST", "arcade", "A pull request arrives with its test results attached."),
    ("bell", "SERVED", "served", "You read it and decide what merges."),
]


def order_flow():
    W, H = 1200, 310
    tw, th, gap = 240, 200, 50
    x0 = (W - (4 * tw + 3 * gap)) // 2
    y0 = 82
    body = [frame(W, H, 8)]
    body.append(pixel_text("HOW AN ORDER GOES", 40, 36, 3, "crema"))
    for i, (ico, name, cls, desc) in enumerate(STEPS):
        x = x0 + i * (tw + gap)
        body.append(f'<rect class="ticket" x="{x}" y="{y0}" width="{tw}" height="{th}"/>')
        # torn bottom edge: notches cut out of the ticket in the board colour
        notches = "".join(px(x + k, y0 + th - 8, 8) for k in range(0, tw, 16))
        body.append(f'<path class="board" d="{notches}"/>')
        body.append(pixel_text(f"NO. {i + 1}", x + 20, y0 + 18, 2, "muted"))
        body.append(icon(ico, x + 20, y0 + 44, 5, cls))
        body.append(pixel_text(name, x + 20, y0 + 94, 3, "ink"))
        for j, line in enumerate(textwrap.wrap(desc, 26)[:3]):
            body.append(f'<text class="serif-sm" x="{x + 20}" y="{y0 + 142 + j * 21}">{escape(line)}</text>')
        if i < 3:
            ax = x + tw + (gap - text_width(">", 4)) // 2
            body.append(pixel_text(">", ax, y0 + th // 2 - 14, 4, "arcade", f"chase{' c' + str(i) if i else ''}"))
    return svg(W, H, "".join(body), "How an order goes. 1, Order: you approve a written scope. "
               "2, Brew: I build it on its own branch. 3, Taste test: a pull request with its test results. "
               "4, Served: you decide what merges.")


def taking_orders():
    W, H = 1200, 140
    body = [frame(W, H, 8)]
    sign = "TAKING ORDERS"
    body.append('<g class="flicker" filter="url(#glow)">'
                f'<rect class="tube" x="36" y="38" width="{text_width(sign, 4) + 36}" height="64" rx="10"/>'
                + pixel_text(sign, 54, 56, 4, "neon") + "</g>")
    x = 430
    body.append(pixel_text("OPEN FOR CONTRACT SOFTWARE + AI WORK", x, 34, 2, "ink"))
    body.append(pixel_text("ARYAN.BHATIA@GATECH.EDU", x, 60, 3, "crema"))
    body.append(pixel_text("> CLICK TO MESSAGE ME ON LINKEDIN", x, 98, 2, "arcade", "blink"))
    return svg(W, H, "".join(body), "Taking orders. Open for contract software and AI work. "
               "Email aryan.bhatia@gatech.edu, or click to message me on LinkedIn.", glow=True)


CARDS = {
    "rachetari": ("BREWING", "crema", "cup", "AI TOOL", "RACHETARI",
                  "Keeps a Claude Code session on one task at a time. The plan, the finished "
                  "work and the open questions live in the repo instead of a chat log.",
                  "github.com/arynbht/Rachetari"),
    "rivetari": ("ON ICE", "ice", "ice", "AI TOOL", "RIVETARI",
                 "Gives coding agents a written contract to work under, audits the repo "
                 "against engineering controls, and ships the fixes as pull requests.",
                 "github.com/arynbht/Rivetari"),
    "sensi": ("SERVED", "served", "check", "AI TOOL", "SENSI",
              "AI career coach built in 12 hours at Vibe ATL. Scores your fit against any "
              "job post, maps your skill gaps and drafts the cover letter.",
              "github.com/arynbht/Sensi"),
    "mir-ai": ("SERVED", "served", "check", "AI / ML", "MIR.AI",
               "GAN that brings 1.5T MRI scans toward 3T quality, so clinics get sharper "
               "images without new hardware. Hacklytics 2025 healthcare winner.",
               "github.com/venkat1596/Hacklytics_Hackathon"),
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    files = {"header.svg": header(),
             "order-flow.svg": order_flow(),
             "taking-orders.svg": taking_orders(),
             "next-game.svg": specials("FIRST GAME", "On the specials board. It moves to the back room once it's playable.")}
    for slug, args in CARDS.items():
        files[f"card-{slug}.svg"] = card(*args)
    for name, content in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"assets/{name}  {len(content) // 1024} KB")
