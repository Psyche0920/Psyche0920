"""Draw the profile's five editorial illustrations with no external assets."""

import itertools
import re
from hashlib import sha256
from html import escape
from math import cos, sin, tau
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[1]
PAPER, IVORY, INK, RED = "#f6f1e5", "#fffbf0", "#142f38", "#d34b32"


class Print:
    def __init__(self, title, tint=PAPER, width=480, height=324):
        self.w, self.h = width, height
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
            f"<title>{escape(title)}</title>",
            (
                '<defs><pattern id="lines" width="6" height="6" patternUnits="userSpaceOnUse">'
                '<path d="M-1 1L1 -1M0 6L6 0M5 7L7 5" stroke="#172f37" opacity=".29" stroke-width="1"/></pattern>'
                '<pattern id="dots" width="8" height="8" patternUnits="userSpaceOnUse">'
                '<circle cx="2" cy="2" r="1" fill="#263832" opacity=".14"/></pattern></defs>'
            ),
            f'<rect width="{width}" height="{height}" fill="{tint}"/>',
        ]

    def add(self, element):
        self.parts.append(element)

    def path(self, d, fill="none", stroke="none", weight=2, opacity=1):
        self.add(
            f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{weight}" opacity="{opacity}" stroke-linejoin="round" stroke-linecap="round"/>'
        )

    def disk(self, x, y, radius, fill, stroke="none", weight=2):
        self.add(
            f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{weight}"/>'
        )

    def box(self, x, y, w, h, color, r=0, border="none", size=2):
        self.add(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}" stroke="{border}" stroke-width="{size}"/>'
        )

    def text(self, x, y, text, size, face, color=INK, bold=400, spacing=0):
        self.add(
            f'<text x="{x}" y="{y}" font-family="{face}" font-size="{size}" letter-spacing="{spacing}" font-weight="{bold}" fill="{color}">{escape(text)}</text>'
        )

    def render(self):
        return "\n".join(self.parts + ["</svg>", ""])


def hills(p, points, base, color, seed, rough=1.5, trees=False):
    rng = Random(seed)
    coords = []
    for (x1, y1), (x2, y2) in itertools.pairwise(points):
        for x in range(x1, x2, 3):
            y = y1 + (x - x1) * (y2 - y1) / (x2 - x1)
            y += rough * (sin(x / 9) + 0.6 * cos(x / 4) + rng.uniform(-1, 1))
            coords.append(f"{x} {round(y)}")
            if trees and rng.random() < 0.6:
                h = rng.randint(4, 17)
                p.path(f"M{x - 3} {int(y) + 4}l3 -{h}l3 {h}Z", color)
    x0, x1 = points[0][0], points[-1][0]
    p.path("M" + "L".join(coords) + f"L{x1} {base}H{x0}Z", color)


def birds(p, x, y, k):
    for dx, dy, s in [(0, 0, 1), (34, -17, 0.7), (50, 7, 0.52)]:
        p.add(f'<g transform="translate({x + dx * k} {y + dy * k}) scale({k * s})">')
        p.path("M-15 -6Q-5 -6 0 0Q5 -9 16 -9Q6 -6 1 4L-1 4Q-7 -3 -15 -6Z", INK)
        p.add("</g>")


def cover():
    p = Print(
        "Weijia Han · Applied AI and full-stack engineering · Heilbronn, Germany",
        PAPER,
        1320,
        356,
    )
    p.disk(1020, 116, 83, RED)
    p.disk(1020, 116, 83, "url(#dots)")
    for x, y, w in [(918, 89, 61), (937, 95, 25), (1060, 125, 124), (1082, 131, 76)]:
        p.box(x, y, w, 2, PAPER)
    hills(
        p,
        [
            (646, 258),
            (716, 200),
            (737, 209),
            (795, 151),
            (826, 171),
            (866, 134),
            (933, 191),
            (992, 160),
            (1057, 194),
            (1180, 121),
            (1324, 105),
        ],
        260,
        "#ced6c9",
        4,
        2.5,
    )
    hills(
        p,
        [
            (695, 257),
            (814, 224),
            (873, 187),
            (909, 205),
            (953, 184),
            (1013, 206),
            (1095, 151),
            (1150, 177),
            (1210, 132),
            (1324, 116),
        ],
        260,
        "#95b2ac",
        9,
        2,
    )
    hills(
        p,
        [
            (541, 263),
            (651, 223),
            (711, 231),
            (781, 195),
            (819, 203),
            (905, 250),
            (964, 262),
        ],
        266,
        "#527d80",
        28,
        1.6,
        True,
    )
    hills(
        p,
        [(938, 259), (1034, 224), (1118, 213), (1199, 163), (1324, 97)],
        266,
        "#355961",
        50,
        1.9,
        True,
    )
    p.path("M490 260H1320V356H490Z", "#d6e0d6")
    rng = Random(15)
    for i in range(120):
        x, y = rng.randrange(553, 1308), rng.randrange(262, 356)
        p.path(
            f"M{x} {y}h{rng.randrange(6, 84)}",
            stroke=(IVORY if i % 2 else "#89aba8"),
            weight=rng.choice([1, 1, 2]),
            opacity=0.85,
        )
    hills(
        p,
        [
            (395, 359),
            (566, 287),
            (640, 273),
            (714, 258),
            (786, 290),
            (893, 312),
            (1010, 364),
        ],
        362,
        "#284e55",
        10,
        2,
        True,
    )
    p.path(
        "M664 282L825 297L931 304L813 315L898 324L999 363L1018 365L1021 270L689 270Z",
        "#d6e0d6",
    )
    p.path("M691 283L915 304L827 311M1088 279L1270 267", stroke=IVORY)
    hills(
        p, [(1070, 352), (1176, 307), (1233, 291), (1323, 235)], 360, INK, 20, 2, True
    )
    hills(
        p,
        [(422, 356), (602, 318), (690, 302), (798, 337), (873, 358)],
        370,
        INK,
        21,
        2,
        True,
    )
    p.path("M968 288L1021 287L1012 293L976 293Z", INK)
    p.path("M992 237L990 284H970Q987 263 992 237Z", IVORY)
    p.path("M995 243L997 284H1013Z", RED)
    p.path("M994 237V288", stroke=INK, weight=1.5)
    p.path("M974 297h50M984 302h21", stroke="#60817a", weight=1.5)
    birds(p, 797, 86, 1.26)
    # A quiet left margin keeps type clear of the distant ridgeline.
    p.add(
        '<defs><linearGradient id="fog"><stop stop-color="#f6f1e5"/><stop offset="1" stop-color="#f6f1e5" stop-opacity="0"/></linearGradient></defs>'
    )
    p.box(0, 0, 555, 356, PAPER)
    p.box(554, 0, 255, 356, "url(#fog)")
    for x, y, scale in [
        (1192, 309, 0.75),
        (1245, 310, 1.12),
        (1295, 281, 1.46),
        (699, 339, 0.56),
        (654, 335, 0.82),
    ]:
        p.add(f'<g transform="translate({x} {y}) scale({scale})">')
        p.path("M-3 5L0 -173L4 5Z", INK)
        for j in range(16):
            wy = -159 + j * 9
            spread = int(5 + j * 1.95)
            for sign in (-1, 1):
                dx = spread * sign
                p.path(
                    f"M0 {wy - 11}l{dx} {rng.randint(12, 21)}l{-int(dx * 0.43)} -2l{int(dx * 0.15)} 6L0 {wy + 8}Z",
                    INK,
                )
        p.add("</g>")
    p.box(60, 64, 47, 5, RED)
    p.text(124, 73, "HEILBRONN, GERMANY", 18, "Menlo,Consolas,monospace", INK, 600, 2.4)
    p.text(54, 199, "Weijia Han", 115, "Georgia,Times New Roman,serif", INK, 400, -4)
    p.text(
        62,
        259,
        "Applied AI & full-stack engineering",
        31,
        "Arial,Helvetica,sans-serif",
        INK,
        500,
        -0.4,
    )
    return p


def pencil(p, x, y, angle):
    p.add(f'<g transform="translate({x} {y}) rotate({angle})">')
    p.path("M0 0V-174H20V0L10 33Z", "#f1cd91", INK, 3)
    p.box(0, -171, 20, 170, RED)
    p.box(13, -171, 7, 170, "#983b29")
    p.box(3, -171, 3, 170, "#f89367")
    p.box(-1, -165, 22, 12, IVORY, 0, INK)
    p.path("M6 20H14L10 33Z", INK)
    p.add("</g>")


def coach():
    p = Print("GoalCoach · The character 学 means to study", "#e7dfc9")
    p.disk(321, 119, 135, "#cd553b")
    p.box(0, 0, 480, 324, "url(#dots)")
    for i in range(9):
        p.path(
            f"M-10 {232 + i * 9}q80 -28 160 0t160 0t180 -10", stroke=IVORY, weight=1.4
        )
    p.add('<g transform="translate(82 54) rotate(-13 127 119)">')
    p.box(0, 0, 235, 230, "#234956", 13, INK, 3)
    p.box(15, 0, 6, 229, "#588382")
    for x in (34, 43):
        p.box(x, 17, 2, 193, "#dbc393")
    p.add("</g>")
    p.add('<g transform="translate(147 35) rotate(7 109 118)">')
    p.box(7, 9, 218, 244, INK, 10)
    p.box(0, 0, 218, 244, IVORY, 10, INK, 3)
    p.box(29, 20, 160, 160, "none", 0, "#df9981", 1.3)
    p.path(
        "M29 20L189 180M29 180L189 20M109 20V180M29 100H189",
        stroke="#ecc0a5",
        weight=1.1,
    )
    # Hand-lettered xue.
    for d in [
        "M64 46Q84 50 85 64Q80 73 74 66Z",
        "M99 35Q123 48 116 59Q109 66 105 53Z",
        "M145 33L159 43Q150 55 126 67Z",
        "M55 68Q60 89 50 98Q39 99 44 87Z",
        "M56 77L159 66L174 76L150 94L155 76L64 85Z",
        "M78 97L129 89L141 97L110 117L118 122Q127 174 103 170L87 152L105 156Q113 146 103 115L119 100L85 106Z",
        "M49 126L157 115L168 124L58 135Z",
    ]:
        p.path(d, INK)
    p.text(83, 218, "xué", 28, "Georgia,serif", INK, 600, 1.3)
    p.disk(183, 209, 15, RED)
    p.path("M176 209l5 5 10 -11", stroke=IVORY, weight=3)
    p.add("</g>")
    pencil(p, 355, 255, 24)
    return p


def forecast():
    p = Print(
        "Kaufland · Citrus illustration and a decorative forecast curve", "#d7e3da"
    )
    p.box(0, 0, 480, 324, "url(#dots)")
    for x in range(34, 480, 51):
        p.box(x, 0, 1.3, 324, IVORY)
    for y in range(28, 324, 51):
        p.box(0, y, 480, 1.3, IVORY)
    p.path("M-4 166L54 99L98 127L151 84L203 131L265 65L308 92", stroke=INK, weight=4)
    p.add(
        f'<path d="M308 92L362 39L407 74L486 13" stroke="{RED}" fill="none" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    for x, y in [(54, 99), (308, 92), (407, 74)]:
        p.disk(x, y, 7, IVORY, INK, 3)
    p.add('<ellipse cx="237" cy="275" rx="182" ry="17" fill="#809990"/>')
    p.disk(183, 185, 101, "#f19733", INK, 3)
    p.path("M105 121C93 239 206 273 274 210C241 326 50 291 87 154Z", "#db612b")
    p.path("M132 100C84 166 122 236 176 272Q58 221 132 100Z", "url(#lines)")
    rng = Random(31)
    for _ in range(210):
        a, r = rng.uniform(0, tau), rng.uniform(48, 96)
        p.disk(
            round(183 + r * cos(a)),
            round(185 + r * sin(a)),
            rng.choice([1, 1, 1.6]),
            "#c45621" if sin(a) > 0.1 else "#f9c164",
        )
    p.path("M180 98Q166 56 143 37", stroke=INK, weight=6)
    p.path("M170 74Q220 -10 303 43Q247 103 170 74Z", "#277263", INK, 3)
    p.path("M170 74Q236 35 303 43Q247 103 170 74Z", INK)
    p.path("M170 74Q220 43 279 46", stroke="#acc3a2", weight=2)
    p.path("M167 74Q127 16 70 61Q101 88 167 74Z", INK)
    p.path("M102 57L162 71", stroke="#98be9f")
    p.disk(314, 205, 88, "#ef8524", INK, 3)
    p.disk(314, 205, 79, "#fff1c8")
    for j in range(10):
        p.add(f'<g transform="translate(314 205) rotate({j * 36})">')
        p.path(
            "M-2 -10L-20 -66Q-20 -72 -17 -72Q0 -77 17 -72Q22 -70 20 -65L2 -10Z",
            ["#f09227", "#e76a2a", "#f9a52a"][j % 3],
        )
        p.path("M-2 -20L-9 -63M1 -40L5 -65", stroke="#ffbf5b", weight=2)
        p.add("</g>")
    return p


def portal():
    p = Print("PastPort · An illustrated stone arch framing a landscape", "#e7c491")
    p.box(0, 0, 480, 324, "url(#dots)")
    for i in range(9):
        x = -(i % 2) * 52
        for j in range(6):
            p.box(x + 104 * j, i * 41, 104, 41, "none", 0, "#a36b4c", 1.3)
    p.path("M62 324V158A178 178 0 0 1 418 158V324Z", "#c79060", INK, 3)
    p.path("M82 324V160A158 158 0 0 1 398 160V324Z", PAPER, INK, 3)
    for j in range(15):
        p.add(f'<g transform="translate(240 160) rotate({j * 12 - 84})">')
        p.path(
            "M-16 -157L16 -157L12 -119H-12Z",
            ["#ebb574", "#f3d9a8", "#efc484"][j % 3],
            INK,
            2,
        )
        p.add("</g>")
    p.path("M114 325V160A126 126 0 0 1 366 160V325Z", INK)
    p.add(
        '<defs><clipPath id="window"><path d="M130 325V162A110 110 0 0 1 350 162V325Z"/></clipPath></defs><g clip-path="url(#window)">'
    )
    p.box(120, 44, 240, 290, "#f8e6bf")
    p.disk(267, 143, 45, RED)
    birds(p, 199, 111, 0.66)
    hills(
        p,
        [(112, 141), (204, 165), (239, 189), (297, 151), (320, 168), (366, 120)],
        250,
        "#9fafa1",
        16,
        1.3,
    )
    hills(
        p,
        [(116, 155), (204, 210), (276, 189), (313, 205), (365, 174)],
        255,
        "#457370",
        12,
    )
    hills(
        p, [(115, 200), (190, 231), (275, 224), (368, 191)], 330, "#274951", 10, 1, True
    )
    p.path("M280 227C174 259 315 245 158 324H316C353 281 186 267 280 227Z", "#f1b66f")
    p.add("</g>")
    for x in (82, 355):
        p.box(x, 159, 43, 165, "#f1cb92", 0, INK)
        p.box(x + 24, 159, 17, 165, "url(#lines)")
        for y in (170, 212, 256, 300):
            p.box(x, y, 43, 2, INK)
        for y in (155, 297):
            p.box(x - 8, y, 59, 15, "#ffdfaa", 2, INK)
            p.box(x - 8, y + 12, 59, 5, INK)
    p.path(
        "M25 324Q59 263 34 210Q76 250 62 324ZM410 324Q425 228 474 212Q443 254 446 324Z",
        INK,
    )
    for i in range(3):
        p.path(
            f"M{20 + i * 10} 324q10 -{i * 24 + 32} -65 -{i * 20 + 53}q34 55 65 {i * 20 + 53}",
            INK,
        )
        p.path(
            f"M{412 + i * 11} 324q13 -{i * 23 + 26} 74 -{i * 24 + 44}l-53 {i * 24 + 44}",
            INK,
        )
    return p


def timetable():
    p = Print(
        "Planbar · An illustrated class timetable with a confirmed slot", "#a9c5be"
    )
    p.box(0, 0, 480, 324, "url(#dots)")
    p.disk(119, 134, 115, "#f3d69b")
    p.add('<g transform="translate(63 52) rotate(-6 160 110)">')
    p.box(10, 12, 315, 214, INK, 12)
    p.box(0, 0, 315, 214, IVORY, 12, INK, 3)
    p.path("M0 42V12Q0 0 12 0H303Q315 0 315 12V42Z", RED, INK, 3)
    for x in (39, 99, 159, 219, 279):
        p.disk(x, 19, 8, INK)
        p.box(x - 5, -16, 10, 37, IVORY, 5, INK, 3)
    for i in range(6):
        p.box(21 + 55 * i, 57, 1, 137, "#91a7a4")
    for j in range(5):
        p.box(21, 57 + j * 34, 275, 1, "#91a7a4")
    for i, j, c in [
        (0, 0, INK),
        (2, 0, "#508987"),
        (3, 0, "#eab15f"),
        (1, 1, "#d96944"),
        (4, 1, "#508987"),
        (0, 2, "#eab15f"),
        (3, 2, INK),
        (2, 3, "#508987"),
    ]:
        p.box(26 + 55 * i, 62 + 34 * j, 45, 24, c, 4)
        p.box(32 + 55 * i, 70 + 34 * j, 26, 2, IVORY)
        p.box(32 + 55 * i, 76 + 34 * j, 16, 2, IVORY)
    p.path("M159 95q-33 0 -33 17q0 19 32 19t33 -19Q191 93 163 91", stroke=RED, weight=4)
    p.add("</g>")
    pencil(p, 385, 224, 17)
    p.disk(346, 237, 57, INK)
    p.disk(342, 231, 55, "#266659", INK, 3)
    p.disk(342, 231, 47, "none", IVORY, 1.5)
    p.path("M315 231l18 18 36 -39", stroke=IVORY, weight=10)
    return p


def main():
    readme = ROOT / "README.md"
    content = readme.read_text(encoding="utf-8")
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    drawings = {
        "cover": cover,
        "goalcoach": coach,
        "kaufland": forecast,
        "pastport": portal,
        "planbar": timetable,
    }
    for key, draw in drawings.items():
        svg = draw().render()
        digest = sha256(svg.encode()).hexdigest()[:10]
        target = assets / f"{key}-{digest}.svg"
        updated, hits = re.subn(
            rf'src="assets/{key}(?:-[a-f0-9]{{10}})?\.svg"',
            f'src="assets/{target.name}"',
            content,
        )
        if hits != 1:
            raise ValueError(f"Expected one README illustration for {key}")
        target.write_text(svg, encoding="utf-8")
        content = updated
    readme.write_text(content, encoding="utf-8")
    for key in drawings:
        for path in assets.glob(f"{key}-*.svg"):
            if (
                re.fullmatch(rf"{key}-[a-f0-9]{{10}}\.svg", path.name)
                and path.name not in content
            ):
                path.unlink()


if __name__ == "__main__":
    main()
