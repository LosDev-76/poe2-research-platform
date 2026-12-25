#!/usr/bin/env python3
"""Add Oro Fire Eviscerate build #26 (idempotent; physical Eviscerate #21 kept).

Researched 2026-12-25, patch 1.0.1. Primary: Mobalytics Eviscerate Master
at Arms guide (updated Dec 19 2026; follows 40 highest-level poe.ninja
Master at Arms running Eviscerate + Infernal Step, lvl 96-97), poe2db.tw
Oro's Sacrifice page (checked 2026-12-25), poe.ninja character links,
ExileData Chernobog's Pillar, poe.ninja Pragmatism page. Prices conflict
(1.4 Divine Dec 19 vs 0.07 Divine/8 Chaos Dec 22 snapshots) — page shows
both dated, no current price claim. Tree is DERIVED (auto-pathed targets
on GGG tree 1.0.0), 123/123, labelled derived. Icons: PoE2 Wiki files
resolved via MediaWiki API 2026-12-25; 4 rare bases have no wiki icon yet
and use labelled representative-base art.
Gameplay steps tab added 2026-12-25 (Jack approved, Soul Bank shape;
Mobalytics How it Plays re-read same day).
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
 'Infernal Step': (W+'1/1c/Infernal_Step_skill_icon.png', 'Infernal Step skill icon.png'),
 'Sandblast': (W+'4/46/Sandblast_inventory_icon.png', 'Sandblast inventory icon.png'),
 'Ancestral Cry': (W+'3/38/Ancestral_Cry_inventory_icon.png', 'Ancestral Cry inventory icon.png'),
 'Rageforged II': (W+'d/d8/Rageforged_I_inventory_icon.png', 'Rageforged I inventory icon.png'),
 'Rageforged': (W+'d/d8/Rageforged_I_inventory_icon.png', 'Rageforged I inventory icon.png'),
 'Rending Dash': (W+'4/4f/Rending_Dash_inventory_icon.png', 'Rending Dash inventory icon.png'),
 "Chernobog's Pillar": (W+'d/d4/Chernobog%27s_Pillar_inventory_icon.png', "Chernobog's Pillar inventory icon.png"),
 'Molten Tenet': (W+'2/21/Molten_Tenet_inventory_icon.png', 'Molten Tenet inventory icon.png'),
 'Pragmatism': (W+'a/a6/Pragmatism_inventory_icon.png', 'Pragmatism inventory icon.png'),
 'Ruby Ring': (W+'9/9b/Ruby_Ring_inventory_icon.png', 'Ruby Ring inventory icon.png'),
 'Prismatic Ring': (W+'4/44/Prismatic_Ring_inventory_icon.png', 'Prismatic Ring inventory icon.png'),
 'Plate Belt': (W+'6/69/Plate_Belt_inventory_icon.png', 'Plate Belt inventory icon.png'),
 'Jarngreipr': (W+'7/71/Jarngreipr_inventory_icon.png', 'Jarngreipr inventory icon.png'),
 'Eroding Sands': (W+'3/32/Eroding_Sands_inventory_icon.png', 'Eroding Sands inventory icon.png'),
 'Echoing Cry': (W+'3/3b/Echoing_Cry_inventory_icon.png', 'Echoing Cry inventory icon.png'),
 'Ancestral Advantage': (W+'1/1a/Ancestral_Advantage_inventory_icon.png', 'Ancestral Advantage inventory icon.png'),
 'Cadence': (W+'b/b4/Cadence_inventory_icon.png', 'Cadence inventory icon.png'),
 'Jade Amulet': (W+'a/a1/Jade_Amulet_inventory_icon.png', 'Jade Amulet inventory icon.png (representative base)'),
 # No wiki icon yet for these rare bases (checked 2026-12-25): labelled
 # representative-base art, same convention as other builds.
 'Warlord Cuirass': (W+'9/94/Ancestral_Mail_inventory_icon.png', 'Ancestral Mail inventory icon.png (representative base; Warlord Cuirass icon not on wiki yet)'),
 'Imperial Greathelm': (W+'0/0f/Closed_Helm_inventory_icon.png', 'Closed Helm inventory icon.png (representative base; Imperial Greathelm icon not on wiki yet)'),
 'Commander Gauntlets': (W+'4/43/Moulded_Mitts_inventory_icon.png', 'Moulded Mitts inventory icon.png (representative base; Commander Gauntlets icon not on wiki yet)'),
 'Bulwark Greaves': (W+'0/0c/Bronze_Greaves_inventory_icon.png', 'Bronze Greaves inventory icon.png (representative base; Bulwark Greaves icon not on wiki yet)'),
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
    root = next(i for i, n in enumerate(N) if n[3] == 4 and 3 in n[7])  # Duelist
    def allowed(j):
        return N[j][6] < 0 and N[j][3] not in (4, 5, 6, 8)
    def path(alloc, target):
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
    # (node id, role, why, note) — ids pinned: two Devastation notables exist,
    # 48006 is the attack-area one, not the fissure one.
    core = [
        (25513, "Overwhelm: 25% increased Damage with Two Handed Weapons"),
        (41512, "Heavy Weaponry: melee damage +15 Strength (Oro/Giant's Blood attributes)"),
        (49550, "Prolonged Fury: Rage loss 25% slower (Rageforged II fuel)"),
        (37276, "Battle Trance: +8 Maximum Rage"),
        (24753, "Combat Prowess: 12% Skill Speed after consuming a Frenzy Charge"),
        (48006, "Devastation: attack area damage + area (Eviscerate/Infernal Step strikes)"),
        (52392, "Singular Purpose: 40% increased Damage with Two Handed Weapons"),
        (59263, "Ripping Blade: sword attack speed per recent kill"),
        (18157, "Tempered Defences: armour + 15% of Armour also applies to Elemental Damage"),
        (372, "Heatproof: 30% of Armour also applies to Fire Damage (self-burn layer)"),
        (17029, "Blade Catcher: armour vs critical hits +15 Strength"),
        (16981, "For Justice: Boosted Skills Intimidate (Ancestral Call / warcry boosts)"),
    ]
    extra = [
        (32349, "optional", "Giant's Blood: wield two-handed Oro in one hand + Chernobog's Pillar",
         "Endgame only: tripled martial-weapon requirements (~130 Str / 92 Dex for Oro per guide with Vaal Artefacts). Do not allocate before attributes + shield are ready."),
        (22967, "extra", "Vigilance: block chance + life on block (Chernobog's Pillar)",
         "Block layer only pays off after Chernobog's Pillar is equipped."),
        (62034, "extra", "Prism Guard: 30% of Armour also applies to Elemental Damage",
         "Second armour-vs-elemental layer for self-burn + map elemental hits."),
        (37244, "extra", "Shield Expertise: block chance + block recovery",
         "Block layer only pays off after Chernobog's Pillar is equipped."),
        (29530, "extra", "Solaris' Wrath: skills that consumed a Frenzy Charge gain 15% of damage as extra fire",
         "Fire payoff for Eviscerate charge consumption; path cost makes it an extra, not core."),
    ]
    alloc, order, taken = set(), [], []
    for targets, role in ((core, "core"), (extra, None)):
        remaining = list(targets)
        while remaining:
            best = None
            for t in remaining:
                cand = by_id[t[0]]
                p = [] if cand in alloc else path(alloc, cand)
                if p is None:
                    continue
                if best is None or len(p) < best[0]:
                    best = (len(p), t, cand, p)
            assert best, f"unreachable target in {remaining}"
            _, t, cand, p = best
            remaining.remove(t)
            for x in p:
                if x not in alloc:
                    alloc.add(x); order.append(x)
            if role == "core":
                taken.append({"name": N[cand][4], "id": N[cand][0], "role": "core", "why": t[1]})
            else:
                taken.append({"name": N[cand][4], "id": N[cand][0], "role": t[1],
                              "why": t[2], "note": t[3]})
        if role == "core":
            core_ids = [N[i][0] for i in order]
    def score(j):
        n = N[j]; s = (n[4] + " " + n[5]).lower(); sc = 0
        for kw, w in [("maximum life", 8), ("armour", 5), ("fire damage", 7),
                      ("elemental damage", 6), ("attack damage", 5), ("sword", 5),
                      ("two handed", 5), ("rage", 4), ("frenzy", 6), ("block", 4),
                      ("resistance", 4), ("strength", 3), ("dexterity", 3),
                      ("attack speed", 4), ("melee damage", 5), ("ignite", 5),
                      ("flammability", 5), ("life leech", 5), ("movement speed", 2)]:
            if kw in s:
                sc += w
        for bad in ["projectile", "spell damage", "minion", "bow", "crossbow",
                    "dagger", "cold damage", "lightning damage", "energy shield",
                    "totem", "companion", "shapeshift", "physical damage"]:
            if bad in s:
                sc -= 8
        if n[3] == 3:
            sc += 9   # jewel socket
        if n[3] == 7:
            sc += 4   # attribute node (Str/Dex choice in planner)
        if n[3] == 1:
            sc += 2
        if n[3] == 2:
            sc -= 20  # never fill into another keystone
        return sc
    while len(alloc) < 123:
        cand = {nb for a in alloc | {root} for nb in adj[a]
                if nb not in alloc and allowed(nb)}
        assert cand, "tree fill stuck"
        best = max(cand, key=lambda j: (score(j), -j))
        alloc.add(best); order.append(best)
    ids = [N[i][0] for i in order]
    assert len(ids) == 123 and ids[:len(core_ids)] == core_ids
    # Ascendancy: same 8 nodes as physical Eviscerate; choices (Sand of the
    # Dunes / Abundance / Vaal Artefacts) are picks on those nodes, not
    # separate tree nodes.
    asc_ids = [45394, 30726, 1276, 57008, 42459, 50042, 27144, 34566]
    return {
        "class": "Duelist", "ascendancy": "Duelist1", "ascendancyName": "Master at Arms",
        "nodeIds": ids, "coreNodeIds": core_ids, "corePoints": len(core_ids),
        "ascendancyNodeIds": asc_ids, "targets": taken,
        "ascendancyTargets": [
            {"name": "Formative Years", "id": 30726,
             "why": "1st: Formative Years -> Blood of the Arena while leveling, respec to Sand of the Dunes at level 54 Oro swap (Heavy Stun triggers Sand Disks; 30/40 top characters)"},
            {"name": "Defensive Styles", "id": 57008,
             "why": "2nd: Defensive Styles -> Abundance (life leech overflows maximum life, 80% less leech at full life; 34/40 top characters)"},
            {"name": "Manifold Master", "id": 50042,
             "why": "3rd: Manifold Master (third weapon set, free Weapon Mastery per set — Ruin on Oro set: strikes splash, kills generate Glory, warcries empower an additional attack; 33/40)"},
            {"name": "Traditions of Combat", "id": 34566,
             "why": "4th: Traditions of Combat -> Vaal Artefacts (30% reduced martial-weapon requirements; life leech also recovers from fire damage; 39/40 top characters)"},
        ],
        "basis": "derived-from-priorities", "confidence": "medium",
        "source": ("Derived tree: fire/two-handed/armour target notables auto-pathed from Duelist "
                   "start on GGG tree 1.0.0, core 81 -> full 123/123. Not the Mobalytics/poe.ninja "
                   "author's exact tree (exact node list not extracted). Weapon-set passive points "
                   "(24 quest + 6 Manifold Master) are not allocated in planner v1 — labelled gap."),
        "points": 123, "ascendancyPoints": 8,
        "stages": {"core": core_ids, "leveling": ids[:40],
                   "earlyMaps": core_ids, "endgame": ids},
        "gaps": ["Derived tree, not author-exact; respec fill points toward life/attributes as gear changes",
                 "Weapon-set passive points (24 quest + 6 Manifold) not allocated in planner v1",
                 "Giant's Blood + block extras only after Chernobog's Pillar and ~130 Str / 92 Dex are ready"],
        "attributeNote": "Strength + Dexterity both (Eviscerate needs equal Str/Dex; Oro endgame ~130 Str / 92 Dex per guide). Intelligence only for support/gear requirements.",
    }

def gl(skill, supports, notes):
    return {'skill': skill, 'supports': supports, 'notes': notes, **icon(skill)}
gem_links = [
 gl('Eviscerate', ['Elemental Armament II', 'Fire Attunement', 'Close Combat II',
                   'Heightened Charges', 'Rageforged II'],
    'MAIN SKILL, weapon set 1. Level 41 unlock (gem level 11 needs 41 Str / 41 Dex; level 20 needs level 90, 86/86). '
    'Consumes Frenzy Charges, 3 strikes per charge (20% quality: +1 strike per charge). On Oro the weapon damage is '
    'fire, so NO Brutality / Heft (physical supports, wasted here). Support order derived from poe.ninja top-player '
    'links; tier-5 supports (Close Combat II, Rageforged II) need level-5 uncut support gems (area level 55+).'),
 gl('Infernal Step', ['Elemental Armament II', 'Fire Attunement', 'Ancestral Call II',
                      'Close Combat II', 'Rageforged II'],
    'Granted by Oro\'s Sacrifice (level 54, 62 Str / 44 Dex; granted level varies by copy, 13-20 seen). Teleport-strike: '
    'each use +1 Sacrificial Flame (max 3, 12s), 5/8/11 strikes, 15% more damage per Flame, and 400 fire damage to YOU '
    'per Flame (1,200/press at 3 Flames before resistance). Ancestral Call II cannot support skills with a usage '
    'condition — Infernal Step has none, verified in poe.ninja links.'),
 gl('Herald of Ash', ['Magnified Area II', 'Fire Mastery', 'Elemental Armament II'],
    '30 Spirit, requires any martial weapon — Oro qualifies. Overkill explosions ignite nearby enemies; this is the '
    'pack-spread layer. Extra sockets (poe.ninja variants): Fire Attunement, then Close Combat II. Do NOT add '
    'Elemental Focus here or on the strikes: it blocks ignite, which Herald spread, Ancestral Cry Glory and Oro '
    'always-ignite-full-life all need (reasoned choice, labelled).'),
 gl('Ancestral Cry', ['Prolonged Duration II', 'Magnified Area II', 'Heightened Charges'],
    'Boss layer, level 52+ (92 Str at first cut, 157 Str at gem level 20 — do not over-level past your Strength). '
    '100 Glory from igniting; Strikes Ancestrally Boosted + Volcanic Eruptions. Support set is a derived pick from '
    'poe.ninja variants, not one published link — labelled.'),
 gl('Infernal Cry', ['Raging Cry', 'Echoing Cry', 'Tireless'],
    'Boss layer. Empowered attacks gain 49% of damage as extra fire (guide figure at high gem level). Press AFTER '
    'Sandblast, BEFORE the empowered Infernal Step/Eviscerate. Support set from poe.ninja variants — labelled derived.'),
 gl('Sandblast', ['Eroding Sands', 'Magnified Area II', 'Prolonged Duration II'],
    'Level 52+ (51 Str / 51 Dex at first cut). Glory from hitting; Sand Disk centred on you. It is a Strike, so press '
    'it before the cries, never between a cry and the attack it should empower.'),
 gl('Echoing Strikes', ['Heightened Charges', 'Tireless'],
    'Boss burst, 9s cooldown. Consumes Frenzy Charges to add afterimages to your next Strike, then Eviscerate once Oro '
    'grants another charge (1/second at 3 Flames). Support set derived — check tooltip compatibility before cutting.'),
 gl('Engage', ['Charge Profusion II', 'Rapid Attacks II', 'Ancestral Advantage',
              'Ancestral Call II', 'Rage III'],
    'LEVELING ONLY (levels 10-53): Greentusk set generates Frenzy Charges for Eviscerate. Retired at 54 — Oro grants '
    '1 Frenzy Charge/second at max Flames, so the weapon-swap charge engine is no longer needed.'),
 gl('Charged Slash', ['Elemental Armament II', 'Lightning Attunement', 'Rageforged II',
                      'Close Combat II', 'Efficiency II'],
    'LEVELING main before 41, with Bloodied Blade Ready Stance. Tier-5 supports are late-campaign upgrades, not '
    'level-1 cuts — use lower tiers (Elemental Armament I, Close Combat I) until level-5 uncut gems drop.'),
 gl('Bloodied Blade', ['Rapid Attacks II', 'Rage III', 'Cadence', 'Efficiency II', 'Close Combat II'],
    'LEVELING stance skill before 41: hold to enter Ready Stance, then Charged Slash. Dropped at the 41 Eviscerate swap.'),
 gl('War Banner', ['Prolonged Duration II', 'Magnified Area II'],
    '30 Spirit leveling buff (guide level-30 tab). Only these two supports: other accepted supports reserve more '
    'Spirit. Endgame it is optional next to Herald of Ash (30+30=60 of 100 campaign Spirit) — not mandatory.'),
]

def gear(slot, priorities, budget, endgame, icon_name):
    return {'slot': slot, 'priorities': priorities, 'budgetOption': budget,
            'endgameOption': endgame, **icon(icon_name)}
gear_by_slot = [
 gear('Weapon — Oro\'s Sacrifice', 'Req 54, 62 Str / 44 Dex; added fire roll > Infernal Step level > attack speed',
      'Leveling: Agnar (guide) or rare two-handed sword until 54. At 54 buy Oro: highest Infernal Step level you can equip, good added-fire roll (234-268 to 332-410), 14-22% attack speed secondary',
      'Best-roll Oro (high added fire + high Infernal Step level + attack speed); Bejewelled socket for a magic/rare jewel. Downside: no physical damage, self-burn is part of the weapon', "Oro's Sacrifice"),
 gear('Offhand — Chernobog\'s Pillar (endgame)', 'Req 61, 86 Str; block 26%, fire/chaos resistance, damage-as-fire per block',
      'Nothing (two-handed Oro) until Giant\'s Blood + attributes ready — do not buy the shield first',
      'Chernobog\'s Pillar with Giant\'s Blood: 100-150% increased Armour, +30-40% fire res, +23-29% chaos res, 1% of damage as fire per 1% block chance. Downside: no life roll, -3% movement speed, attribute pressure', "Chernobog's Pillar"),
 gear('Helmet — Imperial Greathelm', 'Life, resistances, armour, armour-applies-to-elemental',
      'Rare armour helmet: life, two resistances, armour (wear 10-20 levels)',
      'Imperial Greathelm base (req 80, 115 Str): life, resistances, armour-applies-to-elemental. Minimums are derived shopping floors', 'Imperial Greathelm'),
 gear('Body armour — Warlord Cuirass / Pragmatism', 'Armour, life, resistances, armour-applies-to-elemental; Pragmatism charm empowerment',
      'Rare armour/evasion body: life, resistances, armour-applies-to-elemental if available',
      'Warlord Cuirass (req 80, 121 Str, 496 base Armour, implicit 15-25% of Armour also applies to Elemental Damage) OR Pragmatism (req 65, 67/67: armour/evasion, all-elemental + chaos res, +1-3 charm slots, charms cannot be used — Ruby Charm becomes +20% fire res + 5% less fire taken). Pragmatism is a luxury, check price first', 'Warlord Cuirass'),
 gear('Gloves — Commander Gauntlets', '+Level of all Melee Skills > life > resistances > attributes',
      '+1 melee skills rare (item level 5+; Jarngreipr stopgap for life/attack speed only)',
      'Commander Gauntlets (48 Str / 48 Dex) with +2 melee skills (item level 41+), life, resistances. Each melee level ~7.5% more damage per guide', 'Commander Gauntlets'),
 gear('Boots — Bulwark Greaves', 'Movement speed 25-30% > life > resistances > armour',
      '25% movement speed, life, resistance gap — one good pair wears 10-20 levels',
      'Bulwark Greaves base (86 Str): 30% movement speed (35% is top tier, item level 82), life, resistances. Exact base req level unverified — check listing', 'Bulwark Greaves'),
 gear('Amulet — Jade Amulet', '+Level of all Melee Skills > life > resistances/attributes',
      '+1/+2 melee skills rare, life, resistances',
      'Jade Amulet +2 melee skills min (+3 suffix needs item level 75), life, resistances/attributes for Giant\'s Blood', 'Jade Amulet'),
 gear('Ring 1 — Ruby Ring', 'Fire resistance to 80% cap > life > attributes > mana regeneration',
      'Rare Ruby Ring fixing fire cap first, then life/attributes (derived floor: 30%+ total resistances, life)',
      'Optimised rare: fire/chaos resistance, life, Str/Dex for Giant\'s Blood, mana regeneration. Exact implicit value: check listing', 'Ruby Ring'),
 gear('Ring 2 — Prismatic Ring', 'Cold/lightning/chaos resistance > life > attributes > added fire',
      'Rare Prismatic Ring fixing cold/lightning caps, life (derived floor: 30%+ total resistances, life)',
      'Optimised rare: resistances incl. chaos, life, attributes, added fire only after defences capped', 'Prismatic Ring'),
 gear('Belt — Plate Belt / Molten Tenet', 'Life, armour, resistances, charm slots; armour-applies-to-fire',
      'Rare Plate Belt (base level 25): life, armour, resistances, charm slots',
      'Molten Tenet unique Plate Belt (req 24): armour-applies-to-fire + fire resistance is the value; physical-as-extra-fire part is wasted on Oro. Roll ranges unverified — check the exact copy. Mageblood is luxury only, never required', 'Molten Tenet'),
 gear('Jewels', 'Life, fire/elemental attack damage, ignite, block, resistances, attributes',
      'Cheap life + fire-damage jewel (also fills Oro Bejewelled socket: magic/rare only)',
      'Life + fire damage + block/resistance jewels; exact mods derived priorities, compare per price', 'Sapphire'),
]

def row(order, slot, name, req, status, min_stats, why, downside, price, icon_name):
    return {'order': order, 'slot': slot, 'name': name, 'req': req, 'status': status,
            'minStats': min_stats, 'why': why, 'downside': downside, 'price': price,
            **icon(icon_name)}
endgame_gear = {
 'title': 'Oro fire Eviscerate gear — buy order (one recommended per slot)',
 'note': ('Researched 2026-12-25: Mobalytics guide updated Dec 19 2026 (40 top poe.ninja characters lvl 96-97), '
          'poe2db.tw Oro page, ExileData Chernobog, poe.ninja Pragmatism. Minimums are derived shopping floors '
          '(wear 10-20 levels), not guide-published rolls. Oro price snapshots CONFLICT: ~1.4 Divine (Mobalytics, '
          'Dec 19) vs ~8 Chaos / 0.07 Divine (secondary source, Dec 22) — no current price claim; check live trade '
          'or ask Muse to check before buying. Jack\'s Duelist was level 50 on 2026-12-21; current level/gear unconfirmed.'),
 'current': ('Jack checkpoint: level 50 Cyclone Master at Arms (2026-12-21 record, unconfirmed now) -> prepare '
             '62 Str / 44 Dex + 80% fire resistance -> Oro swap at 54 -> maps -> Giant\'s Blood + Chernobog endgame. '
             'GPU WARNING (analysis): this build is NOT GPU-light and not relax like Soul Bank Lich — Infernal Step '
             '11-strike teleports + Eviscerate chains + Herald explosions + Sand Disks on a GTX 1660 SUPER. Guide '
             'reports client crashes in very long Eviscerate chains; dodge-roll ends chains early.'),
 'targets': ['80% fire resistance BEFORE spamming Infernal Step (1,200 self-damage/press at 3 Flames = ~240 at 80% cap, ~300 at 75%)',
             'Cold/lightning capped for stage, chaos resistance rising; life + armour on every rare slot',
             '+Melee levels gloves + amulet (each level ~7.5% more damage per guide)',
             'Spirit: Herald of Ash 30 core; War Banner +30 optional (60/100 campaign Spirit)',
             'Endgame attributes ~130 Str / 92 Dex for Giant\'s Blood Oro (guide figure, check tooltip)'],
 'rows': [
  row(1, 'Weapon (buy at 54)', "Oro's Sacrifice (Twilight Longsword)", '54 · 62 Str / 44 Dex', 'CORE — build engine',
      'Highest Infernal Step level you can equip (copies 13-20 seen), added fire toward 268/410 top, attack speed 14-22%',
      'Grants Infernal Step, always ignites full-life targets, 12% of damage as extra fire per Flame (36% at 3), 1 Frenzy Charge/second at max Flames — replaces Engage/Greentusk engine',
      'No physical damage (Brutality/Heft/physical leech wasted); 400 fire self-damage per Flame held',
      'CONFLICTING snapshots: 1.4 Divine (Dec 19) vs 0.07 Divine (Dec 22) — check live trade before buying', "Oro's Sacrifice"),
  row(2, 'Rings + belt + helmet (fire cap)', 'Rare Ruby Ring / Prismatic Ring / Plate Belt / armour helmet', 'Check listing', 'BUY — survival gate',
      'Together: fire resistance to 80% cap, cold/lightning capped, life on each piece (derived floors, fix gaps across the set — not max res on every slot)',
      'Self-burn math: 1,200/press at 3 Flames; ~240 at 80% fire res vs ~300 at 75%; pressing every 2s ≈ 120 life/s before armour/leech at 80%',
      'Resistance rares with life+attributes together cost more; buy gap-fixers first',
      'Cheap gap-fixers first; skip perfect-roll premium', 'Ruby Ring'),
  row(3, 'Gloves', 'Commander Gauntlets rare (+2 melee skills)', '48 Str / 48 Dex · +2 needs item level 41+', 'BUY — damage',
      '+2 to Level of all Melee Skills, life, resistances',
      'Melee levels scale Eviscerate + Infernal Step together (~7.5% more damage per level per guide)',
      'Jarngreipr stopgap has no +melee levels — replace it, do not keep it',
      'Pay for +2 + life/res together; +1 copy only as short stopgap', 'Commander Gauntlets'),
  row(4, 'Amulet', 'Jade Amulet rare (+melee skills)', 'Check listing · +3 needs item level 75', 'BUY — damage',
      '+2 melee skills min, life, resistances or Str/Dex',
      'Second melee-level slot; attributes help Giant\'s Blood later',
      '+3 copies are luxury; resistances may force a +2 with better res',
      '+2 good-res copy beats +3 no-res copy', 'Jade Amulet'),
  row(5, 'Boots', 'Bulwark Greaves rare (movement speed)', '86 Str · req level check listing', 'BUY — map speed',
      'Movement speed 25-30%, life, resistances',
      'Map speed + dodging out of self-burn danger; one pair wears 10-20 levels',
      '30% + life + res together is the expensive combo; 35% MS needs item level 82',
      '25% good-res copy beats 30% no-res copy', 'Bulwark Greaves'),
  row(6, 'Body armour', 'Warlord Cuirass rare (or Pragmatism luxury)', '80 · 121 Str (Pragmatism 65 · 67/67)', 'BUY — armour layer',
      'Warlord: life, resistances, armour-applies-to-elemental implicit 15-25%. Pragmatism: high armour/evasion roll, +3 charm slots preferred',
      'Armour-applies-to-elemental/fire cuts self-burn + elemental hits; Pragmatism Ruby Charm = +20% fire res + 5% less fire taken',
      'Pragmatism: charms cannot be used normally, no life roll, expensive unique — luxury, not core. Its mana effect in some guides is a socketed rune (Greatwolf\'s Rune of Willpower), not the armour itself',
      'Warlord rare first; Pragmatism only after core capped, check price', 'Warlord Cuirass'),
  row(7, 'Offhand (endgame)', "Chernobog's Pillar (Blacksteel Tower Shield)", '61 · 86 Str', 'ENDGAME — with Giant\'s Blood',
      'High armour roll (100-150% increased), fire res toward 40%, chaos res toward 29%, block 26%',
      'All 40 top guide characters: Giant\'s Blood Oro + Chernobog; 1% of damage as fire per 1% block chance scales offence+defence',
      'Needs Giant\'s Blood (~130 Str / 92 Dex for Oro per guide) + block investment; no life roll; -3% movement speed. Do NOT buy before attributes ready',
      'Check live price; buy only when attribute plan is solved', "Chernobog's Pillar"),
  row(8, 'Belt (endgame option)', 'Molten Tenet (Plate Belt)', '24', 'OPTIONAL — armour vs fire',
      'Armour-applies-to-fire roll + fire resistance on the exact copy (ranges unverified)',
      'Cheaper belt than Mageblood per guide; armour layer against self-burn',
      'Physical-as-extra-fire part wasted on Oro (no physical weapon damage); verify exact copy stats',
      'Only if roll/price beats a good rare Plate Belt', 'Molten Tenet'),
  row(9, 'Jewels', 'Rare jewels (life / fire / block)', 'Check listing', 'BUY LAST — fill',
      'Life, fire/elemental attack damage, block, resistances, attributes',
      'Fills tree sockets + Oro Bejewelled socket (magic/rare jewel only, no unique jewels)',
      'Jewel value hard to judge — compare life+damage per price',
      'Cheap fillers first; lineage supports (e.g. Rakiata\'s Flow) are drop/trade luxury, plain version works without', 'Sapphire'),
 ],
 'buyOrder': ['1. Oro\'s Sacrifice at 54 (check live price first — snapshots conflict)',
              '2. Fire-cap gear set: rings/belt/helmet to 80% fire res + life',
              '3. Gloves +2 melee skills', '4. Amulet +2 melee skills',
              '5. Boots 25-30% movement speed', '6. Body armour (Warlord Cuirass rare)',
              '7. Chernobog\'s Pillar + Giant\'s Blood when ~130 Str / 92 Dex ready',
              '8. Molten Tenet / Pragmatism / jewels / lineage luxury last'],
 'skip': ['Brutality / Heft on Oro links — physical supports, Oro has no physical weapon damage',
          'Elemental Focus — blocks ignite (Herald spread + Ancestral Cry Glory + Oro always-ignite need it)',
          'Chernobog\'s Pillar before Giant\'s Blood attributes are solved',
          'Painter\'s Servant during Agnar leveling (splits cold damage, cuts leech/penetration per guide)',
          'Mageblood / lineage-gem premium before resistances, life and attributes are capped',
          'Physical mana leech on Oro — fire damage does not leech mana from physical-only mods (derived)'],
}

def prog_row(slot, name, req, min_stats, icon_name):
    return {'slot': slot, 'name': name, 'req': req, 'minStats': min_stats, **icon(icon_name)}
gear_progression = {
 'basis': 'derived stages + verified reqs (labelled)',
 'note': ('Stages for Jack: level 50 checkpoint (2026-12-21 record) -> 54 Oro swap -> maps -> endgame, plus '
          'beginner route. Minimums are derived shopping floors (wear 10-20 levels). Prices volatile/conflicting '
          'for Oro — check live trade before buying.'),
 'stages': [
  {'stage': 'Stage 1 · Beginner leveling', 'levels': 'Level 1-40',
   'note': 'Bloodied Blade + Charged Slash; two Greentusks from level 10 for Engage charges; spend almost nothing.',
   'rows': [prog_row('Weapon set 1', 'Rare two-handed sword / Agnar (guide)', 'Agnar req check copy', 'Highest damage sword you can equip; Agnar cold damage + leech per guide (base req level conflict: guide 9 vs a copy at 50 — check tooltip)', 'Agnar'),
            prog_row('Weapon set 2', 'Greentusk x2', '10 · 11 Str / 15 Dex', 'Cheapest copies, rolls barely matter; Engage charge engine', 'Greentusk'),
            prog_row('Boots', 'Rare movement-speed boots', 'Drop', 'Movement speed 15-25%+, life, resistances', 'Bulwark Greaves'),
            prog_row('Gloves / Amulet', '+1 melee skills rares', 'Item level 5+', '+1 Level of all Melee Skills, life, resistances (Jarngreipr stopgap gloves)', 'Commander Gauntlets')]},
  {'stage': 'Stage 2 · Eviscerate online', 'levels': 'Level 41-53',
   'note': 'Engage (Greentusk set) for charges, Eviscerate (Agnar set) to spend. Sandblast + Ancestral Cry from 52. Prepare Oro money + fire-cap gear.',
   'rows': [prog_row('Weapon set 1', 'Agnar / rare two-handed sword', 'Check copy', 'Damage + attack speed; mana regen / mana-on-kill on rings/amulet (Agnar damage is mostly cold, physical mana leech does little)', 'Agnar'),
            prog_row('Rings', 'Ruby Ring + Prismatic Ring rares', 'Check listing', 'Build toward 80% fire res, life, mana regeneration', 'Ruby Ring'),
            prog_row('Gloves / Amulet', '+2 melee skills rares', 'Item level 41+', '+2 melee skills, life, resistances', 'Jade Amulet')]},
  {'stage': 'Stage 3 · Jack checkpoint + Oro swap', 'levels': 'Level 50-54',
   'note': 'Jack was level 50 on 2026-12-21 (current level/gear unconfirmed). At 54: Oro on, respec Blood of the Arena -> Sand of the Dunes, swap supports to fire, test self-burn in a safe area first.',
   'rows': [prog_row('Weapon', "Oro's Sacrifice", '54 · 62 Str / 44 Dex', 'Highest usable Infernal Step level, good added-fire roll; check live price (snapshots conflict)', "Oro's Sacrifice"),
            prog_row('Helmet / Belt', 'Armour rares (fire cap set)', 'Check listing', 'Fire res to 80% cap across set, life, armour', 'Imperial Greathelm'),
            prog_row('Boots', 'Bulwark Greaves rare', '86 Str', '25-30% movement speed, life, resistances', 'Bulwark Greaves')]},
  {'stage': 'Stage 4 · Early maps', 'levels': 'Level 55-75',
   'note': 'Herald of Ash on (30 Spirit). Cap elemental resistances after maps penalty, fire at 80% cap, chaos rising. GPU test: dense pack FPS/temp, dodge-roll to cut long chains.',
   'rows': [prog_row('Body armour', 'Armour rare -> Warlord Cuirass', '80 · 121 Str endgame', 'Life, resistances, armour-applies-to-elemental', 'Warlord Cuirass'),
            prog_row('Amulet / Gloves', '+2 melee skills rares', 'Check listing', '+2 melee, life, resistances/attributes', 'Commander Gauntlets'),
            prog_row('Jewels', 'Life/fire jewels', 'Check listing', 'Life, fire damage, resistances', 'Sapphire')]},
  {'stage': 'Stage 5 · Endgame', 'levels': 'Level 75+',
   'note': 'Giant\'s Blood + Chernobog only when ~130 Str / 92 Dex (guide figure) + block investment ready. Vaal Artefacts fire leech online.',
   'rows': [prog_row('Offhand', "Chernobog's Pillar", '61 · 86 Str', 'High armour/fire/chaos rolls, block 26%', "Chernobog's Pillar"),
            prog_row('Belt', 'Molten Tenet or rare Plate Belt', '24', 'Armour-applies-to-fire + fire res (check exact copy)', 'Molten Tenet'),
            prog_row('Body armour', 'Pragmatism (luxury option)', '65 · 67 Str / 67 Dex', '+3 charm slots preferred; Ruby Charm empowerment vs self-burn', 'Pragmatism')]},
 ],
 'warnings': ['80% fire resistance before spamming Infernal Step — self-burn is 1,200/press at 3 Flames before resistance',
              'No Brutality/Heft/Elemental Focus on Oro links (physical-only / blocks ignite)',
              'Oro price snapshots conflict (1.4 Divine Dec 19 vs 0.07 Divine Dec 22) — check live trade, no current price claim',
              'NOT GPU-light: long Eviscerate chains can crash the client per guide — dodge-roll to end chains, cap FPS, Dynamic Culling on (test plan, unmeasured on Jack\'s GTX 1660 SUPER)'],
}

def step(stage, levels, goal, gear_l, gems, tree_l, asc, campaign, rotation, extras, buy):
    return {'stage': stage, 'levels': levels, 'goal': goal, 'gear': gear_l, 'gems': gems,
            'tree': tree_l, 'ascendancy': asc, 'campaign': campaign, 'rotation': rotation,
            'extras': extras, 'buyOrder': buy}
step_guide = [
 step('Stage 1 · Levels 1-21 · Act 1-2 start', '1-21',
      'Bloodied Blade stance + Charged Slash carry; Greentusk charge engine ready.',
      ['Two Greentusks from level 10 (req 11 Str / 15 Dex), cheapest copies.',
       'Boots movement speed first buy; gloves/amulet +1 melee skills (item level 5+) when cheap; other slots life/resistance drops.'],
      ['Bloodied Blade: hold to enter Ready Stance. Charged Slash main. Rending Dash between packs.',
       'Supports as they drop: Elemental Armament I/II, Close Combat I, Rapid Attacks — tier-5 versions come much later (area 55+).',
       'Spirit: Act 1 King in the Mists skull +30 -> War Banner (30 Spirit) when cut.'],
      ['Duelist start toward two-handed/attack/Rage core (derived tree leveling slice). Attribute nodes: Str/Dex balanced.'],
      '1st trial: Formative Years -> Blood of the Arena (Blood Loss/leech on physical hits while leveling).',
      'Act 1 Spirit skull +30 (break the skull). Keep resistances climbing.',
      'Packs: Bloodied Blade stance -> Charged Slash. Engage in Greentusk set when charges help.',
      'Charm: resistance charm for the act boss. Jewel: life/damage filler only.',
      'Greentusks -> boots -> +1 melee gloves/amulet. Save for Oro.'),
 step('Stage 2 · Levels 22-40 · Charge rhythm', '22-40',
      'Engage charges + Charged Slash; prepare Eviscerate attributes (41 Str / 41 Dex).',
      ['Agnar per guide (cold damage per level + leech; base req level conflict — check your copy tooltip) or best rare two-handed sword.',
       'Life/resistance rares; mana regeneration / recover mana on kill on rings/amulet for the Agnar stage.'],
      ['Engage supports: Charge Profusion, Rapid Attacks, Ancestral Call (tiers as available).',
       'War Banner 30 Spirit (Prolonged Duration II + Magnified Area II only). Act 3 skull +30 = 60 Spirit total.'],
      ['Core notables: Overwhelm, Heavy Weaponry, Prolonged Fury, Battle Trance, Combat Prowess (derived order).'],
      '2nd trial: Defensive Styles -> Abundance (leech overflows life). Keep Blood of the Arena until 54.',
      'Act 3 Ignagduk skull +30 Spirit (60 total).',
      'Engage for Frenzy Charges, Charged Slash to clear; Rending Dash between packs.',
      'Skip Painter\'s Servant (splits Agnar cold damage, cuts leech per guide).',
      'Save currency; +2 melee gloves/amulet from item level 41 next stage.'),
 step('Stage 3 · Levels 41-53 · Eviscerate + Agnar', '41-53',
      'Eviscerate online at 41; Sandblast/Ancestral Cry at 52; Oro + fire-cap gear ready by 54.',
      ['Eviscerate set: Agnar/rare sword. Engage set: Greentusks. +2 melee skills gloves/amulet (item level 41+).',
       'Build the 80% fire-resistance set now (rings/belt/helmet) so the 54 swap is safe day one.'],
      ['Level 41: cut Eviscerate (gem level 11, 41 Str / 41 Dex). Engage 1 charge/press until gem level 8, 2 until 16 (guide).',
       'Level 52: Sandblast (51/51) + Ancestral Cry (92 Str first cut — do not over-level past Strength).',
       'Herald of Ash 30 Spirit can start here if Spirit allows (60 total: War Banner + Herald).'],
      ['Derived core continues: Devastation, Singular Purpose, Ripping Blade, Tempered Defences, Heatproof.'],
      '3rd trial when ready: Manifold Master (third set + Ruin mastery on main set). Blood of the Arena still until 54.',
      'Act 5 Blighted Crypt skull +40 Spirit (100 campaign total) when reached.',
      'Engage -> Eviscerate spends charges (3 strikes/charge). Sandblast at full Glory from 52.',
      'Mana: regen/mana-on-kill; physical mana leech only helps physical hits, not Agnar cold or Oro fire.',
      'Oro fund first, fire-cap set second, +2 melee third. Check Oro live price — snapshots conflict.'),
 step('Stage 4 · Level 50 checkpoint -> 54 Oro swap', '50-54',
      'Jack checkpoint (level 50 record 2026-12-21, current level/gear unconfirmed) -> Oro fire version online.',
      ['Oro\'s Sacrifice req 54, 62 Str / 44 Dex: highest usable Infernal Step level, good added-fire roll.',
       '80% fire resistance equipped BEFORE first Infernal Step spam; life/armour rares; boots 25-30% MS.'],
      ['Swap supports to fire: Eviscerate + Infernal Step get Elemental Armament II + Fire Attunement + Close Combat II (tier-5 cuts need area 55+ uncut gems — use lower tiers until then).',
       'Retire Engage/Greentusks: Oro grants 1 Frenzy Charge/second at 3 Flames. Herald of Ash 30 Spirit core; War Banner optional (+30).',
       'No Brutality/Heft (physical), no Elemental Focus (blocks ignite).'],
      ['Same derived core tree; no refund needed for the swap. Heatproof/Tempered Defences armour-vs-fire layers matter now.'],
      'Respec at 54: Blood of the Arena -> Sand of the Dunes (Blood Loss is physical; Oro has no physical damage).',
      'Finish campaign resistances; fire 80% cap is the self-burn gate.',
      'Packs: Infernal Step in (build 3 Flames) -> Eviscerate when charges ready -> Infernal Step before Flames expire (12s). Herald spreads ignite.',
      'Self-burn test in safe area: 1,200/press at 3 Flames, ~240 at 80% fire res. If life drops fast, stop and fix fire res/leech.',
      'Oro -> fire-cap set -> +2 melee gloves/amulet -> boots.'),
 step('Stage 5 · Early maps', '55-75',
      'Maps with capped resistances; boss rotation learned; GPU behaviour measured.',
      ['Warlord Cuirass direction body (armour-applies-to-elemental), +2 melee gloves/amulet, rings fix chaos/attributes.',
       'Chernobog\'s Pillar req 61/86 Str — buy only when Giant\'s Blood attributes (~130 Str / 92 Dex guide figure) are solved.'],
      ['Boss kit: Ancestral Cry (Glory from igniting), Infernal Cry (+49% extra fire empowered), Echoing Strikes (9s cooldown).',
       'Jeweller priority: Eviscerate sockets -> Infernal Step -> Herald/utility.'],
      ['Finish derived core (81 pts), then extras: Giant\'s Blood + block (Vigilance, Shield Expertise) only with shield equipped.'],
      '4th trial: Traditions of Combat -> Vaal Artefacts (fire-damage life leech + 30% reduced weapon requirements).',
      'Maps penalty: elemental resistances capped shown in maps, fire 80%, chaos rising.',
      'Boss: 3 Flames -> Sandblast (before cries) -> Ancestral Cry at full Glory -> Infernal Cry -> Echoing Strikes -> Eviscerate; keep 3 Flames.',
      'GPU test (analysis, unmeasured): FPS cap, Dynamic Culling on, watch temp/FPS in dense packs; dodge-roll ends long Eviscerate chains (crash warning).',
      'Body -> gloves/amulet -> rings -> Chernobog when attributes ready.'),
 step('Stage 6 · Endgame', '75+',
      'Giant\'s Blood Oro + Chernobog block version (all 40 top guide characters); luxury last.',
      ['Chernobog\'s Pillar + block investment; Warlord Cuirass or Pragmatism (65, charm empowerment) body; Molten Tenet optional belt.',
       'Jewels life/fire/block; lineage supports (Rakiata\'s Flow) and Mageblood are luxury, plain version works without.'],
      ['Full 5-supports Eviscerate + Infernal Step; Herald extra sockets Fire Attunement / Close Combat II.',
       'Gem level 20 Eviscerate needs level 90, 86 Str / 86 Dex — level gems only as attributes/mana allow (mana cost 85 at 20).'],
      ['Full derived 123/123: core 81 + Giant\'s Blood/block/Prism Guard/Solaris\' Wrath extras + scored fill. Weapon-set points labelled gap.'],
      'Sand of the Dunes + Abundance + Manifold Master (Ruin) + Vaal Artefacts complete.',
      'Chaos resistance toward cap for late maps/pinnacle.',
      'Same pack/boss rotation; speed from gear + melee levels + block-scaled fire damage.',
      'Anti-leech map mods strip Abundance overflow — check map mods before running (derived caution).',
      'Luxury only after caps/attributes/life solved; screenshot prices before paying.'),
]

def pick(order, when, gem_type, pick_name, why, for_skill=None):
    d = {'order': order, 'when': when, 'gemType': gem_type, 'pick': pick_name, 'why': why}
    if for_skill:
        d['forSkill'] = for_skill
    return d
pick_order = [
 pick(1, 'Level 1', 'skill', 'Bloodied Blade', 'Ready Stance opener for leveling.'),
 pick(2, 'Level 1-6', 'skill', 'Charged Slash', 'Leveling main until Eviscerate at 41.'),
 pick(3, 'Early support', 'support', 'Elemental Armament I', 'First damage support; upgrade to II with level-2 uncut support gem.', 'Charged Slash'),
 pick(4, 'Level 10 · Greentusks', 'skill', 'Engage', 'Frenzy Charge generator in Greentusk set (leveling only).'),
 pick(5, 'Support', 'support', 'Charge Profusion II', 'Extra charges from Engage (tier as available).', 'Engage'),
 pick(6, 'Act 1 skull · 30 Spirit', 'spirit', 'War Banner', '30 Spirit leveling buff; Prolonged Duration II + Magnified Area II only.'),
 pick(7, 'Level 41', 'skill', 'Eviscerate', 'Main skill unlock; gem level 11 needs 41 Str / 41 Dex.'),
 pick(8, 'Support', 'support', 'Fire Attunement', '25% of damage as extra fire (level-1 uncut support); core Oro support, harmless pre-54 on Agnar set only if cold loss acceptable — socket at 54.', 'Eviscerate'),
 pick(9, 'Support', 'support', 'Elemental Armament II', '25% more elemental attack damage (level-2 uncut support).', 'Eviscerate'),
 pick(10, 'Level 52', 'skill', 'Sandblast', 'Glory Sand Disk; press before cries.'),
 pick(11, 'Level 52', 'skill', 'Ancestral Cry', 'Boss Glory layer; 92 Str first cut, do not over-level.'),
 pick(12, 'Spirit · 30', 'spirit', 'Herald of Ash', '30 Spirit core after Oro; martial weapon required, Oro qualifies.'),
 pick(13, 'Support', 'support', 'Magnified Area II', 'Herald explosion radius (level-3 uncut support).', 'Herald of Ash'),
 pick(14, 'Level 54 · Oro granted', 'skill', 'Infernal Step', 'Granted by Oro\'s Sacrifice; no uncut gem needed.'),
 pick(15, 'Support', 'support', 'Ancestral Call II', 'Infernal Step ancestral boost (level-5 uncut support, area 55+).', 'Infernal Step'),
 pick(16, 'Support', 'support', 'Close Combat II', 'Up to 30% more damage in melee range (level-5 uncut support, area 55+).', 'Eviscerate'),
 pick(17, 'Support', 'support', 'Rageforged II', 'Spend 10 Rage for 35% more damage (level-5 uncut support, area 55+).', 'Eviscerate'),
 pick(18, 'Support', 'support', 'Heightened Charges', 'Chance for charge-consumption benefits to double; exact % sources conflict (20 vs 25) — check tooltip.', 'Eviscerate'),
 pick(19, 'Jeweller priority', 'jeweller', 'Eviscerate sockets first', 'Main skill sockets before Infernal Step/Herald/utility.', 'Eviscerate'),
 pick(20, 'Jeweller priority', 'jeweller', 'Infernal Step sockets second', 'Second damage skill sockets; Herald/utility last.', 'Infernal Step'),
]

def lvl(skill, priority, action, target, req, quality, why):
    return {'skill': skill, 'priority': priority, 'action': action, 'target': target,
            'requirement': req, 'quality': quality, 'why': why}
gem_levels = [
 lvl('Eviscerate', '1 — highest', 'Level up first, only as Str/Dex + mana allow', '20 at level 90',
     'Gem 11: 41 Str / 41 Dex · Gem 20: level 90, 86 Str / 86 Dex, mana cost 85',
     '20% quality: +1 strike per Frenzy Charge consumed', 'Main damage; over-leveling past attributes/mana bricks the button.'),
 lvl('Infernal Step', '1 — gear', 'Level comes from Oro copy roll', 'Highest usable copy (13-20 seen)',
     'Oro req 54, 62 Str / 44 Dex; granted-level requirement table unverified — check tooltip before buying',
     'Granted skill', 'Second damage skill + Flame/charge engine.'),
 lvl('Herald of Ash', '2', 'Level after Eviscerate', '20 late', '30 Spirit, martial weapon',
     'Medium', 'Pack spread; Spirit cost stays 30 with normal supports.'),
 lvl('Ancestral Cry', '3', 'Level only as Strength allows', 'As Str allows',
     'First cut 92 Str · gem 20: 157 Str', 'Medium', 'Boss Glory layer; Strength gate is the limit.'),
 lvl('Sandblast', '3', 'Level with boss kit', '20 late', 'Level 52+, 51 Str / 51 Dex first cut',
     'Medium', 'Glory disk + armour-break utility.'),
 lvl('Infernal Cry', '3', 'Level with boss kit', '20 late', 'Strength-scaling warcry — check tooltip',
     'Medium', 'Empowered attacks gain extra fire (49% guide figure at high level).'),
 lvl('Echoing Strikes', '4', 'Level last', 'As attributes allow', '9s cooldown, consumes Frenzy Charges',
     'Low', 'Boss burst afterimages.'),
 lvl('Engage', 'Leveling', 'Stop at gem level 16 (guide)', '16', 'Greentusk set, levels 10-53 only',
     'Low', 'Charge generator retired at 54 Oro swap.'),
 lvl('Charged Slash', 'Leveling', 'Level while leveling, drop at 41', 'As attributes allow', 'Leveling main 1-40',
     'Low', 'Replaced by Eviscerate at 41.'),
 lvl('Bloodied Blade', 'Leveling', 'Level while leveling, drop at 41', 'As attributes allow', 'Ready Stance opener',
     'Low', 'Stance skill, retired at Eviscerate swap.'),
 lvl('War Banner', '4', 'Level when Spirit allows', 'As Spirit allows', '30 Spirit',
     'Low', 'Optional buff next to Herald of Ash (60/100 campaign Spirit).'),
]

# Gameplay steps (Jack approved 2026-12-25, like Soul Bank Lich tab).
# Source: Mobalytics guide How it Plays (updated Dec 19 2026, re-read
# 2026-12-25) + this build's verified gem links/rotation/defences above.
# Every skill named here is already in gem_links with a verified icon.
GAMEPLAY = {
 'note': ('Exact buttons, in order. Before 54: Engage makes Frenzy Charges, Eviscerate spends them. '
          'From 54: Infernal Step builds 3 Sacrificial Flames, Oro grants 1 Frenzy Charge/second, '
          'Eviscerate spends them. NOT GPU-light on GTX 1660 SUPER (analysis, unmeasured) — '
          'fun alt, not relax main like Soul Bank Lich.'),
 'play': [
  {'id': 'pack', 'title': 'Normal pack — Step, Eviscerate, Step', 'tag': 'Every pack (54+)',
   'skills': ['Infernal Step', 'Eviscerate', 'Herald of Ash'],
   'steps': [
    'Herald of Ash ON once (30 Spirit toggle). Never press it per pack.',
    'Infernal Step (RMB) INTO the pack. Each press: +1 Sacrificial Flame (max 3, lasts 12 seconds).',
    'Press Infernal Step until you hold 3 Flames. At 3 Flames it strikes 11 times and Oro grants 1 Frenzy Charge every second.',
    'Eviscerate (Q) once charges are ready. It spends Frenzy Charges, teleports between enemies, 3 strikes per charge; kills extend the chain.',
    'Herald of Ash explosions ignite the rest of the pack from overkill. Let the chain finish the pack.',
    'Infernal Step again BEFORE the 12-second Flame timer expires, into the next pack. Flames down = charge income stops.',
    'Chain too long / screen full of effects: dodge-roll to END the Eviscerate chain early (crash warning).'],
   'rule': '3 Flames up always. One Eviscerate per charge build-up — do not spam Infernal Step at 3 Flames, every press burns you.'},
  {'id': 'rare', 'title': 'Rare enemy — flames first, then spend', 'tag': 'Rares (54+)',
   'skills': ['Infernal Step', 'Sandblast', 'Eviscerate'],
   'steps': [
    'Infernal Step to the rare until 3 Sacrificial Flames are up.',
    'Sandblast (E) only if its Glory is full. Not full: skip it, do not wait around.',
    'Wait for Frenzy Charges to fill (1/second at 3 Flames), then Eviscerate (Q) through the rare.',
    'Rare still alive: Infernal Step once to refresh Flames, wait for charges, Eviscerate again.',
    'Dodge-roll out of rare slams between spends. Never stand still watching the chain.'],
   'rule': 'No cries on normal rares. Cries + Echoing Strikes are boss buttons — save the Glory.'},
  {'id': 'boss', 'title': 'Boss — full cry sequence', 'tag': 'Bosses (54+)',
   'skills': ['Infernal Step', 'Sandblast', 'Ancestral Cry', 'Infernal Cry', 'Echoing Strikes', 'Eviscerate'],
   'steps': [
    'Infernal Step (RMB) until 3 Sacrificial Flames. Keep them up the whole fight — refresh before 12 seconds.',
    'Sandblast (E) FIRST if its Glory is full. It is a Strike: press it before the cries, never between a cry and the attack it should empower.',
    'Ancestral Cry (R) when its Glory is full. Glory comes from igniting; Oro always ignites full-life targets. Your Strikes become Ancestrally Boosted and trigger Volcanic Eruptions.',
    'Infernal Cry (T): next attacks are Empowered and gain 49% of damage as extra fire (guide figure at high gem level).',
    'Echoing Strikes (F, 9-second cooldown): consumes Frenzy Charges to add afterimages to your next Strike.',
    'Wait 1 second for Oro to grant the next Frenzy Charge, then Eviscerate (Q) — the empowered spend.',
    'Between sequences: Infernal Step to keep 3 Flames, Eviscerate whenever charges allow, dodge boss mechanics.',
    'Repeat Sandblast -> Ancestral Cry -> Infernal Cry -> Echoing Strikes -> Eviscerate as Glory/cooldowns return.'],
   'rule': 'Order is fixed: Sandblast before cries. A cry pressed after Sandblast wastes the empower window.'},
 ],
 'rules': [
  {'title': 'Timing rules — Flames and charges', 'mark': '⏱', 'items': [
    'Flames last 12 seconds. Refresh with ONE Infernal Step before expiry — not three presses.',
    'Charge income only at 3 Flames: 1 Frenzy Charge/second. Eviscerate with 0 charges does nothing; wait for the tick.',
    'You cannot gain Frenzy Charges during Eviscerate. Kills extend the same use instead (normal +1 strike, magic +2, rare/unique +3).',
    'Echoing Strikes eats your charges: always Eviscerate AFTER Oro grants the next charge, about 1 second later.',
    'Ancestral Cry Glory = igniting. No ignite (Elemental Focus) = no Glory = boss sequence breaks.']},
  {'title': 'Defence — self-burn math', 'mark': '🛡', 'items': [
    'Every Infernal Step press burns YOU: 400 fire damage per Flame held, 1,200/press at 3 Flames before resistance.',
    'At 80% fire cap: about 240/press. At 75%: about 300/press. 80% cap is a gate, not a goal — reach it BEFORE first Infernal Step.',
    'Pressing every 2 seconds at 80% = about 120 life/second sustained before armour/leech. Every 4 seconds = about 60/second. Refresh late, not early.',
    'Fire leech is mandatory sustain (Vaal Artefacts late; Abundance overflow helps). Blood Loss leech is physical only — Oro has no physical damage, it does NOT cancel self-burn.',
    'Life dropping from your own presses: stop Stepping, let Flames fall off, flask, re-enter at 80% fire check. Do not face-tank boss slams inside the chain.']},
  {'title': 'Skip list — wrong buttons/supports', 'mark': '✕', 'items': [
    'Skip Brutality / Heft supports: physical scaling, Oro weapon damage is fire — wasted sockets.',
    'Skip Elemental Focus everywhere: blocks ignite, which Herald of Ash spread, Ancestral Cry Glory and Oro always-ignite all need.',
    'Skip Engage/Greentusk swap after 54: Oro charge income replaces it. Everything on weapon set 1.',
    'Skip over-levelling Ancestral Cry past your Strength (92 Str first cut, 157 Str at gem 20) and Eviscerate past your mana (85 mana at gem 20).',
    'Mana tight before 54 (Agnar cold damage): mana regeneration + Recover % of maximum Mana on Kill on rings/amulet. Physical mana leech does little on Agnar.']},
  {'title': 'GPU test plan — GTX 1660 SUPER', 'mark': '⚠', 'items': [
    'NOT GPU-light (effect-density analysis, unmeasured): 11-strike teleports + Eviscerate chains + Herald explosions every pack.',
    'Before first dense map: FPS cap ON, Dynamic Culling ON, then test one dense pack and watch GPU temp + FPS.',
    'Chain filling the screen or FPS collapsing: dodge-roll ends the chain early. Guide reports client crashes in very long chains.',
    'Compare temp/FPS vs Soul Bank Lich at level 54 and first maps. If hot: this stays short-session fun alt, Lich stays main.',
    'Practice order: pack loop first, then rare spend timing, then boss cry sequence.']},
 ],
 'earlyNote': ('What to press at each stage, level 1 to endgame. Checklist under each band is secondary — '
               'gems, ascendancy, gear gates. Jack checkpoint: Duelist level 50 record 2026-12-21, '
               'current level/gear unconfirmed. Source: Mobalytics How it Plays (Dec 19 2026).'),
 'early': [
  {'band': 'Levels 1-22', 'title': 'Bloodied Blade stance + Charged Slash', 'tag': 'Leveling start',
   'skills': ['Bloodied Blade', 'Charged Slash', 'Engage', 'War Banner'],
   'press': [
    'Hold Bloodied Blade until Ready Stance, then press Charged Slash: from stance it spins and fires chaining lightning.',
    'Packs: stance, Charged Slash, move to next pack. Repeat — this is the whole early rotation.',
    'From level 10, two Greentusks in weapon set 2: Engage there when you want Frenzy Charges. 1 charge per press until Engage gem level 8, then 2.',
    'War Banner ON (30 Spirit) once Act 1 Spirit skull is done. Toggle only, never per pack.'],
   'check': [
    'First trial: Formative Years -> Blood of the Arena (physical hits cause Blood Loss, leech from it while leveling).',
    'Gloves/amulet: +1 melee skill levels with life/resistances. Boots: movement speed. Everything else life + resistances.',
    'Mana: regeneration + recover-on-kill, not physical mana leech (Agnar damage is mostly cold).']},
  {'band': 'Levels 22-41', 'title': 'Same loop, prepare Eviscerate', 'tag': 'Charge rhythm',
   'skills': ['Bloodied Blade', 'Charged Slash', 'Engage'],
   'press': [
    'Rotation unchanged: Bloodied Blade stance, Charged Slash clear, Engage on Greentusk set for charges.',
    'Bosses: keep stance up, Charged Slash in safe windows, dodge. No new boss buttons yet.',
    'At 41 the build changes — do not keep levelling Charged Slash supports past the swap.'],
   'check': [
    'Prepare 41 Str / 41 Dex on the damage set for Eviscerate at 41 (without Greentusk Dex).',
    'Second trial: Defensive Styles -> Abundance (leech overflows maximum life). Keep Blood of the Arena until 54.',
    'Act 3 Spirit skull: 60 Spirit total. Save currency for Greentusks/Agnar/Oro fund, not leveling rares.']},
  {'band': 'Levels 41-54', 'title': 'Eviscerate + Engage, pre-Oro', 'tag': 'Agnar stage',
   'skills': ['Engage', 'Eviscerate', 'Sandblast', 'Ancestral Cry'],
   'press': [
    'Engage on weapon set 2 (two Greentusks) FIRST: fills Frenzy Charges (1/press, 2 from Engage gem 8, 3 from gem 16).',
    'Eviscerate on weapon set 1 (Agnar) to spend charges: teleport-strikes, 3 strikes per charge, kills extend it.',
    'Repeat Engage, Eviscerate. If Engage is pressed again too early it cuts the chain short — let Eviscerate finish.',
    'From level 52: Sandblast whenever its Glory is full. Ancestral Cry joins the boss layer at full Glory.'],
   'check': [
    'Eviscerate elemental supports while on Agnar (Elemental Armament / attunement), not Brutality/Heft.',
    'Build the 80% fire-resistance set + Oro fund during this band. Swap day needs both ready.',
    'Third trial when ready: Manifold Master (Ruin mastery on main set). Blood of the Arena still until 54.']},
  {'band': 'Levels 50-54', 'title': 'Jack checkpoint — do this now', 'tag': 'Your Duelist',
   'skills': ['Engage', 'Eviscerate'],
   'press': [
    'Keep playing Engage -> Eviscerate. Nothing changes in rotation until Oro equips at 54.',
    'Level to 54 on the Agnar stage. Do not respec ascendancy or supports early.',
    'Screenshot check before spending: current level, Str/Dex, fire resistance total, Spirit total.'],
   'check': [
    'Jack record: Duelist level 50 on 2026-12-21; current level/gear/ascendancy unconfirmed — verify in game first.',
    'Gate 1: 62 Str / 44 Dex ready for Oro (req 54) without Greentusk stats.',
    'Gate 2: fire resistance set ready to sit at 80% cap the moment Oro equips.',
    'Gate 3: Oro copy chosen — highest Infernal Step level you can equip, good added-fire roll. Price snapshots conflict (1.4 Divine vs 0.07 Divine): check live trade before buying.']},
  {'band': 'Level 54', 'title': 'Oro swap day — exact order', 'tag': 'Swap day',
   'skills': ['Infernal Step', 'Eviscerate', 'Herald of Ash'],
   'press': [
    'FIRST: equip the 80% fire-resistance set. Check character sheet shows 80% fire BEFORE any Infernal Step press.',
    'Equip Oro\'s Sacrifice on weapon set 1. Put Infernal Step and Eviscerate on neighbouring buttons (RMB + Q).',
    'Respec ascendancy: Blood of the Arena -> Sand of the Dunes. Blood Loss is physical; Oro has none.',
    'Swap supports to fire set: Elemental Armament II + Fire Attunement core. Remove Brutality/Heft if present. No Elemental Focus.',
    'Herald of Ash ON (30 Spirit). Retire Engage/Greentusk set — everything stays on set 1 now.',
    'First test in a safe area: Infernal Step x3 to 3 Flames, watch life per press (about 240 at 80%), then Eviscerate once charges tick in.'],
   'check': [
    'Life dropping too fast per press = fire cap or leech not ready. Stop, fix gear, do not push maps.',
    'Tier-5 supports (Close Combat II, Rageforged II) need level-5 uncut gems (area 55+): lower tiers until they drop.',
    'GPU check same day: FPS cap + Dynamic Culling, one dense pack, temp/FPS vs Soul Bank Lich.']},
  {'band': 'Levels 54-65', 'title': 'Early maps — pack loop + boss sequence', 'tag': 'First maps',
   'skills': ['Infernal Step', 'Eviscerate', 'Herald of Ash', 'Sandblast', 'Ancestral Cry', 'Infernal Cry', 'Echoing Strikes'],
   'press': [
    'Packs: Infernal Step in, build 3 Flames, Eviscerate on charges, Step before 12s Flame expiry. Herald chains the rest.',
    'Rares: 3 Flames, Sandblast if Glory full, Eviscerate on full charges, repeat. No cries.',
    'Bosses: 3 Flames -> Sandblast (before cries) -> Ancestral Cry -> Infernal Cry -> Echoing Strikes -> wait 1s -> Eviscerate.',
    'Dense pack chain too long: dodge-roll ends it. Crash/GPU rule beats clear speed.'],
   'check': [
    'Cap cold/lightning resistances in maps; fire stays 80%; chaos rising, never leave at 0%.',
    'Buy order: +2 melee gloves, +2 melee amulet, 25-30% movement boots, Warlord Cuirass body.',
    'Fourth trial: Traditions of Combat -> Vaal Artefacts (fire-damage life leech + reduced weapon requirements).']},
  {'band': 'Levels 65+', 'title': 'Endgame — Giant\'s Blood stage', 'tag': 'Late maps',
   'skills': ['Infernal Step', 'Eviscerate', 'Ancestral Cry', 'Infernal Cry', 'Echoing Strikes'],
   'press': [
    'Rotation does not change. Speed and damage come from gear, melee levels and block-scaled fire.',
    'Boss sequence stays: Sandblast before cries, Ancestral Cry, Infernal Cry, Echoing Strikes, wait for charge, Eviscerate.',
    'Keep 3 Flames up permanently; refresh with one Step, never spam at max Flames.'],
   'check': [
    'Giant\'s Blood + Chernobog\'s Pillar only when about 130 Str / 92 Dex ready (guide figure, check tooltip) — triples weapon requirements.',
    'Luxury last: Molten Tenet / Pragmatism (req 65) / jewels / lineage supports. Plain version works without them.',
    'Re-test GPU temp/FPS in dense late maps; long-chain crash rule still applies.']},
 ],
}


sources = [
 'https://mobalytics.gg/poe-2/profile/stone-storm-brpknk/builds/73a332b8-f682-4e3d-b588-22e507e989cc',
 'http://poe2db.tw/Oros_Sacrifice',
 'https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/Mogling-6516/MoglingFlickerAtHome',
 'https://exiledata.com/items/tower-shield/chernobog-s-pillar',
 'https://poe.ninja/poe2/economy/conquerorsofwraeclast/unique-armours/pragmatism-maji-platemail',
 'https://worstguidesever.com/poe2-infernal-step-eviscerate-build/',
 'https://magicfinder.io/poe2-spirit-guide',
 'https://exiledb.com/passives/defensive-styles',
 'https://pathofexile2.com/community/post/24252',
]
build = {
 'id': 'oro-fire-eviscerate',
 'name': 'Oro Fire Eviscerate Master at Arms',
 'class': 'Duelist', 'ascendancy': 'Master at Arms', 'tier': 'S', 'difficulty': 'Medium',
 'budget': 'Medium', 'mainSkill': 'Eviscerate + Infernal Step', 'mapping': 5, 'bossing': 5,
 'confidence': 'medium',
 'creator': 'Mobalytics guide following 40 top poe.ninja Master at Arms (lvl 96-97), adapted for Jack',
 'kind': 'community-opinion', 'version': '1.0.1',
 'summary': ('Fire version of Eviscerate (physical version is build #21 Eviscerate Master at Arms — separate page, '
             'cross-referenced). Oro\'s Sacrifice (req 54) grants Infernal Step: build 3 Sacrificial Flames, Oro '
             'grants 1 Frenzy Charge/second, Eviscerate spends charges in teleport-strike chains, Herald of Ash '
             'spreads ignite. Jack checkpoint: Duelist level 50 (2026-12-21 record, current level/gear '
             'unconfirmed) -> 54 Oro swap -> maps -> Giant\'s Blood + Chernobog endgame. GPU WARNING (analysis): '
             'NOT GPU-light, not relax like Soul Bank Lich on GTX 1660 SUPER; guide reports crashes in very long '
             'Eviscerate chains. Self-burn 1,200/press at 3 Flames, ~240 at 80% fire cap.'),
 'strengths': ['Top-player proven: 40 highest-level Master at Arms on poe.ninja run Eviscerate + Infernal Step (lvl 96-97)',
               'No weapon-swap charge engine after 54: Oro grants 1 Frenzy Charge/second at max Flames',
               'Same buttons clear packs and kill bosses; Herald of Ash ignite spread',
               'Cheap entry if Oro price is at the low snapshot — but snapshots conflict, check live trade'],
 'weaknesses': ['NOT GPU-light / not relax (analysis): 11-strike teleports + Eviscerate chains + Herald explosions; crash reports in long chains',
                'Self-burn: 400 fire damage per Flame, 1,200/press at 3 Flames before resistance — 80% fire cap + fire leech mandatory',
                'Endgame attribute pressure: Giant\'s Blood Oro ~130 Str / 92 Dex (guide figure)',
                'Oro price snapshots conflict (1.4 Divine Dec 19 vs 0.07 Divine Dec 22) — no current price claim'],
 'skills': ['Eviscerate', 'Infernal Step', 'Herald of Ash', 'Ancestral Cry', 'Infernal Cry',
            'Sandblast', 'Echoing Strikes', 'Engage (leveling)'],
 'supports': ('Eviscerate: Elemental Armament II, Fire Attunement, Close Combat II, Heightened Charges, '
              'Rageforged II. Infernal Step: Elemental Armament II, Fire Attunement, Ancestral Call II, '
              'Close Combat II, Rageforged II. Herald of Ash: Magnified Area II, Fire Mastery, Elemental '
              'Armament II. No Brutality/Heft (physical), no Elemental Focus (blocks ignite).'),
 'gear': ["Oro's Sacrifice req 54, 62 Str / 44 Dex (highest usable Infernal Step level, good added-fire roll)",
          '80% fire resistance set + life/armour rares; +2 melee skills gloves + amulet; 25-30% MS boots',
          "Endgame: Chernobog's Pillar req 61/86 Str + Giant's Blood (~130 Str / 92 Dex guide figure)"],
 'passive': ('Derived tree (labelled): Duelist two-handed/fire/armour core 81 -> full 123/123 with Giant\'s Blood, '
             'block, Prism Guard, Solaris\' Wrath extras. Ascendancy Sand of the Dunes (respec from Blood of the '
             'Arena at 54) -> Abundance -> Manifold Master (Ruin) -> Vaal Artefacts. Attribute nodes Str/Dex both.'),
 'tags': ['fire', 'eviscerate', 'infernal step', 'frenzy charges', 'oro', 'not gpu-light'],
 'verification': ('Researched 2026-12-25 (patch 1.0.1): Mobalytics guide updated Dec 19 2026 (40 top poe.ninja '
                  'characters), poe2db.tw Oro page checked 2026-12-25, poe.ninja character links, ExileData '
                  'Chernobog, poe.ninja Pragmatism, Spirit guide, GGG 1.0.1 notes. Tree/support order derived '
                  'and labelled; prices conflicting snapshots only.'),
 'sources': sources,
 'progression': {'kind': 'ai-analysis',
   'note': 'Stage synthesis from sourced guide + derived shopping floors; verify prices/attributes in game before spending.',
   'leveling': ['Levels 1-40: Bloodied Blade + Charged Slash; Greentusks from 10, Engage charges; Blood of the Arena first trial.',
                'Level 41: Eviscerate + Agnar set, Engage charges; level 52 Sandblast + Ancestral Cry.',
                'Level 50 checkpoint (Jack record 2026-12-21, unconfirmed now): prepare 62 Str / 44 Dex + 80% fire res + Oro fund.'],
   'earlyMaps': ['Level 54 Oro swap: respec Sand of the Dunes, fire supports, Herald of Ash 30 Spirit, retire Engage/Greentusks.',
                 'Cap elemental resistances in maps, fire 80% cap, chaos rising; +2 melee gloves/amulet, 25-30% MS boots.',
                 'GPU test dense packs; dodge-roll ends long Eviscerate chains (crash warning).'],
   'endgame': ['Giant\'s Blood + Chernobog\'s Pillar when ~130 Str / 92 Dex + block ready; Vaal Artefacts fire leech.',
               'Warlord Cuirass / Pragmatism body, Molten Tenet optional, jewels, lineage luxury last.',
               'Plain version works without lineage gems/Mageblood; check live prices before luxury spends.']},
 'detail': {
  'basis': 'sourced', 'confidence': 'medium',
  'verification': ('Sourced from Mobalytics top-40 poe.ninja guide (updated Dec 19 2026) + poe2db/ExileData/poe.ninja '
                   'item checks 2026-12-25. Derived and labelled: passive tree, support order, gear minimums, '
                   'GPU effect-density analysis. Unverified items listed in gaps, never invented.'),
  'sources': [
    {'creator': 'Mobalytics (updated Dec 19 2026)', 'title': '[1.0] Eviscerate Master at Arms — Leveling to Endgame', 'url': sources[0]},
    {'creator': 'PoE2DB (checked 2026-12-25)', 'title': "Oro's Sacrifice — PoE2DB", 'url': sources[1]},
    {'creator': 'poe.ninja', 'title': 'MoglingFlickerAtHome — top Master at Arms character links', 'url': sources[2]},
    {'creator': 'ExileData', 'title': "Chernobog's Pillar — ExileData", 'url': sources[3]},
    {'creator': 'poe.ninja', 'title': 'Pragmatism (Maji Platemail) — poe.ninja economy', 'url': sources[4]},
    {'creator': 'WorstGuidesEver (Dec 22 snapshot)', 'title': 'Infernal Step Eviscerate build — price snapshot source', 'url': sources[5]},
    {'creator': 'MagicFinder', 'title': 'PoE2 Spirit guide: campaign 100 Spirit (30/30/40)', 'url': sources[6]},
    {'creator': 'ExileDB', 'title': 'Defensive Styles ascendancy notable (Abundance text)', 'url': sources[7]},
    {'creator': 'Grinding Gear Games', 'title': 'GGG 1.0.1 patch notes', 'url': sources[8]}],
  'leveling': ['Levels 1-15 (Act 1): hold Bloodied Blade for Ready Stance, then Charged Slash; Rending Dash between packs; Greentusks from level 10.',
               'Levels 16-27 (Act 2): Engage in Greentusk set for Frenzy Charges; 1st trial Formative Years -> Blood of the Arena; War Banner 30 Spirit after Act 1 skull.',
               'Levels 28-40 (Act 3): Agnar/rare sword main set; Act 3 skull = 60 Spirit; prepare 41 Str / 41 Dex for Eviscerate.',
               'Levels 41-53 (Acts 4-6): Eviscerate at 41 (Engage charges, Agnar spends); Sandblast + Ancestral Cry from 52; build 80% fire-res set + Oro fund.',
               'Level 50 checkpoint -> 54 Oro swap: Jack Duelist level 50 on 2026-12-21 (current level/gear unconfirmed); at 54 equip Oro, respec Sand of the Dunes, fire supports, Herald of Ash.',
               'Early maps: cap resistances (fire 80%), +2 melee gloves/amulet, GPU test dense packs, dodge-roll cuts long chains.',
               'Endgame: Giant\'s Blood + Chernobog when ~130 Str / 92 Dex ready; Vaal Artefacts fire leech; luxury last.'],
  'gameplaySteps': GAMEPLAY,
  'ascendancyOrder': ['Formative Years -> Sand of the Dunes (leveling: Blood of the Arena first, respec at 54 Oro swap; Heavy Stun triggers Sand Disks every 0.15s; 30/40 top characters)',
                      'Defensive Styles -> Abundance (life leech overflows maximum life, 80% less leech at full life; 34/40)',
                      'Manifold Master (third weapon set, free Weapon Mastery per set — Ruin on Oro set: splash, Glory on kill, warcries empower +1 attack; 33/40)',
                      'Traditions of Combat -> Vaal Artefacts (30% reduced martial-weapon requirements; life leech also from fire damage; 39/40)'],
  'passivePriorities': ['Two-handed damage: Overwhelm, Singular Purpose, Heavy Weaponry (+15 Str)',
                        'Rage/Frenzy engine: Prolonged Fury, Battle Trance, Combat Prowess, Ripping Blade',
                        'Area: Devastation (attack area damage — not the fissure notable of the same name)',
                        'Armour vs fire/elemental: Heatproof, Tempered Defences, Prism Guard (extra), Blade Catcher',
                        'Endgame extras: Giant\'s Blood, Vigilance + Shield Expertise block, Solaris\' Wrath fire-on-charge-consume',
                        'Attribute nodes: Strength + Dexterity both; Intelligence only for requirements'],
  'keyUniques': ["Oro's Sacrifice — grants Infernal Step (req 54, 62 Str / 44 Dex)",
                 "Chernobog's Pillar — endgame shield with Giant's Blood (req 61, 86 Str)",
                 'Greentusk x2 — leveling Engage set only (req 10), retired at 54',
                 'Agnar — leveling sword per guide (check copy req level)',
                 'Pragmatism — luxury body, charm empowerment (req 65, 67/67)',
                 'Molten Tenet — optional belt, armour vs fire (req 24, check exact copy)'],
  'rotation': ['Packs: Infernal Step into pack (build/maintain 3 Flames) -> Eviscerate when Frenzy Charges ready (Ruin splash) -> Infernal Step again before Flames expire (12s). Herald of Ash spreads ignite on overkill.',
               'Boss: get 3 Flames -> Sandblast at full Glory (before cries) -> Ancestral Cry at full Glory (igniting builds Glory) -> Infernal Cry (+49% extra fire empowered) -> Echoing Strikes -> Eviscerate; keep 3 Flames, Eviscerate whenever charges allow.',
               'Self-burn control: 400 fire/Flame per Infernal Step press (1,200 at 3); ~240/press at 80% fire cap, ~300 at 75%; every 2s ≈ 120 life/s before armour/leech at 80%. Do not spam Step at low fire res.',
               'GPU/crash control (analysis): dodge-roll ends very long Eviscerate chains early; FPS cap + Dynamic Culling test in dense packs.'],
  'defenses': ['80% fire resistance cap (self-burn gate) + armour-applies-to-fire/elemental (Heatproof, Tempered Defences, Prism Guard, Warlord Cuirass/Molten Tenet)',
               'Vaal Artefacts: life leech recovers from fire damage; Abundance leech overflow above max life',
               'Endgame block: Chernobog\'s Pillar 26% block + Vigilance/Shield Expertise; damage-as-fire per block',
               'Life on every rare slot; cold/lightning capped, chaos rising to cap late; Pragmatism Ruby Charm option (+20% fire res, 5% less fire taken)',
               'Blood Loss leech does NOT cancel self-burn (physical only, Oro has none) — do not rely on it after 54'],
  'budgetUpgrades': ['1. Oro\'s Sacrifice at 54 (check live price — snapshots conflict)',
                     '2. Fire-cap set rings/belt/helmet to 80% + life',
                     '3. Gloves +2 melee skills', '4. Amulet +2 melee skills',
                     '5. Boots 25-30% movement speed', '6. Body armour Warlord Cuirass rare',
                     '7. Chernobog\'s Pillar + Giant\'s Blood at ~130 Str / 92 Dex',
                     '8. Molten Tenet / Pragmatism / jewels / lineage luxury'],
  'endgameScaling': ['Melee skill levels (gloves + amulet) + Oro added-fire roll + Infernal Step level',
                     'Block chance scales Chernobog damage-as-fire (1% per 1% block) and defence together',
                     'Armour-applies-to-elemental/fire stack vs self-burn; fire leech + Abundance overflow sustain',
                     'Lineage supports (Rakiata\'s Flow resistance inversion) + Mageblood luxury; plain version weaker but works'],
  'mappingTips': ['Keep 3 Flames up: Step before the 12s timer expires or charge income stops',
                  'Eviscerate chains grow on kills — dodge-roll to cut chains in huge packs (crash + GPU)',
                  'Herald of Ash needs ignite: no Elemental Focus anywhere in the setup',
                  'NOT GPU-light (analysis): compare temp/FPS vs Soul Bank Lich; this is the fun alt, not the relax main'],
  'bossingTips': ['Sandblast before cries, never between a cry and its empowered attack',
                  'Ancestral Cry Glory comes from igniting; Oro always ignites full-life targets',
                  'Echoing Strikes consumes charges — Eviscerate after Oro grants the next charge (1s at 3 Flames)',
                  'Ancestral Cry gem level gated by Strength (92 first cut, 157 at 20) — do not over-level'],
  'gaps': ['Jack current Duelist level/gear/ascendancy unconfirmed (level 50 record 2026-12-21); guide works from 50 -> 54 -> maps',
           'Oro price snapshots conflict: 1.4 Divine (Mobalytics Dec 19) vs 8 Chaos / 0.07 Divine (secondary Dec 22) — check live trade, no current price claim',
           'Derived passive tree 123/123 (core 81), not author-exact; weapon-set passive points not allocated in planner v1',
           'Support order derived from poe.ninja links; Ancestral/Infernal Cry + Echoing Strikes support sets are variant picks, labelled',
           'Heightened Charges doubled-benefit % conflicts in sources (20 vs 25) — check tooltip; Infernal Step granted-level requirement table unverified',
           'Agnar base req level conflict (guide 9 vs copy 50); Molten Tenet roll ranges + Bulwark Greaves req level unverified — check exact copies',
           'Attribute reduction stacking (Vaal 30% + Manifold 20%) vs guide ~130 Str / 92 Dex figure — check in-game tooltip before buying attribute gear',
           'DPS / GPU temperature / FPS / crash frequency unmeasured on Jack GTX 1660 SUPER — test plan only, effect-density reasoning labelled analysis',
           'Physical version cross-reference: build #21 Eviscerate Master at Arms (Engage/Greentusk physical) stays separate; Oro replaces its charge engine after 54'],
  'gemLinks': gem_links,
  'gearBySlot': gear_by_slot,
  'gemPickOrder': pick_order,
  'gemPickOrderBasis': 'derived',
  'gemPickOrderConfidence': 'medium',
  'gemPickOrderGaps': ['Derived from guide leveling route + poe.ninja endgame links; exact uncut-gem drop timing varies',
                       'Tier-5 supports (Close Combat II, Rageforged II, Ancestral Call II) need level-5 uncut support gems (area 55+)'],
  'gearProgression': gear_progression,
  'treeAllocation': build_tree(),
  'stepByStepGuide': step_guide,
  'stepByStepNote': ('Oro fire Eviscerate step guide (patch 1.0.1, researched 2026-12-25). Jack checkpoint level 50 '
                     '(2026-12-21 record, unconfirmed now) -> 54 Oro swap -> maps -> endgame. GPU warning: NOT '
                     'GPU-light; Soul Bank Lich remains the relax/GPU-safe main.'),
  'skillBar': {'basis': 'suggested',
    'note': 'SUGGESTED keybinds (WASD defaults) — not official, rebind freely. Dodge-roll cuts long Eviscerate chains.',
    'slots': [
      {'key': 'LMB', 'skill': 'Move', 'use': 'Walk / reposition between packs.', 'stage': 'Always'},
      {'key': 'RMB', 'skill': 'Infernal Step', 'use': 'Teleport-strike in, build/maintain 3 Flames.', 'stage': 'Packs + boss'},
      {'key': 'Q', 'skill': 'Eviscerate', 'use': 'Spend Frenzy Charges, 3 strikes per charge.', 'stage': 'Packs + boss'},
      {'key': 'E', 'skill': 'Sandblast', 'use': 'At full Glory; press before cries.', 'stage': 'Boss / dense pack'},
      {'key': 'R', 'skill': 'Ancestral Cry', 'use': 'At full Glory from igniting.', 'stage': 'Boss'},
      {'key': 'T', 'skill': 'Infernal Cry', 'use': 'Empower next attacks (+49% extra fire).', 'stage': 'Boss'},
      {'key': 'F', 'skill': 'Echoing Strikes', 'use': '9s cooldown afterimages, then Eviscerate.', 'stage': 'Boss burst'},
      {'key': 'Ctrl+Q', 'skill': 'Herald of Ash', 'use': '30 Spirit toggle ON once.', 'stage': 'Buff ON'},
      {'key': 'Ctrl+E', 'skill': 'Engage', 'use': 'Leveling only (Greentusk set), retired at 54.', 'stage': 'Leveling'}],
    'rotation': ['Packs: Infernal Step (RMB) x build 3 Flames -> Eviscerate (Q) -> Step before Flames expire.',
                 'Boss: 3 Flames -> Sandblast (E) -> Ancestral Cry (R) -> Infernal Cry (T) -> Echoing Strikes (F) -> Eviscerate (Q).']},
  'gemLevelGuide': gem_levels,
  'gemLevelNote': ('Gem levels max 20 from uncut gems. Level Eviscerate first only as Str/Dex + mana allow (gem 20: level 90, 86/86, mana 85). '
                   'Infernal Step level comes from the Oro copy. Ancestral Cry gated by Strength. '
                   'Tier-5 supports need level-5 uncut support gems (area 55+).'),
  'endgameGearGuide': endgame_gear,
 },
}

# Sibling sweep (physical Eviscerate #21): fix stale icon gap + cross-reference.
for b in k['builds']:
    if b['id'] == 'eviscerate-master-at-arms':
        b['detail']['gaps'] = [g for g in b['detail']['gaps']
                               if 'Eviscerate icon not yet' not in g
                               and 'Fire version is separate build #26' not in g]
        b['detail']['gaps'].append(
            'Fire version is separate build #26 Oro Fire Eviscerate Master at Arms (Oro\'s Sacrifice from 54); '
            'this page stays the physical Engage/Greentusk version. Eviscerate icon verified in gem icon set 2026-12-25.')
        b['detail']['keyUniques'] = [
            "Oro's Sacrifice (fire version = build #26 Oro Fire Eviscerate, separate page)"
            if u.startswith("Oro's Sacrifice") else u
            for u in b['detail']['keyUniques']]

k['builds'] = [b for b in k['builds'] if b['id'] != 'oro-fire-eviscerate'] + [build]
k['meta']['detailResearch'] = ('26 builds with detailed guides (18 sourced, 6 partial, 2 original-derived), '
  'per-class gear guides for all 10 classes (slot stat priorities + real base icons), plus detailed beginner, '
  'crafting, boss, farming, mechanics, item and skill guides. Gaps are shown per section. '
  'Batch A+B systems audit applied 2026-12-24; Oro Fire Eviscerate #26 added 2026-12-25.')
k['meta']['researchedAt'] = '2026-12-25'

GLOBAL_SOURCES = [
 {'name': 'Mobalytics Eviscerate Master at Arms guide (updated Dec 19 2026)', 'type': 'guide',
  'url': sources[0], 'use': 'Oro fire Eviscerate #26: top-40 poe.ninja route, ascendancy, rotation'},
 {'name': "PoE2DB Oro's Sacrifice (checked 2026-12-25)", 'type': 'database',
  'url': sources[1], 'use': 'Oro req 54 62/44, added fire, Infernal Step grant'},
 {'name': "ExileData Chernobog's Pillar", 'type': 'database',
  'url': sources[3], 'use': 'Chernobog req 61/86 Str, block, fire/chaos resistance'},
 {'name': 'PoE2 Spirit guide (campaign 100 Spirit)', 'type': 'guide',
  'url': sources[6], 'use': 'Spirit skulls 30/30/40, Herald/War Banner 30 each'},
]
have = {s.get('url') for s in k['sources']}
for s in GLOBAL_SOURCES:
    if s['url'] not in have:
        k['sources'].append(s)

P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
t = build['detail']['treeAllocation']
print('builds', len(k['builds']), 'gemIcons', len(k['gemIcons']),
      'tree', t['points'], 'core', t['corePoints'], 'asc', t['ascendancyPoints'],
      'targets', [x['name'] for x in t['targets']])
