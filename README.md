<div align="center">

<picture><source media="(max-width: 700px)" srcset="assets/hero-mobile-c90b8983be.svg"><img src="assets/hero-0e50e766ed.svg" width="100%" alt="Weijia Han · Applied AI and full-stack engineering · Heilbronn, Germany" /></picture>

<p>
<a href="mailto:hanweijia.ann@outlook.com"><img src="assets/email-77b78dd14b.svg" height="28" alt="Email Weijia Han" /></a>
<a href="https://www.linkedin.com/in/weijia-han-6162581b5/"><img src="assets/linkedin-9a3fbe660e.svg" height="28" alt="LinkedIn" /></a>
<a href="https://www.youtube.com/watch?v=Vg15X5R_-MA"><img src="assets/goalcoach-link-dd623a77eb.svg" height="28" alt="Watch the GoalCoach demo on YouTube" /></a>
</p>

**[Projects](#selected-projects) · [Notes](#engineering-notes) · [Toolkit](#toolkit) · [About](#about) · [Activity](#activity)**

</div>

I’m **Weijia Han**. I build AI tutors, forecasting models and scheduling software. My background spans product delivery at Huawei, team leadership at BIGO and multilingual projects at UNOV/UNODC.

## Selected projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://goalcoach.ai.studio/"><picture><source media="(max-width: 700px)" srcset="assets/project-goalcoach-mobile-144efb1df2.svg"><img src="assets/project-goalcoach-cb96ffd4af.svg" width="100%" alt="GoalCoach · Adaptive Chinese tutor · PydanticAI, FastAPI and SQLite" /></picture></a>
<p>I led the team and built the learning loop that turns a learner’s past mistakes into targeted exercises and spaced review.</p>
<p>
<a href="https://www.youtube.com/watch?v=Vg15X5R_-MA"><img src="assets/action-demo-c0e0e131d8.svg" height="30" alt="Watch the GoalCoach demo on YouTube" /></a>
<a href="https://github.com/Psyche0920/GoalCoach"><img src="assets/action-public-0393a837b6.svg" height="30" alt="GoalCoach public repository" /></a>
</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Psyche0920/Data-Track#readme"><picture><source media="(max-width: 700px)" srcset="assets/project-kaufland-mobile-a227009b7a.svg"><img src="assets/project-kaufland-075e4c6612.svg" width="100%" alt="Kaufland · Retail demand forecasting · scikit-learn, SHAP and Streamlit" /></picture></a>
<p>I backtested shared and store-specific models for fresh produce, then built a dashboard to compare forecast errors by store.</p>
<p>
<a href="https://github.com/Psyche0920/Data-Track"><img src="assets/action-public-0393a837b6.svg" height="30" alt="Kaufland public repository with synthetic video demo" /></a>
<a href="https://github.com/Psyche0920/Kaufland-Data-Track"><img src="assets/action-private-7cd2398e2c.svg" height="30" alt="Kaufland private repository for collaborators" /></a>
</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Psyche0920/PastPort#experience"><picture><source media="(max-width: 700px)" srcset="assets/project-pastport-mobile-f9c5dac8da.svg"><img src="assets/project-pastport-bf469d8773.svg" width="100%" alt="PastPort · Interactive 3D heritage · LangGraph, Python and JavaScript" /></picture></a>
<p>Players explore historic sites in 3D and follow clues in archival photos. I led the team and built the storytelling framework.</p>
<p>
<a href="https://drive.google.com/file/d/1m5JBXLTCtL9ITxiZJSNey-Ev8xvFqccy/view"><img src="assets/action-demo-c0e0e131d8.svg" height="30" alt="Watch the PastPort demo on Google Drive" /></a>
<a href="https://github.com/Psyche0920/PastPort"><img src="assets/action-public-0393a837b6.svg" height="30" alt="PastPort public repository" /></a>
</p>
</td>
<td width="50%" valign="top">
<a href="PLANBAR.md"><picture><source media="(max-width: 700px)" srcset="assets/project-planbar-mobile-bbe3cfa871.svg"><img src="assets/project-planbar-41f52e0f64.svg" width="100%" alt="Planbar · School timetabling · OR-Tools, Node.js and SQLite" /></picture></a>
<p>When a teacher calls in sick, the scheduler I built finds qualified substitutes and checks for conflicts again at approval.</p>
<p>
<a href="PLANBAR.md"><img src="assets/action-case-320e5513db.svg" height="30" alt="Read the public Planbar case study" /></a>
<a href="https://github.com/SinYita/KI-Hackathon-Heilbronn"><img src="assets/action-private-7cd2398e2c.svg" height="30" alt="Planbar private team repository for collaborators" /></a>
</p>
</td>
</tr>
</table>

<sub>The public Kaufland demo uses synthetic data. Only collaborators can open the private repositories.</sub>

## Engineering notes

<details>
<summary><strong>GoalCoach</strong> · How does the tutor decide when to move on?</summary>

For GoalCoach, our LEVEL3 AI Engineering project, we tracked exposure and recall separately. A learner can finish a flashcard today and forget the word tomorrow. PydanticAI agents adapt the lesson. Python rules determine when the learner has mastered a concept.

| What happens | How the system responds |
| --- | --- |
| The learner makes the same mistake twice | The planner selects a new exercise for the same concept when one is available. |
| A session ends | SQLite stores progress and error history so the next lesson can pick up where the learner stopped. |
| The learner recalls the concept over time | The progress tracker requires four successful spaced recalls, evidence on three distinct days and an average review quality of at least 80% to mark mastery. |

[Website](https://goalcoach.ai.studio/) · [Learning loop tests](https://github.com/Psyche0920/GoalCoach/blob/main/tests/integration/test_remediation_loop.py) · [Progress rules](https://github.com/Psyche0920/GoalCoach/blob/main/src/goalcoach/application/progress_reducer.py) · [Session persistence tests](https://github.com/Psyche0920/GoalCoach/blob/main/tests/integration/test_closed_loop.py)

</details>

<details>
<summary><strong>Kaufland</strong> · When does a shared model work across stores?</summary>

For the five-week LEVEL3 Data Science project, I tested both approaches on the same dates. I tracked forecast error and bias by store, used SHAP to explain individual predictions and built a Streamlit dashboard for review.

| Decision | Approach |
| --- | --- |
| Group seasonal products | Implemented K-Means in NumPy and compared it with Ward clustering and HDBSCAN. |
| Plan product demand | Backtested linear regression and gradient boosting against seasonal baselines for two and seven days ahead. |
| Replenish a store | Compared a shared model with separate store–product models for three days ahead. |
| Decide when to retrain | Monitored drift with Wasserstein distance and compared retraining schedules. |

[Forecasting strategy](https://github.com/Psyche0920/Data-Track#forecasting-strategy) · [Model evaluation](https://github.com/Psyche0920/Data-Track#how-i-evaluated-the-models) · [Parquet profiler](https://github.com/Psyche0920/Data-Track/blob/main/read_parquet.py)

**Kaufland data is confidential and excluded.** The original notebooks, trained models, forecasts and dashboard remain private. The public video uses only synthetic data.

</details>

<details>
<summary><strong>PastPort</strong> · How do historical sources become a playable scene?</summary>

In our KÖK&KOD finalist demo, players compare a source photograph with an altered copy to find a clue. We identified the historical subject (Eyne Bey), the separate 3D setting (a scan of Şeker Han) and the fictional characters.

The LangGraph workflow records each completed stage in SQLite. Reviewers can trace evidence and recover interrupted runs.

[LangGraph workflow](https://github.com/Psyche0920/PastPort/blob/main/packages/evidence-sdk/src/pastport_evidence/workflow/graph.py) · [Explore the scenes](https://github.com/Psyche0920/PastPort#experience) · [Browse releases](https://github.com/Psyche0920/PastPort/releases)

</details>

<details>
<summary><strong>Planbar</strong> · What happens when a teacher calls in sick?</summary>

Our team placed second at KI Hackathon Heilbronn with this prototype for language schools.

| Stage | Responsibility |
| --- | --- |
| Course request | Staff describe a class or import an Excel workbook. The assistant extracts course details. A local parser supports the demo. |
| Scheduling | The Python solver checks availability, qualifications and closures while balancing teaching loads. |
| Cover | Planbar keeps the room and time fixed and suggests eligible substitutes. |
| Approval | A substitute accepts. An administrator approves. The server rechecks bookings before saving the change in SQLite and updating both teachers’ workloads. |

[Walk through a last-minute booking conflict](PLANBAR.md) to see why substitute availability must be checked twice.

</details>

## More projects

| Project | Engineering focus |
| --- | --- |
| [RAG against the Machine](https://github.com/Psyche0920/RAG-against-the-machine) | Split Python by syntax and documentation by paragraph, then ranked matches with BM25. [Recall@5](https://github.com/Psyche0920/RAG-against-the-machine#performance-analysis) reached **86.0% for documentation** and **59.6% for code** on the project benchmark. |
| [Call Me Maybe](https://github.com/Psyche0920/Python_callmemaybe) | Used model logits to select functions, [constrained decoding](https://github.com/Psyche0920/Python_callmemaybe/blob/main/src/decoder.py) to produce JSON and Pydantic to validate arguments. |
| [To-Do](https://github.com/Psyche0920/To-Do) | Connected a Nuxt interface to a Go API and PostgreSQL. [Request tests](https://github.com/Psyche0920/To-Do/blob/main/backend/cmd/api/main_test.go) cover invalid input. The [live demo](https://wehan-todo.vercel.app/) is shared, so use sample tasks only. |
| [Pac-Man](https://github.com/kapustazh/pacman) | Team-built game with procedural mazes, collision handling and persistent high scores in Pygame. [Play](https://kapustazh.itch.io/pac-man) |

<details>
<summary><strong>Systems programming and algorithms at 42</strong></summary>

| Area | Projects |
| :--- | :--- |
| **Concurrency** | [Codexion](https://github.com/Psyche0920/c_codexion) — POSIX threads, mutexes, condition variables, FIFO/EDF scheduling |
| **Graphs & simulation** | [Fly.in](https://github.com/Psyche0920/Python-fly_in) — Dijkstra routing and capacity constraints · [A-Maze-ing](https://github.com/Psyche0920/python_amazing) — DFS generation and BFS solving |
| **Algorithms** | [push_swap](https://github.com/Psyche0920/push_swap) — two stacks and constrained operations |
| **C foundations** | [libft](https://github.com/Psyche0920/libft) · [ft_printf](https://github.com/Psyche0920/ft_printf) · [get_next_line](https://github.com/Psyche0920/get_next_line) |
| **Systems administration** | [Born2beroot](https://github.com/Psyche0920/born2beroot) |
| **Python foundations** | [Python Piscine](https://github.com/Psyche0920/python) |

</details>

## Toolkit

<img src="assets/stack-5d282c5b33.svg" width="100%" alt="Languages, AI systems, forecasting tools and full-stack development" />

<details>
<summary><strong>Full toolkit and product experience</strong></summary>

| Area | Experience |
| --- | --- |
| Forecasting and optimization | pandas, NumPy, scikit-learn, HDBSCAN, SHAP, MLflow, Streamlit, OR-Tools |
| AI applications | PydanticAI, LangGraph, retrieval, tool calling, structured outputs |
| Software engineering | Python, Go, C, TypeScript, Nuxt, Vue, FastAPI, Node.js, PostgreSQL, SQLite |
| Product and delivery | Problem discovery, requirements, product architecture, MVP scoping, team leadership and stakeholder coordination |

</details>

## About

<img src="assets/journey-1d6482d2ee.svg" width="100%" alt="From UNOV/UNODC, BIGO LIVE and Huawei to 42 Heilbronn and LEVEL3" />

<details>
<summary><strong>Experience, education and languages</strong></summary>

- At **42 Heilbronn**, I study software engineering and applied AI (Rank 5). I completed the **LEVEL3 AI Engineering and Data Science** tracks.
- At **Huawei Digital Power**, I translated training needs into a digital platform and delivered 30+ learning modules.
- At **BIGO LIVE**, I built and led a content safety team of 200+ people across 20+ countries.
- At **UNOV/UNODC**, I worked on multilingual policy tools, localization and content quality.

I hold an M.A. in Interpreting and a B.A. in Translation. I speak Chinese (native), English (C2), German (B2) and French (A2).

</details>

## Activity

<img src="assets/activity-64ecf56d0c.svg" width="100%" alt="Daily contribution intensity from the public GitHub calendar" />

<details>
<summary><strong>GitHub snapshot, project coverage and achievements</strong></summary>

<img src="assets/snapshot-69bc195bcc.svg" width="100%" alt="Dated snapshot of public GitHub statistics and portfolio categories" />

<img src="assets/radar-languages-7f5a50cfb8.svg" width="100%" alt="Projects by focus area and public repositories by primary language" />

[Quickdraw](https://github.com/Psyche0920?achievement=quickdraw&tab=achievements) · [Pair Extraordinaire](https://github.com/Psyche0920?achievement=pair-extraordinaire&tab=achievements) · [Pull Shark](https://github.com/Psyche0920?achievement=pull-shark&tab=achievements) · [YOLO](https://github.com/Psyche0920?achievement=yolo&tab=achievements)

The charts use a dated public snapshot. The radar counts projects in each area. [Project mapping and sources](data/evidence.json)

</details>

---

[hanweijia.ann@outlook.com](mailto:hanweijia.ann@outlook.com) · [LinkedIn](https://www.linkedin.com/in/weijia-han-6162581b5/) · [Design notes](DESIGN.md) · [License](LICENSE)
