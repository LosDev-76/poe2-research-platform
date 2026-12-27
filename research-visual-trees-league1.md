# Visual Endgame Trees — Research Track B: Expedition, Ritual, Abyss

Patch 1.0.1, Dec 2026. Goal: exact in-game shape (node x/y, connections, names, stats, icons), no faked layout.
Draft order source: `endgame-guides-draft.md` (Expedition first league tree, Abyss second, Ritual when it appears).

## Coverage

**Success 3/3 trees** for exact layout data (coordinates + connections + names + stats + icon paths) from one current game-file export.
Partial: choice-node option lists and unlock-gate text are NOT in that file (see Gaps). Icon image files are not in that file either — only `.dds` paths; rendered WebP icons exist on poe2db's CDN.

## The exact-data source (all three trees)

- **ExileData Atlas export, game version 1.0.1.2.2** (generated 2026-12-24, latest poe2 dataset on 2026-12-27):
  - Index: https://data.exiledata.dev/index.json — poe2 latest `1.0.1.2.2`, also `1.0.1.2`; only the two newest patches are kept, older pinned files 404 (verified: the 1.0.0.2.6 Atlas file linked by poeatlasplanner.com/about now returns 404).
  - Manifest: https://data.exiledata.dev/poe2/1.0.1.2.2/manifest.json — `passive_skill_trees/Atlas.json`, 420,023 bytes, sha256 `e0a31d0bc17d0639fff62c9579f6785c8a2b0845ed420a3035b06747886a14a9`, min version 287,181 bytes. Folder described as "Passive and atlas trees, one file per tree." Tools: ggpkExplorer v1.18.3 + dat-schema — i.e. extracted from the game client, not hand-drawn.
  - File: https://data.exiledata.dev/poe2/1.0.1.2.2/passive_skill_trees/Atlas.json (also `Atlas.min.json`; `latest` can replace the patch segment per https://docs.exiledata.dev/downloads, but pin the version for reproducibility).
- **Format / fields (verified by reading the file):**
  - Top level: `art`, `groups`, `passives`, `roots`, `skills_per_orbit`, `title` ("Atlas Skills").
  - `groups[]`: `{flag, x, y, passives: [{hash, connections: [hash...], position_clockwise, radius, splines: [int...]}]}` — group centre coordinates are floats (e.g. x -4491.1748046875, y -5527.65478515625); `splines` carries the curved-connector shape per connection.
  - `passives`: object keyed by hash string, 281 entries. Each: `atlas_group`, `atlas_subtree {id, background, image, counter {x,y}, illustration {x,y}}` (absent for core nodes), `hash`, `icon` (`.dds` path), `id` (e.g. `AtlasExpeditionNotable3_`), `is_atlas_root`, `is_free`, `is_keystone`, `is_multiple_choice`, `is_multiple_choice_option`, `is_notable`, `name`, `reminder_text`, `skill_points`, `stat_text[]` (with `[Tag|Display]` markup), `stats {stat_id: value}`, `flavour_text`, `weapon_set_points`.
  - `roots`: `[25703, 18887, 5477, 30679, 63227, 14255, 25844]` — 7 roots (core + 6 league). Core root 25703 confirmed by pobrs issue below; which of the other six belongs to which league tree must be read from each root's `atlas_subtree.id` at bake time, not assumed.
  - `art`: frame/background paths per node type (keystone/notable/passive frames, group backgrounds, glow) — paths only, no images.
- **Render recipe (inferred from the verified fields, standard GGG tree shape):** filter `passives` by `atlas_subtree.id` (`Expedition` / `Ritual` / `Abyss`), join to `groups[].passives[]` on `hash`, place node at group `x/y` offset by its `radius` + `position_clockwise` (sampled groups are single-node with radius 0 — check the radius distribution when baking; do not assume all zero), draw `connections` as edges using `splines` for curvature. Subtree `background`/`image`/`counter`/`illustration` give the in-game backdrop and starting-point art placement.

## Why not the other named sources

- **GGG exports:** GGG publishes NO PoE2 Atlas export. Verified: pobrs issue https://github.com/myang3577/pobrs/issues/621 (2026-12-21, client build 334416): "GGG publishes no PoE 2 Atlas export… data comes from the local client: `metadata/atlasskillgraphs/atlasskillgraph.psg`, `PassiveSkills`, `AtlasPassiveSkillSubTrees`, `PassiveSkillVariants`, `AtlasClassPassiveClasses`, `AtlasClassPassives`, `atlas_stat_descriptions.csd`. 7 separate trees, 281 nodes, 47 choice keystones, 5 FreeAllocate nodes." GGG's GitHub org has `poe2-skilltree-export` (character tree, updated Dec 23 2026) and `atlastree-export` — that one is **Path of Exile 1** Atlas, do not use it for PoE2.
- **poe2db.tw:** https://poe2db.tw/Atlas_passive_skill lists every node with stats, `SubTree:` tag, quantity for smalls, and icon images (CDN WebP, e.g. https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/passives/AtlasTrees/ExpeditionNotable5.webp , `.../RitualNotable4.webp`, `.../AbyssNotable4.webp` — same basenames as the `.dds` paths in Atlas.json). No coordinates/connections on that page. Its planner page https://poe2db.tw/us/atlas-skill-tree/ loads `https://poe2db.tw/data/atlas-skill-tree/<version>/data_us.json` (per https://skillmd.com/skills/853948826-bit/poe2-atlas-tree , read 2026-12-12, game 1.0, 282 nodes vs 538 in 0.5; reduced copy holds id/name/type/text/connections). The exact `<version>` segment was not verified in this track — text fetch of the planner page returns no usable data (JS app). Treat poe2db as the icon + choice-option + gate-text source, ExileData as the shape source.
- **Mobalytics:** guides only, no tree JSON found. Its endgame guide (https://mobalytics.gg/poe-2/guides/endgame-progression-asmodeus) still says Expedition "currently has no passive tree" — stale/conflicting with game data (see Conflicts). A 0.5.5 atlas-tree guide gives Ritual node priority (small Tribute nodes → Tempting Offers → Reborn in Shadow → Magnanimous Offerings → Prayer and Pledge + Royal Tithe → Between Two Worlds + Patient Devotion → Traveller's Woe / Spreading Darkness / Mysterious Rites after pinnacle), useful as order cross-check only.
- **poe2wiki:** https://www.poe2wiki.net/wiki/Expedition , https://www.poe2wiki.net/wiki/Ritual#Ritual_variations — node name/stat tables with per-node reference counts (e.g. Increased Tribute ×18, Logbook Chance variants), no coordinates/connections. Expedition page crawled 2026-12-15 and carries Lua keyword errors; use for names only.
- **GitHub planners (read-only, not run):**
  - https://github.com/juddisjudd/atlas.exilecompass.com — full SVG planner but **509 nodes = pre-1.0 (0.5) tree**; pipeline `repoe-fork export -> data/Atlas.json -> data/data_us.json -> src/lib/atlas/tree.json`, hand-curated `data/selector-options.json`. Shape is stale for 1.0; do not render from it. Its selector-options approach is the model for choice options.
  - RePoE fork: https://repoe-fork.github.io/poe2/base_items/ shows PoE2 version 1.0.1.2.2 (same build as ExileData); `passive_skill_trees/` holds the Atlas tree in GGG-export shape. Equivalent alternative source; ExileData file above was the one actually read and verified field-by-field.
  - lockit.gg https://lockit.gg/poe2/maps/atlas-tree/ — 0.5.5.10 → 1.0.0.2 diff by passive id: league subtrees keep every passive, each sits in a new place on screen, **Abyss also changed its layout**. So even where node sets are unchanged, 0.5 coordinates are wrong for 1.0.

## Per tree

### Expedition — 24 points (25 nodes incl. root)

- Exact-data source: Atlas.json above, `atlas_subtree.id = "Expedition"`, background `Art/2DArt/UIImages/InGame/AtlasScreen/PrecursorTheme/ExpeditionSubTreeBG`, start image `StartingPointExpeditionActive`, counter y 960.
- Node/point count: 24 allocatable = 6 choice keystones + 6 notables + 12 small Logbook Chance (5% increased Quantity of Expedition Logbooks dropped by Runic Monsters each). Named nodes (loyd.gg game-data list, cross-checked against Atlas.json ids): keystones Steady Development, Strategic Advantage, Expanding Territory, Calculated Investment, Double or Nothing, Cultivate the Sea; notables Sown Seeds, Feeling Lucky?, The Quest Continues, Buried Ambition, Face the Past, Gaining Traction.
- Coordinates: **yes** (groups x/y + radius/position_clockwise). Connections: **yes** (hash lists + splines). Icons: **yes as `.dds` paths** (e.g. `ExpeditionNotable2.dds`, `ExpeditionSpawnMissingLife.dds`, `ExpeditionDannig.dds`, smalls `ExpeditionNode1.dds`); rendered WebP on poe2db CDN with same basenames. Names/stats: yes (`name`, `stat_text`, `stats`; choice nodes carry only a dummy selector stat, e.g. `dummy_display_expedition_encounter_bonus_selector`).
- Recommended allocation order (draft, relaxed): 1 Steady Development (extra Explosive early → extra Remnant later) → 2 Strategic Advantage (Impact while tanky, Speed later) → 3 Sown Seeds → 4 Expanding Territory → 5 Feeling Lucky? → 6 Calculated Investment (Power early) → 7 The Quest Continues → 8 Double or Nothing (keep Nothing) → 9 Cultivate the Sea (late/skip). Small Logbook Chance nodes on the path.
- Gaps/conflicts: Mobalytics/Maxroll-derived guides claim no Expedition tree — contradicted by game data (24 nodes) and poe2db; trust game data. Wiki lists Logbook Chance at both 10% and 5% variants — Atlas.json smalls read 5%; verify any 10% node at bake. Boss-point count conflicts in draft (4 vs 5 bosses × 6) — not a shape issue.

### Ritual — 36 points (37 nodes incl. root)

- Exact-data source: Atlas.json above, `atlas_subtree.id = "Ritual"`.
- Node/point count: 36 allocatable = 2 keystones (Traveller's Woe, Invigorated Sacrifices) + 16 notables + 18 small Increased Tribute (5% increased Tribute each). Notables: Patient Devotion, Tempting Offers, Reborn in Shadow, Bring Forth the Unseen, Royal Tithe, Hour of the Nameless, Ongoing Chants, Umbral Gathering, Magnanimous Offerings, Mysterious Rites, Spreading Darkness, Prayer and Pledge, Royal Lenience, Ancient Enmities, Between Two Worlds, From the Mists.
- Coordinates: **yes**. Connections: **yes**. Icons: **yes as `.dds` paths** (e.g. `RitualNode1.dds`, `RitualNotable4.dds`, `RitualReducedCostDeferRewards.dds` on poe2db CDN). Names/stats: yes.
- Recommended allocation order (draft): 1 Patient Devotion + Tempting Offers → 2 Reborn in Shadow → Bring Forth the Unseen → 3 Royal Tithe → 4 Hour of the Nameless → Ongoing Chants (before first Head of the King) → 5 Umbral Gathering → 6 Magnanimous Offerings + Mysterious Rites (post-Bodach) → 7 Traveller's Woe (Tainted) + Invigorated Sacrifices → 8 Spreading Darkness (post-pinnacle), Prayer and Pledge / Royal Tithe finishing. Note draft order vs Mobalytics 0.5.5 order differ in early sequencing; both put Tribute/reroll quality before monster scaling.
- Gaps/conflicts: unlock gates (Rite of the Nameless start for Royal Lenience/Hour of the Nameless/Umbral Gathering/Ongoing Chants/Prayer and Pledge/Royal Tithe; Ritual pinnacle kill for Mysterious Rites/Magnanimous Offerings/Spreading Darkness/Invigorated Sacrifices) appear on poe2db/loyd.gg but were NOT found in Atlas.json (`reminder_text` empty in sampled records) — source gate text from poe2db when rendering tooltips. One farming guide shows a "30/30" full Ritual tree screenshot vs 36 points in game data — unresolved, likely an older/partial count; trust 36.

### Abyss — 35 points (36 nodes incl. root)

- Exact-data source: Atlas.json above, `atlas_subtree.id = "Abyss"`, background `AbyssSubTreeBG`, counter y 300.
- Node/point count: 35 allocatable = 18 named + 17 small Depths Chance (10% increased chance Abysses lead to Abyssal Depths each). Named: keystones/choice Balance of Power, Vile Treasures, Lord of the Pit, and Armaments of Evil (choice since 1.0.1 per RaidDex; loyd.gg 1.0 list still calls it a notable — verify `is_keystone`/`is_multiple_choice` in the 1.0.1.2.2 file at bake); notables Strange Aversions, Rotting Bones, From Below, Dark Depths, Sprawling Rupture, Unholy Influence, Dark Bloodlines, Ghastly Relics, Shadow of Undeath, Close to the Surface, Abyssal Ire, Blessing of the Source, Endless War, Stir the Swarm.
- Coordinates: **yes** — and required: Abyss layout changed in 1.0 (lockit.gg), so no 0.5 planner shape is valid. Connections: **yes**. Icons: **yes as `.dds` paths** (e.g. `AtlassAbyssalNode.dds` for smalls — note double-s spelling in game files, `AbyssNotable*.dds`, `AbyssCrack.dds` on poe2db CDN). Names/stats: yes.
- Recommended allocation order (draft, relaxed): 1 Vile Treasures (Omens) → 2 Balance of Power (Ulaman) → 3 Strange Aversions → 4 From Below + Dark Depths → 5 Sprawling Rupture, Unholy Influence, Dark Bloodlines → 6 Lord of the Pit (Proliferation/extra-Abyss first, avoid Agitation early) → 7 Ghastly Relics / Shadow of Undeath → Abyssal Ire last. Cross-check: raidrelay reports Balance of Power + Vile Treasures cost 8 points together through Strange Aversions and Rotting Bones, Lord of the Pit 4 more past Ghastly Relics — use Atlas.json connections to verify path costs at bake instead of trusting guide arithmetic.
- Gaps/conflicts: gates (Northern/Southern Abyssal Wounds for Armaments of Evil, Blessing of the Source, Shadow of Undeath, Dark Bloodlines, Unholy Influence, Endless War, Stir the Swarm) are on poe2db/loyd.gg, not in Atlas.json. Balance of Power faction pick conflicts across guides (Ulaman currency vs Amanamu Omens) — draft pick is Ulaman; shape unaffected.

## Count reconciliation (verified arithmetic)

274 allocatable passives total (core 80 + Breach 32 + Expedition 24 + Delirium 31 + Ritual 36 + Abyss 35 + Incursion 36, lockit.gg) + 7 roots = **281** (pobrs, ExileDB, and the 281 `passives` entries in Atlas.json). Sources quoting 274 count points, 281 count nodes incl. roots, loyd.gg counts distinct names (Expedition 13, Ritual 19, Abyss 19 — smalls collapsed with a Quantity), skillmd's 282 is off by one vs the file, and 509/538 are the pre-1.0 tree. Draft point totals (24/36/35) match game data.

## Verified vs inferred

- **Verified (read directly):** Atlas.json URL, version, size, sha256, top-level keys, group/passive field names, sample coordinates/connections/splines, subtree ids/backgrounds, icon `.dds` paths, dummy selector stats on choice nodes, roots list, 281 passive entries; poe2db node lists, SubTree tags, quantities, CDN WebP icon URLs; no GGG PoE2 Atlas export (pobrs + GGG org listing); Abyss layout changed in 1.0 and league subtrees moved on screen (lockit.gg); ExileData keeps only two newest patches and the old 1.0.0.2.6 file 404s.
- **Inferred (labelled, check at bake):** node position = group x/y + radius/position_clockwise offset (formula not read from a renderer in this track); root-hash → league mapping for the six non-core roots; Armaments of Evil choice status in 1.0.1.2.2; that poe2db CDN WebP exists for every `.dds` basename (verified for sampled Expedition/Ritual/Abyss icons, not exhaustively).
- **Not found:** choice-node option lists inside Atlas.json (options live in `PassiveSkillVariants` client data / poe2db text / hand-curated selector files); unlock-gate text inside Atlas.json; icon image files inside ExileData (docs: "Item, skill and buff icons from the game files are not published yet"); poe2db `data_us.json` exact version segment.

## Bake checklist for the builder

1. Download Atlas.json 1.0.1.2.2 (pin version + sha256 above; do not use `latest` silently).
2. Filter by `atlas_subtree.id`; join groups on hash; assert counts 25/37/36 nodes incl. root, 24/36/35 allocatable.
3. Verify radius distribution and root mapping from the data; render connections with splines.
4. Icons: map `.dds` basename → poe2db CDN `.webp` (fan-site icon exception already approved for this platform; keep attribution). Assert every node icon resolves — no empty slots.
5. Choice options + gate text: take from poe2db Atlas_passive_skill page per node; mark source in data.
6. Highlight draft allocation order per tree above; path-cost each step from connections and report cumulative points (guide totals conflict).
