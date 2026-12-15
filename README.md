# PoE 2 Research Platform

Unofficial Path of Exile 2 research website + autonomous research engine.
Built for PoE 2 **1.0 — Conquerors of Wraeclast** (launched Dec 11, 2026).
Unofficial fan site, not affiliated with or endorsed by Grinding Gear Games. Path of Exile 2 and game icons are trademarks/property of Grinding Gear Games, used for non-commercial guide/commentary purposes. Banners/emblems are original SVG; real icons are used only for skill gems, items/uniques and currency/crafting orbs (hotlinked from PoE2 Wiki / ExileData, per-entry iconSource in the data).

## Use it three ways

1. **Offline (Windows):** double-click `index.html` or `OPEN_OFFLINE.bat`.
   Everything browses/searches/filters offline — data is embedded in
   `assets/data.js`. Skill/item/currency icons are real game icons
   hotlinked when online and fall back to original SVG medallions offline.
2. **Local research mode (Windows):** double-click `START_POE2_PLATFORM.bat`.
   Starts the Python server on http://127.0.0.1:8765 and opens your browser.
   The Research Control Panel can then crawl sources and update data.
   Requires Python 3 (https://www.python.org/downloads/).
3. **GitHub Pages (free public hosting):** push this repo, then
   Settings → Pages → Source: **GitHub Actions**. The workflow in
   `.github/workflows/research-update.yml` deploys the site and re-runs
   research on a schedule (Mon/Thu), committing refreshed data.
   All paths are relative and `.nojekyll` is present, so it works under
   `https://<user>.github.io/poe2-research-platform/`.

## What's inside

- Dashboard, Class Tier List (10 classes / 26 ascendancies), Build Database
  with filters + a detail page per build, Build Comparison (2–3 builds),
  Skill Gems, Passive Tree guide, Items & Equipment, Crafting, Boss Guides,
  Farming, Mechanics, Patch History, Research Sources, Research Control Panel.
- `data/knowledge.json` — structured source of truth. Every entry is labelled
  official-fact / verified-community / community-opinion / ai-analysis with a
  confidence level. Tiers are AI synthesis of community opinion from launch
  week and **will move** — sources disagree, and the site shows that.
- `research_engine.py` — stdlib-only Python: SQLite storage, robots.txt
  respecting crawler, rate limiting, content-hash incremental updates,
  outdated detection, exports `assets/data.js`. No login/paywall bypass.
- `server.py` — stdlib local server + JSON API for the control panel.

## Research engine CLI

```
python research_engine.py init            # build DB + export data.js
python research_engine.py crawl --limit 8 # crawl seed sources
python research_engine.py crawl https://example.com/page
python research_engine.py topic "trap infiltrator"
python research_engine.py stats
python research_engine.py outdated
python research_engine.py export
python -m unittest discover -s tests -v
```

## Editing data

Edit `data/knowledge.json`, then run `python research_engine.py export`
(or `init`) to regenerate `assets/data.js`. Never edit `data.js` by hand.

## Passive tree planner data
Tree data comes from GGG's official export (github.com/grindinggear/poe2-skilltree-export, tag 1.0.0). Regenerate chunked parts with:
`curl -L -o /tmp/data.json https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/1.0.0/data.json && python3 tools/build_tree_data.py /tmp/data.json`
Rendering is original canvas code; no GGG/Maxroll art or code bundled.
