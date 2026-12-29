#!/usr/bin/env python3
"""Add Gemling Cold Eviscerate build #32 (idempotent; NO PUSH).

Jack asked 2026-12-29: Mercenary Gemling Legionnaire Eviscerate cold build,
full guide page + respec checklist from his level 40 Oil Grenade Gemling.
Researched 2026-12-29: poe2db.tw (Eviscerate, Agnar, Gemling Legionnaire,
supports), Mobalytics database (Agnar/Greentusk), poe.ninja ladder
(level 97-99 Gemling Eviscerate, cold variant Herald of Ice + Ice Bite II,
e.g. SpinToWinGeogin level 97, POISTAJA SSF level 98). Archetype proven on
ladder; Jack's exact Agnar variant labelled derived/untested in his hands
with pack-kill checkpoints. Prices checked 2026-12-29: Agnar about
2.8 Divine Orb (sources ranged 2.12-2.96, rising, NOT cheap), Greentusk
about 5-10 Exalted Orbs each. Tree reuses Eviscerate Master at Arms
allocation (Mercenary/Duelist share South Strength/Dexterity start, same
start nodes) with Gemling ascendancy nodes from Oil Grenade Gemling;
derived, not author-exact. Then: python3 research_engine.py export + tests.
"""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
GI = k['gemIcons']

REP = {
    'Ice Bite II': 'Ice Bite I',
    'Cold Mastery': 'Cold Attunement',
    'Cowled Helm': 'Blood Price',
    'Closed Helm': 'Blood Price',
    'Soldier Helm': 'Blood Price',
    'Knight Armour': 'Dastard Armour',
    'Doubled Gauntlets': 'Entropy Grip',
    'Stacked Sabatons': 'Blood Price',
    'Ornate Belt': 'Heavy Belt',
    'Stone Charm': 'Blood Price',
    'Thawing Charm': 'Blood Price',
    'Fangs of Agnar': 'Agnar',
    'Virtuous Barrier': 'Herald of Ice',
    'Mark of Siphoning II': 'Freezing Mark',
}
# Stacked Sabatons real wiki file (used as representative before)
if 'Stacked Sabatons' not in GI:
    GI['Stacked Sabatons'] = {
        'iconUrl': 'https://www.poe2wiki.net/images/f/fb/Stacked_Sabatons_inventory_icon.png',
        'iconSource': 'PoE2 Wiki file: Stacked Sabatons inventory icon.png'}
for name, rep in REP.items():
    if name not in GI and rep in GI:
        GI[name] = {'iconUrl': GI[rep]['iconUrl'],
                    'iconSource': f'PoE2 Wiki representative art; {name} icon not in verified set yet'}

def icon(name):
    e = GI[name]
    return {'iconUrl': e['iconUrl'], 'iconSource': e['iconSource']}

src = next(b for b in k['builds'] if b['id'] == 'eviscerate-master-at-arms')
oil = next(b for b in k['builds'] if b['id'] == 'oil-grenade-gemling')
b = copy.deepcopy(src)
d = b['detail']

SOURCES = [
    {'creator': 'PoE2DB (checked 2026-12-29)',
     'title': 'Eviscerate skill gem: sword only, tier 11, Frenzy Charge strikes',
     'url': 'https://poe2db.tw/us/Eviscerate'},
    {'creator': 'PoE2DB (checked 2026-12-29)',
     'title': 'Gemling Legionnaire ascendancy 1.0.1: Essence of Virtue, Advanced Thaumaturgy, Implanted Gems, Gem Studded',
     'url': 'https://poe2db.tw/us/Gemling_Legionnaire'},
    {'creator': 'PoE2DB (checked 2026-12-29)',
     'title': 'Two Hand Swords: Agnar Vampiric Longsword modifiers and requirements',
     'url': 'https://poe2db.tw/us/Two_Hand_Swords'},
    {'creator': 'Mobalytics database (checked 2026-12-29)',
     'title': 'Uniques database: Agnar required level 9, added Cold Damage per Player Level',
     'url': 'https://mobalytics.gg/poe-2/database/uniques'},
    {'creator': 'poe.ninja ladder (checked 2026-12-29)',
     'title': 'SpinToWinGeogin level 97 Gemling Eviscerate cold variant: Herald of Ice, Ice Bite II, Elemental Armament II',
     'url': 'https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/Geogin-3951/SpinToWinGeogin'},
    {'creator': 'poe.ninja ladder SSF (checked 2026-12-29)',
     'title': 'POISTAJA level 98 SSF Gemling Eviscerate: Herald of Ice, Freezing Mark, Cold Mastery',
     'url': 'https://poe.ninja/poe2/builds/conquerorsofwraeclastssf/character/jekzZ-5147/POISTAJA'},
    {'creator': 'Price check 2026-12-29 (poe2economy / poe.ninja asking)',
     'title': 'Agnar about 2.8 Divine Orb, Greentusk about 5-10 Exalted Orbs; check live trade before buying',
     'url': 'https://poe2economy.com/economy/conquerors-of-wraeclast/agnar/'},
]

b.update({
    'id': 'gemling-cold-eviscerate',
    'name': 'Gemling Cold Eviscerate — Agnar Freeze Shatter',
    'class': 'Mercenary', 'ascendancy': 'Gemling Legionnaire',
    'tier': 'B', 'difficulty': 'Medium', 'budget': 'Medium',
    'mainSkill': 'Eviscerate', 'mapping': 5, 'bossing': 3,
    'confidence': 'medium',
    'creator': 'DERIVED for Jack (researched 2026-12-29; Gemling Eviscerate proven level 97-99 on poe.ninja, exact Agnar cold variant untested in Jack hands)',
    'kind': 'ai-analysis', 'version': '1.0.1',
    'summary': ('Mercenary Gemling Legionnaire cold Eviscerate. Weapon Set I: Agnar Vampiric Longsword '
                '(required level 9, Strength 14, Dexterity 11; added Cold Damage per Player Level, penetrate 50% '
                'Cold Resistance against Frozen enemies, Life Leech from Cold and Physical). Weapon Set II: '
                'Greentusk x2, Engage gem level 16 stop = 3 Frenzy Charges. Map loop TWO buttons: Engage -> '
                'Eviscerate. Eviscerate supports Elemental Armament II, Ice Bite II, Close Combat II, Cold '
                'Attunement, Heightened Charges. Aura 90/100 Spirit: Herald of Ice + Wind Dancer + War Banner. '
                'Ascendancy Essence of Virtue -> Advanced Thaumaturgy -> Implanted Gems (Bolstering Implants, '
                '+2 Strength-requirement skills: Eviscerate + Engage) -> Gem Studded (blue support gems most '
                'numerous 7 blue / 5 green / 4 red, skills 30% less cost). Respec from level 40 Oil Grenade: '
                'keep armour and jewellery if Life and resistances good, buy only Agnar (about 2.8 Divine Orb '
                'checked 2026-12-29, NOT cheap) + 1-2 Greentusk (about 5-10 Exalted Orbs each) first, test '
                'level 41, then fill gaps. No flat Fire or Lightning Damage on gear (Cold Attunement penalty); '
                'flat Cold and flat Physical Damage good. Freezing Mark boss optional only.'),
    'strengths': [
        'True 2-button map loop: Engage fills 3 Frenzy Charges, Eviscerate teleports and strikes, kills extend the same press',
        'Agnar added Cold Damage grows every level: top roll 164 to 287 at level 41, 320 to 560 at level 80, no weapon upgrade needed for a long time',
        'Gemling power: Bolstering Implants +2 levels Eviscerate and Engage, Advanced Thaumaturgy quality up to 10% chance Frenzy Charges not removed, Virtuous Barrier defence',
        'Freeze plus Herald of Ice shatter explosions clear packs; Agnar penetrates 50% Cold Resistance against Frozen enemies',
        'Mercenary and Duelist share the same South Strength/Dexterity tree start, sword nodes and Giant Blood distance 18 points are the same',
        'Keep Oil Grenade armour and jewellery at swap: only Agnar + Greentusk to buy first',
    ],
    'weaknesses': [
        'DERIVED / UNTESTED in Jack hands: ladder Gemling Eviscerate proven, exact Agnar cold variant must pass level 41/55/66/80 pack checkpoints',
        'Agnar is NOT cheap: about 2.8 Divine Orb checked 2026-12-29 and rising; do not buy a second Agnar before the first test passes',
        'Boss freeze not guaranteed: Agnar cold penetration and Ice Bite II turn off when boss does not freeze, boss slower than physical Duelist',
        'Cold Attunement: 50% less Fire and Lightning Damage, flat Fire/Lightning gear and Sisters fire/lightning lines lose half value',
        'Only 2 weapon sets (no Manifold Master): no third warcry set, no Duelist weapon masteries, no weapon requirement reduction',
        'Intelligence pressure: Herald of Ice needs equal Dexterity and Intelligence, blue supports add Intelligence requirement; keep Herald gem level where Intelligence passes',
        'GPU: Herald of Ice shatter explosions heavier than physical Eviscerate, still lighter than Oil Grenade burning ground on GTX 1660 SUPER; test temperature at level 41',
    ],
    'skills': ['Eviscerate', 'Engage', 'Herald of Ice', 'Wind Dancer', 'War Banner',
               'Freezing Mark (boss optional)', 'Fangs of Agnar (granted by Agnar, optional)'],
    'supports': ('Eviscerate: Elemental Armament II, Ice Bite II, Close Combat II, Cold Attunement, '
                 'Heightened Charges. Engage: Rapid Attacks II, Ancestral Call II, Charge Profusion II, '
                 'Ancestral Advantage. Herald of Ice: Magnified Area II, Elemental Armament II, Cold Mastery. '
                 'Wind Dancer: Maim, Magnified Area II. War Banner: Prolonged Duration II, Magnified Area II.'),
    'gear': ['Agnar Vampiric Longsword Weapon Set I (required level 9)',
             'Greentusk x2 Weapon Set II Engage set (required level 10)',
             'Keep Oil Grenade armour/jewellery first: Belly of the Beast, Cowled Helm, Stellar Amulet, '
             'Doubled Gauntlets, Stacked Sabatons, Ornate Belt, Prismatic Ring',
             'Later Knight Armour required level 45, Dastard Armour required level 65, '
             'Closed Helm required level 45, Soldier Helm required level 51'],
    'passive': ('Mercenary start (same South Strength/Dexterity start as Duelist): Guts and Glory, Armed to '
                'the Teeth, Unwavering Stance, sword/attack/cold damage, Combat Prowess, For Battle, '
                'Cruel Methods jewel socket, Life/Armour/Evasion/Stun Threshold, Giant Blood OPTIONAL '
                'endgame only for second sword. Derived allocation 123/123 reused from Eviscerate Master '
                'at Arms tree, not author-exact.'),
    'tags': ['derived', 'cold', 'eviscerate', 'gemling', 'agnar', 'freeze'],
    'verification': ('Researched 2026-12-29 from poe2db.tw, Mobalytics database and poe.ninja ladder '
                     '(level 97-99 Gemling Eviscerate, cold variant Herald of Ice + Ice Bite II). Mechanics '
                     'checked: Eviscerate sword only tier 11 unlock level 41, Engage gem 16 = 3 Frenzy Charges, '
                     'Agnar added cold per level and 50% cold penetration against Frozen, Gemling nodes current '
                     '1.0.1 (Crystalline Potential removed), support colours blue most numerous. Prices checked '
                     '2026-12-29: Agnar about 2.8 Divine Orb (sources 2.12-2.96), Greentusk about 5-10 Exalted '
                     'Orbs; check live trade and listing age before buying. Exact Agnar variant derived/untested '
                     'for Jack, pack checkpoints inside.'),
    'sources': [s['url'] for s in SOURCES],
    'progression': {
        'leveling': ['From start: Permafrost Bolts + Fragmentation Rounds or Charged Slash sword, Herald of Ice from level 10 if Intelligence passes',
                     'Level 41 swap: Agnar + Greentusk, Engage -> Eviscerate, pack one press test'],
        'earlyMaps': ['Level 55/66 checkpoints: Engage gem 16, Eviscerate quality, resistances capped, Life targets inside',
                      'Knight Armour level 45, Closed Helm level 45, Soldier Helm level 51 if gaps'],
        'endgame': ['Level 80+: Dastard Armour, Eviscerate 20% quality, Cold Mastery Herald, optional Giant Blood second sword test',
                    'Dual Agnar only after single Agnar test passes and price checked live'],
        'kind': 'ai-analysis',
        'note': 'Derived variant with pass/fail checkpoints at level 41/55/66/80; revert to Oil Grenade gear if test fails, do not sell it first.',
    },
})

d['basis'] = 'original-derived'
d['confidence'] = 'medium'
d['verification'] = b['verification']
d['sources'] = SOURCES
d['ascendancyOrder'] = [
    '1. Essence of Virtue (2 points) — grants Virtuous Barrier: gemstone Motes build defence over time, lose a Mote when Hit. Gateway to the next two nodes.',
    '2. Advanced Thaumaturgy (2 more points) — Gem Quality grants Socketed Skills an additional effect. Eviscerate at 20% quality: up to 10% chance to not remove Frenzy Charges but still count as consuming them, sometimes Eviscerate twice from one Engage.',
    '3. Implanted Gems -> Bolstering Implants (2 more points) — +2 to Level of all Skills with a Strength requirement. Eviscerate needs Strength and Dexterity, Engage needs Strength, so both get +2. Engage reaches 3 Frenzy Charges at effective level 16 earlier. Do NOT pick Motoric Implants: Herald of Ice +2 is worth less than Engage breakpoint.',
    '4. Gem Studded (2 more points, total 8) — for each colour of Socketed Support Gem that is most numerous gain the bonus. Counted final supports: 7 blue / 5 green / 4 red, blue most numerous = Skills have 30% less cost. Red bonus (no Critical Damage Bonus taken) does NOT apply with this support set; do not plan around it. Recount if you change supports.',
    'Old node warning: Crystalline Potential is REMOVED in current game. If a guide shows it, that guide is old.',
]
d['passivePriorities'] = [
    'Take in order: Guts and Glory, Armed to the Teeth, Unwavering Stance (4 points via 3 attribute nodes — Cannot be Light Stunned, Engage/Eviscerate not interrupted; downside Sprinting speed bonus halved, Heavy Stun and boss knockback still possible, keep Stone Charm)',
    'Then sword / attack / melee damage, Combat Prowess (Skill Speed after consuming Frenzy Charge), For Battle, Cruel Methods + jewel socket beside it (cold/melee/attack jewel, minimum three useful modifiers)',
    'Life / Armour / Evasion / Stun Threshold / resistances next — defence must work on BOTH weapon sets, Engage set swaps constantly. Tempered Defences and Prism Guard: Armour also applies to Elemental Damage.',
    'Cold and elemental damage, freeze buildup, Critical Hit Chance and Critical Damage Bonus after defence. Lunaris Despair extra Cold after Frenzy Charge is full value; Solaris Wrath extra Fire and Viridi Will extra Lightning lose half value from Cold Attunement, take Sisters trio late only.',
    'Attribute ladder: Eviscerate gem 11 at character 41 needs 41 Strength / 41 Dexterity; gem 16 at character 66 needs about 64/64; gem 20 at character 90 needs 86 Strength / 86 Dexterity. Engage gem 16 needs 64 Strength / 64 Dexterity before Bolstering Implants +2. Herald of Ice gem 11 needs 41 Dexterity / 41 Intelligence, gem 13 needs 51/51, gem 15 needs 62/62 — level Herald only where Intelligence passes, never force gem 20 (86 Intelligence).',
    'Support attribute requirements stack +5 each: about +20 Strength, +25 Dexterity, +35 Intelligence from final supports. Intelligence 41+ from Oil Grenade Tornado plan covers the start; add Intelligence on amulet/ring if Herald level stops.',
    'Giant Blood OPTIONAL endgame only: 18 points from Mercenary start, triples martial weapon attribute requirements, halves Life from Strength. Dual Agnar requirement becomes 42 Strength / 33 Dexterity per sword, easy, but second Agnar costs about 2.8 Divine Orb again. Test single Agnar first, Giant Blood at level 80+ only.',
    'Avoid: grenade, crossbow, projectile, fire ignite and burning ground nodes from Oil Grenade tree — refund them. Pure bleed and armour-break nodes low value, physical part is only part of the hit.',
]
d['keyUniques'] = [
    'Agnar Vampiric Longsword Weapon Set I (required level 9, Strength 14, Dexterity 11) — buy FIRST, about 2.8 Divine Orb checked 2026-12-29, NOT cheap, price rising. Search: Added Cold Damage per Player Level roll high first (top 4 to 7), Life Leech 10% or higher second, Critical Hit Chance roll third. Screenshot candidate and listing age before paying.',
    'Greentusk Sanctuary Sword x2 Weapon Set II (required level 10, Strength 11, Dexterity 15) — about 5-10 Exalted Orbs each checked 2026-12-29, cheapest copies, rolls barely matter. One off-hand copy minimum to start, second main-hand copy makes Engage fill charges in one press.',
    'Belly of the Beast body armour (required level 33) — KEEP if already owned from Oil Grenade and Life roll good. Do not buy new before level 41 test; Knight Armour level 45 and Dastard Armour level 65 are the later rare path.',
    'No other unique required. Entropy Grip, Blood Price, Kaom Heart and Benevolence are Duelist pieces, do NOT move them to this Mercenary.',
]
d['rotation'] = [
    'Map pack TWO buttons: Engage once (3 Frenzy Charges fill, Greentusk set auto swap) -> Eviscerate once (Agnar set auto swap, teleport strikes, kills add strikes and radius). Next pack repeat.',
    'Rare: Engage -> Eviscerate, target 1-2 cycles. War Banner only if Glory already full, place before Engage, fight inside banner. Never War Banner every pack.',
    'Boss simple: Engage -> Eviscerate repeat, Dodge Roll telegraphs. Boss optional one extra button: Freezing Mark before Engage to help freeze, turns on Agnar 50% cold penetration and Ice Bite II. Skip Freezing Mark in maps.',
    'Fangs of Agnar granted by Agnar is optional flavour, not in core rotation. Do not add buttons if pack test passes without it.',
    'Auras ON once: Herald of Ice + Wind Dancer + War Banner = 90/100 Spirit. If Spirit short before Act 5 reward, turn War Banner off first, keep Herald of Ice and Wind Dancer.',
    'Skip: Oil Grenade, Incendiary Shot, Tornado, crossbow skills — refund and unsocket after level 41 test passes, keep gems in stash until then.',
]
d['defenses'] = [
    'Unwavering Stance: Cannot be Light Stunned; Heavy Stun after about 3 Sprint hits and boss knockback still possible — Dodge Roll telegraphs, stop Sprinting into packs, Engage to enter.',
    'Life targets: 1,600+ at level 41 swap, 2,000+ level 55, 2,400+ level 66, 2,800+ level 80. Fire/Cold/Lightning Resistance 75/75/75 on character sheet, Chaos Resistance 20% preferred, 30% level 80.',
    'Virtuous Barrier from Essence of Virtue plus Wind Dancer evasion stages and knockback when Hit. Armour/Evasion bases fit both.',
    'Charms: Stone Charm (stun) + Thawing Charm (freeze) core, third charm Ruby/Sapphire/Topaz Charm by biggest resistance gap. Ornate Belt 2 charm slots minimum, 3 slots good.',
    'Recovery: Agnar Life Leech from Cold and Physical Damage, Ultimate Life Flask, life on kill if cheap. No Blood Price, mana costs stay mana; Gem Studded blue bonus 30% less skill cost helps mana.',
    'GPU GTX 1660 SUPER: Herald of Ice shatter explosions plus teleport strikes, heavier than physical Eviscerate, lighter than Oil Grenade burning ground. Level 41 test record GPU temperature and FPS, if hot turn Herald of Ice supports Magnified Area II out first.',
]
d['budgetUpgrades'] = [
    '1. Greentusk x1 off hand first (about 5-10 Exalted Orbs Dec 29 2026), second copy after test.',
    '2. Agnar high added-cold roll (about 2.8 Divine Orb Dec 29 2026, NOT cheap) — screenshot roll before paying, low roll 2 to 5 is much weaker than top roll 4 to 7.',
    '3. Resistance and Life gap fill only after level 41 test: ring, belt, boots, helmet by biggest gap, one slot at a time.',
    '4. Eviscerate 20% quality and Engage gem 16 (Bolstering Implants +2 helps), Greater Jeweller Orb sockets on Eviscerate before luxury jewels.',
    '5. Knight Armour level 45 / Closed Helm level 45, then Dastard Armour level 65 / Soldier Helm level 51, only if Life/resistance gaps remain.',
]
d['endgameScaling'] = [
    'Agnar added Cold Damage keeps scaling with player level: top roll 320 to 560 at level 80, 360 to 630 at level 90, before Elemental Armament II, Ice Bite II and Cold Attunement multipliers.',
    'Eviscerate 20% quality: 4 strikes per Frenzy Charge instead of 3, plus Advanced Thaumaturgy up to 10% chance charges not removed.',
    '+Level of all Melee Skills on amulet and gloves, cold/attack/critical jewels, Cold Mastery +1 Herald of Ice level (uncut support level 5, area level 55+).',
    'Giant Blood dual sword test level 80+: second Agnar (42 Strength / 33 Dexterity tripled requirement) or rare cold two-hand sword with +Melee Skill levels. Both weapons hit separately. Downside Life from Strength halved, second Agnar price again. Only if single Agnar boss shape is the limit.',
    'Fervour +1 Maximum Frenzy Charge only if fourth charge fills without extra Engage press; otherwise skip.',
]
d['mappingTips'] = [
    'Pack pass target: one Engage + one Eviscerate deletes normal and magic pack at level 41, 55, 66 and 80 checkpoints. If two Eviscerates needed, check Agnar roll, Eviscerate supports and gem level before buying more gear.',
    'Freeze is clear engine: Herald of Ice shatter explosion radius 1.6 metres, Magnified Area II supports it. Enemies must freeze then shatter; cold damage on gear helps freeze buildup.',
    'Flat Cold Damage and flat Physical Damage on rings/gloves good. Flat Fire Damage and flat Lightning Damage wasted half by Cold Attunement, do not pay for them.',
    'Movement Speed 25% minimum on boots, 30% good. Engage teleports into pack, boots carry pack to pack.',
    'Record at each checkpoint: presses per pack, rare cycles, deaths, flask use, GPU temperature. No invented speed score before Jack test.',
]
d['bossingTips'] = [
    'Boss shape honest: Engage -> Eviscerate cycles, freeze windows give Agnar 50% cold penetration and Ice Bite II 30% extra Cold for 6 seconds. Between freeze windows damage lower.',
    'Freezing Mark boss optional: mark before Engage, must save one full cycle to keep the button.',
    'War Banner at full Glory before Engage on boss, fight inside banner aura.',
    'Isolated boss no adds test: record cycles, time, flask use, lowest Life, freeze count. Pass target maximum 3 Eviscerate cycles on map boss at level 66 checkpoint, no death.',
    'If boss never freezes: swap Cold Attunement test vs Heightened Charges order, check freeze buildup on tree/jewels, do not buy second Agnar to fix a freeze problem.',
]
d['leveling'] = [
    'RESPEC PATH for Jack level 40 Oil Grenade Gemling (current level unknown, works from 41): do NOT sell Oil Grenade gear or crossbow first. Buy Greentusk and Agnar, keep armour/jewellery, refund grenade/crossbow/fire nodes, allocate sword path, test level 41 pack, only then sell or stash Oil pieces.',
    'From-start leveling brief: level 1-10 Permafrost Bolts + Fragmentation Rounds freeze shatter, or sword Charged Slash if Agnar already owned (required level 9). Herald of Ice from level 10 if Dexterity/Intelligence 13/13 passes.',
    'Level 10-31: keep freeze clear, take Essence of Virtue first trial, attribute nodes Strength and Dexterity equal, Intelligence only for Herald of Ice and blue supports.',
    'Level 31-40: do NOT cut Oil Grenade for this character if respec planned; save uncut gems for Eviscerate tier 11 and Engage levels. Advanced Thaumaturgy second trial.',
    'Level 41 swap exact: Eviscerate gem 11 needs 41 Strength / 41 Dexterity, Engage as high as possible toward 16, Agnar Set I, Greentusk Set II, locks on, auras Herald of Ice + Wind Dancer, War Banner if Spirit 90 available.',
    'Level 55 checkpoint: Engage effective 16, Eviscerate supports 4 sockets, Life 2,000+, resistances capped. Level 66: Eviscerate gem 16, Dastard Armour path, Life 2,400+. Level 80: quality 20%, Cold Mastery, Giant Blood test decision.',
]
d['gaps'] = [
    'DERIVED variant: Gemling Eviscerate proven level 97-99 on poe.ninja and cold Herald of Ice + Ice Bite II variant exists, exact Agnar support order and tree for Jack derived, untested in his hands.',
    'Prices volatile and sources conflict: Agnar 2.12-2.96 Divine Orb Dec 27-29 2026, page uses about 2.8 Divine Orb Dec 29; Greentusk 5-10 Exalted Orbs. Check live trade, listing age and exact roll before paying.',
    'Tree derived/reused from Eviscerate Master at Arms allocation on GGG 1.0.0 tree, game patch 1.0.1 gap labelled; Mercenary start same nodes verified, ascendancy nodes from Oil Grenade Gemling allocation.',
    'Support colours counted from final support list 7 blue / 5 green / 4 red; changing supports can change Gem Studded bonus, recount in game.',
    'Wind Dancer Dexterity requirement rises fast with gem level (gem 18 needs 137 Dexterity); keep Wind Dancer gem level low unless Dexterity high. Herald of Ice Intelligence ladder in gem level guide.',
    'Revert condition: normal packs two Eviscerates at level 41 and 55 after Agnar roll/support check, boss never freezes, GPU hot like Oil Grenade, or Life/resistances cannot cap without selling Oil gear -> back to Oil Grenade, Agnar resell or stash for Duelist test.',
]

GEAR = [
    ('Weapon Set I', 'Agnar Vampiric Longsword (unique two-hand sword)', '9, Strength 14, Dexterity 11',
     'Search exact: Hits with this Weapon have Added Cold Damage per Player Level roll 4 to 7 best, minimum 3 to 6, skip low 2 to 5 unless very cheap; Leeches Physical Damage as Life 10% minimum, 12% good; Critical Hit Chance roll +7% minimum, +8% good; Critical Damage Bonus +15% minimum. Socket rune later only after test.',
     'Added Cold Damage per level is the build engine, 50% Cold Resistance penetration against Frozen, leech from Cold and Physical.',
     'Downside: about 2.8 Divine Orb Dec 29 2026 NOT cheap, physical base damage tiny, freeze needed for penetration.',
     'About 2.8 Divine Orb checked 2026-12-29, sources 2.12-2.96, check live trade + listing age', 'Agnar'),
    ('Weapon Set II Engage set', 'Greentusk Sanctuary Sword x2 (unique one-hand sword, both hands)', '10, Strength 11, Dexterity 15',
     'Cheapest copies, rolls barely matter. One off-hand copy minimum start, second main-hand copy after level 41 test. Engage gem level 16 stop = 3 Frenzy Charges.',
     'Engage applies and consumes Parried, fills Frenzy Charges in one press, no manual Parry.',
     'Downside: toy damage, never Eviscerate on this set, lock skills to weapon sets.',
     'About 5-10 Exalted Orbs each checked 2026-12-29', 'Greentusk'),
    ('Body armour', 'Keep Belly of the Beast if owned (required level 33), later Knight Armour rare (45), endgame Dastard Armour rare (65)', 'Belly 33; Knight Armour 45, Strength 41, Dexterity 41; Dastard Armour 65, Strength 67, Dexterity 67',
     'Knight/Dastard search: maximum Life +120 minimum, +160 good, +200 best (Dastard implicit maximum Life +60 to +80 extra); two elemental resistances +31% each minimum, +36% good; increased Armour and Evasion 60% minimum, 80% good; Chaos Resistance or Stun Threshold if cheap. No Spirit modifier needed, aura fits 90/100.',
     'Life and resistances cap, Armour/Evasion fits Wind Dancer. Keep Oil armour first, buy later only if gap.',
     'Downside: Belly of the Beast no resistances, Knight/Dastard movement speed penalty, resistances must cap across jewellery too.',
     'Keep owned first; rare check live trade after test', 'Dastard Armour'),
    ('Helmet', 'Keep Cowled Helm rare if owned (26), later Closed Helm rare (45), Soldier Helm rare (51)', 'Cowled 26; Closed Helm 45, Strength 36, Dexterity 36; Soldier Helm 51, Strength 40, Dexterity 40',
     'Search: maximum Life +80 minimum, +110 good, +140 best; two elemental resistances +31% each minimum, +36% good; Intelligence +15 minimum if Herald level stops, good +25; Accuracy Rating or Stun Threshold if cheap. Flat Fire/Lightning Damage wasted, skip.',
     'Life, resistances and Intelligence repair for Herald of Ice.',
     'Downside: no +Melee Skill levels on rare helmet, do not overpay for damage rolls.',
     'Keep owned first; rare check live trade', 'Closed Helm'),
    ('Amulet', 'Stellar Amulet (rare, keep Oil copy first)', '25, check exact copy tooltip',
     'Implicit all Attributes +5 to +7; Level of all Melee Skills +2 minimum, +3 good late; maximum Life +70 minimum, +100 good; Intelligence +20 minimum if Herald stops, Strength/Dexterity +20 if short; one elemental resistance +31% minimum or Chaos Resistance +15% minimum.',
     '+Melee Skill levels top damage, attributes repair Eviscerate and Herald requirements.',
     'Downside: +3 Melee copy expensive, buy +2 first after test.',
     'Keep owned first; check live trade', 'Stellar Amulet'),
    ('Ring 1', 'Prismatic Ring (rare, keep Oil copy first)', '35, check exact copy tooltip',
     'Implicit all Elemental Resistances; maximum Life +70 minimum, +100 good; one elemental resistance +31% minimum, +36% good; Adds Cold Damage to Attacks or Adds Physical Damage to Attacks good; Intelligence +20 if Herald stops. NO flat Fire Damage, NO flat Lightning Damage.',
     'Resistance cap plus Life plus cold/physical flat damage.',
     'Downside: mana leech low value, Gem Studded cost reduction helps mana; do not pay for fire/lightning flat.',
     'Keep owned first; check live trade', 'Prismatic Ring'),
    ('Ring 2', 'Prismatic Ring (rare, second ring different gap)', '35, check exact copy tooltip',
     'Maximum Life +70 minimum, +100 good; biggest missing elemental resistance +31% minimum, +36% good; Chaos Resistance +15% minimum toward 30% total; Adds Cold Damage to Attacks good; Strength/Dexterity/Intelligence repair one gap only.',
     'Second ring fixes remaining resistance and Chaos Resistance target.',
     'Downside: Life + resistance + Chaos + attribute together expensive, repair one gap per ring.',
     'Check live trade after level 41 test', 'Prismatic Ring'),
    ('Belt', 'Ornate Belt (rare, keep Oil copy first)', '31, check exact copy tooltip',
     '2 Charm Slots minimum, 3 Charm Slots good; maximum Life +90 minimum, +130 good; two elemental resistances +31% each minimum; Strength +25 good; increased Stun Threshold good. Charms Stone Charm + Thawing Charm + Ruby/Sapphire/Topaz Charm by gap.',
     'Charm slots for stun and freeze defence, Life and resistances.',
     'Downside: 1 charm slot belt skip, charm charges need flask/charm charge rolls late.',
     'Keep owned first; check live trade', 'Ornate Belt'),
    ('Gloves', 'Doubled Gauntlets (rare, keep Oil copy first)', '33, check exact copy tooltip',
     'Level of all Melee Skills +1 minimum, +2 good late; maximum Life +70 minimum, +100 good; increased Attack Speed 8% minimum, 11% good; Adds Cold Damage to Attacks or Adds Physical Damage to Attacks good; one elemental resistance +31% minimum. NO flat Fire/Lightning Damage.',
     '+Melee levels and attack speed, cold/physical flat damage.',
     'Downside: +2 Melee plus Life plus resistance together expensive, stage it.',
     'Keep owned first; check live trade', 'Doubled Gauntlets'),
    ('Boots', 'Stacked Sabatons (rare, keep Oil copy first)', '33, check exact copy tooltip',
     'Movement Speed 25% minimum, 30% good; maximum Life +70 minimum, +100 good; one elemental resistance +31% minimum, +36% good; Dexterity +20 good for Wind Dancer and Eviscerate; Stun Threshold if cheap.',
     'Map speed pack to pack, Life, resistance, Dexterity repair.',
     'Downside: Movement Speed below 25% feels slow, do not keep slow boots for small Life gain.',
     'Keep owned first; check live trade', 'Stacked Sabatons'),
    ('Charms and flask', 'Stone Charm + Thawing Charm + resistance charm, Ultimate Life Flask', 'Check exact copy tooltip; flask 60',
     'Stone Charm stun defence, Thawing Charm freeze defence, third Ruby Charm / Sapphire Charm / Topaz Charm by biggest elemental resistance gap. Ultimate Life Flask core recovery.',
     'Stun and freeze are melee death causes, charm by gap patches resistance.',
     'Downside: charm slots limited by belt, resistance charm is patch not replacement for capped gear.',
     'Check live trade, cheap first', 'Stone Charm'),
    ('Jewels', 'Rare jewels, cold/melee/attack', 'Check exact copy tooltip',
     'Minimum three useful modifiers: increased Cold Damage 10%+, increased Melee Damage or Sword Damage 8-12%, increased Attack Speed 2-4%, Critical Damage Bonus 12-18%, maximum Life or resistance, Freeze Buildup good. Skip fire ignite jewels from Oil tree.',
     'Damage and freeze after core gear, jewel socket beside Cruel Methods first.',
     'Downside: luxury jewels skip before pack test passes.',
     'Check live trade after test', 'Agnar'),
]
d['gearBySlot'] = [{'slot': s, 'priorities': w, 'budgetOption': n, 'endgameOption': m, **icon(i)}
                   for s, n, r, m, w, dn, p, i in GEAR]
d['endgameGearGuide'] = {
    'title': 'Gemling Cold Eviscerate gear — respec buy order one per slot',
    'note': 'Keep Oil Grenade armour and jewellery first if Life and resistances good. Buy only Agnar + 1-2 Greentusk, test level 41, then fill gaps. Prices checked 2026-12-29, Agnar NOT cheap. No flat Fire or Lightning Damage (Cold Attunement 50% less), flat Cold and flat Physical Damage good.',
    'current': 'Jack Mercenary Gemling level 40 on 2026-12-22, current level unknown. Swap at level 41: Agnar Set I, Greentusk Set II, keep Belly of the Beast / Cowled Helm / Stellar Amulet / Doubled Gauntlets / Stacked Sabatons / Ornate Belt / Prismatic Ring if owned and good.',
    'targets': ['Level 41: Life 1,600+, resistances 75/75/75 sheet, pack one Engage + one Eviscerate',
                'Level 55: Life 2,000+, Engage effective 16, Eviscerate 4 supports',
                'Level 66: Life 2,400+, Chaos Resistance 20%+, map boss maximum 3 cycles target',
                'Level 80: Life 2,800+, Chaos Resistance 30%, Eviscerate 20% quality, Giant Blood decision',
                'Gear Life sum guide: body 180 + helmet 110 + amulet 100 + rings 200 + belt 130 + gloves 100 + boots 100 = about 920 Life from gear good copies, plus tree and Strength',
                'Resistance sum guide: need 75 each sheet; plan two resistances on body, helmet, belt and one each ring/boots/gloves, charm patches last gap'],
    'rows': [{'order': i + 1, 'slot': s, 'name': n, 'req': r, 'status': 'RESPEC TEST', 'minStats': m,
              'why': w, 'downside': dn, 'price': p, **icon(ic)}
             for i, (s, n, r, m, w, dn, p, ic) in enumerate(GEAR)],
}

d['gemLinks'] = [
    {'skill': 'Eviscerate', 'supports': ['Elemental Armament II', 'Ice Bite II', 'Close Combat II', 'Cold Attunement', 'Heightened Charges'],
     'notes': 'MAIN DAMAGE Weapon Set 1 only (Agnar). Tier 11 uncut, unlock character 41, gem 11 needs 41 Strength / 41 Dexterity, gem 20 character 90 and 86/86. Consumes Frenzy Charges, 3 strikes per charge, 4 at 20% quality, cannot gain charges during use. Socket order as listed. Cold Attunement 25% extra Cold, 50% less Fire/Lightning.', **icon('Eviscerate')},
    {'skill': 'Engage', 'supports': ['Rapid Attacks II', 'Ancestral Call II', 'Charge Profusion II', 'Ancestral Advantage'],
     'notes': 'BUTTON 1 Weapon Set 2 only (Greentusk x2). Gem level 16 STOP = 3 Frenzy Charges, Bolstering Implants +2 helps reach it. Lock Engage to Set 2, Eviscerate to Set 1.', **icon('Engage')},
    {'skill': 'Herald of Ice', 'supports': ['Magnified Area II', 'Elemental Armament II', 'Cold Mastery'],
     'notes': 'Aura 30 Spirit ON once. Tier 4 spirit gem from character 10, needs equal Dexterity and Intelligence: gem 11 41/41, gem 13 51/51, gem 15 62/62, gem 20 86/86 do not force. Shatter explosions convert Physical to Cold. Cold Mastery +1 level, uncut support level 5 area 55+.', **icon('Herald of Ice')},
    {'skill': 'Wind Dancer', 'supports': ['Maim', 'Magnified Area II'],
     'notes': 'Aura 30 Spirit ON once, evasion stages and knockback when Hit. Dexterity requirement rises fast, gem 18 needs 137 Dexterity, keep gem level low unless Dexterity high.', **icon('Wind Dancer')},
    {'skill': 'War Banner', 'supports': ['Prolonged Duration II', 'Magnified Area II'],
     'notes': '30 Spirit, total aura 90/100 Spirit. Press rares/boss only at full Glory, fight inside banner. Needs equal Strength and Dexterity like Herald ladder. Turn off first if Spirit short.', **icon('War Banner')},
    {'skill': 'Freezing Mark', 'supports': ['Eternal Mark', 'Mark of Siphoning II'],
     'notes': 'BOSS OPTIONAL only, extra button before Engage. Helps freeze boss for Agnar penetration and Ice Bite II. Skip in maps, keep 2-button.', **icon('Freezing Mark')},
    {'skill': 'Fangs of Agnar', 'supports': [],
     'notes': 'Granted by Agnar, optional flavour only, not core rotation. Do not add button if pack test passes.', **icon('Fangs of Agnar')},
    {'skill': 'Virtuous Barrier', 'supports': [],
     'notes': 'Granted by Essence of Virtue ascendancy, persistent defence, no map button. Motes build over time, lose Mote when Hit.', **icon('Virtuous Barrier')},
]
d['skillBar'] = {
    'basis': 'suggested',
    'note': 'SUGGESTED keybinds, not official, rebind freely. Map loop TWO buttons Engage + Eviscerate. Herald of Ice, Wind Dancer, Virtuous Barrier toggles ON once, War Banner rare/boss, Freezing Mark boss optional.',
    'slots': [
        {'key': 'LMB', 'skill': 'Move', 'use': 'Movement only', 'stage': 'Always'},
        {'key': 'Q', 'skill': 'Engage', 'use': 'BUTTON 1 fill 3 Frenzy Charges, Greentusk set auto swap', 'stage': 'Every pack'},
        {'key': 'RMB', 'skill': 'Eviscerate', 'use': 'BUTTON 2 spend charges, Agnar set auto swap', 'stage': 'Every pack'},
        {'key': 'Space', 'skill': 'Dodge Roll', 'use': 'Escape telegraphs', 'stage': 'Defence'},
        {'key': 'E', 'skill': 'War Banner', 'use': 'Rare/boss only at full Glory', 'stage': 'Rare/boss'},
        {'key': 'R', 'skill': 'Freezing Mark (boss optional)', 'use': 'Before Engage on boss only', 'stage': 'Boss optional'},
        {'key': 'Ctrl+Q', 'skill': 'Herald of Ice / Wind Dancer', 'use': 'Auras ON once, total 90/100 Spirit with War Banner', 'stage': 'Buff ON'},
    ],
    'rotation': d['rotation'],
}
pick = [
    ('Level 41 swap', 'skill', 'Eviscerate', 'Tier 11 uncut, main damage Set 1, gem 11 needs 41 Strength / 41 Dexterity', None),
    ('Before swap', 'skill', 'Engage', 'Frenzy Charges Set 2, level toward 16 stop, Bolstering Implants +2', None),
    ('Level 10+', 'spirit', 'Herald of Ice', '30 Spirit shatter clear, level only where Dexterity/Intelligence passes', None),
    ('Aura', 'spirit', 'Wind Dancer', '30 Spirit evasion defence, keep gem level low Dexterity', None),
    ('Aura', 'spirit', 'War Banner', '30 Spirit rare/boss, total 90/100 Spirit', None),
    ('Socket 1', 'support', 'Elemental Armament II', '25% more Elemental Attack Damage, red support', 'Eviscerate'),
    ('Socket 2', 'support', 'Ice Bite II', 'Freeze grants 30% extra Cold 6 seconds, blue support, tier 3 area 33+', 'Eviscerate'),
    ('Socket 3', 'support', 'Close Combat II', '30% more Attack Damage within 1 metre, green support', 'Eviscerate'),
    ('Socket 4', 'support', 'Cold Attunement', '25% extra Cold, 50% less Fire/Lightning, blue support', 'Eviscerate'),
    ('Socket 5', 'support', 'Heightened Charges', 'Frenzy Charge benefits chance doubled, green support', 'Eviscerate'),
    ('Engage set', 'support', 'Rapid Attacks II', 'Engage speed, green support', 'Engage'),
    ('Engage set', 'support', 'Ancestral Call II', 'Engage strike boost, red support', 'Engage'),
    ('Engage set', 'support', 'Charge Profusion II', 'Extra charge chance, green support', 'Engage'),
    ('Engage set', 'support', 'Ancestral Advantage', 'Engage payoff, red support', 'Engage'),
    ('Herald', 'support', 'Magnified Area II', 'Shatter explosion area, blue support', 'Herald of Ice'),
    ('Herald', 'support', 'Elemental Armament II', 'Herald explosion elemental damage, red support', 'Herald of Ice'),
    ('Herald late', 'support', 'Cold Mastery', '+1 Herald level, blue support, uncut level 5 area 55+', 'Herald of Ice'),
    ('Sockets', 'jeweller', "Greater Jeweller's Orb", 'Eviscerate sockets before luxury jewels', 'Eviscerate'),
]
d['gemPickOrder'] = [{'order': i + 1, 'when': w, 'gemType': t, 'pick': p, 'why': y,
                      **({'forSkill': f} if f else {})} for i, (w, t, p, y, f) in enumerate(pick)]
d['gemPickOrderBasis'] = 'derived'
d['gemPickOrderConfidence'] = 'medium'
d['gemPickOrderGaps'] = ['Derived support order from poe.ninja cold Gemling variant and poe2db compatibility, untested in Jack hands.',
                         'Support colours counted 7 blue / 5 green / 4 red for Gem Studded; recount if supports change.']
d['gemLevelGuide'] = [
    {'skill': 'Engage', 'priority': '1 — to 16 only', 'action': 'Level to gem 16 then stop, Bolstering Implants +2 counts', 'target': '16',
     'requirement': 'Gem 16 character 66, Strength 64, Dexterity 64 before ascendancy bonus', 'quality': 'Low', 'why': '3 Frenzy Charges one Engage press'},
    {'skill': 'Eviscerate', 'priority': '2 — highest', 'action': 'Level with requirements, quality 20% big upgrade', 'target': '20',
     'requirement': 'Gem 11 character 41, 41 Strength / 41 Dexterity; gem 20 character 90, 86 Strength / 86 Dexterity', 'quality': '20%',
     'why': 'Main damage, 4 strikes per charge at 20% quality'},
    {'skill': 'Herald of Ice', 'priority': '3 — Intelligence ladder', 'action': 'Level only where Dexterity and Intelligence both pass', 'target': '13-15 practical',
     'requirement': 'Gem 11 character 41, 41 Dexterity / 41 Intelligence; gem 13 character 52, 51/51; gem 15 character 64, 62/62; gem 20 character 90, 86/86 do not force', 'quality': 'Later', 'why': 'Shatter explosion damage, 30 Spirit every level'},
    {'skill': 'Wind Dancer', 'priority': '4 — keep low', 'action': 'Level only if Dexterity surplus', 'target': 'Low gem level',
     'requirement': 'Dexterity only, rises fast, gem 18 needs 137 Dexterity; 30 Spirit', 'quality': 'Later', 'why': 'Evasion defence, level less important than staying ON'},
    {'skill': 'War Banner', 'priority': '5', 'action': 'Level with Strength/Dexterity', 'target': '13-16 practical',
     'requirement': 'Equal Strength and Dexterity, gem 11 41/41, gem 16 about 64/64; 30 Spirit, total 90/100', 'quality': 'Later', 'why': 'Rare/boss damage banner'},
    {'skill': 'Freezing Mark', 'priority': '6 — boss optional', 'action': 'Cut only if boss freeze fails', 'target': 'Check tooltip',
     'requirement': 'Check tooltip before cutting', 'quality': 'Later', 'why': 'Boss freeze help only, skip maps'},
    {'skill': 'Fangs of Agnar', 'priority': '7 — granted', 'action': 'Granted by Agnar, optional', 'target': 'Granted',
     'requirement': 'Agnar equipped Set 1', 'quality': 'n/a', 'why': 'Flavour, not core rotation'},
    {'skill': 'Virtuous Barrier', 'priority': '8 — granted', 'action': 'Ascendancy granted, ON once', 'target': 'Granted',
     'requirement': 'Essence of Virtue ascendancy', 'quality': 'n/a', 'why': 'Defence Motes'},
]
d['gemLevelNote'] = 'Gem levels max 20 from uncut gems. Engage 16 stop. Herald of Ice Intelligence ladder is the trap, do not force gem 20. Support requirements stack about +20 Strength, +25 Dexterity, +35 Intelligence.'
d['gameplaySteps'] = {
    'note': 'Map Engage -> Eviscerate, two buttons. Agnar Set I, Greentusk Set II, locks automatic swap. Auras 90/100 Spirit ON once. War Banner rare/boss, Freezing Mark boss optional.',
    'play': [
        {'id': 'pack', 'title': 'Normal pack — Engage, Eviscerate', 'tag': 'Every pack', 'skills': ['Engage', 'Eviscerate'],
         'steps': ['Engage once, 3 Frenzy Charges fill.', 'Eviscerate once, teleport strikes, freeze and Herald of Ice shatter, pack must die one press at checkpoint.', 'Next pack repeat, no other button.']},
        {'id': 'rare', 'title': 'Rare — War Banner if Glory full', 'tag': 'Rare', 'skills': ['War Banner', 'Engage', 'Eviscerate'],
         'steps': ['War Banner only if Glory full.', 'Engage, Eviscerate, rare target 1-2 cycles.']},
        {'id': 'boss', 'title': 'Boss — Freezing Mark optional', 'tag': 'Boss', 'skills': ['Freezing Mark', 'Engage', 'Eviscerate'],
         'steps': ['Freezing Mark before Engage optional.', 'Engage, Eviscerate repeat, freeze windows big damage, Dodge Roll telegraphs.']},
    ],
}
d['stepByStepNote'] = 'Respec checklist first, then level 41/55/66/80 checkpoints. Do not sell Oil Grenade gear until level 41 test passes.'
d['stepByStepGuide'] = [
    {'stage': 'Stage 0 · Respec checklist from Oil Grenade', 'levels': '40-41', 'goal': 'Buy only Agnar + Greentusk, keep armour/jewellery, refund grenade tree',
     'gear': ['Buy Greentusk x1-2 about 5-10 Exalted Orbs each', 'Buy Agnar high added-cold roll about 2.8 Divine Orb, screenshot first', 'Keep Belly of the Beast, Cowled Helm, Stellar Amulet, Doubled Gauntlets, Stacked Sabatons, Ornate Belt, Prismatic Ring if owned/good', 'Do NOT sell Oil crossbow/gear yet'],
     'tree': ['Refund grenade, crossbow, projectile, fire ignite nodes', 'Allocate Guts and Glory, Armed to the Teeth, Unwavering Stance, sword/attack/Life path', 'Ascendancy Essence of Virtue, Advanced Thaumaturgy, Implanted Gems Bolstering when points available'],
     'gems': ['Cut Eviscerate tier 11 at 41, Engage toward 16', 'Herald of Ice + Wind Dancer ON, War Banner if 90 Spirit', 'Lock Engage Set 2, Eviscerate Set 1'],
     'play': ['Level 41 test same area Oil Grenade cleared: one Engage + one Eviscerate normal pack, rare maximum 2 cycles, Life 1,600+, resistances capped, GPU temperature recorded. Pass -> stash/sell Oil pieces. Fail -> check Agnar roll/supports/locks, revert Oil if still fail.']},
    {'stage': 'Stage 1 · Level 41-55 swap', 'levels': '41-55', 'goal': 'Pack one press, Engage effective 16, Life 2,000+',
     'gear': ['Knight Armour level 45 and Closed Helm level 45 only if Life/resistance gap', 'Fill biggest resistance gap one slot at a time', 'Charms Stone + Thawing + resistance charm'],
     'tree': ['Combat Prowess, For Battle, Cruel Methods jewel socket', 'Life/Armour/Evasion/Stun Threshold'],
     'gems': ['Eviscerate 4 supports Elemental Armament II, Ice Bite II, Close Combat II, Cold Attunement', 'Herald gem 11-13 Intelligence ladder'],
     'play': ['Checkpoint 55: normal/magic pack one press, rare 1-2 cycles, no stun death 10 packs.']},
    {'stage': 'Stage 2 · Level 66 early maps', 'levels': '66', 'goal': 'Eviscerate gem 16, Life 2,400+, boss maximum 3 cycles target',
     'gear': ['Dastard Armour level 65, Soldier Helm level 51 path', 'Stellar Amulet +2 Melee, Prismatic rings cold/physical flat, no fire/lightning flat'],
     'tree': ['Cold/elemental/critical damage after defence', 'Jewel cold/melee/attack three useful modifiers'],
     'gems': ['Eviscerate 5 supports add Heightened Charges', 'Cold Mastery Herald after area 55+', 'Gem Studded blue bonus 30% less cost'],
     'play': ['Checkpoint 66: map pack one press, map boss maximum 3 cycles, freeze count recorded.']},
    {'stage': 'Stage 3 · Level 80 endgame', 'levels': '80+', 'goal': 'Quality 20%, Life 2,800+, Giant Blood decision',
     'gear': ['+Melee amulet/gloves, cold jewels', 'Optional second Agnar or rare cold sword only after test and live price check'],
     'tree': ['Giant Blood optional 18 points, tripled requirements 42/33 dual Agnar, Life from Strength halved', 'Fervour only if fourth charge free'],
     'gems': ['Eviscerate 20% quality 4 strikes per charge', 'Herald practical level, never force 86 Intelligence'],
     'play': ['Checkpoint 80: pack one press, boss freeze windows, GPU temperature. Revert single Agnar if Giant Blood Life loss hurts.']},
]
rows = d['endgameGearGuide']['rows']
d['gearProgression'] = {
    'basis': 'derived stages, verified required levels, prices checked 2026-12-29',
    'note': 'Stage 41 keep Oil armour/jewellery, buy Agnar + Greentusk only. Stage 55 Knight/Closed path. Stage 66 Dastard/Soldier path. Stage 80 endgame and Giant Blood decision.',
    'stages': [
        {'stage': 'Stage 41 · Respec test', 'levels': '41', 'note': 'Agnar + Greentusk buy, keep Oil armour/jewellery, pack one press test.', 'rows': rows[:6]},
        {'stage': 'Stage 55 · Fill gaps', 'levels': '55', 'note': 'Knight Armour 45, Closed Helm 45, resistance/Life gaps, Engage effective 16.', 'rows': rows},
        {'stage': 'Stage 66 · Early maps', 'levels': '66', 'note': 'Dastard Armour 65, Soldier Helm 51, Life 2,400+, boss checkpoint.', 'rows': rows},
        {'stage': 'Stage 80 · Endgame', 'levels': '80+', 'note': 'Quality 20%, Cold Mastery, optional Giant Blood second sword test.', 'rows': rows},
    ],
}

# tree: reuse Eviscerate allocation, Mercenary + Gemling ascendancy from Oil
ta = d['treeAllocation']
oil_ta = oil['detail']['treeAllocation']
ta['class'] = 'Mercenary'
ta['ascendancy'] = oil_ta['ascendancy']
ta['ascendancyName'] = 'Gemling Legionnaire'
ta['ascendancyNodeIds'] = copy.deepcopy(oil_ta['ascendancyNodeIds'])
ta['source'] = ('Derived/reused Eviscerate Master at Arms allocation on GGG 1.0.0 tree (Mercenary and Duelist '
                'share South Strength/Dexterity start, same start nodes; Unwavering Stance path included), '
                'Gemling ascendancy nodes from Oil Grenade Gemling allocation. Not author-exact.')
ta['gaps'] = ['Derived tree, not author-exact; planner tree data GGG 1.0.0, game patch 1.0.1.',
              'Giant Blood optional endgame only, dual Agnar requirement 42 Strength / 33 Dexterity, Life from Strength halved.',
              'Sisters fire/lightning extra damage halved by Cold Attunement, take late; Lunaris cold full value.']
ta['attributeNote'] = ('Eviscerate gem 11 needs 41 Strength / 41 Dexterity, gem 20 needs 86/86. Herald of Ice '
                       'gem 11 needs 41 Dexterity / 41 Intelligence, gem 15 needs 62/62, do not force gem 20 '
                       '86 Intelligence. Supports add about +20 Strength, +25 Dexterity, +35 Intelligence. '
                       'Dual Agnar Giant Blood requirement 42 Strength / 33 Dexterity per sword.')
ta['note'] = '123/123 passive, Mercenary start, Gemling Legionnaire. Agnar Set I, Greentusk Set II, 2-button Engage -> Eviscerate.'
for t in ta['targets']:
    if t['name'] == 'Blood Rush':
        t['why'] = 'Blood Rush: skill speed, mana costs converted to Life — optional, refund candidate if mana fine and Life cost hurts (Agnar leech helps)'
    if t['name'] == 'Cruel Methods':
        t['why'] = 'Cruel Methods: physical damage + Armour Break for physical part, best jewel socket beside it (cold/melee jewel)'
    if t['name'] == "Solaris' Wrath":
        t['why'] = "Solaris' Wrath: extra Fire after Frenzy Charge, half value from Cold Attunement, late only"
    if t['name'] == "Viridi's Will":
        t['why'] = "Viridi's Will: extra Lightning after Frenzy Charge, half value from Cold Attunement, late only"
    if t['name'] == "Lunaris' Despair":
        t['why'] = "Lunaris' Despair: 15% damage as extra Cold after consuming Frenzy Charge, full value cold build"
    if t['name'] == "Giant's Blood":
        t['why'] = "Giant's Blood OPTIONAL level 80+: second Agnar or rare cold sword, tripled requirements 42 Strength / 33 Dexterity dual Agnar, halves Life from Strength"
        t['note'] = 'Endgame test only after single Agnar passes. Second Agnar about 2.8 Divine Orb again Dec 29 2026.'
    if t['name'] == '[Jewel] Socket':
        t['why'] = 'Jewel socket beside Cruel Methods: cold/melee/sword damage, Attack Speed, Critical Damage Bonus, Life/resistance, minimum three useful modifiers'
ta['ascendancyTargets'] = [
    {'name': 'Essence of Virtue', 'id': 11641, 'why': '1. Essence of Virtue: Virtuous Barrier defence Motes, gateway node'},
    {'name': 'Advanced Thaumaturgy', 'id': 14429, 'why': '2. Advanced Thaumaturgy: gem Quality extra effect, Eviscerate up to 10% chance Frenzy Charges not removed'},
    {'name': 'Implanted Gems', 'id': 60287, 'why': '3. Implanted Gems -> Bolstering Implants: +2 levels Strength-requirement skills, Eviscerate + Engage'},
    {'name': 'Gem Studded', 'id': 30996, 'why': '4. Gem Studded: blue supports most numerous 7/5/4, Skills have 30% less cost'},
]

k['builds'] = [x for x in k['builds'] if x['id'] != 'gemling-cold-eviscerate'] + [b]
k['meta']['researchedAt'] = '2026-12-29'
note = ' Gemling Cold Eviscerate #32 added 2026-12-29 (derived Agnar freeze shatter, respec from Oil Grenade, 32 builds).'
if 'Gemling Cold Eviscerate #32' not in k['meta'].get('detailResearch', ''):
    k['meta']['detailResearch'] = k['meta'].get('detailResearch', '') + note
have = {s.get('url') for s in k['sources']}
for s in SOURCES:
    if s['url'] not in have:
        k['sources'].append({'name': s['title'], 'type': 'guide', 'url': s['url'],
                             'use': 'Gemling Cold Eviscerate #32 derived'})
P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('builds', len(k['builds']), 'gear rows', len(rows), 'gemLinks', len(d['gemLinks']),
      'tree', ta['points'], 'asc', ta['ascendancyNodeIds'], 'icons', len(GI))
