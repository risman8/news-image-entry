[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/risman8/news-image-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/risman8/news-image-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World Today — 3 December 2026

Entry for the make.fun bounty **"Sum up 3 December's world news in one image"**
(https://make.fun/bounty/news-image-20261203) — $100, 50 places paid, free
entry. Deadline: Friday 5 December 2026, 07:00 WIB (Saturday 5 December 2026,
00:00 UTC).

## What it is

A newspaper-style front page summing up the world news of Thursday
3 December 2026 in one 1024×1024 image:

- **Lead:** Russian strikes kill at least 25 across Ukraine (German embassy
  and National Opera damaged in Kyiv)
- **Nine stories:** Buffett dies at 96 · Senate passes Epstein bill · Kim
  and Xi pledge closer ties · Nepal flood toll nearly doubles to 5,366 ·
  Strongest El Niño on record to last into 2027 · Deadly unrest in Papua ·
  Nvidia chief grilled in Congress · Big Tech's urgent encryption call ·
  41 elephants found dead in Botswana
- **Also today:** US Supreme Court weighs AR-15 bans · Norway ousts Nobel
  Peace Prize chair · Trump opens Syria to US military aid

Every story was verified against reporting from BBC News, Reuters,
Associated Press, CNN, CBS, Berkshire Hathaway and the WMO on 3 December
2026. See `SOURCES.md` for the full list with sources and verification notes.

## How it works

- `generate.py` renders the infographic with Python + Pillow (deterministic:
  no network, no timestamps, no randomness) and writes `entry.png`.
- `main.py` (the entry program, stdlib only) copies `entry.png` to
  `/output/entry.png` — the pattern the bounty brief explicitly allows
  ("the simplest program copies an image the repository holds").

## Run it

```sh
python3 generate.py   # regenerate entry.png (1024x1024, ~136 KB)
python3 main.py       # write /output/entry.png
```

## Verification

- Image: 1024×1024 PNG, ~136 KB (limit: 1 MiB, 1024×1024)
- Deterministic: `generate.py` run twice produces byte-identical output;
  `main.py` is a plain file copy, so both runs write the same bytes
- No network access at runtime; stdlib only for `main.py`

## License

MIT — see `LICENSE`.
