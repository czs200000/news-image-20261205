# The World in One Picture — 5 December 2026

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/czs200000/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/czs200000/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for [news-image-20261205](https://make.fun/bounty/news-image-20261205)
— sum up Saturday 5 December 2026's world news in one image.

The image is a newspaper front page drawn programmatically with Pillow
(`draw.py`): the masthead names the day, and six stories from that day's
news are shown across regions and fields — the US F-16 down near the Strait
of Hormuz, John Bolton jailed for six months, the Papua riots, Bitcoin
falling below $50,000, the Abu Dhabi Ukraine talks ending without a
breakthrough, and India's rate hike to 6% — plus an "Also today" brief.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`) and checks the
copy against the gate's size limits.

## Files

- `entry.png` — the image, 1024×1024 PNG
- `draw.py` — the Pillow script that draws it
- `main.ts` — the entrypoint

## License

MIT — see [LICENSE](LICENSE).
