# Profile design and sources

The portfolio opens with GoalCoach, then covers forecasting, heritage storytelling and school scheduling. Project titles, roles and links also appear as ordinary text so they remain readable on small screens and with images disabled.

## What visitors can access

| Project | Public material | Restricted material |
| --- | --- | --- |
| Kaufland | [Data-Track](https://github.com/Psyche0920/Data-Track) includes methods, a synthetic video demonstration and the Parquet profiler. | Original data, notebooks, trained models, results and dashboard |
| Planbar | [A fictional case study](PLANBAR.md) illustrates the scheduling and substitute approval workflow. | Team code and demo environment |
| GoalCoach | Source and demo entry | — |
| PastPort | Source and demo video | — |

The collaborator links in the README are visible to everyone. Opening a private repository requires existing GitHub access. The profile renderer never fetches either private repository.

The landscape and project illustrations are original vector drawings. The orange and timetable illustrations are decorative. No customer data or internal screenshots were used to draw them.

## GitHub activity

<img src="assets/snapshot-9b2975bf88.svg" width="100%" alt="Dated snapshot of public GitHub statistics and portfolio categories" />
<img src="assets/radar-languages-fdc37eaf5e.svg" width="100%" alt="Projects by focus area and public repositories by primary language" />
<img src="assets/activity-4f98cb2d46.svg" width="100%" alt="Daily contribution intensity from the public GitHub calendar" />

[Quickdraw](https://github.com/Psyche0920?achievement=quickdraw&tab=achievements) · [Pair Extraordinaire](https://github.com/Psyche0920?achievement=pair-extraordinaire&tab=achievements) · [Pull Shark](https://github.com/Psyche0920?achievement=pull-shark&tab=achievements) · [YOLO](https://github.com/Psyche0920?achievement=yolo&tab=achievements)

## Reading the graphics

- [Snapshot data](data/snapshot.json) comes from public GitHub endpoints. The skyline shows the daily intensity levels GitHub reports. The date on each chart identifies the capture.
- The language chart counts each public repository with a detected primary language once, excluding this profile.
- The radar counts distinct projects in each area on a scale of zero to eight. Categories overlap. The public and private versions of Kaufland count together as one project. Planbar counts toward project coverage only.
- [Evidence](data/evidence.json) lists the mappings, source URLs and manually checked achievement names. The project list and achievements require editorial review when they change.

## Rebuild

Run the relevant command at the repository root with Python 3.11 or newer. Both scripts use only the standard library.

```bash
# Redraw the five portfolio illustrations offline
python scripts/illustrate.py

# Reproduce the three activity graphics from the saved snapshot
python scripts/render_profile.py

# Fetch public GitHub statistics and regenerate the artwork
python scripts/render_profile.py --refresh
```

Edit the project summaries in README.md. The two scripts manage separate image sets in README.md and DESIGN.md. Keep image references in double quotes. The renderer adds content hashes, updates those references and removes superseded versions of the generated graphics. Review the README, assets and data together before committing. No scheduled refresh or account token is required.

## Credits

The profile illustrations are static. Only the optional activity graphics use CSS animation with reduced-motion support. Layout references include [DenverCoder1](https://github.com/DenverCoder1) and [Awesome GitHub Profile README](https://github.com/abhisheknaiidu/awesome-github-profile-readme).

The [MIT license](LICENSE) covers this profile’s code. Linked projects, trademarks, videos and third-party material retain their respective terms.
