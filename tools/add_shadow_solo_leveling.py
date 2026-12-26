#!/usr/bin/env python3
"""Add Shadow Solo Leveling Assassin build #27 (idempotent).

Jack chose this 2026-12-26 instead of Poisonburst Pathfinder: fast
movement + fast area kill, Solo Leveling flavour (Shades/Eclipse).
Leveling->endgame guide; the existing ci-dagger-assassin-topzkung
level-98 snapshot stays separate and is cross-linked as the CI
endgame target. Researched 2026-12-26, patch 1.0.1: Scorpius
Mobalytics guide (updated Dec 23 2026), VietRPG following
AsmodeusClips Dec 16 + SiahZ Dec 18/22 (published Dec 24), WGE
Blade of Night Assassin 1.0.1 (crawled Dec 26), ARPGDB summary of
ZiggyD Maxroll (updated Dec 24, gem data vs 1.0.1), poe.ninja
Assassin ladder samples fetched Dec 24-26, poe2db.tw item/skill
pages, GGG tree 1.0.0 data. Tree DERIVED (auto-pathed targets,
123/123, labelled). Prices dated/conflicting in sources: page shows
ranges with dates, no current price claim. Icons: PoE2 Wiki files
resolved via MediaWiki API 2026-12-26; late dagger bases have no
wiki icon yet and use labelled representative-base art.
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
 'Viper Strike': (W+'4/4c/Viper_Strike_inventory_icon.png', 'Viper Strike inventory icon.png'),
 'Ethereal Knives': (W+'4/4a/Ethereal_Knives_inventory_icon.png', 'Ethereal Knives inventory icon.png'),
 'Jagged Edge': (W+'3/30/Jagged_Edge_inventory_icon.png', 'Jagged Edge inventory icon.png'),
 'Bloodstalker': (W+'1/1d/Bloodstalker_skill_icon.png', 'Bloodstalker skill icon.png'),
 'Nightmare': (W+'a/a9/Nightmare_inventory_icon.png', 'Nightmare inventory icon.png'),
 "Coward's Legacy": (W+'a/a4/Coward%27s_Legacy_inventory_icon.png', "Coward's Legacy inventory icon.png"),
 'Phantom Kris': (W+'0/04/Phantom_Kris_inventory_icon.png', 'Phantom Kris inventory icon.png'),
 'Obsidian Dagger': (W+'0/0c/Obsidian_Dagger_inventory_icon.png', 'Obsidian Dagger inventory icon.png'),
 'Skinning Knife': (W+'f/fa/Skinning_Knife_inventory_icon.png', 'Skinning Knife inventory icon.png'),
 'Crone Knife': (W+'5/50/Crone_Knife_inventory_icon.png', 'Crone Knife inventory icon.png'),
 'Glass Shank': (W+'7/74/Glass_Shank_inventory_icon.png', 'Glass Shank inventory icon.png'),
 'Simple Dagger': (W+'7/71/Simple_Dagger_inventory_icon.png', 'Simple Dagger inventory icon.png'),
 'Engraved Knife': (W+'c/ce/Engraved_Knife_inventory_icon.png', 'Engraved Knife inventory icon.png'),
 'Mail Breaker': (W+'a/a9/Mail_Breaker_inventory_icon.png', 'Mail Breaker inventory icon.png'),
 'Assassin Garb': (W+'b/b6/Assassin_Garb_inventory_icon.png', 'Assassin Garb inventory icon.png'),
 'Beguiling Shades': (W+'9/9f/Beguiling_Shades_inventory_icon.png', 'Beguiling Shades inventory icon.png'),
 'Crescendo I': (W+'d/d1/Crescendo_I_inventory_icon.png', 'Crescendo I inventory icon.png'),
 'Vampirism': (W+'5/5e/Vampirism_inventory_icon.png', 'Vampirism inventory icon.png'),
 'Inner Rage': (W+'0/03/Inner_Rage_inventory_icon.png', 'Inner Rage inventory icon.png'),
 'Execute III': (W+'a/a6/Execute_I_inventory_icon.png', 'Execute I inventory icon.png'),
 'Retreat I': (W+'5/55/Retreat_I_inventory_icon.png', 'Retreat I inventory icon.png'),
 'Retreat III': (W+'5/55/Retreat_I_inventory_icon.png', 'Retreat I inventory icon.png'),
 'Culling Strike II': (W+'4/41/Culling_Strike_I_inventory_icon.png', 'Culling Strike I inventory icon.png'),
 'Volatile Shades': (W+'1/1f/Volatile_Shades_inventory_icon.png', 'Volatile Shades inventory icon.png'),
 'Resilient Shades II': (W+'e/ed/Resilient_Shades_I_inventory_icon.png', 'Resilient Shades I inventory icon.png'),
 # Fix: shared lookup previously pointed Shroud at Shrouded Vest art.
 'Shroud': (W+'a/a3/Shroud_inventory_icon.png', 'Shroud inventory icon.png'),
 "Seske's Spoon": (W+'f/f7/Seske%27s_Spoon_inventory_icon.png', "Seske's Spoon inventory icon.png"),
 "Viper's Pledge": (W+'9/93/Viper%27s_Pledge_inventory_icon.png', "Viper's Pledge inventory icon.png"),
 "Belmund's Bane": (W+'8/85/Belmund%27s_Bane_inventory_icon.png', "Belmund's Bane inventory icon.png"),
 "Ryslatha's Coil": (W+'4/4b/Ryslatha%27s_Coil_inventory_icon.png', "Ryslatha's Coil inventory icon.png"),
 'Sorrowshroud': (W+'5/53/Sorrowshroud_inventory_icon.png', 'Sorrowshroud inventory icon.png'),
 "Winter's Bite": (W+'d/dd/Winter%27s_Bite_inventory_icon.png', "Winter's Bite inventory icon.png"),
 'Foxshade': (W+'c/c4/Foxshade_inventory_icon.png', 'Foxshade inventory icon.png'),
 'Goldrim': (W+'5/58/Goldrim_inventory_icon.png', 'Goldrim inventory icon.png'),
 'Death Rush': (W+'6/6a/Death_Rush_inventory_icon.png', 'Death Rush inventory icon.png'),
 'Thrillsteel': (W+'e/e7/Thrillsteel_inventory_icon.png', 'Thrillsteel inventory icon.png'),
 'Direstrike II': (W+'f/fc/Direstrike_I_inventory_icon.png', 'Direstrike I inventory icon.png'),
 # No wiki icon yet for these late bases (checked 2026-12-26):
 # labelled representative-base art, same convention as other builds.
 'Hexed Blade': (W+'0/04/Phantom_Kris_inventory_icon.png', 'Phantom Kris inventory icon.png (representative base; Hexed Blade icon not on wiki yet)'),
 'Honed Dagger': (W+'0/04/Phantom_Kris_inventory_icon.png', 'Phantom Kris inventory icon.png (representative base; Honed Dagger icon not on wiki yet)'),
 'Spectral Kris': (W+'0/04/Phantom_Kris_inventory_icon.png', 'Phantom Kris inventory icon.png (representative base; Spectral Kris icon not on wiki yet)'),
 'Ornate Knife': (W+'0/04/Phantom_Kris_inventory_icon.png', 'Phantom Kris inventory icon.png (representative base; Ornate Knife icon not on wiki yet)'),
 'Plate Piercer': (W+'0/04/Phantom_Kris_inventory_icon.png', 'Phantom Kris inventory icon.png (representative base; Plate Piercer icon not on wiki yet)'),
 "Falconer's Jacket": (W+'b/b6/Assassin_Garb_inventory_icon.png', "Assassin Garb inventory icon.png (representative base; Falconer's Jacket icon not on wiki yet)"),
 'Daggerfoot Shoes': (W+'0/05/Lattice_Sandals_inventory_icon.png', 'Lattice Sandals inventory icon.png (representative base; Daggerfoot Shoes icon not on wiki yet)'),
}
for name, (url, src) in NEW_ICONS.items():
    k['gemIcons'][name] = {'iconUrl': url, 'iconSource': f'PoE2 Wiki file: {src}'}
GI = k['gemIcons']
def icon(name):
    e = GI[name]
    return {'iconUrl': e['iconUrl'], 'iconSource': e['iconSource']}

# ---------------- derived tree: core targets -> extra -> scored fill = 123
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
    root = next(i for i, n in enumerate(N) if n[3] == 4 and 4 in n[7])  # Shadow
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
    # (node id, role, why) — Shadow-variant stats checked in tree data.
    core = [
        (56453, "Killer Instinct: 40% attack damage on Full Life, 60% on Low Life (Coward's Legacy)"),
        (34300, "Conservative Casting: mana regen + cost efficiency (button-heavy build)"),
        (13724, "Silent Steps: 40% crit damage with Ambushing skills, MS in Stealth"),
        (32721, "Distracted Target: damage vs Blinded + Ambushing damage"),
        (20677, "Oath of the Brotherhood: collect Darkness Remnants when Stealth breaks"),
        (47569, "A Debt to Darkness: +5 maximum Darkness, Shade duration"),
        (19206, "Deceptive Coin: +1 Shade limit, enemy damage Unlucky"),
        (5207, "Dissimulation: +1 Shade limit (5 Shades total), Shade life"),
        (53150, "Honed Blade: 50% damage vs Rare/Unique (boss)"),
        (4423, "Blighted Blade: Wither on Ambushing dagger hit"),
        (10451, "Teachings of the Brotherhood: ES recharge + mana regen in Stealth"),
        (34168, "Assassinate (Shadow variant): crit chance/damage vs Low Life, mana on crit kill"),
        (56265, "Throatseeker: 50% crit damage bonus"),
        (61601, "Finish the Job: crit damage vs High Alert / Low Life enemies"),
        (17548, "Moment of Truth: crit damage if no recent crit"),
        (62984, "Mindful Awareness: evasion + ES (Shadow variant)"),
        (34324, "Spectral Ward: ES from body-armour evasion"),
        (55193, "Subterfuge Mask: evasion from helmet ES"),
        (19156, "Immaterial: evasion while ES recharge active"),
        (51707, "Enhanced Reflexes: evasion, deflection from evasion, Dexterity"),
        (13457, "Shadow Dancing: faster ES recharge, evasion when hit"),
        (30562, "Inner Faith: evasion/ES, reduced curse effect (Coward's Legacy)"),
        (59657, "First Teachings of the Keeper: fire/chaos res, deflection from evasion"),
        (42078, "The Hollowkeeper: 50% reduced curse effect (cancels Coward's Despair with body rune)"),
    ]
    extra = [
        (49356, "extra", "First Principle of the Hollow: evasion/ES, cold/lightning res"),
        (52971, "extra", "The Soul Meridian: deflection from evasion, mana efficiency"),
        (32664, "extra", "Chakra of Breathing: ES recharge, evasion with ES"),
        (27176, "extra", "The Power Within: crit damage after Power Charge (coin-dependent)"),
        (56366, "mixed", "Perandus Heirloom: +0.4m dagger strike range (projectile-speed line wasted)"),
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
        targets.append({"name": {"Crashing Wave": "Assassinate"}.get(N[by_id[tid]][4], N[by_id[tid]][4]),
                        "id": tid, "role": "core", "why": why})
    core_points = len(alloc)
    for tid, role, why in extra:
        if len(alloc) > 112:
            break
        add_path(tid)
        targets.append({"name": N[by_id[tid]][4], "id": tid, "role": role,
                        "why": why, "note": "Extra/mixed target: take after core, drop first if points are tight."})
    # scored fill to 123, avoiding mismatched stats (Shadow variants)
    var = tree.get("variants", {}).get("Shadow", {})
    def stats(i):
        v = var.get(str(N[i][0]))
        return (v[1] if v else N[i][5]).lower()
    bad = ["projectile", "spell damage", "minion", "bow", "crossbow", "sword",
           "trap", "totem", "companion", "slam", "mace", "axe", "staff",
           "wand", "sceptre", "shield", "armour", "stun threshold"]
    def score(i):
        s = stats(i)
        if any(b in s for b in bad):
            return -99
        sc = 0
        for kw, w in [("critical", 3), ("evasion", 3), ("energy shield", 3),
                      ("attack damage", 2), ("melee", 2), ("dagger", 3),
                      ("ambush", 3), ("shade", 3), ("darkness", 3),
                      ("movement speed", 2), ("maximum life", 1),
                      ("dexterity", 1), ("intelligence", 1), ("damage", 1),
                      ("resistance", 1), ("mana", 1), ("deflection", 2),
                      ("blind", 2), ("accuracy", 1), ("attack speed", 2)]:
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
        "class": "Shadow", "ascendancy": "Shadow1", "ascendancyName": "Assassin",
        "nodeIds": node_ids, "coreNodeIds": node_ids[:core_points],
        "corePoints": core_points,
        "ascendancyNodeIds": [10414, 19530, 43404, 1053, 30998, 63282, 49159, 12799],
        "ascendancyTargets": [
            {"name": "First Blood", "id": 19530, "why": "First Blood: grants Bloodstalker, second Stealth button (Act 2 trial)"},
            {"name": "Prospero's Blade", "id": 1053, "why": "Prospero's Blade: equip 2 Prospero's Coins from Unique bosses"},
            {"name": "Dark Fortune", "id": 63282, "why": "Dark Fortune: regenerate 3 Darkness/second, Remnants grant Shadowcloak"},
            {"name": "Reaper's Touch", "id": 12799, "why": "Reaper's Touch: 15% more damage vs Rare/Unique, stacks per Power slain"},
        ],
        "targets": targets,
        "stages": {"leveling": node_ids[:40], "earlyMaps": node_ids[:85],
                   "core": node_ids[:core_points], "endgame": node_ids},
        "basis": "derived-from-priorities", "confidence": "medium",
        "source": "Derived 2026-12-26: target notables from Scorpius/VietRPG/WGE guides (Shade limit, Darkness, ambush crit, evasion/ES), auto-pathed on GGG tree 1.0.0 with Shadow class-variant stats. Not a guide author's exact tree; planner data is 1.0.0 while game is 1.0.1.",
        "points": 123, "ascendancyPoints": 8,
        "gaps": ["Tree is derived, not copied from a guide planner export; verify notable names/tooltips in game (Shadow variant) before respec.",
                 "Chaos Inoculation is NOT in this tree: hybrid Life/ES route. CI variant is the separate TopzKung_ snapshot build."],
    }

TREE = build_tree()
print("tree points", TREE["points"], "core", TREE["corePoints"],
      "targets", len(TREE["targets"]))

SOURCES = [
    {"creator": "Scorpius (Mobalytics, updated Dec 23 2026)", "title": "[1.0] Ultimate Daggers Shade Assassin — Leveling to Endgame", "url": "https://mobalytics.gg/poe-2/profile/scorpius/builds/ultimate-shadow-league-starter-guide"},
    {"creator": "VietRPG (published Dec 24 2026; follows AsmodeusClips Dec 16 + SiahZ Dec 18/22)", "title": "Dagger Assassin: Shadow Build Guide, Level 1 to Maps", "url": "https://www.vietrpg.com/en/guides/path-of-exile-2/builds/dagger-assassin-shadow-build"},
    {"creator": "WorstGuidesEver (1.0.1, crawled Dec 26 2026)", "title": "PoE2 Blade of Night Assassin Build 1.0.1", "url": "https://worstguidesever.com/poe2-shades-eclipse-assassin-build/"},
    {"creator": "ARPGDB (updated Dec 24 2026; ZiggyD Maxroll summary, gems vs 1.0.1)", "title": "Dagger Assassin Build (1.0)", "url": "https://arpgdb.com/path-of-exile-2/guides/dagger-assassin-build/"},
    {"creator": "poe.ninja (Assassin samples fetched Dec 24-26 2026)", "title": "Assassin ladder — Conquerors of Wraeclast", "url": "https://poe.ninja/poe2/builds/conquerorsofwraeclast?class=Assassin"},
    {"creator": "PoE2DB (checked Dec 26 2026)", "title": "Coward's Legacy — PoE2DB", "url": "https://poe2db.tw/Cowards_Legacy"},
    {"creator": "Grinding Gear Games", "title": "GGG 1.0.1 patch notes", "url": "https://pathofexile2.com/community/post/24252"},
]

def gl(skill, supports, notes):
    return {"skill": skill, "supports": supports, "notes": notes, **icon(skill)}

def gear(slot, priorities, budget, endgame, icon_name):
    return {"slot": slot, "priorities": priorities, "budgetOption": budget,
            "endgameOption": endgame, **icon(icon_name)}

BUILD = {
 "id": "shadow-solo-leveling-assassin",
 "name": "Shadow Solo Leveling Assassin",
 "class": "Shadow", "ascendancy": "Assassin", "tier": "A",
 "difficulty": "Hard", "budget": "Medium",
 "mapping": 5, "bossing": 4,
 "mainSkill": "Blade of Night",
 "creator": "Scorpius guide (Mobalytics) + AsmodeusClips/SiahZ route, adapted for Jack",
 "kind": "community-opinion", "confidence": "medium", "version": "1.0.1",
 "summary": "Solo Leveling style for Jack: Shroud dash into Stealth, Blade of Night ambush clears the pack, Shades copy the hit, kill resets Shroud — dash pack to pack. Eclipse at level 52 makes every attack an Ambush and Shades do not expire. Fast movement + fast area kill, boss burst with Shadow Assault. Tradeoff: 2 buttons packs / up to 5 boss, positioning timing, two daggers upgraded every 5-10 levels, melee range. GPU (analysis, unmeasured): medium effect density — Shade copies + Eclipse + explosions, lighter than minion army/Oil Grenade, heavier than Soul Bank Lich. CI endgame variant is the separate TopzKung_ snapshot build.",
 "strengths": [
  "Fastest pack-to-pack feel: Shroud kill-reset chain, Blade of Night area ambush from level 6, 5 Shades copying at 50% less damage",
  "Eclipse level 52: every attack counts as Ambush at max Darkness (60% more), Shades never expire while it runs",
  "No unique required to start; two rare daggers carry campaign, Coward's Legacy is the one big belt upgrade",
  "Boss burst: Shadow Assault + Shadow Extraction (1.0.1 backstab 197-374%) under Eclipse",
 ],
 "weaknesses": [
  "Tiring risk: Stealth timing + button order; detected before Ambush = weak hit, no kill = no Shroud reset (7-9s cooldown, sources conflict)",
  "Two good daggers, upgrade every 5-10 levels or normal monsters take >3 hits and clear feels clunky (Maxroll warning)",
  "Squishy melee: hybrid Life/evasion/ES, stealth is defence; juiced maps punish budget gear",
  "Weak/clumsy before Eclipse 52; mana-hungry, keep Shroud gem level low early",
 ],
 "skills": ["Blade of Night", "Shroud", "Bloodstalker", "Shadow Assault",
            "Shadow Extraction", "Eclipse", "Viper Strike", "Grim Bargain"],
 "supports": "Blade of Night: Rapid Attacks II, Close Combat II, Brutality II, Inner Rage, Momentum. Shadow Assault: Crescendo II, Brutality II, Close Combat II, Ancestral Call II, Execute III. Shadow Extraction: Heavy Swing, Heft, Brutality II, Ancestral Call II, Close Combat II. Shroud: Conceal, Cooldown Recovery II, Deatheater, Efficiency II, Resilient Shades II. Bloodstalker (First Blood): Conceal, Retreat III, Brutality II, Culling Strike II. Eclipse: Glorious Carnage, Rapid Casting II, Efficiency II, Reprieve, Mobility. Spirit: Jagged Edge 30 + Grim Bargain 60 + Ghost Dance 30 = 120 (campaign gives 100; +20 Spirit gear or drop Jagged Edge).",
 "gear": [
  "Two daggers: flat physical + % physical first, +melee levels, flat elemental, attack speed, crit",
  "Coward's Legacy belt req 40 (always Low Life, cursed Despair — needs curse-effect reduction ready)",
  "Evasion/ES rares, 25-35% MS boots, resistances capped, +melee amulet/gloves",
 ],
 "passive": "Ambush crit + Shade limit 5 (Deceptive Coin + Dissimulation) + Darkness (A Debt to Darkness, Oath of the Brotherhood) + evasion/ES hybrid (Spectral Ward, Subterfuge Mask). Derived tree 123/123, ascendancy First Blood -> Prospero's Blade -> Dark Fortune -> Reaper's Touch. CI is a different endgame variant (TopzKung_ snapshot), not this tree.",
 "sources": [s["url"] for s in SOURCES],
 "verification": "Researched 2026-12-26 patch 1.0.1: Scorpius Mobalytics updated Dec 23, VietRPG Dec 24 (AsmodeusClips/SiahZ), WGE 1.0.1, ARPGDB/ZiggyD summary Dec 24, poe.ninja Assassin samples Dec 24-26, poe2db.tw. Conflicts labelled in gaps (Shroud cooldown, ascendancy order routes, prices). Tree derived on GGG 1.0.0 data.",
 "progression": {
  "kind": "ai-analysis",
  "note": "Stage synthesis from Scorpius/VietRPG/WGE guides; minimums are derived shopping floors, prices dated/conflicting — check live trade before spending.",
  "leveling": [
   "Act 1: Shroud + Viper Strike, Blade of Night level 6 pack clear; Jagged Edge 30 Spirit after King in the Mists; be level 14+ before Count Geonor.",
   "Act 2 trial: First Blood (Bloodstalker second Stealth); Shadow Extraction level 22; upgrade daggers at 16/27/33 bases.",
   "Level 52 Eclipse: every attack Ambush, Shades stay; Phantom Kris daggers req 49 (+5-7 max Darkness).",
  ],
  "earlyMaps": [
   "Cap elemental resistances 75%, chaos 30%+ rising; 25%+ MS boots; Grim Bargain 60 + Ghost Dance 30 Spirit (drop Jagged Edge or +20 Spirit gear).",
   "Coward's Legacy only with curse reduction ready (body rune 50% + Hollowkeeper 50%); Execute III + Direstrike II payoffs.",
   "GPU test on GTX 1660 SUPER: Eclipse dense packs, Shade copies; settings in Gameplay rules.",
  ],
  "endgame": [
   "Honed Dagger / Spectral Kris / Ornate Knife pairs, +3 melee amulet, 30-35% MS boots, Prospero's Coins.",
   "Hybrid Life/ES endgame in guides; CI variant = separate TopzKung_ snapshot (5,349 ES, Mageblood chase).",
   "Budget quotes conflict 179 Ex-25 Divine for mapping by guide/date — no single price claim; check live trade.",
  ],
 },
 "detail": {
  "basis": "sourced", "confidence": "medium",
  "verification": "Guides checked 2026-12-26 (Scorpius Dec 23, VietRPG Dec 24, WGE 1.0.1, ARPGDB Dec 24) + poe.ninja samples Dec 24-26 + poe2db.tw. Support links from WGE/poe.ninja samples; stage order derived where guides differ, labelled in gaps.",
  "sources": SOURCES,
  "leveling": [
   "Act 1 levels 1-15: Shroud (first chest) + Viper Strike (Renly) + Ethereal Knives; Blade of Night level 6 from first tier-3 uncut gem = pack clear. Dual wield daggers from level 1 (turn off Auto-Equip).",
   "Act 1: King in the Mists skull +30 Spirit -> Jagged Edge (30 Spirit). Dagger bases: Glass Shank 1, Crone Knife 5, Simple Dagger 10, Skinning Knife 16. Be level 14+ before Count Geonor.",
   "Act 2 levels 16-27: first trial -> First Blood (Bloodstalker). Shadow Assault level 14, Shadow Extraction level 22 (Engulfed backstab). Engraved Knife base 27.",
   "Act 3 levels 28-40: Grim Bargain (60 Spirit, Darkness on crit) when Spirit allows; Obsidian Dagger base 33; second trial -> Prospero's Blade.",
   "Acts 4-6 levels 41-65: Eclipse level 52 (100 Glory, Shades do not expire); Phantom Kris req 49; Mail Breaker 45. Cap resistances before maps.",
   "Early maps: Blade of Night clear, Shadow Assault boss under Eclipse; drop Shadow Extraction 66+ in SiahZ endgame route (keep if boss feels weak).",
  ],
  "ascendancyOrder": [
   "First Blood (Act 2 trial: grants Bloodstalker, second Stealth button — skipping it is the biggest leveling mistake per AsmodeusClips)",
   "Prospero's Blade (2nd trial: equip 2 Prospero's Coins from Unique bosses)",
   "Dark Fortune (3rd trial: regenerate 3 Darkness/second, Remnants grant Shadowcloak)",
   "Reaper's Touch (4th trial: 15% more damage vs Rare/Unique; 90% of ladder Assassins run it)",
  ],
  "passivePriorities": [
   "Shade limit 5: Deceptive Coin + Dissimulation (base limit 3, Shades copy Ambush melee at 50% less damage, 6s duration)",
   "Darkness: A Debt to Darkness (+5 max, 35 total = 70% more Ambush), Oath of the Brotherhood (auto-collect Remnants)",
   "Ambush crit: Silent Steps, Distracted Target, Assassinate, Throatseeker, Finish the Job, Moment of Truth",
   "Boss: Honed Blade 50% vs Rare/Unique, Blighted Blade Wither on Ambush",
   "Defence hybrid: Spectral Ward + Subterfuge Mask (evasion/ES feed each other), Mindful Awareness, Enhanced Reflexes deflection",
   "Mana: Conservative Casting early; Killer Instinct full/low life damage; Hollowkeeper curse reduction for Coward's Legacy",
  ],
  "keyUniques": [
   "Coward's Legacy — Mail Belt req 40: always Low Life + 5% MS, cursed with Despair (downside: need 50% body rune + 50% Hollowkeeper curse reduction first)",
   "Seske's Spoon — Crone Knife req 5: crit/Ambush crit, mana on crit kill; carries Act 1-2, then rare daggers win",
   "Viper's Pledge — Bloodletting Dagger req 39: 120-140% phys fallback dagger if rares are bad",
   "Belmund's Bane — Winged Dagger req 61: 200-300% phys, lasts into endgame per Scorpius (price snapshot unverified)",
   "Ryslatha's Coil — belt req 31: life + more max phys (downside: less min phys, no resistances; price quotes conflict)",
   "Sorrowshroud — body req 51: infinite Shade duration while NO helmet (downside: lose helmet slot; variant only)",
  ],
  "rotation": [
   "Packs: Shroud beside pack (not into it) -> Blade of Night Ambush through pack -> kill resets Shroud -> repeat. Bloodstalker = second Stealth when Shroud is down.",
   "Rares: Blade of Night Engulf -> Shadow Extraction x2 while Shroud recharges, or Shadow Assault for fat rares.",
   "Boss: Shades down first (Shadow Assault at nothing x2-3 pre-fight) -> Stealth -> Blade of Night -> Shadow Extraction x3 -> Eclipse at 100 Glory -> Shadow Assault spam.",
  ],
  "defenses": [
   "Hybrid Life + evasion/ES (guide consensus, NOT CI): Spectral Ward, Subterfuge Mask, Ghost Dance ES recovery, Dark Fortune Shadowcloak",
   "Stealth is defence: Shades draw attacks, Blind on Shroud (2.5m, 8m vs Unique), land beside packs not inside",
   "Resistances: cap elemental 75% before maps, chaos 30%+ then rising; endgame ladder samples 75/75/75 with chaos 75-100",
   "CI warning: ladder CI Assassins run ~4.5k+ ES (samples), no guide states a safe CI threshold — CI route is the separate TopzKung_ snapshot build, do not take CI while leveling",
  ],
  "budgetUpgrades": [
   "1. Dagger pair every 5-10 levels (weaker first): flat phys + % phys; vendors at base levels 10/16/33",
   "2. Movement-speed boots 25%+ and life/resistance rares; Goldrim req 10 optional resistance stopgap",
   "3. +melee levels gloves/amulet, flat damage rings, mana leech somewhere",
   "4. Coward's Legacy req 40 + curse reduction (body rune + Hollowkeeper) + Execute III / Direstrike II",
   "5. Endgame dagger pair (Honed/Spectral/Ornate), +3 melee amulet, Prospero's Coins; Mageblood/Kalandra chase last",
  ],
  "endgameScaling": [
   "Blade of Night gem levels first (172% attack damage at gem 20, explosion 102%), then Shadow Assault, Eclipse",
   "Crit from gear: tree crit chance nodes are scarce in 1.0; ladder Blade of Night DPS samples 39k-265k, outliers 1.2-1.6M (poe.ninja display excludes Shade/Eclipse share)",
   "Darkness cap: 30 base +5 A Debt to Darkness +5-7 per Phantom/Spectral Kris; Eclipse uptime via Dark Fortune + Glorious Carnage + Glory glove rune",
   "Assassin ladder share falling 7.0% (Dec 14) -> 4.5% (Dec 25); Blade of Night still largest Assassin skill ~41-49%",
  ],
  "mappingTips": [
   "Shroud beside the pack, Blade of Night immediately — strike at once so the hit still counts from Stealth",
   "No kill = no Shroud reset: if packs survive, daggers are behind; upgrade before pushing tier",
   "Eclipse on dense packs/rare clusters; Glory decays after 15s without new Darkness — Shroud/Bloodstalker to keep it",
   "Movement: boots 25-35% + dashes; ladder total MS samples ~125-145% (derived median ~130%)",
  ],
  "bossingTips": [
   "Pre-place Shades: Shadow Assault at nothing 2-3 times before engaging; Shades copy Ambush from range",
   "Blade of Night first every time: Shadow Extraction does little if target is not Engulfed in Darkness",
   "Eclipse next to boss at 100 Glory + full Darkness, then Shadow Assault without stopping; stunned boss switch Blade of Night",
   "Wind Dancer warning: Gale Force when hit can pull Impales off boss — Ghost Dance is the safer Spirit defence here",
  ],
  "gaps": [
   "Ascendancy order routes conflict: Scorpius/WGE/VietRPG First Blood first (this guide) vs Maxroll/ZiggyD Reaper's Touch -> Veil of Night/Elusive Shade -> Dark Fortune -> Soul Collector/Prospero. Both labelled; respec is possible.",
   "Shroud cooldown quoted 7-8s (Scorpius) vs 9s (WGE): treat as ~7-9s, check in-game tooltip.",
   "Prices conflict by guide/date: mapping set 179 Ex (WGE mid-Dec) vs 7-25 Divine T15 quotes (Dec 15-24). No current price claim — check live trade.",
   "No guide states minimum Life/ES totals or a safe CI transition threshold; shopping floors here are derived.",
   "Tree derived on GGG 1.0.0 planner data (game 1.0.1); support stage order derived where guides differ.",
   "GPU ranking is effect-density analysis for GTX 1660 SUPER, not measured temperature/FPS.",
  ],
 }
}

D = BUILD["detail"]
D["gemLinks"] = [
 gl("Blade of Night", ["Rapid Attacks II", "Close Combat II", "Brutality II", "Inner Rage", "Momentum"],
    "MAIN SKILL, weapon set 1, level 6 (tier 3 uncut gem). Ambush from Stealth dashes through pack, Engulfs in Darkness; deaths explode and drop Darkness Remnants. Gem 20: 172% attack damage, explosion 102%. Leveling supports: Brutality I + Rapid Attacks I first, Magnified Area II optional clear swap. Physical route: no elemental supports (Brutality cuts elemental)."),
 gl("Shadow Assault", ["Crescendo II", "Brutality II", "Close Combat II", "Ancestral Call II", "Execute III"],
    "BOSS skill, level 14. Final strike spawns a Shade dash; active Shades teleport and repeat. Under Eclipse spam this. Leveling: Crescendo I first."),
 gl("Shadow Extraction", ["Heavy Swing", "Heft", "Brutality II", "Ancestral Call II", "Close Combat II"],
    "Level 22. Consumes Engulfed in Darkness: Shade backstabs target (1.0.1: 197% gem 7 to 374% gem 20), up to 3x on bosses. Blade of Night first or it does little. SiahZ endgame drops it 66+; keep while boss feels weak."),
 gl("Shroud", ["Conceal", "Cooldown Recovery II", "Deatheater", "Efficiency II", "Resilient Shades II"],
    "Level 1 starting skill, daggers only. Dash into Stealth, leave Shade, Blind 2.5m (8m Unique). Kill outside Stealth resets cooldown (~7-9s, sources conflict). Keep gem level low early (mana): level 1 start, 3 in Act 2. Conceal refills Darkness on Stealth — one copy goes here first. Beguiling Shades swap if Stealth timing feels tight (+1s, costs a Shade)."),
 gl("Bloodstalker", ["Conceal", "Retreat III", "Brutality II", "Culling Strike II"],
    "Granted by First Blood ascendancy (Act 2 trial). Second Stealth button: Stealth + Shade, Prey target, kill heals and chains dagger; 9s cooldown reset by kill out of Stealth. Use when standing in the middle of a pack."),
 gl("Eclipse", ["Glorious Carnage", "Rapid Casting II", "Efficiency II", "Reprieve", "Mobility"],
    "Level 52, 100 Glory (built by gaining Darkness). Every attack counts as Ambush at max Darkness, Shades do not expire; drains Darkness faster after 3s, 80% less Darkness gain while active. Press next to target at full Glory + Darkness."),
 gl("Viper Strike", ["Escalating Poison", "Deadly Poison I", "Brutality I"],
    "LEVELING boss skill levels 1-21 (tier 1 gem). Extracts Impales from Ethereal Knives/Shrapnel Trap, poison. Drop once Blade of Night + Shadow Extraction + ascendancy are online (22+), or keep as boss filler."),
 gl("Ethereal Knives", ["Brutality I", "Retreat I"],
    "LEVELING, weapon set 2. Throws Impales from Stealth without breaking it; Viper Strike extracts. Optional after Eclipse 52."),
 gl("Jagged Edge", ["Prolonged Duration I", "Clarity I"],
    "30 Spirit, level 10. Extracting Impales adds flat physical to melee hits. First Spirit pick after King in the Mists. Drop later if Spirit is short (Grim Bargain + Ghost Dance = 90)."),
 gl("Grim Bargain", [],
    "60 Spirit, level 26. Darkness regeneration on crit + Darkness counts as 10-22% increased amount consumed. Eclipse fuel. Act 3+ when 60 Spirit free."),
 gl("Ghost Dance", ["Cooldown Recovery II", "Direstrike II"],
    "30 Spirit, level 10. Ghost Shrouds restore ES when hit. Direstrike II optional with Coward's Legacy: +70% increased attack damage for +40 Spirit (needs Spirit gear). Safer than Wind Dancer here (Gale Force pulls Impales)."),
 gl("Nightmare", [],
    "OPTIONAL level 52 (WGE/Scorpius route). Second Glory skill beside Eclipse for boss burst setup. Skip if buttons already feel tiring."),
]
D["gearBySlot"] = [
 gear("Main Hand Dagger", "Flat physical + % increased physical, +melee levels, attack speed, crit",
      "Upgrade base every 5-10 levels: Glass Shank 1, Crone Knife 5, Simple Dagger 10, Skinning Knife 16, Engraved Knife 27, Obsidian Dagger 33, Mail Breaker 45, Phantom Kris 49 (+5-7 max Darkness). Better dagger main hand. Seske's Spoon req 5 stopgap.",
      "Honed Dagger req 72 / Spectral Kris req 76 (+Darkness) / Ornate Knife req 77 (Ambush damage Lucky): high phys, crit chance/damage, attack speed, +melee levels. Belmund's Bane req 61 budget bridge.", "Phantom Kris"),
 gear("Off Hand Dagger", "Same as main: flat/% physical first, upgrade weaker dagger first",
      "Second dagger from level 1 (Wounded Man drop / vendor). Same base ladder as main hand; never let one dagger lag 10+ levels.",
      "Second endgame dagger (Honed/Spectral/Ornate pair). Dual-wield Ambush hits with both weapons.", "Obsidian Dagger"),
 gear("Weapon Set 2 (leveling)", "Trap/Ethereal Knives Impale setup, cheap",
      "Any trap weapon + Ethereal Knives for boss Impales levels 1-51. Spend almost nothing here.",
      "Retire after Eclipse 52; set 2 becomes utility/attribute swap if needed.", "Shrapnel Trap"),
 gear("Helmet", "Evasion/ES, life, resistances, crit endgame",
      "Life/resistance rare; Goldrim req 10 (25-35% all elemental res, no life) optional stopgap. Thrillsteel req 27 permanent Onslaught variant (needs 40 Str, no res).",
      "High evasion/ES + crit chance + resistances; Subterfuge Mask feeds evasion from helmet ES. Sorrowshroud variant wears NO helmet.", "Goldrim"),
 gear("Body Armour", "Evasion/ES, life, resistances, Spirit endgame",
      "Evasion or evasion/ES rare, life + resistances. Foxshade req 4 (20% MS at full life) leveling option. Armour/ES while leveling if pure evasion feels weak.",
      "Assassin Garb req 73 / Falconer's Jacket req 75 (5% MS implicit) high evasion/ES, life, resistances, Spirit. Curse-reduction rune socket for Coward's Legacy.", "Assassin Garb"),
 gear("Gloves", "Flat physical, attack speed, +melee levels, life/resistances",
      "Flat-damage rare gloves carry Act 1; check vendors. Life + resistances.",
      "+2 melee skills, attack speed, crit damage, life/resistances. Glory-gain rune for Eclipse uptime.", "Skinning Knife"),
 gear("Boots", "Movement speed first, life, resistances, evasion/ES",
      "Any MS rare, never swap MS boots for defence. 15-25% MS leveling, life + resistances.",
      "30-35% MS Daggerfoot Shoes style, life, resistances 60% total, evasion/ES, chaos res.", "Daggerfoot Shoes"),
 gear("Belt", "Life, resistances; Coward's Legacy is the upgrade",
      "Life/resistance rare belt. Ryslatha's Coil req 31 damage option (no resistances, price quotes conflict).",
      "Coward's Legacy req 40: always Low Life (Execute III 30% more, Killer Instinct 60%), 5% MS. Downside Despair curse: only with body rune 50% + Hollowkeeper 50% curse reduction ready.", "Coward's Legacy"),
 gear("Amulet", "+melee skill levels, life, resistances, attributes, Spirit",
      "Attribute/resistance rare (Lapis/Solar Amulet style); fix Dex/Int for gems/daggers.",
      "+3 melee skills, crit damage, life, resistances, Spirit if short. +2 is the mapping floor.", "Phantom Kris"),
 gear("Rings", "Flat physical/lightning, life, resistances, mana leech",
      "Flat-damage + resistance rares; Blackheart req 1 / Death Rush req 26 (Onslaught on kill) leveling options. Mana leech on one ring/gloves.",
      "Double flat damage + life + resistances/chaos; 40% total resistance per ring mapping floor. Kalandra's Touch chase mirror only.", "Death Rush"),
 gear("Jewels / Coins", "Crit damage, ambush/dagger damage, evasion/ES; Prospero's Coins x2",
      "Rare jewels life/damage filler. Coins drop from Unique bosses after Prospero's Blade.",
      "Prospero's Coins (lightning/Shade/Darkness variants) + crit jewels. Coin value is build-specific — check tooltip before buying.", "Seske's Spoon"),
 gear("Flask / Charms", "Mana flask first, life flask, ailment charms",
      "Mana flask upgraded every size (button-heavy, mana is the early wall); life flask; resistance charm swap per act boss.",
      "Mana sustain solved (leech/regen), ailment + chaos charm set, stun/freeze cover for melee.", "Foxshade"),
]
D["gemPickOrder"] = [
 {"order": 1, "when": "Level 1", "gemType": "skill", "pick": "Shroud", "why": "Starting skill, first chest. Stealth dash + Shade."},
 {"order": 2, "when": "Level 1", "gemType": "skill", "pick": "Viper Strike", "why": "Renly reward. Leveling boss hit, extracts Impales."},
 {"order": 3, "when": "Level 1", "gemType": "skill", "pick": "Ethereal Knives", "why": "Clearfell chest, weapon set 2. Impales from Stealth."},
 {"order": 4, "when": "Level 6", "gemType": "skill", "pick": "Blade of Night", "why": "First tier-3 uncut gem. Main clear from here; gets every new uncut gem first."},
 {"order": 5, "when": "Level 6", "gemType": "support", "pick": "Conceal", "forSkill": "Shroud", "why": "Darkness refill on entering Stealth. One copy: Shroud first."},
 {"order": 6, "when": "Level 6-10", "gemType": "support", "pick": "Brutality I", "forSkill": "Blade of Night", "why": "Physical route damage. Rapid Attacks I next socket."},
 {"order": 7, "when": "Level 10", "gemType": "spirit", "pick": "Jagged Edge", "why": "30 Spirit after King in the Mists skull. Flat phys on Impale extract."},
 {"order": 8, "when": "Level 14", "gemType": "skill", "pick": "Shadow Assault", "why": "Boss burst + Shade source. Crescendo I support."},
 {"order": 9, "when": "Act 2 trial", "gemType": "skill", "pick": "Bloodstalker", "why": "Granted by First Blood ascendancy. Second Stealth button."},
 {"order": 10, "when": "Level 22", "gemType": "skill", "pick": "Shadow Extraction", "why": "Engulfed backstab, rare/boss finisher while Shroud recharges."},
 {"order": 11, "when": "Level 25+", "gemType": "jeweller", "pick": "Lesser Jeweller's Orb (3rd support)", "forSkill": "Blade of Night", "why": "3rd socket main skill first: Brutality II / Magnified Area II clear swap."},
 {"order": 12, "when": "Level 26", "gemType": "spirit", "pick": "Grim Bargain", "why": "60 Spirit. Darkness on crit, Eclipse fuel. Needs Act 3 skull Spirit."},
 {"order": 13, "when": "Level 26+", "gemType": "spirit", "pick": "Ghost Dance", "why": "30 Spirit ES defence. Total 120 with Jagged Edge: drop Jagged or +20 Spirit gear."},
 {"order": 14, "when": "Level 45+", "gemType": "jeweller", "pick": "Greater Jeweller's Orb (4th support)", "forSkill": "Blade of Night", "why": "4th socket: Close Combat II. Then Shadow Assault sockets."},
 {"order": 15, "when": "Level 52", "gemType": "skill", "pick": "Eclipse", "why": "100 Glory: every attack Ambush, Shades do not expire. Build comes online."},
 {"order": 16, "when": "Level 52", "gemType": "support", "pick": "Glorious Carnage", "forSkill": "Eclipse", "why": "Glory sustain for Eclipse uptime."},
 {"order": 17, "when": "Level 65+", "gemType": "jeweller", "pick": "Perfect Jeweller's Orb (5th support)", "forSkill": "Blade of Night", "why": "5th socket: Inner Rage / Momentum. Then Shadow Assault 5th."},
 {"order": 18, "when": "Maps", "gemType": "support", "pick": "Execute III", "forSkill": "Shadow Assault", "why": "Coward's Legacy Low Life payoff: 30% more damage always on."},
]
D["gemPickOrderBasis"] = "derived"
D["gemPickOrderConfidence"] = "medium"
D["gemPickOrderGaps"] = ["Order derived from Scorpius/VietRPG/WGE stage guides; exact uncut drop timing varies. Support tiers: II versions need higher uncut support gems (area gates) — check gem panel."]
D["skillBar"] = {
 "basis": "suggested",
 "note": "SUGGESTED keybinds (WASD defaults) — not official, rebind freely. Shroud beside pack, Blade of Night at once.",
 "slots": [
  {"key": "LMB", "skill": "Move", "use": "Walk / reposition. Do not sprint in Stealth into light radius.", "stage": "Always"},
  {"key": "RMB", "skill": "Blade of Night", "use": "Ambush pack clear from Stealth; Engulf rares/bosses first.", "stage": "Packs + boss"},
  {"key": "Q", "skill": "Shroud", "use": "Dash beside pack into Stealth, leave Shade. Kill resets cooldown.", "stage": "Every pack"},
  {"key": "E", "skill": "Bloodstalker", "use": "Second Stealth when Shroud down or standing in pack middle.", "stage": "Packs + boss"},
  {"key": "R", "skill": "Shadow Assault", "use": "Boss burst; pre-place Shades at nothing before boss.", "stage": "Boss / fat rare"},
  {"key": "T", "skill": "Shadow Extraction", "use": "Engulfed target backstab while Shroud recharges.", "stage": "Rare / boss"},
  {"key": "F", "skill": "Eclipse", "use": "100 Glory: every attack Ambush, Shades stay. Press next to target.", "stage": "52+ packs/boss"},
  {"key": "Ctrl+Q", "skill": "Jagged Edge", "use": "30 Spirit toggle ON once (drop if Spirit short).", "stage": "Buff ON"},
  {"key": "Ctrl+E", "skill": "Grim Bargain", "use": "60 Spirit toggle ON once. Darkness on crit.", "stage": "Buff ON"},
  {"key": "Ctrl+R", "skill": "Ghost Dance", "use": "30 Spirit toggle ON once. ES recovery when hit.", "stage": "Buff ON"},
  {"key": "Ctrl+T", "skill": "Viper Strike", "use": "Leveling boss hit until 22+, then retire.", "stage": "Leveling"},
 ],
 "rotation": [
  "Packs: Shroud (Q) beside pack -> Blade of Night (RMB) -> kill resets Shroud -> next pack. Bloodstalker (E) if Shroud down.",
  "Boss: Shadow Assault (R) at nothing x2-3 Shades -> Shroud (Q) -> Blade of Night (RMB) -> Shadow Extraction (T) x3 -> Eclipse (F) at 100 Glory -> Shadow Assault (R) spam.",
 ],
}
D["gemLevelGuide"] = [
 {"skill": "Blade of Night", "priority": "1 — highest", "action": "Level up first, every new uncut gem", "target": "20 at level 90", "requirement": "Tier 3 gem, level 6; Dex/Int grows per level — check tooltip", "quality": "Quality after damage supports", "why": "Main clear + Engulf; 172% at gem 20."},
 {"skill": "Shadow Assault", "priority": "2", "action": "Level second", "target": "20", "requirement": "Level 14 unlock", "quality": "After Blade of Night", "why": "Boss burst + Shade dash 281% at gem 20."},
 {"skill": "Eclipse", "priority": "2", "action": "Level with Shadow Assault", "target": "20", "requirement": "Level 52, 100 Glory", "quality": "Glory sustain supports first", "why": "Ambush window; uptime beats level."},
 {"skill": "Shroud", "priority": "low — keep low early", "action": "Keep gem level 1 start, 3 in Act 2, level endgame", "target": "3 campaign", "requirement": "Daggers only", "quality": "Later", "why": "Higher level = more mana; utility not damage."},
 {"skill": "Bloodstalker", "priority": "3", "action": "Level after main two", "target": "20 endgame", "requirement": "Granted by First Blood", "quality": "Later", "why": "Second Stealth + Prey heal/chain."},
 {"skill": "Shadow Extraction", "priority": "3", "action": "Level while used; drop 66+ optional", "target": "20 if kept", "requirement": "Level 22", "quality": "Later", "why": "Backstab 374% at gem 20 (1.0.1)."},
 {"skill": "Viper Strike", "priority": "leveling only", "action": "Level 1-21, retire 22+", "target": "Campaign only", "requirement": "Tier 1 gem", "quality": "Quality priority early per guides", "why": "Early boss poison/Impale extract."},
 {"skill": "Grim Bargain", "priority": "spirit", "action": "Level as attributes allow", "target": "20", "requirement": "60 Spirit, level 26", "quality": "Darkness effect", "why": "Eclipse fuel."},
 {"skill": "Ethereal Knives", "priority": "leveling only", "action": "Level 1-51, retire after Eclipse", "target": "Campaign only", "requirement": "Weapon set 2", "quality": "Later", "why": "Impales from Stealth for Viper Strike."},
 {"skill": "Jagged Edge", "priority": "spirit", "action": "Level as attributes allow; drop if Spirit short", "target": "20 if kept", "requirement": "30 Spirit, level 10", "quality": "Later", "why": "Flat phys on Impale extract."},
 {"skill": "Ghost Dance", "priority": "spirit", "action": "Level as attributes allow", "target": "20", "requirement": "30 Spirit, level 10", "quality": "Later", "why": "ES recovery when hit."},
 {"skill": "Nightmare", "priority": "optional", "action": "Only if buttons feel fine", "target": "20 if used", "requirement": "Level 52", "quality": "Later", "why": "Second Glory boss window (WGE route)."},
]
D["gemLevelNote"] = "Gem order: Blade of Night > Shadow Assault > Eclipse > Bloodstalker/Extraction, max 20 by uncut gems (+levels from gear on top). Shroud stays low early for mana. Attribute short: keep gem at lower level, do not brick the button."

def gp_row(slot, name, req, min_stats, icon_name):
    return {"slot": slot, "name": name, "req": req, "minStats": min_stats, **icon(icon_name)}

D["gearProgression"] = {
 "basis": "derived stages + verified reqs (labelled)",
 "note": "Minimums are derived shopping floors (wear 10-20 levels), not guide-published rolls. Prices conflict by guide/date — check live trade before buying. Daggers are the whole build: upgrade weaker first every 5-10 levels.",
 "stages": [
  {"stage": "Stage 1 · Act 1 start", "levels": "Level 1-15",
   "note": "Shroud + Viper Strike, Blade of Night at 6. Spend almost nothing; vendors + drops.",
   "rows": [
    gp_row("Daggers x2", "Glass Shank -> Crone Knife -> Simple Dagger", "1 / 5 (9 Dex 8 Int) / 10 (15 Dex 11 Int)", "Flat physical first; Seske's Spoon req 5 if cheap (1 Ex snapshot Dec 21, unverified now)", "Crone Knife"),
    gp_row("Boots", "Rare MS boots / Foxshade", "Foxshade req 4", "Movement speed, life; Foxshade 20% MS at full life", "Foxshade"),
    gp_row("Helmet", "Goldrim (optional)", "10", "25-35% all elemental resistances stopgap; downside no life", "Goldrim"),
    gp_row("Flask", "Mana flask", "Upgrade sizes", "Mana is the early wall; take each better size ASAP", "Glass Shank"),
   ]},
  {"stage": "Stage 2 · Bloodstalker online", "levels": "Level 16-40",
   "note": "First Blood trial, Shadow Extraction 22, Grim Bargain 26. Dagger bases 16/27/33.",
   "rows": [
    gp_row("Daggers x2", "Skinning Knife -> Engraved Knife -> Obsidian Dagger", "16 (21/16) / 27 (33/24) / 33 (39/29)", "Flat + % physical, attack speed; check vendors at 16/33", "Skinning Knife"),
    gp_row("Belt", "Rare life/res belt or Ryslatha's Coil", "Ryslatha req 31", "Life + resistances; Ryslatha damage option, no resistances, price conflict", "Ryslatha's Coil"),
    gp_row("Gloves / Rings", "Flat physical rares", "Drop", "Flat phys, life, resistances, mana leech somewhere; Death Rush req 26 option", "Death Rush"),
    gp_row("Body / Helmet", "Evasion/ES rares", "Drop", "Life + resistances; armour/ES if pure evasion feels weak", "Assassin Garb"),
   ]},
  {"stage": "Stage 3 · Eclipse online", "levels": "Level 41-65",
   "note": "Eclipse 52, Phantom Kris 49, Coward's Legacy setup. Cap resistances before maps.",
   "rows": [
    gp_row("Daggers x2", "Mail Breaker -> Phantom Kris", "45 (52/37) / 49 (57/40)", "Phantom Kris +5-7 max Darkness implicit; flat/% phys, crit, attack speed", "Phantom Kris"),
    gp_row("Belt", "Coward's Legacy", "40", "Always Low Life + 5% MS; ONLY with body curse rune 50% + Hollowkeeper 50% ready", "Coward's Legacy"),
    gp_row("Boots", "Rare MS boots", "Drop", "25%+ MS, life, 50% total resistance floor (derived)", "Daggerfoot Shoes"),
    gp_row("Amulet / Gloves", "+melee levels rares", "Drop", "+2 melee amulet mapping floor, +melee gloves, life/resistances", "Phantom Kris"),
   ]},
  {"stage": "Stage 4 · Maps to endgame", "levels": "Level 66+",
   "note": "Hybrid Life/ES. CI is the separate TopzKung_ snapshot, not this stage.",
   "rows": [
    gp_row("Daggers x2", "Hexed Blade -> Honed Dagger / Spectral Kris / Ornate Knife", "67 / 72 (88/67) / 76 / 77", "High phys + crit + attack speed + melee levels; Belmund's Bane req 61 bridge", "Honed Dagger"),
    gp_row("Body", "Assassin Garb / Falconer's Jacket", "73 / 75", "High evasion/ES, life, resistances, Spirit; Falconer 5% MS implicit", "Falconer's Jacket"),
    gp_row("Boots", "Daggerfoot Shoes style rare", "80 base", "30-35% MS, life, resistances, evasion/ES, chaos res", "Daggerfoot Shoes"),
    gp_row("Amulet", "+3 melee rare", "Drop", "+3 melee, crit damage, life, resistances, Spirit if short", "Spectral Kris"),
   ]},
 ],
}
D["stepByStepGuide"] = [
 {"stage": "Stage 1 · Levels 1-15 · Act 1", "levels": "1-15",
  "goal": "Shroud + Viper Strike, Blade of Night at 6. Learn beside-pack Shroud.",
  "gear": ["Dual daggers from level 1 (Auto-Equip off): Glass Shank -> Crone Knife 5 -> Simple Dagger 10.",
           "MS boots first buy; flat-damage gloves/rings from vendors; life/resistance drops."],
  "gems": ["Shroud + Conceal. Viper Strike + Escalating Poison. Ethereal Knives set 2 for Impales.",
           "Blade of Night level 6: Brutality I + Rapid Attacks I. Jagged Edge 30 Spirit after King in the Mists."],
  "tree": ["Shadow start: Killer Instinct, Conservative Casting, toward Silent Steps (derived tree leveling slice)."],
  "ascendancy": "No trial yet. Be level 14+ before Count Geonor.",
  "campaign": "King in the Mists skull +30 Spirit. Red Vale weapon piles drop Crone Knife base.",
  "rotation": "Packs: Shroud beside pack -> Blade of Night. Boss: Blade of Night -> Shroud out -> Ethereal Knives x2 -> Viper Strike.",
  "extras": "Mana flask upgrades ASAP. Keep Shroud gem level 1.",
  "buyOrder": "Daggers -> MS boots -> flat gloves/rings. Save currency."},
 {"stage": "Stage 2 · Levels 16-40 · Acts 2-3", "levels": "16-40",
  "goal": "Bloodstalker second Stealth, Shadow Extraction, Grim Bargain.",
  "gear": ["Skinning Knife 16 -> Engraved Knife 27 -> Obsidian Dagger 33, weaker dagger first.",
           "Life/resistance evasion-ES rares; mana leech somewhere."],
  "gems": ["Shadow Assault 14 (Crescendo I), Shadow Extraction 22, Grim Bargain 60 Spirit at 26.",
           "Lesser Jeweller's Blade of Night 3rd socket. Ghost Dance 30 Spirit if pool allows."],
  "tree": ["Shade/Darkness core: Oath of the Brotherhood, A Debt to Darkness, Deceptive Coin, Dissimulation."],
  "ascendancy": "Act 2 trial: First Blood. 2nd trial: Prospero's Blade.",
  "campaign": "Act 3 skull +30 Spirit (60 total). Resistances climbing, chaos valued.",
  "rotation": "Packs: Shroud -> Blade of Night, Bloodstalker when Shroud down. Rares: Engulf -> Extraction x2.",
  "extras": "Shroud gem level 3 in Act 2. Beguiling Shades if Stealth timing tight.",
  "buyOrder": "Daggers 16/33 -> boots -> +melee gloves/amulet."},
 {"stage": "Stage 3 · Levels 41-65 · Eclipse", "levels": "41-65",
  "goal": "Eclipse 52: every attack Ambush. Phantom Kris, Coward's Legacy setup.",
  "gear": ["Mail Breaker 45 -> Phantom Kris 49 (+Darkness). 25%+ MS boots, cap resistances.",
           "Coward's Legacy req 40 ONLY with curse reduction ready (body rune + Hollowkeeper)."],
  "gems": ["Eclipse 52 + Glorious Carnage. Greater Jeweller's Blade of Night 4th socket (Close Combat II).",
           "Spirit: Grim Bargain 60 + Ghost Dance 30 = 90; Jagged Edge +30 needs +20 Spirit gear."],
  "tree": ["Ambush crit + evasion/ES: Throatseeker, Spectral Ward, Subterfuge Mask, Hollowkeeper."],
  "ascendancy": "3rd trial: Dark Fortune (3 Darkness/second).",
  "campaign": "Act 5 skull +40 Spirit (100 total). Cap elemental 75% before maps.",
  "rotation": "Eclipse at 100 Glory next to pack/boss -> Blade of Night packs, Shadow Assault boss, no stopping.",
  "extras": "Glory decays 15s without Darkness: Shroud/Bloodstalker while boss talks.",
  "buyOrder": "Phantom Kris pair -> Coward's Legacy + curse setup -> +2 melee amulet."},
 {"stage": "Stage 4 · Level 66+ · Maps", "levels": "66+",
  "goal": "Fast map chain, boss burst. Hybrid Life/ES, not CI.",
  "gear": ["Hexed Blade 67 -> Honed/Spectral/Ornate endgame pair; Assassin Garb/Falconer's body; 30-35% MS boots.",
           "+3 melee amulet, Prospero's Coins, chaos resistance rising."],
  "gems": ["Perfect Jeweller's Blade of Night 5th, Shadow Assault 5th (Execute III with Coward's).",
           "Drop Shadow Extraction 66+ optional (SiahZ route); keep if boss weak."],
  "tree": ["Finish derived 123: extra evasion/ES/crit targets, drop extra first if respec needed."],
  "ascendancy": "4th trial: Reaper's Touch. Soul Collector swap only dense late maps (variant).",
  "campaign": "Waystones boss-first, cap checks, GPU test Eclipse dense packs on 1660 SUPER.",
  "rotation": "Shroud -> Blade chain pack to pack; Eclipse dense packs; boss Shades pre-placed -> Eclipse -> Shadow Assault.",
  "extras": "CI endgame = separate TopzKung_ snapshot build page. Do not take CI on this tree.",
  "buyOrder": "Endgame daggers -> body/boots -> amulet/coins -> chase uniques last."},
]
D["stepByStepNote"] = "Derived stage plan from Scorpius (Dec 23) + VietRPG/AsmodeusClips/SiahZ (Dec 24) + WGE 1.0.1 guides. Verify gem attributes/tooltips in game before spending."
D["gameplaySteps"] = {
 "note": "Exact buttons, in order. Solo Leveling loop: Shroud = enter shadow, Shades = your shadow soldiers copying Ambush, Eclipse = shadow realm window. Vs Poisonburst Pathfinder: faster dash chain, more buttons/timing. Vs Soul Bank Lich: instant hits not DoT ramp, melee not ranged. GPU (analysis, unmeasured): medium on GTX 1660 SUPER — Shade copies + Eclipse + Engulf explosions; test dense Eclipse packs, cap FPS 60, FSR Quality if hot.",
 "play": [
  {"id": "pack", "title": "Normal pack — Shroud, Blade, next pack", "tag": "Every pack",
   "skills": ["Shroud", "Blade of Night", "Bloodstalker"],
   "steps": [
    "Shroud (Q) BESIDE the pack, not into it. Landing inside reveals you and loses Ambush.",
    "Blade of Night (RMB) immediately through the pack. Strike at once: hit counts from Stealth, Shades copy it at 50% less damage.",
    "Engulfed enemies explode on death and drop Darkness Remnants. Oath of the Brotherhood collects them when Stealth breaks.",
    "Kill resets Shroud cooldown. Shroud straight to next pack. Chain: dash, slash, dash, slash.",
    "Pack survived / Shroud down: Bloodstalker (E) second Stealth, Blade of Night again. Still alive: daggers are behind, upgrade.",
    "Eclipse (F) ready + dense pack: press Eclipse, Blade of Night without stopping until Darkness dry."],
   "rule": "Beside pack, hit at once. No kill = no reset — that is the build's failure mode."},
  {"id": "rare", "title": "Rare enemy — Engulf, extract, assault", "tag": "Rares",
   "skills": ["Blade of Night", "Shadow Extraction", "Shadow Assault"],
   "steps": [
    "Shroud (Q) beside rare, Blade of Night (RMB) to Engulf in Darkness first. Always Blade first.",
    "Shadow Extraction (T) on Engulfed rare: Shade backstabs. Repeat while Shroud recharges (up to 2x rares).",
    "Fat rare still alive: Bloodstalker (E) Stealth, Shadow Assault (R) burst.",
    "Dodge-roll slams between buttons. Never stand in melee watching Shades."],
   "rule": "Extraction without Engulf does little. Blade of Night first, every time."},
  {"id": "boss", "title": "Boss — Shades down, Eclipse, assault spam", "tag": "Boss",
   "skills": ["Shadow Assault", "Shroud", "Blade of Night", "Shadow Extraction", "Eclipse"],
   "steps": [
    "Before engaging: Shadow Assault (R) at nothing 2-3 times to put Shades down. They copy your Ambush from range.",
    "Glory decays after 15s without new Darkness: while boss talks, Shroud/Bloodstalker to keep Glory.",
    "Shroud (Q) Stealth, Blade of Night (RMB) Engulf, Shadow Extraction (T) up to 3x on boss.",
    "Eclipse (F) at 100 Glory + full Darkness, next to boss. Every attack now Ambush, Shades do not expire.",
    "Shadow Assault (R) spam under Eclipse. Boss stunned: switch Blade of Night.",
    "Eclipse ends when Darkness dry: back to Shroud -> Blade -> Extraction, rebuild Glory."],
   "rule": "Eclipse is the delete window. Enter it full Glory + full Darkness, next to target."},
 ],
 "rules": [
  {"mark": "✓", "title": "Timing rules", "items": [
   "Land beside pack, strike immediately — waiting breaks Stealth",
   "Beguiling Shades swap if timing tight: +1s Stealth, costs a Shade",
   "Keep Shroud gem level low early: mana wall is real",
   "Daggers every 5-10 levels or clear feels clunky (>3 hits = upgrade)"]},
  {"mark": "!", "title": "Danger rules", "items": [
   "Melee range, squishy: stealth/Shades are defence, not armour",
   "Coward's Legacy Despair: curse reduction ready BEFORE equipping",
   "Wind Dancer Gale Force can pull Impales off boss: Ghost Dance safer",
   "CI is a different build page (TopzKung_): never CI while leveling"]},
  {"mark": "GPU", "title": "GTX 1660 SUPER test (analysis)", "items": [
   "Effect density medium: 5 Shade copies + Eclipse + Engulf explosions",
   "Test: Eclipse dense pack, watch temp/FPS before Divine spends",
   "Settings if hot: 60 FPS cap, FSR Quality, shadows low, bloom low",
   "Lighter than minion army/Oil Grenade, heavier than Soul Bank Lich"]},
 ],
 "early": [
  {"band": "Levels 1-5", "title": "Shroud + Viper Strike", "tag": "Act 1",
   "skills": ["Shroud", "Viper Strike", "Ethereal Knives"],
   "press": ["Shroud (Q) beside pack.", "Viper Strike Ambush hit.", "Boss: Ethereal Knives Impales, Viper Strike extract."],
   "check": ["Dual daggers equipped", "Crone Knife at 5", "Mana flask ready"]},
  {"band": "Levels 6-21", "title": "Blade of Night clear", "tag": "Act 1-2",
   "skills": ["Shroud", "Blade of Night", "Jagged Edge"],
   "press": ["Shroud (Q) beside pack.", "Blade of Night (RMB) through pack.", "Kill resets Shroud: next pack."],
   "check": ["Jagged Edge ON after King skull", "Skinning Knife at 16", "Level 14+ before Geonor"]},
  {"band": "Levels 22-51", "title": "Bloodstalker + Extraction", "tag": "Acts 2-4",
   "skills": ["Bloodstalker", "Blade of Night", "Shadow Extraction"],
   "press": ["Shroud or Bloodstalker Stealth.", "Blade of Night Engulf.", "Shadow Extraction survivors/rares."],
   "check": ["First Blood taken", "Grim Bargain Spirit plan", "Obsidian Dagger at 33"]},
  {"band": "Level 52+", "title": "Eclipse shadow realm", "tag": "Acts 5-6/maps",
   "skills": ["Eclipse", "Blade of Night", "Shadow Assault"],
   "press": ["Build 100 Glory from Darkness.", "Eclipse (F) next to pack/boss.", "Blade packs, Shadow Assault boss, no stopping."],
   "check": ["Phantom Kris pair", "Resistances capped", "Coward's curse setup ready"]},
 ],
 "earlyNote": "Early buttons per band. Full power at Eclipse 52; before that weak/clumsy is normal for this build (guides agree).",
}
D["endgameGearGuide"] = {
 "title": "Shadow Solo Leveling gear — buy order (one recommended per slot)",
 "note": "Researched 2026-12-26: Scorpius Dec 23, VietRPG Dec 24, WGE 1.0.1, poe.ninja samples Dec 24-26, poe2db.tw Coward's Legacy. Minimums derived shopping floors (wear 10-20 levels). Prices conflict (mapping 179 Ex WGE mid-Dec vs 7-25 Divine T15 quotes Dec 15-24) — no current price claim, check live trade.",
 "current": "Jack checkpoint: new Shadow character level 1. Route: Blade of Night 6 -> Bloodstalker Act 2 -> Eclipse 52 -> maps hybrid Life/ES. CI chase variant is the separate TopzKung_ snapshot build (level 98, 945k Dagger Stab, Mageblood/Kalandra) — cross-link, not this buy order.",
 "targets": [
  "Daggers first always: flat/% physical, upgrade weaker every 5-10 levels",
  "Elemental resistances 75% cap before maps, chaos 30%+ rising to 75% endgame",
  "Boots 25% MS mapping, 30-35% endgame; total MS ladder samples ~125-145%",
  "Spirit 120 listed (Jagged 30 + Grim 60 + Ghost 30) vs 100 campaign: +20 Spirit gear or drop Jagged Edge",
  "Coward's Legacy only with 100% curse-effect reduction ready (body rune + Hollowkeeper)",
 ],
 "rows": [
  {"order": 1, "slot": "Daggers x2", "name": "Rare dagger pair (Phantom Kris -> Honed/Spectral/Ornate)", "req": "49 / 72-77", "status": "CORE — biggest lever",
   "minStats": "Flat physical + % physical, attack speed, crit; Phantom Kris +5-7 max Darkness implicit",
   "why": "Both daggers hit on Ambush; damage type flexible for Blade of Night, physical scales Impale/poison early",
   "downside": "Two upgrades forever; bad daggers = clunky >3-hit packs", **icon("Phantom Kris")},
  {"order": 2, "slot": "Boots", "name": "Rare MS boots (Daggerfoot Shoes style)", "req": "Drop / 80 base", "status": "CORE",
   "minStats": "25% MS mapping, 30-35% endgame, life, resistances, evasion/ES",
   "why": "Movement is clear speed + defence between Shroud resets",
   "downside": "Never trade MS for defence stats", **icon("Daggerfoot Shoes")},
  {"order": 3, "slot": "Belt", "name": "Coward's Legacy (Mail Belt)", "req": "40", "status": "BIG UPGRADE — setup first",
   "minStats": "Always Low Life, 5% MS, +20-30 Dex; curse reduction 100% ready",
   "why": "Execute III 30% more + Killer Instinct 60% + Direstrike II always on; SiahZ: doubled damage",
   "downside": "Cursed Despair lowers chaos res; no life/resistances on belt", **icon("Coward's Legacy")},
  {"order": 4, "slot": "Body Armour", "name": "Assassin Garb / Falconer's Jacket rare", "req": "73 / 75", "status": "CORE defence",
   "minStats": "High evasion/ES, life, resistances, Spirit, curse-reduction rune socket",
   "why": "Spectral Ward ES from evasion; Falconer 5% MS implicit",
   "downside": "Sorrowshroud variant loses helmet; plain rare is the safe route", **icon("Assassin Garb")},
  {"order": 5, "slot": "Amulet", "name": "+melee levels rare amulet", "req": "Drop", "status": "CORE damage",
   "minStats": "+2 melee mapping, +3 endgame, life, resistances, Spirit/attributes",
   "why": "Every melee level scales Blade/Assault/Extraction together",
   "downside": "+3 copies expensive; +2 wears long", **icon("Phantom Kris")},
  {"order": 6, "slot": "Gloves", "name": "+melee / flat phys rare gloves", "req": "Drop", "status": "CORE damage",
   "minStats": "Flat physical, attack speed, +melee levels, life/resistances",
   "why": "Flat damage + levels + Glory rune socket for Eclipse",
   "downside": "All three together is the expensive roll", **icon("Skinning Knife")},
  {"order": 7, "slot": "Helmet", "name": "Evasion/ES crit rare helmet", "req": "Drop", "status": "Defence",
   "minStats": "Evasion/ES, life, resistances, crit chance endgame",
   "why": "Subterfuge Mask evasion from helmet ES",
   "downside": "Goldrim/Thrillsteel stopgaps have no life/res", **icon("Goldrim")},
  {"order": 8, "slot": "Rings", "name": "Flat damage resistance rings", "req": "Drop", "status": "Fill caps",
   "minStats": "Flat phys/lightning, life, resistances (40% total floor), mana leech one ring",
   "why": "Caps + mana sustain + flat damage in two slots",
   "downside": "Kalandra's Touch mirror is chase-only, buy last", **icon("Death Rush")},
  {"order": 9, "slot": "Coins / Jewels", "name": "Prospero's Coins x2 + crit jewels", "req": "Unique boss drops", "status": "Endgame",
   "minStats": "Coin effects matching build (lightning/Shade/Darkness), crit damage jewels",
   "why": "Ascendancy-locked power no rare slot gives",
   "downside": "Coin value build-specific; check tooltip before buying", **icon("Seske's Spoon")},
 ],
}
for r in D["endgameGearGuide"]["rows"]:
    r["price"] = "Check live trade — quotes conflict by guide/date (see note)"
D["endgameGearGuide"]["buyOrder"] = [
 "Dagger pair (weaker first, every 5-10 levels)", "25%+ MS boots",
 "Coward's Legacy + curse reduction setup", "Body/helmet evasion-ES + resistances",
 "+2 then +3 melee amulet, +melee gloves", "Prospero's Coins, chase uniques last"]
D["endgameGearGuide"]["skip"] = [
 "Coward's Legacy before curse reduction is ready — Despair will melt chaos res",
 "Elemental supports on physical Blade of Night (Brutality cuts elemental)",
 "Wind Dancer as Spirit defence — Gale Force pulls Impales off boss",
 "CI keystone on this tree — CI is the separate TopzKung_ snapshot build",
 "Mageblood/Kalandra before daggers/boots/caps are done"]
D["gearProgression"]["warnings"] = [
 "One dagger lagging 10+ levels = clunky clear; upgrade weaker first",
 "No-MS boots are never an upgrade, whatever the other stats",
 "Coward's Legacy without curse reduction ready is a downgrade",
 "Sorrowshroud needs NO helmet equipped — do not buy both plans"]
D["treeAllocation"] = TREE

# ---- insert / replace build, cross-link CI snapshot, sources, meta
k["builds"] = [b for b in k["builds"] if b["id"] != BUILD["id"]] + [BUILD]
for b in k["builds"]:
    if b["id"] == "ci-dagger-assassin-topzkung":
        note = " Leveling route to this snapshot: Shadow Solo Leveling Assassin build page."
        if "Shadow Solo Leveling" not in b["summary"]:
            b["summary"] = b["summary"].rstrip() + note
have = {s["url"] for s in k["sources"]}
for s, use in [
    (SOURCES[0], "Shadow Assassin leveling/endgame, dagger bases, ascendancy"),
    (SOURCES[1], "AsmodeusClips/SiahZ route, Coward's Legacy, rotation"),
    (SOURCES[2], "Blade of Night 1.0.1 links, gear targets, dated prices"),
    (SOURCES[3], "ZiggyD Maxroll summary, gem stages vs 1.0.1"),
    (SOURCES[5], "Coward's Legacy req 40, Low Life/Despair text"),
]:
    if s["url"] not in have:
        k["sources"].append({"name": s["creator"].split(" (")[0] + " — " + s["title"],
                             "type": "guide", "url": s["url"], "use": use})
k["meta"]["detailResearch"] = (
    "27 builds with detailed guides (19 sourced, 6 partial, 2 original-derived), "
    "per-class gear guides for all 10 classes (slot stat priorities + real base icons), "
    "plus detailed beginner, crafting, boss, farming, mechanics, item and skill guides. "
    "Gaps are shown per section. Shadow Solo Leveling Assassin #27 added 2026-12-26 "
    "(leveling guide; CI TopzKung_ snapshot kept separate).")
k["meta"]["researchedAt"] = "2026-12-26"
P.write_text(json.dumps(k, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print("builds", len(k["builds"]), "sources", len(k["sources"]),
      "gemIcons", len(k["gemIcons"]))
