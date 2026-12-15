# PROJECT_STATUS — PoE 2 Research Platform

Updated: 2026-12-15. Game version: 1.0 (Conquerors of Wraeclast, launched Dec 11, 2026).
Hosting decision: GitHub + GitHub Pages (free, public).
Jack creates the empty public repo + taps allow on push first.

## Phase 1 — Foundation ✅
- Project folders, dark responsive SPA, hash routing, sidebar navigation, global search
- 15 sections: Dashboard, Beginner Path (creation → pinnacles), Class Tier List, Build Database (+filters, detail page per
  build), Build Comparison, Skill Gems, Passive Tree, Items & Equipment, Crafting,
  Boss Guides, Farming, Mechanics, Patch History, Research Sources, Control Panel
- Offline: double-click index.html (embedded data.js, zero external requests)
- GitHub Pages ready: relative paths, .nojekyll, root index.html

## Phase 2 — Research Engine ✅
- `research_engine.py` (stdlib only): SQLite, robots.txt respecting crawler,
  2s rate limit, content-hash incremental skip, title/text/link extraction,
  logs + errors in DB, outdated detection, data.js export
- CLI: init / crawl / topic / stats / outdated / export
- `server.py`: 127.0.0.1 local server + JSON API for the control panel
- Windows: START_POE2_PLATFORM.bat, OPEN_OFFLINE.bat

## Phase 3 — PoE 2 Database ✅ (launch-week snapshot)
- 10 classes / 26 ascendancies, 18 builds, 26 skills, 13 items/uniques,
  15 crafting entries, 8 bosses, 6 farming, 10 mechanics, 6 passive-tree,
  4 patch entries, 18 sources
- Fact/opinion/analysis separation + confidence + verification on entries

## Phase 4 — Analysis ✅
- Tier list = AI synthesis of community lists; disputes shown (Witchhunter S-vs-C,
  Gemling S-but-unplayed, ED Lich stale 0.5.5 guide flagged)
- Build comparison (2–3 builds), budget/difficulty/mapping/bossing ratings

## Phase 5 — Automation ✅ (file only, not activated)
- `.github/workflows/research-update.yml`: Mon/Thu scheduled crawl + data commit
  + GitHub Pages deploy; also deploys on push to main

## Phase 6 — Testing ✅
- 14 unittest tests pass (data integrity, no external resources, engine, server API)
- Real crawl: 1 fetched, 3 robots-blocked (pathofexile2.com, metaroad.gg, poe2db.tw),
  incremental re-crawl correctly hash-skipped
- Headless Chromium: dashboard + mobile tier list screenshots verified,
  builds page renders 18/18, build detail + offline control panel verified

## Known limitations
- Launch-week tiers will move; support-gem links marked unverified (not invented)
- Several major sources block crawlers via robots.txt — engine respects that;
  those sources are cited from manual research, not auto-crawled
- No prices (no verified price source), no passive-tree visual/planner links yet
- Control Panel live actions need local server (by design; Pages is static)

## Remaining
- Jack: make repo public, allow push, enable Pages (Source: GitHub Actions)
- See TODO.md

## Beginner upgrade (2026-12-15)
- Beginner Path section (#/beginner): 7 stages — pick a starter, Acts 1-2
  (ascendancy trial, Spirit skull, resistance penalty start), Acts 3-4,
  Acts 5-6, first maps (Waystone sustain, 75% cap / 135% total), early
  endgame (75 Atlas points, towers/tablets), pinnacle readiness checklist.
- Every build (18/18) now has a progression field: leveling (Acts 1-6),
  early maps, endgame — 3 bullets each, labelled ai-analysis synthesis from
  the build's sourced data + verified mechanics; rendered as a 3-stage
  timeline on the build detail page.
- Build Database: "Beginner friendly" toggle (Easy + Low budget, 8 builds).
- No invented numeric life/DPS targets; unsourced numbers are called out
  as unverified in the copy. Sources: 19 (added RaidRelay leveling).
- Tests 14/14; headless Chromium render checked (#/beginner, build detail,
  builds filter) on file:// — offline-compatible, zero external requests.

- UI/art overhaul 2026-12-15: original in-code SVG art on every entry (build banners/heroes, class heraldry, medallions), dark-fantasy atlas identity (serif display, gold filigree, relic tier plaques), readability pass (17px/1.65, sticky search, mobile bottom nav), tabbed build pages (Overview/Skills/Gear/Passives/Progression), faceted filters with removable chips + sort + More-filters disclosure. Screenshot-verified desktop + 390px mobile. Changed files: index.html, assets/styles.css, assets/app.js, tests, docs.
