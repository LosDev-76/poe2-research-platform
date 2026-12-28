#!/usr/bin/env python3
"""Eviscerate best-build re-audit 2026-12-28 (Jack: research gear + tree again).
Sources: poe.ninja meta Dec 21-26, Definitiv Mobalytics Dec 27, Sloopist 2-Button
Dec 16, carn Maxroll, WGE/Metaroad 1.0.1, poe2db/Mobalytics database bases+tiers.
Fixes: Blood Price helmet (owned, core now), exact rare bases + req levels,
Sisters trio (no Brutality socketed), dead block notables removed, Giant's Blood
endgame-only, Karui definitive, Weapon Set II labelled. Then research_engine export.
"""
import json
from collections import deque
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
b = [x for x in k['builds'] if x['id'] == 'eviscerate-master-at-arms'][0]
d = b['detail']

# ---------- ascendancy: final 4, definitive ----------
d['ascendancyOrder'] = [
 "1. Formative Years -> Pit Fighter (Blood of the Arena) — physical hits cause Blood Loss, kills leech Life back. Pays Blood Price Life costs. Pit Fighter is the choice inside Formative Years, not a separate node.",
 "2. Manifold Master — YES, take it: third weapon set, free Weapon Mastery per set, 20% reduced martial-weapon attribute requirements. Weapon Set I (Eviscerate) mastery Ruin; Weapon Set II (Engage, two Greentusk) mastery Determination; Weapon Set III mastery Pinpoint (placeholder, set stays empty in the 2-button version).",
 "3. Defensive Styles -> Abundance — Life Leech overflows maximum Life, buffer for Blood Price costs.",
 "4. Traditions of Combat -> Karui Artefacts — +200 maximum Life and attacks gain Physical Damage equal to 15% of Life Cost, direct Blood Price synergy. Vaal Artefacts only as temporary rent if Giant's Blood dual swords arrive and Strength is short; swap back to Karui after. Never Maraketh.",
]
d['passivePriorities'] = [
 "Take in order: Guts and Glory, Armed to the Teeth, Overwhelm, Singular Purpose, Combat Prowess, Blood Rush, For Battle, Cruel Methods + jewel socket beside it",
 "Sisters trio (no Brutality support socketed): Solaris' Wrath + Lunaris' Despair + Viridi's Will + Aspect of the Sisters = 45% of damage as extra elemental damage on every Eviscerate; refund the small connecting nodes after Aspect",
 "Defence: Tempered Defences, Prism Guard, Blade Catcher, Polished Iron, Beef for Strength; armour is the defence plan, do not split into evasion or block (no shield = block nodes are dead)",
 "Weapon Set I points: Overwhelm, Singular Purpose, Combat Prowess, For Battle, Heavy Blade. Weapon Set II (Engage) points: Full Counter, Mass Hysteria, Reverberating Parry, For Justice — Parried duration and attack speed only, no damage notables",
 "Giant's Blood LAST and only with a second two-handed sword already owned plus attributes solved (Claymore alone jumps to 177 Strength / 126 Dexterity before discounts) — never at level 51 with one sword",
 "Attributes: level 51 target about 65 Strength / 55 Dexterity, level 65 about 70 / 70, endgame single sword about 95-115 Strength / 90 Dexterity; Dexterity only as needed, rest Strength for Life",
]
b['passive'] = ("Duelist start: Guts and Glory, Armed to the Teeth, two-handed sword damage (Overwhelm, Singular Purpose), "
 "Combat Prowess, Blood Rush, For Battle, Cruel Methods + jewel socket, Sisters trio + Aspect of the Sisters, "
 "Tempered Defences / Prism Guard armour. No block nodes (no shield), Giant's Blood endgame only with second sword. "
 "Derived allocation 123/123 re-audited 2026-12-28, not an author's exact tree.")
d['gaps'] = [g for g in d['gaps'] if 'Ascendancy order' not in g and 'current level' not in g] + [
 "Re-audit 2026-12-28: Blood Price is best helmet now (owned, Blood Magic solves mana, no resistances — fix resistances on other slots); rare helmet or Constricting Command only after Atalui's Bloodletting / mana leech replaces it.",
 "Sisters trio assumes no Brutality support; if Brutality II is ever socketed, elemental extra damage is nullified and Solaris/Lunaris/Viridi points must be refunded.",
 "Weapon-set passive points (24 quest + 6 Manifold = 30 per set) are listed in passivePriorities but not modelled in planner v1 allocation.",
 "Jack confirmed 2026-12-28: Engage locked Weapon Set II works, Eviscerate Weapon Set I, Claymore + two Greentusk equipped, Blood Price owned.",
]
d['keyUniques'] = [
 "Greentusk x2 (Weapon Set II Engage, both hands, required level 10, Strength 11, Dexterity 15) — keeper, core",
 "Blood Price helmet (owned, required level 51, Strength 73) — keeper now: Blood Magic, +180 to +220 maximum Life, attacks gain added Physical Damage equal to Life Cost; no resistances, fix resistances elsewhere. Replace only after Atalui's Bloodletting",
 "No other required unique now — rare physical two-handed sword and rare Life/Armour/resistance gear carry the build; second sword + Giant's Blood endgame, Pragmatism / Pale Sovereign's Demand luxury last",
 "Oro's Sacrifice belongs to the separate fire page, not this physical version",
]
b['gear'] = [
 "Blood Price helmet owned (required level 51) + rare Claymore two-handed sword Weapon Set I, Eviscerate only",
 "Greentusk x2 unique one-handed sword Weapon Set II, Engage only, off hand mandatory",
 "Rare Armour and Evasion gear: maximum Life, elemental resistances capped 75% (Blood Price has none), +2 Level of all Melee Skills gloves and amulet",
]

# ---------- gear rows: exact bases, req, min/good, why/downside/keeper ----------
def row(order, slot, name, req, min_stats, why, downside, icon, src):
    return {"order": order, "slot": slot, "name": name, "req": req, "status": "RECOMMENDED",
            "minStats": min_stats, "why": why, "downside": downside,
            "price": "Check live trade; no current price claimed", "iconUrl": icon, "iconSource": src}
W = "https://www.poe2wiki.net/images/"
rows = [
 row(1, "Helmet", "Blood Price unique Fierce Greathelm (already owned, equip now)", "51, Strength 73",
     "Already owned, no search needed. Good copy: maximum Life at least +200, increased Armour at least 90%. Check your copy tooltip for added Physical Damage from Life Cost roll.",
     "Blood Magic solves mana completely, very high Life and Armour, damage from Life costs; best helmet at this stage, keeper until Atalui's Bloodletting.",
     "Downside: zero resistances and all skills cost Life — resistances must cap on body, boots, rings, belt and runes; keep Life flask ready. Requires Blood of the Arena leech.",
     W+"9/94/Ancestral_Mail_inventory_icon.png", "PoE2 Wiki representative helmet icon"),
 row(2, "Weapon Set I main sword", "Rare Claymore, then Regalia Longsword, then Greatsword two-handed sword", "Claymore 51 (Strength 59, Dexterity 42), Regalia Longsword 58, Greatsword 73",
     "Market search Base Type Claymore, increased Physical Damage at least 110%, increased Attack Speed at least 17%, sort by Physical Damage per Second. Good: 130% increased Physical Damage, 20% increased Attack Speed, plus Level of all Melee Skills at least +3 (item level 55 sword can roll +4). Endgame Greatsword Physical Damage per Second at least 450, good 550, best 650 or more with Level of all Melee Skills.",
     "Eviscerate strikes scale from sword Physical Damage and Melee Skill levels; sword is the whole damage engine. Claymore is not keeper base, upgrade base at 58 and 73.",
     "Downside: Greatsword base attack speed 1.00, attack speed roll matters; elemental or spell damage rolls are wasted, skip them.",
     W+"6/6c/Claymore_inventory_icon.png", "PoE2 Wiki file: Claymore inventory icon.png"),
 row(3, "Weapon Set II Engage", "Greentusk x2 unique Sanctuary Sword (both owned)", "10, Strength 11, Dexterity 15",
     "Already owned both copies. Rolls barely matter; good copy Dexterity at least +15. One main hand, one off hand, Weapon Set II only. Engage locked Weapon Set II, Eviscerate locked Weapon Set I.",
     "Off hand Engage applies Parried, main hand counts as consuming Parried without removing it; one Engage fills Frenzy Charges. Keeper forever.",
     "Downside: Greentusk damage low; never Eviscerate from Weapon Set II.",
     W+"4/4b/Greentusk_inventory_icon.png", "PoE2 Wiki file: Greentusk inventory icon.png"),
 row(4, "Body armour", "Rare Wanderer Armour, then Dastard Armour, then Death Mail", "Wanderer Armour 51, Dastard Armour 65, Death Mail 75",
     "Market search Base Type Wanderer Armour, maximum Life at least +140, two elemental resistances at least +31% each, increased Armour and Evasion at least 60%. Good: maximum Life +180, resistances +36% each. Best: maximum Life +220 or more, Armour also applies to Elemental Damage.",
     "Largest Life, Armour and resistance slot; must carry resistances Blood Price lacks. Keeper until Pragmatism luxury endgame.",
     "Downside: Spirit roll uses a prefix; only buy Spirit if Herald of Blood plus Attrition does not fit.",
     W+"9/94/Ancestral_Mail_inventory_icon.png", "PoE2 Wiki file: Ancestral Mail inventory icon.png"),
 row(5, "Boots", "Rare Goldwork Sabatons, then Bold Sabatons, then Blacksteel Sabatons", "Goldwork Sabatons 51, Bold Sabatons 61, Blacksteel Sabatons 80",
     "Market search increased Movement Speed at least 25%, maximum Life at least +70, one elemental resistance at least +31%. Good: increased Movement Speed 30% (item level 65 or more), maximum Life +100. Best: increased Movement Speed 35% (item level 82), maximum Life +120.",
     "Movement between packs, Life and resistance cap. Replace Wake of Destruction when these beat it without dropping resistances.",
     "Downside: never boots without increased Movement Speed.",
     W+"0/0c/Bronze_Greaves_inventory_icon.png", "PoE2 Wiki file: Bronze Greaves inventory icon.png"),
 row(6, "Gloves", "Rare Captain Gauntlets, then Ornate Gauntlets, then Blacksteel Gauntlets", "Captain Gauntlets 51, Ornate Gauntlets 61, Blacksteel Gauntlets 80",
     "Market search Level of all Melee Skills at least +2, maximum Life at least +70, one elemental resistance at least +31%. Good: maximum Life +100, increased Attack Speed at least 11%, Adds Physical Damage to Attacks. Best: Level of all Melee Skills +2 (natural maximum on gloves) plus flat Physical Damage and resistance.",
     "Melee Skill levels raise Eviscerate and Engage; Entropy Grip +2 already owned is correct until beaten. Keeper slot.",
     "Downside: mana leech not needed while Blood Price equipped; do not pay for it now.",
     W+"4/43/Moulded_Mitts_inventory_icon.png", "PoE2 Wiki file: Moulded Mitts inventory icon.png"),
 row(7, "Amulet", "Rare Stellar Amulet", "24",
     "Market search Base Type Stellar Amulet, Level of all Melee Skills at least +2, maximum Life at least +70. Good: maximum Life +100, Strength or Dexterity at least +20 if attributes short. Best: Level of all Melee Skills +3 (item level 75 or more), maximum Life +120, anoint Frenetic now, Fervour endgame.",
     "Melee Skill levels and attributes; anoint Frenetic early, Fervour (+1 maximum Frenzy Charge) endgame keeper.",
     "Downside: flat Physical Damage to Attacks does not roll on normal rare amulet; do not pay for it.",
     W+"a/a1/Jade_Amulet_inventory_icon.png", "PoE2 Wiki file: Jade Amulet inventory icon.png"),
 row(8, "Ring 1", "Rare Iron Ring or Prismatic Ring", "Iron Ring 1, Prismatic Ring 35",
     "Market search maximum Life at least +70, one elemental resistance at least +31%, Adds Physical Damage to Attacks at least Adds 6 to 12. Good: maximum Life +100, resistance +36%. Best: maximum Life +120, Chaos Resistance at least +20%.",
     "Life, resistance cap (Blood Price has none), flat Physical Damage scales every strike.",
     "Downside: critical rolls do not roll on normal rare ring; do not pay for them.",
     W+"3/3e/Iron_Ring_inventory_icon.png", "PoE2 Wiki file: Iron Ring inventory icon.png"),
 row(9, "Ring 2", "Rare Iron Ring or Amethyst Ring", "Iron Ring 1, Amethyst Ring 20",
     "Market search maximum Life at least +70, one elemental resistance at least +31%, Strength or Dexterity if attributes short. Good: maximum Life +100, Adds Physical Damage to Attacks. Best: maximum Life +120 plus flat Physical Damage and Chaos Resistance.",
     "Second resistance and attribute repair slot; mana leech ring NOT needed while Blood Price equipped.",
     "Downside: only buy mana leech here after Blood Price is replaced.",
     W+"3/3e/Iron_Ring_inventory_icon.png", "PoE2 Wiki file: Iron Ring inventory icon.png"),
 row(10, "Belt", "Rare Plate Belt, then Heavy Belt", "Plate Belt 24, Heavy Belt 50",
     "Market search maximum Life at least +100, two elemental resistances at least +31% each, Charm Slots at least 2 shown on exact belt. Good: maximum Life +140, Strength at least +20. Best: maximum Life +170, resistances +41% or more.",
     "Life, resistances, charm slots, Strength for Giant's Blood later.",
     "Downside: Charm Slots depend on exact belt and item level; check listing before buying.",
     W+"6/69/Plate_Belt_inventory_icon.png", "PoE2 Wiki file: Plate Belt inventory icon.png"),
 row(11, "Jewels", "Rare Ruby and Emerald jewels, Heart of the Well endgame", "20",
     "Market search increased Damage with Swords at least 9%, increased Global Physical Damage at least 8%, increased Attack Speed at least 2% (Emerald only), increased Critical Damage Bonus at least 12%. Minimum three useful modifiers, good four. Best: Heart of the Well with Gain 1 Rage on Melee Hit.",
     "First socket beside Cruel Methods; sword and physical damage scaling after core gear. Two to three sockets endgame.",
     "Downside: no maximum Life and no Critical Hit Chance on basic jewels in 1.0; do not search for them.",
     W+"3/3d/Sapphire_inventory_icon.png", "PoE2 Wiki file: Sapphire inventory icon.png"),
 row(12, "Flask and charms", "Transcendent Life Flask now, Ultimate Life Flask at 60, Thawing Charm, Stone Charm", "Transcendent Life Flask 50, Ultimate Life Flask 60, Thawing Charm 12, Stone Charm 8",
     "Market search Gains Charges per Second or reduced Charges per use. Transcendent Life Flask at least 840 Life over 4 seconds now; Ultimate Life Flask 920 Life over 3 seconds at level 60. No mana flask needed while Blood Price equipped.",
     "Life flask pays Blood Price costs between packs; freeze and stun charms.",
     "Downside: resistance charms never replace gear resistances.",
     W+"c/c4/Ultimate_Life_Flask_inventory_icon.png", "PoE2 Wiki file: Ultimate Life Flask inventory icon.png"),
]
rows += [
 row(13, "Endgame twin swords (Giant's Blood)", "Two rare Greatsword two-handed swords, one each hand Weapon Set I", "73 each, Strength 114 Dexterity 41 before Giant's Blood triple and Manifold/Vaal discounts",
     "Market search Base Type Greatsword, Level of all Melee Skills at least +4 on BOTH swords, increased Physical Damage at least 130%, increased Attack Speed at least 17%, sort Physical Damage per Second. Good Physical Damage per Second 550 or more each. Best 650 or more, Level of all Melee Skills +5 (item level 81), maximum Life or Leech of Physical Attack Damage as Mana if Blood Price replaced.",
     "Both swords hit separately in every Eviscerate strike, biggest endgame damage jump; only worth Giant's Blood when both roll Melee Skill levels. Keeper endgame weapons.",
     "Downside: Giant's Blood triples weapon attribute requirements and halves Life from Strength; do not allocate before second sword owned and Strength about 171 or more with Manifold plus Vaal discounts, then swap Traditions back to Karui when attributes allow.",
     W+"6/6c/Claymore_inventory_icon.png", "PoE2 Wiki representative two-handed sword icon"),
 row(14, "Endgame helmet", "Constricting Command unique Viper Cap with Surrounded tree, or rare Gladiatorial Helm", "Constricting Command 38 Dexterity 54, Gladiatorial Helm 80",
     "Only after Atalui's Bloodletting or mana leech replaces Blood Price. Market search Name Constricting Command, Require 4 fewer enemies to be Surrounded roll only, maximum Life at least +100. Rare alternative Base Type Gladiatorial Helm, maximum Life at least +140, two elemental resistances at least +36%, increased Armour and Evasion at least 60%.",
     "Constricting Command 4-fewer roll makes one enemy count as Surrounded, Surrounded damage works on bosses; rare helmet is tankier simple keeper.",
     "Downside: Constricting Command is Evasion base, no Armour or resistances, does nothing for mana; never drop Blood Price before mana solution is bought and tested.",
     W+"0/0f/Closed_Helm_inventory_icon.png", "PoE2 Wiki representative helmet icon"),
 row(15, "Endgame body armour", "Pragmatism unique Maji Platemail, or rare Death Mail / Thane Mail", "Pragmatism 65 Strength 67 Dexterity 67, Death Mail 75, Thane Mail 80",
     "Market search Name Pragmatism, increased Armour and Evasion at least 230%, all Elemental Resistances at least +15%, Charm Slots at least 2. Rare keeper Base Type Death Mail, maximum Life at least +200, two elemental resistances at least +36%, increased Armour and Evasion at least 80%.",
     "Pragmatism gives permanent Wildwood Empowerment charm bonuses plus resistances; rare Death Mail keeps maximum Life and normal charms, better value first.",
     "Downside: Pragmatism has no maximum Life roll, charms cannot be used normally, expensive; luxury after twin swords.",
     W+"9/94/Ancestral_Mail_inventory_icon.png", "PoE2 Wiki file: Ancestral Mail inventory icon.png"),
 row(16, "Endgame amulet and gloves", "Rare Stellar Amulet +3 Melee and rare Blacksteel Gauntlets +2 Melee", "Stellar Amulet 24 (item level 75 for +3), Blacksteel Gauntlets 80",
     "Market search amulet Level of all Melee Skills at least +3, maximum Life at least +100, anoint Fervour for +1 maximum Frenzy Charge. Gloves Level of all Melee Skills at least +2, maximum Life at least +100, Adds Physical Damage to Attacks, one elemental resistance at least +36%.",
     "Total Melee Skill levels from amulet, gloves and both swords is the endgame multiplier; Fervour fourth Frenzy Charge is about 42% more damage per Eviscerate when filled (Engage twice or charge support). Keeper.",
     "Downside: fourth charge needs Engage twice below perfect charge generation; Fervour anoint expensive, Frenetic until then.",
     W+"a/a1/Jade_Amulet_inventory_icon.png", "PoE2 Wiki file: Jade Amulet inventory icon.png"),
 row(17, "Endgame jewels", "Heart of the Well and Pale Sovereign's Demand unique jewels", "20",
     "Market search Name Heart of the Well, Gain 1 Rage on Melee Hit modifier required, plus increased Attack Speed or damage as extra. Pale Sovereign's Demand cheapest good copy after twin swords; check exact modifiers on listing before buying.",
     "Heart of the Well Rage on hit sustains Rage system; Pale Sovereign's Demand was on 46% of level 95 or more Master at Arms characters in December 22 poe.ninja reading. Keeper endgame.",
     "Downside: both expensive, buy late; a rare Ruby with sword damage, physical damage and attack speed is correct until then.",
     W+"3/3d/Sapphire_inventory_icon.png", "PoE2 Wiki representative jewel icon"),
 row(18, "Endgame belt luxury", "Headhunter for mapping or Mageblood for bossing, rare Heavy Belt until then", "Check exact listing required level",
     "Only after twin swords, +3 amulet, resistances and Life finished. Rare keeper until then: maximum Life at least +140, two elemental resistances at least +36%, Strength at least +25, Charm Slots at least 2.",
     "Headhunter steals rare monster modifiers for juiced mapping, Mageblood makes flask modifiers permanent for bossing; neither is build-enabling.",
     "Downside: extreme price, zero value while core gear unfinished; no current price claimed, check live trade before any buy.",
     W+"6/69/Plate_Belt_inventory_icon.png", "PoE2 Wiki file: Plate Belt inventory icon.png"),
]
d['endgameGearGuide']['rows'] = rows
d['endgameGearGuide']['note'] = ("Re-audited 2026-12-28 (poe.ninja meta, Definitiv Dec 27, Sloopist 2-Button, poe2db/Mobalytics database). "
 "Blood Price owned is best helmet now; whole set must cap Fire/Cold/Lightning Resistance 75% without helmet resistances: "
 "body two resistances, boots one, each ring one, belt two, gloves one = eight resistance lines at +31% covers the map penalty. "
 "Minimum and good numbers are derived shopping floors, labelled derived. No live price claimed.")
d['endgameGearGuide']['current'] = ("Jack 2026-12-28: Claymore Weapon Set I and two Greentusk Weapon Set II equipped, Engage lock fixed and working, "
 "Blood Price owned equip now, Herald of Blood on. Next buys in order: body armour resistances, boots, +2 Melee amulet, rings, belt.")
d['gearBySlot'] = [{"slot": r["slot"], "budgetOption": r["name"], "endgameOption": r["minStats"],
                    "priorities": r["why"], "iconUrl": r["iconUrl"], "iconSource": r["iconSource"]} for r in rows]
# gear progression stages reuse rows
stages = d['gearProgression']['stages']
stages[0]['rows'] = [{k2: r[k2] for k2 in ('slot','name','req','minStats','iconUrl','iconSource')} for r in rows[:4]]
stages[1]['rows'] = [{k2: r[k2] for k2 in ('slot','name','req','minStats','iconUrl','iconSource')} for r in rows[4:8]]
stages[2]['rows'] = [{k2: r[k2] for k2 in ('slot','name','req','minStats','iconUrl','iconSource')} for r in rows[8:]]
stages[2]['stage'] = "Stage 3 · Endgame 66-90 + Giant's Blood twin swords"
stages[2]['note'] = "Upgrade order: Greatsword 73, +3 amulet item level 75, second Greatsword with Melee Skill levels, Giant's Blood only then, Fervour anoint, Heart of the Well, Pragmatism / Pale Sovereign's Demand / Headhunter luxury last. No live price claimed."
d['budgetUpgrades'] = [
 "1. Equip Blood Price now (owned) and cap resistances on body armour, boots, rings, belt — helmet gives none",
 "2. Rare Claymore upgrade sorted by Physical Damage per Second, then Regalia Longsword at 58, Greatsword at 73, Level of all Melee Skills on sword",
 "3. Amulet Level of all Melee Skills +2 and keep +2 gloves; anoint Frenetic, Fervour endgame",
 "4. Cruel Methods jewel socket, Ruby/Emerald jewels, Heart of the Well later",
 "5. Second two-handed sword + Giant's Blood only when attributes solved; Pragmatism and Pale Sovereign's Demand luxury last",
]
d['verification'] = ("Re-audited 2026-12-28 patch 1.0.1: poe.ninja Master at Arms 22.7% ladder Dec 26, 81% Eviscerate, Greentusk 83-87%; "
 "Definitiv Mobalytics Dec 27; Sloopist 2-Button Dec 16; carn Maxroll; WGE/Metaroad 1.0.1; poe2db/Mobalytics database bases and modifier tiers. "
 "Blood Price best helmet now, Sisters trio valid only without Brutality, block notables dead without shield, Giant's Blood endgame only. "
 "Minimum gear numbers derived shopping floors, no live price claimed.")

# ---------- tree rebuild ----------
payload = ""
for i in range(1, 40):
    f = ROOT / "assets" / f"tree-{i}.js"
    if not f.exists(): break
    payload += json.loads(f.read_text(encoding='utf-8').split(".push(", 1)[1].rstrip(");\n"))
tree = json.loads(payload); N = tree["nodes"]
adj = [[] for _ in N]
for a, bb in tree["edges"]: adj[a].append(bb); adj[bb].append(a)
by_id = {n[0]: i for i, n in enumerate(N)}
cls = {c["name"]: c for c in tree["classes"]}
ci = cls["Duelist"]["index"]
root = next(i for i, n in enumerate(N) if n[3] == 4 and ci in n[7])
def path(allocated, target):
    prev = {root: -1}; q = deque([root] + list(allocated))
    for s in allocated: prev.setdefault(s, -1)
    while q:
        cur = q.popleft()
        if cur == target:
            out = []
            while cur != -1 and cur not in allocated and cur != root:
                out.append(cur); cur = prev[cur]
            return out[::-1]
        for nb in adj[cur]:
            if nb not in prev and N[nb][6] < 0 and N[nb][3] != 6:
                prev[nb] = cur; q.append(nb)
    return None
# (name, node id, role, why) priority order; variant notables by id
targets = [
 ("Guts and Glory", 44605, "core", "attack damage + damage after kill, Duelist start"),
 ("Armed to the Teeth", 41210, "core", "melee damage + area with two-handed weapon"),
 ("Overwhelm", 25513, "core", "25% increased Damage with Two Handed Weapons (Weapon Set I points)"),
 ("Singular Purpose", 52392, "core", "40% increased Damage with Two Handed Weapons (Weapon Set I points)"),
 ("Combat Prowess", 24753, "core", "12% Skill Speed after consuming a Frenzy Charge (Weapon Set I points)"),
 ("Blood Rush", 39083, "core", "skill speed + mana costs converted to Life, Blood Price synergy"),
 ("For Battle", 44424, "core", "Onslaught on killing blow with Boosted Skills, Vampirism feeds it"),
 ("Cruel Methods", 42981, "core", "physical damage + Armour Break, best jewel socket beside it"),
 ("Tempered Defences", 18157, "core", "Armour + Armour also applies to Elemental Damage"),
 ("Heavy Weaponry", 41512, "core", "melee damage +15 Strength, early attribute help"),
 ("Solaris' Wrath", 29530, "core", "15% damage as extra Fire after consuming Frenzy Charge (Sisters trio)"),
 ("Lunaris' Despair", 53835, "core", "15% damage as extra Cold after consuming Frenzy Charge (Sisters trio)"),
 ("Viridi's Will", 24344, "core", "15% damage as extra Lightning after consuming Frenzy Charge (Sisters trio)"),
 ("Aspect of the Sisters", 48549, "core", "hidden Sisters node, refund small connecting nodes after taking it"),
 ("Prism Guard", 62034, "core", "30% of Armour also applies to Elemental Damage"),
 ("Blade Catcher", 17029, "core", "defend with 200% Armour against critical hits +15 Strength"),
 ("Beef", 25482, "core", "+25 Strength for sword and Giant's Blood math"),
 ("Polished Iron", 27950, "core", "Armour and stun threshold"),
 ("The Frenzied Bear", 34543, "extra", "damage and skill speed after consuming a Frenzy Charge"),
 ("Heavy Blade", 27290, "extra", "sword area per recent kill, clear (Weapon Set I points)"),
 ("Light on your Feet", 55131, "extra", "Maim and Hinder immunity"),
 ("Gem Enthusiast", 32976, "extra", "endgame Life and movement speed from support gem colours"),
 ("Giant's Blood", 32349, "optional", "second two-handed sword, endgame only with sword owned and attributes solved"),
]
allocated, order, taken = set(), [], []
for name, nid, role, why in targets:
    cand = by_id[nid]
    p = [] if cand in allocated else path(allocated, cand)
    if p is None: continue
    cost = len([x for x in p if x not in allocated])
    if len(allocated) + cost > 123:
        print("skip over budget", name, cost, len(allocated)); continue
    for x in p:
        if x not in allocated: allocated.add(x); order.append(x)
    taken.append({"name": name, "id": nid, "role": role, "why": f"{name}: {why}",
                  **({"note": "Endgame only: tripled martial-weapon attribute requirements, halves Life from Strength. Do not allocate at level 51 with one sword."} if name == "Giant's Blood" else {"note": "Extra: take after core notables, first refund candidate if points are short."} if role != "core" else {})})
# jewel socket nearest Cruel Methods
cm = by_id[42981]
sockets = [i for i, n in enumerate(N) if n[3] == 3 and n[6] < 0]
best = min(sockets, key=lambda i: len(path(allocated, i) or [9]*99))
p = path(allocated, best)
if p and len(allocated) + len(p) <= 123:
    for x in p:
        if x not in allocated: allocated.add(x); order.append(x)
    taken.append({"name": "[Jewel] Socket", "id": N[best][0], "role": "core",
                  "why": "Jewel socket beside Cruel Methods: Ruby/Emerald now, Heart of the Well endgame"})
core_len = min(len(order), 81)
# fill to 123 with nearest useful small nodes (life/armour/damage/strength/dexterity)
useful = ("maximum Life", "Armour", "Physical Damage", "Attack Damage", "Melee Damage", "Strength", "Dexterity", "Attack Speed", "Skill Speed")
while len(order) < 123:
    frontier = []
    for a in allocated:
        for nb in adj[a]:
            if nb not in allocated and N[nb][6] < 0 and N[nb][3] in (0, 1, 3):
                score = sum(1 for u in useful if u in (N[nb][5] or ""))
                frontier.append((-score, nb))
    if not frontier: break
    frontier.sort(); nb = frontier[0][1]
    allocated.add(nb); order.append(nb)
ids = [N[i][0] for i in order]
ta = d['treeAllocation']
ta.update({"nodeIds": ids, "coreNodeIds": ids[:core_len], "corePoints": core_len,
           "targets": taken, "points": len(ids),
           "stages": {"leveling": ids[:40], "core": ids[:core_len], "earlyMaps": ids[:core_len], "endgame": ids},
           "basis": "derived-from-priorities", "confidence": "medium",
           "source": "Re-audited 2026-12-28: meta notables (Sisters trio, Blood Rush, For Battle, Cruel Methods + jewel) auto-pathed on GGG tree; dead block notables removed, Giant's Blood optional endgame. Not an author exact tree. Weapon-set points listed in passivePriorities, not modelled in planner v1.",
           "gaps": ["Derived tree, not author-exact; weapon-set points (30 per set) listed in text, not allocated in planner v1",
                    "Giant's Blood optional endgame only, second sword + attributes first; block nodes removed, no shield"],
           "attributeNote": "Level 51 about 65 Strength / 55 Dexterity, level 65 about 70 / 70, endgame single sword 95-115 Strength / 90 Dexterity. Giant's Blood Claymore needs 177 Strength / 126 Dexterity before Manifold and Vaal discounts.",
           "note": f"123/123 passive, core {core_len}, ascendancy 8/8 Master at Arms (Manifold Master taken). Engage Weapon Set II, Eviscerate Weapon Set I."})
ta['ascendancyTargets'] = [
 {"name": "Formative Years", "id": 30726, "why": "Formative Years -> Pit Fighter (Blood of the Arena): Blood Loss + Life leech pays Blood Price costs"},
 {"name": "Manifold Master", "id": 50042, "why": "Manifold Master: third weapon set + Weapon Mastery per set (Set I Ruin, Weapon Set II Engage Determination, Set III Pinpoint) + 20% reduced weapon requirements"},
 {"name": "Defensive Styles", "id": 57008, "why": "Defensive Styles -> Abundance: Life Leech overflows maximum Life"},
 {"name": "Traditions of Combat", "id": 34566, "why": "Traditions of Combat -> Karui Artefacts: +200 maximum Life + Physical Damage from Life Cost, Blood Price synergy. Vaal only temporary Giant's Blood rent"},
]
P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + "\n", encoding='utf-8')
print(f"eviscerate best re-audit: tree {len(ids)}/123 core {core_len}, targets {[t['name'] for t in taken]}")
