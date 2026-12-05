# NOTES — news-image-20261204 (acct014)

## Entry

- 1024×1024 newspaper front page, `entry.png`, sha256
  `e6a18be43e1f0a98c204ccc16e9c52f80ac1b0836892f03426f6cba615020a11`
  (979,705 bytes).
- 42 stories, all hard news (war, trade, disaster, politics) and all
  first published Friday 4 December 2026.
- Layout: navy masthead, numbers strip, UTC timeline, 15 illustrated
  heroes (3 large + 12 small), 27 in-brief stories, numbered world map
  with real Natural Earth coastlines, DATE CHECK bar, sources footer.
- Illustrations are drawn (no faces, victims, blood, or real logos).
  Bitcoin hero uses a candlestick downtrend chart ($53k → $42k) and a
  drawn ₿ coin.

## Sources

- 26 stories from the user's own 4 December hard-news file (Part A).
- 16 stories from fresh same-day research (Reuters, AP, BBC, Yonhap,
  RNZ and others).
- Excluded: the Sarov blast (3 December evening) and reference-only
  items that could not be verified in either source.

## Build

- `main.py` written fresh for this entry (stdlib only): copies
  `entry.png` to `MAKEFUN_OUTPUT_DIR` (fallback: a folder outside the
  repo), then checks the copy by size and sha256. Two writes: entrypoint
  first, post-copy verification second.
- Kit init created LICENSE (MIT, SPDX line) and freshness.json
  (drand-quicknet round 34558095, anchor
  `07deecd0b7aa73136fc6c16fd47e607766b7c82c`).
- No font files in the repo (`git ls-files | grep -i -E "ttf|otf"`
  empty); only glyph data embedded in the render, which is not part of
  this repo.
