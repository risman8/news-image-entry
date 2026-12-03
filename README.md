[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/risman8/news-image-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/risman8/news-image-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — 3 December 2026

Entry for the make.fun bounty **"Sum up 3 December's world news in one image"**
(https://make.fun/bounty/news-image-20261203) — $100, 50 places paid, free
entry. Deadline: Friday 5 December 2026, 07:00 WIB (Saturday 5 December 2026,
00:00 UTC).

## What it is

A newspaper-style front page summing up the world news of Thursday
3 December 2026 in one 1024×1024 image — **32 verified stories across
12 regions**, with a "By the numbers" strip and three hand-drawn
programmatic scenes (Kyiv at dusk, Europa Clipper's Earth flyby, a
Botswana sunset):

- **Lead:** Russian strikes kill at least 25 across Ukraine (German embassy
  and National Opera damaged in Kyiv)
- **By the numbers:** 25 killed in Ukraine · 5,366 Nepal flood toll ·
  224 dead off Mauritania · 2.05°C November warming · 41 elephants dead
- **12 regions:** Europe · United States · East Asia · South Asia ·
  Southeast Asia · Middle East · The Gulf · Africa · Climate · Technology ·
  Space · Business — including the Kim–Xi talks, Kim Keon Hee's 5-year term
  upheld, Nepal's flood toll, the first month above 2°C, the Clipper flyby,
  the Mauritania boat disaster, the Gaza storm, the Eisenkot coalition
  moves, the Nvidia hearing, the post-quantum encryption call, Buffett
  dies at 96, and Ford ending Cologne car production in 2028
- **Also today:** Trump opens Syria to US military aid · Israel dismantles
  settler outposts after church arson · LNG carrier hit by projectile in
  Hormuz

Every story was verified against reporting from BBC News, Reuters,
Associated Press, AFP, CNN, NASA, WMO, CBS, Al Jazeera, Berkshire
Hathaway, WSJ and IBC on 3 December 2026. See `SOURCES.md` for the full
list with sources and verification notes.

## How it works

- `generate.py` renders the infographic with Python + Pillow (deterministic:
  no network, no timestamps, no randomness) and writes `entry.png`.
- `main.py` (the entry program, stdlib only) copies `entry.png` to
  `/output/entry.png` — the pattern the bounty brief explicitly allows
  ("the simplest program copies an image the repository holds").

## Run it

```sh
python3 generate.py   # regenerate entry.png (1024x1024, ~180 KB)
python3 main.py       # write /output/entry.png
```

## Verification

- Image: 1024×1024 PNG, 179,588 bytes (limit: 1 MiB, 1024×1024)
- SHA-256 of `entry.png`:
  `54645473a9c77e6b5f16bfcf61f8c52b2117bebab5142649964528b69ef70ab4`
- Deterministic: `generate.py` run twice produces byte-identical output;
  `main.py` is a plain file copy, so both runs write the same bytes
- No network access at runtime; stdlib only for `main.py`

## License

MIT — see `LICENSE`.
