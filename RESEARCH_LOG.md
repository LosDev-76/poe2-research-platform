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

## 2026-12-15 — Detail research integration + hybrid icons
- Integrated 4 research groups (builds x3, guides x1) into knowledge.json:
  18/18 builds with detail (12 sourced, 6 partial — basis/confidence/gaps
  preserved and rendered; partial never upgraded). Guides: beginner 10
  steps, crafting 8 recipes + currency priority, bosses 8, farming 6
  strategies + Atlas progression, mechanics 10, passive principles +
  6 archetypes, items affix priorities (11) + who/why/alternatives,
  skills 24 entries (21 merged into the 26 tracked, 3 extra tracked).
  Top-level sources 19 → 101 deduped; a few guide URLs are http-only
  (kept as researched).
- Coverage/gaps: per-build and per-section gaps stored in data and shown
  in UI (collapsible). Known thin spots: partial builds' exact endgame
  links, launch-week prices (none invented), pinnacle stats are 0.5.5
  game-file data, Acts 5-6 resistance-penalty steps unpublished,
  armour formula constant unpublished/disputed, no verified
  currency-per-hour figures.
- Hybrid art (Jack, informed of GGG Terms grey area): real icons only for
  skill gems / items / currency orbs. Icon URLs derived, never guessed:
  PoE2 Wiki MediaWiki API imageinfo (File:<Name> inventory icon.png) and
  ExileData skill pages via its sitemap (1.0 skills missing from wiki:
  Cyclone, Blade Vortex, Shroud, Molten Forge, Blood Rage, Spirits of
  Solerai, Cluster Trap, Galvanic Rounds). PoE2DB not crawled (robots).
  All 48 icon entries verified HTTP 200 + image/* on 2026-12-15.
  Coverage skills 25/26, items 11/13, crafting 12/15; 6 SVG fallbacks.
  Attribution verbatim in footer/Sources; icons lazy + no-referrer +
  onerror SVG fallback for offline.
- Tests 19/19; headless Chromium screenshots inspected (see
  PROJECT_STATUS.md), offline fallback verified with network blocked.

## 2026-12-15 — Items/tree research
- PoE2 Wiki MediaWiki API + Cargo: item templates, base types/requirements, chase-unique stat text, keystone list, passive-tree layout. All 25 item/slot icon URLs verified HTTP 200 image/png (Dualstring Bow substituted for Expert Dualstring Bow, which returned HTML).
- Maxroll planner https://maxroll.gg/poe2/passive-tree/ verified (301 to live planner); official https://pathofexile2.com/passive-skill-tree verified 200. Linked out only, no embed, no tree screenshot.
- 2026-12-15: GGG official poe2-skilltree-export verified via GitHub API (repo grindinggear/poe2-skilltree-export, tag 1.0.0 = 73854d1, pushed 2026-12-11); data.json 5.1MB downloaded, counts verified from file (38 keystones etc.). No Maxroll code/art/data used; Maxroll remains an outbound planner link only.

- 2026-12-15: Verified official export repo assets at tag 1.0.0 (skills/frame/background-*/jewel/mastery atlases); jsDelivr + raw.githubusercontent both HTTP 200 image/webp for all atlases + 10 class backgrounds — chose jsDelivr. No guide planner allocation was extractable/verifiable, so recommended trees are derived from researched passive-priority notable names matched exactly to official node names (Entangle Oracle/Totem Shaman supplemented by stat-keyword matching, low confidence).
- 2026-12-15: UI/UX + wording refinement pass (no new research; wording
  tightened, facts/sources/confidence preserved, attribution verbatim).

## 2026-12-15 — Gear-by-class + UI readability research
- Gear: 5 parallel research passes (2 classes each, one schema) over
  PoE2 Wiki bases/affixes/icons + published 1.0 guides (Mobalytics,
  ConquestCapped, PoE Vault, RaidDex, Metaroad, others; Maxroll not
  directly fetchable for most classes, not cited where not read).
  All stat lists paraphrased; no prices; partial-build-derived guidance
  flagged. 100/100 slot icon URLs re-verified HTTP 200 image/png.
  Newest 1.0 bases often lack wiki icons yet — representative older
  base icon used, top base named in text, flagged in gaps.
- UI: Mobalytics build index/guide anatomy (near-text-free cards,
  variant tabs, gear icon grid + ranked one-liners), poe.ninja
  filter-first tables, NN/g progressive disclosure + scanning,
  Baymard listing UX, WCAG contrast/line-length/target numbers.
  Adopted: <=40-word cards, summary-first + expanders, ranked stat
  chips, 65ch prose cap, sticky tabs, 44px targets.

## 2026-12-18 — Gem pick order
- Per-build gem pick order derived from existing researched detail
  (leveling steps + gem links); gem-system schedule (skill tiers
  I/III/V/VII/IX/XI/XIII, spirit IV/VIII/XIV, uncut support L1-5 drop
  areas, Jeweller's Orb slots/drop areas, Hooded One reshape) as
  verified 2026-12-15/18 from RaidDex/Maxroll/PoE2DB summaries.
- 11 builds sourced order, 7 derived; conflicts (Toxic Growth 12 vs
  14, Lightning Spear 5 vs 6, trap ascendancy order, Branching
  Fissures retired?) flagged in gemPickOrderGaps, shown in UI.

## 2026-12-18 — Tactician skill gems added
- Frost Bomb, Fragmentation Rounds, Herald of Ice, Freezing Mark,
  Shard Scavenger researched from PoE2 Wiki API (item game data +
  version history; Frost Bomb/Fragmentation have 1.0.0 rows, the other
  three unchanged since 0.2/0.4) and added to skills (26 -> 31,
  icons 30/31, all 5 new icon URLs HTTP 200 image/png).
- Shard Scavenger 30 Spirit corroborated by 1.0 Spirit tables
  (ConquestCapped/VietRPG) against the Tactician guide's 60; conflict
  flagged in the entry and guideDetail gaps. Earlier dated counts in
  this log/PROJECT_STATUS are historical snapshots for their dates.
- 2026-12-18: poe.ninja character HowWhyWhereWhat (Spirit Walker lvl 99) read via rendered page; builds API is internal/Cloudflare-blocked, rare mods + node ids not exposed — flagged as gaps.
- 2026-12-18: poe.ninja TopzKung_ (Assassin lvl 98) snapshot stats verified via Assassin ladder index; character model endpoint protected/not for third-party use, character page not indexed — exact gems/gear/resists/node ids unavailable, flagged as gaps, archetype route derived from 1.0 Assassin guides.
- 2026-12-18: poe.ninja TopzKung_ exact character page read: elemental crit dagger ambush (Dagger Stab 945k lvl25, Blade of Night 355k, Shadow Assault 272k, Shadow Extraction 239k), exact links/gear/ascendancy/stats supersede earlier poison archetype derivation. Node ids still not exposed — tree derived from snapshot aggregate stats.

## 2026-12-18 — build detail icons
- PoE2 Wiki MediaWiki API (imageinfo + allimages) for skill/support/item
  icons; 240 unique URLs HEAD-verified 200 + image/*. Support tier II/III
  reuse tier I art where wiki has no tier file. Missing icons are mostly
  1.0-new skills (Blade of Night, Shadow Assault/Extraction, Eclipse,
  Grim Bargain, companions) — re-run tools/fetch_build_icons.py later.

## 2026-12-19 — tree target audit
- Cyclone Master at Arms: ConquestCapped (updated Dec 16) + Metaroad list
  Remorseless/Ricochet in levels 1-23 while stating the goal as Overwhelm/
  two-handed damage; official tree stats: Remorseless = 15% projectile
  damage + 30% stun buildup within 2m +5 Str/Dex, Ricochet = 15% projectile
  damage + projectile chain from terrain (leaf). Neither is on the shortest
  path to Feel no Pain/Overwhelm/Devastation; Ronarray (via ARPGDB) and
  RaidDex early notables omit both. Removed from recommended tree as a
  labelled deviation; west melee path instead.
- Crossbows count as two-handed weapons, so Overwhelm is core on
  crossbow-tactician/permafrost-witchhunter (labelled in data).
- Sweep (official node stats vs archetype, all 20 builds): removed
  minion-spirit-walker Honed Instincts/Heavy Ammunition/Careful Aim
  (crossbow leveling phase, respec at 22), minion-infernalist Raw Power/
  Empowering Remains (campaign spell, guide says drop), entangle-oracle
  Behemoth/Captivating Companionship (keyword-derived slam/companion),
  ci-dagger Sharpened Storm (projectile doubling, not in snapshot totals).
  Mixed/optional remainder labelled role+note; regression test added.

## 2026-12-19 — Resistance guide research
- Penalty steps corroborated across PoE2 Wiki Resistance, ConquestCapped
  resistances (1.0 game data, updated 13 Dec), RaidDex resistances (1.0),
  ExileDB (game files, updated 17 Dec): Act1 0, Act2 -10 (area 16),
  Act3 -20 (33), Act4 -30 (45), Act5 -40 (54), Act6 -50 (60), maps -60 (65).
  Penalty follows area level (late Act3 area45 already -30; late Act5
  area60 already -50). GGG 1.0 notes never published Act5-6 steps, so those
  two are labelled "reported" in UI; older poe2source/Smaw pages still flag
  them unpublished — dispute noted, not hidden.
- Cap 75% default all four, hard ceiling 90%; chaos no penalty, double ES
  drain, poison bypasses ES. Campaign rewards +10% cold/lightning/fire
  Acts1-3, Act4 tattoos +5% each (or attribute); Vorana's Boon +5% all
  elemental reported by RaidDex only — flagged.
- Sources ranked: gear suffixes/ring implicits (Ruby/Sapphire/Topaz
  +20-30%, Prismatic +7-10% all, Amethyst chaos +7-13%, single suffix to
  +45% ilvl82, all-elemental ring +15-16% ilvl68 / amulet +17-18% ilvl80,
  chaos to +27%), campaign rewards, armour runes (+10/+14/+18/+22%),
  essences Insulation/Thawing/Grounding/Ruin guaranteed values, trade
  (life+double resist, exact-gap minimums), tree/ascendancy filler,
  sceptre Purity/Impurity auras, charms +25% on hit. No vendor recipe or
  resistance flask verified — stated as such.
- Checkpoints: ~30% sheet floor campaign + cap before first Waystone
  (ConquestCapped guide-sourced); chaos ~30% early maps community target.
  Boss elements: Geonor cold, Jamanra lightning, Doryani all, Tavakai
  phys/fire/cold, Lumerius phys/lightning/fire, Beast mixed (RaidDex).
- Sulphite Potion remains disputed, excluded. Icons 27/27 HEAD-verified.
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
- 2026-12-20 support rules verified (Jack told wrongly in chat that a
  support can't repeat across skills; Life Drain called leech): duplicate
  normal supports allowed across skills since 0.3.0 (Rapid Attacks I on
  both Charged Slash + Bloodied Blade per Ronarray/ARPGDB staging);
  exceptions same category/family per skill, Lineage 1 copy/character,
  flat-Spirit-reservation 1 copy/rank; missing attribute capacity
  disables only that support. Normal support cost multiplier does not
  raise Spirit reservation (Herald 30); flat-Spirit supports (Precision,
  Deadly Herald, Clarity, Herbalism) add on top. Life Drain: recover 12%
  max Life over 4s when supported skill culls — not leech, not a Hiltless
  sustain fix. Weapon-set-3 UI steps added to Cyclone leveling (Manifold
  Master set III; inventory I numerals; skills G checkboxes; auto-swap;
  X cycles). tools/fix_support_weaponset.py, tests 31/31. Not pushed.
- 2026-12-21 Eviscerate Master at Arms: RaidDex guide, KeenGamer supports, Mobalytics Definitiv variant. Engage lvl16 max, two Greentusks, swap at 41.
- 2026-12-21 Oil Grenade Gemling: VietRPG Dec 20 (ladder Dec 19, 5,792 Gemlings lvl85+ Oil Grenade = 82%), josiahyeet Incendiary Gemling Mobalytics Dec 16, Metaroad Dec 15. Pre-66 stages VietRPG plan, labelled.
