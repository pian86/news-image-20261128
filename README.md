# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/pian86/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/pian86/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A newspaper-front-page infographic summing up Saturday, 28 November 2026 in one image. Entry for the [make.fun](https://make.fun/bounty/news-image-20261128) bounty "Sum up 28 November's world news in one image" ($100 pool, 50 places paid).

## What it is

A newspaper-front-page infographic summing up Saturday, 28 November 2026:

1. **Afghanistan** — Blast beside a school in Kunar kills 10, wounds 110
2. **Taiwan** — Local elections as China sends 33 warplanes around the island
3. **Spain** — Snap election looms with the right ahead in the polls
4. **Ukraine** — Record drone night; Kyiv proposes a Black Sea ceasefire
5. **Australia** — Victoria landslide ends 12 years of Labor rule
6. **Myanmar** — Airstrike on a wedding kills about 20

Plus a markets strip (S&P 500 +1.6%, Shanghai +3.7%, Brent $91, Black Friday sales $13.1B). Sources: AP, Reuters.

## Run it

`main.py` (Python 3.13, standard library only) writes the pre-rendered image to `/output/entry.png`. It uses no network access and is fully deterministic — every run writes the identical bytes.

```sh
python3 main.py
# writes /output/entry.png — 1024×1024 PNG, 115,139 bytes
```

The image itself is drawn procedurally by `compose.py` (Pillow) and embedded in `main.py` as base64; `entry.png` is the same image for reference.

## License

MIT — see `LICENSE`.
