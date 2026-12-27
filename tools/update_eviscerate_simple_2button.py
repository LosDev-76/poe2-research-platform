#!/usr/bin/env python3
"""Eviscerate Master at Arms -> Jack's SIMPLE 2-BUTTON physical version (2026-12-28).

Jack chose Engage + Eviscerate only for packs, rares and bosses, converting his
recorded level 50 Cyclone Master at Arms Duelist (Dec 21 record, verify current).
Full-guide extras are removed from the recommended setup and named once as
explicitly skipped. Herald of Blood / Attrition stay passive Spirit only.
Sources checked 2026-12-28: Mobalytics 2-Button Eviscerate Duelist (updated
Dec 16 2026, level 94 Tier 15/bosses same two buttons), Mobalytics Definitiv
(updated Dec 21 2026), existing page support-tier data. No prices as current.
Idempotent. Then: python3 research_engine.py export
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
b = [x for x in k['builds'] if x['id'] == 'eviscerate-master-at-arms'][0]
d = b['detail']

SKIPPED = ("Skipped on purpose in Jack's simple version (full-guide extras, NOT part of "
           "this build, do not socket or press them): Infernal Cry, Sandblast, War Banner, "
           "Intimidate, Charged Slash, Bloodied Blade, Gladiator's Prowess.")

b['name'] = 'Eviscerate Master at Arms — Simple 2-Button'
b['difficulty'] = 'Easy'
b['creator'] = 'Mobalytics 2-Button Eviscerate Duelist (Dec 16 2026) + Definitiv/Mobalytics (Dec 21 2026) synthesis for Jack'
b['summary'] = (
    "Jack's simple 2-button physical version, chosen 2026-12-28: Engage fills Frenzy Charges, "
    "Eviscerate spends them and teleports strike to strike through the pack — the same two buttons "
    "for normal packs, rares and bosses, nothing else to press. Mobalytics 2-Button guide (updated "
    "Dec 16 2026) plays exactly this loop at level 94 in Tier 15 maps and on bosses. Kills during "
    "Eviscerate add strikes and grow its area, so a normal pack dies inside one chain: instant area "
    "kill, no damage-over-time spread and no single-target extraction step. Herald of Blood stays "
    "only as a passive always-on Spirit skill (not a rotation button); Attrition only if it already "
    "fits his Spirit, also passive. Downside, stated plainly: boss kills are slower than full-guide "
    "versions that stack cry/banner buffs before the burst — Jack trades that damage for a rotation "
    "he cannot forget. GPU: teleport slash chains plus Herald explosions are moderate effect density "
    "on his GTX 1660 SUPER (analysis, unmeasured) — temperature/frame-rate checkpoint on the first map "
    "before any large spend.")
b['strengths'] = [
    'Only 2 active buttons everywhere: Engage, then Eviscerate — packs, rares and bosses use the identical loop',
    'Proven shape: Mobalytics 2-Button guide level 94 clears Tier 15 maps and bosses with these same two buttons (updated Dec 16 2026)',
    'Pack kill is instant area damage: 3 strikes per Frenzy Charge, kills extend the chain and grow area up to +100% — no pack damage-over-time needed',
    'No reroll for Jack: his Duelist is already Master at Arms and past the level 41 Eviscerate unlock (level 50 record, Dec 21 — verify current)',
    'Cheap core: one Greentusk he already owns, a second Greentusk, and a rare physical two-handed sword; no required expensive unique',
    'Passive help only: Herald of Blood always on, Attrition only if Spirit already fits — neither is ever pressed in the rotation',
]
b['weaknesses'] = [
    'Slower bosses than full-guide versions: no cry/banner buff stack before Eviscerate, so expect more Engage + Eviscerate cycles per boss — count them at the checkpoint',
    'Weapon-set discipline is mandatory: Eviscerate locked to the damage sword set, Engage locked to the Greentusk set; wrong set means Eviscerate swings a level 10 utility sword and nothing on screen warns you',
    'Engage below gem level 16 gives only 1-2 Frenzy Charges and the build feels broken; press Engage twice until gem level 16, then stop levelling Engage there',
    'Eviscerate cannot start at zero Frenzy Charges: Engage must land first, every cycle, including on bosses with no pack around',
    'Melee teleport range: boss slams and ground effects still hit you between chains; armour/evasion hybrid, not Titan tanky',
    'Mana hungry: Leech of Physical Attack Damage as Mana on gloves or ring is a required checkpoint, not a luxury',
    'GPU moderate effect density on GTX 1660 SUPER (analysis, unmeasured): long teleport chains plus Herald explosions — checkpoint before large spends',
]
b['skills'] = ['Eviscerate', 'Engage',
               'Herald of Blood — passive Spirit, not a button',
               'Attrition — passive optional Spirit, not a button']
b['supports'] = ("Eviscerate: Heightened Charges, Momentum (test — see note), Vampirism, Heavy Swing, "
                 "Close Combat II. Engage: Rapid Attacks II, Charge Profusion II, Ancestral Call II. "
                 "Herald of Blood and Attrition: no supports needed, passive Spirit only.")
b['gear'] = ['Rare two-handed sword with high Physical Damage (damage weapon set, Eviscerate only)',
             'Greentusk x2 unique one-handed sword (Engage weapon set, off hand mandatory, second copy main hand)',
             'Maximum Life, Armour and Evasion, elemental resistances capped, Leech of Physical Attack Damage as Mana on gloves or ring']
b['passive'] = ("Duelist start: two-handed sword damage, Frenzy Charge, Rage, maximum Life and "
                "Armour/Evasion notables. Recommended allocation on this page is derived from "
                "priorities (123/123), not an author's exact tree — Jack compares it against his "
                "current Cyclone allocation and refunds only Cyclone-only nodes after the pack test passes.")
b['progression'] = {
    'leveling': [
        'Jack conversion (recorded level 50, verify current): no reroll, test Engage + Eviscerate before any passive refund.',
        'Cut Eviscerate with an Uncut Skill Gem level 11 (required level 41, Strength 41, Dexterity 41 on the damage set).',
        'Engage gem level target 16 and stop there: gem level 1-7 = 1 Frenzy Charge per hit, 8-15 = 2, 16 = 3.',
    ],
    'earlyMaps': [
        'Cap elemental resistances at 75% on the character sheet in maps, maximum Life on every rare slot, mana leech checkpoint passed.',
        'Upgrade the two-handed sword Physical Damage first; Greentusk rolls barely matter.',
    ],
    'endgame': [
        "Giant's Blood second two-handed sword only when the tripled Strength/Dexterity requirements are met — luxury, never required for the 2-button loop.",
        'Scale sword Physical Damage and Level of all Melee Skills on gloves/amulet; extra Eviscerate levels raise mana cost, recheck mana after each upgrade.',
    ],
    'kind': 'ai-analysis',
    'note': 'Simple 2-button synthesis from the Dec 16 / Dec 21 2026 Mobalytics guides; verify supports against in-game tooltips before cutting.',
}
b['verification'] = ("Simple 2-button version checked 2026-12-28 against Mobalytics 2-Button Eviscerate "
                     "Duelist (updated Dec 16 2026) and Mobalytics Definitiv (updated Dec 21 2026), patch 1.0.1. "
                     "Jack's character numbers are his Dec 21 record — verify current level, tree, gear and gems in game.")

# ---- detail ----
d['ascendancyOrder'] = [
    '1. Manifold Master — third weapon set plus a free Weapon Mastery per set (Ruin splash on the damage set, Determination on the Greentusk set). This is what makes the automatic Engage/Eviscerate weapon swap clean; verify Jack already has it before assuming three sets.',
    '2. Formative Years -> Blood of the Arena — Blood Loss and Life leech sustain for the physical version.',
    '3. Traditions of Combat — Karui Artefacts (+200 maximum Life per RaidDex) or Vaal Artefacts (reduced martial-weapon requirements); guides differ, verify the exact variant name and effect on Jack\'s ascendancy screen before allocating.',
    '4. Defensive Styles -> Abundance / Life Leech Overflow — leech overfills maximum Life. Order of points 2-4 varies between guides; the endgame node set is the same, so do not refund ascendancy points just to match this order.',
]
d['bossingTips'] = [
    'Boss loop is identical to packs: Engage once (twice below Engage gem level 16), Eviscerate once, dodge the telegraph, repeat. No opener, no buff sequence.',
    'Count Engage + Eviscerate cycles to kill at the first boss checkpoint and write the number down; that count is the pass/fail measure for this simple version.',
    'Cycles feel too many: check in order — weapon-set lock first, Engage gem level 16 second, sword Physical Damage third, mana fourth. Do not add extra active skills to fix it.',
    'Downside accepted: without full-guide buff stacking the boss takes more cycles. If the counted cycles are miserable, upgrade the sword before reconsidering the build shape.',
]
d['budgetUpgrades'] = [
    '1. Second Greentusk (cheapest copy, rolls barely matter) — Jack already owns one from his Cyclone setup (Dec 21 record, verify)',
    '2. Rare two-handed sword Physical Damage (Claymore base required level 51, Greatsword required level 73)',
    '3. Leech of Physical Attack Damage as Mana on gloves or ring, only if the mana checkpoint fails',
    '4. Maximum Life and elemental resistance rares, boots with increased Movement Speed',
    "5. Level of all Melee Skills +2 gloves and amulet; Giant's Blood second two-handed sword last, luxury only",
]
d['defenses'] = [
    'Armour and Evasion hybrid rare gear, maximum Life on every slot, elemental resistances capped at 75% on the sheet in maps',
    'Blood of the Arena Life leech, Defensive Styles leech overflow when allocated',
    'Herald of Blood passive always on; Attrition passive only if it already fits total Spirit — neither adds a button',
    'Mana sustain from Leech of Physical Attack Damage as Mana (gloves or ring) once the checkpoint shows it is needed',
]
d['endgameScaling'] = [
    'Sword Physical Damage first, then increased Attack Speed and Level of all Melee Skills (gloves/amulet)',
    'Maximum Life and Armour/Evasion on rare gear (Definitiv guide: helmet and body armour 150+ maximum Life endgame)',
    "Giant's Blood dual two-handed swords as a late luxury when attributes allow — the 2-button loop does not change",
]
d['gaps'] = [
    SKIPPED,
    'No timed boss kill for the buff-free simple version found; boss speed is measured by Jack counting cycles at his checkpoint, not claimed here.',
    'Momentum support: guides include it, but its value on a teleporting strike is uncertain (distance travelled may not register the way it does on a walking attack). Labelled test/alternative on this page — if pack clear feels unchanged with and without it, swap in the next damage support his tooltip allows.',
    'Ascendancy order and Traditions of Combat variant differ between guides; verify exact names/effects on Jack\'s screen.',
    'GPU effect density is analysis only, no temperature or frame-rate measurement on GTX 1660 SUPER.',
    'Minimum gear numbers are derived shopping floors, not guide-published rolls; no price is claimed current — check live trade before buying.',
    'Fire version is a separate page (build #26 Oro Fire Eviscerate) with self-burn and heavier GPU load; this page is the physical simple version Jack chose 2026-12-28.',
    "Jack's current level, passive allocation, ascendancy points, gear and gem levels are unconfirmed since the Dec 21 record — the conversion checklist says verify each one.",
]
d['gemLinks'] = [
    {'skill': 'Eviscerate',
     'supports': ['Heightened Charges', 'Momentum', 'Vampirism', 'Heavy Swing', 'Close Combat II'],
     'notes': ('BUTTON 2 — main damage, locked to weapon set 1 (damage two-handed sword) only. '
               'Cut with Uncut Skill Gem level 11: required level 41, Strength 41, Dexterity 41 on the damage set. '
               'Consumes all Frenzy Charges, 3 strikes per charge, kills extend the chain. '
               'Support pick order: Heightened Charges first (Uncut Support Gem level 2, area level 16 or higher), '
               'Vampirism (Uncut Support Gem level 1), Momentum (test it — value on a teleporting strike is uncertain, '
               'swap out if clear feels identical), Heavy Swing (tier 4, area level 45 or higher), '
               'Close Combat II last (tier 5, area level 55 or higher).')},
    {'skill': 'Engage',
     'supports': ['Rapid Attacks II', 'Charge Profusion II', 'Ancestral Call II'],
     'notes': ('BUTTON 1 — Frenzy Charge generator, locked to the Greentusk weapon set only. '
               'Greentusk in the off hand is mandatory: Engage applies Parried and consumes it for Frenzy Charges, '
               'no manual parry press. Second Greentusk in the main hand keeps Parried on the target, best for bosses. '
               'Gem level target 16 and STOP there: gem level 1-7 = 1 charge per hit, 8-15 = 2, 16 = 3; '
               'higher levels only raise mana cost. Supports in pick order as their tiers become available: '
               'Rapid Attacks II (tier 4, area level 45 or higher), Charge Profusion II, Ancestral Call II '
               '(tier 5, area level 55 or higher); use the tier I version until the tier II cut is available, '
               'check the uncut support menu tooltip for the exact tier before cutting.')},
    {'skill': 'Herald of Blood',
     'supports': [],
     'notes': ('PASSIVE Spirit skill, always on, NOT a rotation button: turn it on once (30 Spirit) and never press it '
               'in combat. Jack already runs it (Dec 21 record, 103 total Spirit with Attrition — verify current).')},
    {'skill': 'Attrition',
     'supports': [],
     'notes': ('PASSIVE optional Spirit skill, NOT a rotation button: keep it only if it already fits Jack\'s total '
               'Spirit alongside Herald of Blood (30 Spirit; 60 total reserved with both). If Spirit is short, drop Attrition '
               'first — the Engage + Eviscerate loop does not need it. Do not add a 100-Spirit aura; it does not fit '
               'his recorded 103 total Spirit with Herald of Blood and Attrition already running.')},
]
d['keyUniques'] = [
    'Greentusk x2 (Engage weapon set, both hands, required level 10, Strength 11, Dexterity 15)',
    'No other required unique — rare physical two-handed sword and rare Life/resistance gear carry the build',
    "Oro's Sacrifice belongs to the separate fire page (build #26 Oro Fire Eviscerate), not this physical version",
]
d['leveling'] = [
    'Jack conversion first (he is not levelling from 1): recorded level 50 Cyclone Master at Arms, Dec 21 — verify current level, then follow the Stage 1 checklist on this page. No reroll.',
    'Eviscerate unlocks at required level 41 (Uncut Skill Gem level 11, Strength 41, Dexterity 41 on the damage set); Jack is already past it.',
    'Engage gem: level 1-7 = 1 Frenzy Charge per hit, 8-15 = 2, 16 = 3. Level Engage to 16 as first gem priority, then stop — higher only costs mana.',
    'Weapon sets: Eviscerate locked to weapon set 1 (best rare two-handed sword); Engage locked to the Greentusk set (Greentusk off hand mandatory, second Greentusk main hand). Lock both in the Skills panel so the swap is automatic.',
    'Spirit: Herald of Blood passive always on (30 Spirit). Attrition passive only if total Spirit already fits both (60 reserved); drop Attrition first if short.',
    'Fresh-character note: before level 41 there is no Eviscerate, so a brand-new Duelist levels with other sword skills and swaps at 41 — that path is not Jack\'s conversion and its skills are not part of this build.',
]
d['mappingTips'] = [
    'Pass checkpoint: one Engage + one Eviscerate per normal pack. Three cycles on a normal pack means sword Physical Damage is too low — upgrade the sword before anything else.',
    'Do not press Engage again while Eviscerate is still chaining; it cuts the chain short. Wait for the chain to end, then Engage the next pack.',
    'Below Engage gem level 16, press Engage twice before Eviscerate; reaching gem level 16 is the first gem priority.',
    'Mana checkpoint: after five packs in a row mana must not be empty; if it is, buy Leech of Physical Attack Damage as Mana on gloves or ring.',
    'GPU checkpoint on the first map: note temperature and frame rate during long chains on the GTX 1660 SUPER before any large spend.',
]
d['passivePriorities'] = [
    'Keep first: maximum Life, Armour/Evasion, two-handed sword Physical Damage, Frenzy Charge generation',
    'Core notables on the derived tree: Devastation, Combat Prowess, Singular Purpose, Overwhelm, Tempered Defences, Blade Catcher',
    'Refund only Cyclone-only nodes, and only after the pack checkpoint passes on the current tree',
    "Endgame luxury: Giant's Blood second two-handed sword when tripled attribute requirements are met — never required",
]
d['rotation'] = [
    'Normal pack: Engage once, Eviscerate once. Repeat pack to pack. That is the whole rotation.',
    'Rare enemy: Engage, Eviscerate, repeat until dead; dodge roll out of its slam between cycles. Same two buttons.',
    'Boss: Engage, Eviscerate, dodge the telegraph, repeat; count the cycles. Same two buttons, no opener.',
    'Passive only: Herald of Blood always on; Attrition only if Spirit already fits. Neither is pressed.',
]
d['sources'] = [
    {'creator': 'Mobalytics (updated Dec 16 2026)', 'title': '2-Button Eviscerate Duelist | Leveling to T15',
     'url': 'https://mobalytics.gg/poe-2/profile/sloopist-3o4klj/builds/cdcc6c1d-a12f-4b0d-81e2-4b6a992bac2b'},
    {'creator': 'Definitiv / Mobalytics (updated Dec 21 2026)', 'title': 'Definitiv Guide to Eviscerate Master at Arms',
     'url': 'https://mobalytics.gg/poe-2/profile/cyclon-definitiv/builds/definitiv-guide-to-eviscerate-master-at-arms-1-0?weaponSet=set3'},
    {'creator': 'RaidDex (published Dec 13 2026)', 'title': 'Eviscerate Master at Arms Build',
     'url': 'http://raiddex.com/en/path-of-exile-2/builds/eviscerate-master-at-arms'},
    {'creator': 'Grinding Gear Games', 'title': 'GGG 1.0.1 patch notes',
     'url': 'https://pathofexile2.com/community/post/24252'},
]
b['sources'] = [s['url'] for s in d['sources']]
d['verification'] = (
    'Simple 2-button version researched 2026-12-28, patch 1.0.1: Mobalytics 2-Button Eviscerate Duelist '
    'updated Dec 16 2026 (level 94, same two buttons Tier 15 maps and bosses; swap at 41 with Greentusk + '
    'Uncut Skill Gem level 11; Strength 41 / Dexterity 41 on damage set; Greentusk off hand, second main hand; '
    'Engage 1 charge below gem 8, 2 at gem 8-15, 3 at gem 16; lock weapon sets, automatic swap; do not Engage '
    'early or the chain cuts). Mobalytics Definitiv updated Dec 21 2026 (at least 1 Greentusk, preferably 2, '
    'off hand mandatory; Engage gem level 16 maximum charges; high maximum Life / Armour rare gear; '
    'Level of all Melee Skills +2 gloves/amulet; helmet/body armour 150+ maximum Life). Support tiers from '
    'existing page data: Heightened Charges Uncut Support level 2 area 16+, Vampirism Uncut Support level 1, '
    'Heavy Swing tier 4 area 45+, Close Combat II tier 5 area 55+, Rapid Attacks II tier 4 area 45+, '
    'Ancestral Call II tier 5 area 55+; Charge Profusion II tier labelled check-in-menu, not asserted. '
    'Momentum value on teleporting strikes labelled uncertain/test. Sword bases: Claymore required level 51, '
    'Greatsword required level 73. Minimum gear numbers are derived shopping floors, labelled; no price claimed current.')
d['gemPickOrderBasis'] = 'derived'
d['gemPickOrderConfidence'] = 'medium'
d['gemPickOrderGaps'] = [
    'Support pick order derived from the Dec 16 / Dec 21 2026 Mobalytics links; no single published pick order.',
    'Momentum is a test slot: if clear feels identical without it, replace it with the next damage support the tooltip allows.',
    'Charge Profusion II exact uncut tier not asserted — check the uncut support menu before cutting; tier I until then.',
]
def pick(order, when, gtype, name, why, for_skill=None):
    p = {'order': order, 'when': when, 'gemType': gtype, 'pick': name, 'why': why}
    if for_skill:
        p['forSkill'] = for_skill
    return p
d['gemPickOrder'] = [
    pick(1, 'Jack conversion · Uncut Skill Gem level 11', 'skill', 'Eviscerate',
         'BUTTON 2, main damage. Required level 41, Strength 41, Dexterity 41 on damage set. Lock weapon set 1 only.'),
    pick(2, 'Already owned / cut early', 'skill', 'Engage',
         'BUTTON 1, Frenzy Charge generator. Lock Greentusk set only. Level to gem 16 first priority, then stop.'),
    pick(3, 'At swap · Uncut Support level 2, area 16+', 'support', 'Heightened Charges',
         'First Eviscerate support: more value from every Frenzy Charge spent.', 'Eviscerate'),
    pick(4, 'At swap · Uncut Support level 1', 'support', 'Vampirism',
         'Life leech sustain while teleporting through packs.', 'Eviscerate'),
    pick(5, 'At swap · test slot', 'support', 'Momentum',
         'Guides include it; value on a teleporting strike is uncertain — test with/without, swap if identical.', 'Eviscerate'),
    pick(6, 'Area 45+ · tier 4', 'support', 'Heavy Swing',
         'Next Eviscerate damage support when its tier unlocks.', 'Eviscerate'),
    pick(7, 'Area 55+ · tier 5', 'support', 'Close Combat II',
         'Final Eviscerate support; use tier I Close Combat until tier II is available.', 'Eviscerate'),
    pick(8, 'Area 45+ · tier 4', 'support', 'Rapid Attacks II',
         'Faster Engage hit so the cycle starts sooner; tier I until then.', 'Engage'),
    pick(9, 'As tier allows · check menu', 'support', 'Charge Profusion II',
         'Extra Frenzy Charges from Engage; tier I until the tier II cut shows in the menu.', 'Engage'),
    pick(10, 'Area 55+ · tier 5', 'support', 'Ancestral Call II',
         'Engage strikes additional nearby enemies; tier I until then.', 'Engage'),
    pick(11, 'Passive Spirit · already running', 'spirit', 'Herald of Blood',
         'Always on, 30 Spirit, never pressed. Not a rotation button.'),
    pick(12, 'Passive Spirit · only if it fits', 'spirit', 'Attrition',
         'Optional passive, 30 Spirit. Drop first if total Spirit is short. Never pressed.'),
    pick(13, 'Every higher uncut skill gem', 'skill', 'Level Eviscerate first; Engage stops at gem level 16',
         'Gems do not level from combat. Engage past 16 only raises mana cost.'),
    pick(14, 'Area 25+', 'jeweller', "Lesser Jeweller's Orb → 3rd support socket",
         'Eviscerate link first.', 'Eviscerate'),
    pick(15, 'Area 45+', 'jeweller', "Greater Jeweller's Orb → 4th support socket",
         'Eviscerate link again (Heavy Swing slot).', 'Eviscerate'),
    pick(16, 'Area 65+', 'jeweller', "Perfect Jeweller's Orb → 5th support socket",
         'Finish the Eviscerate link (Close Combat II slot).', 'Eviscerate'),
]
d['skillBar'] = {
    'basis': 'suggested',
    'note': ('SUGGESTED keybinds, not official, rebind freely. Jack simple version: exactly TWO combat buttons. '
             'Engage and Eviscerate get the two easiest keys; '
             'every other combat key is cleared so there is nothing to remember or press by accident. '
             'Herald of Blood / Attrition are passive Spirit toggles, turned on once, never on the combat bar.'),
    'slots': [
        {'key': 'LMB', 'skill': 'Move', 'use': 'Movement / interact only.', 'stage': 'Always'},
        {'key': 'Q', 'skill': 'Engage', 'use': 'BUTTON 1 — hit one enemy, fill Frenzy Charges (Greentusk set, automatic swap).', 'stage': 'Every pack / rare / boss'},
        {'key': 'RMB', 'skill': 'Eviscerate', 'use': 'BUTTON 2 — spend all Frenzy Charges, teleport strike chain (damage set, automatic swap).', 'stage': 'Every pack / rare / boss'},
        {'key': 'Space', 'skill': 'Dodge Roll', 'use': 'Escape telegraphs; also ends a chain that runs too long.', 'stage': 'Defence'},
        {'key': '—', 'skill': 'Herald of Blood / Attrition', 'use': 'Passive Spirit toggles: turn ON once in town, never press in combat, keep off the combat keys.', 'stage': 'Passive only'},
    ],
    'rotation': [
        'Packs: Engage once -> Eviscerate once. Repeat pack to pack.',
        'Rares: Engage -> Eviscerate, repeat; dodge roll the slam between cycles.',
        'Bosses: Engage -> Eviscerate, dodge telegraph, repeat; count cycles. No opener.',
        'Never press Engage while Eviscerate is still chaining — it cuts the chain short.',
    ],
}
d['gemLevelGuide'] = [
    {'skill': 'Engage', 'priority': '1 — first, to 16 only', 'action': 'Level to gem level 16, then stop',
     'target': '16 (never higher)',
     'requirement': 'Check tooltip each level; do not level past your Strength/Dexterity',
     'quality': 'Low — after Eviscerate',
     'why': 'Gem level 16 = 3 Frenzy Charges in one Engage hit; below 16 press Engage twice. Past 16 only mana cost rises.'},
    {'skill': 'Eviscerate', 'priority': '2 — highest after Engage 16', 'action': 'Level up with every higher uncut gem',
     'target': '20 (as requirements allow)',
     'requirement': 'Required level 41, Strength 41, Dexterity 41 at gem level 11; requirements rise each level — check tooltip',
     'quality': 'High — main skill to 20% first',
     'why': 'Main damage. Consumes all Frenzy Charges, 3 strikes per charge, kills extend chain. Lock weapon set 1.'},
    {'skill': 'Herald of Blood', 'priority': 'Low', 'action': 'Level late, only if attributes allow',
     'target': 'As high as requirements allow', 'requirement': '30 Spirit reserved while on',
     'quality': 'Low', 'why': 'Passive always-on Spirit skill, not a button. Never let its requirements turn it off.'},
    {'skill': 'Attrition', 'priority': 'Lowest / optional', 'action': 'Keep only if Spirit already fits',
     'target': 'As high as requirements allow', 'requirement': '30 Spirit reserved while on; drop first if Spirit short',
     'quality': 'Low', 'why': 'Passive optional Spirit skill, not a button. The 2-button loop works without it.'},
]
d['gameplaySteps'] = {
    'note': ('Exact buttons — there are only two. Engage, then Eviscerate, for normal packs, rares and bosses. '
             'Weapon sets locked in the Skills panel: Eviscerate on weapon set 1 with the best rare two-handed sword, '
             'Engage on the Greentusk set (off hand mandatory, second Greentusk main hand); swaps are automatic. '
             'Herald of Blood passive always on, Attrition passive only if Spirit fits — neither is pressed. '
             'GPU moderate effect density, analysis unmeasured on GTX 1660 SUPER; checkpoint temperature and '
             'frame rate on the first map before large spends.'),
    'play': [
        {'id': 'pack', 'title': 'Normal pack — Engage, Eviscerate', 'tag': 'Every pack',
         'skills': ['Engage', 'Eviscerate'],
         'steps': [
             'Walk to the pack edge. Press Engage once on the first enemy: Greentusk makes Engage apply and consume Parried, Frenzy Charges fill (3 charges at Engage gem level 16; below gem level 16 press Engage twice).',
             'Press Eviscerate once. It spends all Frenzy Charges and teleports enemy to enemy, 3 strikes per charge, each strike harder than the previous.',
             'Kills during the chain add strikes (normal 1, magic 2, rare or unique 3) and grow the area, so the pack dies inside one chain — instant area kill, no damage-over-time spread needed.',
             'Do not press Engage while the chain is still running; it cuts the chain short. Chain finished and enemies remain: Engage, Eviscerate again.',
             'Chain too long or screen dangerous: dodge roll ends it early.'],
         'rule': 'PASS = one Engage + one Eviscerate per normal pack. Three cycles on a normal pack = sword Physical Damage too low, upgrade the sword first.'},
        {'id': 'rare', 'title': 'Rare enemy — same two buttons', 'tag': 'Rares',
         'skills': ['Engage', 'Eviscerate'],
         'steps': [
             'Engage into the rare (twice below Engage gem level 16), then Eviscerate through it and its pack.',
             'Rare still alive after the chain: Engage, Eviscerate again. Dodge roll out of the rare slam between cycles.',
             'Nothing extra to press: no buff, no mark, no cry. If rares take many cycles, check weapon-set lock, Engage gem level, then sword Physical Damage.'],
         'rule': 'Rares use the identical loop. Count cycles; gear upgrades shorten them, extra buttons are not added.'},
        {'id': 'boss', 'title': 'Boss — same two buttons, count cycles', 'tag': 'Bosses',
         'skills': ['Engage', 'Eviscerate'],
         'steps': [
             'Engage once on the boss (twice below Engage gem level 16) to fill Frenzy Charges — Eviscerate cannot start at zero charges.',
             'Eviscerate: 3 charges = 9 teleport strikes around the boss.',
             'Dodge roll the telegraph, then Engage, Eviscerate again. Repeat until dead and COUNT the cycles — write the number down.',
             'Downside stated plainly: full-guide versions stack buffs before the burst and kill bosses in fewer cycles. This simple version accepts more cycles in exchange for zero rotation memory.',
             'Cycles miserable: check weapon-set lock, Engage gem level 16, sword Physical Damage, mana — in that order — before changing the build.'],
         'rule': 'Boss = Engage, Eviscerate, dodge, repeat. The counted cycles are the checkpoint; sword upgrades are the fix, not extra skills.'},
    ],
}
d['stepByStepNote'] = (
    "Jack conversion checklist, in order. Recorded character (Dec 21, VERIFY CURRENT before spending): level 50 "
    "Cyclone Master at Arms, Strength 123 / Dexterity 51 / Intelligence 32, maximum Life 1,167, Wake of Destruction, "
    "Hiltless, one Greentusk in weapon set 3 off hand, Explorer Armour, 103 total Spirit with Herald of Blood + "
    "Attrition running, elemental resistances 75/74/72 before the Blood Price swap, Entropy Grip gloves with "
    "Level of all Melee Skills +2. No reroll. Test before any passive refund or large buy.")
d['stepByStepGuide'] = [
    {'stage': 'Stage 1 · Jack conversion checklist · recorded level 50 (verify current)', 'levels': '50 record',
     'goal': 'Engage + Eviscerate online on the existing Duelist, pack checkpoint passed, before any respec or large spend.',
     'gear': [
         'KEEP for the test (Dec 21 record, verify still owned/equipped): Hiltless or best owned two-handed sword on weapon set 1; the one owned Greentusk stays in the Engage set OFF HAND; Wake of Destruction, Explorer Armour and Entropy Grip gloves (+2 Level of all Melee Skills) stay on.',
         'BUY ORDER 1: second Greentusk, cheapest copy, required level 10, Strength 11, Dexterity 15 — main hand of the Engage set. Rolls barely matter; check live trade, no price claimed current.',
         'BUY ORDER 2 (only if pack checkpoint fails): rare Claymore two-handed sword, required level 51, increased Physical Damage at least 110%, increased Attack Speed at least 17%, sorted by Physical Damage per Second. Good: 130% increased Physical Damage, 20% increased Attack Speed.',
         'BUY ORDER 3 (only if mana checkpoint fails): gloves or ring with Leech of Physical Attack Damage as Mana at least 5%, maximum Life at least +70, one elemental resistance at least +31%. Keep Entropy Grip if mana is fine — its +2 melee levels are valuable.',
         'Resistances were 75/74/72 in the Dec 21 record before the Blood Price swap: recheck the sheet now; cap elemental resistances at 75% in maps before buying damage.',
     ],
     'gems': [
         'Cut Eviscerate with an Uncut Skill Gem level 11 (required level 41, Strength 41, Dexterity 41 on the damage set — recorded Strength 123 / Dexterity 51 covers it, verify). Lock Eviscerate to weapon set 1 ONLY in the Skills panel.',
         'Engage: lock to the Greentusk set ONLY. Level Engage to gem level 16 first priority and STOP there (1 charge below gem 8, 2 at gem 8-15, 3 at gem 16).',
         'Eviscerate supports in pick order: Heightened Charges (Uncut Support level 2, area 16+), Vampirism (Uncut Support level 1), Momentum (test slot — swap out if clear feels identical), Heavy Swing (tier 4, area 45+), Close Combat II (tier 5, area 55+; tier I until then).',
         'Engage supports in pick order: Rapid Attacks II (tier 4, area 45+), Charge Profusion II (check exact tier in menu; tier I until available), Ancestral Call II (tier 5, area 55+).',
         'REMOVE from the skill bar: every old Cyclone-era active key. Combat bar = Engage, Eviscerate, Dodge Roll, Move. Nothing else to press.',
         'Herald of Blood stays passive always on (30 Spirit). Attrition stays only if it already fits total Spirit (recorded 103 with both running — verify); drop Attrition first if short. Do not add a 100-Spirit aura.',
     ],
     'tree': [
         'TEST BEFORE RESPEC: run the pack checkpoint on the current Cyclone tree first. Only refund Cyclone-only nodes after one Engage + one Eviscerate per normal pack passes.',
         'Compare against the derived 123/123 allocation on this page (labelled derived, not an author exact tree); keep maximum Life, Armour/Evasion, sword Physical Damage and Frenzy Charge nodes.',
         'Ascendancy check on screen: Manifold Master gives the third weapon set and free masteries — verify Jack has it; if his Greentusk set is set 3, Engage locks there. Verify Traditions of Combat variant name/effect (Karui Artefacts vs Vaal Artefacts) before allocating; do not refund ascendancy points just to match guide order.',
     ],
     'ascendancy': 'Master at Arms already (no reroll). Verify Manifold Master and current points on the ascendancy screen; Blood of the Arena leech for physical sustain.',
     'campaign': 'Already past Eviscerate unlock (41). Finish remaining trials as available; no campaign restart.',
     'rotation': 'Pack, rare and boss all identical: Engage once (twice below Engage gem level 16), Eviscerate once, dodge telegraphs, repeat.',
     'extras': ('Checkpoints, all four: (1) PACK pass = one Engage + one Eviscerate per normal pack; '
                '(2) BOSS = count Engage + Eviscerate cycles to kill, write it down; '
                '(3) MANA pass = mana not empty after five packs in a row, else buy mana leech; '
                '(4) GPU pass = temperature and frame rate noted during long chains on GTX 1660 SUPER.'),
     'buyOrder': 'Second Greentusk first, sword only if pack checkpoint fails, mana leech only if mana checkpoint fails. No large spend before all checkpoints.'},
    {'stage': 'Stage 2 · Levels 51-65 · Maps entry', 'levels': '51-65',
     'goal': 'Claymore sword, Heavy Swing socketed, resistances capped, same two buttons.',
     'gear': [
         'Claymore rare two-handed sword, required level 51: increased Physical Damage at least 110%, increased Attack Speed at least 17%; good 130% and 20%.',
         'Boots: increased Movement Speed at least 25%, maximum Life at least +70, one elemental resistance at least +31%.',
         'Body armour: maximum Life at least +140, two elemental resistances at least +31%, increased Armour and Evasion at least 60%. Helmet: maximum Life at least +100 (150+ endgame), two elemental resistances at least +31%.',
     ],
     'gems': ['Add Heavy Swing (tier 4, area 45+) as the 4th Eviscerate support. Engage stays gem level 16. Herald of Blood passive; Attrition only if Spirit fits.'],
     'tree': ['Maximum Life, Armour/Evasion, sword Physical Damage, Frenzy Charge generation. Refund remaining Cyclone-only nodes now the loop is proven.'],
     'ascendancy': 'Blood of the Arena leech, then Defensive Styles leech overflow when points allow.',
     'campaign': 'Maps: elemental resistances 75% on sheet after penalty, Chaos Resistance 30% or more target.',
     'rotation': 'Identical: Engage, Eviscerate. Rares and bosses same loop, count boss cycles each tier jump.',
     'extras': 'Checkpoint at each map tier jump: pack one cycle, boss cycles counted, mana after five packs, GPU temperature/frame rate, deaths.',
     'buyOrder': 'Sword, boots, Life/resistance armour and helmet, mana leech if checkpoint demands it.'},
    {'stage': 'Stage 3 · Levels 66-90 · Endgame, still two buttons', 'levels': '66-90',
     'goal': 'Greatsword, Close Combat II, melee-level gloves/amulet; rotation never changes.',
     'gear': [
         'Greatsword rare two-handed sword, required level 73: Physical Damage per Second at least 450, good 550, best 650 or more (item level 82 top increased Physical Damage tier).',
         'Gloves: Level of all Melee Skills at least +2, maximum Life at least +70. Amulet: Level of all Melee Skills at least +2, maximum Life at least +70. Helmet/body armour maximum Life 150 or more.',
         'Boots: increased Movement Speed at least 30%, good 35% at item level 82, maximum Life at least +100.',
     ],
     'gems': ['Close Combat II (tier 5, area 55+) completes the 5-support Eviscerate link: Heightened Charges, Momentum (or its tested replacement), Vampirism, Heavy Swing, Close Combat II. Engage supports finished: Rapid Attacks II, Charge Profusion II, Ancestral Call II.'],
     'tree': ["Derived 123/123 allocation; Giant's Blood second two-handed sword only when tripled attribute requirements are met — luxury, loop unchanged."],
     'ascendancy': 'All 8 points allocated; exact order/variant verified on screen, not refunded to match a guide.',
     'campaign': 'Tier 15 checkpoint before luxury buys: pack one cycle, boss cycles counted.',
     'rotation': 'Same two buttons forever: Engage, Eviscerate. Boss downside remains more cycles than buff-stacking versions — accepted trade.',
     'extras': 'If boss cycles stay miserable after sword upgrades, the honest options are a better sword or a different build — not quietly adding buttons back.',
     'buyOrder': 'Greatsword, melee-level gloves/amulet, boots, jewels, second two-handed sword last.'},
]
# gear guides: keep rows/icons/minimums, fix current/buy-order framing only
eg = d.get('endgameGearGuide') or {}
if eg:
    eg['title'] = 'Eviscerate simple 2-button gear — buy order (one recommended per slot, full statistics)'
    eg['note'] = ('Researched 2026-12-28 (Mobalytics Dec 16 + Definitiv Dec 21 2026). Minimum, good and best numbers '
                  'are derived shopping floors from base data and modifier tiers, labelled derived. Market search: set '
                  'Base Type or Name exact, add the exact statistic filter wording, sort swords by Physical Damage per '
                  'Second, check the complete item and required level before buying. No live price claimed.')
    eg['current'] = ('Jack recorded level 50 (Dec 21, verify current): keep Hiltless/best owned sword, Wake of '
                     'Destruction, Explorer Armour, Entropy Grip +2 melee gloves and the one owned Greentusk (off hand); '
                     'buy the second Greentusk first, test, then sword/mana-leech only if checkpoints fail.')
    eg['targets'] = ['One Engage + one Eviscerate per normal pack (pass checkpoint)',
                     'Engage gem level 16 and stop, 3 Frenzy Charges per Engage',
                     'Boss Engage + Eviscerate cycles counted at every checkpoint',
                     'Elemental resistances 75% on sheet in maps, Chaos Resistance 30% or more',
                     'Mana not empty after five packs in a row',
                     'GPU temperature and frame rate noted on GTX 1660 SUPER']
for rows in (d.get('gearBySlot') or [], eg.get('rows') or []):
    for r in rows:
        if 'War Banner' in (r.get('downside') or ''):
            r['downside'] = 'Spirit roll uses a prefix; only buy it if total Spirit is short for Herald of Blood + Attrition.'
gp = d.get('gearProgression') or {}
if gp:
    gp['note'] = 'Full statistics in the gear guide rows. Stages: Jack conversion (recorded 50), maps 51-65, endgame 66-90. Rotation is Engage + Eviscerate at every stage.'
    for st in gp.get('stages', []):
        if 'Pivot' in st.get('stage', ''):
            st['stage'] = 'Stage 1 · Jack conversion (recorded level 50, verify)'
            st['note'] = 'Keep owned gear, buy second Greentusk, run pack/boss/mana/GPU checkpoints before larger spends.'
# tree allocation: keep node ids, scrub fire/buff wording from targets/source
ta = d.get('treeAllocation') or {}
if ta:
    ta['source'] = ('Derived tree: two-handed sword / Frenzy Charge / maximum Life / Armour-Evasion target notables '
                    'auto-pathed from Duelist start on GGG tree 1.0.0, core 81 -> full 123/123. Not an author exact '
                    'tree (exact node list not extracted). Weapon-set passive points are not allocated in planner v1 '
                    '— labelled gap. Jack: compare with your current allocation, refund Cyclone-only nodes only after '
                    'the pack checkpoint passes.')
    why_fix = {
        'Devastation': 'Devastation: attack area damage + area for Eviscerate strikes',
        'Prolonged Fury': 'Prolonged Fury: Rage loss 25% slower',
        'For Justice': 'For Justice: boosted-skill debuff from Ancestral Call support on Engage (passive, no extra button)',
        'Heavy Weaponry': 'Heavy Weaponry: melee damage +15 Strength (sword and attribute requirements)',
        'Heatproof': 'Heatproof: 30% of Armour also applies to Fire Damage (map elemental defence layer)',
        "Giant's Blood": "Giant's Blood: wield a second two-handed sword in the off hand (late luxury)",
        'Vigilance': 'Vigilance: block chance + Life on block (only pays off with a shield setup)',
        'Prism Guard': 'Prism Guard: 30% of Armour also applies to Elemental Damage (map defence layer)',
        'Shield Expertise': 'Shield Expertise: block chance + block recovery (only pays off with a shield setup)',
        "Solaris' Wrath": "Solaris' Wrath: skills that consumed a Frenzy Charge gain extra fire damage (Eviscerate payoff, path cost makes it an extra)",
    }
    note_fix = {
        "Giant's Blood": 'Endgame luxury only: tripled martial-weapon attribute requirements. Do not allocate before attributes and the second sword are ready; the 2-button loop works without it.',
        'Vigilance': 'Block layer only pays off with a shield equipped; skip in the pure two-handed sword setup.',
        'Shield Expertise': 'Block layer only pays off with a shield equipped; skip in the pure two-handed sword setup.',
        'Prism Guard': 'Second armour-versus-elemental layer for map elemental hits.',
        "Solaris' Wrath": 'Extra fire payoff for Eviscerate charge consumption; path cost keeps it an extra, not core.',
    }
    for tg in ta.get('targets', []):
        if tg.get('name') in why_fix:
            tg['why'] = why_fix[tg['name']]
        if tg.get('name') in note_fix:
            tg['note'] = note_fix[tg['name']]
    asc_fix = {
        'Formative Years': 'Formative Years -> Blood of the Arena: Blood Loss + Life leech sustain for physical Eviscerate',
        'Defensive Styles': 'Defensive Styles -> Abundance: Life leech overflows maximum Life',
        'Manifold Master': 'Manifold Master: third weapon set + free Weapon Mastery per set — Ruin splash on damage set, Determination on Greentusk set; enables the clean automatic Engage/Eviscerate swap',
        'Traditions of Combat': 'Traditions of Combat: Karui Artefacts (+200 maximum Life, per RaidDex) or Vaal Artefacts (reduced martial-weapon requirements) — guides differ, verify exact variant on screen before allocating',
    }
    for tg in ta.get('ascendancyTargets', []):
        if tg.get('name') in asc_fix:
            tg['why'] = asc_fix[tg['name']]

P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('updated', b['id'], b['name'])
print('skills', b['skills'])
print('gemLinks', [g['skill'] for g in d['gemLinks']])
