<img src="assets/cover-ec57fbbdc7.svg" width="100%" alt="Weijia Han · Applied AI and full-stack engineering · Heilbronn, Germany" />

*If I get a word right today, will I still know it next week?*

I’m **Weijia**, an AI and full-stack developer with a background in interpreting and international product delivery. I led the team behind **GoalCoach**, a Chinese tutor that uses past mistakes to plan the next lesson.

[**Watch GoalCoach ↗**](https://www.youtube.com/watch?v=Vg15X5R_-MA)　 [LinkedIn](https://www.linkedin.com/in/weijia-han-6162581b5/)　 [Email](mailto:hanweijia.ann@outlook.com)

## Selected work

<table>
<tr>
<td width="35%" valign="middle">
<a href="https://www.youtube.com/watch?v=Vg15X5R_-MA"><img src="assets/goalcoach-05d2f56928.svg" width="100%" alt="GoalCoach demo · A Chinese study card for 学, to learn" /></a>
</td>
<td width="65%" valign="top">
<h3>GoalCoach · Adaptive Chinese tutor</h3>
<p><strong>Team lead &amp; developer</strong> · LEVEL3 AI Engineering</p>
<p>I built the learning loop. When a learner repeats a mistake, the tutor switches exercises. PydanticAI agents adapt the lesson. Python rules decide when a concept counts as mastered, using review history stored in SQLite.</p>
<p><a href="https://goalcoach.ai.studio/"><strong>Website</strong></a> · <a href="https://github.com/Psyche0920/GoalCoach">Source</a> · <a href="https://github.com/Psyche0920/GoalCoach/blob/main/tests/integration/test_remediation_loop.py">Learning loop tests</a></p>
</td>
</tr>
<tr>
<td width="35%" valign="middle">
<a href="https://github.com/Psyche0920/Data-Track#readme"><img src="assets/kaufland-09db4e6998.svg" width="100%" alt="Kaufland video case study · Original citrus illustration with a decorative trend line" /></a>
</td>
<td width="65%" valign="top">
<h3>Kaufland · Fresh produce forecasting</h3>
<p><strong>Data science</strong> · Five-week LEVEL3 project</p>
<p>Should stores share one model? I backtested shared and local gradient boosting models, used SHAP to explain predictions and built a Streamlit dashboard to compare forecast errors by store.</p>
<p><a href="https://github.com/Psyche0920/Data-Track#readme"><strong>Watch case study · 1:45</strong></a> · <a href="https://github.com/Psyche0920/Data-Track#how-i-evaluated-the-models">Evaluation</a></p>
<sub>Confidential data excluded. The public demo uses synthetic data.</sub>
</td>
</tr>
<tr>
<td width="35%" valign="middle">
<a href="https://github.com/Psyche0920/PastPort#experience"><img src="assets/pastport-f9312f4eb8.svg" width="100%" alt="PastPort · An illustrated stone arch opens onto a mountain landscape" /></a>
</td>
<td width="65%" valign="top">
<h3>PastPort · Interactive heritage stories</h3>
<p><strong>Team lead &amp; framework developer</strong> · KÖK&amp;KOD finalist</p>
<p>I led the team and built a framework for turning historical sources into playable 3D stories. Players compare a source photograph with an altered copy to uncover a clue. Reviewers can trace the historical evidence behind the fiction.</p>
<p><a href="https://drive.google.com/file/d/1m5JBXLTCtL9ITxiZJSNey-Ev8xvFqccy/view"><strong>Watch demo</strong></a> · <a href="https://github.com/Psyche0920/PastPort">Source</a> · <a href="https://github.com/Psyche0920/PastPort/blob/main/packages/evidence-sdk/src/pastport_evidence/workflow/graph.py">LangGraph workflow</a></p>
</td>
</tr>
<tr>
<td width="35%" valign="middle">
<a href="PLANBAR.md"><img src="assets/planbar-9f7c3bc0eb.svg" width="100%" alt="Planbar · A confirmed class on a school timetable" /></a>
</td>
<td width="65%" valign="top">
<h3>Planbar · School scheduling</h3>
<p><strong>2nd place</strong> · KI Hackathon Heilbronn · Team prototype</p>
<p>I built scheduling and substitute approval workflows. OR-Tools CP-SAT checks teacher qualifications, rooms and availability. If a booking changes while a request is pending, the server checks again before approval to prevent double bookings.</p>
<p><a href="PLANBAR.md"><strong>Explore the workflow</strong></a> · Private team code</p>
</td>
</tr>
</table>

## Engineering notes

<details>
<summary><strong>GoalCoach</strong> · How does the tutor decide when to move on?</summary>

A learner can finish a flashcard today and forget the word tomorrow. GoalCoach records exposure immediately and tracks successful recall separately.

| What happens | How the system responds |
| --- | --- |
| The learner makes the same mistake twice | The planner schedules targeted practice and chooses an unused exercise when one is available. |
| A session ends | SQLite stores progress and error history so the next lesson can pick up where the learner stopped. |
| The learner recalls the concept over time | The progress tracker requires four successful spaced recalls, evidence on three distinct days and an average review quality of at least 80% to mark mastery. |

[Progress rules](https://github.com/Psyche0920/GoalCoach/blob/main/src/goalcoach/application/progress_reducer.py) · [Session persistence tests](https://github.com/Psyche0920/GoalCoach/blob/main/tests/integration/test_closed_loop.py)

</details>

<details>
<summary><strong>Kaufland</strong> · When does a shared model work across stores?</summary>

An aggregate error can hide individual stores where a local model performs better. I evaluated both approaches on matching dates and checked error size and direction.

| Decision | Approach |
| --- | --- |
| Group seasonal products | Implemented K-Means in NumPy and compared it with Ward clustering and HDBSCAN. |
| Plan product demand | Backtested linear regression and gradient boosting against seasonal baselines for two and seven days ahead. |
| Replenish a store | Compared a shared model with separate store–product models for three days ahead. |
| Decide when to retrain | Monitored drift with Wasserstein distance and compared retraining schedules. |

[Public methods and video](https://github.com/Psyche0920/Data-Track) · [Public Parquet profiler](https://github.com/Psyche0920/Data-Track/blob/main/read_parquet.py)

The original notebooks, training data, model outputs and dashboard remain private. All figures in the public video are synthetic.

</details>

<details>
<summary><strong>PastPort</strong> · How do historical sources become a playable scene?</summary>

The team used a scan of Şeker Han as the setting for the Eyne Bey demo. We identified the setting separately from the historical subject and marked fictional characters and plot elements. The evidence workflow records completed processing stages in SQLite so an interrupted run can be reviewed and recovered.

[Explore the scenes](https://github.com/Psyche0920/PastPort#experience) · [Browse releases](https://github.com/Psyche0920/PastPort/releases)

</details>

<details>
<summary><strong>Planbar</strong> · What happens when a teacher calls in sick?</summary>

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
| [Call Me Maybe](https://github.com/Psyche0920/Python_callmemaybe) | Selected functions from model logits, [constrained JSON generation](https://github.com/Psyche0920/Python_callmemaybe/blob/main/src/decoder.py) and validated arguments with Pydantic. |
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

<details>
<summary><strong>Toolkit, experience and languages</strong></summary>

| Area | Experience |
| --- | --- |
| Forecasting and optimization | pandas, NumPy, scikit-learn, HDBSCAN, SHAP, MLflow, Streamlit, OR-Tools |
| AI applications | PydanticAI, LangGraph, retrieval, tool calling, structured outputs |
| Software engineering | Python, Go, C, TypeScript, Nuxt, Vue, FastAPI, Node.js, PostgreSQL, SQLite |
| Product and delivery | Problem discovery, requirements, product architecture, MVP scoping, team leadership and stakeholder coordination |

- At **42 Heilbronn**, I study software engineering and applied AI (Rank 5). I completed the **LEVEL3 AI Engineering and Data Science** tracks.
- At **Huawei Digital Power**, I translated training needs into a digital platform and delivered 30+ learning modules.
- At **BIGO LIVE**, I built and led a content safety team of 200+ people across 20+ countries.
- At **UNOV/UNODC**, I worked on multilingual policy tools, localization and content quality.

I hold an M.A. in Interpreting and a B.A. in Translation. I speak Chinese (native), English (C2), German (B2) and French (A2).

</details>

<details>
<summary><strong>Private repositories · existing collaborators only</strong></summary>

[Kaufland model development](https://github.com/Psyche0920/Kaufland-Data-Track) · [Planbar team repository](https://github.com/SinYita/KI-Hackathon-Heilbronn)

These links require repository access. GitHub may show a 404 page to other visitors.

</details>

---

[hanweijia.ann@outlook.com](mailto:hanweijia.ann@outlook.com) · [LinkedIn](https://www.linkedin.com/in/weijia-han-6162581b5/) · [Profile design and activity](DESIGN.md) · [License](LICENSE)
