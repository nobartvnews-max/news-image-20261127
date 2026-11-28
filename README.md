# The World Signal — 27 November 2026

[![Make.fun bounty](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/nobartvnews-max/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/nobartvnews-max/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

## Overview

A self-contained, deterministic Python program that creates a 1024 × 1024 PNG editorial infographic summarising 14 selected world-news stories dated Friday, 27 November 2026. The design uses a dark editorial palette, a masthead/date band, and a two-column, seven-row grid of concise story cards.

## Deliverable

- `output/entry.png` — final infographic (PNG, 1024 × 1024, 18,925 bytes).
- `main.py` — deterministic PNG generator using the Python standard library only.
- `evidence/fact-register.json` — story facts, attribution notes, and source URLs.
- `evidence/image-qa.json` — machine QA and hash-bound independent visual review.
- `evidence/visual-review.json` — detailed visual QA verdict and criteria.
- `evidence/runtime-contract.json` — runtime and output contract.
- `LICENSE` — MIT license.

## Build

```bash
python3 main.py
```

The generator writes `output/entry.png` by default (or the configured output directory when `MAKEFUN_OUTPUT_DIR` is set). It has no network access or third-party Python dependencies and is designed to produce byte-identical output on repeated runs.

## Validation

The submitted PNG passed signature/integrity, dimensions, and size checks. The independent visual review passed composition, story accuracy, geographic coverage, typography, 300px legibility, contrast, canvas bounds, and date/hierarchy checks. The reviewed image SHA-256 is recorded in `evidence/image-qa.json` and `evidence/visual-review.json`.

## Sources and attribution

Every story is attributed in the fact register. Where reports describe preliminary tallies, official estimates, or disputed casualty figures, the infographic preserves attribution rather than presenting them as independently established facts. See `evidence/fact-register.json` for the full source list and notes.

## Bounty

Created for make.fun's “Sum up 27 November's world news in one image” bounty.

## License

MIT — see `LICENSE`.
