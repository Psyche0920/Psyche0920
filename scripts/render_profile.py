"""Render a self-contained GitHub portfolio from attributable project evidence."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from typing import cast
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
BG = "#090e1c"
PANEL = "#10192c"
INK = "#edf4ff"
MUTED = "#afc0da"
CYAN = "#63e8ed"
PURPLE = "#ad95ff"
LIME = "#c4f17b"
FONT = "Inter,Helvetica Neue,Arial,sans-serif"
MONO = "Consolas,Menlo,monospace"
ACHIEVEMENTS = ("Quickdraw", "Pair Extraordinaire", "Pull Shark", "YOLO")


class ProfileDataError(RuntimeError):
    """Public source data could not be retrieved or validated."""


@dataclass(frozen=True, slots=True)
class Repository:
    name: str
    language: str | None
    stars: int


@dataclass(frozen=True, slots=True)
class ContributionDay:
    day: date
    level: int


@dataclass(frozen=True, slots=True)
class Snapshot:
    captured: str
    repositories: tuple[Repository, ...]
    followers: int
    contributions: int
    days: tuple[ContributionDay, ...]


@dataclass(frozen=True, slots=True)
class Focus:
    label: str
    projects: tuple[str, ...]


FOCUSES = (
    Focus(
        "Applied AI",
        (
            "Planbar",
            "GoalCoach",
            "PastPort",
            "RAG-against-the-machine",
            "Python_callmemaybe",
        ),
    ),
    Focus("Data & optimization", ("Data-Track", "Planbar", "Python-fly_in")),
    Focus("Backend & state", ("Planbar", "GoalCoach", "PastPort", "To-Do")),
    Focus(
        "Algorithms & games", ("push_swap", "python_amazing", "Python-fly_in", "pacman")
    ),
    Focus(
        "Systems & C",
        ("libft", "ft_printf", "get_next_line", "c_codexion", "born2beroot"),
    ),
    Focus("Product delivery", ("Planbar", "GoalCoach", "PastPort", "To-Do")),
)


class CalendarParser(HTMLParser):
    """Read published contribution levels without authenticated browser data."""

    def __init__(self) -> None:
        super().__init__()
        self.days: list[ContributionDay] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "td" and values.get("data-date") and values.get("data-level"):
            self.days.append(
                ContributionDay(
                    date.fromisoformat(str(values["data-date"])),
                    int(str(values["data-level"])),
                )
            )


class PublicGitHubSource:
    """Fetch only unauthenticated public profile endpoints, never private repos."""

    @staticmethod
    def text(url: str) -> str:
        request = Request(
            url,
            headers={
                "User-Agent": "Psyche0920-Portfolio",
                "Accept": "application/vnd.github+json",
            },
        )
        try:
            with urlopen(request, timeout=30) as response:
                payload = cast(bytes, response.read())
                return payload.decode("utf-8")
        except (HTTPError, URLError, TimeoutError, UnicodeError) as exc:
            raise ProfileDataError(
                f"Cannot refresh public profile source: {url}"
            ) from exc

    def fetch(self) -> Snapshot:
        user = cast(
            dict[str, object],
            json.loads(self.text("https://api.github.com/users/Psyche0920")),
        )
        records: list[Repository] = []
        for page in range(1, 101):
            batch = cast(
                list[dict[str, object]],
                json.loads(
                    self.text(
                        f"https://api.github.com/users/Psyche0920/repos?per_page=100&type=owner&page={page}"
                    )
                ),
            )
            for item in batch:
                language = item.get("language")
                records.append(
                    Repository(
                        str(item["name"]),
                        str(language) if language else None,
                        self.integer(item["stargazers_count"]),
                    )
                )
            if len(batch) < 100:
                break
        calendar = self.text("https://github.com/users/Psyche0920/contributions")
        return self.parse(calendar, tuple(records), self.integer(user["followers"]))

    @staticmethod
    def integer(value: object) -> int:
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            raise ProfileDataError("Expected a non-negative integer in GitHub response")
        return value

    @staticmethod
    def parse(calendar: str, repos: tuple[Repository, ...], followers: int) -> Snapshot:
        parser = CalendarParser()
        parser.feed(calendar)
        total = re.search(r"([\d,]+)\s+contributions?\s+in the last year", calendar)
        if total is None or not parser.days:
            raise ProfileDataError(
                "GitHub calendar format changed; preserve the previous assets"
            )
        return Snapshot(
            date.today().isoformat(),
            repos,
            followers,
            int(total[1].replace(",", "")),
            tuple(parser.days),
        )


@dataclass(slots=True)
class Svg:
    width: int
    height: int
    title: str
    parts: list[str] = field(default_factory=list)

    def add(self, markup: str) -> None:
        self.parts.append(markup)

    def text(
        self,
        x: float,
        y: float,
        label: str,
        size: int = 18,
        color: str = INK,
        weight: int = 400,
        anchor: str = "start",
        mono: bool = False,
    ) -> None:
        self.add(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" font-family="{MONO if mono else FONT}">{escape(label)}</text>'
        )

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str = PANEL,
        stroke: str = "#24314b",
        radius: int = 18,
    ) -> None:
        self.add(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>'
        )

    def line(
        self, x1: float, y1: float, x2: float, y2: float, color: str = "#26344e"
    ) -> None:
        self.add(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{color}" fill="none"/>')

    def render(self) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" viewBox="0 0 {self.width} {self.height}" role="img" aria-labelledby="title">
<title id="title">{escape(self.title)}</title>
<defs>
<linearGradient id="wave"><stop stop-color="{BG}" stop-opacity="0"/><stop offset=".18" stop-color="{CYAN}"/><stop offset=".6" stop-color="{PURPLE}"/><stop offset=".92" stop-color="{CYAN}"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>
<linearGradient id="mesh" x2="1" y2="1"><stop stop-color="{CYAN}"/><stop offset=".48" stop-color="#567bb6"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#5446af" stop-opacity=".58"/><stop offset=".7" stop-color="#34317e" stop-opacity=".28"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<radialGradient id="sphere" cx=".38" cy=".35" r=".7"><stop stop-color="#1b2b50"/><stop offset=".7" stop-color="#0b1532"/><stop offset="1" stop-color="#423876"/></radialGradient>
<pattern id="grid" width="38" height="38" patternUnits="userSpaceOnUse"><path d="M38 0H0V38" fill="none" stroke="#1c2944" stroke-width=".8"/></pattern>
<style>
@keyframes pulse{{0%,100%{{opacity:.09}}50%{{opacity:.45}}}}
@keyframes travel{{to{{stroke-dashoffset:-100}}}}
@keyframes flow{{to{{stroke-dashoffset:-128}}}}
.pulse{{animation:pulse 4s ease-in-out infinite}}
.orbit{{animation:travel 22s linear infinite}}
.reverse{{animation:travel 31s linear infinite reverse}}
.flow{{animation:flow 10s linear infinite}}
@media(prefers-reduced-motion:reduce){{.pulse,.orbit,.reverse,.flow{{animation:none}}}}
</style>
</defs>
<rect x="1" y="1" width="{self.width - 2}" height="{self.height - 2}" rx="22" fill="{BG}" stroke="#293650"/>
{"".join(self.parts)}</svg>'''


@dataclass(frozen=True, slots=True)
class ProjectCard:
    slug: str
    title: str
    category: str
    subtitle: str
    stack: str
    accent: str


PROJECTS = (
    ProjectCard(
        "goalcoach",
        "GoalCoach",
        "01 / LEVEL3 AI ENGINEERING",
        "Adaptive language learning",
        "PydanticAI  ·  FastAPI  ·  SQLite",
        CYAN,
    ),
    ProjectCard(
        "kaufland",
        "Kaufland",
        "02 / LEVEL3 DATA SCIENCE",
        "Retail demand forecasting",
        "scikit-learn  ·  SHAP  ·  Streamlit",
        PURPLE,
    ),
    ProjectCard(
        "pastport",
        "PastPort",
        "03 / KÖK&KOD FINALIST",
        "Immersive 3D storytelling",
        "LangGraph  ·  Python  ·  JavaScript",
        LIME,
    ),
    ProjectCard(
        "planbar",
        "Planbar",
        "04 / KI HACKATHON · 2ND PLACE",
        "AI-assisted scheduling",
        "OR-Tools  ·  Node.js  ·  SQLite",
        "#ffba81",
    ),
)


class ProfileRenderer:
    def __init__(self, snapshot: Snapshot) -> None:
        self.snapshot = snapshot
        self.assets = ROOT / "assets"
        self.assets.mkdir(exist_ok=True)
        self.files: dict[str, str] = {}

    def save(self, name: str, canvas: Svg) -> None:
        content = canvas.render()
        digest = hashlib.sha256(content.encode("utf-8")).hexdigest()[:10]
        filename = f"{name}-{digest}.svg"
        self.files[name] = filename
        (self.assets / filename).write_text(content, encoding="utf-8")

    @staticmethod
    def grid(s: Svg) -> None:
        s.add(
            f'<rect x="1" y="1" width="{s.width - 2}" height="{s.height - 2}" rx="21" fill="url(#grid)"/>'
        )

    @staticmethod
    def network(s: Svg, cx: int, cy: int, scale: float) -> None:
        """A wireframe sphere, a six-node graph and a pair of inclined orbits."""
        s.add(f'<g transform="translate({cx} {cy}) scale({scale})">')
        s.add('<ellipse rx="293" ry="237" fill="url(#halo)"/>')
        # A ribbon behind the globe echoes the data curves in the project cards.
        for j in range(13):
            y = 55 + j * 3
            s.add(
                f'<path d="M-342 {y} C-217 {y - 25} -236 {-164 + j * 8} -121 {-51 + j * 5} S90 {145 - j * 6} 265 {-87 + j * 5}" fill="none" stroke="url(#wave)" stroke-width="1.15" opacity=".53"/>'
            )
        s.add(
            '<circle r="124" fill="url(#sphere)" stroke="#587ab0" stroke-opacity=".64"/>'
        )
        s.add(
            '<g transform="rotate(-23)" stroke="url(#mesh)" fill="none" opacity=".56">'
        )
        for x in range(-75, 76, 15):
            angle = math.radians(x)
            s.add(
                f'<ellipse cy="{124 * math.sin(angle):.2f}" rx="{124 * math.cos(angle):.2f}" ry="{9 * math.cos(angle):.2f}"/>'
            )
        for a in range(12, 90, 15):
            s.add(f'<ellipse rx="{124 * math.sin(math.radians(a)):.2f}" ry="124"/>')
        s.add("</g>")
        s.add(
            '<circle r="151" fill="none" stroke="#7186c0" stroke-width="1.6" stroke-dasharray="2 12"/>'
        )
        for angle, r, h, color, animation in (
            (-24, 205, 58, CYAN, "orbit"),
            (43, 181, 64, PURPLE, "reverse"),
        ):
            s.add(
                f'<g transform="rotate({angle})"><ellipse rx="{r}" ry="{h}" stroke="{color}" stroke-width="1.7" fill="none" opacity=".66"/>'
            )
            s.add(
                f'<ellipse class="{animation}" rx="{r}" ry="{h}" stroke="{color}" stroke-width="7" stroke-linecap="round" fill="none" pathLength="100" stroke-dasharray="0.1 49.9"/></g>'
            )
        pts = [(0, -90), (78, -45), (78, 45), (0, 90), (-78, 45), (-78, -45), (0, 0)]
        for i, (x, y) in enumerate(pts):
            for xx, yy in pts[i + 1 :]:
                s.line(x, y, xx, yy, "#435d92")
        s.add(
            f'<path d="M0 -90L78 -45L0 0L-78 45L0 90L78 45L0 0L-78 -45Z" fill="none" stroke="{CYAN}" stroke-width="2.3" stroke-dasharray="7 9" class="flow"/>'
        )
        for i, (x, y) in enumerate(pts):
            color = CYAN if i % 2 else PURPLE
            if i == 6:
                color = INK
            radius = 10 if i == 6 else 5.5
            s.add(
                f'<circle cx="{x}" cy="{y}" r="{radius + 6}" fill="{color}" opacity=".17" class="pulse" style="animation-delay:-{i / 2}s"/><circle cx="{x}" cy="{y}" r="{radius}" fill="{color}"/>'
            )
        for x, y in [(118, -94), (-145, 42), (207, 25), (-186, -74)]:
            s.add(
                f'<path d="M{x - 5} {y}h10m-5 -5v10" stroke="{LIME if x == 118 else CYAN}" stroke-width="1.9"/>'
            )
        s.add("</g>")

    def hero(self, compact: bool = False) -> None:
        s = Svg(
            680 if compact else 1200,
            254 if compact else 356,
            "Weijia Han · Applied AI and full-stack engineering · Heilbronn, Germany",
        )
        self.grid(s)
        if compact:
            self.network(s, 540, 127, 0.56)
            s.text(26, 55, "@PSYCHE0920", 22, CYAN, 600, mono=True)
            s.text(24, 128, "Weijia Han", 62, INK, 700)
            s.text(27, 180, "Applied AI & full-stack", 28, CYAN, 600)
            s.text(27, 220, "Heilbronn, Germany", 23, MUTED)
        else:
            self.network(s, 932, 178, 1)
            s.text(50, 56, "WEHAN  /  @PSYCHE0920", 18, CYAN, 600, mono=True)
            s.text(45, 151, "Weijia Han", 84, INK, 700)
            s.text(50, 206, "APPLIED AI & FULL-STACK ENGINEERING", 28, CYAN, 600)
            s.line(50, 238, 630, 238, "#293a59")
            s.text(50, 282, "Heilbronn, Germany", 22, INK, 500)
            s.text(
                50,
                316,
                "42 HEILBRONN  /  LEVEL3 AI ENGINEERING + DATA SCIENCE",
                16,
                MUTED,
                mono=True,
            )
        self.save("hero-mobile" if compact else "hero", s)

    def snapshot_panel(self) -> None:
        s = Svg(
            1200,
            172,
            "GitHub snapshot: public repositories, yearly contributions, earned achievements and portfolio focus areas",
        )
        metrics = (
            (str(len(self.snapshot.repositories)), "PUBLIC REPOSITORIES", CYAN),
            (str(self.snapshot.contributions), "CONTRIBUTIONS / YEAR", PURPLE),
            (f"{len(ACHIEVEMENTS):02}", "EARNED ACHIEVEMENTS", LIME),
            (f"{len(FOCUSES):02}", "PORTFOLIO FOCUS AREAS", CYAN),
        )
        for i, (number, label, color) in enumerate(metrics):
            x = 36 + i * 294
            if i:
                s.line(x - 18, 30, x - 18, 119)
            s.text(x, 81, number, 49, color, 700)
            s.text(x, 111, label, 13, MUTED, mono=True)
        s.text(
            36,
            149,
            f"GITHUB PUBLIC SNAPSHOT  /  {self.snapshot.captured}  /  Source: public GitHub activity",
            13,
            MUTED,
            mono=True,
        )
        self.save("snapshot", s)

    def radar(self) -> None:
        s = Svg(
            1200,
            535,
            "Portfolio radar: number of evidenced projects per focus area; language chart: primary language of public source repositories",
        )
        s.text(34, 47, "PORTFOLIO RADAR", 20, CYAN, 600, mono=True)
        s.text(646, 47, "LANGUAGE FOOTPRINT", 20, PURPLE, 600, mono=True)
        s.text(34, 78, "Project counts by area, including team projects", 16, MUTED)
        s.text(646, 78, "Primary language of public source repositories", 16, MUTED)
        s.line(607, 30, 607, 485)
        cx, cy, radius = 302, 282, 139

        def point(i: int, r: float) -> tuple[float, float]:
            angle = -math.pi / 2 + i * math.pi / 3
            return cx + r * math.cos(angle), cy + r * math.sin(angle)

        for level in range(1, 5):
            coords = " ".join(
                f"{x:.2f},{y:.2f}"
                for x, y in (point(i, radius * level / 4) for i in range(6))
            )
            s.add(f'<polygon points="{coords}" fill="none" stroke="#263650"/>')
            s.text(cx + 7, cy - radius * level / 4 + 5, str(level * 2), 11, MUTED)
        for i, focus in enumerate(FOCUSES):
            x, y = point(i, radius)
            s.line(cx, cy, x, y)
            lx, ly = point(i, radius + 34)
            s.text(lx, ly, focus.label, 15, INK, 600, "middle")
            s.text(
                lx, ly + 20, f"{len(focus.projects)} projects", 13, CYAN, 400, "middle"
            )
        values = [point(i, radius * len(f.projects) / 8) for i, f in enumerate(FOCUSES)]
        s.add(
            '<polygon points="'
            + " ".join(f"{x:.2f},{y:.2f}" for x, y in values)
            + f'" fill="{CYAN}" fill-opacity=".16" stroke="{CYAN}" stroke-width="3"/>'
        )
        for x, y in values:
            s.add(f'<circle class="pulse" cx="{x}" cy="{y}" r="5" fill="{LIME}"/>')
        s.text(34, 510, "Project counts 0–8  /  Categories overlap", 13, MUTED)
        languages = Counter(
            r.language
            for r in self.snapshot.repositories
            if r.language and r.name != "Psyche0920"
        )
        total = sum(languages.values())
        colors = (CYAN, PURPLE, LIME, "#ffb884", "#f18dbb")
        offset = 0.0
        circumference = 2 * math.pi * 101
        s.add(
            '<circle cx="900" cy="260" r="101" stroke="#1b2840" stroke-width="27" fill="none"/>'
        )
        for (language, count), color in zip(
            languages.most_common(), colors, strict=False
        ):
            length = count / total * circumference
            s.add(
                f'<circle cx="900" cy="260" r="101" fill="none" stroke="{color}" stroke-width="27" stroke-dasharray="{length} {circumference - length}" stroke-dashoffset="{-offset}" transform="rotate(-90 900 260)"/>'
            )
            offset += length
        s.text(900, 252, str(total), 53, INK, 700, "middle")
        s.text(900, 281, "SOURCE REPOS", 13, MUTED, 400, "middle", True)
        for i, ((language, count), color) in enumerate(
            zip(languages.most_common(), colors, strict=False)
        ):
            x = 708 + (i % 2) * 230
            y = 412 + (i // 2) * 28
            s.add(f'<circle cx="{x}" cy="{y - 6}" r="5" fill="{color}"/>')
            s.text(x + 16, y, f"{language}  {count}/{total}", 17, INK, 600)
        s.text(646, 486, "Each repository counts once.", 13, MUTED)
        s.text(
            646, 510, f"Source: GitHub REST API · {self.snapshot.captured}", 12, MUTED
        )
        self.save("radar-languages", s)

    def activity(self) -> None:
        s = Svg(
            1200,
            354,
            "Contribution skyline using GitHub's published daily contribution intensity",
        )
        s.text(34, 47, "CONTRIBUTION SKYLINE", 20, CYAN, 600, mono=True)
        s.text(34, 78, "Daily activity on GitHub", 17, MUTED)
        s.text(1160, 47, str(self.snapshot.contributions), 33, LIME, 700, "end")
        s.text(1160, 77, "contributions / last year", 14, MUTED, 400, "end")
        first = min(x.day for x in self.snapshot.days)
        colors = ("#142137", "#1b606e", "#208e9a", "#3ac9d0", CYAN)
        for d in sorted(self.snapshot.days, key=lambda x: x.day.weekday()):
            delta = (d.day - first).days
            col, row = delta // 7, delta % 7
            x, y = 42 + col * 19 + row * 5, 137 + row * 17
            h = d.level * 8
            s.add(
                f'<g><title>{d.day.isoformat()} · GitHub intensity {d.level}/4</title><path d="M{x},{y - h}l14,-4l5,5l-14,4Z" fill="{colors[d.level]}"/><path d="M{x},{y - h}l14,-4v{h + 4}l-14,4Z" fill="{colors[d.level]}" fill-opacity=".64"/><path d="M{x + 14},{y - h - 4}l5,5v{h + 4}l-5,-5Z" fill="{colors[d.level]}" fill-opacity=".35"/></g>'
            )
        s.text(
            34,
            303,
            f"{first.strftime('%b %Y').upper()} → {max(d.day for d in self.snapshot.days).strftime('%b %Y').upper()}",
            14,
            MUTED,
            mono=True,
        )
        s.text(
            34,
            330,
            f"Public calendar snapshot · {self.snapshot.captured} · Heights reflect GitHub intensity levels, not commit counts",
            12,
            MUTED,
        )
        for i, c in enumerate(colors):
            s.rect(1006 + i * 25, 294, 18, 18, c, c, 3)
        self.save("activity", s)

    @staticmethod
    def mark(s: Svg, p: ProjectCard) -> None:
        """Draw each project's symbol around a shared local origin."""
        c = p.accent
        s.add('<ellipse rx="146" ry="135" fill="url(#halo)"/>')
        s.add(
            f'<circle r="81" stroke="{c}" fill="none" stroke-opacity=".3" stroke-width="1.5" stroke-dasharray="2 8"/>'
        )
        if p.slug == "goalcoach":
            # A book inside two open review cycles.
            for r, span, angle, color in ((69, 315, -65, c), (56, 230, -3, PURPLE)):
                length = 2 * math.pi * r
                s.add(
                    f'<circle r="{r}" fill="none" stroke="#1b2b47" stroke-width="5"/>'
                )
                s.add(
                    f'<circle r="{r}" transform="rotate({angle})" stroke="{color}" stroke-width="5" stroke-linecap="round" fill="none" stroke-dasharray="{span} {length - span}"/>'
                )
            s.add(
                f'<path d="M0 -16Q-15 -28 -34 -25V19Q-13 18 0 29Q13 18 34 19V-25Q15 -28 0 -16Z" fill="#163852" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            )
            s.add(
                f'<path d="M0 -16V28M-26 -13l16 5m-16 7 16 5M10 -8l16 -5M10 4l16 -5" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
            )
            s.add(f'<circle cx="7" cy="-69" r="6" fill="{LIME}"/>')
        elif p.slug == "kaufland":
            # A schematic, independent of sales figures and of the demo dataset.
            for x, h in [
                (-66, 24),
                (-45, 46),
                (-24, 37),
                (-3, 75),
                (18, 58),
                (39, 81),
                (60, 101),
            ]:
                s.rect(x - 6, 54 - h, 12, h, "#372e69", "#61569c", 3)
            s.line(-81, 59, 80, 59, "#8897c4")
            s.add(
                f'<path d="M-74 19L-45 -8L-24 2L-3 -38L18 -20" stroke="{CYAN}" fill="none" stroke-width="4" stroke-linejoin="round"/>'
            )
            s.add(
                f'<path d="M18 -20L39 -51L60 -64" stroke="{c}" fill="none" stroke-width="4" stroke-dasharray="7 5"/>'
            )
            for x, y in [(-45, -8), (-3, -38), (18, -20), (60, -64)]:
                s.add(
                    f'<circle cx="{x}" cy="{y}" r="5" fill="{BG}" stroke="{c if x > 18 else CYAN}" stroke-width="3"/>'
                )
        elif p.slug == "pastport":
            # Three isometric scene layers and a location pin.
            for i, (y, color) in enumerate(((40, PURPLE), (17, CYAN), (-6, c))):
                s.add(
                    f'<path d="M-75 {y}l75 -34 75 34 -75 35Z" fill="{("#151d39", "#123244", "#233b36")[i]}" stroke="{color}" stroke-width="3"/>'
                )
            s.add(
                f'<path d="M-40 1l27 -13 26 12 27 -12M-16 19l43 -20" fill="none" stroke="{c}" stroke-width="2" opacity=".58"/>'
            )
            s.add(
                f'<ellipse cy="-2" rx="17" ry="7" stroke="{c}" fill="{PANEL}" stroke-width="2"/>'
            )
            s.add(
                f'<path d="M0 -4C-6 -13 -25 -32 -25 -47A25 25 0 0 1 25 -47C25 -32 6 -13 0 -4Z" fill="{c}" stroke="{BG}" stroke-width="3"/>'
            )
            s.add(f'<circle cy="-47" r="10" fill="{PANEL}"/>')
        elif p.slug == "planbar":
            s.rect(-68, -54, 130, 113, "#111c31", "#9daecf", 12)
            s.add(f'<path d="M-68 -21H62" stroke="{c}" stroke-width="3"/>')
            for x in (-40, 34):
                s.rect(x, -64, 8, 21, c, c, 4)
            for row in range(3):
                for col in range(4):
                    fill = {
                        (0, 0): PURPLE,
                        (2, 0): c,
                        (1, 1): CYAN,
                        (3, 1): PURPLE,
                        (0, 2): c,
                    }.get((col, row), "#2b3c58")
                    s.rect(-54 + 27 * col, -9 + 20 * row, 18, 12, fill, fill, 2)
            s.add(
                f'<circle cx="48" cy="42" r="29" fill="{c}" stroke="{BG}" stroke-width="4"/><path d="M35 42l9 9 17 -19" fill="none" stroke="{BG}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            )
        else:
            raise ValueError(f"No mark for {p.slug}")

    def card(self, p: ProjectCard, compact: bool = False) -> None:
        w, h = (320, 218) if compact else (600, 234)
        s = Svg(w, h, f"{p.title} · {p.subtitle} · {p.stack}")
        self.grid(s)
        s.add(f'<path d="M24 2H{w - 24}" stroke="{p.accent}" stroke-width="3"/>')
        if compact:
            s.add('<g transform="translate(160 79) scale(.73)">')
            self.mark(s, p)
            s.add("</g>")
            s.text(160, 190, p.title, 43, INK, 700, "middle")
        else:
            s.add('<g transform="translate(488 116)">')
            self.mark(s, p)
            s.add("</g>")
            s.text(27, 43, p.category, 17, p.accent, 600, mono=True)
            s.text(25, 112, p.title, 52, INK, 700)
            s.text(28, 153, p.subtitle, 25, MUTED, 500)
            s.text(28, 201, p.stack, 19, p.accent, 500)
        self.save("project-" + p.slug + ("-mobile" if compact else ""), s)

    def journey(self) -> None:
        s = Svg(
            1200,
            224,
            "Career journey: UNOV UNODC, BIGO, Huawei, 42 Heilbronn, LEVEL3 AI Engineering and Data Science",
        )
        s.text(
            34, 43, "FROM PRODUCT DELIVERY TO APPLIED AI", 20, PURPLE, 600, mono=True
        )
        milestones = (
            ("2021–22", "UNOV / UNODC", "Multilingual policy tools"),
            ("2022–23", "BIGO LIVE", "Team of 200+"),
            ("2023", "HUAWEI", "Digital services delivery"),
            ("2025–PRESENT", "42 HEILBRONN", "Software engineering"),
            ("2026", "LEVEL3", "AI & Data Science"),
        )
        s.line(54, 107, 1119, 107, CYAN)
        for i, (year, name, caption) in enumerate(milestones):
            x = 54 + i * 228
            s.add(
                f'<circle cx="{x}" cy="107" r="6" fill="{CYAN if i % 2 == 0 else PURPLE}"/>'
            )
            s.text(x - 20, 84, year, 16, CYAN, mono=True)
            s.text(x - 20, 150, name, 20, INK, 700)
            s.text(x - 20, 181, caption, 15, MUTED)
        self.save("journey", s)

    def stack(self) -> None:
        s = Svg(
            1200,
            244,
            "Python, TypeScript, Go, C, FastAPI, PydanticAI, LangGraph, scikit-learn, OR-Tools, Vue and PostgreSQL",
        )
        self.grid(s)
        rows = (
            ("LANGUAGES", "Python    /    TypeScript    /    Go    /    C", CYAN),
            (
                "AI SYSTEMS",
                "PydanticAI    /    LangGraph    /    RAG    /    Tool calling",
                PURPLE,
            ),
            (
                "DATA SCIENCE",
                "scikit-learn    /    SHAP    /    Streamlit    /    OR-Tools",
                LIME,
            ),
            (
                "FULL STACK",
                "FastAPI    /    Node.js    /    Nuxt    /    Vue    /    PostgreSQL",
                "#ffba81",
            ),
        )
        for i, (label, names, color) in enumerate(rows):
            y = 44 + 53 * i
            if i:
                s.line(35, y - 34, 1165, y - 34, "#24304b")
            s.rect(36, y - 15, 7, 17, color, color, 3)
            s.text(67, y, label, 18, color, 600, mono=True)
            s.text(311, y, names.replace("    /    ", "  ·  "), 23, INK, 500)
        self.save("stack", s)

    def button(self, name: str, label: str, accent: str, width: int) -> None:
        s = Svg(width, 48, label)
        s.rect(1, 1, width - 2, 46, PANEL, accent, 10)
        if name == "email":
            s.add(
                f'<g fill="none" stroke="{accent}" stroke-width="2"><rect x="17" y="16" width="21" height="16" rx="3"/><path d="M18 18l9.5 7L37 18"/></g>'
            )
        elif name == "linkedin":
            s.rect(16, 14, 20, 20, accent, accent, 3)
            s.text(26, 31, "in", 17, BG, 700, "middle")
        else:
            s.add(
                f'<circle cx="27" cy="24" r="11" stroke="{accent}" stroke-width="2" fill="none"/><path d="M24 18l9 6 -9 6Z" fill="{accent}"/>'
            )
        s.text(48, 30, label, 17, accent, 600)
        self.save(name, s)

    def project_actions(self) -> None:
        """Render the shared labels once. Each README link has project-specific alt text."""
        icons = {
            "demo": (
                "Watch demo",
                CYAN,
                '<circle cx="23" cy="22" r="11"/><path d="M21 17l7 5 -7 5Z" fill="currentColor" stroke="none"/>',
            ),
            "public": (
                "Public repo",
                CYAN,
                '<rect x="14" y="11" width="17" height="22" rx="3"/><path d="M14 28h17M19 11v17M23 15h4"/>',
            ),
            "private": (
                "Private repo",
                MUTED,
                '<rect x="14" y="20" width="18" height="13" rx="3"/><path d="M18 20v-4a5 5 0 0 1 10 0v4M23 25v3"/>',
            ),
            "case": (
                "Case study",
                CYAN,
                '<path d="M15 11h11l6 6v16H15ZM25 11v7h7M19 23h9m-9 5h6"/>',
            ),
        }
        for key, (title, color, icon) in icons.items():
            s = Svg(166, 44, title)
            s.rect(1, 1, 164, 42, PANEL, "#405472", 9)
            s.add(
                f'<g stroke="{color}" color="{color}" stroke-width="2.1" fill="none" stroke-linejoin="round" stroke-linecap="round">{icon}</g>'
            )
            s.text(45, 28, title, 17, INK if key != "private" else MUTED, 600)
            self.save(f"action-{key}", s)

    def run(self) -> None:
        self.project_actions()
        for compact in (False, True):
            self.hero(compact)
            for project in PROJECTS:
                self.card(project, compact)
        self.button("email", "Email", CYAN, 109)
        self.button("linkedin", "LinkedIn", PURPLE, 137)
        self.button("goalcoach-link", "GoalCoach demo", LIME, 203)
        self.stack()
        self.journey()
        self.snapshot_panel()
        self.radar()
        self.activity()
        self.update_readme()

    def update_readme(self) -> None:
        path = ROOT / "README.md"
        text = path.read_text(encoding="utf-8")
        for name, filename in self.files.items():
            text, count = re.subn(
                rf'(src|srcset)="assets/{re.escape(name)}(?:-[0-9a-f]{{10}})?\.svg"',
                rf'\1="assets/{filename}"',
                text,
            )
            if count == 0 or (count > 1 and not name.startswith("action-")):
                raise ProfileDataError(
                    f"Unexpected reference count for {name}: {count}"
                )
        referenced = set(re.findall(r'(?:src|srcset)="assets/([^"]+\.svg)"', text))
        if referenced != set(self.files.values()):
            raise ProfileDataError("Check README asset names before regenerating")
        path.write_text(text, encoding="utf-8")
        for svg in self.assets.glob("*.svg"):
            managed = any(
                re.fullmatch(rf"{re.escape(name)}-[0-9a-f]{{10}}\.svg", svg.name)
                for name in self.files
            )
            if managed and svg.name not in referenced:
                svg.unlink()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Refresh from public GitHub APIs; no credentials required",
    )
    args = parser.parse_args()
    source = PublicGitHubSource()
    if args.refresh:
        snapshot = source.fetch()
    elif (ROOT / "data/snapshot.json").exists():
        saved = cast(
            dict[str, object], json.loads((ROOT / "data/snapshot.json").read_text())
        )
        repo_rows = cast(list[dict[str, object]], saved["repositories"])
        day_rows = cast(list[dict[str, object]], saved["days"])
        snapshot = Snapshot(
            str(saved["captured"]),
            tuple(
                Repository(
                    str(r["name"]),
                    str(r["language"]) if r["language"] else None,
                    source.integer(r["stars"]),
                )
                for r in repo_rows
            ),
            source.integer(saved["followers"]),
            source.integer(saved["contributions"]),
            tuple(
                ContributionDay(
                    date.fromisoformat(str(d["date"])), source.integer(d["level"])
                )
                for d in day_rows
            ),
        )
    else:
        user = cast(
            dict[str, object], json.loads((ROOT / "data/user.json").read_text())
        )
        repos = cast(
            list[dict[str, object]], json.loads((ROOT / "data/repos.json").read_text())
        )
        snapshot = source.parse(
            (ROOT / "data/contributions.html").read_text(),
            tuple(
                Repository(
                    str(r["name"]),
                    str(r["language"]) if r["language"] else None,
                    source.integer(r["stargazers_count"]),
                )
                for r in repos
            ),
            source.integer(user["followers"]),
        )
    ProfileRenderer(snapshot).run()
    stored = {
        "captured": snapshot.captured,
        "followers": snapshot.followers,
        "contributions": snapshot.contributions,
        "repositories": [
            {"name": r.name, "language": r.language, "stars": r.stars}
            for r in snapshot.repositories
        ],
        "days": [{"date": d.day.isoformat(), "level": d.level} for d in snapshot.days],
    }
    (ROOT / "data/snapshot.json").write_text(json.dumps(stored, indent=2) + "\n")
    evidence = {
        "captured": snapshot.captured,
        "sources": [
            "https://api.github.com/users/Psyche0920",
            "https://api.github.com/users/Psyche0920/repos",
            "https://github.com/users/Psyche0920/contributions",
        ],
        "public_repositories": len(snapshot.repositories),
        "yearly_contributions": snapshot.contributions,
        "followers": snapshot.followers,
        "radar_unit": "distinct projects per area",
        "radar": [
            {"label": f.label, "projects": list(f.projects), "count": len(f.projects)}
            for f in FOCUSES
        ],
        "earned_achievements": list(ACHIEVEMENTS),
        "achievement_source": "https://github.com/Psyche0920?tab=achievements",
    }
    (ROOT / "data/evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
    print(f"Rendered {len(tuple((ROOT / 'assets').glob('*.svg')))} profile assets")


if __name__ == "__main__":
    main()
