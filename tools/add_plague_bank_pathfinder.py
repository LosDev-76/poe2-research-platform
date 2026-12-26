#!/usr/bin/env python3
"""Add Plague Bank Pathfinder (build #28) — ORIGINAL twist, idempotent.

Jack 2026-12-26 tapped "Make an original twist version too" after learning
the Poisonburst guide is a proven-meta synthesis. This is Muse's original
custom design for Jack (like Soul Bank Lich): mechanics individually
verified 2026-12-26 patch 1.0.1 (poe2db/GGG notes/Mobalytics/poe-vault/
poe.ninja), combination UNTESTED as a full character, no DPS claimed.
Identity: NO Herald of Plague, NO Bursting Plague explosion chains.
Bank poison damage in Plague Bearer, cash in with Acidic Concoction
conversion (regular stacks -> Necrotic, outside limit) + Toxic Residue
coating. Preserves Shadow #27 + meta Poisonburst (cross-linked both ways).
Then: python3 research_engine.py export
"""
import copy
import json
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))

W = 'https://www.poe2wiki.net/images/'
NEW_ICONS = {
 'Astral Projection': (W+'d/d3/Astral_Projection_inventory_icon.png',
   'Astral Projection inventory icon.png'),
 'Escape Shot': (W+'5/54/Gas_Arrow_inventory_icon.png',
   'Gas Arrow inventory icon.png (representative; Escape Shot icon not in site set yet)'),
}
for name, (url, src) in NEW_ICONS.items():
    k['gemIcons'].setdefault(name, {'iconUrl': url,
        'iconSource': f'PoE2 Wiki file: {src}'})
GI = k['gemIcons']
def icon(name):
    e = GI[name]
    return {'iconUrl': e['iconUrl'], 'iconSource': e['iconSource']}

# ---- derived tree: same Ranger skeleton as meta, minus Herald node ----
def load_tree():
    payload = ""
    for i in range(1, 40):
        f = ROOT / "assets" / f"tree-{i}.js"
        if not f.exists():
            break
        payload += json.loads(f.read_text(encoding="utf-8").split(".push(", 1)[1].rstrip(");\n"))
    return json.loads(payload)

def build_tree():
    tree = load_tree(); N = tree["nodes"]
    adj = [[] for _ in N]
    for a, b in tree["edges"]:
        adj[a].append(b); adj[b].append(a)
    by_id = {n[0]: i for i, n in enumerate(N)}
    root = next(i for i, n in enumerate(N) if n[3] == 4 and 2 in n[7])
    def allowed(j):
        return N[j][6] < 0 and N[j][3] not in (4, 5, 6, 8)
    def path(alloc, target):
        if target in alloc:
            return []
        prev = {root: -1}; q = deque([root] + list(alloc))
        for s in alloc:
            prev.setdefault(s, -1)
        while q:
            cur = q.popleft()
            if cur == target:
                out = []
                while cur != -1 and cur not in alloc and cur != root:
                    out.append(cur); cur = prev[cur]
                return out[::-1]
            for nb in adj[cur]:
                if nb not in prev and allowed(nb):
                    prev[nb] = cur; q.append(nb)
        return None
    core = [
        (28992, "Honed Instincts: projectile speed, attack speed, Dexterity (early travel)"),
        (63759, "Stacking Toxins: +1 poison limit (6 stacks with Escalating Poison, doubled)"),
        (15986, "Building Toxins: +1 poison limit (8 stacks tree-complete), less duration"),
        (61741, "Lasting Toxins: +40% poison duration (offsets Overwhelming Toxicity halving)"),
        (38628, "Escalating Toxins: up to +100% poison duration while inflicting recently"),
        (261, "Toxic Sludge: +40% poison duration vs Slowed enemies (Vine Arrow synergy)"),
        (43677, "Crippling Toxins: 25% poison magnitude, Maim vs Poisoned"),
        (63431, "Leeching Toxins: 30% poison magnitude, life on killing Poisoned"),
        (42959, "Low Tolerance: 60% poison magnitude vs unpoisoned targets (first shot of each pack; replaces meta Agonising Calamity; Herald spread on in fast-clear revision)"),
        (55, "Fast Acting Toxins: damaging ailments deal damage 12% faster"),
        (30695, "Vile Wounds: 33% hit damage vs Ailmented enemies (Toxic Growth/Acidic hits)"),
        (47853, "Bond of the Mamba: 4% physical as extra chaos (companion line wasted)"),
        (17854, "Escape Velocity: 3% movement speed, 30% evasion"),
        (48198, "Step Like Mist: 4% movement speed, mana regen, Dex/Int"),
        (49220, "Flow Like Water: skill speed, Dex/Int (attribute pressure)"),
        (59720, "Beastial Skin: 100% evasion from body armour"),
        (55193, "Subterfuge Mask: evasion from helmet ES"),
        (34324, "Spectral Ward: ES from body-armour evasion"),
        (62984, "Mindful Awareness: evasion + ES"),
        (51707, "Enhanced Reflexes: evasion, deflection from evasion, Dexterity"),
        (33989, "Jewel Socket: Emerald jewel (poison magnitude / ailment magnitude / movement) — fast-clear revision, guide previously allocated zero sockets"),
        (34478, "Bond of the Viper: 16% poison magnitude + 16% skill effect duration (fast-clear revision)"),
        (39911, "Frantic Reach: attack AoE cluster +27% total (fast-clear revision; accuracy penalty likely free, Poisonburst does not hit — verify)"),
    ]
    alloc, aset, targets = [], set(), []
    def add_path(tid):
        p = path(aset, by_id[tid])
        assert p is not None, f"no path to {tid}"
        for x in p:
            if x not in aset:
                alloc.append(x); aset.add(x)
    for tid, why in core:
        add_path(tid)
        targets.append({"name": N[by_id[tid]][4], "id": tid, "role": "core", "why": why})
    core_points = len(alloc)
    bad = ["minion", "crossbow", "sword", "trap", "totem", "companion",
           "slam", "mace", "axe", "staff", "wand", "sceptre", "shield",
           "melee", "dagger", "spell damage", "armour", "stun threshold",
           "grenade", "banner", "war cry", "herald of ash", "herald of ice",
           "herald of thunder", "herald of plague", "lightning damage",
           "cold damage", "fire damage", "ignite", "freeze", "shock"]
    def score(i):
        s = N[i][5].lower()
        if any(b in s for b in bad):
            return -99
        sc = 0
        for kw, w in [("poison", 4), ("chaos", 3), ("evasion", 3),
                      ("energy shield", 3), ("projectile", 2), ("bow", 3),
                      ("movement speed", 2), ("maximum life", 1),
                      ("dexterity", 1), ("intelligence", 1), ("damage", 1),
                      ("resistance", 1), ("mana", 1), ("deflection", 2),
                      ("accuracy", 1), ("attack speed", 1), ("critical", 1),
                      ("ailment", 2), ("duration", 1), ("flask", 2)]:
            if kw in s:
                sc += w
        if N[i][3] == 1:
            sc += 2
        if N[i][3] == 2:
            sc -= 50
        if N[i][3] == 7:
            sc += 1
        return sc
    while len(alloc) < 123:
        frontier = set()
        for x in [root] + alloc:
            for nb in adj[x]:
                if nb not in aset and allowed(nb):
                    frontier.add(nb)
        cand = sorted(frontier, key=lambda i: -score(i))
        assert cand and score(cand[0]) > -50, "tree fill stuck"
        pick = cand[0]
        alloc.append(pick); aset.add(pick)
    node_ids = [N[i][0] for i in alloc]
    return {
        "class": "Ranger", "ascendancy": "Ranger3", "ascendancyName": "Pathfinder",
        "nodeIds": node_ids, "coreNodeIds": node_ids[:core_points],
        "corePoints": core_points,
        # Overwhelming (14508+29074), Relentless (9798+24868),
        # Brew Concoction/Acidic (49503+57141), Running (33736+61991)
        "ascendancyNodeIds": [14508, 29074, 9798, 24868, 33736, 61991, 49503, 57141],
        "ascendancyTargets": [
            {"name": "Overwhelming Toxicity", "id": 29074, "why": "Overwhelming Toxicity: double poison limit, 50% less poison duration (Act 2 trial)"},
            {"name": "Relentless Pursuit", "id": 24868, "why": "Relentless Pursuit: speed unaffected by Slows (Act 3 trial)"},
            {"name": "Running Assault", "id": 61991, "why": "Running Assault: 40% less movement penalty while attacking, no Heavy Stun sprinting (3rd trial in fast-clear revision — firing speed first)"},
            {"name": "Brew Concoction", "id": 57141, "why": "Brew Concoction: choose Acidic Concoction — convert all regular Poison to Necrotic + refresh, gas cloud (4th trial in fast-clear revision; Gas Arrow covers boss cloud until then)"},
        ],
        "targets": targets,
        "stages": {"leveling": node_ids[:40], "earlyMaps": node_ids[:85],
                   "core": node_ids[:core_points], "endgame": node_ids},
        "basis": "derived-from-priorities", "confidence": "medium",
        "source": "Derived 2026-12-26, fast-clear revision after full skill/tree/item sweep: plus jewel socket 33989, Bond of the Viper, Frantic Reach attack-AoE cluster (funded by fewer Deflection smalls); minus Agonising Calamity. Auto-pathed GGG tree 1.0.0, game 1.0.1. Untested.",
        "points": 123, "ascendancyPoints": 8,
        "gaps": ["Tree is derived for an untested original design; verify notable names/tooltips in game before respec.",
                 "Fast-clear revision order: Running Assault 3rd, Brew Concoction 4th (Jack clear-speed priority 2026-12-26); Acidic cash-in delayed to 75+ trial, Gas Arrow interim."],
    }

TREE = build_tree()
print("tree points", TREE["points"], "core", TREE["corePoints"])

SOURCES = [
    {"creator": "Mobalytics Poison Pathfinder (leveling guide updated Dec 25 2026)", "title": "Poison Pathfinder League Start Build — meta base mechanics", "url": "https://mobalytics.gg/poe-2/builds/poisonburst-arrow-pathfinder-leveling"},
    {"creator": "PoE Vault (updated Dec 17 2026)", "title": "Poison Pathfinder Endgame Build — Acidic Concoction boss loop", "url": "https://www.poe-vault.com/poe2/ranger/pathfinder/poison-build-guide"},
    {"creator": "Grinding Gear Games", "title": "GGG 1.0.1 patch notes (Dec 23 2026) — Toxic Residue, Herald spread", "url": "https://pathofexile2.com/community/post/24252"},
    {"creator": "poe2db (1.0.1 data, checked Dec 26 2026)", "title": "Plague Bearer / Acidic Concoction / Toxic Residue exact text", "url": "https://poe2db.tw/Plague_Bearer"},
    {"creator": "poe.ninja (Pathfinder samples Dec 24-26 2026)", "title": "Pathfinder ladder — Conquerors of Wraeclast", "url": "https://poe.ninja/poe2/builds/conquerorsofwraeclast?class=Pathfinder"},
]

def gl(skill, supports, notes):
    return {"skill": skill, "supports": supports, "notes": notes, **icon(skill)}

BUILD = {
 "id": "plague-bank-pathfinder",
 "name": "Plague Bank Pathfinder (Original)",
 "class": "Ranger", "ascendancy": "Pathfinder", "tier": "A",
 "difficulty": "Medium", "budget": "Low",
 "mapping": 4, "bossing": 4,
 "mainSkill": "Poisonburst Arrow",
 "creator": "ORIGINAL custom design by Muse for Jack (2026-12-26) — untested, like Soul Bank Lich",
 "kind": "ai-analysis", "confidence": "medium", "version": "1.0.1",
 "summary": "ORIGINAL twist on Poisonburst Pathfinder, designed for Jack, UNTESTED as a full character. Meta build explodes packs with Herald of Plague spread + Bursting Plague chains (medium-high GPU). Plague Bank deletes both chains: silent big-radius Poisonburst (Magnified Area II + Fork) poisons packs, damage BANKS in Plague Bearer (stores 6% of poison DPS, cap 22,886 at gem 20), cash in dense packs with the nova. Boss: stack 8 regular poisons, Acidic Concoction CONVERTS them to Necrotic Poison (outside stack limit, duration refreshed) + gas cloud, restack 8 regular on top, Toxic Growth pods in the cloud, Plague Bearer release. Toxic Residue (new 1.0.1, no guide uses it yet) coats Poisonburst arrows fired through the Acidic cloud: +15% more poison magnitude. Withering Presence replaces Herald in the same 120 Spirit. Tradeoff honest: clear slower than meta (no on-kill propagation), boss has one extra timed button, Acidic needs empty-main-hand weapon set + 5 mana flask charges/throw. GPU lighter than meta by design (analysis, unmeasured). Fallback: same Ranger respecs to meta Poisonburst cheaply — see gaps/test plan.",
 "strengths": [
  "No explosion chains: no Herald spread, no Bursting Plague — fewest effects of any Poisonburst variant (GPU analysis)",
  "Bank/cash-in boss: 8 regular + 8 converted Necrotic poisons ticking together after one Acidic throw (mechanics verified, combination untested)",
  "Same fast movement: slow immunity, sprint stun immunity (Running Assault 4th here), 1-button packs",
  "Toxic Residue +15% more magnitude through own cloud — new 1.0.1 support no meta guide sockets yet",
  "Cheap fallback: same Ranger/gear/tree skeleton respecs to meta Poisonburst if twist fails test checkpoints",
 ],
 "weaknesses": [
  "UNTESTED original: no character has played this exact combination; clear loss vs meta is real (second-ring stragglers need a second shot)",
  "Boss button count higher than meta at cash-in moment: Vine/Despair/stack/Acidic/restack/pods — timing skill, can feel busy",
  "Acidic Concoction friction: empty main hand weapon set swap + 5 mana flask charges per throw; flask sustain on long bosses unproven",
  "Plague Bearer nova is flat-capped 22,886 unscalable — pack tool, not boss delete; fill-rate math unverified (continuous vs snapshot)",
  "Running Assault delayed to 4th trial: firing penalty stays -70% longer than meta (Brew Concoction taken 3rd)",
  "Squishy evasion/ES like meta; Withering Presence needs staying within 4m Presence of boss",
 ],
 "skills": ["Poisonburst Arrow", "Plague Bearer", "Acidic Concoction",
            "Toxic Growth", "Vine Arrow", "Withering Presence",
            "Wind Dancer", "Ghost Dance", "Despair", "Escape Shot"],
 "supports": "Poisonburst Arrow: Deadly Poison II, Escalating Poison, Magnified Area II, Fork, Heft (NO Bursting Plague). Plague Bearer: Magnified Area II, Deadly Poison II, Chaos Mastery. Acidic Concoction: Deadly Poison II, Persistent Ground II, Magnified Area II, Toxic Residue, Swift Affliction II. Toxic Growth: Concentrated Area, Long Fuse II, Deadly Poison II, Escalating Poison, Arakaali's Lust. Spirit: Plague Bearer 30 + Withering Presence 30 + Wind Dancer 30 + Ghost Dance 30 = 120 (campaign 100; +20 gear or drop one). NO Herald of Plague.",
 "gear": [
  "Same physical bow ladder as meta: Slivertongue req 39 bridge, endgame Chieftain/Warmonger/Obliterator req 76-78",
  "Mana flask quality matters double here: Acidic Concoction eats 5 charges/throw — flask charge rolls are damage",
  "Movement boots, evasion/ES rares, resistances capped, mana leech ring/gloves/bow",
 ],
 "passive": "Meta skeleton minus Agonising Calamity (Herald node, does not scale poison), plus Low Tolerance first-shot magnitude and flask-charge scoring. Poison limit 8, duration, magnitude, movement, evasion/ES hybrid. Derived tree 123/123. Ascendancy: Overwhelming Toxicity -> Relentless Pursuit -> Brew Concoction (Acidic) -> Running Assault.",
 "sources": [s["url"] for s in SOURCES],
 "verification": "ORIGINAL design 2026-12-26. Mechanics verified patch 1.0.1: Plague Bearer 6% store cap 22,886 gem 20 unscalable nova + Necrotic (poe2db/Mobalytics DB Dec 20-26); Acidic Concoction conversion + cloud 20% more damage/30% more AoE per poison (GGG 1.0 notes; tooltip says 30% damage — conflict labelled); Toxic Residue tier 3 +15% more magnitude (GGG 1.0.1 Dec 23, no guide usage yet); Withering Presence 30 Spirit 5% DoT taken/stack cap 10, ~4 stacks alone derived; Herald/Bursting loss quantified from 1.0.1 game data. Combination UNTESTED, no DPS claimed. Meta comparison: poisonburst-pathfinder page.",
 "progression": {
  "kind": "ai-analysis",
  "note": "ORIGINAL untested design. Stage order derived from meta leveling + this design's ascendancy order. Test checkpoints in Gameplay rules; fallback respec to meta in gaps.",
  "leveling": [
   "Act 1 levels 1-13: Lightning Arrow + Lightning Rod like meta. Escape Shot low level for movement.",
   "Level 14 swap: Poisonburst + Toxic Growth + Plague Bearer. NO Bursting Plague ever; Magnified Area I for radius.",
   "Act 2 trial Overwhelming Toxicity; Act 3 Relentless Pursuit; Gas Arrow 22 is temporary boss cloud until Acidic online.",
  ],
  "earlyMaps": [
   "3rd trial: Brew Concoction -> Acidic Concoction cash-in online. Drop Gas Arrow, cloud comes from Acidic throw.",
   "Spirit 120: Plague + Withering + Wind + Ghost. Cap resistances, mana flask charge rolls.",
   "GPU test vs meta: dense pack, no chains — temp/FPS should beat meta; if not, design failed its purpose.",
  ],
  "endgame": [
   "4th trial Running Assault. Endgame bow req 76-78, Toxic Residue coating through Acidic cloud on bosses.",
   "Boss ceiling theory: 8 regular + 8 Necrotic + cloud necrotic + pods. Untested — measure kill time vs meta checkpoints.",
   "If checkpoints fail: respec ascendancy 4th/3rd swap + Herald/Bursting gems = meta build, same gear.",
  ],
 },
 "detail": {
  "basis": "original-derived", "confidence": "medium",
  "verification": "ORIGINAL Muse design for Jack 2026-12-26, UNTESTED. Every mechanic sourced (see sources/gaps); the combination, ascendancy order, support choices and tree are derived. No DPS number claimed; estimates show math and are labelled derived.",
  "sources": SOURCES,
  "leveling": [
   "Act 1 levels 1-13: Lightning Arrow (Rapid Attacks I, Lightning Attunement) + Lightning Rod (Multishot I). Escape Shot level 1 keep LOW level forever (movement leap ~6m, cheap mana). Vine Arrow 6. Herald of Thunder 10 temporary.",
   "Level 14 swap: Poisonburst Arrow + Toxic Growth + Plague Bearer (King skull +30 Spirit). Supports: Escalating Poison, Deadly Poison I area 16, Magnified Area I — radius is your clear, there is no Herald chain coming. Weak bow: stay Lightning Arrow to first trial like meta.",
   "Levels 22-44: Gas Arrow 22 temporary boss cloud (retired when Acidic online). Act 2 trial -> Overwhelming Toxicity. Withering Presence 30 Spirit when pool allows (unlock character 10, 21 Int; run low gem level, interval 1.74s is fine). Despair 31 manual boss curse. Slivertongue req 39 option. Act 3 trial -> Relentless Pursuit.",
   "Levels 45-65: Deadly Poison II area 45. Fork area 33+ (skip with Slivertongue). Greater Jeweller's 4th sockets. Tribal Bow 50. Mana flask: charges-per-second / charge-gain rolls start mattering now (Acidic throws coming).",
   "3rd trial (Barya 60+): Brew Concoction, choose Acidic Concoction. Lock Acidic to weapon set 1 EMPTY main hand, bow skills set 2. Retire Gas Arrow. Toxic Residue (tier 3 support, item level 33) sockets on Acidic Concoction.",
   "Maps: Poisonburst packs 1-button, Plague Bearer release dense packs, boss cash-in loop. 4th trial -> Running Assault. Perfect Jeweller's 5th sockets area 65+.",
  ],
  "ascendancyOrder": [
   "Overwhelming Toxicity (Act 2 trial: double poison limit, 50% less poison duration)",
   "Relentless Pursuit (Act 3 trial: speed unaffected by Slows)",
   "Brew Concoction -> Acidic Concoction (3rd trial Barya 60+: convert regular Poison to Necrotic + refresh + gas cloud; 5 mana flask charges/throw, empty main hand set). Meta takes Running Assault here — this design delays it so cash-in is online for maps",
   "Running Assault (4th trial 75+: 40% less firing penalty, sprint stun immunity). Until then firing penalty -70%: fire-move-fire discipline",
  ],
  "passivePriorities": [
   "Poison limit: Stacking Toxins + Building Toxins (6 stacks campaign, 8 tree-complete, doubled)",
   "Duration: Lasting/Escalating Toxins, Toxic Sludge (Vine slow) — converted Necrotic keeps refreshed duration, duration is bank size",
   "Magnitude: Crippling/Leeching Toxins, Low Tolerance 60% first-shot (pack opener, replaces Herald node)",
   "Flask charges: mana flask charge nodes/rolls feed Acidic throws (5 charges each)",
   "Movement/defence: Escape Velocity, Step Like Mist, Beastial Skin, Subterfuge Mask, Spectral Ward, Enhanced Reflexes",
   "NOT Agonising Calamity: Herald-dependent and increased chaos does not scale poison (verified trap)",
  ],
  "keyUniques": [
   "Slivertongue — Zealot Bow req 39: Fork+Pierce built in, life/mana leech. Downside low pDPS. ~1 Exalted snapshot Dec 21 (meta page)",
   "Plaguefinger — gloves req 4: all hit damage feeds poison magnitude. Downside cannot inflict elemental ailments (no Stormcaller shock — this design does not use it), no life/res",
   "Ryslatha's Coil — belt req 31: more maximum phys. Downside less minimum phys, no resistances",
   "Rigwald's Ferocity — Lineage support req 65: weapon set 2 = 30% more damage. WARNING twist-specific: Acidic needs empty set 1, bow set 2 — Rigwald aligns, but verify swap does not drop Spirit buffs",
   "Voltaxic Rift — req 79 budget stopgap; rare phys bow is ceiling",
   "Mana flask with charge-gain rolls — treat as a damage unique here: every 5 charges = one cash-in throw",
  ],
  "rotation": [
   "Packs: Poisonburst Arrow only while sprinting (2.89m derived radius with Magnified Area II, Fork second ring). Plague Bearer release at full bank on dense packs. No chains — stragglers get a second shot, that is the honest cost.",
   "Rares: Toxic Growth pods + Poisonburst stacks; Acidic throw if rare tanky (convert + cloud), restack.",
   "Boss cash-in: Vine plants -> Despair -> Poisonburst to 8 stacks -> Acidic Concoction (convert to Necrotic, cloud up) -> Toxic Growth pods into cloud -> Poisonburst restack 8 regular through cloud (Toxic Residue +15% magnitude) -> Plague Bearer release. Repeat Acidic when regular stacks cap again and flask charges allow.",
  ],
  "defenses": [
   "Evasion/ES hybrid + Wind Dancer stages + Ghost Dance shrouds, same as meta; ladder floors Life+ES ~3,800 at 90 (observed, not proven)",
   "Withering Presence forces 4m Presence range on bosses — positioning cost vs meta; drop back after cash-in, Wither stacks decay in 6s",
   "Barkskin rejected: armour gain capped by item armour, near-useless on evasion/ES gear (verified)",
   "Squishy warning same as meta: physical slam one-shot risk; Sustainable Practices is the defensive ascendancy alternative if deaths fail checkpoint",
  ],
  "budgetUpgrades": [
   "1. Physical bow every act; Slivertongue 39 bridge",
   "2. Mana sustain + flask charges: leech ring/gloves/bow, Sapphire mana-on-kill jewel, charge-gain mana flask",
   "3. MS boots 25%+, life/res evasion-ES rares, +20 Spirit gear for 120 total",
   "4. Ryslatha's Coil, +projectile levels, crit, endgame bow req 76-78",
   "5. Plague Bearer gem levels/quality: cap is flat by gem level, 20% quality = 8% store rate (fill faster, cap same)",
  ],
  "endgameScaling": [
   "No DPS claimed (untested). Derived ceiling math: meta PoB 465-630k is 8-stack regular poison; converting 8 to Necrotic and restacking 8 regular means up to 16 poisons ticking IF duration/cycle/flask charges sustain it — theoretical up-to-2x poison portion, before cloud/pods, NOT a promise",
   "Plague Bearer bank math (derived): stores 6% of poison DPS/sec (8% at 20% quality), cap 22,886 gem 20. At 400k poison DPS that is ~24k/sec stored — cap in about 1 second of full stacks IF continuous-accrual reading is correct (unverified tick math)",
   "Toxic Residue +15% more magnitude on coated Poisonburst shots through Acidic cloud (verified text, interaction with as-though-hitting burst unverified)",
   "Withering Presence derived ~4.2 stacks alone = +21% DoT taken (6s duration / 1.42s interval), +28-33% with Prolonged Duration II + quality; needs 4m range",
  ],
  "mappingTips": [
   "Aim Poisonburst at pack centre, not edge: no Herald second ring, radius 2.89m derived must cover the pack",
   "Bank discipline: release Plague Bearer only near full (nova AoE scales with stored fraction, up to +600% more area at cap)",
   "Low Tolerance first shot: opening Poisonburst on unpoisoned pack hits 60% magnitude bonus — do not waste opener on a straggler",
   "Escape Shot backwards through pack edge to reposition without turning; keep gem level low",
  ],
  "bossingTips": [
   "Pre-place Vine plants (up to 3) + Toxic Growth 12 pustules before boss wakes; Despair first (1.5s delay)",
   "Do not Acidic-throw early: convert only at full 8 stacks, cloud damage/AoE scales per poison converted (+20% more damage, +30% more AoE each; tooltip conflict 30% damage labelled)",
   "After conversion, fire Poisonburst THROUGH the cloud: Toxic Residue coating +15% magnitude on restack shots",
   "Flask charge budget: 5 charges/throw, no cooldown — count throws per boss; if charges starve, cash-in loop breaks (test checkpoint)",
   "Mobile boss: Acidic cloud is placed by throw hit, repositioning costs another 5 charges — worse than meta Gas reposition, honest downside",
  ],
  "gaps": [
   "UNTESTED original design: no full character played. Mechanics verified individually 2026-12-26; combination, clear speed, boss kill time, flask sustain all require Jack's test checkpoints (Gameplay rules).",
   "Plague Bearer store tick math unverified: continuous 6% of DPS/sec vs snapshot of expected damage. Fill-time estimates assume continuous reading.",
   "Acidic cloud damage per poison conflict: GGG notes 20% more vs tooltip data 30% more. Design does not depend on either number.",
   "Toxic Residue on Poisonburst unverified: burst does not Hit but poisons as though Hitting — whether coating adds beyond +15% magnitude unknown; no guide sockets it yet (3 days old).",
   "Clear loss vs meta quantified, not measured: no Herald propagation (3-5 targets/poison, 1.6-1.8m ring) and no Bursting explosion (up to 20% enemy life). Magnified Area + Fork + bank nova compensate partially by analysis.",
   "FALLBACK respec to meta (same Ranger): refund Brew Concoction branch (2 ascendancy pts) -> Path Seeker or Sustainable Practices; Running Assault order normalises; swap Magnified Area II -> Bursting Plague, Withering Presence -> Herald of Plague, re-add Gas Arrow. Gear/tree skeleton unchanged. Cost: ascendancy refund points + 2-3 gems, no reroll.",
   "Tree derived on GGG 1.0.0 planner data (game 1.0.1). GPU ranking is effect-density analysis, not measured. Prices dated snapshots from meta page.",
  ],
 }
}

D = BUILD["detail"]
D["gemLinks"] = [
 gl("Poisonburst Arrow", ["Deadly Poison II", "Escalating Poison", "Magnified Area II", "Fork", "Heft"],
    "MAIN SKILL, weapon set 2. NO Bursting Plague (design rule: no explosion chains). Magnified Area II 45% increased AoE: 2.4m -> 2.89m derived radius. Fork second ring, 30% less damage after fork. Gem 20: 274% attack damage, 4s poison, 38 mana before multipliers (Fork 110% x Magnified 130% = ~54 mana; Efficiency II swap if mana negative). Leveling: Escalating + Deadly Poison I + Magnified Area I, Fork area 33+, Deadly Poison II area 45."),
 gl("Plague Bearer", ["Magnified Area II", "Deadly Poison II", "Chaos Mastery"],
    "THE BANK. 30 Spirit, character 10. Stores 6% of poison DPS (8% at 20% quality), cap 296 gem 4 -> 22,886 gem 20, release = unscalable physical nova + Necrotic Poison, radius 1.8m up to +600% more AoE at full store. Release only near full. Damage supports do NOT scale the nova hit (unscalable); Deadly Poison II is for the inflicted Necrotic Poison (interaction unverified), Chaos Mastery for +1 level. Concentrated Area/Escalating Poison are traps here."),
 gl("Acidic Concoction", ["Deadly Poison II", "Persistent Ground II", "Magnified Area II", "Toxic Residue", "Swift Affliction II"],
    "THE CASH-IN. Ascendancy skill (Brew Concoction choice), 3rd trial in this design. Empty main hand weapon set 1, 5 mana flask charges/throw, no cooldown. Hit poisoned target: ALL regular Poison converts to Necrotic (outside limit), duration refreshed, gas cloud created (+20% more damage/+30% more AoE per poison converted; tooltip conflict labelled). Toxic Residue (new 1.0.1): Poisonburst arrows through this cloud Poison on Hit +15% more magnitude. Before 3rd trial, Gas Arrow fills this slot."),
 gl("Toxic Growth", ["Concentrated Area", "Long Fuse II", "Deadly Poison II", "Escalating Poison", "Arakaali's Lust"],
    "BOSS pods, level 14. 4 pustules/cast, limit 12, 64 mana gem 20. Pods detonate in Acidic cloud (or Gas cloud before 3rd trial). Arakaali's Lust req 65 boosts hit damage per poison — pods hit, Poisonburst burst does not."),
 gl("Gas Arrow", ["Persistent Ground II", "Encroaching Ground", "Deadly Poison II", "Magnified Area II"],
    "TEMPORARY level 22 -> retire at 3rd trial when Acidic Concoction online. Cloud necrotic poison + pod detonation, 62 mana drain. Keeping it after Acidic = meta build, not this design."),
 gl("Vine Arrow", ["Deadly Poison II", "Prolonged Duration II", "Concentrated Area", "Overabundance II"],
    "Level 6. Plant 40% slow, chaos DoT, poisoned plant deals 50-67% of poison DPS extra. Up to 3 plants gem 19. Boss opener + Toxic Sludge duration."),
 gl("Withering Presence", ["Prolonged Duration II", "Chaos Mastery"],
    "30 Spirit, replaces Herald of Plague. Withers in 4m Presence every 1.74-1.42s, Withered 6s, 5% increased DoT taken/stack cap 10. Derived ~4.2 stacks alone (+21%), ~5.7 with Prolonged Duration II. Run low gem level if Int tight. Positioning cost: stay within 4m of boss."),
 gl("Wind Dancer", [],
    "30 Spirit defence: evasion stages, Gale Force knockback when hit."),
 gl("Ghost Dance", [],
    "30 Spirit defence: Ghost Shrouds, ES regen 2% of evasion/sec after losing shroud. Needs evasion + ES pool."),
 gl("Despair", ["Heightened Curse", "Cursed Ground"],
    "Manual boss curse level 31, -41 to -49% chaos resistance, 1.5s delay. Blasphemy version rejected: 60 Spirit does not fit 120 budget and curse is ~40% weaker."),
 gl("Escape Shot", [],
    "Movement leap backwards ~6m, keep gem level LOW (cheap mana, fragments are GPU effects you do not want). Reposition tool, not damage."),
 gl("Lightning Arrow", ["Rapid Attacks I", "Lightning Attunement"],
    "Act 1 leveling only, retire at 14 swap."),
 gl("Lightning Rod", ["Multishot I"],
    "Act 1 boss combo, retire at 14 swap."),
]
D["skillBar"] = {
 "basis": "suggested",
 "note": "SUGGESTED keybinds (WASD defaults), not official. Acidic Concoction weapon set 1 EMPTY main hand; bow skills set 2. ORIGINAL untested design.",
 "slots": [
  {"key": "LMB", "skill": "Move", "use": "Walk/sprint. Slow immunity; keep moving.", "stage": "Always"},
  {"key": "RMB", "skill": "Poisonburst Arrow", "use": "1-button pack clear; stack to 8 on boss.", "stage": "Packs + boss"},
  {"key": "Q", "skill": "Toxic Growth", "use": "Pods at boss feet, pre-place 12.", "stage": "Rare / boss"},
  {"key": "E", "skill": "Acidic Concoction", "use": "CASH-IN at 8 stacks: convert to Necrotic + cloud. 5 flask charges. Gas Arrow here before 3rd trial.", "stage": "Boss 60+"},
  {"key": "R", "skill": "Plague Bearer", "use": "Release bank at full store: dense packs / boss burst.", "stage": "Packs / boss"},
  {"key": "T", "skill": "Vine Arrow", "use": "Slow plants before boss, up to 3.", "stage": "Boss"},
  {"key": "F", "skill": "Despair", "use": "Boss curse, cast first (1.5s delay).", "stage": "Boss 31+"},
  {"key": "Space", "skill": "Escape Shot", "use": "Leap backwards to reposition. Low gem level.", "stage": "Movement"},
  {"key": "Ctrl+Q", "skill": "Withering Presence", "use": "30 Spirit ON. Wither aura 4m. Replaces Herald.", "stage": "Buff ON"},
  {"key": "Ctrl+E", "skill": "Wind Dancer", "use": "30 Spirit ON. Evasion stages.", "stage": "Buff ON"},
  {"key": "Ctrl+R", "skill": "Ghost Dance", "use": "30 Spirit ON. ES restore. Total 120 with Plague Bearer.", "stage": "Buff ON"},
 ],
 "rotation": [
  "Packs: Poisonburst Arrow (RMB) sprinting, Plague Bearer (R) release dense packs at full bank. One button + occasional release.",
  "Boss: Vine (T) -> Despair (F) -> Poisonburst to 8 stacks -> Acidic (E) convert -> Toxic Growth (Q) pods in cloud -> Poisonburst restack through cloud -> Plague Bearer (R). Repeat Acidic at cap if flask charges allow.",
 ],
}
def pick(order, when, gtype, gem, why, for_skill=None):
    r = {"order": order, "when": when, "gemType": gtype, "pick": gem, "why": why}
    if for_skill:
        r["forSkill"] = for_skill
    return r
D["gemPickOrder"] = [
 pick(1, "Level 1", "skill", "Lightning Arrow", "Act 1 clear."),
 pick(2, "Level 1", "skill", "Lightning Rod", "Act 1 boss combo."),
 pick(3, "Level 1", "skill", "Escape Shot", "Movement leap; keep level low forever."),
 pick(4, "Level 6", "skill", "Vine Arrow", "Slow plant, boss damage."),
 pick(5, "Level 10", "spirit", "Plague Bearer", "THE BANK. First Spirit gem, King skull. Level it: cap is flat by gem level."),
 pick(6, "Level 14", "skill", "Poisonburst Arrow", "Swap point with physical bow ready."),
 pick(7, "Level 14", "skill", "Toxic Growth", "Boss pods at swap."),
 pick(8, "Area 16+", "support", "Deadly Poison I", "Poison link becomes real.", "Poisonburst Arrow"),
 pick(9, "Area 16+", "support", "Magnified Area I", "Radius is clear speed here — no Herald chain.", "Poisonburst Arrow"),
 pick(10, "Level 22", "skill", "Gas Arrow", "Temporary boss cloud until Acidic online (3rd trial)."),
 pick(11, "Area 25+", "jeweller", "Lesser Jeweller's Orb (3rd support)", "Poisonburst first, Toxic Growth second.", "Poisonburst Arrow"),
 pick(12, "Level 26+", "spirit", "Withering Presence", "30 Spirit Wither aura replaces Herald slot. Low gem level fine."),
 pick(13, "Level 31", "skill", "Despair", "Manual boss curse; 57 Int."),
 pick(14, "Area 33+", "support", "Fork", "Second-ring coverage; skip if Slivertongue worn.", "Poisonburst Arrow"),
 pick(15, "Area 33+", "support", "Toxic Residue", "Tier 3 support item level 33; socket on Acidic Concoction later (Gas Arrow until then).", "Acidic Concoction"),
 pick(16, "Area 45+", "support", "Deadly Poison II", "100% more magnitude replaces I everywhere.", "Poisonburst Arrow"),
 pick(17, "Area 45+", "jeweller", "Greater Jeweller's Orb (4th support)", "Poisonburst, Toxic Growth, Plague Bearer order.", "Poisonburst Arrow"),
 pick(18, "Area 65+", "jeweller", "Perfect Jeweller's Orb (5th support)", "Endgame links; Acidic Concoction 5-link at cash-in stage.", "Acidic Concoction"),
]
D["gemPickOrderBasis"] = "derived"
D["gemPickOrderConfidence"] = "medium"
D["gemPickOrderGaps"] = ["Original design: pick order derived from meta leveling + cash-in priorities; untested."]
D["gemLevelGuide"] = [
 {"skill": "Poisonburst Arrow", "priority": "1 — highest", "action": "Level first", "target": "20 at level 90 (157 Dex)", "requirement": "Swap in at 14", "quality": "10% more poison magnitude at 20%", "why": "Main clear + stacker."},
 {"skill": "Plague Bearer", "priority": "1 — bank cap", "action": "Level with Poisonburst; quality early", "target": "20 (cap 22,886)", "requirement": "30 Spirit, character 10", "quality": "20% quality = 8% store rate (fill faster)", "why": "Cap is flat by gem level; low level = irrelevant nova in maps."},
 {"skill": "Toxic Growth", "priority": "2", "action": "Level second", "target": "20", "requirement": "Level 14", "quality": "After main", "why": "Boss pods."},
 {"skill": "Acidic Concoction", "priority": "ascendancy", "action": "Scales with character level", "target": "20 at level 90", "requirement": "Brew Concoction 3rd trial; empty set 1", "quality": "+0.4m explosion radius at 20%", "why": "Cash-in conversion + cloud."},
 {"skill": "Withering Presence", "priority": "spirit", "action": "Low level fine", "target": "As Int allows", "requirement": "30 Spirit, 21 Int start", "quality": "+1s Withered duration", "why": "Interval only 1.74->1.42s across levels."},
 {"skill": "Vine Arrow", "priority": "3", "action": "Level after main", "target": "19+ for 3 plants", "requirement": "Level 6", "quality": "Later", "why": "Boss slow + plant DoT."},
 {"skill": "Despair", "priority": "3", "action": "Level with content (enemy level cap)", "target": "9-20", "requirement": "57 Int at gem 9", "quality": "Magnitude", "why": "Chaos res curse."},
 {"skill": "Escape Shot", "priority": "DO NOT LEVEL", "action": "Keep level 1-3", "target": "Low", "requirement": "Level 1", "quality": "None", "why": "Movement only; cheap mana, fewer fragment effects."},
 {"skill": "Gas Arrow", "priority": "temporary", "action": "Level until 3rd trial, then retire", "target": "As Dex allows", "requirement": "Level 22", "quality": "None", "why": "Placeholder cloud until Acidic Concoction."},
 {"skill": "Wind Dancer", "priority": "spirit", "action": "Level as Dex allows", "target": "20", "requirement": "30 Spirit, character 10", "quality": "Later", "why": "Evasion stages defence."},
 {"skill": "Ghost Dance", "priority": "spirit", "action": "Level as attributes allow", "target": "20", "requirement": "30 Spirit, character 10", "quality": "Later", "why": "ES restore defence."},
 {"skill": "Lightning Arrow", "priority": "leveling", "action": "Act 1 only", "target": "Retire at 14", "requirement": "Level 1", "quality": "None", "why": "Campaign start."},
 {"skill": "Lightning Rod", "priority": "leveling", "action": "Act 1 only", "target": "Retire at 14", "requirement": "Level 1", "quality": "None", "why": "Act 1 boss combo."},
]
D["gemLevelNote"] = "Plague Bearer levelling is build-defining here (flat cap). Escape Shot stays low on purpose. Gems max 20 before +levels."

meta = next(b for b in k["builds"] if b["id"] == "poisonburst-pathfinder")
D["gearBySlot"] = copy.deepcopy(meta["detail"]["gearBySlot"])
for g in D["gearBySlot"]:
    if g["slot"] == "Flask / Charms":
        g["priorities"] = "Mana flask CHARGE GAIN first (Acidic Concoction 5 charges/throw), charges-per-second, amount recovered; life flask second"
        g["budgetOption"] = "Best mana flask tier each unlock (10/16/23/30/40/50/60) with charge rolls; Sapphire jewel Recover 2% Mana on Kill"
        g["endgameOption"] = "Mana flask: increased charges gained + charges per second + reduced charges used if available; test throws-per-boss before buying damage"
    if g["slot"] == "Weapon Set 2 / Swap":
        g["priorities"] = "Set 1 EMPTY main hand (Acidic Concoction requires unarmed); bow + quiver set 2. No Stormcaller swap in this design"
        g["budgetOption"] = "Empty set 1 from 3rd trial; Gas Arrow era needs no swap"
        g["endgameOption"] = "Rigwald's Ferocity set-2 alignment check: Spirit buffs must survive swap (test checkpoint)"
D["gearProgression"] = copy.deepcopy(meta["detail"]["gearProgression"])
D["gearProgression"]["note"] = ("ORIGINAL design: same gear ladder as meta Poisonburst (derived minimums, dated price snapshots), "
  "plus mana-flask charge priority from 3rd trial. Bow physical damage is the whole build.")
D["endgameGearGuide"] = copy.deepcopy(meta["detail"]["endgameGearGuide"])
D["endgameGearGuide"]["title"] = "Plague Bank Pathfinder gear — buy order (one recommended per slot)"
D["endgameGearGuide"]["note"] = ("ORIGINAL untested design: gear ladder inherited from meta Poisonburst research 2026-12-26; "
  "minimums derived shopping floors. Flask charge rolls promoted to core. Prices dated snapshots — check live trade.")
D["endgameGearGuide"]["current"] = ("Jack checkpoint: new Ranger level 1. Route: Lightning Act 1 -> Poisonburst swap 14 -> "
  "bank packs -> Acidic cash-in 3rd trial -> maps. UNTESTED: pass test checkpoints before Divine spends.")
for r in D["endgameGearGuide"]["rows"]:
    if r["slot"] == "Mana fix":
        r["name"] = "Mana leech + Sapphire jewel + CHARGE-GAIN mana flask"
        r["minStats"] = "Leech ring/gloves/bow + 2% mana-on-kill jewel + flask increased charges gained/per-second"
        r["why"] = "Mana AND flask charges are both damage here: 5 charges per Acidic cash-in throw"
        r["downside"] = "Flask charge starvation on long bosses breaks cash-in loop (untested)"

def stage(name, levels, goal, gear, gems, tree, asc, campaign, rotation, extras, buy):
    return {"stage": name, "levels": levels, "goal": goal, "gear": gear,
            "gems": gems, "tree": tree, "ascendancy": asc,
            "campaign": campaign, "rotation": rotation, "extras": extras,
            "buyOrder": buy}
D["stepByStepGuide"] = [
 stage("Stage 1 · Levels 1-13 · Act 1 lightning", "1-13",
  "Lightning Arrow clear. Save uncut gems for swap + bank.",
  ["Vendor physical bow, MS boots, flat phys gloves/rings."],
  ["Lightning Arrow + Rod. Vine Arrow 6. Escape Shot 1 (keep low). Plague Bearer cut at 10, bank starts filling."],
  ["Honed Instincts toward poison core."],
  "No trial yet.",
  "King in the Mists +30 Spirit for Plague Bearer.",
  "Packs Lightning Arrow; boss rods. Release Plague Bearer on dense packs to learn bank timing.",
  "TEST 14 checkpoint prep: physical bow ready or delay swap.",
  "Bow -> MS boots -> flat gear. Save currency."),
 stage("Stage 2 · Levels 14-44 · Bank online, no chains", "14-44",
  "Poisonburst silent clear: radius + Fork + bank nova. Gas Arrow temporary boss cloud.",
  ["Composite 22 -> Dualstring 28 -> Cultist 33 -> Slivertongue 39. Mana leech from ~21."],
  ["Poisonburst + Toxic Growth + Plague Bearer 14. Magnified Area I, Deadly Poison I area 16. Gas 22, Withering Presence when Spirit allows, Despair 31. NO Herald, NO Bursting — ever."],
  ["Stacking Toxins, Lasting Toxins, Low Tolerance, Escape Velocity."],
  "Act 2 Overwhelming Toxicity. Act 3 Relentless Pursuit.",
  "Ignagduk +30 Spirit. Resistances falling: cap before maps.",
  "Packs Poisonburst centre-aim sprinting; bank release dense packs. Boss Vine -> Gas -> pods.",
  "TEST 26: pack shots-to-clear vs meta expectation; stragglers = second shot is normal, third shot = bow too weak.",
  "Bow bases -> Slivertongue -> mana leech -> MS boots."),
 stage("Stage 3 · Levels 45-65 · Cash-in online", "45-65",
  "Deadly Poison II, Brew Concoction 3rd trial: Acidic conversion replaces Gas Arrow.",
  ["Tribal Bow 50, Adherent 59. Charge-gain mana flask. +Spirit gear toward 120."],
  ["Deadly Poison II area 45. Toxic Residue on Acidic. Retire Gas Arrow at 3rd trial. Empty set 1, bow set 2."],
  ["Building Toxins (8 stacks), Escalating Toxins, evasion/ES hybrid."],
  "3rd trial Barya 60+: Brew Concoction (Acidic). Running Assault still locked — penalty -70%.",
  "Blighted Crypt +40 Spirit (100 campaign total).",
  "Boss: stack 8 -> Acidic convert -> pods in cloud -> restack through cloud -> bank release.",
  "TEST 45/60: flask charges per boss, conversion timing, deaths from -70% penalty positioning.",
  "Bow -> flask charges -> Spirit gear -> resistances."),
 stage("Stage 4 · Level 66+ · Maps + endgame", "66+",
  "Running Assault 4th trial, endgame bow, cash-in loop at full stacks.",
  ["Endgame bow req 76-78, +projectile amulet, crit quiver, 30-35% MS boots."],
  ["5-links Poisonburst/Acidic/Toxic Growth. Plague Bearer level 20 cap 22,886 + quality."],
  ["Core complete 123/123 derived; flask nodes if charges starve."],
  "4th trial: Running Assault (firing penalty -42% derived).",
  "Maps: cap elemental 75%, chaos 50-75% target.",
  "1-button packs + bank release; boss cash-in loop repeat while charges last.",
  "TEST maps: clear time, boss kill time, GPU temp/FPS vs meta, deaths. Fail = fallback respec (gaps).",
  "Bow -> flask -> amulet/quiver crit -> defence rares."),
]
D["stepByStepNote"] = "ORIGINAL untested design. Checkpoints are pass/fail tests, not promises. Fallback to meta costs ascendancy refund + few gems, no reroll."
D["gameplaySteps"] = {
 "note": ("ORIGINAL Plague Bank vs meta Poisonburst: meta = Herald spread + Bursting explosions chain packs (faster clear, "
   "medium-high GPU); Plague Bank = silent radius bursts + bank nova (slower stragglers, lighter GPU by analysis). "
   "Vs Soul Bank Lich: same bank/cash-in identity, ranged + fastest movement, boss conversion loop instead of Decay bank. "
   "Vs Radiance: boss is ramp + conversion, NOT instant delete. GPU analysis unmeasured — test dense packs on GTX 1660 SUPER."),
 "play": [
  {"id": "pack", "title": "Normal pack — silent burst, bank the damage", "tag": "Every pack",
   "skills": ["Poisonburst Arrow", "Plague Bearer"],
   "steps": [
    "Poisonburst Arrow (RMB) into pack CENTRE while sprinting. Radius 2.89m derived (Magnified Area II), Fork covers second ring. No Herald spread, no explosions — quiet screen.",
    "First shot matters: Low Tolerance +60% magnitude vs unpoisoned. Open on the pack, not a straggler.",
    "Plague Bearer bank fills from poison DPS (6%/sec, 8% quality). Dense pack + full bank: release (R) nova, up to +600% more AoE at cap.",
    "Stragglers outside radius: second Poisonburst shot. That is the honest clear cost vs meta chains.",
    "Escape Shot (Space) backwards to reposition; sprint between packs, slow immunity."],
   "rule": "One button + bank release. Centre-aim or stragglers live."},
  {"id": "rare", "title": "Rare enemy — pods, convert if tanky", "tag": "Rares",
   "skills": ["Toxic Growth", "Poisonburst Arrow", "Acidic Concoction"],
   "steps": [
    "Toxic Growth (Q) pods at rare feet; Poisonburst stacks up.",
    "Tanky rare at 8 stacks: Acidic Concoction (E) convert to Necrotic + cloud, pods detonate in cloud.",
    "Restack Poisonburst through cloud (Toxic Residue +15% magnitude).",
    "Plague Bearer release if bank full and rare still standing."],
   "rule": "Convert only at full stacks; early throw wastes flask charges."},
  {"id": "boss", "title": "Boss — stack, convert, restack, cash in", "tag": "Boss",
   "skills": ["Vine Arrow", "Despair", "Poisonburst Arrow", "Acidic Concoction", "Toxic Growth", "Plague Bearer"],
   "steps": [
    "Before boss wakes: Vine plants (T) x3, Toxic Growth (Q) 12 pustules pre-placed.",
    "Despair (F) first, 1.5s delay. Stay within 4m Presence for Wither stacks when safe.",
    "Poisonburst (RMB) to 8 regular stacks (~3s ramp).",
    "Acidic Concoction (E): convert 8 -> Necrotic (outside limit, refreshed), gas cloud up. Swap back to bow set immediately.",
    "Toxic Growth (Q) pods into cloud; Poisonburst restack 8 regular THROUGH cloud (Toxic Residue coating). Now 16 poisons ticking in theory.",
    "Plague Bearer (R) release at full bank. Repeat Acidic at cap while flask charges last (5/throw)."],
   "rule": "Cash-in loop, not instant delete. Flask charges are the boss timer."},
 ],
 "rules": [
  {"mark": "✓", "title": "TEST PLAN — pass/fail checkpoints (untested design)", "items": [
    "Level 14: swap only with physical bow; pack clear in 1-2 Poisonburst shots or delay swap",
    "Level 26: straggler rate acceptable? Third shot per pack = bow/radius failing, compare meta feel",
    "Level 45: Deadly Poison II + bank release visibly clears dense pack; mana never empty in maps",
    "3rd trial ~60: Acidic conversion works as read (stacks convert, cloud up, swap safe); count flask throws per boss — need 3+ cash-ins",
    "Maps: boss kill time, deaths, GPU temp/FPS vs meta/Radiance on GTX 1660 SUPER; GPU not lighter = design failed",
    "FAIL any two checkpoints: fallback respec to meta (gaps) — same Ranger, no reroll"]},
  {"mark": "!", "title": "Danger rules", "items": [
    "Empty main hand set 1 for Acidic: wrong set = throw fails or bow skills dead; lock skills per set",
    "Running Assault delayed to 4th trial: -70% firing penalty until then, never tank telegraphs",
    "Withering Presence 4m range pulls you toward boss slams; cash in and step out",
    "Plague Bearer release at partial bank = small nova; wait for full store"]},
  {"mark": "GPU", "title": "GTX 1660 SUPER test (analysis)", "items": [
    "Effect density by design: single bursts + fork + occasional nova/cloud; no Herald/Bursting chains, no Gas spam after 3rd trial",
    "Expected lighter than meta Poisonburst, heavier than Radiance/Lich — MEASURE dense-pack temp/FPS, do not trust analysis",
    "Escape Shot low level keeps fragment effects minimal",
    "Settings if hot: 60 FPS cap, FSR Quality, shadows low, bloom low"]},
 ],
 "early": [
  {"band": "Levels 1-13", "title": "Lightning + first bank", "tag": "Act 1",
   "skills": ["Lightning Arrow", "Lightning Rod", "Plague Bearer"],
   "press": ["Lightning Arrow packs.", "Rods on boss.", "Plague Bearer release dense packs."],
   "check": ["Vendor phys bow", "MS boots", "Escape Shot low level"]},
  {"band": "Levels 14-21", "title": "Silent poison swap", "tag": "Act 2",
   "skills": ["Poisonburst Arrow", "Toxic Growth", "Plague Bearer"],
   "press": ["Poisonburst centre-aim packs.", "Pods on rares.", "Bank release dense packs."],
   "check": ["No Bursting/Herald gems cut", "Magnified Area I", "Deadly Poison I area 16"]},
  {"band": "Levels 22-44", "title": "Gas placeholder + Wither", "tag": "Acts 2-4",
   "skills": ["Gas Arrow", "Toxic Growth", "Withering Presence"],
   "press": ["Gas cloud boss feet (temporary).", "Pods spam.", "Poisonburst packs."],
   "check": ["Overwhelming + Relentless taken", "Mana leech", "Slivertongue 39 option"]},
  {"band": "Level 45+", "title": "Cash-in era", "tag": "Acts 5-6/maps",
   "skills": ["Poisonburst Arrow", "Acidic Concoction", "Plague Bearer"],
   "press": ["Stack 8 on boss.", "Acidic convert.", "Restack through cloud + bank release."],
   "check": ["Brew Concoction 3rd trial", "Flask charge rolls", "Spirit 120 plan"]},
 ],
 "earlyNote": "ORIGINAL untested: early bands mirror meta leveling; identity starts at bank discipline (14) and cash-in (3rd trial).",
}
D["treeAllocation"] = TREE

# ---- FAST-CLEAR REVISION (Jack 2026-12-26: "clear slower than meta, can you make more faster?")
# Full sweep: all bow/poison/chaos skills, support categories, 5,592-node tree,
# all Pathfinder nodes, full item DB (513-519 uniques, bases, affixes, jewels,
# runes/soul cores/charms/flasks, anoints). Findings applied:
# 1. Herald of Plague ONLY back (spread 3-5, debuff transfer ~zero particles);
#    Bursting Plague stays OUT (explosions = GPU + support slot cost).
# 2. Mobility replaces Heft (firing penalty -70% -> -42% with Running Assault,
#    -> -31.5% with Mobility; derived). Swift Affliction II boss swap.
# 3. Running Assault 3rd trial, Brew Concoction 4th (Gas Arrow interim).
# 4. Tree: jewel socket + Bond of the Viper + Frantic Reach (core 102 -> 108).
# 5. Items: Ancient Rune of Splinters / Countess Seske rune, Murkshaft,
#    Icefang Orbit, Soul Core of Tacati, 30-35% MS boots, Emerald jewel.
# 6. Plague Bearer Astral Projection + early partial release.
BUILD["mapping"] = 5
BUILD["summary"] = (
 "ORIGINAL twist on Poisonburst Pathfinder, designed for Jack, UNTESTED, FAST-CLEAR REVISION 2026-12-26 "
 "after full skill/tree/item database sweep. Jack said clear was slower than meta and asked faster: "
 "Herald of Plague is back ON for maps (1.0.1 spreads each poison to 3-5 enemies; debuff transfer, "
 "near-zero GPU particles) toggled against Withering Presence for bosses (same 120 Spirit; endgame "
 "+50 Spirit gear runs both at 150). Bursting Plague explosions stay OUT — that was the GPU cost. "
 "Mobility support + Running Assault 3rd trial cut firing penalty -70% to -31.5% derived. Tree gains "
 "jewel socket + Bond of the Viper + Frantic Reach attack-AoE (burst radius 2.89m -> ~3.15m derived). "
 "Ancient Rune of Splinters / Countess Seske's Rune adds arrows without Multishot penalties. "
 "Bank identity kept: Plague Bearer stores poison damage (Astral Projection nova on next pack, release "
 "early, do not wait full), Acidic Concoction converts 8 regular poisons to Necrotic outside limit "
 "(4th trial now; Gas Arrow boss cloud until 75+). Derived clear estimate: ~2 shots/pack old -> ~1.1 "
 "revised vs ~1.0 meta, GPU low-moderate vs meta medium-high explosions. Estimates labelled derived, "
 "unmeasured. Fallback respec to meta unchanged, same Ranger. Meta: #/build/poisonburst-pathfinder.")
BUILD["strengths"] = [
 "Fast clear restored: Herald spread kills stragglers (derived ~1.1 shots/pack vs ~2 old, ~1.0 meta) with near-zero added particles",
 "No Bursting Plague explosions: GPU low-moderate by analysis vs meta medium-high chain explosions",
 "Mobility + Running Assault 3rd: firing movement penalty -70% -> -31.5% derived, sprint stun immunity in early maps",
 "Bank/cash-in kept: Plague Bearer Astral nova + Acidic conversion 8 regular + 8 Necrotic theory",
 "Tree/item sweep gains: jewel socket, Bond of the Viper, Frantic Reach AoE, extra-arrow rune, Murkshaft/Icefang magnitude",
 "Two modes exact swaps: Fast Clear (Herald) maps / Boss-GPU (Withering + Swift Affliction II) bosses",
]
BUILD["weaknesses"] = [
 "UNTESTED original: clear/GPU figures derived estimates, not measured; Herald toggle is one aura swap per boss",
 "Acidic cash-in delayed to 4th trial (75+): Gas Arrow boss loop until then, identity late",
 "Mobility replaces Heft: ~21% single-target poison traded for firing speed (Swift Affliction II boss swap recovers magnitude)",
 "Frantic Reach accuracy penalty interaction unverified (Poisonburst does not hit); tree defence thinner (fewer Deflection smalls)",
 "Flask charge sustain, Plague Bearer fill math, Toxic Residue interaction still unproven",
 "Squishy evasion/ES like meta; Withering Presence 4m range on bosses",
]
BUILD["skills"] = ["Poisonburst Arrow", "Herald of Plague", "Plague Bearer",
  "Acidic Concoction", "Toxic Growth", "Vine Arrow", "Withering Presence",
  "Wind Dancer", "Ghost Dance", "Despair", "Escape Shot", "Gas Arrow"]
BUILD["supports"] = (
 "FAST-CLEAR MODE (maps): Poisonburst Arrow: Deadly Poison II, Escalating Poison, Magnified Area II, Fork, Mobility. "
 "Herald of Plague ON (30 Spirit, unlock 26, spreads each poison to 3-5). NO Bursting Plague. "
 "BOSS/GPU MODE: Herald OFF -> Withering Presence ON (same 120 Spirit), Mobility -> Swift Affliction II. "
 "Plague Bearer: Astral Projection, Magnified Area II, Deadly Poison II, Chaos Mastery. "
 "Acidic Concoction: Deadly Poison II, Persistent Ground II, Magnified Area II, Toxic Residue, Swift Affliction II. "
 "Spirit clear: Plague 30 + Herald 30 + Wind 30 + Ghost 30 = 120; boss swaps Herald for Withering; "
 "endgame +50 Spirit gear = 150 both on. Campaign Spirit 100, +20 gear needed for 120.")
BUILD["gear"] = [
 "Ancient Rune of Splinters req 30 in bow (+50% surpassing extra arrow) -> Countess Seske's Rune of Archery req 50 guaranteed +1 arrow; Soul Core of Tacati 25% poison magnitude second socket",
 "Murkshaft Toxic Quiver req 39 (15-25% poison magnitude, mana on kill, ~1 Chaos snapshot Dec 26) -> rare Toxic/Primed quiver endgame",
 "Icefang Orbit ring req 36 (25-35% poison magnitude, zero effects); boots 30% MS maps minimum, 35% Hellion's ilvl 82 chase; Seven-League Step 40% luxury",
 "Emerald jewel in tree socket: poison magnitude + ailment magnitude + movement; anoint First Sting / Lasting Trauma / All For One",
 "Physical bow ladder as meta; mana flask charge rolls; +20 Spirit gear for 120, +50 total for permanent Herald+Withering 150",
]
BUILD["passive"] = (
 "Fast-clear tree core 108/123: poison limit/duration/magnitude + Low Tolerance + jewel socket 33989 + "
 "Bond of the Viper + Frantic Reach attack-AoE cluster. Ascendancy: Overwhelming Toxicity -> Relentless "
 "Pursuit -> Running Assault (3rd) -> Brew Concoction/Acidic (4th).")
BUILD["verification"] = (
 "ORIGINAL design, fast-clear revision 2026-12-26 after FULL sweep: bow skills 34, poison skills 20, "
 "chaos skills 56 counted, support categories projectile 47/chaos 22/area 14/duration 13/trigger 4; "
 "tree 5,592 nodes parsed (1,049 notables reachable, 38 keystones, 60 jewel sockets); item DB "
 "513-519 uniques screened by slot, 29 bow bases, 11 quiver bases, runes/soul cores/jewels/anoints. "
 "Herald 3-5 spread GGG 1.0.1 Dec 23; Mobility/Running penalty math derived; Frantic Reach/Bond Viper/"
 "jewel socket pathing from site tree data; rune/Murkshaft/Icefang exact req levels from item DB. "
 "Combination UNTESTED, clear/GPU estimates derived labelled.")
BUILD["progression"] = {
 "kind": "ai-analysis",
 "note": "Fast-clear revision derived stage order. Herald from 26, Running Assault 3rd trial, Acidic 4th. Test checkpoints Gameplay; fallback meta in gaps.",
 "leveling": [
  "Act 1 Lightning Arrow; level 14 Poisonburst swap + Plague Bearer bank.",
  "Level 26 Herald of Plague ON: stragglers die by spread, clear jumps. Mobility support when socket allows.",
  "Act 2 Overwhelming, Act 3 Relentless; Gas Arrow boss cloud.",
 ],
 "earlyMaps": [
  "3rd trial Running Assault: firing penalty -42% derived, sprint safe. Herald maps / Withering boss toggle.",
  "Ancient Rune of Splinters in bow, Murkshaft quiver, jewel socket filled, Spirit 120 gear.",
  "GPU test dense maps vs meta explosions; shots/pack count checkpoint.",
 ],
 "endgame": [
  "4th trial Brew Concoction: Acidic cash-in online, retire Gas Arrow. Countess Seske rune, 35% MS boots.",
  "+50 Spirit gear: Herald + Withering both permanent 150. Boss Swift Affliction II swap.",
  "Fail checkpoints: fallback meta respec same Ranger (add Bursting Plague, drop Mobility).",
 ],
}
D["leveling"] = [
 "Act 1 levels 1-13: Lightning Arrow + Lightning Rod. Escape Shot low. Vine 6. Plague Bearer cut 10.",
 "Level 14 swap Poisonburst + Toxic Growth + Plague Bearer. Magnified Area I, Deadly Poison I area 16. Centre-aim packs.",
 "Level 22 Gas Arrow boss cloud. Level 26 Herald of Plague ON (48 Dex): spread 3-5 kills stragglers — clear jump. Act 2 Overwhelming, Act 3 Relentless.",
 "Levels 33-44: Fork area 33, Mobility support (firing penalty cut), Ancient Rune of Splinters req 30 in bow, Murkshaft req 39, Icefang Orbit req 36. Slivertongue 39 option (Fork built in).",
 "Levels 45-65: Deadly Poison II area 45, Magnified Area II, Greater Jeweller's. 3rd trial Barya 60+: Running Assault. Herald maps / Withering boss toggle starts (Spirit 120 with +20 gear).",
 "Maps: Fast Clear mode default. 4th trial Barya 75+: Brew Concoction Acidic cash-in, retire Gas Arrow, Toxic Residue on Acidic. Perfect Jeweller's area 65+.",
]
D["ascendancyOrder"] = [
 "Overwhelming Toxicity (Act 2: double poison limit, 50% less duration)",
 "Relentless Pursuit (Act 3: speed unaffected by Slows)",
 "Running Assault (3rd trial Barya 60+: 40% less firing penalty, sprint stun immunity — fast-clear revision takes it here)",
 "Brew Concoction -> Acidic Concoction (4th trial Barya 75+: convert regular to Necrotic + cloud; Gas Arrow interim)",
]
D["passivePriorities"] = [
 "Poison limit Stacking + Building Toxins (8 stacks), duration Lasting/Escalating, magnitude Crippling/Leeching/Low Tolerance",
 "FAST-CLEAR: Frantic Reach attack-AoE cluster (+27% total, burst radius ~3.15m derived with Magnified II), jewel socket 33989 Emerald, Bond of the Viper",
 "Movement Escape Velocity + Step Like Mist; boots 30-35% MS is bigger than tree",
 "Defence evasion/ES hybrid; fewer Deflection smalls fund clear nodes — defence thinner, honest cost",
 "Flask charges for Acidic (5/throw) from gear; Combat Alchemy/Deep Chalice are next nodes if charges starve",
 "NOT Agonising Calamity (Herald node does not scale poison), NOT crit/chaos-damage notables",
]
D["keyUniques"] = [
 "Ancient Rune of Splinters — bow rune req 30: +50% surpassing extra arrow, ~7.3 Ex snapshot Dec 26. Countess Seske's Rune of Archery req 50: guaranteed +1 arrow, Limited 1 — endgame socket",
 "Murkshaft — Toxic Quiver req 39: 15-25% poison magnitude, mana per kill, poison duration; ~1 Chaos Dec 26. Ignore granted toad skill (1-button)",
 "Icefang Orbit — ring req 36: 25-35% poison magnitude, zero effects; no life/res, chill lines wasted with Plaguefinger",
 "Soul Core of Tacati — weapon socket 25% poison magnitude (second bow socket; Splinters first for clear)",
 "Slivertongue req 39 / Plaguefinger req 4 / Ryslatha's Coil req 31 as meta; Seven-League Step 40% MS luxury (no defences), Atziri's Step req 65 balanced 30%",
 "Emerald jewel: poison magnitude + ailment magnitude + movement; anoint First Sting (clear) / Lasting Trauma (boss) / All For One (AoE, hurts Presence)",
 "REJECTED sweep finds: Death's Harp extra arrows (GPU), Multishot II (25% less + 20% less skill speed), Alignment III (direction minigame), Contagion (extra button), Rain/Spiral (GPU), Snakepit (spells only)",
]
D["rotation"] = [
 "FAST CLEAR packs: Poisonburst only sprinting, Herald spread kills stragglers, Plague Bearer Astral nova on next dense pack at partial/full bank. Derived ~1.1 shots/pack.",
 "Rares: Toxic Growth pods + stacks; Acidic convert if tanky (75+), Gas cloud before.",
 "Boss: toggle Herald OFF Withering ON, Mobility->Swift Affliction II; Vine -> Despair -> stack 8 -> Acidic convert -> pods -> restack through cloud -> bank release.",
]
D["mappingTips"] = [
 "FAST-CLEAR COMPARISON (derived estimates, unmeasured): old Plague Bank ~2 shots/pack, radius 2.89m, penalty -70%, GPU low. Revised ~1.1 shots/pack, radius ~3.15m + Herald second ring 1.6-1.8m spread 3-5, penalty -31.5%, GPU low-moderate. Meta ~1.0 shots/pack fastest, GPU medium-high Bursting explosions up to ~10/sec derived cap.",
 "Herald gem level breakpoints: spread 3 at gem 8, 4 at gem 9, 5 at gem 17 — level Herald, quality Hinder.",
 "Release Plague Bearer early with Astral Projection on NEXT pack; waiting full bank wastes store and time. 20% quality fills 1.33x faster derived.",
 "Sprint between packs (Running Assault no Heavy Stun), fire while strafing Mobility window, never stand still.",
 "GPU mode if hot: Herald OFF Withering ON in maps too (old clear), drop extra-arrow rune — exact swaps, no respec.",
]
D["bossingTips"] = [
 "Toggle before boss: Herald OFF, Withering Presence ON (derived +21% DoT taken), Mobility -> Swift Affliction II (+30% magnitude).",
 "Before 4th trial: Gas Arrow cloud + pods is boss loop (meta-proven). Acidic cash-in from 75+ only.",
 "Convert only at full 8 stacks; restack through Toxic Residue cloud; flask charges 5/throw budget.",
 "Mobile boss reposition costs Acidic throw; Gas interim cheaper to reposition.",
]
D["endgameScaling"] = [
 "Clear math derived: burst area old 26.2m2 (2.89m) -> revised ~31m2 (3.15m with Frantic Reach +27% attack AoE) + Herald ring + extra arrow rune up to 6 bursts/shot with Fork derived max.",
 "Firing speed derived: penalty -70% old -> -42% Running -> -31.5% Running+Mobility; move-while-firing ~2.3x old.",
 "Boss unchanged ceiling theory 16 poisons; Withering toggle preserves derived +21% DoT taken; Swift swap +30% magnitude vs Mobility.",
 "No DPS claimed. Meta PoB 465-630k reference only; revised boss similar, clear near-meta, GPU below meta by analysis.",
]
D["gaps"] = [
 "UNTESTED original + revision: shots/pack, GPU, Herald toggle feel, Frantic accuracy, flask sustain all need checkpoints.",
 "Herald back = original no-chains rule relaxed for debuff spread; Bursting explosions still out. If Jack wants zero chains, GPU mode toggle is old build.",
 "Acidic delayed 4th trial: cash-in identity late; Gas Arrow interim is meta boss loop.",
 "Tree defence thinner: Deflection smalls cut for jewel/Viper/Frantic; deaths checkpoint decides.",
 "Sweep coverage: skills/supports/tree/items categories in verification; database totals conflict, some req levels drop-vs-equip, prices dated snapshots.",
 "FALLBACK meta: Bursting Plague in for Mobility, Herald permanent, Withering out, Running/Brew order already meta — same Ranger/gear, few gems.",
 "Chain/Alignment/Multishot/Contagion rejected: unverified burst, direction burden, damage+speed penalties, extra button.",
]
# gem links revision
links = {g["skill"]: g for g in D["gemLinks"]}
links["Poisonburst Arrow"]["supports"] = ["Deadly Poison II", "Escalating Poison", "Magnified Area II", "Fork", "Mobility"]
links["Poisonburst Arrow"]["notes"] = (
 "MAIN, set 2. Fast-clear: Mobility replaces Heft (penalty -70% -> -52.5% alone, -31.5% with Running Assault derived). "
 "Boss swap Mobility -> Swift Affliction II (+30% magnitude). NO Bursting Plague. Radius 2.89m support-only, "
 "~3.15m with Frantic Reach tree derived. Extra arrow from rune, not Multishot II (penalties rejected).")
links["Plague Bearer"]["supports"] = ["Astral Projection", "Magnified Area II", "Deadly Poison II", "Chaos Mastery"]
links["Plague Bearer"]["notes"] = (
 "THE BANK + Astral Projection: nova centred on target/next pack, not on Jack. Release early at partial store "
 "when radius/damage covers pack; full store radius ~4.76m derived, ~5.74m with Magnified II. 20% quality 8% store.")
links["Gas Arrow"]["notes"] = "Boss cloud level 22 until 4th trial Acidic online (75+ in fast-clear order). Then retire."
links["Withering Presence"]["notes"] = "BOSS MODE 30 Spirit: toggle ON replacing Herald before bosses. Derived +21% DoT taken, 4m Presence."
D["gemLinks"].insert(1, gl("Herald of Plague", ["Chaos Mastery"],
 "FAST-CLEAR MODE 30 Spirit, unlock 26, 48 Dex. Spreads EACH poison on kill to 3-5 enemies (gem 8/9/17 breakpoints), radius 1.6-1.8m, Hinder. Near-zero particles. Boss: toggle OFF for Withering Presence; endgame 150 Spirit both on."))
D["skillBar"]["note"] = "SUGGESTED keybinds, not official. FAST CLEAR maps: Herald ON. BOSS: Herald OFF Withering ON, Mobility->Swift. Acidic set 1 empty, bow set 2."
for s in D["skillBar"]["slots"]:
    if s["skill"] == "Withering Presence":
        s["key"] = "Ctrl+Q"; s["use"] = "BOSS MODE 30 Spirit ON (Herald OFF). Wither aura."
        s["stage"] = "Boss toggle"
D["skillBar"]["slots"].append({"key": "Ctrl+W", "skill": "Herald of Plague",
 "use": "FAST CLEAR 30 Spirit ON in maps. Spread 3-5. OFF for boss.", "stage": "Maps toggle"})
D["skillBar"]["rotation"] = [
 "Packs FAST CLEAR: Poisonburst sprinting, Herald spread stragglers, Astral bank nova next pack. ~1.1 shots/pack derived.",
 "Boss: toggle Withering, Swift swap, Vine/Despair/stack/convert-or-Gas/pods/restack/bank.",
]
# pick order: Herald + Mobility
D["gemPickOrder"][11] = pick(12, "Level 26", "spirit", "Herald of Plague",
 "FAST CLEAR unlock: spread 3-5 straggler kill. Withering Presence is boss toggle later.", None)
D["gemPickOrder"].append(pick(19, "Area 33+", "support", "Mobility",
 "Firing penalty cut; replaces Heft. Boss swap Swift Affliction II.", "Poisonburst Arrow"))
D["gemPickOrder"].append(pick(20, "Level 26+", "spirit", "Withering Presence",
 "Boss toggle vs Herald; permanent at 150 Spirit endgame.", None))
for i, r in enumerate(D["gemPickOrder"], 1):
    r["order"] = i
D["gemLevelGuide"].append({"skill": "Herald of Plague", "priority": "1 — clear",
 "action": "Level to breakpoints", "target": "17+ for spread 5", "requirement": "Unlock 26, 48 Dex, 30 Spirit",
 "quality": "Hinder chance", "why": "Spread 3 gem8 / 4 gem9 / 5 gem17."})
# gameplay revision
g = D["gameplaySteps"]
g["note"] = ("FAST-CLEAR REVISION comparison (derived, unmeasured): OLD Plague Bank ~2 shots/pack GPU low; "
 "REVISED Herald+Mobility+Frantic+rune ~1.1 shots/pack GPU low-moderate; META ~1.0 shots/pack GPU medium-high "
 "explosions. Boss preserved by Withering/Swift toggle; Acidic cash-in delayed to 4th trial, Gas interim. "
 "Vs Radiance boss still ramp+conversion, not instant delete.")
g["play"][0]["title"] = "Normal pack — Herald spread, bank nova next pack"
g["play"][0]["skills"] = ["Poisonburst Arrow", "Herald of Plague", "Plague Bearer"]
g["play"][0]["steps"] = [
 "Herald of Plague ON. Poisonburst sprinting into pack centre; radius ~3.15m derived, Fork second ring.",
 "First deaths spread each poison to 3-5 enemies: stragglers die while you sprint on. No explosions.",
 "Plague Bearer Astral release on NEXT dense pack, partial store ok; do not wait full.",
 "Mobility + Running Assault: keep strafing while firing, penalty -31.5% derived.",
 "Second shot only for magic/rare survivors. Derived ~1.1 shots/pack."]
g["play"][0]["rule"] = "Fast Clear mode default. Herald on, Bursting still out."
g["rules"][0]["items"] = [
 "Level 26: Herald on — straggler rate drops? Count shots/pack before/after",
 "Level 45: Deadly Poison II + Mobility; pack 1 shot + spread or bow weak",
 "3rd trial 60+: Running Assault firing speed; GPU temp/FPS dense maps vs meta",
 "Maps: shots/pack target ~1.1 derived, deaths (thinner Deflection), mana/flask",
 "4th trial 75+: Acidic conversion + flask throws/boss; boss kill time Withering toggle",
 "FAIL two: GPU mode toggle (Herald off) or fallback meta respec"]
g["rules"][2]["items"] = [
 "Revised density: bursts + Fork + extra arrow + Herald tint; NO Bursting explosions (meta up to ~10/sec derived)",
 "Expected low-moderate, below meta, above old Plague Bank/Radiance — MEASURE GTX 1660 SUPER",
 "If hot: Herald OFF Withering ON maps, remove extra-arrow rune, 60 FPS cap FSR Quality"]
for st in D["stepByStepGuide"]:
    if st["stage"].startswith("Stage 2"):
        st["goal"] = "Herald clear online 26, Mobility, rune/quiver magnitude items."
        st["rotation"] = "Packs Poisonburst + Herald spread; bank Astral nova. Boss Vine/Gas/pods."
        st["extras"] = "TEST 26 shots/pack drop with Herald."
    if st["stage"].startswith("Stage 3"):
        st["goal"] = "Running Assault 3rd trial, Herald/Withering toggle, Spirit 120."
        st["ascendancy"] = "3rd trial: Running Assault. Brew/Acidic delayed 4th."
        st["rotation"] = "Fast Clear maps; boss toggle Withering + Gas pods."
    if st["stage"].startswith("Stage 4"):
        st["goal"] = "Brew Concoction 4th trial Acidic cash-in, 150 Spirit endgame both auras."
        st["ascendancy"] = "4th trial: Brew Concoction Acidic. Retire Gas Arrow."
D["stepByStepNote"] = "Fast-clear revision untested. Herald 26, Running 3rd, Acidic 4th. Checkpoints pass/fail; fallback meta cheap."
# gear rows: flask + weapon notes
for r in D["endgameGearGuide"]["rows"]:
    if r["slot"] in ("Weapon", "Bow"):
        r["why"] = str(r.get("why", "")) + " Socket Ancient Rune of Splinters req30, later Countess Seske req50."
    if r["slot"] in ("Quiver",):
        r["name"] = "Murkshaft req39 -> rare Toxic/Primed quiver"
        r["why"] = "Poison magnitude + mana on kill early; rare magnitude/+1 projectile endgame."
D["endgameGearGuide"]["note"] = ("Fast-clear revision gear: extra-arrow rune, Murkshaft, Icefang, Tacati core, "
 "30-35% MS boots, Emerald jewel, Spirit 120->150. Minimums derived, prices dated snapshots.")
BUILD["detail"] = D


# ---- insert as build #28 (idempotent), cross-link meta, sources, meta
existing = [i for i, b in enumerate(k["builds"]) if b["id"] == BUILD["id"]]
if existing:
    k["builds"][existing[0]] = BUILD
else:
    k["builds"].append(BUILD)
meta_b = next(b for b in k["builds"] if b["id"] == "poisonburst-pathfinder")
cross = " ORIGINAL twist variant: Plague Bank Pathfinder (#/build/plague-bank-pathfinder) — no Herald/Bursting chains, bank + Acidic cash-in, untested."
if "plague-bank-pathfinder" not in meta_b["summary"]:
    meta_b["summary"] += cross
have = {s["url"] for s in k["sources"]}
for s, use in [(SOURCES[3], "Plague Bearer/Acidic/Toxic Residue exact mechanics for original Plague Bank design")]:
    if s["url"] not in have:
        k["sources"].append({"name": s["creator"].split(" (")[0] + " — " + s["title"],
                             "type": "database", "url": s["url"], "use": use})
k["meta"]["detailResearch"] = (
    "28 builds with detailed guides (20 sourced, 5 partial, 3 original-derived), "
    "per-class gear guides for all 10 classes (slot stat priorities + real base icons), "
    "plus detailed beginner, crafting, boss, farming, mechanics, item and skill guides. "
    "Gaps are shown per section. Shadow Solo Leveling Assassin #27 added 2026-12-26. "
    "Poisonburst Pathfinder upgraded partial -> full guide 2026-12-26. "
    "Plague Bank Pathfinder #28 added 2026-12-26 (ORIGINAL untested twist: no Herald/Bursting chains, "
    "Plague Bearer bank + Acidic Concoction cash-in; fast-clear revision Herald toggle + Mobility, no Bursting explosions).")
k["meta"]["researchedAt"] = "2026-12-26"
P.write_text(json.dumps(k, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print("builds", len(k["builds"]), "sources", len(k["sources"]),
      "gemIcons", len(k["gemIcons"]))
