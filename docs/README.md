# Profile README — design notes

How this profile is built, why it looks the way it does, and how to maintain it.

- [Projects](projects.md) — selected work, stacks and links
- [Architecture](architecture.md) — how I structure full-stack apps
- [Profile README](../README.md) — the thing itself

## Critique of the previous version

The first merged draft (variants A+B+C) had the right ingredients but read like a demo:

1. **Demo clutter everywhere.** Repeated "demo / do not merge" notices in the README and docs made it look unfinished.
2. **Static hero, tiny on mobile.** The banner text shrank to illegibility on phones and nothing moved.
3. **Tables for everything.** Project and skill tables overflowed on small screens and flattened the work into rows.
4. **Generic proof.** Third-party stat badges that can break, rate-limit, or disappear — and say nothing specific.
5. **Arabic as an afterthought.** A token line instead of a real bilingual section for half the audience.
6. **No interactivity.** A wall of text with no reason to click, expand, or explore.

## What changed in the 2027 pass

- **Animated SMIL hero** (`assets/hero-light.svg` / `hero-dark.svg`) — typewriter line with blinking cursor, drawing underline, floating stack chips, a self-typing `ship.ts` panel, rotating `</>` orbit and a BUILD · SHIP · MEASURE ticker. Pure SVG, no JavaScript, works inside GitHub's image sandbox.
- **Project screenshot cards** (`assets/projects/*.svg`) — hand-built browser-window SVGs per project, each with its own mini-UI (court grid, course progress, product shelf, exam timer). `width="400"` makes them sit two-per-row on desktop and stack full-width on mobile.
- **Self-owned stats** — `scripts/generate_stats.py` queries the GitHub GraphQL API and renders `assets/stats-light.svg` / `stats-dark.svg`; `.github/workflows/stats.yml` refreshes them daily and commits back. No badge service in the render path.
- **Contribution snake** — `.github/workflows/snake.yml` (Platane/snk) generates light + dark snakes daily and publishes them to the orphan `output` branch.
- **Interactive details** — `whoami` terminal, architecture decisions, toolbox, more projects, 2027 roadmap checklist and FAQ all live behind `<details>` so the page scans in seconds but rewards clicking.
- **Real bilingual polish** — full Arabic section with `dir="rtl"`, its own roadmap and contact block, plus an EN · عربي chip in the hero.
- **Zero demo notices, zero tables** in the README.

## Maintenance

| Piece | Source | Refresh |
| --- | --- | --- |
| Hero | `assets/hero-*.svg` | edit by hand |
| Project cards | `assets/projects/*.svg` | edit by hand |
| Stats | `scripts/generate_stats.py` | daily via `stats.yml` |
| Snake | `output` branch | daily via `snake.yml` |

Stats count **public** contributions and repositories only — that's what the workflow token can see, and the README says so.

## Preview checklist

- [x] Light theme — hero, cards, stats and snake render
- [x] Dark theme — `prefers-color-scheme` sources swap every asset
- [x] Mobile width — cards stack, hero text stays readable, no table overflow
- [x] Both workflows green on first run
