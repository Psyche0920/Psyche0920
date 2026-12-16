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


@dataclass(frozen=True, slots=True)
class ProjectCard:
    slug: str
    title: str
    category: str
    subtitle: str
    stack: str
    accent: str


PROJECTS = (
    ProjectCard("kaufland", "Kaufland", "01 / LEVEL3 DATA SCIENCE", "Fresh produce forecasting", "PYTHON   /   SCIKIT-LEARN   /   SHAP", CYAN),
    ProjectCard("planbar", "Planbar", "02 / KI HACKATHON HEILBRONN", "Timetabling & teacher cover", "OR-TOOLS   /   NODE.JS   /   SQLITE", PURPLE),
    ProjectCard("goalcoach", "GoalCoach", "03 / LEVEL3 AI ENGINEERING", "Adaptive language learning", "PYDANTICAI   /   FASTAPI   /   SQLITE", LIME),
    ProjectCard("pastport", "PastPort", "04 / KÖK&KOD HACKATHON", "Interactive heritage stories", "LANGGRAPH   /   PYTHON   /   JAVASCRIPT", "#ffba81"),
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

    def hero(self) -> None:
        s = Svg(1200, 320, "Weijia Han | Applied AI and full-stack engineering | Heilbronn, Germany")
        s.add('<rect x="1" y="1" width="1198" height="318" rx="22" fill="url(#grid)"/>')
        s.add('<ellipse cx="971" cy="142" rx="328" ry="254" fill="url(#halo)"/>')
        s.text(46, 52, "WEHAN   /   PSYCHE0920", 18, CYAN, 600, mono=True)
        s.text(42, 143, "Weijia Han", 81, INK, 700)
        s.text(46, 201, "Applied AI & full-stack engineering", 33, INK, 600)
        s.text(46, 264, "HEILBRONN, DE   /   42 HEILBRONN   +   LEVEL3", 17, MUTED, mono=True)
        # A mathematical wave field. No sales or usage data are plotted here.
        for j in range(38):
            t = j / 37
            pts = []
            for k in range(141):
                u = k / 140
                x = 627 + 530*u
                h = math.sin(math.pi*u) ** 1.1
                y = 209 + 68*t - h*(90 + 75*math.sin(9*u+3*t) + 32*math.cos(17*u-3*t))
                pts.append(f"{x:.1f},{y:.1f}")
            c = CYAN if j < 19 else PURPLE
            s.add(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-opacity="{0.30+0.55*(1-t):.2f}" stroke-width="1.5"/>')
            if j in (2, 10, 23, 33):
                x,y = pts[50+j].split(",")
                s.add(f'<circle class="pulse" cx="{x}" cy="{y}" r="5" fill="{LIME}" style="animation-delay:-{j/10}s"/>')
        self.save("hero", s)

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

    def card(self, p: ProjectCard) -> None:
        s = Svg(580, 228, p.title+" | "+p.category+" | "+p.subtitle)
        s.add('<rect x="1" y="1" width="578" height="226" rx="22" fill="url(#grid)"/>')
        s.add(f'<path d="M25 1H555" stroke="{p.accent}" stroke-width="3"/>')
        s.text(25, 46, p.category, 16, p.accent, 600, mono=True)
        s.text(24, 110, p.title, 46, INK, 700)
        s.text(26, 150, p.subtitle, 21, MUTED, 500)
        s.text(26, 199, p.stack, 16, p.accent, 500, mono=True)
        if p.slug == "kaufland":
            # Diagram only. All coordinates below are decorative.
            for y in (58,92,126,160):
                s.line(380,y,553,y)
            s.add(f'<path d="M382 135L401 107L421 120L440 65L461 92L478 84L496 107L520 70L549 50" fill="none" stroke="{p.accent}" stroke-width="5" stroke-linejoin="round"/>')
            s.add(f'<path d="M461 92L478 65L496 91L520 53L549 74" fill="none" stroke="{PURPLE}" stroke-dasharray="6 5" stroke-width="4"/>')
            for x,y in [(440,65),(461,92),(549,50)]:
                s.add(f'<circle cx="{x}" cy="{y}" r="6" fill="{BG}" stroke="{p.accent}" stroke-width="3"/>')
        elif p.slug == "planbar":
            s.rect(391,42,158,124,PANEL,"#4f5876",12)
            for x in (423,516):
                s.rect(x,32,8,21,INK,INK,4)
            s.line(391,66,549,66)
            for j in range(4):
                for i in range(5):
                    color = (p.accent, CYAN, LIME)[j%3] if (i,j) in ((0,0),(2,0),(3,1),(1,2),(4,2),(2,3)) else "#293853"
                    s.rect(403+28*i,76+21*j,20,13,color,color,3)
            s.add(f'<circle cx="534" cy="153" r="25" fill="{LIME}"/><path d="M522 152l9 9 15-17" stroke="{BG}" fill="none" stroke-width="5"/>')
        elif p.slug == "goalcoach":
            for i,r in enumerate([69,48,27]):
                s.add(f'<circle cx="470" cy="106" r="{r}" fill="none" stroke="#283752" stroke-width="10"/><circle cx="470" cy="106" r="{r}" fill="none" stroke="{(LIME,CYAN,PURPLE)[i]}" stroke-width="10" stroke-linecap="round" stroke-dasharray="{r*(5-i*.87)} {r*6.29}" transform="rotate(-90 470 106)"/>')
            s.add(f'<circle class="pulse" cx="470" cy="106" r="7" fill="{INK}"/>')
        else:
            for j in range(3):
                y = 119-28*j
                s.add(f'<path d="M384 {y}l85-41 85 41-85 41Z" fill="{PANEL}" stroke="{(PURPLE,CYAN,p.accent)[j]}" stroke-width="3"/>')
            s.add(f'<path d="M417 71l38 16 32-19-20-10 33-15" stroke="{p.accent}" fill="none" stroke-width="4" stroke-dasharray="6 4"/>')
            s.add(f'<circle class="pulse" cx="500" cy="43" r="7" fill="{LIME}"/>')
        self.save("project-"+p.slug,s)

    def journey(self) -> None:
        s=Svg(1200,224,"Career journey: UNOV UNODC, BIGO, Huawei, 42 Heilbronn, LEVEL3 AI Engineering and Data Science")
        s.text(34,43,"FROM PRODUCT DELIVERY TO APPLIED AI",20,PURPLE,600,mono=True)
        milestones=(("2021–22","UNOV / UNODC","Multilingual policy tools"),("2022–23","BIGO LIVE","200+ team / 20+ countries"),("2023","HUAWEI","Digital services delivery"),("2025–NOW","42 HEILBRONN","Software engineering"),("2026","LEVEL3","AI Engineering + Data Science"))
        s.line(54,107,1119,107,CYAN)
        for i,(year,name,caption) in enumerate(milestones):
            x=54+i*228
            s.add(f'<circle cx="{x}" cy="107" r="6" fill="{CYAN if i%2==0 else PURPLE}"/>')
            s.text(x-20,84,year,12,CYAN,mono=True)
            s.text(x-20,150,name,17,INK,700)
            s.text(x-20,178,caption,12,MUTED)
        self.save("journey",s)

    def stack(self) -> None:
        s=Svg(1200,203,"Tools for modeling, optimization and application development")
        s.text(34,42,"TOOLS I USE",18,CYAN,600,mono=True)
        tools=(("Py","Python",CYAN),("Go","Go",PURPLE),("API","FastAPI",LIME),("AI","PydanticAI",CYAN),("Vue","Nuxt / Vue",PURPLE),("DB","PostgreSQL",LIME),("ML","scikit-learn",CYAN),("CP","OR-Tools",PURPLE),("UI","Streamlit",LIME),("TS","TypeScript",CYAN))
        for i,(icon,label,color) in enumerate(tools):
            x,y=34+(i%5)*231,64+(i//5)*62
            s.rect(x,y,210,48,PANEL,"#25344e",10)
            s.text(x+16,y+31,icon,18,color,700,mono=True)
            s.text(x+64,y+31,label,16,INK,600)
        self.save("stack",s)

    def button(self,name: str,label: str,accent: str,width: int) -> None:
        s=Svg(width,48,label)
        s.rect(1,1,width-2,46,PANEL,accent,10)
        s.text(width/2,30,label,15,accent,600,"middle",True)
        self.save(name,s)

    def run(self) -> None:
        self.hero()
        self.snapshot_panel()
        self.radar()
        self.activity()
        self.journey()
        self.stack()
        for project in PROJECTS: self.card(project)
        self.button("email","hanweijia.ann@outlook.com",CYAN,330)
        self.button("linkedin","LinkedIn ↗",PURPLE,165)
        self.button("case-study","Forecast demo ↗",LIME,210)
        readme_path = ROOT / "README.md"
        if readme_path.exists():
            readme = readme_path.read_text(encoding="utf-8")
            for name, filename in self.files.items():
                readme = re.sub(rf'src="assets/{re.escape(name)}(?:-[0-9a-f]{{10}})?\.svg"', f'src="assets/{filename}"', readme)
            referenced = set(re.findall(r'src="assets/([^"]+\.svg)"', readme))
            mismatched = referenced.symmetric_difference(self.files.values())
            if mismatched:
                raise ProfileDataError(f"Check README artwork references: {sorted(mismatched)}")
            readme_path.write_text(readme, encoding="utf-8")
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
