# Shufola website

Static marketing site for Shufola Multi Products Ltd, a Bangladesh sesame oil manufacturer and exporter, plus the theme mockups it was chosen from.

## Status
- Last commit: 2026-04-23 ("Wire YouTube facility-tour video as click-to-play lite-embed").
- Live theme: V1 Wabi-sabi (switched from V2 monochrome on 2026-04-23).
- Served as a static site via GitHub Pages with a custom domain (see `CNAME`).

## What / why
A B2B site for international buyers (refineries, food manufacturers, importers). Primary goal: product inquiry.
Design direction came from an industry scan: sesame exporters have no premium web presence, so the site borrows from premium olive oil, spice and coffee brands. Four themes were mocked up for client review; V1 was chosen.

## Quick start
No build step, no dependencies. Plain HTML/CSS.
```bash
python3 -m http.server 8000   # from the repo root, then open http://localhost:8000/
```
Opening `index.html` directly in a browser also works (fonts load from Google Fonts).

## Repo map
```
index.html                     production home page
products/                      production product pages (crude-sesame-oil.html)
content/assets/                web-ready images (WebP), logos, favicons
content/common-head.html       shared <head> snippet
content/fonts.css              font declarations
content/data.json              site content data
content/assets-inventory.md    photo catalogue and slot mapping
content/shot-list.md           photography briefs for missing shots
mockups/client-review-board.html  side-by-side review board for the 4 themes
mockups/v1-wabi-sabi/          V1 (chosen): home, product page, screenshots, audit, VERIFIED.md
mockups/v2-monochrome-bw/      V2 monochrome + gold
mockups/v3-magazine-editorial/ V3 magazine-editorial heritage
mockups/v4-premium-industrial/ V4 premium industrial clean
research/industry-scan.md      competitor and reference-site scan
claude-design-prompt.md        design prompt used for the deck
CNAME                          custom domain for GitHub Pages
```
Each mockup folder has `dials.md` (design parameters), `audit-report.md` and `VERIFIED.md` (checks run).

## Key docs
- `research/industry-scan.md`: why the design looks the way it does.
- `content/assets-inventory.md`, `content/shot-list.md`: what photography exists and what is still needed.
- Further project rules: see project docs (kept outside this repo).

## Config
None. Raw source media (original photos, video, client documents) are kept out of the repo by `.gitignore`; video is embedded from YouTube.
