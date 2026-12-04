[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/oopspie/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/oopspie/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World on One Page — Friday 4 December 2026

A newspaper-style front page of 39 verified news stories from Friday 4 December 2026, drawn as a single 1024×1024 PNG.

## What's on the page

- **Masthead** — date, story count, "all times UTC".
- **The Day in UTC** — timeline strip of the day's timed events.
- **The Day in Numbers** — six verified numbers: the RBI's 50bp hike, the EU's €112bn weather bill, 3,834 flu patients a day in English hospitals, 13 killed in Kyiv, Bitcoin at ~$52k, 500 ISF troops for Gaza.
- **Top Stories** — González returns to Venezuela after 27 months in exile; the RBI's surprise 50bp rate hike; Kyiv's day of mourning for 13 civilians killed in Russian strikes.
- **More Today** — ten illustrated short stories, from Kim Jong Un's return from China to the Geneva world chess title.
- **Also on Friday 4 December** — 26 numbered briefs grouped by region.
- **Where It Happened** — a world map with numbered pins matching the story numbers, plus region counts.
- **Date Check** — real items deliberately left out because they happened earlier (Epstein-files bill, Warren Buffett's death, Nvidia chief Huang's Senate hearing) and items not yet happened at 10:00 UTC (Bolton sentence, US jobs report, Falcon 9 launch, Chess Game 9).

Every story carries its source and a CONFIRMED / REPORTED / CLAIM / FORECAST tag. All stories were verified against named sources on 4 December 2026, ~10:00 UTC. No AI-generated news. All illustrations are original drawings made in code — no photos.

## How it works

`draw_entry.py` (Python + Pillow) draws `entry.png` from scratch — deterministic, no network, no downloaded images. `main.ts` simply copies `entry.png` to the output directory, as required by the competition.

## License

MIT — see `LICENSE`.
