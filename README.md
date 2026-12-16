<div align="center">

<img src="assets/hero-8a6a5f423f.svg" width="100%" alt="Weijia Han · Applied AI and full-stack engineering · Heilbronn, Germany" />

<a href="mailto:hanweijia.ann@outlook.com"><img src="assets/email-df4af6f37b.svg" height="36" alt="Email Weijia Han" /></a>
<a href="https://www.linkedin.com/in/weijia-han-6162581b5/"><img src="assets/linkedin-aa80a7bcc5.svg" height="36" alt="LinkedIn" /></a>
<a href="https://github.com/Psyche0920/Data-Track#readme"><img src="assets/case-study-947f04cf47.svg" height="36" alt="Watch the forecasting case study" /></a>

</div>

I’m **Weijia Han**, based in Heilbronn, Germany. I build software that helps people make decisions, from how much fresh produce to order to who can cover a class. My work spans product discovery, model evaluation and full-stack development.

## Selected projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Psyche0920/Data-Track#readme"><img src="assets/project-kaufland-f5c52ae0d7.svg" width="100%" alt="Kaufland · Fresh produce demand forecasting" /></a>
<p><strong>Kaufland · LEVEL3 Data Science</strong></p>
<p>Should stores share one forecasting model? I backtested shared and store-specific models, explained predictions with SHAP and built a Streamlit dashboard to compare errors.</p>
<p><a href="https://github.com/Psyche0920/Data-Track#readme"><strong>Watch the public case study · 1:45</strong></a><br/>
<a href="#kaufland">Private implementation overview</a></p>
</td>
<td width="50%" valign="top">
<a href="#planbar"><img src="assets/project-planbar-0429a56ab9.svg" width="100%" alt="Planbar · School timetabling and substitute management" /></a>
<p><strong>Planbar · 2nd place, KI Hackathon Heilbronn</strong></p>
<p>I helped build our scheduling and substitute approval workflows. When a teacher calls in sick, Planbar finds qualified substitutes who can take the same class in the same room.</p>
<p><a href="#planbar"><strong>See how scheduling works</strong></a><br/>
<sub>Private team repository</sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Psyche0920/GoalCoach"><img src="assets/project-goalcoach-ac900fd975.svg" width="100%" alt="GoalCoach · Adaptive Chinese learning" /></a>
<p><strong>GoalCoach · Team lead &amp; developer</strong></p>
<p>I led the MVP and built the learning loop. The coach saves each learner’s progress and uses assessment results to choose what to review next.</p>
<p><a href="https://goalcoach.ai.studio/"><strong>Open demo</strong></a> · <a href="https://github.com/Psyche0920/GoalCoach">Source</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Psyche0920/PastPort"><img src="assets/project-pastport-eab2b66254.svg" width="100%" alt="PastPort · Interactive heritage stories" /></a>
<p><strong>PastPort · KÖK&amp;KOD finalist</strong></p>
<p>I led the team and built a framework for turning historical sources into interactive 3D stories. Reviewers can trace factual claims to sources and identify fictional scenes.</p>
<p><a href="https://drive.google.com/file/d/1m5JBXLTCtL9ITxiZJSNey-Ev8xvFqccy/view"><strong>Watch demo</strong></a> · <a href="https://github.com/Psyche0920/PastPort">Source</a></p>
</td>
</tr>
</table>

## Kaufland

In this five-week project, I grouped products by seasonal patterns with K-Means and HDBSCAN. I then tested forecasts for two planning decisions.

| Decision | What I built and tested |
| --- | --- |
| Plan demand across stores | Forecast product sales 2 and 7 days ahead. Compared linear regression and gradient boosting against seasonal baselines. |
| Replenish a single store | Forecast 3 days ahead for each store and product. Tested one shared model against separate models on the same future dates. |
| Review and retrain | Tracked forecast error, bias and distribution shifts. Compared retraining schedules and built a dashboard for reviewing individual forecasts. |

**Public** · [Video and methodology](https://github.com/Psyche0920/Data-Track) · [Parquet profiling utility](https://github.com/Psyche0920/Data-Track/blob/main/read_parquet.py)

**Private** · The original notebooks, trained models and dashboard remain private. Kaufland data is confidential and excluded. All charts, forecasts and metrics in the video use synthetic data.

## Planbar

A language school needs a substitute for tomorrow’s class. Who can teach it without disrupting the rest of the timetable?

| Step | What happens in the prototype |
| --- | --- |
| Create the timetable | Staff describe a course in plain English or import Excel. A Python solver uses OR-Tools CP-SAT to check qualifications, availability, room bookings and closures while balancing teaching loads. |
| Find cover | Planbar suggests qualified teachers who can take the same time and room without a booking conflict. |
| Confirm the change | A substitute accepts and an administrator approves. The server rechecks conflicts before saving the change in SQLite. Both teachers’ schedules and workloads update. |

<details>
<summary><strong>Private repositories · existing collaborators only</strong></summary>

[Kaufland model development](https://github.com/Psyche0920/Kaufland-Data-Track) · [Planbar team repository](https://github.com/SinYita/KI-Hackathon-Heilbronn)

These links require repository access. GitHub may show a 404 page to other visitors.

</details>

## More work

<details>
<summary><strong>AI tools, web apps and systems programming</strong></summary>

| Project | Engineering focus |
| --- | --- |
| [RAG against the Machine](https://github.com/Psyche0920/RAG-against-the-machine) | Code search over vLLM with AST-based chunking, BM25, local Qwen generation and retrieval evaluation |
| [Call Me Maybe](https://github.com/Psyche0920/Python_callmemaybe) | Constrained decoding and Pydantic validation for LLM function calls |
| [To-Do](https://github.com/Psyche0920/To-Do) · [Live app](https://wehan-todo.vercel.app/) | Go, Nuxt, Vue and PostgreSQL. The demo is shared and has no authentication. Use sample tasks only. |
| [Pac-Man](https://github.com/kapustazh/pacman) · [Play](https://kapustazh.itch.io/pac-man) | Team project in Python and Pygame with procedural mazes and game state management |

| Area | Projects |
| :--- | :--- |
| **Concurrency** | [Codexion](https://github.com/Psyche0920/c_codexion) — POSIX threads, mutexes, condition variables, FIFO/EDF scheduling |
| **Graphs & simulation** | [Fly.in](https://github.com/Psyche0920/Python-fly_in) — Dijkstra routing and capacity constraints · [A-Maze-ing](https://github.com/Psyche0920/python_amazing) — DFS generation and BFS solving |
| **Algorithms** | [push_swap](https://github.com/Psyche0920/push_swap) — two stacks and constrained operations |
| **C foundations** | [libft](https://github.com/Psyche0920/libft) · [ft_printf](https://github.com/Psyche0920/ft_printf) · [get_next_line](https://github.com/Psyche0920/get_next_line) |
| **Systems administration** | [Born2beroot](https://github.com/Psyche0920/born2beroot) |
| **Python foundations** | [Python Piscine](https://github.com/Psyche0920/python) |

</details>

<details>
<summary><strong>Toolkit, experience and languages</strong></summary>

<img src="assets/stack-308f634604.svg" width="100%" alt="Python, Go, FastAPI, PydanticAI, Nuxt, Vue, PostgreSQL, scikit-learn, OR-Tools, Streamlit and TypeScript" />

| Area | Experience |
| --- | --- |
| Forecasting and optimization | pandas, NumPy, scikit-learn, HDBSCAN, SHAP, MLflow, Streamlit, OR-Tools |
| AI applications | PydanticAI, LangGraph, retrieval, tool calling, structured outputs |
| Software engineering | Python, Go, C, TypeScript, Nuxt, Vue, FastAPI, Node.js, PostgreSQL, SQLite |
| Product and delivery | Problem discovery, requirements, product architecture, MVP scoping, team leadership and stakeholder coordination |

<img src="assets/journey-e69567a0cb.svg" width="100%" alt="UNOV and UNODC, BIGO LIVE, Huawei, 42 Heilbronn and LEVEL3" />

- At **42 Heilbronn**, I study software engineering and applied AI (Rank 5). I completed the **LEVEL3 AI Engineering and Data Science** tracks.
- At **Huawei Digital Power**, I translated training needs into a digital platform and delivered 30+ learning modules.
- At **BIGO LIVE**, I built and led a content safety team of 200+ people across 20+ countries.
- At **UNOV/UNODC**, I worked on multilingual policy tools, localization and content quality.

I hold an M.A. in Interpreting and a B.A. in Translation. I speak Chinese (native), English (C2), German (B2) and French (A2).

</details>

<details>
<summary><strong>GitHub activity and project coverage</strong></summary>

<img src="assets/snapshot-9b2975bf88.svg" width="100%" alt="Dated snapshot of public GitHub statistics and portfolio categories" />
<img src="assets/radar-languages-fdc37eaf5e.svg" width="100%" alt="Projects by focus area and public repositories by primary language" />
<img src="assets/activity-4f98cb2d46.svg" width="100%" alt="Daily contribution intensity from the public GitHub calendar" />

The radar counts projects. A project can appear in several areas. [Project mapping and sources](data/evidence.json)

[Quickdraw](https://github.com/Psyche0920?achievement=quickdraw&tab=achievements) · [Pair Extraordinaire](https://github.com/Psyche0920?achievement=pair-extraordinaire&tab=achievements) · [Pull Shark](https://github.com/Psyche0920?achievement=pull-shark&tab=achievements) · [YOLO](https://github.com/Psyche0920?achievement=yolo&tab=achievements)

</details>

---

[hanweijia.ann@outlook.com](mailto:hanweijia.ann@outlook.com) · [LinkedIn](https://www.linkedin.com/in/weijia-han-6162581b5/) · [Design and sources](DESIGN.md) · [Profile license](LICENSE)
