# RESEARCH_LOG

## 2026-12-15 — Initial build (PoE 2 1.0, launch week)
- Researched: official GGG 1.0.0 notes/news, MetaRoad five-list aggregate,
  OutputLag, GamesNews (classes/crafting/endgame/starters), PoE Source,
  PoE2 Guide Wiki, RaidDex, Exiled Ascendants. PoE2DB/Maxroll/Mobalytics/
  Reddit/YouTube registered as discovery seeds.
- Key facts: 1.0 launched Dec 11, 2026, free-to-play, Conquerors of Wraeclast,
  Acts 5–6, Duelist + Shadow (10 classes / 26 ascendancies), crit off tree,
  63 jewel sockets, 75-point Atlas, hotfixes through at least Hotfix 9 (Dec 14).
- Build consensus recorded with disputes: Witchhunter S-vs-C, Gemling
  S-but-unplayed, ED+Contagion guide possibly still 0.5.5 (flagged stale).
- Engine crawl test: gamesnews.gg classes page fetched (22,140 chars, 76 links);
  pathofexile2.com, metaroad.gg, poe2db.tw blocked by robots.txt (respected);
  re-crawl hash-skipped as unchanged. Errors: none.
- Tests: 11/11 pass. Headless Chromium render verified (desktop + mobile).

## 2026-12-15 — Beginner Path upgrade
- Audit finding: builds had summary/skills/gear/passive direction/scores but
  no act-by-act path, gem progression, passive order, or per-build
  early-maps→endgame path. Added Beginner Path (7 stages) + per-build
  3-stage progression (18/18) + Beginner friendly filter toggle.
- Facts used only from existing database + RaidRelay leveling page already
  researched (Act 1 uncut-gem milestones, Spirit skulls +30/+30/+40,
  resistance penalty steps -10%/act to -60% endgame) — marked "reported".
- Progression bullets labelled ai-analysis; no invented life/DPS targets.
- Tests: 14/14 pass. Headless Chromium file:// render verified for
  #/beginner, #/build/crossbow-tactician, #/builds. Zip repackaged.
- GitHub push still blocked (app repo-access 403) — not attempted here.

- 2026-12-15 UI direction: Maxroll clarity (why + numbered steps) + poe.ninja data density (faceted filters, chips, counts, sort) + tabbed build pages; dark-fantasy atlas/grimoire identity, all artwork original SVG (no game art, no icon libraries).
