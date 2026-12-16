# Profile design and sources

The portfolio opens with GoalCoach, then covers forecasting, heritage storytelling and school scheduling. The project graphics have compact versions. Text descriptions, alternative text and expandable engineering notes keep the projects readable with images disabled.

## What visitors can access

| Project | Public material | Restricted material |
| --- | --- | --- |
| GoalCoach | Source and demo entry | — |
| Kaufland | [Data-Track](https://github.com/Psyche0920/Data-Track) includes methods, a synthetic video demonstration and the Parquet profiler. | Original data, notebooks, trained models, results and dashboard |
| PastPort | Source and demo video | — |
| Planbar | [A fictional case study](PLANBAR.md) illustrates the scheduling and substitute approval workflow. | Team code and demo environment |

Each project card links directly to the relevant repositories. The lock icon marks a private repository. These links are visible to everyone. Opening a private repository requires existing GitHub access. The profile renderer never fetches either private repository.

## Visual design

The profile uses a dark grid, an animated network and a two-column project gallery. The header and four project cards each have a compact version for screens up to 700 CSS pixels wide. All assets live in this repository. The orbit and pulse animations respect reduced-motion settings.

The forecast mark is a decorative vector drawing. Its coordinates are independent of any dataset. There are no customer records, internal screenshots or private project artifacts in the artwork.

## Reading the graphics

- [Snapshot data](data/snapshot.json) comes from public GitHub endpoints. The skyline shows the daily intensity levels GitHub reports. The date on each chart identifies the capture.
- The language chart counts each public repository with a detected primary language once, excluding this profile.
- The radar counts distinct projects in each area on a scale of zero to eight. Categories overlap. The public and private versions of Kaufland count together as one project. Planbar counts toward project coverage only.
- [Evidence](data/evidence.json) lists the mappings, source URLs and manually checked achievement names. The project list and achievements require editorial review when they change.

## Rebuild

Run the renderer from the repository root with Python 3.11 or newer. It uses only the standard library.

```bash
# Reproduce the header, buttons, project cards, toolkit, timeline and charts offline
python scripts/render_profile.py

# Fetch fresh public GitHub statistics and regenerate the profile
python scripts/render_profile.py --refresh
```

Edit project summaries and links in README.md and card labels in `PROJECTS` in the renderer. Keep image references in double quotes. The renderer uses content hashes for the filenames, updates `src` and `srcset`, and removes superseded versions of its own assets. Check both desktop and compact layouts before committing. No scheduled refresh or account token is required.

## Credits

The original profile artwork inspired this redesign. Layout references include [DenverCoder1](https://github.com/DenverCoder1), [Awesome GitHub Profile README](https://github.com/abhisheknaiidu/awesome-github-profile-readme) and [GitHub’s portfolio guide](https://docs.github.com/en/account-and-profile/tutorials/using-your-github-profile-to-enhance-your-resume).

The [MIT license](LICENSE) covers this profile’s code. Linked projects, trademarks, videos and third-party material retain their respective terms.
