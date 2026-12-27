# Research Track C — Visual League Trees (Temple / Breach / Delirium)

PoE2 patch 1.0.1, December 2026. Researched 2026-12-27.
Goal: render the exact in-game shape of the Fate of the Vaal (Temple), Breach, and
Delirium Atlas league trees — no invented approximation.

## Coverage

- **Exact layout data (node coordinates + connections + names + stats + icon paths): 3/3 trees.**
  All three live in one current JSON file (ExileData `Atlas.json`, game version
  1.0.1.2.2). See "Shared exact-data source" below.
- **Fully render-ready with no extra joins: 0/3.** The JSON does not contain
  multi-choice option names/effects, unlock requirements, or actual image files
  (only `.dds` art paths), and the curved-connector (`splines`) formula is not
  verified. Those need the joins/validations listed under "Implementation notes".
- No shape in this note is faked: every count below is cross-checked across at
  least two independent sources, and anything not directly inspected is labelled
  inferred.

## Shared exact-data source (all three trees)

**ExileData Atlas JSON** — client-derived community export, current for 1.0.1:

- Manifest: https://data.exiledata.dev/poe2/latest/manifest.json
- Atlas file: https://data.exiledata.dev/poe2/latest/passive_skill_trees/Atlas.json
- Docs: https://docs.exiledata.dev/file-map

Manifest observed 2026-12-27:

- `gameVersion`: `1.0.1.2.2`
- `generatedAt`: `2026-12-24T05:41:06.775Z`
- `passive_skill_trees/Atlas.json`: 420,023 bytes,
  sha256 `e0a31d0bc17d0639fff62c9579f6785c8a2b0845ed420a3035b06747886a14a9`
- Minified twin: `passive_skill_trees/Atlas.min.json`, 287,181 bytes,
  sha256 `8027109336bffbbe96433c80291f0dde72bd81febe3c0fdf3ef507f51215bf5b`
- Manifest `records: 7` for this file is a top-level record count, **not** a node
  count — do not present it as one.

### Format / fields (verified by direct inspection of the file)

Top-level keys: `art`, `groups`, `orbit_radii`, `passives`, `roots`
(`roots` exists; its contents were not read — a later fetch hit HTTP 429 and was
not retried).

- `groups[]` — layout layer. Sampled entries each contain:
  - `flag`
  - `x`, `y` — floats (the coordinate)
  - `passives[]` — sampled as exactly one passive per group, each with:
    - `hash` — joins to `passives[hash]`
    - `connections[]` — target passive hashes (the edges)
    - `splines[]` — integer array parallel to `connections[]`, sampled values
      −8…6 (curved-edge encoding; exact formula not verified)
    - `position_clockwise` — sampled `0`
    - `radius` — sampled `0`
- `orbit_radii`: `[0, 82, 162, 335, 493, 662, 846, 251, 1080, 1332]`
- `passives` — object keyed by hash string. Sampled fields:
  - `atlas_group`, `hash`, `id` (internal ID, e.g. `AtlasBreachNotable15`), `name`
  - `atlas_subtree` — absent on sampled core nodes, present on league nodes:
    - `id`: `Breach` / `Delirium` / `Incursion` (Temple's internal name)
    - `background`: subtree background art path
    - `image`: starting-point art path
    - `counter: {x, y}`, `illustration: {x, y}` — art offsets
  - `icon` — `.dds` art path, e.g.
    `Art/2DArt/SkillIcons/passives/AtlasTrees/BreachNotable1.dds`
  - `stat_text[]` — rendered text with markup, e.g. `[ContainsBreach|Breaches]`
  - `stats` — raw stat IDs/values; `flavour_text`, `reminder_text`
  - flags: `is_atlas_root`, `is_notable`, `is_keystone`, `is_multiple_choice`,
    `is_multiple_choice_option`, `is_free`, `is_icon_only`, `is_jewel_socket`,
    `is_attribute`, `is_ascendancy_starting_node`
  - `skill_points`, `weapon_set_points`
- `art` — frame/background art paths (paths only, not image files), e.g.
  `group_bg_large_normal`, `keystone_frame.{allocatable,allocated,unallocated}`,
  `notable_frame.…`, `passive_frame.…`, with paths like
  `Art/2DArt/UIImages/InGame/AtlasScreen/AtlasPassiveSkillScreenKeystoneFrameActive`.

### What the JSON does NOT contain (verified gaps)

- **Choice variants:** searching the file for `variant` returned no matches.
  Sampled choice/keystone passives have `is_keystone: true`,
  `is_multiple_choice: false`, `is_multiple_choice_option: false`, and generic or
  dummy stat text. Option names/effects must come from a separate source
  (client `PassiveSkillVariants` table per the pobrs issue below; poe2ref and
  Lockit list them per node).
- **Unlock requirements** ("Requires defeating Atziri", etc.) are not in sampled
  passive entries. Loyd.gg lists them; join from there or another current source.
- **Image files:** icons, frames, and backgrounds are `.dds` paths only.
- **Spline semantics:** `splines[]` presumably encodes curved connectors, but the
  rendering formula was not verified. Straight lines between exact coordinates
  preserve node shape and connections but may not match in-game curves exactly —
  label that limitation if shipped that way; do not invent a curve formula.

### Count reconciliation (why sources seem to disagree)

All counts reconcile once roots, free nodes, and small-node grouping are separated:

- **281 total placements including 7 roots** (core 81 = 75 point nodes + 5 free
  unique-map nodes + 1 root; Ritual 37; Temple/Incursion 37; Abyss 36; Breach 33;
  Delirium 32; Expedition 25).
- **274 non-root passives** = 80 core placements (incl. 5 free) + 194 league point
  nodes. League point totals: Breach 32, Delirium 31, Temple 36, Ritual 36,
  Abyss 35, Expedition 24.
- poe2k summary: 281 distinct passives/placements, 300 connections, 125 notables,
  47 choices, 102 small passives (125 + 47 + 102 = 274 non-root; +7 roots = 281).
  The 300-connection figure is a useful validation target when parsing edges.
- ExileDB: 281 nodes in seven parts, main tree 81, Ritual and Incursion 37 each,
  Expedition 25. Ninth Sky planner: 274 nodes (80 main + 194 league).
- Lockit (0.5.5.10 → 1.0.0.2, by passive ID): league subtree passive counts
  unchanged (Breach 32, Delirium 31, Incursion 36); each league subtree sits in a
  new place on screen. Do not claim layouts are byte-identical to 0.5 without
  parsing coordinates; use the 1.0.1.2.2 file as the coordinate source.
- No layout change in 1.0.1 was found in checked patch summaries, but absence of a
  reported change is not proof coordinates are unchanged from 1.0.0.2.

### Other sources checked

- **GGG exports:** no GGG PoE2 Atlas tree export exists. GitHub issue
  https://github.com/myang3577/pobrs/issues/621 (client build 334416) states GGG
  publishes no PoE2 Atlas export and the official site has no PoE2 Atlas link;
  data comes from local client files (`metadata/atlasskillgraphs/atlasskillgraph.psg`,
  `PassiveSkills`, `AtlasPassiveSkillSubTrees`, `PassiveSkillVariants`,
  `AtlasClassPassiveClasses`, `AtlasClassPassives`, `atlas_stat_descriptions.csd`):
  7 trees, 281 nodes, core root hash 25703, 47 choice keystones, 5 free nodes.
  `grindinggear/poe2-skilltree-export` is the character tree only (already used by
  `tools/build_tree_data.py`); `atlastree-export` is PoE1. Exact Atlas shape must
  come from client-derived community exports (ExileData / RePoE-fork / poe2db).
- **poe2db:** Atlas planner https://poe2db.tw/us/atlas-skill-tree/ is JS-driven;
  text fetch exposed almost no tree content. A secondary skill summary
  (https://skillmd.com/skills/853948826-bit/poe2-atlas-tree) claims its data file
  pattern is `https://poe2db.tw/data/atlas-skill-tree/<version>/data_us.json` with
  reduced fields (id, name, type, text, connections — no coordinates) and 282
  nodes; the exact `<version>` segment was not resolved here, and 282 conflicts
  with the reconciled 281 — do not use either claim without inspecting the file.
  Passive list https://poe2db.tw/us/Atlas_passive_skill exposed icon image URLs on
  the pattern
  `https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/passives/AtlasTrees/<IconName>.webp`.
  Version page: https://poe2db.tw/Version_1.0.1
- **RePoE-fork / GitHub:** upstream https://repoe-fork.github.io/poe2/ ;
  https://github.com/juddisjudd/atlas.exilecompass.com shows the pipeline
  (repoe-fork export → `data/Atlas.json` → `data/data_us.json` → baked
  `src/lib/atlas/tree.json`) but its snippet claimed 509 nodes — stale/pre-1.0,
  do not use for 1.0.1 shape or counts.
  https://github.com/juddisjudd/ggpk-explorer renders atlas graphs from GGPK with
  subtree art and can export GGG-style `data.json` + WebP sprite sheets — a possible
  route to exact art/frames. It was not run (read-only research rule).
- **Planners / node databases (cross-checks, no raw coordinates exposed):**
  - Loyd.gg https://loyd.gg/en/poe2/atlasbaum-knoten — names, effects, subtree,
    unlock requirements, small-node quantities. Note: it claims tree assignment is
    derived from icons because GGG does not list it; ExileData does include
    `atlas_subtree.id`, so that limitation is source-specific.
  - Lockit https://lockit.gg/poe2/maps/atlas-tree/ — version diff by passive ID,
    choice options.
  - Poe2ref https://poe2ref.com/atlas/passives — per-node pages with subtree,
    point cost from start, choice variants as separate entries. Useful to validate
    connections/path costs and variants, not coordinates.
  - Poe2k https://poe2k.com/db/passives/atlas — counts above.
  - ExileDB https://exiledb.com/atlas — 281 nodes, seven parts.
  - Ninth Sky https://ninthskygames.com/en/poe2/atlas-tree — 274 non-root nodes.
  - PoE Atlas Planner https://poeatlasplanner.com/poe2/atlas-tree — tree data
    1.0.0.2, sources ExileData manifest + poe2db. (Its older ExileData file link
    404s; use the current manifest instead.)
  - Path of Muffins https://pathofmuffins.com/atlas/passives — 274 passives, names/effects.
- **Mobalytics:** only an endgame progression guide found
  (https://mobalytics.gg/poe-2/guides/endgame-progression-asmodeus); no coordinate
  data, and its snippet's "Atziri gives 6 Temple points" is outdated (3 in 1.0).
- **Wiki:** https://www.poe2wiki.net/wiki/Version_1.0.1 for patch-note confirmation;
  no coordinate data. Fextralife
  https://pathofexile2.wiki.fextralife.com/Atlas_Passive_Skills is stale
  (pre-launch tables, "screenshots/point caps to be updated after launch") — do not
  use for 1.0.1 shape/counts.

---

## 1. Fate of the Vaal / Temple (internal subtree ID: `Incursion`)

| Item | Value |
|---|---|
| Exact-data source | ExileData `Atlas.json` (above), filter `atlas_subtree.id == "Incursion"` |
| Format / fields | Shared format above; subtree art: background `Art/2DArt/UIImages/InGame/AtlasScreen/PrecursorTheme/IncursionSubTreeBG`, starting image `…/StartingPointIncursionActive`, counter `{x: 0, y: 300}`, illustration `{x: 0, y: -650}` |
| Node / point count | **36 allocatable point nodes + 1 root = 37 placements** |
| Coordinates | **Yes** — `groups[].x/y` (validate radius/position, see Implementation notes) |
| Connections | **Yes** — `groups[].passives[].connections[]` + `splines[]` |
| Icons | **Path yes, image file no** — `icon` `.dds` path per node; poe2db CDN `.webp` mapping inferred, verify per node |

Composition: 17 notables + 1 choice/keystone (**Atziri's Assets**) + 18 small
nodes (**Reduced Destabilization** ×18, each 1% reduced Temple Destabilisation)
= 36.

Named nodes (18 including the choice): The Lost Architect, Efficient Arteries,
Riches of the Empire, Loyal Gatekeepers, Offerings to the Queen, Military
Reinforcements, Bloodrite Vestments, Atziri's Assets (choice), Expanded Designs,
Royal Prerogative, Protected Treasures, Secrets of the Ancients, Transcendent
Progress, Power Relays, Xipocado's Machinations, Stolen Authority, Training and
Preparation, Patrolling Legions.

Sample exact nodes verified in the JSON:

- Stolen Authority — hash 50623, id `AtlasIncursionNotable2`, notable, icon
  `Art/2DArt/SkillIcons/passives/AtlasTrees/AlvaNode.dds`, 35% increased Medallions found.
- The Lost Architect — hash 1126, id `AtlasIncursionNotable19`, icon
  `…/AtlasTrees/DisablingMasterAlva.dds`.
- Xipocado's Machinations — hash 2270, id `AtlasIncursionNotable3`, icon
  `…/AtlasTrees/AlvaNotable4.dds`.
- Root hash was not read (see `roots` gap); find it in the parse via
  `is_atlas_root` within the Incursion subtree.

Unlock requirements (Loyd.gg, not in Atlas.json): The Lost Architect, Riches of
the Empire, Bloodrite Vestments, Atziri's Assets — requires defeating Atziri;
Royal Prerogative, Secrets of the Ancients — requires defeating the Architect.

Recommended allocation order (from existing draft
`~/workspace/poe2-research-platform/endgame-guides-draft.md` — the site's current
recommendation, not re-derived here):

1. Reduced Destabilization small nodes first, until at least about 10% total
2. Stolen Authority
3. Offerings to the Queen and remaining destabilisation smalls
4. Training and Preparation
5. Military Reinforcements, Protected Treasures, Expanded Designs
6. Secrets of the Ancients — check tooltip first (1.0.1/Hotfix 5 conflict below);
   draft warns a biome-room node can be a trap and spent points cannot be undone
7. Royal Prerogative, then Riches of the Empire
8. Atziri's Assets — choose Temple Currency/Wealth for steady value
9. Bloodrite Vestments for specialised builds
10. The Lost Architect and difficulty nodes last

Gaps / conflicts:

- Draft recorded a count conflict (36 vs 24 vs 18). Resolution: 36 point nodes,
  18 named notable/choice nodes, 37 placements including root. "24" appears to be
  a different/incomplete counting method — do not use it for rendering.
- Loyd.gg quirk: its Temple section lists 18 entries where one is the grouped
  small-node type, and Patrolling Legions appears at the end of its Core section
  while marked `SubTree: Incursion`. Correct reconciliation is as above.
- **Secrets of the Ancients, 1.0.1:** patch 1.0.1 (2026-12-23) added "each
  Terraforming Research Room from defeating the Architect allows placement of an
  additional Restricted Room"; Hotfix 5 (2026-12-25 in several summaries)
  temporarily disabled that new effect. The ExileData file is game version
  1.0.1.2.2 generated 2026-12-24; whether its stat text includes the added/disabled
  effect was not checked. Loyd text only says it adds Terraforming Research
  Restricted Rooms which add Biome Bonuses. Do not claim the extra-room effect is
  currently active without a fresh check.
- Atziri's Assets choice options are not in Atlas.json; join variant data before
  writing its tooltip.

## 2. Breach

| Item | Value |
|---|---|
| Exact-data source | ExileData `Atlas.json` (above), filter `atlas_subtree.id == "Breach"` |
| Format / fields | Shared format above; subtree art: background `Art/2DArt/UIImages/InGame/AtlasScreen/PrecursorTheme/BreachSubTreeBG`, starting image `…/StartingPointBreachActive`, counter `{x: 0, y: 250}`, illustration `{x: 0, y: -710}` |
| Node / point count | **32 allocatable point nodes + 1 root = 33 placements** |
| Coordinates | **Yes** — `groups[].x/y` (validate radius/position) |
| Connections | **Yes** — `connections[]` + `splines[]` |
| Icons | **Path yes, image file no** — `.dds` path per node; CDN `.webp` inferred |

Composition: 12 notables + 4 choice/keystones + 16 small nodes
(**Hiveblood Quantity** ×8 at 5% increased Quantity of Hiveblood found each;
**Wombgift Quantity** ×8 at 5% increased Quantity of Wombgifts found each) = 32.

Choice/keystones: Breeding Program, Sole Purpose, Shape the Chains, Tear Open the Rift.

Notables: Moment of Risk, Reality Wound, Provoke the Swarm, Diverse Control,
Flesh Flower, Study the Chains, Frantic Invasion, Swelling Hives, Exquisite
Design, Essence Transference, Growing Wealth, Reactive Hiveseeding.

Sample exact nodes verified in the JSON:

- Root — hash 5477, id `AtlasBreachStart`, `is_atlas_root: true`, name empty,
  icon `Art/2DArt/SkillIcons/passives/MasteryBlank.dds`.
- Moment of Risk — hash 53394, id `AtlasBreachNotable15`, notable, icon
  `…/AtlasTrees/BreachNotable1.dds`; stats include 2 additional Rare Monsters on
  stabilisation and 5% Wombgift level-up chance per explicit map modifier.
- Hiveblood Quantity sample — hash 52664, id `AtlasBreachSmall14`, icon
  `…/AtlasTrees/BreachNodeChaos.dds`, 5% increased Quantity of Hiveblood found.

Unlock requirements (Loyd.gg): Sole Purpose, Tear Open the Rift — requires
defeating Breach Pinnacle Boss; Provoke the Swarm, Swelling Hives, Reactive
Hiveseeding — requires revealing a Breach Stronghold; Flesh Flower — requires
defeating Vruun.

Choice options (separate variant data; examples verified via poe2ref/Lockit
snippets): Breeding Program options include Lavish Fruit, Ornate Fruit, Banded
Fruit, Signet Fruit, each 100% increased chance to find that Wombgift type (draft
recommends Lavish). Shape the Chains draft options include Grow Quantity (+15%
pack size) and Empower Rares (+30% Rare effectiveness); full option list not
verified in this track. Poe2ref path-cost example: Breeding Program is 2 points
from Breach start — connections/root pathing can be derived and spot-checked this way.

Recommended allocation order (existing draft; draft context: Breach is "short
doses only" for Jack — GPU/chaos risk, one tablet, never triple-stacked; Xesht
entry item conflicts across versions, verify in game before buying a key):

1. Moment of Risk
2. Reality Wound
3. Breeding Program — Lavish Wombgifts
4. Shape the Chains — start Grow Quantity or the easier option; Empower Rares
   only when rares die quickly
5. Essence Transference
6. Sole Purpose and Hive branch only if Hive escort content is enjoyed
7. Growing Wealth, Exquisite Design, Diverse Control
8. Tear Open the Rift last

Gaps / conflicts: choice option lists for Sole Purpose and Tear Open the Rift not
verified here; Shape the Chains full option list not verified. Other current
guides order Shape the Chains' Empower Rares much earlier — that is a
recommendation difference, not a data conflict; the draft order above is kept as
the site's standing recommendation.

## 3. Delirium

| Item | Value |
|---|---|
| Exact-data source | ExileData `Atlas.json` (above), filter `atlas_subtree.id == "Delirium"` |
| Format / fields | Shared format above; subtree art: background `Art/2DArt/UIImages/InGame/AtlasScreen/PrecursorTheme/DeliriumSubTreeBG`, starting image `…/StartingPointDeliriumActive`, counter `{x: 0, y: 250}`, illustration `{x: 0, y: -730}` |
| Node / point count | **31 allocatable point nodes + 1 root = 32 placements** |
| Coordinates | **Yes** — `groups[].x/y` (validate radius/position) |
| Connections | **Yes** — `connections[]` + `splines[]` |
| Icons | **Path yes, image file no** — `.dds` path per node; CDN `.webp` inferred |

Composition: 14 notables + 1 choice/keystone (**Recurring Nightmares**) + 16 small
nodes (**Grand Mirror Chance** ×16, each 5% increased chance for a Grand Mirror to
appear on a nearby Map when Map Bosses are slain within Fog) = 31.

Notables: You can't scare me anymore!; I know your childhood fears...; Are you
sure you want to do that?; There's nowhere to hide...; You thought you were free?;
I see your true nature now!; Is this about me... or you?; I'm not alone anymore!;
These demons are all your own...; Get out of my head!; Come on! Face me!; You
can't just wake up from this one.; Is that the best you've got?!; The mirrors...
the mirrors!

Sample exact nodes verified in the JSON:

- Recurring Nightmares — hash 21420, id `AtlasDeliriumNotable10`,
  `is_keystone: true`, icon `…/AtlasTrees/DeliriumNotable5.dds`; stat text is only
  the generic fog-spread adjustment and the raw stat is a dummy display stat —
  choice options are not in this entry.
- Come on! Face me! — hash 2311, id `AtlasDeliriumNotable5`, icon
  `…/AtlasTrees/DeliriumNotable3.dds`.
- Grand Mirror Chance samples — hashes 10544 (`AtlasDeliriumSmall16`), 10793
  (`AtlasDeliriumSmall14__`), 22753 (`AtlasDeliriumSmall18`), 55157
  (`AtlasDeliriumSmall6_`), icon `…/AtlasTrees/DeliriumNode1.dds`.
- Root hash was not read; find it in the parse via `is_atlas_root`.

Unlock requirements (Loyd.gg): You can't scare me anymore!, Are you sure you want
to do that?, I see your true nature now!, Is that the best you've got?! — requires
activating a Grand Mirror; You thought you were free?, Is this about me... or
you? — requires completing a Simulacrum; Recurring Nightmares — requires defeating
Delirium Pinnacle Boss.

Path-cost spot checks (poe2ref): Recurring Nightmares costs 4 points from Delirium
start (start itself free), chain Grand Mirror Chance → Come on! Face me! → Grand
Mirror Chance → Recurring Nightmares; Are you sure you want to do that? 4 points;
Come on! Face me! 2 points. Use these to validate the parsed graph.

Recommended allocation order (existing draft; draft context: Delirium tablets
should be sold for now — worst relax/GPU profile for Jack):

1. You can't scare me anymore!
2. Is this about me... or you?
3. I see your true nature now!
4. Recurring Nightmares — last, when fog maps are already comfortable

Gaps / conflicts:

- Recurring Nightmares options: poe2ref snippet lists "Always Different" (fog
  spread chance effects) and "Always the Same" (fog spreads to +4 Maps); some
  older/guide text instead describes a +30% additional Deliriousness option. Do
  not merge these without checking current variant data.
- Come on! Face me! effect text differs between poe2ref and Atlas.json snippets
  seen in this track; trust the 1.0.1.2.2 JSON `stat_text` at parse time and
  re-check poe2ref freshness before quoting it.
- Raven Trickster point reward conflicts in draft sources (2 vs 3; draft uses 3).
  This does not affect tree shape/count.

---

## Verified vs inferred

**Verified (directly inspected or cross-checked across independent sources):**

- ExileData manifest + `Atlas.json` exist, are current to game version 1.0.1.2.2
  (generated 2026-12-24), and contain groups with x/y, passive hashes, connections,
  splines, names, internal IDs, subtree IDs, stats/stat text, icon `.dds` paths,
  and frame/background art paths.
- Breach root hash 5477 and the sample nodes listed per tree.
- Counts reconcile to Temple 36+root, Breach 32+root, Delirium 31+root, with the
  named-node lists and small-node quantities above.
- GGG publishes no PoE2 Atlas export (pobrs issue); the character-tree export is a
  separate thing and does not cover these trees.
- poe2db has an Atlas planner and CDN WebP icons, but its exact data-file version
  path was not resolved and its fetched planner text exposed no coordinates.
- Choice variants and unlock requirements are absent from sampled Atlas.json
  entries; separate joins are required for complete tooltips.

**Inferred (label as such until the implementer parses/validates):**

- Every group holds exactly one passive at `radius: 0` / `position_clockwise: 0`,
  making group x/y the exact node coordinate. Sampled groups consistently did;
  the full file was not parsed in this research. If any group has radius > 0, node
  position must be computed from `orbit_radii[radius]` and `position_clockwise` —
  that formula was not verified for the Atlas tree here.
- Connections may be stored on one end only and need symmetrisation for rendering
  and pathfinding (documented for ExileData's Default tree; Atlas-specific full
  verification not done). Validate against poe2k's 300-connection total and the
  poe2ref path-cost spot checks.
- `splines[]` encodes curved-connector shape parallel to `connections[]`; exact
  rendering formula unverified.
- poe2db CDN icon URL = `https://cdn.poe2db.tw/image/` + Atlas.json icon path with
  `.dds` replaced by `.webp`. Filename matches were observed (e.g.
  `BreachNotable1.webp`, `DeliriumNotable5.webp`, `DeliriumNode1.webp`,
  `BreachNodeChaos.webp`, `AlvaNode.webp`, `DisablingMasterAlva.webp`,
  `AlvaNotable4.webp` in the poe2db image list), but every node-to-CDN mapping was
  not individually verified. Per project art rules, hotlink real icons with
  attribution/disclaimer; do not bundle binary art.
- Subtree `background`/`illustration`/`counter` offsets position background art
  relative to the subtree, but exact anchor/scale/rotation rules were not verified.
- Delirium and Incursion roots follow the Breach pattern (`is_atlas_root`,
  `Atlas<Subtree>Start`-style ID); only Breach's root was directly read.

## Implementation notes (exact rendering, no faked shape)

1. Fetch the manifest first, pin `gameVersion` + sha256, then parse `Atlas.json`
   (or `Atlas.min.json`). Re-pin on each game patch; do not hard-code coordinates
   by hand.
2. Select passives by `atlas_subtree.id` (`Incursion` = Temple, `Breach`,
   `Delirium`); join `groups[].passives[].hash` → `passives[hash]` for name/stats/icon.
3. Validate every group: exactly one passive, `radius`, `position_clockwise`.
   Only then treat group x/y as node x/y. Report any group that breaks the pattern
   instead of silently approximating.
4. Build edges from `connections[]`, symmetrise, dedupe; validate totals
   (281 placements, ~300 connections) and per-tree counts (37/33/32 placements),
   plus poe2ref path costs (e.g. Recurring Nightmares = 4 from Delirium start,
   Breeding Program = 2 from Breach start).
5. Identify roots via `is_atlas_root`; render the root as the starting socket,
   not as a point node.
6. Join choice variants and unlock requirements from a separate current source
   (poe2ref/Lockit/Loyd, or client `PassiveSkillVariants` via a game-data export)
   before writing choice/keystone tooltips. Flag Secrets of the Ancients'
   1.0.1/Hotfix 5 status at build time.
7. Map `.dds` icon paths to poe2db CDN `.webp` only after per-node checks, with
   attribution/disclaimer. Frame/background art has no verified CDN source yet —
   either find one, use the ggpk-explorer export route, or draw original frames
   around exact positions and say so.
8. Do not fake curved connectors: either decode `splines[]` semantics from a
   verified source, or draw straight connectors between exact coordinates and
   label that limitation. Node positions and connections stay exact either way.

## Source URLs (verbatim)

- https://data.exiledata.dev/poe2/latest/manifest.json
- https://data.exiledata.dev/poe2/latest/passive_skill_trees/Atlas.json
- https://docs.exiledata.dev/file-map
- https://poe2db.tw/us/atlas-skill-tree/
- https://poe2db.tw/us/Atlas_passive_skill
- https://poe2db.tw/Version_1.0.1
- https://github.com/myang3577/pobrs/issues/621
- https://github.com/juddisjudd/atlas.exilecompass.com
- https://github.com/juddisjudd/ggpk-explorer
- https://repoe-fork.github.io/poe2/
- https://loyd.gg/en/poe2/atlasbaum-knoten
- https://lockit.gg/poe2/maps/atlas-tree/
- https://poe2ref.com/atlas/passives
- https://poe2ref.com/atlas/passives/recurring-nightmares
- https://poe2k.com/db/passives/atlas
- https://exiledb.com/atlas
- https://ninthskygames.com/en/poe2/atlas-tree
- https://poeatlasplanner.com/poe2/atlas-tree
- https://pathofmuffins.com/atlas/passives
- https://mobalytics.gg/poe-2/guides/endgame-progression-asmodeus
- https://www.poe2wiki.net/wiki/Version_1.0.1
- https://pathofexile2.wiki.fextralife.com/Atlas_Passive_Skills
- https://skillmd.com/skills/853948826-bit/poe2-atlas-tree
