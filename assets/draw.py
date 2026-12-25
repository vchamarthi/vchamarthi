#!/usr/bin/env python3
"""Draws the pictures in the profile README. Needs only Python: run `python3 assets/draw.py`.

One unit in the drawings is one pixel of the pixel art. Sprites are text: a letter is a color, a dot is empty.
"""

from pathlib import Path

INK = "#16213e"
COLORS = {
    "K": INK, "W": "#ffffff", "w": "#dfe5ee", "S": "#b6c0d0", "D": "#6b7690", "X": "#0f1a33",
    "R": "#e5484d", "O": "#e8893a", "Y": "#f1c84b", "G": "#3f9d68", "T": "#1f5a4a",
    "B": "#3156a3", "b": "#81a9e6", "P": "#8e6cef", "N": "#a8763e", "n": "#d3a566", "M": "#5b3a1e",
}
THEMES = {
    "light": {
        "sky": "#cfe6f7", "wall": INK, "shaft": "#9fb0cc", "cable": "#6b7a99", "earth": "#8a6a4a", "stone": "#765a3e",
        "grass": "#68b984", "sign": "#3156a3", "label": INK,
        "rooms": ["#e3d3bb", "#dcd2f3", "#cbe8d7", "#f8e6b8", "#d3e0f7"],
    },
    "dark": {
        "sky": "#141c38", "wall": "#0a0f20", "shaft": "#1d2747", "cable": "#46527a", "earth": "#2c221b", "stone": "#3a2e24",
        "grass": "#24503d", "sign": "#f1c84b", "label": "#dfe7f5",
        "rooms": ["#4a3a2a", "#43366e", "#24503d", "#5e4a1c", "#2f4478"],
    },
}
# From the basement up: the name on the wall and its color with the light on.
FLOORS = [("hardware", "#cfa071"), ("GPUs", "#a98eea"), ("math", "#68b984"), ("shipping", "#f1c84b"), ("AI agents", "#81a9e6")]
NAME = "GIREESH"

FONT = {
    "A": ".###. #...# #...# ##### #...# #...# #...#",
    "E": "##### #.... #.... ####. #.... #.... #####",
    "G": ".###. #...# #.... #.### #...# #...# .###.",
    "H": "#...# #...# #...# ##### #...# #...# #...#",
    "I": ".###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.",
    "P": "####. #...# #...# ####. #.... #.... #....",
    "R": "####. #...# #...# ####. #.#.. #..#. #...#",
    "S": ".#### #.... #.... .###. ....# ....# ####.",
    "U": "#...# #...# #...# #...# #...# #...# .###.",
    "a": "..... ..... .###. ....# .#### #...# .####",
    "d": "....# ....# .##.# #..## #...# #...# .####",
    "e": "..... ..... .###. #...# ##### #.... .###.",
    "g": "..... ..... .#### #...# #...# .#### ....# .###.",
    "h": "#.... #.... #.##. ##..# #...# #...# #...#",
    "i": "..#.. ..... .##.. ..#.. ..#.. ..#.. .###.",
    "m": "..... ..... ##.#. #.#.# #.#.# #.#.# #.#.#",
    "n": "..... ..... #.##. ##..# #...# #...# #...#",
    "p": "..... ..... ####. #...# #...# ####. #.... #....",
    "r": "..... ..... #.##. ##..# #.... #.... #....",
    "s": "..... ..... .#### #.... .###. ....# ####.",
    "t": ".#... .#... ###.. .#... .#... .#..# ..##.",
    "w": "..... ..... #...# #...# #.#.# #.#.# .#.#.",
}

ROBOT = """
.RR........K...
RWWR......KK...
RWWR.....KKKKK.
.RR.......KK.K.
...R.......K.K.
....R........K.
.KKKKKKKKKKKKK.
KKKKKKKKKKKKKKK
KKWWWWWWWWWWWKK
KKWWKKWWWKKWWKK
KKWWKKWWWKKWWKK
KKWWWWWWWWWWWKK
KKKKKKKKKKKKKKK
.KKKKKKKKKKKKK.
...KK.....KK...
...KK.....KK...
"""
SCALE = """
........K........
.......KYK.......
........K...KKK..
......KKKKKK..K..
..KKKK..K....K.K.
..K.....K...bbbbb
.K.K....K...KKKKK
OOOOO...K........
KKKKK...K........
........K........
........K........
......KKKKK......
....KKKKKKKKK....
"""
CHECKLIST = """
KKKKKKKKKKKKK
KWWWWWWWWWWWK
KWwwwWDDDDDWK
KWwwwWWWWWWWK
KWwwwWDDDWWWK
KWWWWWWWWWWWK
KWwwwWDDDDDWK
KWwwwWWWWWWWK
KWwwwWDDDDWWK
KWWWWWWWWWWWK
KWwwwWDDDDDWK
KWwwwWWWWWWWK
KWwwwWDDDWWWK
KWWWWWWWWWWWK
KKKKKKKKKKKKK
"""
STOPWATCH = """
....KKK....
.....K.....
...KKKKK...
..KWWWWWK..
.KWWWWWWWK.
KWWWWWWWWWK
KWWWWWWWWWK
KWWWWKWWWWK
KWWWWWWWWWK
KWWWWWWWWWK
.KWWWWWWWK.
..KWWWWWK..
...KKKKK...
"""
BOX = """
MMMMMMMMM
MnnnYnnnM
MnnnYnnnM
MnnnYnnnM
MnnnnnnnM
MnnnnMMnM
MnnnnnnnM
MMMMMMMMM
"""
PARCEL = """
MMMMMMMMMMMMMM
MnnnnnYYnnnnnM
MnnnnnYYnnnnnM
MnnnnnYYnnnnnM
MnnnnnYYnnnnnM
MnnnnnnnnnnnnM
MnnnnnnnnnnnnM
MnnnnnnnMMMMnM
MnnnnnnnMwwMnM
MnnnnnnnMMMMnM
MnnnnnnnnnnnnM
MMMMMMMMMMMMMM
"""
MACHINE = """
.KKKKKKKK.
KDDDDDDDDK
KDDDDDDDDK
KDDGGDDDDK
KDDGGDDDDK
KDDDDDKKKK
KDDDDDKXXX
KDDDDDKXXX
KDDDDDKXXX
KDDDDDKXXX
KDDDDDKXXX
KDDDDDKXXX
KDDDDDKXXX
KDDDDDKXXX
KDDDDDKKKK
KDDDDDDDDK
KKKKKKKKKK
"""
BOARD = """
NNNNNNNNNNNNNNNNNNNNNNNN
NTTTTTTTTTTTTTTTTTTTTTTN
NTTWWWWWTTTTTTTTTTTTTTTN
NTTWTTTWTTTWWWWWWWTTTTTN
NTTTWTTTTTTTWTTTWTTTYTTN
NTTTTWTTTTTTWTTTWTTTTTTN
NTTTWTTTTTTTWTTTWTTTYTTN
NTTWTTTWTTTTWTTTWWTTTTTN
NTTWWWWWTTTTTTTTTTTTTTTN
NTTTTTTTTTTTTTTTTTTTTTTN
NNNNNNNNNNNNNNNNNNNNNNNN
"""
SCREEN = """
KKKKKKKKKKKKKKKKKKKKKKKKK
KXXXXXXXXXXXXXXXXXXXXXXXK
KXXXXXXXXXXXXXXXXXXXXXXXK
KXXXXXXXXXXXXXXXXXXXXXXXK
KXXXXXXXXXXXXXXXXXXXXXXXK
KXXXXXXXXXXXXXXXXXXXXXXXK
KXXXXXXXXXXXXXXXXXXXXXXXK
KXXXXXXXXXXXXXXXXXXXXXXXK
KXXXXXXXXXXXXXXXXXXXXXXXK
KXXXXXXXXXXXXXXXXXXXXXXXK
KXXXXXXXXXXXXXXXXXXXXXXXK
KKKKKKKKKKKKKKKKKKKKKKKKK
...........KKK...........
.........KKKKKKK.........
"""
RACK = """
KKKKKKKKKKKK
KDDDDDDDDDDK
KDSSSSSXXXDK
KDDDDDDDDDDK
KDSSSSSXXXDK
KDDDDDDDDDDK
KDSSSSSXXXDK
KDDDDDDDDDDK
KDSSSSSXXXDK
KDDDDDDDDDDK
KDSSSSSXXXDK
KDDDDDDDDDDK
KDSSSSSXXXDK
KDDDDDDDDDDK
KKKKKKKKKKKK
.KK......KK.
"""
CARD = """
SKKKKKKKKKKKKKKKKKKKKKKKKKKKK
SKBBBBBBBBBBBBBBBBBBBBBBBBBBK
SKBBBwwwwwBBBBBBBBwwwwwBBBBBK
SKBBwwwwwwwBBBBBBwwwwwwwBBBBK
SKBwwwwwwwwwBBBBwwwwwwwwwBBBK
SKBwwwwwwwwwBBBBwwwwwwwwwBBBK
SKBwwwwwwwwwBBBBwwwwwwwwwBBBK
SKBwwwwwwwwwBBBBwwwwwwwwwBBBK
SKBwwwwwwwwwBBBBwwwwwwwwwBBBK
SKBBwwwwwwwBBBBBBwwwwwwwBBBBK
SKBBBwwwwwBBBBBBBBwwwwwBBBBBK
SKBBBBBBBBBBBBBBBBBBBBBBBBBBK
SKKKKKKKKKKKKKKKKKKKKKKKKKKKK
S......YYYYYYYYYYYY..........
"""
CHIP = """
...S.S.S.S.S...
...S.S.S.S.S...
..KKKKKKKKKKK..
SSKXXXXXXXXXKSS
..KXXXXXXXXXK..
SSKXXbbbbbXXKSS
..KXXbbbbbXXK..
SSKXXbbbbbXXKSS
..KXXbbbbbXXK..
SSKXXbbbbbXXKSS
..KXXXXXXXXXK..
SSKXXXXXXXXXKSS
..KKKKKKKKKKK..
...S.S.S.S.S...
...S.S.S.S.S...
"""
PENGUIN = """
....KKKK....
...KKKKKK...
...KWKKWK...
...KKOOKK...
...KWOOWK...
..KKWWWWKK..
.KKWWWWWWKK.
.KWWWWWWWWK.
KKWWWWWWWWKK
KKWWWWWWWWKK
K.WWWWWWWW.K
..WWWWWWWW..
..KWWWWWWK..
.OOOO..OOOO.
"""
DISK = """
KKKKKKKKKKKKKKK
KSSSSSSSSSSSSSK
KSDDDDDDDSSGSSK
KSSSSSSSSSSSSSK
KKKKKKKKKKKKKKK
"""
BENCH = """
...KKKKKKKKKKKKKKKKKKKK...
...KGGGGGGGGGGGGGGGGGGK...
...KGXXXXGYYYYYGGXXXGGK...
...KGXXXXGGGGGYGGXXXGGK...
...KGXXXXYYYGGYYYXXXGGK...
...KGGGGGGGGGGGGGGGGGGK...
...KKKKKKKKKKKKKKKKKKKK...
NNNNNNNNNNNNNNNNNNNNNNNNNN
MMMMMMMMMMMMMMMMMMMMMMMMMM
.MM....................MM.
.MM....................MM.
.MM....................MM.
.MM....................MM.
"""
TREE = """
..GGG..
.GGGGG.
GGGGGGG
GGGGGGG
GGGGGGG
.GGGGG.
...M...
...M...
...M...
"""
CLOUD = """
.....WWWW.......
...WWWWWWWW.....
.WWWWWWWWWWWWW..
WWWWWWWWWWWWWWWW
"""


def num(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def rect(x, y, w, h):
    return f"M{num(x)} {num(y)}h{num(w)}v{num(h)}h{num(-w)}z"


def fill(color, *shapes):
    return f'<path fill="{color}" d="{"".join(shapes)}"/>'


def disc(x, y, size, bite=99):
    """The rows of a pixel circle. `bite` is how far to the right a second circle cuts into it."""
    rows, r = [], size / 2
    for row in range(size):
        half = round((r * r - (row + 0.5 - r) ** 2) ** 0.5)
        start, end = x + r - half, min(x + r + half, x + r - half + bite)
        rows.append(rect(start, y + row, end - start, 1))
    return rows


def sprite(art, x, y):
    """One path per color, with side-by-side pixels joined."""
    shapes = {}
    for row, line in enumerate(art.split() if isinstance(art, str) else art):
        col = 0
        while col < len(line):
            end = col
            while end < len(line) and line[end] == line[col]:
                end += 1
            if line[col] != ".":
                shapes.setdefault(line[col], []).append(rect(x + col, y + row, end - col, 1))
            col = end
    return "".join(fill(COLORS[c], *d) for c, d in shapes.items())


def text(words, x, y, color, px=1):
    shapes = []
    for i, ch in enumerate(words):
        for row, line in enumerate(FONT.get(ch, "").split()):
            for col, bit in enumerate(line):
                if bit == "#":
                    shapes.append(rect(x + (i * 6 + col) * px, y + row * px, px, px))
    return fill(color, *shapes)


class Motion:
    """Collects the CSS. Every loop starts when the picture loads."""

    def __init__(self):
        self.css, self.count = [], 0

    def loop(self, body, seconds, frames, timing="linear", delay=0, still=""):
        """Wraps body in a group that runs the frames, given as (seconds, declarations), for ever.

        `still` holds the attributes that count where nothing moves."""
        self.count += 1
        name = f"m{self.count}"
        steps = "".join(f"{100 * t / seconds:.3f}%{{{css}}}" for t, css in frames)
        late = f" {num(delay)}s" if delay else ""
        self.css.append(f"@keyframes {name}{{{steps}}}.{name}{{animation:{name} {num(seconds)}s {timing}{late} infinite}}")
        return f'<g class="{name}"{still}>{body}</g>'

    def shown(self, body, seconds, spans, still=False):
        """Shows body only during the given (from, to) spans. `still` says if it shows when nothing moves."""
        frames = [] if spans[0][0] <= 0 else [(0, "opacity:0")]
        for a, b in spans:
            frames += [(max(a, 0), "opacity:1"), (b, "opacity:0")] if b < seconds else [(max(a, 0), "opacity:1")]
        return self.loop(body, seconds, frames, "steps(1)", still="" if still else ' opacity="0"')

    def cycle(self, bodies, each):
        """Shows the bodies one after the other."""
        total = each * len(bodies)
        return "".join(self.shown(b, total, [(i * each, (i + 1) * each)], still=i == 0) for i, b in enumerate(bodies))


def agents(m, x, y):
    blink = m.shown(fill("#ffffff", rect(x + 5, y + 10, 10, 1)), 3.4, [(3.2, 3.4)])
    robot = m.loop(sprite(ROBOT, x + 1, y + 1) + blink, 3.4, [(0, "transform:none"), (1.7, "transform:translateY(-1px)")], "steps(1)")
    swap = str.maketrans("Ob", "bO")
    other = [line[::-1].translate(swap) for line in SCALE.split()]
    weigh = m.cycle([sprite(SCALE, x + 21, y + 5), sprite(other, x + 21, y + 5)], 1.5)
    ticks = "".join(
        m.shown(fill(COLORS["G"], rect(x + 45, y + 3 + 4 * i, 3, 3)), 5, [(0.8 + i, 4.6)], still=True) for i in range(3)
    )
    return robot + weigh + sprite(CHECKLIST, x + 43, y + 1) + ticks


def shipping(m, x, y):
    turn = [(0, "transform:rotate(0)"), (4, "transform:rotate(360deg)")]
    hand = fill(COLORS["R"], rect(x + 5, y + 5, 1, 4))
    hand = m.loop(hand, 4, turn, "steps(8)", still=f' style="transform-origin:{x + 5.5}px {y + 8.5}px"')
    start, long = x + 25, 41
    slide = [(0, "transform:translateX(-12px)"), (7.5, "transform:translateX(48px)")]
    boxes = "".join(
        m.loop(sprite(BOX, start, y + 6), 7.5, slide, "steps(60)", -2.5 * i, f' transform="translate({20 * i - 9} 0)"')
        for i in range(3)
    )
    marks = fill(COLORS["K"], *(rect(start - 4 + i * 4, y + 15, 2, 1) for i in range(12)))
    marks = m.loop(marks, 0.5, [(0, "transform:none"), (0.5, "transform:translateX(4px)")], "steps(4)")
    belt = fill(COLORS["K"], rect(start, y + 14, long, 3), rect(start + 6, y + 17, 2, 1), rect(start + 32, y + 17, 2, 1))
    belt += fill(COLORS["S"], rect(start, y + 15, long, 1))
    clip = f'<clipPath id="belt"><path d="{rect(start, y, long, 18)}"/></clipPath>'
    return (
        f'{clip}{sprite(STOPWATCH, x, y + 1)}{hand}{belt}<g clip-path="url(#belt)">{marks}{boxes}</g>'
        f"{sprite(MACHINE, x + 16, y + 1)}"
    )


def math(m, x, y):
    sx, sy = x + 29, y + 4
    waves = []
    for phase in range(4):
        level = [0, -2, -3, -3, -2, 0, 2, 3, 3, 2]
        dots = [rect(sx + 2 + i, sy + 5 + level[(i + phase * 2) % 10], 1, 2) for i in range(21)]
        waves.append(fill(COLORS["Y"], *dots))
    bars = [1, 1, 2, 8, 2, 1, 1, 5, 1, 1, 1]
    peaks = fill(COLORS["b"], *(rect(sx + 2 + i * 2, sy + 10 - h, 1, h) for i, h in enumerate(bars)))
    screen = sprite(SCREEN, sx, sy) + m.cycle([*waves, *waves, peaks, peaks, peaks, peaks], 0.3)

    spots = {1: "e", 2: "ai", 3: "aei", 4: "acgi", 5: "acegi", 6: "abcghi"}
    grid = {c: (2 + 3 * (i // 3), 2 + 3 * (i % 3)) for i, c in enumerate("abcdefghi")}

    def die(dx, dy, body, pip, rolls, each):
        edge = fill(COLORS["K"], rect(dx + 1, dy, 10, 12), rect(dx, dy + 1, 12, 10)) + fill(COLORS[body], rect(dx + 1, dy + 1, 10, 10))
        faces = [fill(COLORS[pip], *(rect(dx + grid[c][0], dy + grid[c][1], 2, 2) for c in spots[n])) for n in rolls]
        return edge + m.cycle(faces, each)

    dice = die(x + 60, y + 6, "W", "K", [5, 2, 6, 1, 4], 1.1) + die(x + 75, y + 6, "R", "W", [3, 6, 1, 5, 2], 0.9)
    return sprite(BOARD, x, y + 3) + screen + dice


def gpus(m, x, y):
    leds = {}
    for rack in range(2):
        for row in range(6):
            for col, color in enumerate("GYb"):
                group = (rack * 3 + row * 5 + col * 7) % 6
                leds.setdefault(group, []).append(fill(COLORS[color], rect(x + 14 * rack + 7 + col, y + 4 + 2 * row, 1, 1)))
    lights = "".join(m.shown("".join(d), 0.9 + g * 0.35, [(0, 0.6 + g * 0.2)], still=True) for g, d in leds.items())
    card_x, card_y = x + 31, y + 3
    straight, slanted = [], []
    for cx in (card_x + 7, card_x + 20):
        cy = card_y + 6
        straight += [rect(cx, cy - 4, 1, 9), rect(cx - 4, cy, 9, 1)]
        slanted += [rect(cx + d, cy + d * side, 1, 1) for d in range(-3, 4) for side in (1, -1)]
    fans = m.cycle([fill(COLORS["D"], *straight), fill(COLORS["D"], *slanted)], 0.14)
    pulse = m.shown(fill(COLORS["Y"], rect(x + 69, y + 7, 5, 5)), 1.8, [(0.9, 1.8)])
    return (
        sprite(RACK, x, y + 2) + sprite(RACK, x + 14, y + 2) + lights
        + sprite(CARD, card_x, card_y) + fans + sprite(CHIP, x + 64, y + 2) + pulse
    )


def hardware(m, x, y):
    penguin = m.loop(sprite(PENGUIN, x + 2, y + 4), 1.6, [(0, "transform:none"), (0.8, "transform:translateY(-1px)")], "steps(1)")
    disks = "".join(sprite(DISK, x + 19, y + 3 + 5 * i) for i in range(3))
    dead = m.shown(fill(COLORS["R"], rect(x + 29, y + 10, 2, 1)), 5, [(1.5, 3.2)])
    busy = "".join(
        m.shown(fill(COLORS["Y"], rect(x + 30, y + 5 + 10 * i, 1, 1)), 5, [(2 + 0.4 * k, 2.2 + 0.4 * k) for k in range(3)])
        for i in range(2)
    )
    spark = fill(COLORS["Y"], rect(x + 52, y + 2, 1, 1), rect(x + 50, y + 1, 1, 1), rect(x + 54, y + 1, 1, 1), rect(x + 52, y, 1, 1))
    iron = fill(COLORS["W"], rect(x + 52, y + 3, 1, 2))
    flash = m.shown(spark, 1.7, [(0.2, 0.32), (0.45, 0.6), (1.1, 1.25)], still=False)
    return penguin + disks + dead + busy + sprite(BENCH, x + 39, y + 5) + iron + flash


ROOMS = [(hardware, 90), (gpus, 68), (math, 66), (shipping, 90), (agents, 97)]


def sky(m, theme):
    out = ""
    if theme == "light":
        out += fill("#f1c84b", *disc(6, 4, 14))
        for x, y, seconds in ((26, 3, 46), (132, 8, 60)):
            out += m.loop(sprite(CLOUD, x, y), seconds, [(0, "transform:none"), (seconds / 2, "transform:translateX(12px)"), (seconds, "transform:none")], "steps(12)")
    else:
        out += fill("#f3efdc", *disc(6, 4, 14, 6))
        stars = [(24, 4), (31, 13), (38, 6), (58, 3), (75, 2), (97, 4), (118, 3), (131, 8), (137, 17), (150, 5), (160, 12), (164, 30), (3, 24), (4, 52), (163, 58), (3, 79)]
        for i, (x, y) in enumerate(stars):
            star = fill("#dfe7f5", rect(x, y, 1, 1))
            out += m.shown(star, 3 + i % 4, [(0, 2.4 + i % 4)], still=True) if i % 2 else star
    return out


def tower(theme):
    m, c = Motion(), THEMES[theme]
    left, right, top, high = 8, 160, 24, 20
    ground = top + 4 * high
    level = [ground + 2 - k * high for k in range(5)]
    parts = [fill(c["sky"], rect(0, 0, 168, 132)), sky(m, theme)]

    # Ground, a tree and a lamp.
    stones = [(2, 111), (5, 118), (1, 125), (163, 109), (165, 117), (162, 124), (20, 129), (57, 128), (96, 129), (131, 128)]
    parts += [
        fill(c["earth"], rect(0, ground, 168, 132 - ground)),
        fill(c["stone"], *(rect(x, y, 2, 1) for x, y in stones)),
        fill(c["grass"], rect(0, ground - 1, 168, 2)),
        sprite(TREE, 161, ground - 10),
        fill(COLORS["D"], rect(3, ground - 12, 1, 11), rect(2, ground - 2, 3, 1)),
        fill(COLORS["Y"], rect(2, ground - 14, 3, 2)),
    ]

    # The sign and the mast on the roof.
    wide = (len(NAME) * 6 - 1) * 2
    sx, sy = (left + right - wide) // 2, top - 17
    parts += [
        fill(c["cable"], *(rect(x, sy + 14, 1, 3) for x in (sx + 4, sx + wide // 2, sx + wide - 5))),
        text(NAME, sx, sy, c["sign"], 2),
        fill(c["cable"], rect(151, top - 13, 1, 13), rect(149, top - 9, 5, 1), rect(150, top - 6, 3, 1)),
        m.shown(fill(COLORS["R"], rect(150, top - 15, 3, 2)), 2, [(0, 1.1)], still=True),
    ]

    # The building, with the lift on the left.
    parts += [fill(c["wall"], rect(left, top, right - left, high * 5 + 2)), fill(c["shaft"], rect(10, top + 2, 22, high * 5 - 2))]
    stop, ride, back = 2.9, 0.8, 1.7
    length = 5 * stop + 4 * ride + back
    stops = [(k * (stop + ride), k * (stop + ride) + stop) for k in range(5)]
    for k, (label, bright) in enumerate(FLOORS):
        y = level[k]
        room = rect(34, y, 124, 18)
        start, end = stops[k]
        parts += [
            fill(c["rooms"][k], room),
            text(label, 38, y + 5, c["label"]),
            m.shown(fill(bright, room) + text(label, 38, y + 5, INK), length, [(max(0, start - 0.1), end + 0.1)], still=True),
            ROOMS[k][0](m, ROOMS[k][1], y),
        ]
        if k < 4:
            parts.append(fill(c["cable"], *(rect(10 + i, y - 2, 1, 1) for i in range(0, 22, 2))))

    # The face from the avatar rides the lift and looks into every room.
    rise = [f"transform:translateY({-k * high}px)" for k in range(5)]
    moves, looks = [], []
    for k, (a, b) in enumerate(stops):
        moves += [(a, rise[k]), (b, rise[k] + ";animation-timing-function:ease-in-out")]
        looks += [(a + 0.05, "transform:none"), (a + 0.35, "transform:translateX(2px)"), (b - 0.3, "transform:none")]
        looks.append((b, f"transform:translateY({1 if k == 4 else -1}px)"))
    moves.append((length, rise[0]))
    looks = [(0, "transform:translateY(1px)"), *looks, (length, "transform:translateY(1px)")]
    y = level[0]
    shut = [(a + 1.5, a + 1.65) for a, _ in stops[:4]]
    wink = [*shut, (stops[4][0] + 1.3, stops[4][0] + 2)]
    eyes = fill(INK, rect(13, y + 1, 2, 4), rect(27, y + 1, 2, 4))
    for x, spans in ((13, shut), (27, wink)):
        eyes += m.shown(fill("#ffffff", rect(x, y + 1, 2, 2), rect(x, y + 4, 2, 1)), length, spans)
    face = (
        fill("#ffffff", rect(10, y, 22, 18))
        + m.loop(eyes, length, looks, "steps(1)")
        + fill(INK, rect(21, y + 1, 2, 10), rect(19, y + 9, 2, 2), rect(15, y + 12, 2, 2), rect(25, y + 12, 2, 2), rect(17, y + 14, 8, 2))
    )
    cable = fill(c["cable"], rect(20, level[4] - 100, 2, 100 + high * 4))
    parts.append('<clipPath id="shaft"><path d="' + rect(10, top + 2, 22, high * 5 - 2) + '"/></clipPath>')
    parts.append(f'<g clip-path="url(#shaft)">{m.loop(cable + face, length, moves)}</g>')
    return svg(168, 132, "A tower with a room for each thing Gireesh works on, and a pixel face riding the lift", m, "".join(parts))


def tile(k):
    """A small square window on one floor, for the headings."""
    body = fill(FLOORS[k][1], rect(0, 0, 18, 18))
    if FLOORS[k][0] == "math":
        body += fill(INK, rect(4, 3, 10, 12), rect(3, 4, 12, 10)) + fill("#ffffff", rect(4, 4, 10, 10))
        body += fill(INK, *(rect(x, y, 2, 2) for x, y in ((5, 5), (11, 5), (8, 8), (5, 11), (11, 11))))
    else:
        art, x, y = {"hardware": (PENGUIN, 3, 3), "GPUs": (CHIP, 1.5, 1.5), "shipping": (PARCEL, 2, 3), "AI agents": (ROBOT, 1.5, 1)}[FLOORS[k][0]]
        body += sprite(art, x, y)
    return svg(18, 18, FLOORS[k][0], Motion(), body)


def svg(width, height, title, motion, body):
    still = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}" if motion.css else ""
    style = f"<style>{''.join(motion.css)}{still}</style>" if motion.css else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" shape-rendering="crispEdges" role="img">'
        f"<title>{title}</title>{style}{body}</svg>\n"
    )


if __name__ == "__main__":
    here = Path(__file__).parent
    for theme in THEMES:
        (here / f"tower-{theme}.svg").write_text(tower(theme))
    for k in range(5):
        (here / f"floor-{k}.svg").write_text(tile(k))
