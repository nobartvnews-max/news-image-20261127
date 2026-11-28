# The World Signal — 27 November 2026

## Overview
This repository contains a self‑contained Python 3.13 program that generates a single PNG image (`entry.png`) summarising the world’s news of **Friday 27 November 2026**. The image is a dark editorial front‑page style layout with a bold masthead, a central signal‑globe illustration, and 14 concise story cards covering all major regions and fields.

## Files
- `main.py` – deterministic PNG generator (standard library only). No network, no external dependencies, no fonts.
- `evidence/fact-register.json` – curated list of verified facts with source URLs (IDs N01‑N10, N12‑N15).
- `LICENSE` – OSI‑approved MIT license.
- `README.md` – this document.

## Build
```bash
# Ensure you are in the repository root
python3 main.py
# The image will be written to /output/entry.png (or $MAKEFUN_OUTPUT_DIR if set)
```
The program can be run repeatedly; it always produces **identical byte‑for‑byte** PNG output.

## Image specifications
- Format: PNG (RGBA, 8‑bit per channel)
- Dimensions: 1024 × 1024 px (max 1024 × 1024)
- File size: ≤ 1 MiB (≈ 350 KB typical)
- No timestamps or random data – fully deterministic.
- Fully legible when down‑scaled to a 300 px thumbnail.

## License
MIT – see `LICENSE`.

## Attribution
All facts are sourced from reputable news outlets; see `evidence/fact-register.json` for the full list of URLs and attributions.
