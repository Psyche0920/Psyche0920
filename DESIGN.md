# Profile design and sources

The first four cards pair an engineering decision with a project a visitor can explore. Project titles, roles and links also appear as ordinary text so they remain readable on small screens and with images disabled.

## What visitors can access

| Project | Public material | Restricted material |
| --- | --- | --- |
| Kaufland | [Data-Track](https://github.com/Psyche0920/Data-Track) includes methods, a synthetic video demonstration and the Parquet profiler. | Original data, notebooks, trained models, results and dashboard |
| Planbar | This profile describes the scheduling and substitute approval workflow. | Team code and demo environment |
| GoalCoach | Source and demo entry | — |
| PastPort | Source and demo video | — |

The collaborator links in the README are visible to everyone. Opening a private repository requires existing GitHub access. The profile renderer never fetches either private repository.

The header uses mathematical curves. The forecast line, timetable and other card illustrations use hand-defined vector shapes. No customer data or internal screenshots were used to draw them.

## Reading the graphics

- [Snapshot data](data/snapshot.json) comes from public GitHub endpoints. The skyline shows the daily intensity levels GitHub reports. The date on each chart identifies the capture.
- The language chart counts each public repository with a detected primary language once, excluding this profile.
- The radar counts distinct projects in each area on a scale of zero to eight. Categories overlap. The public and private versions of Kaufland count together as one project. Planbar counts toward project coverage only.
- [Evidence](data/evidence.json) lists the mappings, source URLs and manually checked achievement names. The project list and achievements require editorial review when they change.

## Rebuild

Run either command at the repository root with Python 3.11 or newer. The renderer uses only the standard library.

```bash
# Reproduce the artwork offline from the saved snapshot
python scripts/render_profile.py

# Fetch public GitHub statistics and regenerate the artwork
python scripts/render_profile.py --refresh
```

Edit the project summaries in README.md and the card labels in `PROJECTS` in the renderer. Keep image references in double quotes. The renderer adds content hashes, updates those references and removes superseded versions of the generated graphics. Review the README, assets and data together before committing. No scheduled refresh or account token is required.

## Credits

The original SVG artwork uses CSS animation with reduced-motion support. Layout references include [DenverCoder1](https://github.com/DenverCoder1) and [Awesome GitHub Profile README](https://github.com/abhisheknaiidu/awesome-github-profile-readme).

The [MIT license](LICENSE) covers this profile’s code. Linked projects, trademarks, videos and third-party material retain their respective terms.
