#!/usr/bin/env python3
"""Upgrade poisonburst-pathfinder partial -> full guide (idempotent).

Jack 2026-12-26: "make it but make best .. high research first".
Researched 2026-12-26, patch 1.0.1, three research tracks:
skills/supports/ascendancy/Spirit (GGG 1.0.1 notes Dec 23, game-data
extracts 1.0.1.2.2, Mobalytics DB + leveling guide updated Dec 25,
Maxroll Crouching_Tuna via ARPGDB secondary Dec 14, poe-vault Dec 17,
RaidDex Dec 15, VietRPG theorycraft Dec 20); gear/ladder/DPS
(poe.ninja samples Dec 24-26, poebuilds.cc PoB Dec 10/15 with
provenance warnings); leveling/gameplay/endgame (swap-timing and
ascendancy-fork conflicts resolved/labelled).
Preserves unpushed Shadow guide #27. Tree DERIVED 123/123 Ranger.
Then: python3 research_engine.py export
"""
import json
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))

W = 'https://www.poe2wiki.net/images/'
NEW_ICONS = {
 'Acidic Concoction': (W+'8/88/Acidic_Concoction_skill_icon.png', 'Acidic Concoction skill icon.png'),
 'Stormcaller Arrow': (W+'d/d8/Stormcaller_Arrow_inventory_icon.png', 'Stormcaller Arrow inventory icon.png'),
 'Long Fuse I': (W+'6/6e/Long_Fuse_I_inventory_icon.png', 'Long Fuse I inventory icon.png'),
 "Arakaali's Lust": (W+'b/b9/Arakaali%27s_Lust_inventory_icon.png', "Arakaali's Lust inventory icon.png"),
 'Dualstring Bow': (W+'2/29/Dualstring_Bow_inventory_icon.png', 'Dualstring Bow inventory icon.png'),
 'Tribal Bow': (W+'7/74/Tribal_Bow_inventory_icon.png', 'Tribal Bow inventory icon.png'),
 'Visceral Quiver': (W+'2/21/Visceral_Quiver_inventory_icon.png', 'Visceral Quiver inventory icon.png'),
 'Two-Point Quiver': (W+'9/94/Two-Point_Quiver_inventory_icon.png', 'Two-Point Quiver inventory icon.png'),
 'Lizardscale Boots': (W+'a/a2/Lizardscale_Boots_inventory_icon.png', 'Lizardscale Boots inventory icon.png'),
 'Hooded Mask': (W+'9/91/Hooded_Mask_inventory_icon.png', 'Hooded Mask inventory icon.png'),
 'Studded Vest': (W+'5/5a/Studded_Vest_inventory_icon.png', 'Studded Vest inventory icon.png'),
 'Sectioned Bracers': (W+'4/42/Sectioned_Bracers_inventory_icon.png', 'Sectioned Bracers inventory icon.png'),
 'Stellar Amulet': (W+'2/22/Stellar_Amulet_inventory_icon.png', 'Stellar Amulet inventory icon.png'),
 'Topaz Ring': (W+'9/99/Topaz_Ring_inventory_icon.png', 'Topaz Ring inventory icon.png'),
 'Amethyst Ring': (W+'6/6d/Amethyst_Ring_inventory_icon.png', 'Amethyst Ring inventory icon.png'),
 'Plate Belt': (W+'6/69/Plate_Belt_inventory_icon.png', 'Plate Belt inventory icon.png'),
 'Wayfarer Jacket': (W+'5/54/Wayfarer_Jacket_inventory_icon.png', 'Wayfarer Jacket inventory icon.png'),
 'Velour Shoes': (W+'e/ee/Velour_Shoes_inventory_icon.png', 'Velour Shoes inventory icon.png'),
 # No wiki icon found 2026-12-26: labelled representative-base art.
 'Chieftain Bow': (W+'7/74/Tribal_Bow_inventory_icon.png', 'Tribal Bow inventory icon.png (representative base; Chieftain Bow icon not on wiki yet)'),
 'Warmonger Bow': (W+'7/74/Tribal_Bow_inventory_icon.png', 'Tribal Bow inventory icon.png (representative base; Warmonger Bow icon not on wiki yet)'),
 'Obliterator Bow': (W+'7/74/Tribal_Bow_inventory_icon.png', 'Tribal Bow inventory icon.png (representative base; Obliterator Bow icon not on wiki yet)'),
 'Toxic Quiver': (W+'2/21/Visceral_Quiver_inventory_icon.png', 'Visceral Quiver inventory icon.png (representative base; Toxic Quiver icon not on wiki yet)'),
 'Falconer\'s Jacket': (W+'5/54/Wayfarer_Jacket_inventory_icon.png', 'Wayfarer Jacket inventory icon.png (representative base; Falconer\'s Jacket icon not on wiki yet)'),
 'Kamasan Tiara': (W+'9/91/Hooded_Mask_inventory_icon.png', 'Hooded Mask inventory icon.png (representative base; Kamasan Tiara icon not on wiki yet)'),
 'Drakeskin Boots': (W+'a/a2/Lizardscale_Boots_inventory_icon.png', 'Lizardscale Boots inventory icon.png (representative base; Drakeskin Boots icon not on wiki yet)'),
 'Persistent Ground II': (W+'9/9c/Persistent_Ground_I_inventory_icon.png', 'Persistent Ground I inventory icon.png'),
 'Toxic Residue': (W+'2/29/Dualstring_Bow_inventory_icon.png', 'Dualstring Bow inventory icon.png (representative; Toxic Residue is new in 1.0.1, no wiki icon yet)'),
}
for name, (url, src) in NEW_ICONS.items():
    k['gemIcons'][name] = {'iconUrl': url, 'iconSource': f'PoE2 Wiki file: {src}'}
GI = k['gemIcons']
def icon(name):
    e = GI[name]
    return {'iconUrl': e['iconUrl'], 'iconSource': e['iconSource']}

# ---------------- derived tree: Ranger core -> extra -> scored fill = 123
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
    root = next(i for i, n in enumerate(N) if n[3] == 4 and 2 in n[7])  # Ranger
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
        (55, "Fast Acting Toxins: damaging ailments deal damage 12% faster"),
        (30695, "Vile Wounds: 33% hit damage vs Ailmented enemies"),
        (43088, "Agonising Calamity: 40% chaos damage while Herald of Plague active"),
        (47853, "Bond of the Mamba: 4% physical as extra chaos (companion line wasted)"),
        (17854, "Escape Velocity: 3% movement speed, 30% evasion"),
        (48198, "Step Like Mist: 4% movement speed, mana regen, Dex/Int"),
        (49220, "Flow Like Water: skill speed, Dex/Int (attribute pressure)"),
        (59720, "Beastial Skin: 100% evasion from body armour"),
        (55193, "Subterfuge Mask: evasion from helmet ES"),
        (34324, "Spectral Ward: ES from body-armour evasion"),
        (62984, "Mindful Awareness: evasion + ES"),
        (51707, "Enhanced Reflexes: evasion, deflection from evasion, Dexterity"),
    ]
    extra = [
        (50884, "mixed", "Primal Sundering: attack AoE (elemental penetration wasted on poison)"),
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
    for tid, role, why in extra:
        if len(alloc) > 112:
            break
        add_path(tid)
        targets.append({"name": N[by_id[tid]][4], "id": tid, "role": role,
                        "why": why, "note": "Extra/mixed target: take after core, drop first if points are tight."})
    def stats(i):
        return N[i][5].lower()
    bad = ["minion", "crossbow", "sword", "trap", "totem", "companion",
           "slam", "mace", "axe", "staff", "wand", "sceptre", "shield",
           "melee", "dagger", "spell damage", "armour", "stun threshold",
           "grenade", "banner", "war cry", "herald of ash", "herald of ice",
           "herald of thunder", "lightning damage", "cold damage",
           "fire damage", "ignite", "freeze", "shock"]
    def score(i):
        s = stats(i)
        if any(b in s for b in bad):
            return -99
        sc = 0
        for kw, w in [("poison", 4), ("chaos", 3), ("evasion", 3),
                      ("energy shield", 3), ("projectile", 2), ("bow", 3),
                      ("movement speed", 2), ("maximum life", 1),
                      ("dexterity", 1), ("intelligence", 1), ("damage", 1),
                      ("resistance", 1), ("mana", 1), ("deflection", 2),
                      ("accuracy", 1), ("attack speed", 1), ("critical", 1),
                      ("ailment", 2), ("duration", 1), ("flask", 1)]:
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
        "ascendancyNodeIds": [14508, 29074, 9798, 24868, 33736, 61991, 12183, 16433],
        "ascendancyTargets": [
            {"name": "Overwhelming Toxicity", "id": 29074, "why": "Overwhelming Toxicity: double poison limit, 50% less poison duration (Act 2 trial)"},
            {"name": "Relentless Pursuit", "id": 24868, "why": "Relentless Pursuit: speed unaffected by Slows (Act 3 trial)"},
            {"name": "Running Assault", "id": 61991, "why": "Running Assault: 40% less movement penalty while attacking, no Heavy Stun sprinting (3rd trial)"},
            {"name": "Path Seeker", "id": 16433, "why": "Path Seeker: +4 passive points + other class start (4th trial; Mobalytics Dec 22 route). Fork: Acidic Concoction or Sustainable Practices instead — see gaps"},
        ],
        "targets": targets,
        "stages": {"leveling": node_ids[:40], "earlyMaps": node_ids[:85],
                   "core": node_ids[:core_points], "endgame": node_ids},
        "basis": "derived-from-priorities", "confidence": "medium",
        "source": "Derived 2026-12-26: target notables from Mobalytics/RaidDex/Maxroll-via-ARPGDB priorities (poison limit/duration/magnitude, movement, evasion/ES), auto-pathed on GGG tree 1.0.0. Not a guide author's exact tree; planner data is 1.0.0 while game is 1.0.1. Path Seeker grants +4 extra passive points beyond the 123 shown (travel node +1 more).",
        "points": 123, "ascendancyPoints": 8,
        "gaps": ["Tree is derived, not copied from a guide planner export; verify notable names/tooltips in game before respec.",
                 "4th ascendancy notable is a fork (Path Seeker shown; Acidic Concoction / Sustainable Practices alternatives labelled in guide)."],
    }

TREE = build_tree()
print("tree points", TREE["points"], "core", TREE["corePoints"],
      "targets", len(TREE["targets"]))

SOURCES = [
    {"creator": "Mobalytics Poison Pathfinder (leveling guide updated Dec 25 2026, patch note Dec 22)", "title": "Poison Pathfinder League Start Build (Leveling & Endgame)", "url": "https://mobalytics.gg/poe-2/builds/poisonburst-arrow-pathfinder-leveling"},
    {"creator": "ARPGDB (updated Dec 26 2026; Crouching_Tuna Maxroll summary, guide updated Dec 14, secondary)", "title": "Poisonburst Arrow Pathfinder Build (1.0)", "url": "https://arpgdb.com/path-of-exile-2/guides/poisonburst-arrow-pathfinder-build/"},
    {"creator": "PoE Vault (updated Dec 17 2026, pre-1.0.1)", "title": "Poison Pathfinder Endgame Build", "url": "https://www.poe-vault.com/poe2/ranger/pathfinder/poison-build-guide"},
    {"creator": "RaidDex (updated Dec 15 2026, 1.0.0)", "title": "PoE2 Poison Ranger Build: Poisonburst Arrow", "url": "https://raiddex.com/en/path-of-exile-2/builds/poisonburst-arrow-pathfinder"},
    {"creator": "VietRPG (published Dec 20 2026, THEORYCRAFT — not played, PoB numbers)", "title": "PoE2 Ranger Build: Poison Pathfinder (1.0 Theorycraft)", "url": "https://www.vietrpg.com/en/guides/path-of-exile-2/builds/poison-pathfinder-ranger-build"},
    {"creator": "poe.ninja (Pathfinder samples fetched Dec 24-26 2026)", "title": "Pathfinder ladder — Conquerors of Wraeclast", "url": "https://poe.ninja/poe2/builds/conquerorsofwraeclast?class=Pathfinder"},
    {"creator": "Path of Evening via poebuilds.cc (PoB calculation, Dec 10 2026 pre-launch plan)", "title": "Poisonburst Arrow Pathfinder Build — 630k combined DPS PoB", "url": "https://www.poebuilds.cc/poe2/build/Gd6s9dgvGW8"},
    {"creator": "Grinding Gear Games", "title": "GGG 1.0.1 patch notes (Dec 23 2026)", "url": "https://pathofexile2.com/community/post/24252"},
]

def gl(skill, supports, notes):
    return {"skill": skill, "supports": supports, "notes": notes, **icon(skill)}

def gear(slot, priorities, budget, endgame, icon_name):
    return {"slot": slot, "priorities": priorities, "budgetOption": budget,
            "endgameOption": endgame, **icon(icon_name)}

BUILD = {
 "id": "poisonburst-pathfinder",
 "name": "Poisonburst Arrow Pathfinder",
 "class": "Ranger", "ascendancy": "Pathfinder", "tier": "A",
 "difficulty": "Easy", "budget": "Low",
 "mapping": 5, "bossing": 4,
 "mainSkill": "Poisonburst Arrow",
 "creator": "Mobalytics Poison Pathfinder + Crouching_Tuna Maxroll route, adapted for Jack",
 "kind": "community-opinion", "confidence": "medium-high", "version": "1.0.1",
 "summary": "Fastest movement + 1-button area kill for Jack: Poisonburst Arrow poisons the whole pack, Bursting Plague explodes deaths, Herald of Plague spreads each poison to 3-5 enemies (1.0.1). Pathfinder speed is unaffected by Slows, Running Assault cuts the firing movement penalty, sprint cannot be Heavy Stunned. Maps = 1 button once bow is good; bosses = Gas Arrow cloud + Toxic Growth pods combo, ~3s ramp, not instant delete. Endgame: A-tier build (Maxroll Dec 23; Chayula version S-tier), guides claim pinnacle-capable, PoB setups 465-630k DPS (dated calculations, see gaps). Tradeoff: squishy evasion/ES, mana sustain tax, gas clouds + Herald chain explosions = medium GPU load (analysis, unmeasured) on GTX 1660 SUPER.",
 "strengths": [
  "Fastest movement feel: slow immunity (Relentless Pursuit), 40% less firing penalty (Running Assault), sprint stun immunity",
  "1-button map clear: Poisonburst + Bursting Plague + Herald of Plague spread 3-5 (1.0.1 buff)",
  "Cheap start: vendor physical bow, Slivertongue req 39 near-free (~1 Exalted snapshot Dec 21), claimed to carry to T15",
  "Scales to endgame: bow physical, gem levels, poison magnitude/stacks, crit; 6-8 poison stacks doubled by ascendancy",
  "Runs slow map mods free: Temporal Chains and Chilled Ground do nothing to your speed",
 ],
 "weaknesses": [
  "Boss is 3-5 buttons with ramp: Vine/Despair/Gas/Toxic Growth, damage vanishes seconds after you stop shooting (duration halved)",
  "Squishy: evasion is RNG, physical max hit ~2.4-6.5k in endgame samples, landed slam can one-shot",
  "Mana sustain is the build's biggest problem (poe-vault): leech/jewel/flask setup required, Gas Arrow spam drains",
  "Firing penalty -70% movement before Running Assault (3rd trial), about -42% after (derived): fire, move, fire",
  "Endgame bow is the money: high physical DPS + levels + crit rare; cheap start, expensive ceiling",
 ],
 "skills": ["Poisonburst Arrow", "Toxic Growth", "Gas Arrow", "Vine Arrow",
            "Plague Bearer", "Herald of Plague", "Wind Dancer", "Ghost Dance",
            "Despair", "Lightning Arrow"],
 "supports": "Poisonburst Arrow: Deadly Poison II, Bursting Plague, Escalating Poison, Fork, Heft (swap Swift Affliction II / Brutality II / Rigwald's Ferocity set-2). Toxic Growth: Concentrated Area, Long Fuse II, Deadly Poison II, Escalating Poison, Arakaali's Lust. Gas Arrow: Persistent Ground II, Encroaching Ground, Deadly Poison II, Magnified Area II. Spirit: Plague Bearer 30 + Herald of Plague 30 + Wind Dancer 30 + Ghost Dance 30 = 120 (campaign gives 100; +20 Spirit gear or drop one).",
 "gear": [
  "Physical bow first: % physical + flat physical, +projectile levels, crit; attack speed low value",
  "Slivertongue req 39 budget bridge; endgame Chieftain/Warmonger/Obliterator rare req 76-78, 163 Dex",
  "Movement-speed boots, evasion/ES rares, resistances capped, mana leech ring/gloves/bow",
 ],
 "passive": "Poison limit 8 (Stacking + Building Toxins, doubled), duration (Lasting/Escalating Toxins, Toxic Sludge), magnitude (Crippling/Leeching Toxins), movement (Escape Velocity, Step Like Mist), evasion/ES hybrid (Beastial Skin, Subterfuge Mask, Spectral Ward). Derived tree 123/123, ascendancy Overwhelming Toxicity -> Relentless Pursuit -> Running Assault -> Path Seeker (fork: Acidic Concoction / Sustainable Practices).",
 "sources": [s["url"] for s in SOURCES],
 "verification": "Researched 2026-12-26 patch 1.0.1: Mobalytics leveling updated Dec 25 (patch note Dec 22), ARPGDB/Crouching_Tuna Maxroll summary Dec 14 (secondary, stale numbers corrected), poe-vault Dec 17, RaidDex Dec 15, VietRPG theorycraft Dec 20 (labelled), poe.ninja Pathfinder samples Dec 24-26, poebuilds.cc PoB Dec 10/15 (provenance warnings), GGG 1.0.1 notes Dec 23. Conflicts labelled in gaps. Tree derived on GGG 1.0.0 data.",
 "progression": {
  "kind": "ai-analysis",
  "note": "Stage synthesis from Mobalytics/poe-vault/RaidDex/Maxroll-via-ARPGDB; minimums are derived shopping floors, prices dated snapshots — check live trade before spending.",
  "leveling": [
   "Act 1 levels 1-13: Lightning Arrow + Lightning Rod (one poison stack makes Poisonburst weak early). Herald of Thunder level 10.",
   "Level 14 swap: Poisonburst Arrow + Toxic Growth + Plague Bearer (King skull +30 Spirit). Weak bow? Stay Lightning Arrow until first trial (Maxroll fallback).",
   "Level 22 Gas Arrow boss combo; Act 2 trial Overwhelming Toxicity; Herald of Plague unlock 26; Despair 31.",
  ],
  "earlyMaps": [
   "Cap elemental resistances 75%, chaos rising; 25%+ MS boots; Spirit 120 plan (+20 gear or drop one 30).",
   "Mana fix before pushing tier: leech ring/gloves/bow + Sapphire 2% mana-on-kill jewel + best mana flask.",
   "GPU test on GTX 1660 SUPER: Herald chain explosions + gas clouds in dense packs; settings in Gameplay rules.",
  ],
  "endgame": [
   "Endgame rare bow req 76-78 (Chieftain +1 poison / Warmonger pDPS / Obliterator pustules), +3 projectile amulet, crit quiver.",
   "Guides claim T15 + pinnacle capable (Mobalytics Dec 22, poe-vault Dec 17); no timed 1.0.1 uber kills found — labelled.",
   "PoB DPS 465-630k dated Dec 10/15 calculations; poe.ninja DoT display is per-skill model, not total boss DPS.",
  ],
 },
 "detail": {
  "basis": "sourced", "confidence": "medium-high",
  "verification": "Guides checked 2026-12-26 (Mobalytics Dec 25, ARPGDB/Maxroll summary Dec 14 secondary, poe-vault Dec 17, RaidDex Dec 15, VietRPG theorycraft Dec 20) + poe.ninja samples Dec 24-26 + GGG 1.0.1 notes. Stale guide numbers corrected against game data (50% less duration, 40% Running Assault, Deadly Poison II area 45). Stage order derived where guides differ, labelled in gaps.",
  "sources": SOURCES,
  "leveling": [
   "Act 1 levels 1-13: Lightning Arrow (Rapid Attacks I, Lightning Attunement) + Lightning Rod (Multishot I) boss combo; Herald of Thunder level 10 (Magnified Area I). Vendor-check flat physical bow/gloves every 1-2 levels; Warden Bow base 11; MS boots.",
   "Level 14 swap (Mobalytics + poe-vault): Poisonburst Arrow + Toxic Growth + Plague Bearer (first Spirit gem, King in the Mists +30 Spirit). Vine Arrow level 6 slow plant for bosses. Deadly Poison I from area level 16. Weak physical bow: stay Lightning Arrow until first trial (Maxroll route), not a failure.",
   "Levels 22-35: Gas Arrow 22 = boss combo (cloud + Toxic Growth pods). Act 2 trial (Sekhemas area 22) -> Overwhelming Toxicity (double stacks, 50% less duration). Herald of Plague unlock 26 (30 Spirit, 48 Dex). Despair 31 (57 Int).",
   "Levels 35-45: Lesser Jeweller's 3rd sockets Poisonburst first, Toxic Growth second. Slivertongue req 39 wearable if bought (built-in Fork/Pierce + mana leech, frees Fork slot). Fork support area 33+ clear. Act 3 trial -> Relentless Pursuit (slow immunity).",
   "Levels 45-65: Deadly Poison II area 45 (tier-4 support, 100% more magnitude) replaces I. Greater Jeweller's 4th sockets. Bow bases Tribal 50 (+1 poison), Adherent 59. Cap resistances before maps (penalty -60% at 65).",
   "Early maps: Poisonburst alone clears packs once bow is good, Toxic Growth rares/bosses only. 3rd trial (Barya 60+) -> Running Assault. Perfect Jeweller's 5th sockets area 65+.",
  ],
  "ascendancyOrder": [
   "Overwhelming Toxicity (Act 2 trial: double poison limit, 50% less poison duration — 50% is correct, 35% in some guides is stale)",
   "Relentless Pursuit (Act 3 trial: your speed is unaffected by Slows — Temporal Chains/Chilled Ground nullified)",
   "Running Assault (3rd trial Barya 60+: 40% less movement penalty while attacking, cannot be Heavy Stunned while Sprinting)",
   "Path Seeker (4th trial Barya/Ultimatum 75+: +4 passive points + other class start, Stormcaller swap shock tech — Mobalytics Dec 22 route). FORK: Acidic Concoction (poe-vault/Maxroll boss finisher) or Sustainable Practices (RaidDex defence, 60% evasion as elemental reduction)",
  ],
  "passivePriorities": [
   "Poison limit: Stacking Toxins + Building Toxins (+1 each; 6 stacks campaign, 8 tree-complete, doubled by ascendancy)",
   "Duration: Lasting Toxins +40%, Escalating Toxins up to +100%, Toxic Sludge +40% vs Slowed (duration halved by ascendancy)",
   "Magnitude: Crippling Toxins 25%, Leeching Toxins 30%, Fast Acting Toxins 12% faster, Agonising Calamity 40% chaos with Herald",
   "Movement: Escape Velocity, Step Like Mist (MS + mana regen + Dex/Int)",
   "Defence hybrid: Beastial Skin, Subterfuge Mask, Spectral Ward, Mindful Awareness, Enhanced Reflexes deflection",
   "Attributes: Dex 163 endgame bow, Int ~107 tiara/Despair; pick attribute travel early, guides' totals conflict",
  ],
  "keyUniques": [
   "Slivertongue — Zealot Bow req 39/70 Dex: flat phys, crit, life+mana leech, arrows Fork+Pierce. Downside low pDPS ~110-119. ~1 Exalted snapshot Dec 21; claimed to carry to T15 (Mobalytics Dec 9 pre-launch, poe-vault Dec 17)",
   "Plaguefinger — gloves req 4: all hit damage contributes to poison magnitude. Downside: cannot inflict elemental ailments (kills Stormcaller shock), no life/res. ~5 Exalted snapshot Dec 21",
   "Ryslatha's Coil — belt req 31: 30-40% more maximum phys, +80-100 life. Downside 30% less minimum phys, no resistances. Price not verified",
   "Rigwald's Ferocity — Lineage SUPPORT req 65, not an item: weapon set 2 = 30% more damage, 10% reduced attack speed; set 1 is a trap. Lock poison skills to set 2 or lose ~45% damage (poe-vault)",
   "Voltaxic Rift — Fanatic Bow req 79: lightning converted to chaos. Budget endgame stopgap (poe-vault/Maxroll) vs replaced by rare bow (RaidDex) — rare phys bow is ceiling. ~9 Exalted snapshot Dec 21",
   "Coward's Legacy — belt req 40: Low Life + Despair curse on you. NOT in Pathfinder guides; niche Chayula/low-life only, skip here",
  ],
  "rotation": [
   "Packs: Poisonburst Arrow only, fire while moving; Herald spread + Bursting Plague chain. Plague Bearer release on dense packs when charged.",
   "Rares: Toxic Growth at feet, detonate pods with Gas Arrow (22+) or Plague Bearer (before 22); keep Poisonburst firing for stacks.",
   "Boss: Vine Arrow down -> Despair (1.5s delay) -> Gas Arrow cloud -> Toxic Growth spam into cloud -> refresh Gas every ~4-5s. Pre-place 12 pustules before boss wakes.",
  ],
  "defenses": [
   "Evasion/ES hybrid: Beastial Skin, Subterfuge Mask, Spectral Ward, Ghost Dance ES restore, Wind Dancer stages",
   "Slow immunity + sprint stun immunity: positioning is defence; never hold position firing in telegraphs (-70%/-42% penalty)",
   "Resistances: elemental 75% cap before maps, chaos 50-75% endgame target (ladder samples 18-76%, several below cap — do not copy holes)",
   "Squishy warning: physical max hit ~2.4-6.5k endgame samples, 0% phys reduction; landed slam one-shots. Sustainable Practices fork adds elemental reduction",
  ],
  "budgetUpgrades": [
   "1. Physical bow every act (biggest lever: poison magnitude from phys/chaos hit), vendor-check every level",
   "2. Slivertongue req 39 + Plaguefinger gloves (cheap uniques, dated snapshots ~1-5 Exalted Dec 21)",
   "3. Mana sustain: leech ring/gloves/bow + Sapphire 2% mana-on-kill jewel + best mana flask",
   "4. MS boots 25%+, life/resistance evasion-ES rares, +Spirit amulet/body for 120 Spirit",
   "5. Ryslatha's Coil, +projectile levels bow/quiver/amulet, crit scaling, endgame rare bow req 76-78",
  ],
  "endgameScaling": [
   "Damage per hit: bow physical > flat phys quiver/rings/gloves > gem levels > poison/ailment magnitude (three stacking stats) > crit; attack speed low value (stack cap)",
   "PoB DPS: 630k combined lvl 96 (Path of Evening Dec 10 pre-launch plan), 465k poison lvl 97 (Dopamine Hunter Dec 15, sheet cannot equip own gear — theoretical). poe.ninja DoT display 129-855k samples is per-skill model, not total boss DPS",
   "Boss extra: Toxic Growth detonations + Gas necrotic poison (outside stack limit) + Vine Arrow; ramp ~3s Poisonburst-only, pods ramp faster",
   "Ladder Dec 20: Pathfinder 2% of characters, Poisonburst on 37% of Pathfinders (Dec 14 snapshot said 55% — methodology/date conflict). Maxroll Dec 23: build A-tier, Chayula version S-tier",
  ],
  "mappingTips": [
   "Fire into pack edge while moving through; Herald spread 3-5 (1.0.1) + Bursting explosions chain pack to pack",
   "Plague Bearer release on dense packs; Toxic Growth only tanky rares once bow is good",
   "Slow mods free: Temporal Chains/Chilled Ground do nothing. Mana-recovery/-max-res mods still hurt (inference, labelled)",
   "Movement: boots 25-35% + slow immunity; ladder total MS samples +36 to +95% modifier",
  ],
  "bossingTips": [
   "Pre-place Toxic Growth: 3 volleys = 12 pustules before boss active, Gas Arrow detonates (RaidDex)",
   "Vine Arrow plants (up to 3) before spawn: 40% slow + chaos DoT, poisoned plant adds poison DPS share",
   "Despair first (1.5s delay, -41 to -49% chaos res), then Gas -> Toxic Growth spam, refresh Gas ~4-5s",
   "Mobile boss leaving cloud is the friction: reposition cloud, do not chase firing at -70% penalty in slams",
   "Acidic fork: max stacks -> Acidic Concoction converts to Necrotic + refreshes, restack. Path Seeker fork: Stormcaller swap shock (magnitude hit-dependent, +70% claim unverified; Plaguefinger blocks it)",
  ],
  "gaps": [
   "4th ascendancy fork untested head-to-head in 1.0.1: Path Seeker (Mobalytics Dec 22, this guide) vs Acidic Concoction (poe-vault/Maxroll) vs Sustainable Practices (RaidDex, 58% ladder). Jack decides; respec possible.",
   "Swap timing: level 14 (Mobalytics/poe-vault, this guide) vs ~16 (RaidDex) vs after trial 22 (Maxroll) vs level 1 (VietRPG theorycraft, unplayed). Fallback labelled.",
   "No timed 1.0.1 pinnacle/uber/simulacrum kills found; all-content claims are guide assertions pre-1.0.1. T15 mapping best-supported.",
   "Toxic Residue (new 1.0.1 support) in no guide yet: projectiles through Gas cloud poison on hit +15% magnitude — untested, optional experiment.",
   "Prices are dated snapshots (Dec 21 uniques, Dec 9-17 claims); no live trade check. Per-stage bow pDPS targets not published — anchors only.",
   "Tree derived on GGG 1.0.0 planner data (game 1.0.1); support stage order derived where guides differ. GPU ranking is effect-density analysis, not measured.",
  ],
 }
}

D = BUILD["detail"]
D["gemLinks"] = [
 gl("Poisonburst Arrow", ["Deadly Poison II", "Bursting Plague", "Escalating Poison", "Fork", "Heft"],
    "MAIN SKILL, weapon set 2 if Rigwald's Ferocity used. Level 14 swap (tier 1 gem, usable level 1). Burst does not Hit but Poisons as though Hitting: Deadly Poison 30% less hit is free, 100% more magnitude counts. Gem 20: 274% attack damage, 2.4m radius, 4s poison, 38 mana. Leveling: Escalating Poison + Deadly Poison I, Bursting Plague, Fork area 33+, Deadly Poison II area 45. Swaps: Swift Affliction II / Brutality II / Rigwald's Ferocity (set 2 only). Fork penalty applies to poison, traded for coverage."),
 gl("Toxic Growth", ["Concentrated Area", "Long Fuse II", "Deadly Poison II", "Escalating Poison", "Arakaali's Lust"],
    "BOSS skill, level 14 (tier 5). 4 pustules per cast, limit 12, 64 mana gem 20. Poisoned pustules detonate faster/harder. Leveling: Concentrated Area + Deadly Poison I first, Long Fuse I, Arakaali's Lust req 65 endgame (8% more per poison, max 40%). Pre-place 12 pustules before boss wakes."),
 gl("Gas Arrow", ["Persistent Ground II", "Encroaching Ground", "Deadly Poison II", "Magnified Area II", "Prolonged Duration II"],
    "Level 22 (tier 7). Cloud 4s inflicts Necrotic Poison outside stack limit, detonates Toxic Growth pods. 62 mana gem 20 — mana drain, best mana flask. Persistent Ground II: cloud only ends on duration expiry. Leveling: Persistent Ground I + Encroaching Ground first. Toxic Residue (new 1.0.1, untested in guides) optional swap: projectiles through cloud poison on hit +15% magnitude."),
 gl("Vine Arrow", ["Deadly Poison II", "Prolonged Duration II", "Concentrated Area", "Overabundance II"],
    "Level 6 (tier 3). Plant slows 40%, chaos DoT, poisoned plant adds 50-67% of poison DPS. Up to 3 plants, 12s duration. Boss opener + Toxic Sludge duration synergy."),
 gl("Plague Bearer", ["Chaos Mastery"],
    "30 Spirit, level 10 (tier 4 Spirit, first Spirit gem from King in the Mists). Stores 6% of poison DPS, release = unscalable physical nova + Necrotic Poison. Detonates Toxic Growth pods before Gas Arrow 22; dense-pack release in maps."),
 gl("Herald of Plague", ["Chaos Mastery"],
    "30 Spirit, unlock level 26 (tier 8 Spirit, 48 Dex). Each poison on killed enemy spreads to 3-5 enemies (1.0.1, was 1). Clear engine with Bursting Plague. Adopt when Spirit allows, not at unlock if pool short."),
 gl("Wind Dancer", [],
    "30 Spirit, level 10. Evasion stages + Gale Force knockback when hit. Defensive Spirit pick; ladder 55% of Pathfinders (Dec 20)."),
 gl("Ghost Dance", [],
    "30 Spirit, level 10, Dex+Int. Ghost Shrouds restore ES = 2% of evasion/s when hit. Needs evasion/ES gear to matter. Total Spirit 120 with Plague+Herald+Wind: +20 gear or drop one."),
 gl("Despair", ["Heightened Curse", "Cursed Ground"],
    "Level 31 curse (tier 9, 57 Int). -41 to -49% chaos resistance, 1.5s application delay, 89-178 mana. Boss opener. Blasphemy variant reserves 60 Spirit with 41-47% less magnitude — manual cast is default here."),
 gl("Lightning Arrow", ["Rapid Attacks I", "Lightning Attunement"],
    "LEVELING levels 1-13 only. Pack clear while one poison stack makes Poisonburst weak. Beams chain to Lightning Rods. Retire at level 14 swap (or first trial fallback)."),
 gl("Lightning Rod", ["Multishot I"],
    "LEVELING levels 1-13. Plant rods in pack/boss, Lightning Arrow beams trigger bursts. Retire with Lightning Arrow."),
 gl("Stormcaller Arrow", [],
    "OPTIONAL Path Seeker fork, weapon swap set. Embeds, 500% more shock chance, shocks as though 50% more damage. Shock magnitude hit-dependent (+70% claim unverified). Traps: Plaguefinger prevents elemental ailments; Slivertongue Fork breaks embed — swap set needs non-forking bow."),
 gl("Acidic Concoction", [],
    "OPTIONAL Acidic fork (Brew Concoction ascendancy, unarmed set 1). Consumes 5 mana flask charges, converts all regular poison to Necrotic + refreshes duration, leaves gas cloud. Boss finisher replacing Gas Arrow detonator role. Extra button + flask charge competition."),
]
D["gearBySlot"] = [
 gear("Bow", "% physical + flat physical, +projectile levels, crit chance/damage; attack speed low value",
      "Vendor physical bow every act: Warden 11, Recurve 16, Composite 22, Dualstring 28, Cultist 33, Zealot 39. Slivertongue req 39 bridge (~1 Exalted Dec 21 snapshot).",
      "Chieftain Bow req 76 (+1 poison) / Warmonger req 77 (highest base pDPS) / Obliterator req 78 (more pustules), 163 Dex: high phys, +levels, crit. PoB anchors 412-492 pDPS; 600+ beats top Voltaxic (one player).", "Tribal Bow"),
 gear("Quiver", "Flat physical, % bow damage, +1 projectile levels, crit",
      "Toxic Quiver req 39 (15-25% poison magnitude implicit, RaidDex pick) or flat phys rare; mana-on-kill roll helps maps.",
      "Visceral Quiver req 61 (20-30% crit chance, poe-vault/PoB pick): flat phys, +1 projectile, crit. Cadiro's Gambit req 66 variant (~0.31 Divine Dec 21, not cheap).", "Visceral Quiver"),
 gear("Weapon Set 2 / Swap", "Rigwald's Ferocity set-2 lock or Stormcaller shock bow",
      "Nothing early: one bow set until maps. Do not split currency.",
      "Poison skills locked weapon set 2 for Rigwald's Ferocity 30% more damage, OR Path Seeker Stormcaller swap bow (non-forking). Wrong set costs ~45% damage.", "Dualstring Bow"),
 gear("Helmet", "Evasion/ES, life, resistances, crit endgame",
      "Hooded Mask style life/resistance rare; Goldrim req 10 optional resistance stopgap.",
      "Kamasan Tiara req 75 (107 Int, ES via Subterfuge Mask) crit chance + resistances. Alpha's Howl +60 Spirit Voltaxic variant only.", "Hooded Mask"),
 gear("Body Armour", "Evasion/ES, life, resistances, Spirit",
      "Studded Vest / Wayfarer Jacket style evasion rare, life + resistances.",
      "Falconer's Jacket req 75 (248 ev/76 ES, +5% MS implicit) or Sleek Jacket req 65 Spirit carrier; life, resistances, Spirit roll.", "Wayfarer Jacket"),
 gear("Gloves", "Flat physical, crit damage, life/resistances, mana leech option",
      "Plaguefinger req 4 (all damage feeds poison; downside no elemental ailments, no life/res) or Sectioned Bracers flat phys rare.",
      "Barbed/Polished Bracers flat phys + crit damage, life/resistances; 2-socket gloves chase. Drop Plaguefinger if Stormcaller shock used.", "Sectioned Bracers"),
 gear("Boots", "Movement speed first, life, resistances, evasion/ES",
      "Lizardscale Boots style MS rare 15-25%, life + resistances. Never swap MS for defence.",
      "Drakeskin Boots req 80 / Quickslip Shoes req 75: 30% MS (ilvl 65) to 35% (ilvl 82), life, resistances, deflection.", "Lizardscale Boots"),
 gear("Belt", "Life, resistances, Strength; Ryslatha's Coil damage option",
      "Plate Belt life/resistance rare. Ryslatha's Coil req 31 when resistances covered elsewhere.",
      "Ryslatha's Coil (more max phys, life; downside less min, no res) or Darkness Enthroned req 61 rune empower; Headhunter/Mageblood luxury last.", "Plate Belt"),
 gear("Amulet", "+projectile levels, Spirit, life, resistances, attributes",
      "Stellar Amulet attribute/resistance rare; Solar Amulet req 30 (+10-15 Spirit implicit) fixes Spirit.",
      "+3 projectile levels chase, +Spirit/global defences, life/resistances. Lunar Amulet ES variant in PoB setups.", "Stellar Amulet"),
 gear("Rings", "Flat physical, life, resistances, mana leech one ring",
      "Topaz/Amethyst Ring resistance rares, flat phys, mana leech from ~21. Prismatic req 35 all-res option.",
      "Double flat phys + life + resistances/chaos + accuracy (100% hit); Unset Ring req 44 only if extra skill slot needed.", "Amethyst Ring"),
 gear("Jewels", "Poison/chaos damage, evasion/ES, Sapphire mana-on-kill",
      "Rare jewels life/damage filler; Sapphire Recover 2% Mana on Kill solves map mana.",
      "Heart of the Well (very frequent ladder), Against the Darkness, From Nothing chase jewels.", "Topaz Ring"),
 gear("Flask / Charms", "Best mana flask first, life flask, ailment charms",
      "Mana flask new tiers 10/16/23/30/40/50/60 — Gas Arrow spam drains; life flask; resistance charm per act boss.",
      "Mana solved by leech/jewel, ailment + chaos charm set; Acidic fork competes for mana flask charges (5/use).", "Studded Vest"),
]
D["gemPickOrder"] = [
 {"order": 1, "when": "Level 1", "gemType": "skill", "pick": "Lightning Arrow", "why": "Act 1 clear; one poison stack makes Poisonburst weak early."},
 {"order": 2, "when": "Level 1", "gemType": "skill", "pick": "Lightning Rod", "why": "Boss/rare combo: rods + Lightning Arrow beams."},
 {"order": 3, "when": "Level 6", "gemType": "skill", "pick": "Vine Arrow", "why": "40% slow plant, boss damage, Toxic Sludge synergy."},
 {"order": 4, "when": "Level 10", "gemType": "spirit", "pick": "Herald of Thunder", "why": "Act 1 clear Spirit; retire at poison swap."},
 {"order": 5, "when": "Level 14", "gemType": "skill", "pick": "Poisonburst Arrow", "why": "Swap point (Mobalytics/poe-vault). Weak bow: delay to first trial."},
 {"order": 6, "when": "Level 14", "gemType": "skill", "pick": "Toxic Growth", "why": "Boss/rare pods; unlock fixes single-target at swap."},
 {"order": 7, "when": "Level 14", "gemType": "spirit", "pick": "Plague Bearer", "why": "30 Spirit, King skull. Detonates pods before Gas Arrow."},
 {"order": 8, "when": "Area 16+", "gemType": "support", "pick": "Deadly Poison I", "forSkill": "Poisonburst Arrow", "why": "Tier-2 support; poison link becomes real. Escalating Poison next."},
 {"order": 9, "when": "Level 22", "gemType": "skill", "pick": "Gas Arrow", "why": "Boss combo cloud + Toxic Growth. Mana drain starts: best flask."},
 {"order": 10, "when": "Level 22+", "gemType": "support", "pick": "Bursting Plague", "forSkill": "Poisonburst Arrow", "why": "Explosions on kill, clear chain with Herald spread."},
 {"order": 11, "when": "Area 25+", "gemType": "jeweller", "pick": "Lesser Jeweller's Orb (3rd support)", "forSkill": "Poisonburst Arrow", "why": "3rd socket main skill first, Toxic Growth second. One guaranteed Orok Campfire Act 3."},
 {"order": 12, "when": "Level 26", "gemType": "spirit", "pick": "Herald of Plague", "why": "30 Spirit unlock 26; adopt when pool allows. Spread 3-5 in 1.0.1."},
 {"order": 13, "when": "Level 31", "gemType": "skill", "pick": "Despair", "why": "Boss curse -41% chaos res; needs 57 Int."},
 {"order": 14, "when": "Area 33+", "gemType": "support", "pick": "Fork", "forSkill": "Poisonburst Arrow", "why": "Clear coverage; skip if Slivertongue built-in Fork worn."},
 {"order": 15, "when": "Area 45+", "gemType": "support", "pick": "Deadly Poison II", "forSkill": "Poisonburst Arrow", "why": "Tier-4 support area 45: 100% more magnitude replaces I. Then Toxic Growth/Gas copies."},
 {"order": 16, "when": "Area 45+", "gemType": "jeweller", "pick": "Greater Jeweller's Orb (4th support)", "forSkill": "Poisonburst Arrow", "why": "4th socket main, then Toxic Growth. Persistent Ground II area 55 for Gas."},
 {"order": 17, "when": "Level 65+", "gemType": "support", "pick": "Arakaali's Lust", "forSkill": "Toxic Growth", "why": "Lineage req 65: up to 40% more by poison count."},
 {"order": 18, "when": "Area 65+", "gemType": "jeweller", "pick": "Perfect Jeweller's Orb (5th support)", "forSkill": "Poisonburst Arrow", "why": "5th socket main (Heft), then Toxic Growth/Gas Arrow."},
]
D["gemPickOrderBasis"] = "derived"
D["gemPickOrderConfidence"] = "medium"
D["gemPickOrderGaps"] = ["Order derived from Mobalytics Dec 25 + poe-vault + RaidDex stage guides; swap timing conflicts labelled (14 vs 16 vs 22). Support area gates: Deadly Poison I 16, Fork 33, Deadly Poison II 45, Persistent Ground II 55."]
D["skillBar"] = {
 "basis": "suggested",
 "note": "SUGGESTED keybinds (WASD defaults) — not official, rebind freely. Poison skills weapon set 2 if Rigwald's Ferocity used.",
 "slots": [
  {"key": "LMB", "skill": "Move", "use": "Walk/sprint. Slow immunity + sprint stun immunity: keep moving.", "stage": "Always"},
  {"key": "RMB", "skill": "Poisonburst Arrow", "use": "1-button pack clear; maintain stacks on rares/boss.", "stage": "Packs + boss"},
  {"key": "Q", "skill": "Toxic Growth", "use": "Pods at rare/boss feet; pre-place 12 before boss wakes.", "stage": "Rare / boss"},
  {"key": "E", "skill": "Gas Arrow", "use": "Cloud under boss/pods, refresh every ~4-5s. Mana drain.", "stage": "Boss"},
  {"key": "R", "skill": "Plague Bearer", "use": "Release stored poison on dense packs; detonates pods pre-22.", "stage": "Packs / boss"},
  {"key": "T", "skill": "Vine Arrow", "use": "Slow plant before boss spawn, up to 3 plants.", "stage": "Boss"},
  {"key": "F", "skill": "Despair", "use": "Boss curse, 1.5s delay: cast before combo.", "stage": "Boss 31+"},
  {"key": "Ctrl+Q", "skill": "Herald of Plague", "use": "30 Spirit toggle ON once. Spread 3-5.", "stage": "Buff ON"},
  {"key": "Ctrl+E", "skill": "Wind Dancer", "use": "30 Spirit toggle ON once. Evasion stages.", "stage": "Buff ON"},
  {"key": "Ctrl+R", "skill": "Ghost Dance", "use": "30 Spirit toggle ON once. ES restore. Total 120 with Plague Bearer.", "stage": "Buff ON"},
  {"key": "Ctrl+T", "skill": "Lightning Arrow", "use": "Act 1 clear levels 1-13, retire at swap.", "stage": "Leveling"},
 ],
 "rotation": [
  "Packs: Poisonburst Arrow (RMB) while moving, Plague Bearer (R) dense packs. One button once bow is good.",
  "Boss: Vine Arrow (T) -> Despair (F) -> Gas Arrow (E) -> Toxic Growth (Q) spam into cloud -> refresh Gas. Keep Poisonburst stacks up.",
 ],
}
D["gemLevelGuide"] = [
 {"skill": "Poisonburst Arrow", "priority": "1 — highest", "action": "Level up first, every new uncut gem", "target": "20 at level 90 (157 Dex)", "requirement": "Tier 1 gem; swap in at 14", "quality": "10% more poison magnitude at 20% quality", "why": "Main clear; 274% at gem 20."},
 {"skill": "Toxic Growth", "priority": "2", "action": "Level second", "target": "20", "requirement": "Level 14 unlock", "quality": "After Poisonburst", "why": "Boss pods; 64 mana at 20, watch mana."},
 {"skill": "Gas Arrow", "priority": "2", "action": "Level with Toxic Growth", "target": "20", "requirement": "Level 22 unlock", "quality": "Cloud damage", "why": "Necrotic cloud + pod detonation; 62 mana at 20."},
 {"skill": "Herald of Plague", "priority": "spirit", "action": "Level as Dex allows", "target": "20", "requirement": "30 Spirit, unlock 26", "quality": "Spread radius", "why": "Clear chain 3-5 spread."},
 {"skill": "Plague Bearer", "priority": "spirit", "action": "Level as Dex allows", "target": "20", "requirement": "30 Spirit, level 10", "quality": "Store cap", "why": "Dense pack release + pod detonation."},
 {"skill": "Vine Arrow", "priority": "3", "action": "Level after main three", "target": "20", "requirement": "Level 6 unlock", "quality": "Later", "why": "Boss slow + chaos DoT."},
 {"skill": "Despair", "priority": "3", "action": "Level as Int allows; low level fine", "target": "9-20", "requirement": "57 Int at gem 9", "quality": "Later", "why": "Chaos res curse; Int is the trap."},
 {"skill": "Wind Dancer", "priority": "spirit", "action": "Level as Dex allows", "target": "20", "requirement": "30 Spirit, level 10", "quality": "Stage speed", "why": "Evasion defence."},
 {"skill": "Ghost Dance", "priority": "spirit", "action": "Level as Dex/Int allows", "target": "20", "requirement": "30 Spirit, Dex+Int", "quality": "Reservation efficiency", "why": "ES restore from evasion."},
 {"skill": "Lightning Arrow", "priority": "leveling only", "action": "Level 1-13, retire at swap", "target": "Campaign start", "requirement": "Tier 1 gem", "quality": "Later", "why": "Act 1 clear before poison swap."},
 {"skill": "Lightning Rod", "priority": "leveling only", "action": "Level 1-13, retire at swap", "target": "Campaign start", "requirement": "Tier 1 gem", "quality": "Later", "why": "Boss combo with Lightning Arrow."},
 {"skill": "Stormcaller Arrow", "priority": "optional fork", "action": "Only Path Seeker swap route", "target": "20 if used", "requirement": "Weapon swap bow", "quality": "Shock", "why": "Boss shock tech; Plaguefinger blocks it."},
 {"skill": "Acidic Concoction", "priority": "optional fork", "action": "Only Acidic ascendancy route", "target": "20 if used", "requirement": "Ascendancy granted, unarmed", "quality": "Later", "why": "Necrotic conversion finisher."},
]
D["gemLevelNote"] = "Gem order: Poisonburst > Toxic Growth/Gas Arrow > Vine/Despair, max 20 by uncut gems (+levels from gear on top). Attribute short (Dex 157 / Int 57+): keep gem lower, do not brick the button."

def gp_row(slot, name, req, min_stats, icon_name):
    return {"slot": slot, "name": name, "req": req, "minStats": min_stats, **icon(icon_name)}

D["gearProgression"] = {
 "basis": "derived stages + verified reqs (labelled)",
 "note": "Minimums are derived shopping floors (wear 10-20 levels), not guide-published rolls. Prices dated snapshots Dec 21 — check live trade. Bow physical damage is the whole build; attack speed low value.",
 "stages": [
  {"stage": "Stage 1 · Act 1 lightning start", "levels": "Level 1-13",
   "note": "Lightning Arrow + Rod. Spend almost nothing; vendors + drops.",
   "rows": [
    gp_row("Bow", "Vendor physical bow (Warden Bow base)", "11", "Flat/% physical first; check vendors every level", "Dualstring Bow"),
    gp_row("Gloves / Rings", "Flat physical rares", "Drop", "Flat phys carries Act 1; life/resistances", "Sectioned Bracers"),
    gp_row("Boots", "Rare MS boots", "Drop", "Movement speed, life; never swap MS for defence", "Lizardscale Boots"),
    gp_row("Flask", "Mana flask", "Upgrade sizes 10/16", "Take each better size ASAP", "Studded Vest"),
   ]},
  {"stage": "Stage 2 · Poison swap", "levels": "Level 14-40",
   "note": "Poisonburst + Toxic Growth + Plague Bearer. Gas Arrow 22, Herald 26, Despair 31.",
   "rows": [
    gp_row("Bow", "Composite -> Dualstring -> Cultist -> Zealot / Slivertongue", "22 / 28 / 33 / 39", "Physical bow upgrade every act; Slivertongue req 39 bridge if cheap", "Dualstring Bow"),
    gp_row("Gloves", "Plaguefinger or flat phys rare", "4 / drop", "Plaguefinger all damage feeds poison; downside no elemental ailments", "Sectioned Bracers"),
    gp_row("Quiver", "Toxic Quiver / flat phys rare", "39", "Poison magnitude implicit or flat phys; mana-on-kill helps", "Toxic Quiver"),
    gp_row("Rings", "Resistance + mana leech rares", "Drop", "Mana leech from ~21 fixes boss mana; resistances climbing", "Topaz Ring"),
   ]},
  {"stage": "Stage 3 · Maps entry", "levels": "Level 41-65",
   "note": "Deadly Poison II area 45, Tribal Bow 50, cap resistances, Spirit 120 plan.",
   "rows": [
    gp_row("Bow", "Artillery -> Tribal Bow rare", "45 / 50 (89 Dex)", "Tribal +1 poison stack; % + flat phys, +projectile levels", "Tribal Bow"),
    gp_row("Boots", "Rare MS boots", "Drop", "25%+ MS, life, 50% total resistance floor (derived)", "Lizardscale Boots"),
    gp_row("Amulet / Body", "Solar Amulet / Spirit rare", "30 / drop", "+Spirit for 120 total (Plague+Herald+Wind+Ghost) or drop one", "Stellar Amulet"),
    gp_row("Jewel", "Sapphire mana-on-kill", "Drop", "Recover 2% Mana on Kill solves map mana", "Topaz Ring"),
   ]},
  {"stage": "Stage 4 · Endgame", "levels": "Level 66+",
   "note": "A-tier build, pinnacle-claimed. Bow is the money.",
   "rows": [
    gp_row("Bow", "Chieftain / Warmonger / Obliterator rare", "76-78 (163 Dex)", "High phys + levels + crit; PoB anchors 412-492 pDPS", "Chieftain Bow"),
    gp_row("Quiver", "Visceral Quiver crit rare", "61", "Flat phys, +1 projectile, crit chance/damage", "Visceral Quiver"),
    gp_row("Body / Helmet", "Falconer's Jacket / Kamasan Tiara", "75 / 75", "Evasion/ES, life, resistances, Spirit; tiara 107 Int", "Falconer's Jacket"),
    gp_row("Amulet", "+3 projectile rare", "Drop", "+3 projectile, Spirit, life/resistances", "Stellar Amulet"),
   ]},
 ],
}
D["gearProgression"]["warnings"] = [
 "Elemental flat damage does nothing for poison unless Plaguefinger equipped",
 "Attack speed feels good, adds little damage (stack limit caps application)",
 "Rigwald's Ferocity on weapon set 1 is a trap: poison skills locked set 2",
 "Plaguefinger + Stormcaller shock cannot coexist (no elemental ailments)"]
D["stepByStepGuide"] = [
 {"stage": "Stage 1 · Levels 1-13 · Act 1 lightning", "levels": "1-13",
  "goal": "Lightning Arrow clear, Rod boss combo. Save uncut gems for swap.",
  "gear": ["Vendor physical bow every 1-2 levels, Warden Bow 11. Flat phys gloves/rings.",
           "MS boots first buy; life/resistance drops."],
  "gems": ["Lightning Arrow + Rapid Attacks I + Lightning Attunement. Lightning Rod + Multishot I.",
           "Vine Arrow 6. Herald of Thunder 10 + Magnified Area I."],
  "tree": ["Ranger start: Honed Instincts, toward poison/movement core (derived leveling slice)."],
  "ascendancy": "No trial yet.",
  "campaign": "King in the Mists skull +30 Spirit (save Spirit gem choice for Plague Bearer).",
  "rotation": "Packs: Lightning Arrow. Boss: plant Lightning Rods, shoot rods + boss.",
  "extras": "One poison stack = Poisonburst weak now. Do not swap early on weak bow.",
  "buyOrder": "Bow -> MS boots -> flat gloves/rings. Save currency."},
 {"stage": "Stage 2 · Levels 14-40 · Poison online", "levels": "14-40",
  "goal": "Poisonburst swap, Gas combo, first two ascendancies.",
  "gear": ["Composite 22 -> Dualstring 28 -> Cultist 33 -> Slivertongue 39 bridge.",
           "Plaguefinger or flat gloves; mana leech ring/gloves/bow from ~21."],
  "gems": ["Poisonburst + Toxic Growth + Plague Bearer at 14. Deadly Poison I area 16, Escalating Poison.",
           "Gas Arrow 22, Herald of Plague 26, Despair 31. Lesser Jeweller's Poisonburst then Toxic Growth."],
  "tree": ["Stacking Toxins, Lasting Toxins, Crippling Toxins, Escape Velocity."],
  "ascendancy": "Act 2 trial: Overwhelming Toxicity. Act 3 trial: Relentless Pursuit.",
  "campaign": "Ignagduk skull +30 Spirit (60 total). Resistance penalties -20% at 33, -30% at 45.",
  "rotation": "Packs: Poisonburst moving. Boss: Vine -> Gas -> Toxic Growth spam.",
  "extras": "Gas Arrow mana drain: best mana flask, leech setup early.",
  "buyOrder": "Bow bases -> Slivertongue -> mana leech -> MS boots."},
 {"stage": "Stage 3 · Levels 41-65 · Maps entry", "levels": "41-65",
  "goal": "Deadly Poison II, Tribal Bow, cap resistances, Spirit 120.",
  "gear": ["Artillery 45 -> Tribal 50 (+1 poison) -> Adherent 59. 25%+ MS boots.",
           "+Spirit amulet/body for 120 total or drop one Spirit gem."],
  "gems": ["Deadly Poison II area 45 replaces I everywhere. Fork area 33+ (skip with Slivertongue).",
           "Greater Jeweller's 4th sockets. Persistent Ground II area 55 Gas Arrow."],
  "tree": ["Building Toxins (8 stacks), Escalating Toxins, evasion/ES hybrid core."],
  "ascendancy": "3rd trial Barya 60+: Running Assault (firing penalty -70% to about -42% derived).",
  "campaign": "Blighted Crypt skull +40 Spirit (100 total). Penalty -60% at 65: cap 75% before maps.",
  "rotation": "Packs: Poisonburst 1-button. Boss: Vine -> Despair -> Gas -> Toxic Growth, refresh Gas.",
  "extras": "GPU test dense Herald chains on 1660 SUPER before Divine spends.",
  "buyOrder": "Tribal bow -> boots/caps -> Spirit gear -> Sapphire mana jewel."},
 {"stage": "Stage 4 · Level 66+ · Endgame", "levels": "66+",
  "goal": "T15 mapping, pinnacle-claimed bossing. Bow upgrades carry scaling.",
  "gear": ["Chieftain/Warmonger/Obliterator bow 76-78, Visceral Quiver, Falconer's/Kamasan.",
           "+3 projectile amulet, chaos res 50-75%, Heart of the Well jewel."],
  "gems": ["Perfect Jeweller's 5th sockets. Arakaali's Lust Toxic Growth req 65.",
           "Fork choice: Path Seeker Stormcaller swap / Acidic finisher / Sustainable defence."],
  "tree": ["Finish derived 123; Path Seeker +4 extra points beyond shown tree."],
  "ascendancy": "4th trial 75+: Path Seeker default (Mobalytics Dec 22) or fork alternatives.",
  "campaign": "Waystones boss-first, cap checks, slow mods free.",
  "rotation": "Shroud-free sprint chain pack to pack; boss pre-place 12 pustules, Gas detonate.",
  "extras": "Chayula version is S-tier higher ceiling; Pathfinder wins movement/slow immunity.",
  "buyOrder": "Endgame bow -> quiver -> amulet -> jewels -> chase uniques last."},
]
D["stepByStepNote"] = "Derived stage plan from Mobalytics (Dec 25) + poe-vault (Dec 17) + RaidDex (Dec 15) + Maxroll-via-ARPGDB (Dec 14 secondary). Verify gem attributes/tooltips in game before spending."
D["gameplaySteps"] = {
 "note": "Exact buttons, in order. Vs Soul Bank Lich: same DoT ramp shape but faster, ranged, fastest movement, 1-button packs. Vs Shadow Assassin: fewer buttons/timing, boss combo instead of burst window. Vs Radiance: boss not instant delete. GPU (analysis, unmeasured): medium-high on GTX 1660 SUPER — gas clouds + Herald/Bursting chain explosions; test dense packs, cap FPS 60, FSR Quality if hot.",
 "play": [
  {"id": "pack", "title": "Normal pack — Poisonburst, keep sprinting", "tag": "Every pack",
   "skills": ["Poisonburst Arrow", "Herald of Plague", "Plague Bearer"],
   "steps": [
    "Poisonburst Arrow (RMB) into pack edge while moving. Do not stop: firing penalty -70% before Running Assault, about -42% after (derived).",
    "Bursting Plague explodes poisoned deaths; Herald of Plague spreads each poison to 3-5 enemies (1.0.1). Chain kills pack to pack.",
    "Dense pack + Plague Bearer charged: release (R) stored poison nova.",
    "Tanky rare survives: Toxic Growth (Q) at feet, Gas Arrow (E) detonate. Weak bow = Toxic Growth on rares is normal early.",
    "Sprint between packs: slow immunity, cannot be Heavy Stunned sprinting (Running Assault)."],
   "rule": "One button packs once bow is good. Fire, move, fire — never hold position in telegraphs."},
  {"id": "rare", "title": "Rare enemy — pods under it, detonate", "tag": "Rares",
   "skills": ["Toxic Growth", "Gas Arrow", "Poisonburst Arrow"],
   "steps": [
    "Toxic Growth (Q) at rare's feet: 4 pustules per cast, limit 12.",
    "Gas Arrow (E) cloud on pods: poisoned pustules detonate faster/harder, necrotic poison outside stack limit.",
    "Keep Poisonburst Arrow (RMB) firing: stacks vanish seconds after stopping (duration halved).",
    "Dodge-roll slams between shots. Evasion is RNG, landed phys slam can one-shot."],
   "rule": "Pods + cloud is the rare killer. Poisonburst alone maintains stacks."},
  {"id": "boss", "title": "Boss — Vine, Despair, Gas, pods spam", "tag": "Boss",
   "skills": ["Vine Arrow", "Despair", "Gas Arrow", "Toxic Growth"],
   "steps": [
    "Before boss wakes: Toxic Growth (Q) x3 volleys = 12 pustules pre-placed, Vine Arrow (T) plants down (up to 3).",
    "Despair (F) first: 1.5s delay, -41 to -49% chaos resistance.",
    "Gas Arrow (E) cloud at boss feet detonates pre-placed pods.",
    "Toxic Growth (Q) spam into cloud; refresh Gas Arrow every ~4-5s when cloud fades.",
    "Poisonburst Arrow (RMB) between volleys keeps 6-8 stacks up. Ramp about 3s, then sustained.",
    "Mobile boss leaves cloud: reposition cloud, do not chase firing in slams. Acidic fork: max stacks -> Acidic convert -> restack."],
   "rule": "Ramp then sustained, not instant delete. Stop shooting = damage gone in seconds."},
 ],
 "rules": [
  {"mark": "✓", "title": "Timing rules", "items": [
   "Swap at 14 only with physical bow ready; weak bow stay Lightning Arrow to trial",
   "Deadly Poison II is area 45 self-found (guide 'level 35' needs trade)",
   "Herald of Plague unlock 26, adopt when Spirit allows (120 total endgame)",
   "Mana fix early: leech + Sapphire jewel + best flask, Gas spam drains"]},
  {"mark": "!", "title": "Danger rules", "items": [
   "Squishy evasion/ES: physical slam one-shot risk, chaos res holes compound",
   "Firing penalty -70%/-42%: fire-move-fire, never tank telegraphs",
   "Rigwald's Ferocity set 1 trap: poison skills locked weapon set 2",
   "Plaguefinger blocks Stormcaller shock (no elemental ailments)"]},
  {"mark": "GPU", "title": "GTX 1660 SUPER test (analysis)", "items": [
   "Effect density medium-high: gas clouds + Herald/Bursting chain explosions",
   "Test: dense pack chain + Gas cloud, watch temp/FPS before Divine spends",
   "Settings if hot: 60 FPS cap, FSR Quality, shadows low, bloom low",
   "Heavier than Soul Bank Lich/Radiance, lighter than Ice Shot shatter/minion army"]},
 ],
 "early": [
  {"band": "Levels 1-13", "title": "Lightning Arrow + Rod", "tag": "Act 1",
   "skills": ["Lightning Arrow", "Lightning Rod", "Vine Arrow"],
   "press": ["Lightning Arrow packs.", "Plant Lightning Rods boss/rare.", "Shoot rods + boss."],
   "check": ["Vendor phys bow", "MS boots", "Save uncut gems for 14"]},
  {"band": "Levels 14-21", "title": "Poison swap", "tag": "Act 2",
   "skills": ["Poisonburst Arrow", "Toxic Growth", "Plague Bearer"],
   "press": ["Poisonburst packs moving.", "Toxic Growth rares/boss.", "Plague Bearer detonates pods."],
   "check": ["Physical bow ready", "Deadly Poison I area 16", "King skull Spirit"]},
  {"band": "Levels 22-44", "title": "Gas combo + Herald", "tag": "Acts 2-4",
   "skills": ["Gas Arrow", "Toxic Growth", "Herald of Plague"],
   "press": ["Gas cloud boss feet.", "Toxic Growth spam into cloud.", "Poisonburst packs 1-button."],
   "check": ["Overwhelming Toxicity taken", "Mana leech setup", "Slivertongue 39 option"]},
  {"band": "Level 45+", "title": "Deadly Poison II, maps", "tag": "Acts 5-6/maps",
   "skills": ["Poisonburst Arrow", "Toxic Growth", "Despair"],
   "press": ["Poisonburst sprint chain packs.", "Vine -> Despair -> Gas -> pods boss.", "Refresh Gas ~4-5s."],
   "check": ["Tribal Bow 50", "Resistances capped", "Spirit 120 plan"]},
 ],
 "earlyNote": "Early buttons per band. Full 1-button clear is endgame-gear state, not campaign state (guides agree).",
}
D["endgameGearGuide"] = {
 "title": "Poisonburst Pathfinder gear — buy order (one recommended per slot)",
 "note": "Researched 2026-12-26: Mobalytics Dec 25, poe-vault Dec 17, RaidDex Dec 15, poe.ninja samples Dec 24-26, poebuilds.cc PoB Dec 10/15. Minimums derived shopping floors (wear 10-20 levels). Prices dated snapshots Dec 21 — check live trade.",
 "current": "Jack checkpoint: new Ranger level 1. Route: Lightning Act 1 -> Poisonburst swap 14 -> Gas combo 22 -> Herald 26 -> maps 1-button. A-tier build, pinnacle-claimed by guides, no timed 1.0.1 uber kills found.",
 "targets": [
  "Bow physical damage first always: % + flat phys, +projectile levels, crit; attack speed low value",
  "Elemental resistances 75% cap before maps, chaos 50-75% endgame, accuracy 100% hit",
  "Boots 25% MS mapping, 30-35% endgame; slow immunity covers the rest",
  "Spirit 120 listed (Plague 30 + Herald 30 + Wind 30 + Ghost 30) vs 100 campaign: +20 Spirit gear or drop one",
  "Mana solved before tier push: leech ring/gloves/bow + Sapphire 2% mana-on-kill + best flask",
 ],
 "rows": [
  {"order": 1, "slot": "Bow", "name": "Rare physical bow (Slivertongue -> Tribal -> Chieftain/Warmonger/Obliterator)", "req": "39 / 50 / 76-78", "status": "CORE — biggest lever",
   "minStats": "% + flat physical, +projectile levels, crit; endgame 163 Dex, PoB anchors 412-492 pDPS",
   "why": "Poison magnitude scales from phys/chaos hit; every poison skill scales together",
   "downside": "Endgame bow is the money; elemental flat wasted without Plaguefinger", **icon("Tribal Bow")},
  {"order": 2, "slot": "Boots", "name": "Rare MS boots (Lizardscale -> Drakeskin/Quickslip)", "req": "Drop / 75-80", "status": "CORE",
   "minStats": "25% MS mapping, 30-35% endgame, life, resistances, evasion/ES",
   "why": "Movement is clear speed + defence; slow immunity multiplies it",
   "downside": "Never trade MS for defence stats", **icon("Lizardscale Boots")},
  {"order": 3, "slot": "Mana fix", "name": "Mana leech ring/gloves/bow + Sapphire jewel", "req": "Drop", "status": "CORE — do early",
   "minStats": "% physical leeched as mana + Recover 2% Mana on Kill jewel + best mana flask",
   "why": "Mana sustain is the build's biggest problem (poe-vault); Gas spam drains",
   "downside": "Leech needs hits: boss mana tighter than maps", **icon("Topaz Ring")},
  {"order": 4, "slot": "Quiver", "name": "Toxic Quiver -> Visceral Quiver rare", "req": "39 / 61", "status": "CORE damage",
   "minStats": "Flat phys, % bow damage, +1 projectile levels, crit (Visceral) or poison magnitude (Toxic)",
   "why": "Flat phys + levels scale every poison application",
   "downside": "Guides split Toxic vs Visceral by crit investment", **icon("Visceral Quiver")},
  {"order": 5, "slot": "Body Armour", "name": "Falconer's Jacket / Sleek Jacket rare", "req": "75 / 65", "status": "CORE defence",
   "minStats": "Evasion/ES, life, resistances, Spirit roll; Falconer +5% MS implicit",
   "why": "Beastial Skin + Spectral Ward feed evasion/ES both ways",
   "downside": "Spirit roll + all defence together is expensive", **icon("Falconer's Jacket")},
  {"order": 6, "slot": "Amulet", "name": "+projectile levels rare amulet", "req": "Drop", "status": "CORE damage",
   "minStats": "+2 projectile mapping, +3 endgame, Spirit, life/resistances",
   "why": "Gem levels scale Poisonburst/Toxic Growth/Gas together",
   "downside": "+3 copies expensive; Solar Spirit amulet wears long", **icon("Stellar Amulet")},
  {"order": 7, "slot": "Gloves", "name": "Plaguefinger -> flat phys crit rare gloves", "req": "4 / drop", "status": "Damage",
   "minStats": "Flat phys, crit damage, life/resistances; Plaguefinger all damage feeds poison",
   "why": "Flat damage + magnitude early for near-free",
   "downside": "Plaguefinger no life/res, blocks Stormcaller shock", **icon("Sectioned Bracers")},
  {"order": 8, "slot": "Helmet", "name": "Kamasan Tiara evasion/ES rare", "req": "75", "status": "Defence",
   "minStats": "ES, life, resistances, crit chance; 107 Int requirement",
   "why": "Subterfuge Mask evasion from helmet ES",
   "downside": "Int pressure on Dex build; check attributes before buying", **icon("Kamasan Tiara")},
  {"order": 9, "slot": "Belt / Rings / Jewels", "name": "Ryslatha's Coil + flat phys rings + Heart of the Well", "req": "31 / drop", "status": "Fill caps, chase last",
   "minStats": "Life, resistances/chaos, flat phys, accuracy 100% hit",
   "why": "Caps + damage; Ryslatha more max phys",
   "downside": "Ryslatha no resistances; chase jewels expensive", **icon("Plate Belt")},
 ],
}
for r in D["endgameGearGuide"]["rows"]:
    r["price"] = "Check live trade — dated snapshots only (see note)"
D["endgameGearGuide"]["buyOrder"] = [
 "Physical bow every act (Slivertongue 39 bridge)", "25%+ MS boots",
 "Mana leech + Sapphire jewel", "Quiver + Spirit gear (120 total)",
 "Body/helmet evasion-ES + caps", "+3 amulet, jewels, chase uniques last"]
D["endgameGearGuide"]["skip"] = [
 "Elemental flat damage gear without Plaguefinger — does not feed poison",
 "Attack-speed bow premium — stack limit caps application value",
 "Rigwald's Ferocity with poison skills on weapon set 1 — set 2 only",
 "Coward's Legacy — not a Pathfinder guide item, Despair curse downside",
 "Voltaxic Rift as final bow — budget stopgap, rare phys bow is ceiling"]
D["treeAllocation"] = TREE

# ---- replace build in place (preserve order + Shadow #27), sources, meta
idx = next(i for i, b in enumerate(k["builds"]) if b["id"] == BUILD["id"])
k["builds"][idx] = BUILD
have = {s["url"] for s in k["sources"]}
for s, use in [
    (SOURCES[0], "Poison Pathfinder leveling/endgame, swap 14, Path Seeker fork"),
    (SOURCES[1], "Crouching_Tuna Maxroll summary, gem stages (secondary)"),
    (SOURCES[2], "Poison Pathfinder endgame, boss combo, mana warning"),
    (SOURCES[3], "Poisonburst stages, bow bases, Deadly Poison II timing"),
    (SOURCES[6], "PoB DPS calculation provenance (Dec 10 pre-launch plan)"),
]:
    if s["url"] not in have:
        k["sources"].append({"name": s["creator"].split(" (")[0] + " — " + s["title"],
                             "type": "guide", "url": s["url"], "use": use})
k["meta"]["detailResearch"] = (
    "27 builds with detailed guides (20 sourced, 5 partial, 2 original-derived), "
    "per-class gear guides for all 10 classes (slot stat priorities + real base icons), "
    "plus detailed beginner, crafting, boss, farming, mechanics, item and skill guides. "
    "Gaps are shown per section. Shadow Solo Leveling Assassin #27 added 2026-12-26 "
    "(leveling guide; CI TopzKung_ snapshot kept separate). Poisonburst Pathfinder "
    "upgraded partial -> full guide 2026-12-26 (HIGH research, conflicts labelled).")
k["meta"]["researchedAt"] = "2026-12-26"
P.write_text(json.dumps(k, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print("builds", len(k["builds"]), "sources", len(k["sources"]),
      "gemIcons", len(k["gemIcons"]))
