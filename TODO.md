# TODO

## Needs Jack
- [ ] Create empty public GitHub repo `poe2-research-platform`, add it to the Muse GitHub app, tap allow on push
- [ ] Make repo public; after push: Settings → Pages → Source: GitHub Actions

## Research follow-ups
- [ ] Re-check tiers after first full week / patch 1.0.1 (launch-week data is volatile)
- [ ] Replace flagged stale guide (ED+Contagion 0.5.5) with a verified 1.0 guide
- [ ] Verify Dart Trap / Shroud hotfix state; Witchhunter tier dispute
- [x] Add exact support-gem links per build from primary guides (done 2026-12-15 detail integration; 6 partial builds still provisional)
- [ ] Add passive tree planner links per build once 1.0 planners settle
- [ ] Expand skill/item database from PoE2DB crawl (respect robots.txt)
- [ ] Price/budget tracking (needs a price source; do not invent prices)

## Features
- [ ] Build comparison shareable URL state
- [ ] Passive tree visual (needs official tree data/JSON)
- [ ] Patch-note diff watcher (alert when hotfix > known)
- [ ] Windows scheduled task example for local research runs

## Beginner guidance follow-ups
- [x] Exact gem-by-level + support links per build (done 2026-12-15 for sourced builds; partial builds flagged in UI)
- [ ] Passive-point order per build once 1.0 planners settle
- [ ] Sourced life/ES pool targets per map tier (none invented so far)

## Detail-integration follow-ups (2026-12-15)
- [ ] Push changed files file-by-file (parent/Jack tap): knowledge.json,
      data.js, app.js, styles.css, index.html, tests, docs, README
- [ ] Verify real icons load on the live Pages site after push (hotlink
      hosts: www.poe2wiki.net, assets.exiledata.com)
- [ ] Soul Extraction icon (no clean source found yet; SVG fallback)
- [ ] Deepen the 6 partial builds to sourced when primary guides settle
- [ ] Re-verify pinnacle stats / Acts 5-6 resistance steps when published
- [ ] Verify drop sources for drop-restricted uniques when published; add sourced prices when economy stabilizes.
- [ ] Exact keystone positions if a planner data source becomes usable; atlas is schematic by design.
- Tree planner v2: weapon-set points, attribute picker, jewel socketing, multiple-choice exclusivity, stat totals. (Build-page recommended-tree links + stages + dim-other-nodes focus mode done 2026-12-15; real GGG node icons/frames/class backgrounds hotlinked from jsDelivr mirror of poe2-skilltree-export@1.0.0.)
- Recommended trees: replace derived allocations with guide authors' exact planner allocations if/when extractable + verifiable; mastery markers have no skill-atlas icon (faint circles); ascendancy tree panel + per-ascendancy art done 2026-12-20 (rect N of class background atlas).
- UI refinement follow-ups: none blocking; consider per-build tree stage
  labels in planner banner if Jack wants them.
- [ ] Push Gear by Class + readability pass (Jack tap): app.js, styles.css,
      index.html, data chunks, knowledge parts, tests, docs, tools/merge_gear_guide.py
- [ ] Deepen Duelist gear guide when 1.0 guides settle (low confidence now)
- [ ] Swap representative slot icons for newest 1.0 base icons as wiki adds them
- [ ] Push gem pick order update (Jack tap): app.js, styles.css,
      index.html, data chunks, knowledge parts, tests, docs,
      tools/build_gem_pick_order.py
- [ ] Replace derived gem pick orders with guide-published orders when
      partial builds (trap, gemling, lightning spear, cyclone,
      spirit walker, witchhunter, poisonburst) get full guides
- [ ] Push Tactician skill-gems update (Jack tap): data chunks,
      knowledge parts, tests, docs (31 skills, icons 30/31)
- [x] Resolve Shard Scavenger Spirit conflict in Tactician build text
      (30 Spirit per wiki/1.0 Spirit tables; Frost Bomb Tier I in gem
      pick order too — fixed locally 2026-12-18, awaiting push tap)
- Push companion-spirit-walker-phivu build (batch) on Jack's allow tap.
- [ ] Push ci-dagger-assassin-topzkung exact-data upgrade (batch) on Jack's allow tap. Exact links/gear/ascendancy integrated 2026-12-18; tree/gem order remain derived (node ids not exposed).
- [ ] Re-run tools/fetch_build_icons.py when PoE2 Wiki adds 1.0-new skill icons (Blade of Night, Shadow Assault, Eclipse, companions...)
- [ ] Push build-detail rework + roadmap batch (parent/Jack tap)
- [ ] Push tree-target audit fix (Jack tap): app.js, styles.css,
      tree-planner.js, data chunks, knowledge parts, tests, docs,
      tools/fix_tree_targets.py
- [ ] Push Resistance guide batch (Jack tap): app.js, styles.css, index.html,
      data chunks 1-14, knowledge parts 1-14, tools/build_resistance_guide.py,
      tests, docs
- [ ] Verify Act 5/6 penalty steps + Vorana's Boon in game when Jack reaches
      them (reported, not GGG-published)
- Eviscerate: verify icon, Spirit variant (Attrition vs War Banner), ascendancy order vs RaidDex.
