"""Render the optional profile statistics in DESIGN.md from public evidence."""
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
MUTED = "#a0b2cc"
CYAN = "#63e8ed"
PURPLE = "#ad95ff"
LIME = "#c4f17b"
FONT = "Inter,Segoe UI,Arial,sans-serif"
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
    Focus("Applied AI", ("Planbar", "GoalCoach", "PastPort", "RAG-against-the-machine", "Python_callmemaybe")),
    Focus("Data & optimization", ("Data-Track", "Planbar", "Python-fly_in")),
    Focus("Backend & state", ("Planbar", "GoalCoach", "PastPort", "To-Do")),
    Focus("Algorithms & games", ("push_swap", "python_amazing", "Python-fly_in", "pacman")),
    Focus("Systems & C", ("libft", "ft_printf", "get_next_line", "c_codexion", "born2beroot")),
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
            self.days.append(ContributionDay(date.fromisoformat(str(values["data-date"])), int(str(values["data-level"]))))


class PublicGitHubSource:
    """Fetch only unauthenticated public profile endpoints, never private repos."""

    @staticmethod
    def text(url: str) -> str:
        request = Request(url, headers={"User-Agent": "Psyche0920-Portfolio", "Accept": "application/vnd.github+json"})
        try:
            with urlopen(request, timeout=30) as response:
                payload = cast(bytes, response.read())
                return payload.decode("utf-8")
        except (HTTPError, URLError, TimeoutError, UnicodeError) as exc:
            raise ProfileDataError(f"Cannot refresh public profile source: {url}") from exc

    def fetch(self) -> Snapshot:
        user = cast(dict[str, object], json.loads(self.text("https://api.github.com/users/Psyche0920")))
        records: list[Repository] = []
        for page in range(1, 101):
            batch = cast(list[dict[str, object]], json.loads(self.text(f"https://api.github.com/users/Psyche0920/repos?per_page=100&type=owner&page={page}")))
            for item in batch:
                language = item.get("language")
                records.append(Repository(str(item["name"]), str(language) if language else None, self.integer(item["stargazers_count"])))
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
        total = re.search(r'([\d,]+)\s+contributions?\s+in the last year', calendar)
        if total is None or not parser.days:
            raise ProfileDataError("GitHub calendar format changed; preserve the previous assets")
        return Snapshot(date.today().isoformat(), repos, followers, int(total[1].replace(",", "")), tuple(parser.days))


@dataclass(slots=True)
class Svg:
    width: int
    height: int
    title: str
    parts: list[str] = field(default_factory=list)

    def add(self, markup: str) -> None:
        self.parts.append(markup)

    def text(self, x: float, y: float, label: str, size: int = 18, color: str = INK, weight: int = 400, anchor: str = "start", mono: bool = False) -> None:
        self.add(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" font-family="{MONO if mono else FONT}">{escape(label)}</text>')

    def rect(self, x: float, y: float, w: float, h: float, fill: str = PANEL, stroke: str = "#24314b", radius: int = 18) -> None:
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>')

    def line(self, x1: float, y1: float, x2: float, y2: float, color: str = "#26344e") -> None:
        self.add(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{color}" fill="none"/>')

    def render(self) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" viewBox="0 0 {self.width} {self.height}" role="img" aria-labelledby="title">
<title id="title">{escape(self.title)}</title>
<defs>
<linearGradient id="border"><stop stop-color="{CYAN}"/><stop offset=".5" stop-color="{PURPLE}"/><stop offset="1" stop-color="{LIME}"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#524389" stop-opacity=".4"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#1c2944" stroke-width=".6"/></pattern>
<style>@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}} .pulse{{animation:pulse 4s ease-in-out infinite}} @media(prefers-reduced-motion:reduce){{.pulse{{animation:none}}}}</style>
</defs>
<rect x="1" y="1" width="{self.width-2}" height="{self.height-2}" rx="22" fill="{BG}" stroke="#293650"/>
{''.join(self.parts)}</svg>'''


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

    def snapshot_panel(self) -> None:
        s = Svg(1200, 172, "GitHub snapshot: public repositories, yearly contributions, earned achievements and portfolio focus areas")
        metrics = ((str(len(self.snapshot.repositories)), "PUBLIC REPOSITORIES", CYAN), (str(self.snapshot.contributions), "CONTRIBUTIONS / YEAR", PURPLE), (f"{len(ACHIEVEMENTS):02}", "EARNED ACHIEVEMENTS", LIME), (f"{len(FOCUSES):02}", "PORTFOLIO FOCUS AREAS", CYAN))
        for i,(number,label,color) in enumerate(metrics):
            x = 36+i*294
            if i: s.line(x-18, 30, x-18, 119)
            s.text(x, 81, number, 49, color, 700)
            s.text(x, 111, label, 13, MUTED, mono=True)
        s.text(36, 149, f"GITHUB PUBLIC SNAPSHOT  /  {self.snapshot.captured}  /  Source: public GitHub activity", 13, MUTED, mono=True)
        self.save("snapshot", s)

    def radar(self) -> None:
        s = Svg(1200, 535, "Portfolio radar: number of evidenced projects per focus area; language chart: primary language of public source repositories")
        s.text(34, 47, "01 / PORTFOLIO RADAR", 20, CYAN, 600, mono=True)
        s.text(646, 47, "02 / LANGUAGE FOOTPRINT", 20, PURPLE, 600, mono=True)
        s.text(34, 78, "Project counts by area, including team projects", 16, MUTED)
        s.text(646, 78, "Primary language of public source repositories", 16, MUTED)
        s.line(607, 30, 607, 485)
        cx,cy,radius = 302,282,139
        def point(i: int, r: float) -> tuple[float,float]:
            angle = -math.pi/2+i*math.pi/3
            return cx+r*math.cos(angle),cy+r*math.sin(angle)
        for level in range(1,5):
            coords = " ".join(f"{x:.2f},{y:.2f}" for x,y in (point(i,radius*level/4) for i in range(6)))
            s.add(f'<polygon points="{coords}" fill="none" stroke="#263650"/>')
            s.text(cx+7, cy-radius*level/4+5, str(level*2), 11, MUTED)
        for i,focus in enumerate(FOCUSES):
            x,y=point(i,radius)
            s.line(cx,cy,x,y)
            lx,ly=point(i,radius+34)
            s.text(lx,ly,focus.label,15,INK,600,"middle")
            s.text(lx,ly+20,f"{len(focus.projects)} projects",13,CYAN,400,"middle")
        values=[point(i, radius*len(f.projects)/8) for i,f in enumerate(FOCUSES)]
        s.add('<polygon points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in values)+f'" fill="{CYAN}" fill-opacity=".16" stroke="{CYAN}" stroke-width="3"/>')
        for x,y in values: s.add(f'<circle class="pulse" cx="{x}" cy="{y}" r="5" fill="{LIME}"/>')
        s.text(34, 510, "Project counts 0–8  /  Categories overlap", 13, MUTED)
        languages=Counter(r.language for r in self.snapshot.repositories if r.language and r.name!="Psyche0920")
        total=sum(languages.values())
        colors=(CYAN,PURPLE,LIME,"#ffb884","#f18dbb")
        offset=0.0
        circumference=2*math.pi*101
        s.add('<circle cx="900" cy="260" r="101" stroke="#1b2840" stroke-width="27" fill="none"/>')
        for (language,count),color in zip(languages.most_common(),colors,strict=False):
            length=count/total*circumference
            s.add(f'<circle cx="900" cy="260" r="101" fill="none" stroke="{color}" stroke-width="27" stroke-dasharray="{length} {circumference-length}" stroke-dashoffset="{-offset}" transform="rotate(-90 900 260)"/>')
            offset+=length
        s.text(900,252,str(total),53,INK,700,"middle")
        s.text(900,281,"SOURCE REPOS",13,MUTED,400,"middle",True)
        for i,((language,count),color) in enumerate(zip(languages.most_common(),colors,strict=False)):
            x=708+(i%2)*230
            y=412+(i//2)*28
            s.add(f'<circle cx="{x}" cy="{y-6}" r="5" fill="{color}"/>')
            s.text(x+16,y,f"{language}  {count}/{total}",17,INK,600)
        s.text(646,486,"Each repository counts once.",13,MUTED)
        s.text(646,510,f"Source: GitHub REST API · {self.snapshot.captured}",12,MUTED)
        self.save("radar-languages",s)

    def activity(self) -> None:
        s=Svg(1200,354,"Contribution skyline using GitHub's published daily contribution intensity")
        s.text(34,47,"03 / CONTRIBUTION SKYLINE",20,CYAN,600,mono=True)
        s.text(34,78,"A year of building, one contribution at a time.",17,MUTED)
        s.text(1160,47,str(self.snapshot.contributions),33,LIME,700,"end")
        s.text(1160,77,"contributions / last year",14,MUTED,400,"end")
        first=min(x.day for x in self.snapshot.days)
        colors=("#142137","#1b606e","#208e9a","#3ac9d0",CYAN)
        for d in sorted(self.snapshot.days,key=lambda x:x.day.weekday()):
            delta=(d.day-first).days
            col,row=delta//7,delta%7
            x,y=42+col*19+row*5,137+row*17
            h=d.level*8
            s.add(f'<g><title>{d.day.isoformat()} · GitHub intensity {d.level}/4</title><path d="M{x},{y-h}l14,-4l5,5l-14,4Z" fill="{colors[d.level]}"/><path d="M{x},{y-h}l14,-4v{h+4}l-14,4Z" fill="{colors[d.level]}" fill-opacity=".64"/><path d="M{x+14},{y-h-4}l5,5v{h+4}l-5,-5Z" fill="{colors[d.level]}" fill-opacity=".35"/></g>')
        s.text(34,303,f"{first.strftime('%b %Y').upper()} → {max(d.day for d in self.snapshot.days).strftime('%b %Y').upper()}",14,MUTED,mono=True)
        s.text(34,330,f"Public calendar snapshot · {self.snapshot.captured} · Heights reflect GitHub intensity levels, not commit counts",12,MUTED)
        for i,c in enumerate(colors): s.rect(1006+i*25,294,18,18,c,c,3)
        self.save("activity",s)

    def run(self) -> None:
        self.snapshot_panel()
        self.radar()
        self.activity()
        notes_path = ROOT / "DESIGN.md"
        if notes_path.exists():
            notes = notes_path.read_text(encoding="utf-8")
            for name, filename in self.files.items():
                notes = re.sub(rf'src="assets/{re.escape(name)}(?:-[0-9a-f]{{10}})?\.svg"', f'src="assets/{filename}"', notes)
            referenced = set(re.findall(r'src="assets/([^"]+\.svg)"', notes))
            mismatched = referenced.symmetric_difference(self.files.values())
            if mismatched:
                raise ProfileDataError(f"Check design note artwork references: {sorted(mismatched)}")
            notes_path.write_text(notes, encoding="utf-8")
        for path in self.assets.glob("*.svg"):
            managed = any(re.fullmatch(rf"{re.escape(name)}(?:-[0-9a-f]{{10}})?\.svg", path.name) for name in self.files)
            if managed and path.name not in self.files.values():
                path.unlink()


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh",action="store_true",help="Refresh from public GitHub APIs; no credentials required")
    args=parser.parse_args()
    source=PublicGitHubSource()
    if args.refresh:
        snapshot=source.fetch()
    elif (ROOT/"data/snapshot.json").exists():
        saved=cast(dict[str,object],json.loads((ROOT/"data/snapshot.json").read_text()))
        repo_rows=cast(list[dict[str,object]],saved["repositories"])
        day_rows=cast(list[dict[str,object]],saved["days"])
        snapshot=Snapshot(str(saved["captured"]),tuple(Repository(str(r["name"]),str(r["language"]) if r["language"] else None,source.integer(r["stars"])) for r in repo_rows),source.integer(saved["followers"]),source.integer(saved["contributions"]),tuple(ContributionDay(date.fromisoformat(str(d["date"])),source.integer(d["level"])) for d in day_rows))
    else:
        user=cast(dict[str,object],json.loads((ROOT/"data/user.json").read_text()))
        repos=cast(list[dict[str,object]],json.loads((ROOT/"data/repos.json").read_text()))
        snapshot=source.parse((ROOT/"data/contributions.html").read_text(),tuple(Repository(str(r["name"]),str(r["language"]) if r["language"] else None,source.integer(r["stargazers_count"])) for r in repos),source.integer(user["followers"]))
    ProfileRenderer(snapshot).run()
    stored={"captured":snapshot.captured,"followers":snapshot.followers,"contributions":snapshot.contributions,"repositories":[{"name":r.name,"language":r.language,"stars":r.stars} for r in snapshot.repositories],"days":[{"date":d.day.isoformat(),"level":d.level} for d in snapshot.days]}
    (ROOT/"data/snapshot.json").write_text(json.dumps(stored,indent=2)+"\n")
    evidence={"captured":snapshot.captured,"sources":["https://api.github.com/users/Psyche0920","https://api.github.com/users/Psyche0920/repos","https://github.com/users/Psyche0920/contributions"],"public_repositories":len(snapshot.repositories),"yearly_contributions":snapshot.contributions,"followers":snapshot.followers,"radar_unit":"distinct projects per area","radar":[{"label":f.label,"projects":list(f.projects),"count":len(f.projects)} for f in FOCUSES],"earned_achievements":list(ACHIEVEMENTS),"achievement_source":"https://github.com/Psyche0920?tab=achievements"}
    (ROOT/"data/evidence.json").write_text(json.dumps(evidence,indent=2)+"\n")
    print(f"Rendered {len(tuple((ROOT/'assets').glob('*.svg')))} profile assets")


if __name__ == "__main__":
    main()
