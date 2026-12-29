#!/usr/bin/env python3
"""Rework build #32 Gemling Cold Eviscerate into BEST version (idempotent, NO PUSH).

Jack 2026-12-29 21:25: "dont use this 'Our simple 2-button' ? so make best
build" — scoped waiver of few-button constraint for this build only.
Evidence: poe.ninja ladder 2026-12-28/29, 8/9 Gemling Eviscerate chars
extracted (COW_TOP 97 8.0M Tul's Stillness Spirit 202 Life 3099 ES 574;
CoW_Spinnin 98 1.6M Rakiata; Mechami 97 1.4M Medved+Embitter;
ZizaransCumRag 98 SSF 742k no lineage). Giant's Blood 8/8, Herald of Ice
8/8, Close Combat II 8/8, Wind Dancer 0/8, Cold Attunement never in
Eviscerate. Prices 28-29 Dec 2026 volatile: Tul's Stillness 43-47.5 Div,
Rakiata's Flow ~33 Div, Medved's Felling ~4.6 Div, Agnar 2.8-3.1 Div.
Simple version demoted to labelled starting variant only.
Then: python3 research_engine.py export + tests. Do NOT re-run add/fix scripts.
"""
import copy, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
others_before = {b['id']: json.dumps(b, sort_keys=True) for b in k['builds']
                 if b['id'] != 'gemling-cold-eviscerate'}
b = next(x for x in k['builds'] if x['id'] == 'gemling-cold-eviscerate')
d = b['detail']; GI = k['gemIcons']

# labelled representative icons where exact wiki file not in verified set
REP = {"Tul's Stillness": 'Ice Bite II', "Medved's Felling": 'Rageforged II',
       "Rakiata's Flow": 'Elemental Armament II', 'Defy II': 'Close Combat II',
       'Embitter': 'Cold Attunement', 'Berserk': 'Rage III',
       'Enfeeble': 'Blasphemy', 'Cannibalism II': 'Rage III',
       'Lifetap': 'Tireless', 'Morior Invictus': 'Dastard Armour',
       "Pale Sovereign's Demand": 'Heart of the Well'}
for name, rep in REP.items():
    if name not in GI and rep in GI:
        GI[name] = {'iconUrl': GI[rep]['iconUrl'],
                    'iconSource': f'Representative real icon ({rep} art); exact {name} icon not in verified set yet'}
def icon(name):
    e = GI.get(name) or GI['Eviscerate']
    return {'iconUrl': e['iconUrl'], 'iconSource': e['iconSource']}

SOURCES = [
 {'creator': 'poe.ninja ladder (checked 2026-12-29)', 'title': 'COW_TOP level 97 Gemling Eviscerate 8.0M: Tul Stillness, Spirit 202, Life 3099, Energy Shield 574, Blasphemy Enfeeble, Berserk Cannibalism II',
  'url': 'https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/Da_mon-5262/COW_TOP'},
 {'creator': 'poe.ninja ladder (checked 2026-12-29)', 'title': 'CoW_Spinnin level 98 Gemling Eviscerate 1.6M: Rakiata Flow dual Agnar, Spirit 100, Giant Blood Iron Reflexes Unwavering Stance',
  'url': 'https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/Cersei-5440/CoW_Spinnin'},
 {'creator': 'poe.ninja ladder (checked 2026-12-29)', 'title': 'Mechami level 97 Gemling Eviscerate 1.4M: Medved Felling Embitter Rageforged II, Spirit 170, Morior Invictus',
  'url': 'https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/ghrtrtrtrtrgfgf-4513/Mechami'},
 {'creator': 'poe.ninja ladder SSF (checked 2026-12-29)', 'title': 'ZizaransCumRag level 98 SSF Gemling Eviscerate 742k no lineage: Elemental Armament II Close Combat II Momentum Ice Bite II Defy II',
  'url': 'https://poe.ninja/poe2/builds/conquerorsofwraeclastssf/character/Steelmage-5874/ZizaransCumRag'},
 {'creator': 'PoE2DB (checked 2026-12-29)', 'title': 'Eviscerate, Agnar, Gemling Legionnaire, Infernal Cry mechanics',
  'url': 'https://poe2db.tw/us/Eviscerate'},
 {'creator': 'Mobalytics database (checked 2026-12-29)', 'title': 'Agnar, Greentusk, Tul Stillness, Rakiata Flow database entries',
  'url': 'https://mobalytics.gg/poe-2/database/uniques'},
 {'creator': 'poe.ninja Jack reference (checked 2026-12-29)', 'title': 'Bozo_VonDumb level 97 Gemling Eviscerate 5.0M Life 4746 Block 78% Spirit 190 Herald of Ash Chernobog Pillar Defiance of Destiny',
  'url': 'https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/PhuDaGod-6426/Bozo_VonDumb'},
 {'creator': 'poe.ninja Jack reference 2 extraction failed 2026-12-29', 'title': 'fubgunfubguny min-dps 10000000 filter, exact DPS unverified, do not assume 10M',
  'url': 'https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/asdqweasd12-6417/fubgunfubguny'},
 {'creator': 'Price check 2026-12-28/29 (poe.ninja economy, volatile)', 'title': 'Tul Stillness 43-47.5 Divine, Rakiata Flow about 33 Divine, Medved Felling about 4.6 Divine, Agnar 2.8-3.1 Divine; re-check live before buying',
  'url': 'https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems'},
]

b.update({
 'name': 'Gemling Cold Eviscerate — Best Endgame (Tul Freeze Shatter)',
 'tier': 'A', 'difficulty': 'Hard', 'budget': 'High', 'mapping': 5, 'bossing': 4,
 'confidence': 'medium',
 'creator': 'DERIVED BEST version for Jack (researched 2026-12-29; template COW_TOP level 97 poe.ninja 8.0M, climb stages from SSF/no-lineage to Medved to Tul; exact copy untested in Jack hands, ladder gear unverified)',
 'summary': ('BEST Gemling Legionnaire cold Eviscerate, no simple-button limit. Final: Giant Blood dual Agnar '
  'Weapon Set I (both weapons hit separately, requirement 42 Strength / 33 Dexterity per sword), Greentusk x2 '
  'Engage Weapon Set II. Eviscerate supports Defy II, Elemental Armament II, Rageforged II, Close Combat II, '
  'Tul Stillness (40% of Cold Damage as extra Chaos Damage, Chaos contributes to Freeze). Actives Engage, '
  'Eviscerate, Infernal Cry, Freezing Mark, War Banner, Sandblast. Spirit climb 90 to 120 to 180: Herald of Ice '
  '+ War Banner + Berserk, then Cannibalism II, then Blasphemy Enfeeble. Cold Attunement goes on Herald of Ice, '
  'never Eviscerate. Climb order: starting variant level 41, no-lineage ladder link, Medved Felling about 4.6 '
  'Divine Orb, dual Agnar, Spirit gear, Tul Stillness 43-47.5 Divine Orb last. Prices checked 2026-12-28/29 '
  'and volatile, re-check live. Simple version is only the labelled starting variant, not the build.'),
 'strengths': [
  'Ladder proven ceiling: COW_TOP level 97 Eviscerate 8.0M on poe.ninja 2026-12-29, CoW_Spinnin level 98 1.6M, Mechami level 97 1.4M, SSF no-lineage 742k',
  'Giant Blood dual Agnar: both weapons hit separately on Eviscerate, added Cold Damage per Player Level from two swords, requirement only 42 Strength / 33 Dexterity per sword',
  'Tul Stillness: gain 40% of Cold Damage as Extra Chaos Damage and Chaos Damage contributes to Freeze Buildup, no Empower condition',
  'Freeze engine: Herald of Ice shatter, Freezing Mark, Agnar penetrates 50% Cold Resistance against Frozen enemies, Forces of Nature penetrates 15% Elemental Resistances',
  'Defence stack final: Life 3,000+, Armour/Evasion, Virtuous Barrier, Blasphemy Enfeeble, Unwavering Stance, Stone Charm and Thawing Charm',
  'Climb path priced: no-lineage link first, Medved Felling about 4.6 Divine Orb, second Agnar about 2.8-3.1 Divine Orb, Tul Stillness last'],
 'weaknesses': [
  'EXPENSIVE final: Tul Stillness 43-47.5 Divine Orb checked 2026-12-28/29 and rising, Spirit gear, +Melee Skill level gear, jewels Heart of the Well and Pale Sovereign Demand',
  'Many buttons final: Engage, Eviscerate, Infernal Cry, Freezing Mark, War Banner, Sandblast plus Dodge Roll. Jack waived simple limit for this build only 2026-12-29',
  'GPU heavy on GTX 1660 SUPER: Herald of Ice shatter chains, Sandblast disks, Infernal Cry Combust, teleport strikes. Heavier than simple version, test temperature each stage',
  'Spirit final 180 needs about +80 Spirit from gear over campaign 100; Blasphemy Enfeeble magnitude reduced about 41-47% by Blasphemy',
  'Rage engine: Rageforged II spends 10 Rage for 35% more Damage, no Rage no bonus. Berserk and Medved stage lose Life, Agnar leech and Cannibalism II must cover it',
  'Defy II Lucky only while Surrounded, weak on lone boss. Close Combat II bonus falls to zero at 3.5 metres. Boss freeze not guaranteed',
  'DERIVED exact copy untested in Jack hands; ladder passive nodes and gear rolls unverified from poe.ninja text, poe.ninja damage assumes buffs up'],
 'skills': ['Eviscerate', 'Engage', 'Infernal Cry', 'Freezing Mark', 'War Banner', 'Sandblast',
            'Herald of Ice', 'Berserk', 'Blasphemy + Enfeeble', 'Fangs of Agnar (granted)'],
 'supports': ('Eviscerate final: Defy II, Elemental Armament II, Rageforged II, Close Combat II, Tul Stillness. '
  'Before Tul: Elemental Armament II, Close Combat II, Momentum, Defy II, Ice Bite II, then Medved Felling + '
  'Embitter + Rageforged II stage. Engage: Rapid Attacks II, Ancestral Call II, Charge Profusion II, Ancestral '
  'Advantage, Rage III. Herald of Ice: Magnified Area II, Elemental Armament II, Cold Mastery, Cold Attunement. '
  'Infernal Cry: Cooldown Recovery II, Tireless, Lifetap. Berserk: Cannibalism II.'),
 'gear': ['Agnar x2 Giant Blood Weapon Set I final (required level 9, tripled 42 Strength / 33 Dexterity)',
          'Greentusk x2 Weapon Set II Engage set (required level 10)',
          'Spirit body armour and amulet for 180 Spirit final, +Level of all Melee Skills amulet/gloves',
          'Heart of the Well Diamond, Pale Sovereign Demand Diamond jewels late'],
 'passive': ('Mercenary attribute-highway start, Battle-hardened, Forces of Nature, Unwavering Stance, '
  'Giant Blood endgame, sword/cold/critical/Life/Armour/Evasion, jewel sockets. Iron Reflexes optional '
  '1-point swap beside allocated attribute node 54099, refund one extra node, verify in game. Derived '
  '123/123 on GGG 1.0.0 tree, game 1.0.1 gap labelled.'),
 'tags': ['derived', 'cold', 'eviscerate', 'gemling', 'agnar', 'freeze', 'best', 'endgame'],
 'verification': ('Researched 2026-12-29 poe.ninja ladder 8/9 chars extracted, poe2db, Mobalytics. COW_TOP '
  '8.0M is buffs-up poe.ninja figure with Spirit 202 and unverified gear, not a promise. Prices 2026-12-28/29 '
  'volatile: Tul Stillness 43-47.5 Divine Orb, Rakiata Flow about 33, Medved Felling about 4.6, Agnar '
  '2.8-3.1 Divine Orb NOT cheap. Momentum teleport interaction, Rakiata Empower uptime and exact support '
  'colour count must verify in game.'),
 'sources': [s['url'] for s in SOURCES],
 'progression': {
  'leveling': ['Level 41 starting variant only: Agnar + Greentusk, Engage to Eviscerate, Herald of Ice + War Banner + Berserk 90 Spirit when available',
               'Level 55-66 no-lineage ladder link, Infernal Cry and Freezing Mark added, Life 2,400+'],
  'earlyMaps': ['Medved Felling stage about 4.6 Divine Orb, Embitter converts Infernal Cry extra Fire gain to Cold',
                'Giant Blood dual Agnar, second Agnar about 2.8-3.1 Divine Orb, Life 2,800+'],
  'endgame': ['Spirit gear to 120 then 180, Cannibalism II then Blasphemy Enfeeble',
              'Tul Stillness 43-47.5 Divine Orb last, Eviscerate gem level and quality chase, Life 3,000+'],
  'kind': 'ai-analysis',
  'note': 'Best version climb. Starting variant is entry only; final is dual Agnar Tul Stillness Spirit 180.'},
})

d['sources'] = SOURCES
d['verification'] = b['verification']
d['ascendancyOrder'] = [
 '1. Essence of Virtue (2 points) — Virtuous Barrier defence Motes. Ladder core where visible.',
 '2. Advanced Thaumaturgy (2 more) — Gem Quality additional effect. Eviscerate 20% quality up to 10% chance Frenzy Charges not removed but count as consumed.',
 '3. Implanted Gems -> Bolstering Implants (2 more) — +2 Level of Strength-requirement skills: Eviscerate, Engage, Infernal Cry, Berserk. Engage 3 Frenzy Charges at effective level 16 earlier.',
 '4. Gem Studded (2 more, total 8) — final support set is red-heavy by design (Eviscerate 3 red, Engage 3 red, Berserk Cannibalism II red). Recount exact colours in game before final trial; bonus depends on most numerous colour. Ladder alternatives Integrated Efficiency and Thaumaturgical Infusion exist, effects not verified here, do not swap blind.',
 'Old node warning: Crystalline Potential REMOVED current game.']
d['passivePriorities'] = [
 'Start attribute highway + Battle-hardened + Forces of Nature (15% Elemental Penetration) + Unwavering Stance. No projectile start nodes.',
 'Sword, melee, cold, elemental, critical, freeze buildup, Combat Prowess, For Battle, Cruel Methods jewel socket.',
 'Life, Armour, Evasion, Stun Threshold, resistances. Final Life 3,000+, resistances 75/75/75, Chaos Resistance 30%+ preferred.',
 'Giant Blood endgame stage: dual Agnar requirement 42 Strength / 33 Dexterity per sword, Life from Strength halved. Take only when second Agnar owned and Life stays 2,800+.',
 'Iron Reflexes optional: 1 point from allocated node 54099, converts Evasion to Armour, refund one extra node to stay 123. Ladder 3/8 take it. Verify refund does not disconnect tree in game planner first.',
 'Attribute targets final about Strength 140, Dexterity 110, Intelligence 135. Infernal Cry and Berserk gem 18 need 137 Strength, Blasphemy high level needs high Intelligence, keep gem levels where attributes pass, do not force gem 20 everywhere.',
 'Jewel sockets for Heart of the Well first, Pale Sovereign Demand late. Rare jewel minimum three useful modifiers cold/melee/attack speed/critical/Life.']
d['keyUniques'] = [
 'Agnar Vampiric Longsword x2 final Giant Blood (required level 9, Strength 14 Dexterity 11, tripled 42/33) — about 2.8-3.1 Divine Orb each checked 2026-12-28/29, NOT cheap. Search Added Cold Damage per Player Level 4 to 7 best, minimum 3 to 6; Life Leech 10%+; Critical Hit Chance +7%+.',
 'Greentusk Sanctuary Sword x2 Weapon Set II (required level 10) — about 5-10 Exalted Orbs each, cheapest copies.',
 'Tul Stillness lineage support final — 43-47.5 Divine Orb checked 2026-12-28/29, buy LAST after dual Agnar, Spirit gear and gem levels. Gain 40% Cold as Extra Chaos, Chaos contributes to Freeze.',
 'Medved Felling lineage support mid stage — about 4.6 Divine Orb, Rage engine with Embitter and Rageforged II, Life cost 1% maximum Life per 5 Rage.',
 'Heart of the Well Diamond jewel — about 0.81-1 Divine Orb base checked Dec 18-25 2026, good Desecrated copies more. Search cold/attack/Life/Rage lines.',
 'Pale Sovereign Demand Diamond jewel late — prices conflict 10-27 Divine Orb Dec 2026 by copy, Affinities random, screenshot exact copy, skip bad Affinity.',
 'Morior Invictus body armour optional Spirit/defence unique seen on ladder, exact copy stats vary, only if Spirit and resistances solve, screenshot before buying.']
d['rotation'] = [
 'Map pack: Infernal Cry when cooldown ready near pack -> Engage once (3 Frenzy Charges, Rage) -> Eviscerate. Sandblast at full Glory for dense pack. War Banner only rare/full Glory.',
 'Rare: Freezing Mark -> Infernal Cry -> Engage -> Eviscerate, fight inside War Banner if placed.',
 'Boss: Freezing Mark -> War Banner at full Glory -> Infernal Cry -> Engage -> Eviscerate repeat. Dodge Roll telegraphs. Keep Rage up for Rageforged II, Berserk aura always on final.',
 'Buttons honest final: Engage, Eviscerate, Infernal Cry, Freezing Mark, War Banner, Sandblast, Dodge Roll = 7 inputs. Auras Herald of Ice, Berserk, Blasphemy Enfeeble set once.',
 'Starting variant only level 41: Engage -> Eviscerate while gear/gems climb. That is entry stage, not final build.',
 'GPU GTX 1660 SUPER warning: shatter chains + Sandblast + Combust heavy. If hot, remove Sandblast first, then Magnified Area II on Herald, record temperature each stage.']
d['defenses'] = [
 'Life final 3,000+, Energy Shield bonus if gear gives it, resistances 75/75/75, Chaos Resistance 30%+.',
 'Unwavering Stance cannot be Light Stunned, Stone Charm + Thawing Charm core, third charm by resistance gap.',
 'Virtuous Barrier Motes, Armour/Evasion, optional Iron Reflexes conversion, Blasphemy Enfeeble final enemies deal less Damage (magnitude reduced by Blasphemy).',
 'Recovery Agnar leech from Cold and Physical, Cannibalism II 3% maximum Life on kill final, Ultimate Life Flask.',
 'Life costs: Berserk lose 0.1% maximum Life per Rage per second while not losing Rage, Medved stage 1% per 5 Rage per use, Lifetap Infernal Cry. Leech must cover, test boss no-adds.']
d['budgetUpgrades'] = [
 '1. Greentusk x2 and first Agnar high roll, starting variant test level 41.',
 '2. No-lineage supports Elemental Armament II, Close Combat II, Momentum, Defy II, Ice Bite II (all cheap Exalted range Dec 29 2026).',
 '3. Infernal Cry, Freezing Mark, Berserk gems and sockets, Eviscerate quality 20%.',
 '4. Medved Felling about 4.6 Divine Orb + Embitter + Rageforged II stage.',
 '5. Second Agnar about 2.8-3.1 Divine Orb + Giant Blood, Heart of the Well about 1 Divine Orb base.',
 '6. Spirit gear to 120, Cannibalism II. Then Spirit gear to 180, Blasphemy Enfeeble.',
 '7. Tul Stillness 43-47.5 Divine Orb LAST, Pale Sovereign Demand only good Affinity copy.']
d['endgameScaling'] = [
 'Eviscerate gem level biggest lever: ladder level 29 on COW_TOP vs 20-25 others. +Level Melee Skills amulet/gloves, Bolstering Implants +2, quality 20% 4 strikes per charge.',
 'Dual Agnar added Cold per level both weapons hit separately. Runemastered Agnar single-weapon chase variant required level 65 Strength 94 Dexterity 52, dual Runemastered requirement 282/156 do NOT chase on Gemling.',
 'Tul Stillness 40% Cold as Extra Chaos, Forces of Nature 15% penetration, Agnar 50% Cold penetration against Frozen.',
 'Spirit 180 stack Herald of Ice + War Banner + Berserk + Cannibalism II + Blasphemy Enfeeble = 30+30+30+30+60.',
 'Rakiata Flow alternative about 33 Divine Orb only if Empower uptime proven in game; inverted resistances conflict with penetration/exposure, unverified interaction, Tul is chosen final.']
d['mappingTips'] = [
 'Infernal Cry before Engage on dense packs, Empowered Eviscerate plus Combust clear, Sandblast full Glory dense only.',
 'Herald of Ice shatter is clear engine, Cold Attunement on Herald not Eviscerate, flat Cold/Physical gear good.',
 'Defy II Lucky while Surrounded strong in packs, Agnar wide Cold range benefits.',
 'Record presses per pack, deaths, GPU temperature/FPS each stage. No invented speed score.']
d['bossingTips'] = [
 'Freezing Mark first, War Banner full Glory, Infernal Cry, Engage, Eviscerate. Freeze windows turn on Agnar penetration.',
 'Defy II weak lone boss, Close Combat II keep point blank, Rageforged II keep Rage above 10 before Eviscerate.',
 'Tul Chaos damage helps when boss does not freeze, Forces of Nature penetration always on.',
 'Test isolated boss: cycles, time, flask, lowest Life, freeze count, Rage uptime.']
d['leveling'] = [
 'Stage 41 starting variant: Agnar Set I, Greentusk Set II, Engage to Eviscerate, Herald of Ice on, keep Oil Grenade gear until test passes. Entry only.',
 'Stage 55: Infernal Cry + Freezing Mark added, no-lineage Eviscerate link, Life 2,000+, resistances capped.',
 'Stage 66: Berserk aura replaces Wind Dancer (ladder Wind Dancer 0/8), Spirit 90 Herald+War Banner+Berserk, Life 2,400+.',
 'Stage 80: Medved stage or dual Agnar Giant Blood, Life 2,800+, Spirit gear climb.',
 'Stage 90+ best final: Spirit 180, Blasphemy Enfeeble, Tul Stillness, Life 3,000+, attributes about 140/110/135.']
d['gaps'] = [
 'DERIVED best copy: ladder template proven, exact Jack copy untested. COW_TOP gear/passives unverified, 8.0M buffs-up figure not promise.',
 'Prices volatile Dec 28-29 2026: Tul 43-47.5 Divine, Agnar 2.8-3.1 Divine, Pale Sovereign 10-27 Divine by copy. Re-check live trade, listing age, exact roll/Affinity.',
 'Momentum teleport interaction unverified, Rakiata Empower/penetration interaction unverified, Gem Studded exact colour count recount in game.',
 'Tree derived GGG 1.0.0, game 1.0.1. Iron Reflexes refund node verify planner connectivity before spending.',
 'GPU heavy final on GTX 1660 SUPER, Sandblast first removal if hot.',
 'Representative icons labelled where exact wiki icon not verified: Tul Stillness, Medved Felling, Defy II, Embitter, Berserk, Enfeeble, Cannibalism II.']

d['endgameScaling'].append('JACK REFERENCE Bozo_VonDumb level 97 poe.ninja 2026-12-29: Eviscerate 5.0M, Life 4746, Block 78%, resistances 75/75/75/75, Spirit 190, Herald of Ash hybrid not pure cold, single Agnar + Chernobog Pillar shield, Medved Felling not Tul. Verdict: Bozo wins survivability and cost, Tul cold wins damage ceiling and freeze control. Page keeps Tul final and adds Bozo block variant stage to borrow shield setup.')
d['defenses'].append('Bozo block variant borrow: Chernobog Pillar gain 1% damage as extra Fire per 1% Block Chance, Constricting Command Surrounded helmet, Defiance of Destiny recover Missing Life before Hit, Magma Barrier Block, Time of Need healing. Block 78% and Life 4746 on Bozo vs Tul final Life 3000+ no shield.')
d['bossingTips'].append('Bozo comparison bossing: 5.0M shown vs COW_TOP Tul 8.0M, Bozo tankier Life 4746 Block 78% EHP 32k, Tul freeze plus Chaos extra damage higher ceiling. Echoing Strikes is separate skill consuming Frenzy Charges, not Eviscerate support.')
d['mappingTips'].append('Bozo comparison mapping: Sandblast 232k 19.8 second disk and Herald of Ash clear strong, GPU heavier disk plus Ash plus Magma Barrier. Tul Herald of Ice shatter freeze safer packs, also GPU heavy.')
d['gaps'].append('Bozo gear rolls/passives unverified poe.ninja text; Chernobog about 186 Exalted and Constricting Command about 3.3 Divine Dec 16 2026 sources conflict units, re-check live. Defiance of Destiny and Uhtred Legacy prices unverified.')
d['gaps'].append('fubgunfubguny Jack reference extraction failed 2026-12-29: exact URL no extractable text, search not indexed. min-dps 10000000 filter implies shown DPS at least 10M in Jack view, actual figure gear supports Spirit Life unverified, do not copy blind. Screenshot needed.')
def row(slot,name,req,minstats,why,down,price,ic,status='BEST CLIMB'):
    return {'slot':slot,'name':name,'req':req,'status':status,'minStats':minstats,
            'why':why,'downside':down,'price':price,**icon(ic)}
# gear rows per stage, name starts with stage item for doll icon correctness
def gear_rows(stage):
    agnar2 = stage>=80
    body = {41:('Belly of the Beast body armour keep if owned','33','maximum Life +120 minimum; maximum Life +160 good; resistances must cap on other slots; Spirit roll if cheap','Keep Oil armour entry','No resistances on Belly','Keep owned first','Belly of the Beast'),
            55:('Knight Armour rare body armour','45, Strength 41, Dexterity 41','maximum Life +140 minimum; maximum Life +180 good; two elemental resistances +31% each minimum; Spirit +30 minimum toward 120 total; increased Armour and Evasion 60% minimum','Life resistances Spirit climb','Movement penalty, Spirit plus Life plus resistances expensive together','Check live trade','Knight Armour'),
            66:('Dastard Armour rare body armour','65, Strength 67, Dexterity 67','maximum Life +160 minimum; maximum Life +200 good; Spirit +40 minimum; two elemental resistances +31% each minimum; Chaos Resistance +15% good','Endgame Life Spirit base','Spirit roll is the price driver','Check live trade','Dastard Armour'),
            90:('Dastard Armour rare body armour Spirit endgame','65, Strength 67, Dexterity 67','Spirit +50 minimum toward 180 total; maximum Life +180 minimum; maximum Life +220 good; two elemental resistances +36% each good; Chaos Resistance +20% good; increased Armour and Evasion 80% good','Spirit 180 enabler','Morior Invictus alternative only exact copy solves Spirit and resistances','Check live trade, screenshot copy','Dastard Armour')}[stage]
    helm = {41:('Cowled Helm rare helmet keep if owned','26','maximum Life +80 minimum; two elemental resistances +25% each minimum; Intelligence +15 good','Keep entry helmet','Replace at 45','Keep owned','Cowled Helm'),
            55:('Closed Helm rare helmet','45, Strength 36, Dexterity 36','maximum Life +100 minimum; two elemental resistances +31% each minimum; Intelligence +20 good; Accuracy Rating good','Life resistance Intelligence','No Melee levels','Check live trade','Closed Helm'),
            66:('Soldier Helm rare helmet','51, Strength 40, Dexterity 40','maximum Life +110 minimum; maximum Life +140 good; two elemental resistances +31% each minimum; Intelligence +20 minimum toward Blasphemy','Attribute repair','Exact Soldier Helm icon missing, Closed Helm art labelled','Check live trade','Closed Helm'),
            90:('Soldier Helm rare helmet endgame','51, Strength 40, Dexterity 40','maximum Life +130 minimum; two elemental resistances +36% each good; Intelligence +25 minimum; Stun Threshold good; Accuracy Rating good','Final Life Intelligence','Exact icon missing labelled','Check live trade','Closed Helm')}[stage]
    rows=[
     row('Weapon Set I', 'Agnar Vampiric Longsword x2 Giant Blood dual wield' if agnar2 else 'Agnar Vampiric Longsword unique two-hand sword',
         '9, Strength 14, Dexterity 11; Giant Blood tripled 42 Strength / 33 Dexterity per sword' if agnar2 else '9, Strength 14, Dexterity 11',
         'Added Cold Damage per Player Level roll 4 to 7 best; minimum 3 to 6; Life Leech 10% minimum; Critical Hit Chance +7% minimum; Critical Damage Bonus +15% minimum',
         'Added Cold per level engine, both weapons hit separately final','About 2.8-3.1 Divine Orb each Dec 28-29 2026 NOT cheap, freeze needed penetration',
         'About 2.8-3.1 Divine Orb each checked 2026-12-28/29','Agnar'),
     row('Off hand', 'Agnar Vampiric Longsword second copy Giant Blood' if agnar2 else 'Greentusk Sanctuary Sword off hand entry',
         '9, tripled 42 Strength / 33 Dexterity' if agnar2 else '10, Strength 11, Dexterity 15',
         'Second Agnar same roll search 4 to 7 best; minimum 3 to 6; Life Leech 10% minimum' if agnar2 else 'Cheapest copy, rolls barely matter',
         'Dual wield second hit final' if agnar2 else 'Engage Parried entry',
         'Life from Strength halved Giant Blood' if agnar2 else 'Toy damage',
         'About 2.8-3.1 Divine Orb' if agnar2 else 'About 5-10 Exalted Orbs','Agnar' if agnar2 else 'Greentusk'),
     row('Weapon Set II Engage set','Greentusk Sanctuary Sword x2 Engage set','10, Strength 11, Dexterity 15',
         'Cheapest copies; Engage gem level 16 stop equals 3 Frenzy Charges','Engage fills Frenzy Charges one press','Never Eviscerate on this set, lock weapon sets','About 5-10 Exalted Orbs each','Greentusk'),
     row('Body armour',*body[:1],body[1],body[2],body[3],body[4],body[5],body[6]),
     row('Helmet',*helm[:1],helm[1],helm[2],helm[3],helm[4],helm[5],helm[6]),
     row('Amulet','Stellar Amulet rare','25, check exact copy tooltip',
         'Level of all Melee Skills +2 minimum; Level of all Melee Skills +3 good final; maximum Life +80 minimum; Spirit +30 minimum final toward 180; Intelligence +20 minimum final; all Attributes implicit +5 to +7',
         'Melee levels, Spirit, attributes','+3 Melee plus Spirit together very expensive, stage it','Check live trade','Stellar Amulet'),
     row('Ring 1','Prismatic Ring rare','35, check exact copy tooltip',
         'maximum Life +80 minimum; maximum Life +110 good; one elemental resistance +31% minimum; Adds Cold Damage to Attacks good; Intelligence +20 if Blasphemy stops',
         'Life resistance cold flat','Flat Fire or Lightning low value, do not pay premium','Check live trade','Prismatic Ring'),
     row('Ring 2','Prismatic Ring rare second ring','35, check exact copy tooltip',
         'maximum Life +80 minimum; biggest missing elemental resistance +31% minimum; Chaos Resistance +15% minimum; Adds Physical Damage to Attacks good; Strength or Dexterity repair',
         'Remaining resistance and Chaos target','All repairs together expensive','Check live trade','Prismatic Ring'),
     row('Belt','Ornate Belt rare','31, check exact copy tooltip',
         '2 Charm Slots minimum; 3 Charm Slots good; maximum Life +100 minimum; maximum Life +140 good; two elemental resistances +31% each minimum; Strength +25 good',
         'Charm slots Life resistances','1 charm slot skip','Check live trade','Ornate Belt'),
     row('Gloves','Doubled Gauntlets rare','33, check exact copy tooltip',
         'Level of all Melee Skills +1 minimum; Level of all Melee Skills +2 good final; maximum Life +80 minimum; increased Attack Speed 8% minimum; Adds Cold Damage to Attacks good; one elemental resistance +31% minimum',
         'Melee levels attack speed','+2 Melee plus Life resistance expensive','Check live trade','Doubled Gauntlets'),
     row('Boots','Stacked Sabatons rare','33, check exact copy tooltip',
         'Movement Speed 25% minimum; Movement Speed 30% good; maximum Life +80 minimum; one elemental resistance +31% minimum; Dexterity +20 good; Stun Threshold good',
         'Map speed Life Dexterity','Below 25% Movement Speed skip','Check live trade','Stacked Sabatons'),
     row('Charms and flask','Stone Charm + Thawing Charm + Ruby Charm resistance charm, Ultimate Life Flask','Check exact copy tooltip; flask 60',
         'Stone Charm stun defence; Thawing Charm freeze defence; third charm by biggest resistance gap; Ultimate Life Flask recovery',
         'Melee death causes covered','Charm slots limited by belt','Cheap first, check live trade','Stone Charm'),
     row('Jewels','Heart of the Well Diamond jewel, Pale Sovereign Demand Diamond late','Check exact copy tooltip',
         'Heart of the Well two useful lines minimum cold or attack or Life or Rage; Pale Sovereign Demand good Cold or Life Affinity only; rare jewel three useful modifiers minimum',
         'Ladder jewels 7/8 Heart, 6/8 Pale Sovereign','Pale price conflict 10-27 Divine by copy, bad Affinity skip',
         'Heart about 0.81-1 Divine base Dec 2026; Pale screenshot exact copy','Heart of the Well'),
    ]
    for i,r in enumerate(rows): r['order']=i+1
    return rows

def bozo_rows():
    r=gear_rows(90)
    r[0]=row('Weapon Set I','Agnar Vampiric Longsword single Giant Blood Bozo variant','9, tripled 42 Strength / 33 Dexterity','Added Cold Damage per Player Level 4 to 7 best; Life Leech 10% minimum; Critical Hit Chance +7% minimum','Bozo single Agnar plus shield','Less damage than dual Agnar Tul final','About 2.8-3.1 Divine Orb','Agnar')
    r[1]=row('Off hand',"Chernobog's Pillar Blacksteel Tower Shield",'65, Strength 91 check exact copy','Block Chance high roll; increased Armour 130% minimum; Fire Resistance and Chaos Resistance good; Life good','Gain 1% damage as extra Fire per 1% Block Chance, Raise Shield','Fire hybrid not pure cold, Strength requirement','About 186 Exalted Dec 16 2026 re-check live','Chernobog\'s Pillar')
    r[4]=row('Helmet','Constricting Command Viper Cap','38, Dexterity 54 check exact copy','Fewer enemies needed Surrounded roll best; maximum Life good; all Attributes good; Life Regeneration good','Surrounded defence and Defy synergy','Price sources conflict, screenshot roll','About 3.3 Divine Dec 16 2026 re-check','Constricting Command')
    r[5]=row('Amulet','Defiance of Destiny Jade Amulet','56','Recover Missing Life before Hit high roll; maximum Life or Strength good; allocated notable useful copy only','Bozo survivability amulet','No Melee levels or Spirit, exact copy matters','Price unverified re-check live','Defiance of Destiny')
    r[10]=row('Boots',"Uhtred's Legacy unique boots",'Check exact copy tooltip','Movement Speed good; Life and resistances must still cap; exact copy screenshot','Bozo boots','Stats price unverified here','Price unverified re-check live','Stacked Sabatons')
    for i,x in enumerate(r): x['order']=i+1
    return r
stages=[(41,'Stage 41 · Starting variant entry','41','Entry only, Agnar + Greentusk, keep Oil armour, test pack. Not final build.'),
        (55,'Stage 55 · No-lineage ladder link','55','Infernal Cry, Freezing Mark, Berserk climb, Knight Armour, Closed Helm.'),
        (66,'Stage 66 · Medved Rage stage','66','Medved Felling about 4.6 Divine, Dastard Armour, Soldier Helm, Spirit 90.'),
        (80,'Stage 80 · Dual Agnar Giant Blood','80+','Second Agnar, Giant Blood, Spirit gear to 120, Cannibalism II.'),
        (90,'Stage 90+ · Best final Tul Spirit 180','90+','Tul Stillness last, Blasphemy Enfeeble, Spirit 180, Life 3000+.'),
        (97,'Stage 97 · Bozo block variant Jack reference','97','Bozo_VonDumb: single Agnar + Chernobog shield, Herald of Ash hybrid, Life 4746 Block 78% Spirit 190. Survivability variant, Tul stays damage final.')]
# gear_rows keys 41/55/66/90; stage80 uses 66 body/helm with dual weapons
def rows_for(st):
    return gear_rows(90 if st==90 else 66 if st in (66,80) else st) if st!=80 else gear_rows(80) if False else _rows80()
def _rows80():
    r=gear_rows(66)
    # dual weapons: rebuild first two rows from 90 set
    r90=gear_rows(90); r[0]=r90[0]; r[1]=r90[1]
    for i,x in enumerate(r): x['order']=i+1
    return r
d['gearProgression']={'basis':'best climb stages, prices checked 2026-12-28/29 volatile',
 'note':'Starting variant entry only. Final dual Agnar, Spirit 180, Tul Stillness last. Click gear icon pins tooltip open.',
 'stages':[{'stage':label,'levels':lv,'note':note,'rows':(bozo_rows() if st==97 else rows_for(st))} for st,label,lv,note in stages]}
final_rows=rows_for(90)
d['endgameGearGuide']={'title':'Gemling Cold Eviscerate BEST gear — buy order one per slot',
 'note':'Buy climb order, not final only. Tul Stillness last. Prices 2026-12-28/29 volatile re-check live.',
 'current':'Jack Mercenary Gemling respec entry level 41, current level unknown. Final target Life 3000+, Spirit 180, attributes about Strength 140 Dexterity 110 Intelligence 135.',
 'targets':['Stage 41 entry Life 1600+, resistances capped, pack test','Stage 66 Life 2400+, Spirit 90 Herald+War Banner+Berserk','Stage 80 dual Agnar Life 2800+, Spirit 120 Cannibalism II','Stage 90+ final Life 3000+, Spirit 180 Blasphemy Enfeeble, Tul Stillness','Spirit math final 30+30+30+30+60=180, need about +80 Spirit gear over campaign 100'],
 'rows':final_rows}
d['gearBySlot']=[{'slot':r['slot'],'priorities':r['why'],'budgetOption':r['name'],'endgameOption':r['minStats'],
                  'iconUrl':r['iconUrl'],'iconSource':r['iconSource']} for r in final_rows]

d['gemLinks']=[
 {'skill':'Eviscerate','supports':['Defy II','Elemental Armament II','Rageforged II','Close Combat II',"Tul's Stillness"],
  'notes':'MAIN DAMAGE final Weapon Set I dual Agnar. Before Tul: Elemental Armament II, Close Combat II, Momentum, Defy II, Ice Bite II. Medved stage: Medved Felling, Embitter, Rageforged II, Momentum, Close Combat II. Cold Attunement NEVER here. Tul gain 40% Cold as Extra Chaos, requires level 65, about 43-47.5 Divine Orb Dec 29 2026 buy last.',**icon('Eviscerate')},
 {'skill':'Engage','supports':['Rapid Attacks II','Ancestral Call II','Charge Profusion II','Ancestral Advantage','Rage III'],
  'notes':'Weapon Set II Greentusk x2 only. Gem level 16 stop 3 Frenzy Charges, Rage III feeds Rageforged II.',**icon('Engage')},
 {'skill':'Infernal Cry','supports':['Cooldown Recovery II','Tireless','Lifetap'],
  'notes':'Warcry Empowers melee attacks gain extra Fire, Combust on death, 8 second cooldown. Embitter stage converts gained extra Fire to Cold. Gem 18 needs 137 Strength, do not force 20.',**icon('Infernal Cry')},
 {'skill':'Freezing Mark','supports':['Prolonged Duration II','Eternal Mark','Charged Mark'],
  'notes':'Rare/boss button before Engage. More Freeze buildup, activated buff gain Cold damage.',**icon('Freezing Mark')},
 {'skill':'Herald of Ice','supports':['Magnified Area II','Elemental Armament II','Cold Mastery','Cold Attunement'],
  'notes':'Aura 30 Spirit. Cold Attunement belongs HERE, 25% extra Cold to Herald only. Level where Dexterity/Intelligence passes.',**icon('Herald of Ice')},
 {'skill':'War Banner','supports':['Prolonged Duration II','Magnified Area II'],
  'notes':'30 Spirit reserved, press rare/boss at full Glory, fight inside banner.',**icon('War Banner')},
 {'skill':'Berserk','supports':['Cannibalism II'],
  'notes':'Aura 30 Spirit, Cannibalism II adds 30 Spirit reservation and 3% maximum Life on kill final stage. Rage effect increased, Life loss while not losing Rage.',**icon('Berserk')},
 {'skill':'Blasphemy','supports':['Enfeeble','Ritualistic Curse','Magnified Area II'],
  'notes':'Final luxury 60 Spirit per curse. Enfeeble aura enemies deal less Damage, magnitude reduced about 41-47%. Needs high Intelligence and Spirit 180 total.',**icon('Blasphemy')},
 {'skill':'Sandblast','supports':['Prolonged Duration II','Magnified Area II','Elemental Armament II'],
  'notes':'Dense pack Glory disk, GPU heavy, first removal if GTX 1660 SUPER hot.',**icon('Sandblast')},
 {'skill':'Fangs of Agnar','supports':[],'notes':'Granted by Agnar, secondary damage, not core button.',**icon('Fangs of Agnar')},
 {'skill':'Virtuous Barrier','supports':[],'notes':'Ascendancy granted defence, on once.',**icon('Virtuous Barrier')},
]
d['skillBar']={'basis':'suggested','note':'SUGGESTED keybinds, not official, rebind freely. Final 7 inputs: Engage, Eviscerate, Infernal Cry, Freezing Mark, War Banner, Sandblast, Dodge Roll. Auras on once.',
 'slots':[{'key':'LMB','skill':'Move','use':'Movement','stage':'Always'},
  {'key':'Q','skill':'Engage','use':'Fill Frenzy Charges and Rage','stage':'Every pack'},
  {'key':'RMB','skill':'Eviscerate','use':'Main damage spend charges','stage':'Every pack'},
  {'key':'W','skill':'Infernal Cry','use':'Empower before Engage dense/rare/boss','stage':'Cooldown'},
  {'key':'E','skill':'Freezing Mark','use':'Rare/boss before Engage','stage':'Rare/boss'},
  {'key':'R','skill':'War Banner','use':'Full Glory rare/boss','stage':'Rare/boss'},
  {'key':'T','skill':'Sandblast','use':'Dense pack full Glory, GPU warning','stage':'Dense'},
  {'key':'Space','skill':'Dodge Roll','use':'Telegraphs','stage':'Defence'}],
 'rotation':d['rotation']}
pick=[('41 entry','skill','Eviscerate','Main damage tier 11',None),('41 entry','skill','Engage','Frenzy Charges level 16 stop',None),
 ('Aura','spirit','Herald of Ice','30 Spirit shatter',None),('55','skill','Infernal Cry','Empower Combust',None),
 ('55','skill','Freezing Mark','Rare/boss freeze',None),('66 aura','spirit','Berserk','30 Spirit Rage',None),
 ('Socket','support','Elemental Armament II','25% more Elemental Attack Damage','Eviscerate'),
 ('Socket','support','Close Combat II','30% more within 1 metre','Eviscerate'),
 ('Socket','support','Defy II','Lucky while Surrounded','Eviscerate'),
 ('Socket early','support','Momentum','40% more after moving 2 metres, teleport interaction verify','Eviscerate'),
 ('Socket early','support','Ice Bite II','Freeze grants 30% extra Cold 6 seconds','Eviscerate'),
 ('Mid 4.6 Divine','support',"Medved's Felling",'Rage on hit attack speed Life cost','Eviscerate'),
 ('Mid','support','Embitter','Gained extra damage becomes Cold','Eviscerate'),
 ('Mid/final','support','Rageforged II','Spend 10 Rage 35% more Damage','Eviscerate'),
 ('Final last','support',"Tul's Stillness",'40% Cold as Extra Chaos, 43-47.5 Divine Dec 29 2026','Eviscerate'),
 ('Engage','support','Rage III','Rage feed','Engage'),('Herald','support','Cold Attunement','On Herald only never Eviscerate','Herald of Ice'),
 ('Spirit 120','support','Cannibalism II','+30 Spirit reservation 3% Life on kill','Berserk'),
 ('Spirit 180','spirit','Blasphemy','Enfeeble aura 60 Spirit',None),
 ('Sockets','jeweller',"Greater Jeweller's Orb",'Eviscerate sockets before luxury','Eviscerate')]
d['gemPickOrder']=[{'order':i+1,'when':w,'gemType':t,'pick':p,'why':y,**({'forSkill':f} if f else {})}
                   for i,(w,t,p,y,f) in enumerate(pick)]
d['gemPickOrderGaps']=['Best climb derived from ladder links, exact Jack copy untested.','Tul Stillness price volatile, buy last.']
d['gemLevelGuide']=[
 {'skill':'Eviscerate','priority':'1 highest','action':'Level and quality 20%, +Melee gear chase','target':'20+ with gear, ladder 29','requirement':'Gem 11 character 41, 41 Strength / 41 Dexterity; gem 20 character 90, 86 Strength / 86 Dexterity','quality':'20%','why':'Main damage 4 strikes per charge quality'},
 {'skill':'Engage','priority':'2 stop 16','action':'Level to 16 stop','target':'16','requirement':'Bolstering Implants +2 counts','quality':'Later','why':'3 Frenzy Charges'},
 {'skill':'Infernal Cry','priority':'3','action':'Level where Strength passes','target':'18 practical','requirement':'Gem 18 character 78, 137 Strength; gem 20, 157 Strength','quality':'Later','why':'Empower extra damage'},
 {'skill':'Herald of Ice','priority':'4','action':'Dexterity/Intelligence ladder','target':'15-20 by attributes','requirement':'Gem 15, 62 Dexterity / 62 Intelligence; gem 20, 86/86','quality':'Later','why':'Shatter clear 30 Spirit'},
 {'skill':'Berserk','priority':'5','action':'Strength ladder','target':'18 practical','requirement':'Gem 18, 137 Strength; 30 Spirit plus Cannibalism II 30 final','quality':'20%','why':'Rage effect'},
 {'skill':'Blasphemy','priority':'6 final','action':'Intelligence ladder','target':'18 practical','requirement':'High Intelligence, COW_TOP gem 18, 60 Spirit per curse','quality':'Later','why':'Enfeeble aura final'},
 {'skill':'Freezing Mark','priority':'7','action':'Level with Dexterity/Intelligence','target':'Check tooltip','requirement':'Check tooltip','quality':'Later','why':'Boss freeze'},
 {'skill':'War Banner','priority':'8','action':'Level Strength/Dexterity','target':'Check tooltip','requirement':'30 Spirit','quality':'Later','why':'Rare/boss banner'},
 {'skill':'Sandblast','priority':'9','action':'Optional dense clear','target':'Check tooltip','requirement':'Sword, Glory','quality':'Later','why':'GPU heavy optional'},
 {'skill':'Fangs of Agnar','priority':'10 granted','action':'Granted by Agnar','target':'Granted','requirement':'Agnar equipped','quality':'n/a','why':'Secondary damage'},
 {'skill':'Virtuous Barrier','priority':'11 granted','action':'Ascendancy granted on once','target':'Granted','requirement':'Essence of Virtue','quality':'n/a','why':'Defence Motes'}]
d['gemLevelNote']='Final attributes about Strength 140 Dexterity 110 Intelligence 135. Gem levels max 20 from uncut gems, do not force every gem 20. Spirit 90 to 120 to 180 climb.'
d['gameplaySteps']={'note':'Best rotation 7 inputs. Starting variant entry only. GPU warning Sandblast/shatter.',
 'play':[{'id':'pack','title':'Pack — Infernal Cry, Engage, Eviscerate','tag':'Every pack','skills':['Infernal Cry','Engage','Eviscerate'],
   'steps':['Infernal Cry near dense pack when cooldown ready.','Engage fill Frenzy Charges and Rage.','Eviscerate spend, Herald shatter. Sandblast full Glory dense only.']},
  {'id':'rare','title':'Rare — Mark, Cry, Engage, Eviscerate','tag':'Rare','skills':['Freezing Mark','Infernal Cry','Engage','Eviscerate'],
   'steps':['Freezing Mark rare.','War Banner if Glory full.','Infernal Cry, Engage, Eviscerate.']},
  {'id':'boss','title':'Boss — full sequence','tag':'Boss','skills':['Freezing Mark','War Banner','Infernal Cry','Engage','Eviscerate'],
   'steps':['Mark, banner full Glory, cry, Engage, Eviscerate repeat.','Keep Rage above 10, point blank Close Combat, Dodge Roll telegraphs.']}]}
d['stepByStepNote']='Best climb stages. Starting variant entry only, final Tul Spirit 180.'
def step(stage,levels,goal,gear,tree,gems,play):
    return {'stage':stage,'levels':levels,'goal':goal,'gear':gear,'tree':tree,'gems':gems,'play':play,
            'ascendancy':tree,'campaign':play,'rotation':play,'extras':gems,'buyOrder':gear}
d['stepByStepGuide']=[
 step('Stage 41 · Starting variant entry','41','Test Agnar swap, keep Oil gear',['Agnar first, Greentusk x2, keep armour'],['Attribute highway Battle-hardened'],['Eviscerate Engage Herald of Ice'],['Engage to Eviscerate pack test, entry only']),
 step('Stage 55 · No-lineage ladder','55','Infernal Cry Freezing Mark added',['Knight Armour Closed Helm gaps'],['Forces of Nature Unwavering Stance'],['No-lineage Eviscerate link'],['Cry Engage Eviscerate, Mark rare']),
 step('Stage 66 · Medved Rage','66','Medved stage Spirit 90',['Dastard Armour Soldier Helm'],['Jewel socket Life defence'],['Medved Embitter Rageforged, Berserk aura'],['Keep Rage, Life cost test']),
 step('Stage 80 · Dual Agnar','80+','Giant Blood Spirit 120',['Second Agnar, Spirit gear, Heart of the Well'],['Giant Blood, Iron Reflexes optional swap'],['Cannibalism II on Berserk'],['Dual hit pack/boss test GPU']),
 step('Stage 90+ · Best final','90+','Tul Spirit 180 Life 3000+',['Tul Stillness last, Spirit body/amulet, Pale Sovereign good copy'],['123/123 verify Iron Reflexes refund'],['Blasphemy Enfeeble, final Eviscerate link'],['Full 7-input rotation'])]
ta=d['treeAllocation']
ta['note']='123/123 Mercenary Gemling best version. Giant Blood dual Agnar endgame, Forces of Nature, Iron Reflexes optional 1-point swap verify refund.'
ta['attributeNote']='Final attributes about Strength 140 Dexterity 110 Intelligence 135. Eviscerate gem 20 needs 86 Strength / 86 Dexterity. Dual Agnar 42 Strength / 33 Dexterity per sword. Infernal Cry/Berserk gem 18 need 137 Strength.'
ta['gaps']=['Derived tree GGG 1.0.0 game 1.0.1, ladder nodes unverified.','Iron Reflexes 1 point from 54099, refund extra node verify connectivity.','Giant Blood Life from Strength halved.']
for t in ta['targets']:
    if t['name']=="Giant's Blood":
        t['role']='core'; t['why']="Giant's Blood BEST final dual Agnar, both weapons hit separately, requirement 42 Strength / 33 Dexterity per sword, Life from Strength halved"
        t['note']='Take stage 80 when second Agnar owned and Life 2800+.'
    if t['name'] in ("Solaris' Wrath","Viridi's Will"):
        t['why']=t['name']+': extra elemental after Frenzy Charge, full value now Cold Attunement is on Herald only, not Eviscerate'
if not any(t['name']=='Iron Reflexes' for t in ta['targets']):
    ta['targets'].append({'name':'Iron Reflexes','id':28492,'role':'extra',
      'why':'Iron Reflexes optional converts Evasion to Armour, 1 point from allocated 54099, refund one extra node stay 123, verify connectivity',
      'note':'Ladder 3/8. Optional swap, not in current 123.'})

assert len(ta['nodeIds'])==123 and len(set(ta['nodeIds']))==123
assert {x['id']:json.dumps(x,sort_keys=True) for x in k['builds'] if x['id']!='gemling-cold-eviscerate'}==others_before
P.write_text(json.dumps(k,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
sys.path.insert(0,str(ROOT))
import research_engine
research_engine.export_data_js(k)
print('reworked best build #32, chunks exported')
