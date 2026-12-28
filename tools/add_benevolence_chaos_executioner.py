#!/usr/bin/env python3
"""Add ORIGINAL/UNTESTED Benevolence Chaos Executioner build #31 (idempotent; NO PUSH).

Jack's exact mix, researched 2026-12-28/29: Duelist Master at Arms Eviscerate,
Weapon Set 1 Benevolence Commander Sword MAIN hand + Greatsword OFF hand
(Giant's Blood), Chaos Incarnate converts BOTH hits to Chaos (global).
Interim level 70: Benevolence main + Claymore off; Greatsword required level 73.
Evidence only (not copied): FGKorbyn21 Flash Step Eviscerate (Mobalytics,
updated 2026-12-28), Definitiv Eviscerate (2026-12-27), Acolyte chaos
Eviscerate (2026-12-22), poe2db/Mobalytics database/poe.ninja Dec 2026.
No proven Duelist runs this Set 1 mix — labelled original/untested with
test/revert checkpoints. Tree reuses Eviscerate Master at Arms allocation
(Unwavering Stance path included) with Vaal Artefacts notes; derived, not
author-exact. Then: python3 research_engine.py export + tests.
"""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
GI = k['gemIcons']

# representative icons (labelled) for names with no verified wiki file yet
REP = {
    'Greatsword': ('Claymore', 'https://www.poe2wiki.net/images/6/6c/Claymore_inventory_icon.png'),
    'Claymore': (None, 'https://www.poe2wiki.net/images/6/6c/Claymore_inventory_icon.png'),
    'Dastard Armour': ('Blood Price', None),
    'Veteran Sabatons': (None, 'https://www.poe2wiki.net/images/f/fb/Stacked_Sabatons_inventory_icon.png'),
    'Entropy Grip': ('Blood Price', None),
    'Whispers of the Damned': ('Withering Presence', None),
    'Tear Through Reality': ('Benevolence', None),
}
for name, (rep, url) in REP.items():
    if name not in GI:
        u = url or GI[rep]['iconUrl']
        GI[name] = {'iconUrl': u,
                    'iconSource': f'PoE2 Wiki representative art; {name} icon not in verified set yet'}

def icon(name):
    e = GI[name]
    return {'iconUrl': e['iconUrl'], 'iconSource': e['iconSource']}

src = next(b for b in k['builds'] if b['id'] == 'eviscerate-master-at-arms')
b = copy.deepcopy(src)
d = b['detail']

SOURCES = [
    {'creator': 'FGKorbyn21 / Mobalytics (updated Dec 28 2026)',
     'title': 'Flash Step Eviscerate Duelist (evidence: Benevolence dash set, Greentusk Engage set)',
     'url': 'https://exilesbase.com/poe2/build/flash-step-eviscerate-duelist-uNCQw0sOHp'},
    {'creator': 'Definitiv / Mobalytics (updated Dec 27 2026)',
     'title': 'Definitiv Guide to Eviscerate Master at Arms (evidence: supports, ascendancy)',
     'url': 'https://mobalytics.gg/poe-2/profile/cyclon-definitiv/builds/definitiv-guide-to-eviscerate-master-at-arms-1-0?weaponSet=set3'},
    {'creator': 'PoE2 Wiki (Giant\'s Blood, revised Dec 11 2026)',
     'title': 'Giant\'s Blood keystone mechanics',
     'url': 'https://www.poe2wiki.net/index.php?title=Giant%27s_Blood&diff=cur&oldid=46236'},
    {'creator': 'Grinding Gear Games',
     'title': 'GGG 1.0.1 patch notes',
     'url': 'https://pathofexile2.com/community/post/24252'},
]

b.update({
    'id': 'benevolence-chaos-executioner',
    'name': 'Benevolence Chaos Executioner — Original Eviscerate',
    'class': 'Duelist', 'ascendancy': 'Master at Arms',
    'tier': 'B', 'difficulty': 'Medium', 'budget': 'Medium',
    'mainSkill': 'Eviscerate', 'mapping': 5, 'bossing': 3,
    'confidence': 'low',
    'creator': 'ORIGINAL / UNTESTED (Jack mix, researched 2026-12-28/29; no proven Duelist runs Benevolence + Greatsword on damage set)',
    'kind': 'ai-analysis', 'version': '1.0.1',
    'summary': ('ORIGINAL / UNTESTED. Weapon Set 1: Benevolence Commander Sword MAIN hand + Greatsword OFF hand '
                '(Giant\'s Blood; interim level 70 Claymore off hand, Greatsword required level 73). Chaos Incarnate is '
                'GLOBAL: both Eviscerate hits convert to Chaos, so physical leech, Herald of Blood, Vampirism, Heavy Swing '
                'and Heft are dead; Blood Price added Physical Damage, flat Physical Damage on gear, generic Attack/Melee/'
                'Sword/Chaos damage, +Melee Skill levels, crit and ignite still work. Engage set two Greentusk (Engage gem '
                '16 stop, 3 Frenzy Charges). Aura 90/100 Spirit: Wind Dancer + War Banner + Withering Presence. Attributes '
                'with Manifold Master + Vaal Artefacts: 171 Strength / 93 Dexterity. Honest downside: pair hit damage about '
                '52-61% of dual Greatsword before scaling (Benevolence has no +Melee levels), recovery is the weakness. '
                'Map loop Engage -> Eviscerate, Tear Through Reality optional dash, Whispers of the Damned boss optional. '
                'Test checkpoints and revert plan inside; do not buy expensive pieces before the level 70 pack test passes.'),
    'strengths': [
        'Benevolence on main set: Tear Through Reality dash without weapon swap, chaos ignite tear, crit chance +10-15%',
        'Fast map loop: Engage (3 Frenzy Charges) -> Eviscerate teleport strikes, one press per pack target',
        'Greatsword +4/+5 Level of all Melee Skills still scales Eviscerate hard',
        'Aura keep 90/100 Spirit: Wind Dancer survival, War Banner boss damage, Withering Presence ignite damage',
        'Unwavering Stance in tree path: Cannot be Light Stunned, Engage/Eviscerate not interrupted',
    ],
    'weaknesses': [
        'ORIGINAL / UNTESTED: no proven Duelist example, pack/boss numbers are derived checkpoints, not measured',
        'Pair hit damage about 52-61% of dual Greatsword before scaling; boss slower than physical version',
        'Physical leech, Blood Loss from Eviscerate, Herald of Blood, Vampirism all dead (full chaos conversion)',
        'Recovery weakness: Blood Price Life cost paid by flask, regeneration, life on kill, Engage Blood Loss seed only',
        'Attribute trap: Giant\'s Blood triples ALL martial weapons including Benevolence; Vaal Artefacts required now',
        'Parry does NOT come from Set 1 (Benevolence main hand grants no Parry); Parry only from Greentusk Engage set',
    ],
    'skills': ['Eviscerate', 'Engage', 'Tear Through Reality', 'Wind Dancer', 'War Banner',
               'Withering Presence', 'Whispers of the Damned (boss optional)'],
    'supports': ('Eviscerate: Heightened Charges, Close Combat II, Momentum (test A/B vs Rapid Attacks II), '
                 'Chaos Attunement, Brutality II (gain extra Physical, converts to Chaos; NEVER pure Brutality — '
                 'deal no Chaos kills the build), sixth Withering Touch (boss ignite) or Magnified Area II (map). '
                 'Dead supports: Heavy Swing, Heft, Vampirism, physical leech, bleed, Immolate.'),
    'gear': ['Benevolence Commander Sword main hand Set 1 (required level 54)',
             'Greatsword off hand Set 1 (required level 73; Claymore interim level 70)',
             'Greentusk x2 Engage set, Blood Price helmet, Dastard Armour, Heavy Belt'],
    'passive': ('Duelist start: Guts and Glory, Armed to the Teeth, Unwavering Stance (Cannot be Light Stunned; '
                'sprint bonus halved), sword/attack/chaos damage, Combat Prowess, Blood Rush, For Battle, '
                'Cruel Methods + jewel socket, Giant\'s Blood, Life/Armour/Evasion/Stun Threshold. Pure Physical, '
                'bleed, armour-break and leech nodes are low value (full chaos conversion). Derived allocation '
                '123/123 reused from Eviscerate Master at Arms tree, not author-exact.'),
    'tags': ['original', 'untested', 'chaos', 'eviscerate', 'benevolence'],
    'verification': ('Researched 2026-12-28/29 from FGKorbyn21 Flash Step (updated 2026-12-28), Definitiv '
                     'Eviscerate (2026-12-27), Acolyte chaos Eviscerate (2026-12-22), poe2db/Mobalytics database/'
                     'poe.ninja Dec 2026. Mechanics checked: Chaos Incarnate global conversion, Giant\'s Blood '
                     'triples all martial weapons, Manifold 20% + Vaal 30% reductions, Eviscerate hits both weapons. '
                     'Build itself ORIGINAL/UNTESTED; prices Dec 27-28 2026 stale, check live trade before buying.'),
    'sources': [s['url'] for s in SOURCES],
    'progression': {
        'leveling': ['Level 70 interim test: Benevolence main + Claymore off, Engage set Greentusk x2',
                     'Pass: one Engage + one Eviscerate kills normal pack, rare maximum 2 cycles'],
        'earlyMaps': ['Level 73 exact build: Greatsword off hand, Vaal Artefacts, 171 Strength / 93 Dexterity',
                      'Life 2,400+, resistances 75/75/75, pack one press test'],
        'endgame': ['Eviscerate 20% quality, +5 Melee Greatsword, crit/chaos jewels',
                    'Karui Artefacts only if 274 Strength / 149 Dexterity without dropping Life/resistances'],
        'kind': 'ai-analysis',
        'note': 'Original untested mix; every stage has a pass/fail checkpoint and revert condition.',
    },
})

# ---------------- detail ----------------
d['basis'] = 'original-derived'
d['confidence'] = 'low'
d['verification'] = b['verification']
d['sources'] = SOURCES
d['ascendancyOrder'] = [
    '1. Manifold Master — mandatory: third weapon set, free Weapon Mastery per set, 20% reduced martial-weapon attribute requirements. Set 1 mastery Ruin (splash), Engage set mastery Determination (Parried duration).',
    '2. Formative Years -> Pit Fighter (Blood of the Arena) — dead on chaos Eviscerate, alive on physical Engage Greentusk set: Engage seeds Blood Loss, Eviscerate kills leech it. Sustain seed, keep.',
    '3. Defensive Styles -> Abundance — Life Leech overflows maximum Life; buffer from Engage-seeded kill leech before Blood Price Life costs.',
    '4. Traditions of Combat -> Vaal Artefacts NOW — 30% reduced martial-weapon attribute requirements (with Manifold total 50%). Karui Artefacts (+200 Life) later ONLY if 274 Strength / 149 Dexterity reached without dropping Life/resistances. Vaal bleed/fire-leech lines wasted, taken for requirements.',
]
d['passivePriorities'] = [
    'Take in order: Guts and Glory, Armed to the Teeth, Unwavering Stance (4 points via 3 attribute nodes — Cannot be Light Stunned, sprint hits only 35% Heavy Stun buildup; downside sprint speed bonus halved), sword/attack/chaos damage, Combat Prowess, Blood Rush, For Battle, Cruel Methods + jewel socket beside it',
    'Giant\'s Blood + attributes exact: with Manifold Master + Vaal Artefacts need 171 Strength / 93 Dexterity total (Benevolence 66/93, Greatsword 171/62). Verify rounding on weapon tooltips before 1-point attribute buys.',
    'Global Life / Armour / Evasion / Stun Threshold / resistances next — defence nodes must NOT be Weapon Set 1 only, Engage set swaps constantly.',
    'Then Attack / Melee / Sword / Chaos damage, Critical Hit Chance and Critical Damage Bonus, Ignite Magnitude, area (Ruin mastery, Heavy Blade set points).',
    'Later damage notables: Fervour (+1 Maximum Frenzy Charge) only if fourth charge fills without extra Engage press; Short Temper (Rage after spending Frenzy) only if Rageforged II test proves Rage 20-30.',
    'Avoid: pure Physical Damage nodes (low value), bleed, armour-break, physical leech nodes — full chaos conversion makes them dead or near-dead.',
    'Weapon-set points: Set 1 damage/area, Engage set Determination/Parried duration. Listed in text, not modelled in planner v1.',
]
d['keyUniques'] = [
    'Benevolence Commander Sword MAIN hand Set 1 (required level 54, Strength 44, Dexterity 62) — one copy only, about 1.1-1.7 Divine softcore checked 2026-12-28 (stale, falling fast). Rolls: Critical Hit Chance +13% minimum, Added Chaos Damage average at least 210, Ignite Magnitude 240% minimum, Tear Through Reality level 16+ preferred (listings conflict level 13 vs roll 1-20, screenshot copy).',
    'Greentusk x2 Engage set (required level 10, Strength 11, Dexterity 15) — keeper, core Frenzy Charge generation.',
    'Blood Price helmet (owned, required level 51, Strength 73) — Blood Magic, +180 to +220 maximum Life, added Physical Damage from Life Cost converts to Chaos; no resistances, fix elsewhere.',
    'Entropy Grip gloves (+2 Level of all Melee Skills) — keep until replacement has +2 Melee + Life + attack speed/crit + flat damage + resistance together. Leech line helps Engage set only.',
]
d['rotation'] = [
    'Map: Engage -> Eviscerate -> next pack. Always spend 3 Frenzy Charges (Engage gem level 16).',
    'Tear Through Reality optional dash BEFORE Engage to jump to next pack; never required, cooldown 4 seconds.',
    'Rare: War Banner only if Glory already full, place before Engage, fight inside aura.',
    'Boss simple: Engage -> Eviscerate repeat. Boss one extra button: Whispers of the Damned -> Engage -> Eviscerate (best damage per press, cooldown 6 seconds).',
    'Skip core: Berserk (Life drain, no leech = dangerous), Sandblast (armour-break wasted on Chaos), Infernal Cry (conversion unverified), Rending Dash (Blood Loss payoff dead, Tear replaces it).',
]
d['defenses'] = [
    'Unwavering Stance: Cannot be Light Stunned; Heavy Stun after about 3 sprint hits and boss knockback still possible — Dodge Roll telegraphs.',
    'Life 2,400+ at level 73, 2,700+ level 80, 3,000+ endgame if Karui swap passes; Fire/Cold/Lightning Resistance 75/75/75, Chaos Resistance 20% preferred, 30% level 80.',
    'Wind Dancer 30 Spirit: evasion stages + knockback when hit; Dastard Armour Armour/Evasion base fits.',
    'Heavy Belt implicit Stun Threshold 25%+ and Stone Charm in belt; stop Sprinting into packs, Engage to enter.',
    'Recovery is the weakness: Ultimate Life Flask, Life regeneration, life on kill, recoup, Engage Blood Loss seed. No physical leech on Set 1.',
    'Abundance leech overflow buffer before Blood Price Life costs; Berserk skip until recovery proven.',
]
d['budgetUpgrades'] = [
    '1. Benevolence one copy (about 1.1-1.7 Divine Dec 28 2026, stale) — level 70 Claymore interim test first.',
    '2. Dastard Armour + Heavy Belt + Stone Charm — Life/stun fix before damage jewels.',
    '3. Greatsword level 73: Physical DPS 450 minimum, +4 Melee Skills minimum.',
    '4. Eviscerate 20% quality — derived about +42% damage per press (verify quality tooltip text, sources conflict).',
    '5. Stellar Amulet +2 Melee Skills, chaos rings, crit/chaos jewels — only after pack test passes.',
]
d['endgameScaling'] = [
    '+Melee Skill levels: Greatsword +5, amulet +3 (item level 75+), Entropy Grip +2 — Eviscerate damage percent scales hard with gem level.',
    'Fervour +1 Maximum Frenzy Charge with quality derived about +104% per press vs base, only if fourth charge fills free (Opiloti\'s Soul Core / Bait and Switch test). Anoint about 5.58 Divine Dec 24 2026 stale, do not buy before test passes.',
    'Crit + chaos + ignite jewels/runes: Fenumus\' Rune of Agony in Benevolence, Perfect Iron Rune x2 or Citaqualotl\'s Soul Core in Greatsword, Heart of the Well luxury.',
    'Karui Artefacts swap only at 274 Strength / 149 Dexterity with Life 2,700+ and resistances/Chaos 30% maintained, else Vaal stays.',
]
d['mappingTips'] = [
    'Damage boost ranked: Eviscerate 20% quality, always 3 Frenzy Charges, +Melee levels, crit rolls, chaos rings, flat Physical Damage (converts), Greatsword attack speed 17% minimum 23% good, Ruin splash, Magnified Area II map swap.',
    'Normal + magic pack target one Eviscerate press at level 73; if ignite needs seconds to finish pack, quick-kill test fails.',
    'Tear dash pack to pack only; War Banner rares/boss only, never every pack.',
    'Pair attack speed about 1.18-1.22 vs dual Greatsword 1.00 — map feel gain, no extra strikes.',
]
d['bossingTips'] = [
    'Isolated boss no adds: record Engage/Eviscerate presses, time, flask use, lowest Life. Quick-kill pass target 3 Eviscerate presses or fewer, no death, maximum 1 flask.',
    'Whispers of the Damned test must save one full cycle to keep the button.',
    'Sixth support Withering Touch (Withered up to +50% Damage over Time taken) boosts ignite only, not hit; Attrition swap for Withering Presence only on long boss.',
    'Ignite ticks between cycles, crit-based, chance not guaranteed — boss ramp honest, slower than dual Greatsword.',
]
d['leveling'] = [
    'This is a level 70 conversion test build, not a league starter: existing Duelist, Benevolence main + Claymore off interim.',
    'Engage gem to level 16 first, then stop. Eviscerate level with requirements, quality 20% first big upgrade.',
    'Level 73 Greatsword exact build only after level 70 pack/sustain test passes.',
]
d['gaps'] = [
    'ORIGINAL / UNTESTED: no proven Duelist runs Benevolence + Greatsword together on damage set; all damage figures derived.',
    'Pair hit damage about 52-61% of dual Greatsword before tree physical scaling loss; chaos profile/ignite/faster cycle claw back some, not half.',
    'Conflicts: Blood Price added-damage roll, Tear Through Reality granted level (13 vs roll 1-20), Eviscerate quality text, Momentum teleport interaction, Brutality II conversion order derived, Tear weapon scaling undocumented, hit order undocumented, Cannibalism Spirit cost 10 vs 15.',
    'Prices Dec 27-28 2026 stale, no live trade check in this page; screenshot candidate + listing age before paying.',
    'Tree derived/reused from Eviscerate Master at Arms allocation (Unwavering path included), not author-exact; planner tree data GGG 1.0.0, game patch 1.0.1 gap labelled.',
    'Revert condition: normal packs two Eviscerates at 73, flask-empty sustain, stun deaths after Unwavering/Heavy Belt/Stone Charm/Life 2,400, every pack needs War Banner/Tear/flask, or attributes force low Life/uncapped resistances -> dual Greatsword physical + Benevolence dash set.',
]

GEAR = [
    # slot, name, req, minStats, why, downside, price, icon
    ('Weapon Set 1 main hand', 'Benevolence Commander Sword (unique, MAIN hand)', '54, Strength 44, Dexterity 62 (Giant+Manifold+Vaal: 66/93)',
     'Critical Hit Chance roll +13% minimum, good +14-15%; Added Chaos Damage average at least 210, good 240, best 260; Ignite Magnitude 240% minimum, good 270%, best 290-300%; Tear Through Reality level 16+ preferred. Socket Fenumus\' Rune of Agony later.',
     'Chaos Incarnate global conversion, crit, ignite magnitude, Tear dash on main set.', 'Downside: no +Melee Skill levels, physical leech/Herald dead, Parry NOT granted main hand.',
     'About 1.1-1.7 Divine softcore checked 2026-12-28, stale falling; screenshot before pay', 'Benevolence'),
    ('Weapon Set 1 off hand', 'Greatsword two-handed sword (rare, OFF hand; Claymore interim level 70)', '73, Strength 114, Dexterity 41 (Giant+Manifold+Vaal: 171/62); Claymore 51 interim',
     'Physical Damage per Second 450 minimum, 550 good, 650 best; Level of all Melee Skills +4 minimum, +5 good; increased Attack Speed 17% minimum, 23% good; increased Physical Damage 110% minimum, 130% good; increased Critical Hit Chance 57%+ good. Reduced Attribute Requirements roll bonus, check exact listing.',
     '+Melee levels and big hit scale Eviscerate; physical damage converts to Chaos.', 'Downside: base attack speed 1.00, attribute requirement highest piece; elemental/spell rolls wasted.',
     'Check live trade; no current price claimed', 'Greatsword'),
    ('Engage set', 'Greentusk x2 (unique, both hands)', '10, Strength 11, Dexterity 15',
     'Cheapest copies, rolls barely matter. Engage gem level 16 stop = 3 Frenzy Charges.',
     'Frenzy Charge generation + Parried seed, Blood Loss sustain seed.', 'Downside: toy damage, never Eviscerate on this set.',
     'Check live trade', 'Greentusk'),
    ('Helmet', 'Blood Price Fierce Greathelm (unique, owned)', '51, Strength 73',
     'Owned copy: maximum Life +180 to +220, increased Armour 80-100%; read added Physical Damage from Life Cost roll on tooltip (sources conflict).',
     'Blood Magic, high Life/Armour, added damage converts to Chaos.', 'Downside: zero resistances, skills cost Life, recovery flask-dependent.',
     'Owned', 'Blood Price'),
    ('Body armour', 'Dastard Armour (rare)', '65, Strength 67, Dexterity 67',
     'Implicit maximum Life +60-80; explicit maximum Life +140 minimum, +180 good, +220 best; two elemental resistances +31% each minimum, +36% good; increased Armour and Evasion 60% minimum, 80% good; Stun Threshold or Chaos Resistance if cheap. No Spirit modifier needed.',
     'Life + resistances + Wind Dancer evasion base, aura keep (no Kaom).', 'Downside: less Life than Kaom\'s Heart, resistances must cap here and jewellery.',
     'Check live trade', 'Dastard Armour'),
    ('Belt', 'Heavy Belt (rare) + Stone Charm', '50',
     'Implicit increased Stun Threshold 25%+; maximum Life +100 minimum, +140 good; two elemental resistances +31% each; 2 Charm Slots; Strength +25 good. Equip Stone Charm.',
     'Stun threshold fix, Life, resistances.', 'Downside: skip expensive Stun Threshold suffix copies (5 Divine trap).',
     'Check live trade, implicit only cheap', 'Heavy Belt'),
    ('Amulet', 'Stellar Amulet (rare)', 'Check exact copy tooltip',
     'Implicit all Attributes +5-7; Level of all Melee Skills +2 minimum (+3 item level 75+); maximum Life +70 minimum, +100 good; Strength/Dexterity +20-25 if short; resistance or Chaos Resistance; Critical Hit Chance good.',
     '+Melee levels are top damage boost, attributes repair Giant\'s Blood gap.', 'Downside: +3 Melee copy expensive, buy +2 first.',
     'Check live trade', 'Stellar Amulet'),
    ('Ring 1', 'Amethyst / Prismatic / Iron Ring (rare)', 'Check exact copy tooltip',
     'Maximum Life +70 minimum, +100 good; one elemental resistance +31% minimum; increased Chaos Damage 25%+ good 35%+ OR Adds Physical Damage to Attacks 10-20 (converts Chaos); Strength/Dexterity repair if short.',
     'Chaos damage + Life + resistance cap.', 'Downside: mana leech useless with Blood Price, do not pay for it.',
     'Check live trade', 'Stellar Amulet'),
    ('Ring 2', 'Amethyst / Prismatic / Iron Ring (rare)', 'Check exact copy tooltip',
     'Maximum Life +70 minimum, +100 good; one elemental resistance +31% minimum; Chaos Resistance toward 30% total; increased Chaos Damage or flat Physical Damage if cheap.',
     'Chaos Resistance target + Life + cap.', 'Downside: attribute + Life + resistance + chaos together gets expensive, repair one gap per ring.',
     'Check live trade', 'Stellar Amulet'),
    ('Boots', 'Veteran Sabatons (rare)', '65',
     'Movement Speed 25% minimum, 30% good; maximum Life +70 minimum, +100 good; one elemental resistance +31% minimum; attribute or Stun Threshold good.',
     'Map speed + Life + resistance.', 'Downside: movement speed below 25% feels slow between packs.',
     'Check live trade', 'Veteran Sabatons'),
    ('Gloves', 'Entropy Grip (unique, owned, keep)', 'Check owned tooltip',
     '+2 Level of all Melee Skills keep. Replace only with +2 Melee + maximum Life +100 + increased Attack Speed 11% or Critical Hit Chance 24% + flat damage + resistance together.',
     '+Melee levels top damage; leech helps Engage set only.', 'Downside: leech dead on Set 1 chaos hits.',
     'Owned', 'Entropy Grip'),
    ('Jewels and flask', 'Rare jewels + Ultimate Life Flask', 'Flask 60; jewels check tooltip',
     'Jewels minimum three useful modifiers: sword/attack/melee/chaos damage 8-12%, Ignite Magnitude, Critical Damage Bonus 12-18%, increased Attack Speed 2-4%. Ultimate Life Flask core; Stone Charm + Thawing Charm.',
     'Damage boost after core gear; flask is recovery engine.', 'Downside: crit chance no longer rolls regular jewels; luxury jewels skip before test passes.',
     'Check live trade', 'Blood Price'),
]
d['gearBySlot'] = [{'slot': s, 'priorities': w, 'budgetOption': n, 'endgameOption': m, **icon(i)}
                   for s, n, r, m, w, dn, p, i in GEAR]
d['endgameGearGuide'] = {
    'title': 'Benevolence Chaos Executioner gear — buy order one per slot (ORIGINAL/UNTESTED)',
    'note': 'Exact search statistics, required level, why, downside, buy order. Prices Dec 27-28 2026 stale; check live trade + listing age + exact tooltip before buying. Level 70 pack test before expensive pieces.',
    'current': 'Jack level 70: Benevolence main + Claymore off interim test; Greatsword exact build level 73. Attributes target 171 Strength / 93 Dexterity with Vaal.',
    'targets': ['Life 2,400+ level 73, resistances 75/75/75, Chaos Resistance 20-30%',
                'Aura 90/100 Spirit: Wind Dancer + War Banner + Withering Presence',
                'Eviscerate 20% quality, Engage gem 16 stop, always 3 Frenzy Charges',
                'Pack one press, rare 1-2 cycles, boss maximum 3 cycles target'],
    'rows': [{'order': i + 1, 'slot': s, 'name': n, 'req': r, 'status': 'ORIGINAL TEST', 'minStats': m,
              'why': w, 'downside': dn, 'price': p, **icon(ic)}
             for i, (s, n, r, m, w, dn, p, ic) in enumerate(GEAR)],
}
# drop stale endgame keys that may exist
d['endgameGearGuide'].pop('buyOrder', None); d['endgameGearGuide'].pop('skip', None)

d['gemLinks'] = [
    {'skill': 'Eviscerate', 'supports': ['Heightened Charges', 'Close Combat II', 'Momentum', 'Chaos Attunement', 'Brutality II', 'Withering Touch / Magnified Area II'],
     'notes': 'MAIN DAMAGE Set 1 only (Benevolence main + Greatsword off). Hits both weapons, both Chaos. Momentum test A/B vs Rapid Attacks II (teleport interaction uncertain). Brutality II gain extra Physical converts Chaos; NEVER pure Brutality. Sixth: Withering Touch boss ignite, Magnified Area II map. Dead: Heavy Swing, Heft, Vampirism.', **icon('Eviscerate')},
    {'skill': 'Engage', 'supports': ['Rapid Attacks II', 'Charge Profusion II', 'Ancestral Call II'],
     'notes': 'BUTTON 1 Engage set only (Greentusk x2). Gem level 16 STOP = 3 Frenzy Charges. Seeds Blood Loss for kill leech.', **icon('Engage')},
    {'skill': 'Tear Through Reality', 'supports': ['Cooldown Recovery II'],
     'notes': 'Granted by Benevolence, optional dash before Engage, cooldown 4 seconds. Which weapon damage it scales from undocumented — tooltip A/B test.', **icon('Tear Through Reality')},
    {'skill': 'Wind Dancer', 'supports': [], 'notes': 'Aura 30 Spirit ON once: evasion stages, knockback when hit, survival.', **icon('Wind Dancer')},
    {'skill': 'War Banner', 'supports': [], 'notes': '30 Spirit, press rares/boss only at full Glory: 25% more Attack Damage, 25% increased Attack Speed, 10 seconds.', **icon('War Banner')},
    {'skill': 'Withering Presence', 'supports': [], 'notes': 'Aura 30 Spirit ON once: Wither nearby, ignite Damage over Time up to +50%. Attrition swap long boss only. Total aura 90/100 Spirit.', **icon('Withering Presence')},
    {'skill': 'Whispers of the Damned', 'supports': [], 'notes': 'Boss optional extra button before Engage, best damage per press, cooldown 6 seconds. Must save one cycle to keep.', **icon('Whispers of the Damned')},
    {'skill': 'Blood of the Arena', 'supports': [], 'notes': 'Ascendancy granted, no button. Dead on chaos Eviscerate, alive on Engage Blood Loss seed.', **icon('Engage')},
]

d['skillBar'] = {
    'basis': 'suggested',
    'note': 'SUGGESTED keybinds, not official, rebind freely. Map loop TWO buttons Engage + Eviscerate. Tear optional dash, War Banner/Whispers boss optional. Wind Dancer/Withering Presence toggles ON once.',
    'slots': [
        {'key': 'LMB', 'skill': 'Move', 'use': 'Movement only', 'stage': 'Always'},
        {'key': 'Q', 'skill': 'Engage', 'use': 'BUTTON 1 fill 3 Frenzy Charges (Greentusk set auto swap)', 'stage': 'Every pack'},
        {'key': 'RMB', 'skill': 'Eviscerate', 'use': 'BUTTON 2 spend charges, Set 1 Benevolence + Greatsword', 'stage': 'Every pack'},
        {'key': 'Space', 'skill': 'Dodge Roll', 'use': 'Escape telegraphs', 'stage': 'Defence'},
        {'key': 'E', 'skill': 'Tear Through Reality (optional)', 'use': 'Dash to next pack before Engage', 'stage': 'Map optional'},
        {'key': 'R', 'skill': 'Whispers of the Damned (boss optional)', 'use': 'Before Engage on boss only', 'stage': 'Boss optional'},
        {'key': 'Ctrl+Q', 'skill': 'Wind Dancer / Withering Presence', 'use': 'Auras ON once, 90/100 Spirit with War Banner', 'stage': 'Buff ON'},
    ],
    'rotation': d['rotation'],
}

pick = [
    ('Level 70 test', 'skill', 'Eviscerate', 'Main damage Set 1 only; quality 20% first big upgrade', None),
    ('Level 70 test', 'skill', 'Engage', 'Frenzy Charges, gem 16 stop', None),
    ('At swap', 'support', 'Heightened Charges', 'Charge value doubled chance', 'Eviscerate'),
    ('At swap', 'support', 'Close Combat II', '30% more Attack Damage within 1m', 'Eviscerate'),
    ('At swap test', 'support', 'Momentum', '40% more after moving; A/B vs Rapid Attacks II', 'Eviscerate'),
    ('At swap', 'support', 'Chaos Attunement', 'Gain 20% damage as extra Chaos', 'Eviscerate'),
    ('At swap', 'support', 'Brutality II', 'Gain 30% extra Physical converts Chaos; never pure Brutality', 'Eviscerate'),
    ('Boss/map sixth', 'support', 'Withering Touch / Magnified Area II', 'Boss ignite or map area swap', 'Eviscerate'),
    ('Engage set', 'support', 'Rapid Attacks II', 'Engage speed', 'Engage'),
    ('Engage set', 'support', 'Charge Profusion II', 'Charge generation', 'Engage'),
    ('Engage set', 'support', 'Ancestral Call II', 'Engage hit reliability', 'Engage'),
    ('Aura', 'spirit', 'Wind Dancer', '30 Spirit survival', None),
    ('Aura', 'spirit', 'Withering Presence', '30 Spirit ignite damage', None),
    ('Boss', 'spirit', 'War Banner', '30 Spirit boss damage, total 90/100', None),
    ('Sockets', 'jeweller', 'Greater Jeweller\'s Orb', 'Eviscerate sockets before luxury jewels', 'Eviscerate'),
]
d['gemPickOrder'] = [{'order': i + 1, 'when': w, 'gemType': t, 'pick': p, 'why': y,
                      **({'forSkill': f} if f else {})} for i, (w, t, p, y, f) in enumerate(pick)]
d['gemPickOrderBasis'] = 'derived'
d['gemPickOrderConfidence'] = 'low'
d['gemPickOrderGaps'] = ['Original untested support order; Momentum and Brutality II conversion derived, tooltip/A-B verify.',
                         'Support tiers/requirements check in-game menu before cutting.']
d['gemLevelGuide'] = [
    {'skill': 'Engage', 'priority': '1 — to 16 only', 'action': 'Level to gem 16 then stop', 'target': '16',
     'requirement': 'Gem 16 character 66, Strength 64, Dexterity 64', 'quality': 'Low', 'why': '3 Frenzy Charges one hit'},
    {'skill': 'Eviscerate', 'priority': '2 — highest', 'action': 'Level with requirements, quality 20% first', 'target': '20',
     'requirement': 'Gem 20 character 90, Strength 86, Dexterity 86; weapons binding constraint', 'quality': '20% first',
     'why': '+1 strike per charge derived about +42% per press, verify tooltip'},
    {'skill': 'Tear Through Reality', 'priority': '3', 'action': 'Granted by Benevolence, buy level 16+ copy', 'target': '16+',
     'requirement': 'Benevolence equipped Set 1', 'quality': 'Later', 'why': 'Optional dash'},
    {'skill': 'Wind Dancer', 'priority': '4', 'action': 'Level as attributes allow', 'target': '30 Spirit',
     'requirement': 'Check tooltip', 'quality': 'Later', 'why': 'Survival aura'},
    {'skill': 'War Banner', 'priority': '5', 'action': 'Level as attributes allow', 'target': '30 Spirit',
     'requirement': 'Check tooltip', 'quality': 'Later', 'why': 'Boss damage'},
    {'skill': 'Withering Presence', 'priority': '6', 'action': 'Level as attributes allow', 'target': '30 Spirit, total 90/100',
     'requirement': 'Check tooltip', 'quality': 'Later', 'why': 'Ignite damage aura'},
    {'skill': 'Whispers of the Damned', 'priority': '7', 'action': 'Boss optional, level late', 'target': 'Check tooltip',
     'requirement': 'Check tooltip', 'quality': 'Later', 'why': 'Boss extra button test'},
    {'skill': 'Blood of the Arena', 'priority': '8', 'action': 'Ascendancy granted', 'target': 'Granted',
     'requirement': 'Pit Fighter ascendancy', 'quality': 'n/a', 'why': 'Engage Blood Loss seed'},
]
d['gemLevelNote'] = 'Gem levels max 20 from uncut gems. Engage 16 stop. Eviscerate quality 20% before luxury jewels. Attribute capacity check support colours in menu.'

d['gameplaySteps'] = {
    'note': 'ORIGINAL/UNTESTED. Map Engage -> Eviscerate. Set 1 Benevolence main + Greatsword off (Claymore level 70 interim), Engage Greentusk set, locks automatic swap. Tear optional dash, Whispers boss optional. Aura 90/100 Spirit toggles ON once.',
    'play': [
        {'id': 'pack', 'title': 'Normal pack — Engage, Eviscerate', 'tag': 'Every pack', 'skills': ['Engage', 'Eviscerate'],
         'steps': ['Engage once, 3 Frenzy Charges fill.', 'Eviscerate once, both weapons hit Chaos, pack must die one press at level 73 test.', 'Tear dash to next pack optional.']},
        {'id': 'rare', 'title': 'Rare — War Banner if Glory full', 'tag': 'Rare', 'skills': ['War Banner', 'Engage', 'Eviscerate'],
         'steps': ['War Banner only if Glory full.', 'Engage, Eviscerate, rare target 1-2 cycles.']},
        {'id': 'boss', 'title': 'Boss — Whispers optional', 'tag': 'Boss', 'skills': ['Whispers of the Damned', 'Engage', 'Eviscerate'],
         'steps': ['Whispers before Engage optional.', 'Engage, Eviscerate repeat, target maximum 3 cycles, Dodge Roll telegraphs, flask recovery.']},
    ],
}
d['stepByStepNote'] = 'Original untested checkpoints: level 70 interim test, level 73 exact build, quality/boss test, revert condition.'
d['stepByStepGuide'] = [
    {'stage': 'Stage 1 · Level 70 interim test', 'levels': '70', 'goal': 'Benevolence main + Claymore off pack/sustain pass before Greatsword spend',
     'gear': ['Benevolence one copy rolls above', 'Claymore owned off hand', 'Dastard Armour, Heavy Belt, Stone Charm', 'Unwavering Stance allocated'],
     'tree': ['Unwavering Stance leveling path', 'Vaal Artefacts ascendancy for attributes'],
     'gems': ['Engage 16 stop', 'Eviscerate supports Heightened/Close Combat/Momentum test/Chaos Attunement/Brutality II', 'Aura Wind Dancer + War Banner + Withering Presence 90/100'],
     'play': ['Same map tier physical baseline: one Engage, one Eviscerate normal pack, rare maximum 2 cycles, Life not steady fall, no Light Stun. Fail sustain/two-cycle -> Benevolence dash set revert, do not wait 73.']},
    {'stage': 'Stage 2 · Level 73 exact build', 'levels': '73', 'goal': 'Greatsword off hand, 171 Strength / 93 Dexterity, Life 2,400+, resistances capped',
     'gear': ['Greatsword Physical DPS 450+, +4 Melee minimum', 'Stellar Amulet +2 Melee', 'Chaos rings, Veteran Sabatons'],
     'tree': ['Giant\'s Blood, Unwavering Stance, Life/Armour/Evasion, chaos/crit damage'],
     'gems': ['Eviscerate quality 20%', 'Sixth Withering Touch boss / Magnified Area II map'],
     'play': ['Normal+magic one press, rare 1-2 cycles, boss maximum 3 cycles target, no stun death 10 packs. Record tier, presses, deaths, flask.']},
    {'stage': 'Stage 3 · Endgame test', 'levels': '80+', 'goal': 'Crit/chaos jewels, +5 Greatsword, Karui only if attributes solved',
     'gear': ['Fenumus\' Rune of Agony Benevolence socket', 'Perfect Iron Rune x2 Greatsword', 'Heart of the Well luxury only'],
     'tree': ['Fervour only if fourth charge free', 'Karui swap only 274/149 + Life 2,700+'],
     'gems': ['Whispers boss must save one cycle', 'Attrition long boss swap only'],
     'play': ['Revert dual Greatsword physical + Benevolence dash set if checkpoints fail.']},
]
# gear progression stages reuse rows
rows = d['endgameGearGuide']['rows']
d['gearProgression'] = {
    'basis': 'derived stages, verified required levels, original untested',
    'note': 'Stage 1 level 70 Claymore interim, Stage 2 level 73 Greatsword exact, Stage 3 endgame. Full statistics in gear rows.',
    'stages': [
        {'stage': 'Stage 1 · Level 70 interim test', 'levels': '70', 'note': 'Pack/sustain pass before Greatsword spend.', 'rows': rows[:6]},
        {'stage': 'Stage 2 · Level 73 exact build', 'levels': '73', 'note': 'Greatsword + attributes 171/93 + Life/resistance targets.', 'rows': rows},
        {'stage': 'Stage 3 · Endgame', 'levels': '80+', 'note': '+5 Greatsword, quality, jewels/runes, Karui only if attributes solved.', 'rows': rows},
    ],
}

# tree: reuse nodeIds (Unwavering included), update notes/ascendancy target
ta = d['treeAllocation']
ta['source'] = ('Derived/reused Eviscerate Master at Arms allocation on GGG 1.0.0 tree (Unwavering Stance '
                '4-point path included), Vaal Artefacts for Giant\'s Blood attributes. Original untested build, '
                'not author-exact. Weapon-set points in passivePriorities, not planner v1.')
ta['gaps'] = ['Derived tree, not author-exact; weapon-set points listed in text, not allocated in planner v1',
              'Giant\'s Blood mandatory Set 1 mix; attributes 171 Strength / 93 Dexterity with Manifold + Vaal',
              'Unwavering Stance: Cannot be Light Stunned; Heavy Stun/knockback still possible, keep Stone Charm + Life.']
ta['attributeNote'] = ('Vaal build: 171 Strength / 93 Dexterity (Benevolence 66/93, Greatsword 171/62 after '
                       'Giant triple + Manifold/Vaal 50% reduction). Karui needs 274/149. Gem 20 needs 86/86, '
                       'weapons binding. Verify tooltip rounding.')
ta['note'] = '123/123 passive, Unwavering Stance in leveling path. Set 1 Benevolence main + Greatsword off, Engage Greentusk set. ORIGINAL/UNTESTED.'
for t in ta['ascendancyTargets']:
    if t['name'] == 'Traditions of Combat':
        t['why'] = 'Traditions of Combat -> Vaal Artefacts: 30% reduced weapon requirements (171/93 total). Karui later only if 274/149 without dropping Life/resistances'
    if t['name'] == 'Formative Years':
        t['why'] = 'Formative Years -> Pit Fighter (Blood of the Arena): Engage Blood Loss seed, Eviscerate kill leech (chaos hits cause no Blood Loss)'
    if t['name'] == 'Manifold Master':
        t['why'] = 'Manifold Master: third weapon set + mastery per set (Set 1 Ruin, Engage Determination) + 20% reduced weapon requirements'

k['builds'] = [x for x in k['builds'] if x['id'] != 'benevolence-chaos-executioner'] + [b]
k['meta']['researchedAt'] = '2026-12-29'
note = ' Benevolence Chaos Executioner #31 added 2026-12-29 (ORIGINAL/UNTESTED Benevolence main + Greatsword off Set 1 chaos Eviscerate, 31 builds).'
if 'Benevolence Chaos Executioner #31' not in k['meta'].get('detailResearch', ''):
    k['meta']['detailResearch'] = k['meta'].get('detailResearch', '') + note
have = {s.get('url') for s in k['sources']}
for s in SOURCES:
    if s['url'] not in have:
        k['sources'].append({'name': s['title'], 'type': 'guide', 'url': s['url'],
                             'use': 'Benevolence Chaos Executioner #31 original untested'})
P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('builds', len(k['builds']), 'gear rows', len(rows), 'gemLinks', len(d['gemLinks']),
      'tree', ta['points'], 'icons', len(GI))
