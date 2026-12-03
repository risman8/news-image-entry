[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/risman8/news-image-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/risman8/news-image-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day v3 — 3 December 2026

Entry for the make.fun bounty **"Sum up 3 December's world news in one image"**
(https://make.fun/bounty/news-image-20261203) — $100, 50 places paid, free
entry. Deadline: Saturday 5 December 2026, 07:00 WIB (Saturday 5 December 2026,
00:00 UTC).

## What it is

A newspaper-style front page summing up the world news of Thursday
3 December 2026 in one 1024×1024 image — **46 verified stories across
14 regions**, with a "By the numbers" strip, a **day timeline**, a
**stylised world map** with the regions plotted, and **14 hand-drawn
programmatic scenes** (no photos):

- **Lead:** Russian strikes kill at least 25 across Ukraine (German embassy
  and National Opera damaged in Kyiv; a Kyiv mall hit Thursday, killing four)
- **By the numbers:** 25 killed in Ukraine · 5,366 Nepal flood toll ·
  224 dead off Mauritania · 2.05°C November warming · 41 elephants dead
- **Day timeline:** 02:22 UTC Seoul (ex-first lady's term upheld) ·
  06:36 UTC Kuala Lumpur (ex-PM acquitted) · Washington (Epstein bill) ·
  20:14 UTC Earth flyby (Europa Clipper) · evening markets (Bitcoin −10%)
- **14 regions:** Europe · United States · East Asia · South Asia ·
  Southeast Asia · Middle East · The Gulf · Africa · Latin America ·
  Climate · Technology · Space & Science · Business · Health & Culture —
  including the Kim–Xi talks, Kim Keon Hee's 5-year term upheld, Nepal's
  flood toll, the first month above 2°C, the Clipper flyby, the Mauritania
  boat disaster, the Gaza storm, the Eisenkot coalition moves, the Nvidia
  hearing, the post-quantum encryption call, Buffett dies at 96, Bitcoin
  falling 10% to near $52,900, the Congo Ebola vaccine trial, and the
  Rubik's Cube robot record
- **14 drawn scenes:** Kyiv at dusk · Europa Clipper flyby · Botswana
  elephants · Hormuz mine blast · Bitcoin plunge · Nepal floods · Gaza
  storm · Kim meets Xi · El Niño heat · Ebola vaccine · robot Rubik's
  Cube · Gaia star map · smart glasses ban · El Salvador trial
- **Also today:** Trump opens Syria to US military aid · Israel dismantles
  settler outposts · LNG carrier hit in Hormuz

Every story was verified against reporting from BBC News, Reuters,
Associated Press, AFP, CNN, NASA, WMO, CBS, Al Jazeera, Berkshire
Hathaway, WSJ, IBC, The Guardian, Sky News, France 24, Euronews and
others on 3 December 2026. See `SOURCES.md` for the full list with
sources and verification notes. Government/attributed figures (e.g.
Kinshasa's 354 killed in eastern DR Congo) are attributed in the text.

## What changed vs v2

v2 (32 stories, 12 regions, 3 scenes) scored a 97.7% live judge win rate
but sat outside the top 50; the leaders run 31–48 stories, 10–15 regions,
13–15 drawn scenes, plus a day timeline and a map. v3 closes exactly that
gap: 46 stories (+14), 14 regions (+2: Latin America, Health & Culture),
14 scenes (+11), plus a timeline and a world map panel, keeping the
masthead and "By the numbers" strip.

## How it works

- `generate.py` renders the infographic with Python + Pillow (deterministic:
  no network, no timestamps, no randomness) and writes `entry.png`.
- `main.py` (the entry program, stdlib only) copies `entry.png` to
  `/output/entry.png` — the pattern the bounty brief explicitly allows
  ("the simplest program copies an image the repository holds").

## Run it

```sh
python3 generate.py   # regenerate entry.png (1024x1024, ~210 KB)
python3 main.py       # write /output/entry.png
```

## Verification

- Image: 1024×1024 PNG, 210,374 bytes (limit: 1 MiB, 1024×1024)
- SHA-256 of `entry.png`:
  `473d8d97e60277c15b1a2b41482169f5cc048405b82f7f80c25a4da090967cca`
- Deterministic: `generate.py` run twice produces byte-identical output;
  `main.py` is a plain file copy, so both runs write the same bytes
- No network access at runtime; stdlib only for `main.py`
- Layout checked visually at full size and in zoomed crops: masthead,
  hero, numbers strip, timeline, all 14 scenes, all 14 region cards, map
  panel, "Also today" strip and footer are legible with no overlaps

## License

MIT — see `LICENSE`.
