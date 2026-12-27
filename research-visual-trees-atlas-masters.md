# Research A — Visual Endgame Trees: Atlas Core + Atlas Masters (patch 1.0.1, checked 2026-12-27)

Question: can we render the exact in-game shape? **Yes for Atlas Core, if we ingest client-derived JSON (poe2db / RePoE-fork / a planner bake). No official GGG export exists for PoE2 Atlas. Masters are a verified 4×3 grid; exact left-to-right column order in 1.0.1 is NOT yet verified.**

## Coverage: 4/4 trees researched (Core, Hilda, Doryani, Jado); exact coordinates verified to exist in public data for Core, not yet downloaded/inspected field-by-field in this pass.

## Key verified facts

- **GGG publishes no PoE2 Atlas export** and the official site has no PoE2 Atlas link. `grindinggear/atlastree-export` is PoE1; `grindinggear/poe2-skilltree-export` (updated Dec 23 2026) is the character tree only. Source: pobrs issue #621 (client build 334416, 2026-12-21): https://github.com/myang3577/pobrs/issues/621
- Exact layout lives in the client: `metadata/atlasskillgraphs/atlasskillgraph.psg` + tables `PassiveSkills`, `AtlasPassiveSkillSubTrees`, `PassiveSkillVariants`, `AtlasClassPassiveClasses`, `AtlasClassPassives`, `atlas_stat_descriptions.csd` (same issue).
- Public derivatives that already render exact shape:
  - poe2db planner page https://poe2db.tw/us/atlas-skill-tree/ loads `https://poe2db.tw/data/atlas-skill-tree/<version>/data_us.json` (pattern documented at https://skillmd.com/skills/853948826-bit/poe2-atlas-tree — reduced fields: node id, name, type K/N/s/S-root, text, connections; full file presumably also carries x/y + icon, as poe2db renders the tree — **inferred, not inspected**; text fetch of the poe2db page returned almost nothing, JS app).
  - RePoE-fork PoE2 export, version 1.0.1.2.2 (current): https://repoe-fork.github.io/poe2/base_items/ (index) — contains `Atlas.json` per downstream users. Fields not inspected this pass.
  - juddisjudd/atlas.exilecompass.com (AGPL-3.0, created 2026-06-05): pipeline `repoe-fork -> data/Atlas.json -> data/data_us.json -> src/lib/atlas/tree.json`, rendered as pannable/zoomable SVG, multi-choice selector nodes. **Warning: README says 509 nodes = pre-1.0 tree; do not use its committed tree.json without re-running update.** https://github.com/juddisjudd/atlas.exilecompass.com
  - Live 1.0 planners proving exact render is possible: https://lockit.gg/poe2/maps/atlas-tree/ (diff 0.5.5.10 -> 1.0.0.2 by passive id), https://exiledb.com/atlas (281 nodes, 7 parts, from game files 1.0.0), https://rankedboost.com/path-of-exile-2/atlas-tree/ (281 nodes, shortest-path starters), https://poe2k.com/db/passives/atlas (281 placements, 300 connections, 125 notables, 47 choices, 102 smalls across all 7 trees + Masters boards with full stat text).
  - juddisjudd/ggpk-explorer renders PSG graphs (character, atlas, Chayula, Royale) with per-context node frames incl. atlas/Breach, subtree art and blockers, and can export Atlas tree in GGG web layout (`data.json` + WebP sprite sheets) — read-only reference; never run outside code per standing rule. http://github.com:443/juddisjudd/ggpk-explorer

## Atlas Core

- Node count: **81 placements = 1 root/start (id 25703 per pobrs) + 75 point-cost nodes (45 notables + 30 choice/keystone nodes) + 5 free nodes** (Verdant Growth, Mysteries of Silence, Shattered Questions, Distant Origins, Greater Gifts). RankedBoost states this breakdown explicitly; Lockit says "80 passives" (excludes root); loyd.gg says "81 nodes". All consistent once root/free are separated. 47 choice keystones is the all-trees total, 30 is Core-only — do not conflate.
- Coordinates: **yes** (in poe2db data_us.json / RePoE Atlas.json / planner bakes; exact field names unverified this pass — expect GGG-style groups/orbits or baked x/y; character-tree export uses groups+orbit+connections+icon).
- Connections: **yes** (poe2k: 300 connections across 281 placements; skillmd reduced file keeps connections).
- Icons: **yes** (planners render game icons/frames; rankedboost serves atlas medal WebPs). Fan-site icon exception already approved by Jack; hotlink with attribution, do not copy planner code/art.
- Choice nodes: **yes**, options + stat text listed in full at lockit (e.g. The Journey Ahead, Nemesis Rising 4 options, Evolving Throngs, biome Masteries, History of the Precursors) and loyd.gg https://loyd.gg/en/poe2/atlasbaum-knoten (names/effects/gates; tree assignment derived from icons by author — labelled as such).
- Gates: Gateway 70+, Enigma Chamber, Burning Monolith 75+, Matriarch/Patriarch Halls, Fortress pinnacle (Divine Power) — per draft + loyd.gg node lines. Gate field presumably in data (requirements shown in pobrs tooltips, not enforced) — inferred.
- Recommended path (draft order, cumulative points; RaidDex route, cross-checked vs rankedboost Waystone starter which reaches same nodes by a different branch order):
  1. Eons of Contamination (~3) 2. Eons of Domination (~6) 3. Adaptive Biology (~8, Gateway) 4. Eons of Escalation (~10) 5. Environment of the Exceptional (~15, Monolith) 6. Mutating Monsters (~16) 7. Matriarch's Power + Divine Power (~21, RaidDex). Then fill to 75; choice picks: Rarity > Pack Size (GPU check) > Effectiveness last.
  - Note draft lists Mutating before Environment in prose but totals put Environment first; use totals.
  - Six 300% content starters from root: Treasured Caches (Strongboxes), Scattered Relics (Shrines), Fellow Outcasts (Rogue Exiles), Serle's Legacy (Summoning Circles), Delwyn's Tracking (Azmeri Spirits), Edict's Aftermath (Essences) — relax pick: Scattered Relics first.
- Gaps/conflicts: exact x/y field format not inspected; 1.0.1 vs 1.0.0.2 planner data (RePoE is 1.0.1.2.2, planners mostly 1.0.0 — node text changes in 1.0.1 e.g. On the Wind brambles must be rechecked); refund rules conflict (treat as permanent); Overlord East/West Enigma gate swapped between listings.

## Atlas Masters (Hilda / Doryani / Jado)

- Shape: **verified 4 rows × 3 options = 12 nodes each, 4 points, not forced one-per-row** (Mobalytics https://mobalytics.gg/poe-2/guides/atlas-tree-ascendancy updated 2026-12-09 but titled 0.5; poe2k 1.0 boards; pobrs: AtlasClassPassives, 12 keystones in 4 rows). No x/y needed — render as grid cards. Connections: none (rows unlock by quest step). Icons: exist in game/planners, not verified per-node this pass.
- 1.0 changes vs Mobalytics 0.5 table: Hilda row1 right Scarred Lands -> **Contagious Carrion**; Jado row2 Eastern Knowledge -> **Secrets of the Azmeri**. poe2k board text matches draft on these.
- **Column order conflict (unverified):** Mobalytics, poe2k listing order, and draft tables disagree on left-to-right order within rows (e.g. Doryani row1: Evolutionary/Stitch/Archaic vs Stitch/Archaic/Evolutionary; draft Jado table flips between its two tables). Do not claim exact columns until checked against in-game screenshot or AtlasClassPassives row/column fields.
- Recommended picks (draft, 4 points each):
  - Hilda: Mighty Prey -> Breeding Season -> Ancient Inscriptions -> Gutting and Skinning (Patient Battue only when bossing easy).
  - Doryani: Stitch the Flesh -> Hidden Patterns -> Remnants of Greatness -> Improved Calibration/Evolutionary Pressure by comfort (Head of the Snake deathless pinnacle only).
  - Jado: In The Wrong Hands -> Unforeseen Threats -> Partial Translations -> Keen Appraisal/Ancient Activations.
- Full node names/stats per row: poe2k page above (all 36, with flavour text) — best single source this pass.

## Failures / not done

- poe2db planner page text fetch returned near-empty (JS); its data_us.json was not fetched/inspected (version segment unknown, no live browser in this subagent).
- poe2wiki.net Atlas page is stale (pre-1.0); poewiki.net Atlas tree is PoE1. Neither usable for 1.0.1 shape.
- exilecompass committed data is pre-1.0 (509 nodes) — pipeline shape useful, data not.
- No JSON was downloaded, so coordinate/icon field names are inferred from character-tree export shape + planner behaviour, not verified.

## Recommendation for build

Ingest RePoE-fork 1.0.1.2.2 `Atlas.json` (or poe2db data_us.json) at build time, bake a slim core-only JSON (81 nodes: id, name, type, x, y, connections, icon, stats, choices, gate, free flag), render SVG/canvas reusing existing tree-planner.js patterns, highlight recommended order with cumulative point badges, choice-node picker showing Jack's pick. Masters: 4×3 grid cards, column order labelled unverified until screenshot check. Verify rendered shape against lockit/exiledb screenshot before claiming exact.
