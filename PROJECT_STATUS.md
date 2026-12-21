# PROJECT_STATUS — PoE 2 Research Platform

Updated: 2026-12-18. Game version: 1.0 (Conquerors of Wraeclast, launched Dec 11, 2026).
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
- 10 classes / 26 ascendancies, 18 builds, 31 skills, 13 items/uniques,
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

## Detail integration + hybrid art (2026-12-15)
- Integrated detail research (4 groups, not redone): all 18 builds now carry a
  `detail` object — leveling steps, gem links with supports, ascendancy order,
  passive priorities, gear-by-slot (budget/endgame), key uniques, rotation,
  defenses, ordered upgrade path, endgame scaling, mapping/bossing tips,
  sources, confidence, verification, gaps. Basis shown in UI: 12 sourced /
  6 partial (gemling-flex, ice-shot-deadeye, lightning-spear-amazon,
  minion-spirit-walker, permafrost-witchhunter, poisonburst-pathfinder);
  partial is never upgraded, gaps stay visible (collapsible), conflicts shown.
- Guides expanded: Beginner Path 10 researched steps (7-stage summary kept,
  collapsed); crafting currency priority + 8 recipes (steps/when/mistakes);
  bosses 8 with unlock/mechanics/tips/rewards; farming 6 strategies +
  Atlas progression; mechanics 10 with numbers/how-it-works/tips; passive
  principles + 6 archetypes; items who-uses/why/alternatives + 11 affix
  priorities; skills role/scaling/synergies (21 of 26 detailed + 3 extra
  tracked entries). Sources: 19 → 101 (deduped by URL).
- Build detail tabs: Overview / Leveling / Gem Links / Gear / Passives /
  Playstyle / Upgrades / Tips / Progression.
- HYBRID ART (Jack's decision 2026-12-15, informed of the GGG Terms grey
  area): real game icons ONLY for skill gems, items/uniques, currency/
  crafting orbs; class/build/boss/beginner banners stay original SVG.
  Icons hotlinked (loading=lazy, referrerpolicy=no-referrer, alt text,
  onerror → original SVG medallion, so offline/file:// still looks right)
  from PoE2 Wiki (www.poe2wiki.net, inventory icons via MediaWiki API) and
  ExileData (assets.exiledata.com, skill icons extracted from skill pages
  for 1.0 skills the wiki lacks). Every icon URL verified 2026-12-15:
  HTTP 200 + image content-type (48 entries, 47 unique URLs).
  Coverage: skills 25/26 (Soul Extraction = SVG fallback), items 11/13
  (generic rare weapon/armour = SVG), crafting 12/15 (Forgemaster's Bench,
  Recombinator, Beginner workflow = SVG). Representative icons (charms,
  essences, omens, desecration, quality, support/Spirit gems) are labelled
  as representative in iconSource. Attribution verbatim in footer + Sources:
  "Unofficial fan site, not affiliated with or endorsed by Grinding Gear
  Games. Path of Exile 2 and game icons are trademarks/property of Grinding
  Gear Games, used for non-commercial guide/commentary purposes."
- Tests 19/19 (detail schema/basis counts, guide detail, icon coverage +
  host allowlist, attribution, external-resource rule now allows only the
  two icon CDN hosts as <img> icons from data). node --check app.js/data.js.
- Headless Chromium screenshots inspected: build overview/gem-links/
  leveling/gear (partial), beginner, crafting + currency icons, bosses,
  skills with real icons, items, mobile 390px build detail, offline
  fallback (network blocked → SVG medallions, layout unchanged).
  Overflow X = 0 everywhere, no page errors. Note: this VM's Chromium
  egress proxy tunnel fails for the icon hosts, so "online" screenshots
  route-fulfilled the real icon bytes downloaded via curl (live URLs
  curl-verified separately); offline shots used blocked network.
- Changed files: data/knowledge.json, assets/data.js (regenerated via
  research_engine.py export), assets/app.js, assets/styles.css, index.html,
  tests/test_platform.py, PROJECT_STATUS.md, TODO.md, RESEARCH_LOG.md,
  README.md. No binary files added. Not pushed (parent pushes file-by-file).

## 2026-12-15 — Item detail + skill tree atlas
- Items: 13/13 real large images + tooltip detail (base, requirements, mods, implicit, drop, price tier) from PoE2 Wiki; 3 chase uniques split with detail; 11 slot cards with representative base icons.
- Passive: original interactive SVG schematic atlas (10 class starts, 24 keystones, jewel ring), Maxroll planner + official links, ascendancy panels with researched node orders.

## Full passive tree planner (2026-12-15)
- Exact 1.0 tree from GGG official export github.com/grindinggear/poe2-skilltree-export tag 1.0.0 commit 73854d1d3484e99dac5a4f82f3b6e0ab9ee45c18, fetched 2026-12-15. Verified counts: 5,592 nodes (1 coord-less root excluded), 6,604 edges, 38 keystones, 1,324 notables, 67 jewel sockets, 435 mastery markers, 676 ascendancy nodes, 6 shared class starts.
- Original canvas rendering (assets/tree-planner.js), data chunked assets/tree-1..12.js via tools/build_tree_data.py, lazy-loaded on Passive page only. Pan/zoom/pinch, auto-path allocate, cascade deallocate, 123+8 budgets, class/ascendancy selectors, ascendancy inset, search highlight+jump, tooltips, reset, shareable hash, import/export JSON.
- Not implemented: weapon-set points, attribute choice picker (attribute nodes allocate as generic), jewel socketing, ascendancy multiple-choice exclusivity, stat totals panel.

- 2026-12-15: Real GGG node art in tree planner (skills/skills-disabled/frame/background atlases hotlinked via cdn.jsdelivr.net/gh/grindinggear/poe2-skilltree-export@1.0.0, coordinates in assets/tree-art-1.js, circle fallback offline; icon coverage 4986/5592 nodes, 100% notables+keystones). Recommended build trees for all 18 builds (detail.treeAllocation, derived-from-priorities, stages leveling/earlyMaps/endgame) + planner build picker/stage selector/banner/next-targets. Tests 22/22.
- 2026-12-15: Planner focus mode — "Dim other nodes" toggle (default ON with a recommended tree loaded, persisted in localStorage tp-dim-others, no dimming in free planning): non-recommended nodes/edges render grey at reduced alpha (disabled atlas + grey wash, no canvas filters), background darkened; allocated nodes/lines pop in both modes (thicker bright-gold double-stroke glow edges, gold halo rings, ~14-18% larger allocated icons). Next-target gold rings, user-added cyan rings, search highlights unchanged; ascendancy inset same treatment.

## UI/UX + wording refinement (2026-12-15)
- Audit: all 16 routes screenshotted desktop 1280 + mobile 390 before/after.
  Found/fixed: mobile horizontal overflow on Crafting/Farming (grid tracks
  wider than viewport), planner toolbar controls cut off on mobile, flat
  15-item nav, meta/jargon wording (sourced detail, detail confidence,
  known gaps, hybrid-art rule), contradictory passive intro, duplicate
  disclaimers, generic "Build Detail" title, wrapped 3-row build tabs.
- Nav grouped Start / Builds / Database / Guides / System with short labels
  (full page titles kept); build pages get breadcrumb + build-name title.
- Wording: labels/numbers/actions; kind labels humanised (Official /
  Verified / Community opinion / AI analysis), Full/Partial guide badges,
  shorter intros/notices/buttons/empty states; guide substance unchanged.
- Visual system: spacing scale, minmax(min(...)) grids (no overflow),
  one control style, planner toolbar grouped Character / Recommended
  build / View / Allocation with theme colours and 44px targets, tabs one
  scrollable row, restrained hover transitions, AA-faint text.
- Tests 23/23. Not pushed (parent batch-pushes).

## Gear by Class + readability pass 2 (2026-12-15, local, NOT pushed)
- Per-class gear guides for all 10 classes (classes[].gearGuide): defence,
  needs, archetype splits, upgrade order, 10 slots each with ranked
  must-have stats, nice/avoid, budget/endgame, example bases and a real
  PoE2 Wiki base icon (100/100 icon URLs verified HTTP 200 image/png;
  75 unique). 34 new sources registered (137 total). Warrior medium/full;
  Duelist low/partial; other 8 medium/partial — gaps shown in UI.
  Research files research-gear-*.json merged by tools/merge_gear_guide.py;
  data chunks regenerated (assets/data-1..10.js, data/knowledge-1..10.part).
- New "Gear by Class" section (#/gear/<Class>): class picker, defence/
  needs/upgrade cards, archetypes, slot grid (icon + top stat chips,
  budget/endgame/avoid behind expand). Build Gear tabs now show slot
  icons + ranked stat chips + link to the class gear guide; build tabs
  deep-linkable (#/build/<id>/gear).
- Readability: cards capped ~40 visible words (summary 1 short line,
  max 3 tags +N, confidence line dropped), detail behind expanders
  (build sources/uniques, item why-it-matters, skill role/scaling,
  boss mechanics, mechanics how-it-works), meta intro sentences removed,
  prose capped 65ch, shorter banners, sticky build tabs, planner
  toolbar mobile overflow fixed. Overflow 0 on all sections at
  1440 + 390 (headless check). Tests 24/24 + tree planner logic OK.

## Gem pick order (2026-12-18)
- All 18 build pages: Gem Links tab now opens with "Gem pick order" —
  numbered steps grouped Skill gems / Spirit gems / Support gems /
  Sockets (Jeweller's Orbs), each with when (char level/tier), pick,
  target skill and why; includes leveling rule (which skill gets higher
  uncut gems first) and Jeweller's-orb priority.
- Data: detail.gemPickOrder[] + gemPickOrderBasis/Confidence/Gaps,
  generated by tools/build_gem_pick_order.py from each build's
  researched leveling/gem-link detail. Basis: 11 sourced (guide
  publishes leveling gem order), 7 derived (assembled from gem links +
  tier unlocks; partial/WIP builds). Unverified unlock tiers written
  "when available", never invented.
- Data chunks regenerated (assets/data-1..11.js,
  data/knowledge-1..11.part). Tests 25/25. Not pushed yet.

## Mercenary Tactician skill gems (2026-12-18, local, NOT pushed)
- Added the 5 missing Tactician build skills to Skill Gems (26 -> 31
  entries, 26 detailed, icon coverage 30/31; Soul Extraction still SVG
  fallback): Fragmentation Rounds (Tier I), Herald of Ice (Tier IV,
  30 Spirit), Freezing Mark (Tier VII, 25-35% more freeze buildup),
  Frost Bomb (Tier I, 20% + 2%/pulse Elemental Exposure to 50% cap),
  Shard Scavenger (Tier VIII). Facts from PoE2 Wiki game data/version
  history via API; all 5 inventory-icon URLs curl-verified HTTP 200
  image/png 2026-12-18. Fragmentation Rounds removed from the
  guideDetail "More skills" extras (now a main entry; 2 extras remain).
- Conflicts flagged, not invented: Shard Scavenger Spirit 30 (wiki +
  1.0 Spirit guides) vs 60 in the Tactician build guide — 30 used;
  Fragmentation Rounds mana at gem level 20 wiki 53 vs guide-derived 47.

## Tactician build-page correction sweep (2026-12-18, local, NOT pushed)
- The 5-skill-entries push corrected Skill Gems, but the Crossbow
  Tactician build page still said Frost Bomb Char 6/tier III (gem pick
  order) and Shard Scavenger 60 Spirit (pick order, leveling, gem-link
  note). Fixed all three to Tier I / 30 Spirit, Frost Bomb moved to
  pick #3, source tool tools/build_gem_pick_order.py updated, data
  chunks regenerated, regression assertions added. Tests 25/25.
  One batch push awaiting Jack's allow tap.
- 2026-12-18: Added 19th build Companion Spirit Walker (HowWhyWhereWhat) from poe.ninja level-99 character snapshot (phivu#2783): exact gem links/keystones/ascendancy/stats, derived tree (87/123, Giant's Blood + Trusted Kinship), derived gem pick order. Tests 25/25. Not pushed yet.
- 2026-12-18: Added 20th build CI Dagger Assassin (TopzKung_) from poe.ninja level-98 snapshot stats (1 life/5,349 ES, 39k EHP, 945k DPS). Exact links/gear not exposed (protected model endpoint, page unindexed) — guide partial/low-confidence, archetype-derived, derived tree 116/123 incl. Chaos Inoculation, ascendancy 8/8. Tests 25/25. Not pushed yet.
- 2026-12-18: CI Dagger Assassin upgraded with EXACT poe.ninja character data (read from character page): elemental crit ambush (not poison), Dagger Stab 945k exact links x12, exact gear (Empyrean Impaler 793 DPS dagger, Sacred Flame, Mageblood, Kalandra's Touch), ascendancy Marked for Death/Prospero's Blade/Reaper's Touch/Soul Collector, resists 75/75/75/100. Basis partial/low -> sourced/medium-high (14 sourced, 6 partial). Derived tree rebuilt 117/123 incl. Chaos Inoculation matching snapshot tree totals; gem pick order rebuilt derived/medium. Not pushed yet.

## Build detail rework + Start→Endgame roadmap (2026-12-18, not pushed)
- Roadmap is now the FIRST/default tab on all 20 build pages: 8-stage visual
  timeline Act 1 → Act 2 (1st ascendancy) → Act 3 → Acts 4-6 → First maps
  T1-T5 → Early endgame T6-T10 → Late maps T11-T15 → Pinnacle. Each stage:
  level range, main skill large icon + mini support socket row, secondary
  skill icons, gem picks for that stage, ascendancy pick, gear-focus slot
  icons + stat chips, passive-points target, short checklist. Derived only
  from existing leveling/gemPickOrder/gearBySlot/treeAllocation data.
- Gem Links: large real skill icons, role tags, in-game socket rows (filled
  support icons, empty rings with Jeweller's Orb slot hints), one-line notes
  with full note behind expander. Gem pick order steps get real icons.
- Gear: paper-doll slot grid, large slot icons, stat chips, visible
  Budget → Endgame mini-rows. Overview: stat tiles (main skill/tier/budget/
  difficulty/mapping/bossing), check/cross lists, ascendancy step chips.
  Leveling/Playstyle/Upgrades: numbered step cards. Passives: tree tiles,
  prominent Load recommended tree, target notable chips.
- Icons: tools/fetch_build_icons.py (PoE2 Wiki API, HEAD-verified).
  gemIcons 301 entries; gemLinks 114/136 with real icon, supports 311/325,
  skills 31/31. Missing = new 1.0 skills not on wiki yet (SVG fallback).
- Tests 26/26. Screenshots desktop+mobile inspected, overflow 0.
- 2026-12-19 planner shared-start fix: start label + background art follow
  the selected class/build (Duelist no longer shows "Duelist / Mercenary");
  pure startLabel/classBackground logic + regression tests, screenshots verified.
- 2026-12-19 tree-target audit (Jack: Cyclone allocating projectile
  Remorseless): guide lists Remorseless/Ricochet at 1-23 but both are
  projectile notables and neither is needed for travel — removed, Cyclone
  tree rebuilt west/melee path 121/123 in guide stage order. Sweep of all
  20 builds removed leveling-phase/keyword-derived mismatched targets
  (minion-spirit-walker crossbow, minion-infernalist spell, entangle-oracle
  slam/companion, ci-dagger projectile-doubling); remaining mixed/optional
  targets carry role+note labels in passives tab + planner tooltip/banner.
  tools/fix_tree_targets.py (idempotent), tests 27/27, screenshots verified.
- 2026-12-19 Resistance guide (Jack asked, tapped build): new Guides →
  Resistances page (#/resistances). Cap/penalty tiles + table (Act1 0% …
  Act6 -50% reported, maps -60% = 135% total needed), damage table,
  checkpoint timeline Act1→late maps with boss elements, campaign permanent
  rewards, slot grid with real icons (27/27 HEAD-verified PoE2 Wiki),
  sources ranked, essences/runes/max-resist cards, chaos/overcap/defence
  interaction/trade/vendor cards. Linked from Beginner, Mechanics, Gear by
  Class, build Roadmap, search. Mechanics/Beginner penalty text updated to
  reported Act5-6 steps. Data: guideDetail.resistances via
  tools/build_resistance_guide.py; chunks regenerated (14). Tests 29/29,
  screenshots desktop+mobile, overflow 0. Not pushed.
- 2026-12-20 ascendancy tree panel (Jack: in-game ascendancy tree missing
  on site): planner ascendancy inset replaced by a prominent side panel
  (stacked below main tree on mobile) titled "<Ascendancy> — Ascendancy
  Tree" with points, circular in-game-style layout at official node
  positions, gold allocated path/halo, dim non-recommended, click/tooltip
  allocate, 8-point budget unchanged. Character art: GGG export has no
  per-ascendancy files; class background atlases carry rect 0 = base class,
  rect N = ascendancy N (Master at Arms rect 1 verified vs Jack's in-game
  screenshot; Witch3b Abyssal Lich rect 4) — 27/27 ascendancies covered,
  all 10 background webp HEAD 200 image/webp on jsDelivr mirror, hotlinked,
  plain-circle fallback offline. Same tree added to build Passives tab
  (recommended allocation, hover stats). Tests 29/29 + planner node tests,
  screenshots Master at Arms planner/passives desktop+mobile and Lich
  passives (CDN route-fulfilled locally; fallback also screenshotted),
  overflow 0. Not pushed.
- 2026-12-20 Greentusk hand-placement fix (local, NOT pushed): one
  Greentusk = weapon set 3 OFF-HAND + 1H sword main hand (Engage applies
  Parried, second Engage consumes it for a Frenzy Charge, Gladiator's
  Prowess = both stances; Engage/Gladiator's Prowess locked set 3 only,
  rest set 1); x2 = one each hand, QoL. Greentusk does not grant Parry.
  Fixed Cyclone gear/leveling/rotation/budget/key uniques + Duelist gear
  guide (archetype, upgrade order, Offhand slot); Knight has no build
  page, its shield wording in the Duelist slot kept. Sources updated
  (research-gear-warrior-duelist.json, tools/build_gem_pick_order.py),
  chunks regenerated, regression assertions added. Tests 29/29.
- 2026-12-20 support-rules + weapon-set-3 steps fix (local, NOT pushed):
  duplicate normal supports allowed across skills since 0.3.0 (verified;
  exceptions: same category/family one skill, Lineage 1/character,
  flat-Spirit 1/rank), missing attribute capacity disables only that
  support, normal cost multiplier does not raise Spirit reservation
  (Herald stays 30; flat-Spirit supports add on top), Life Drain = cull
  recovery (12% max Life/4s) not leech. Cyclone page: Rapid Attacks I on
  Charged Slash + Bloodied Blade labelled intended; exact set-3 UI steps
  added (Manifold Master III, inventory I → click III, skills G → expand
  → checkboxes III/I/all-sets, auto-swap, X cycles, don't lock pre-
  Greentusk). tools/fix_support_weaponset.py (idempotent), chunks
  regenerated, regression test added. Tests 31/31 + planner node OK.
- 2026-12-20 Cyclone shopping guardrails (local, NOT pushed): body armour
  slot now names bases with attribute requirements — Cloaked Mail (26,
  25 Str/25 Dex) only if Dex met in set 1, Steel Plate (27, 45 Str)
  fallback, Explorer Armour/Belly of the Beast (33) need 31 Dex,
  Pariah's Embrace (26, +50 Spirit, no life/resistances) optional only.
  Greentusk: buy cheapest non-corrupted copy, rolls barely matter,
  Parried +1s implicit fixed, Parry skill from any 1H sword off-hand.
  tools/fix_cyclone_shopping.py (idempotent), chunks regenerated,
  regression assertions added. Tests 31/31.

- 2026-12-20: planner banner now shows numbered path order (notables in take order, checkmarks when allocated), attribute guidance per class, and next-target line.
- 2026-12-21: Eviscerate Master at Arms build added (21 builds). RaidDex-sourced, derived gem order/tree.
- 2026-12-21: platform updated to game 1.0.0c Hotfix 5 (local, NOT pushed):
  patch history 1.0.0b/1.0.0c/Hotfix 5 added from GGG official notes;
  Conquerors economy (halved troop Gold, owner Gold cache, Veteran/Elite,
  1800 army floor) + 10 maps in Farming; Sanguar Resin/Thread/Oil renames
  in Crafting; Path Seeker fixed/re-pick on Pathfinder; Cyclone chilled
  ground (buffs not shipped) on Cyclone/Gemling; Shroud limit removed;
  Keeper of the Flame, Eviscerate text, Festering Wounds 8s, Fragmentation
  Rounds notes. tools/update_patch_100c.py (idempotent), chunks regenerated.
- 2026-12-21: Oil Grenade Gemling Legionnaire build added (22 builds) on top of pending 1.0.0c + Cyclone guardrails batch. VietRPG ladder (poe.ninja 82% Gemlings) + josiahyeet Mobalytics + Metaroad; derived gem order/tree (69/123). Not pushed.
