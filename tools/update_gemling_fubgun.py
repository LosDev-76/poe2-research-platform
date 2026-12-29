#!/usr/bin/env python3
"""Add fubgunfubguny verified data to build #32, re-decide best variant.

Jack references 2026-12-29: Bozo_VonDumb + fubgunfubguny poe.ninja.
Browser extraction after waiting succeeded 2026-12-29 21:56 Asia/Bangkok:
fubgun level 97 Gemling, Eviscerate 11M shown, tri-element no Herald,
Agnar + Chernobog shield, Mageblood, Morior +70 Spirit, Spirit 220,
Armour 17610 Block 50% Life 3055 ES 644 EHP 52k.
Prices checked 2026-12-29: Mageblood about 493-540 Divine (poeoverlay
P25 493 Dec 28, poe2economy/dadsofexile 540 Dec 29), Morior base
4.7-7.15 Divine exact Spirit copy premium unverified, Chernobog about
0.11 Divine / 39 Exalted, Constricting Command about 0.15 Divine /
58 Exalted, Olroth/Melting about 0.1 Divine each, From Nothing base
0.05 Divine, Megalomaniac base about 1 Divine, Heart of the Well
about 0.79 Divine, Pale Sovereign about 32 Divine (sources conflict
12-35, exact Affinity copy matters). Agnar 2.8-3.1, Tul 43-47.5.
Mechanics verified: Integrated Efficiency legal without Advanced
Thaumaturgy (Essence 2 + Bolstering 2 + Gem Studded 2 + Integrated 2
= 8), Elemental Conflux 60 Spirit, Charge Regulation 30 + Cannibalism
I 15 + Vitality I 20 = 65, Blasphemy Enfeeble 60, War Banner 30,
Berserk 30, Magma Barrier 30. Sum 275 > pool 220: exact on/off set
derived/unverified, do not copy blind.
Decision: fubgun = best OVERALL ceiling, Tul = best COLD, Bozo =
best tanky/value. Preview only, NO PUSH until Jack approves.
Idempotent. Then: python3 research_engine.py export + tests.
"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
others = {b['id']: json.dumps(b, sort_keys=True) for b in k['builds']
          if b['id'] != 'gemling-cold-eviscerate'}
b = next(x for x in k['builds'] if x['id'] == 'gemling-cold-eviscerate')
d = b['detail']; GI = k['gemIcons']
gear_icons = json.loads((ROOT/'assets/gear-icons.js').read_text()
                        .split('= ',1)[1].rsplit(';',1)[0])

def gicon(name, rep=None):
    if name in gear_icons:
        return gear_icons[name], f'PoE2 Wiki exact icon: {name} inventory icon.png'
    if rep and rep in gear_icons:
        return gear_icons[rep], f'Representative real icon ({rep} art); exact {name} icon not in verified set yet'
    e = GI.get(name) or GI['Eviscerate']
    return e['iconUrl'], e['iconSource']

# --- identity / verdict ---
b['name'] = 'Gemling Eviscerate — Best Overall Tri-Element Shield + Best Cold Tul'
b['tier'] = 'A'; b['mapping'] = 5; b['bossing'] = 4
b['budget'] = 'Very High (fubgun) / High (Tul cold)'
b['creator'] = ('DERIVED BEST versions for Jack (researched 2026-12-29; templates fubgunfubguny level 97 '
 'poe.ninja 11M tri-element shield, COW_TOP level 97 8.0M Tul cold, Bozo_VonDumb level 97 5.0M block; '
 'exact copies untested in Jack hands, ladder gear rolls/passives unverified)')
b['summary'] = (
 'VERDICT 2026-12-29: best OVERALL ceiling is fubgunfubguny tri-element shield version (Eviscerate 11M shown, '
 'Cold 217k Fire 131k Lightning 57k, NO Herald, Elemental Conflux, Agnar + Chernobog Pillar shield, Mageblood '
 'about 493-540 Divine Orb, Morior Invictus +70 Spirit, Spirit 220, Armour 17610, Block 50%, Life 3055, '
 'Energy Shield 644, EHP 52k) — but Mageblood alone costs about 10x the whole Tul final, so it is a chase '
 'variant, not the buy-first build. Best COLD version stays Tul Freeze Shatter: Giant Blood dual Agnar, '
 'Herald of Ice, Eviscerate Defy II / Elemental Armament II / Rageforged II / Close Combat II / Tul Stillness '
 '43-47.5 Divine Orb last, Spirit 180. Best tanky/value is Bozo block variant Life 4746 Block 78%. '
 'Climb: starting variant level 41, no-lineage, Medved Felling about 4.6 Divine, dual Agnar, Spirit gear, '
 'Tul last; fubgun stage only after Mageblood money. Prices checked 2026-12-29 volatile, re-check live.')
for s in [
 'BEST OVERALL ceiling fubgunfubguny level 97: Eviscerate 11M shown, 15.66/s, crit 26.6%/370%, hit 100%, radius 6.3m, gem 29/24, no lineage support needed',
 'fubgun defence: Armour 17610, Block 50%, Life 3055, Energy Shield 644, resistances 75/75/76/75, EHP 52k, movement 175%, item rarity 160%',
 'Integrated Efficiency legal without Advanced Thaumaturgy: 20% increased Damage per red support, 6% Skill Speed per green, 20% Critical Hit Chance per blue']:
    if s not in b['strengths']: b['strengths'].append(s)
for w in [
 'fubgun cost wall: Mageblood about 493-540 Divine Orb checked 2026-12-29, plus Pale Sovereign about 32 Divine, exact-copy jewels; do NOT buy first',
 'fubgun is tri-element, NOT cold: no Herald, Elemental Conflux random element every 8 seconds, Surrounded scaling weak on lone boss, bossing reliability 4/5 despite 11M ceiling',
 'fubgun Spirit math derived: listed reservations sum about 275 vs pool 220, exact on/off set unverified, verify in game before copying']:
    if w not in b['weaknesses']: b['weaknesses'].append(w)

# --- sources: replace fubgun failed entry ---
src = d['sources']
for s in src:
    if 'fubgunfubguny' in s.get('url',''):
        s.update({'creator':'poe.ninja Jack reference extracted 2026-12-29 21:56 Asia/Bangkok',
         'title':'fubgunfubguny level 97 Gemling Eviscerate 11M tri-element no Herald, Agnar Chernobog Mageblood Morior Spirit 220 Armour 17610 Block 50%'})
if not any('poe2economy' in s.get('url','') for s in src):
    src.append({'creator':'Price check 2026-12-29 (poe2economy/poeoverlay/dadsofexile, volatile)',
     'title':'Mageblood 493-540 Divine, Morior base 4.7-7.15 Divine, Chernobog 0.11 Divine, Constricting Command 0.15 Divine, flasks 0.1 Divine each, Pale Sovereign about 32 Divine',
     'url':'https://poe2economy.com/economy/conquerors-of-wraeclast/mageblood/'})
b['sources'] = [s['url'] for s in src]

# --- gaps: remove fubgun unverified, add honest new gaps ---
d['gaps'] = [g for g in d['gaps'] if 'fubgunfubguny Jack reference extraction failed' not in g]
for g in [
 'fubgun passive notable list NOT readable (canvas tree); Iron Reflexes + Surrounded/block scaling targets derived from aggregated stats only, Tactical Retreat hover-verified. Do not fabricate allocation.',
 'fubgun Spirit reservations listed sum about 275 (Conflux 60 + Charge Regulation 65 with Cannibalism I/Vitality I + Blasphemy 60 + War Banner 30 + Berserk 30 + Magma Barrier 30) vs pool 220: exact on/off or weapon-set split unverified, derived reconstruction only.',
 'Mageblood charm slots conflict sources 1-2 vs 1-3 in 1.0 (fubgun shows 4 charm slots with belt); verify exact copy. Morior +70 Spirit exact-copy price unverified, base 4.7-7.15 Divine Dec 29.',
 'Exact-copy jewel prices unverified: From Nothing Blood Magic 14% Attributes, Megalomaniac Battle Trance/Endless Circuit/Primal Sundering, Heart of the Well rolls; base prices only.']:
    if g not in d['gaps']: d['gaps'].append(g)

# --- comparison text ---
comp = ('HEAD-TO-HEAD 2026-12-29: fubgun 11M tri-element shield best OVERALL ceiling, Armour 17610 Block 50% '
 'EHP 52k movement 175% rarity 160%, but Mageblood 493-540 Divine makes it chase-only. Tul 8.0M dual Agnar '
 'best COLD, freeze control, Tul 43-47.5 Divine last. Bozo 5.0M Life 4746 Block 78% best tanky/value, '
 'Herald of Ash hybrid. Mapping all 5/5; bossing page 4/5: fubgun damage ceiling highest but Surrounded/'
 'Defy/Conflux random element reliability, Tul freeze not guaranteed, Bozo tankiest slowest.')
for key in ('endgameScaling','bossingTips','mappingTips','defenses'):
    if comp not in d[key]: d[key].append(comp)
tree_note = ('fubgun tree targets DERIVED from aggregated stats, not allocation: Iron Reflexes keystone, '
 '225% increased Attack Damage while Surrounded, 1% increased Damage per 1% Block, damage per lowest '
 'attribute, +1 Maximum Frenzy Charges, +14 Maximum Rage, Tactical Retreat hover-verified. Passive 101 + '
 'Weapon Set 23/23 + ascendancy 8 on poe.ninja. Ascendancy Integrated Efficiency instead of Advanced '
 'Thaumaturgy legal 8 points: Essence of Virtue, Bolstering Implants, Gem Studded, Integrated Efficiency.')
if tree_note not in d['passivePriorities']: d['passivePriorities'].append(tree_note)

# --- variant skills ---
def add_skill(skill, supports, notes, rep):
    if any(g['skill']==skill for g in d['gemLinks']): return
    url, source = gicon(skill, rep)
    d['gemLinks'].append({'skill':skill,'supports':supports,'notes':notes,
                          'iconUrl':url,'iconSource':source})
add_skill('Elemental Conflux (fubgun variant)', ['Fire Mastery'],
 'FUBGUN VARIANT ONLY, no Herald. 60 Spirit, 53-59% more damage with one random element, changes every 8 seconds. Gem 19/4 on fubgun, Intelligence requirement high, do not force level 20.', 'Herald of Ice')
add_skill('Charge Regulation (fubgun variant)', ['Cannibalism I','Vitality I'],
 'FUBGUN VARIANT ONLY. 30 Spirit + Cannibalism I 15 + Vitality I 20 = 65 Spirit. Buffs per charge type, consumes charges. Exact Spirit on/off set derived, verify in game.', 'Berserk')
add_skill('Sword Slash (fubgun variant)', ['Elemental Focus','Rapid Attacks II','Magnified Area II','Potent Exposure','Elemental Armament II'],
 'FUBGUN VARIANT clear skill 895k shown, gem 26/4, second Sword Slash setup exists. Tul cold final does not need it.', 'Sword Slash')
for entry in [
 {'skill':'Elemental Conflux (fubgun variant)','priority':'variant only','action':'Level where Intelligence passes, do not force 20','target':'19 fubgun','requirement':'Tier 14 Spirit gem, gem 14 character 58, 103 Intelligence; 60 Spirit','quality':'Later','why':'Random element more damage, no Herald'},
 {'skill':'Charge Regulation (fubgun variant)','priority':'variant only','action':'Level where Dexterity/Intelligence passes','target':'19 fubgun','requirement':'Tier 14, gem 14 character 58, 57 Dexterity / 57 Intelligence; 65 Spirit with supports','quality':'Later','why':'Charge buffs crit, skill speed, armour'},
 {'skill':'Sword Slash (fubgun variant)','priority':'variant only','action':'Level with +Melee gear','target':'26 fubgun','requirement':'Sword skill, check tooltip','quality':'Later','why':'Clear skill 895k shown'}]:
    if not any(e['skill']==entry['skill'] for e in d['gemLevelGuide']):
        d['gemLevelGuide'].append(entry)
# Eviscerate note append fubgun link
for g in d['gemLinks']:
    if g['skill']=='Eviscerate' and 'fubgun link' not in g['notes']:
        g['notes'] += (' Fubgun link (no lineage): Close Combat II, Elemental Armament II, Rageforged II, '
                       'Momentum, Defy II, gem 29/24, 11M shown tri-element.')

# --- fubgun gear stage 13 rows ---
def row(slot,name,req,minstats,why,downside,price,icon_name,rep,order):
    url, source = gicon(icon_name, rep)
    return {'slot':slot,'name':name,'req':req,'status':'FUBGUN BEST OVERALL CHASE',
            'minStats':minstats,'why':why,'downside':downside,'price':price,
            'iconUrl':url,'iconSource':source,'order':order}
stage = {'stage':'Stage 97 · fubgun best overall tri-element shield Jack reference',
 'levels':'97',
 'note':'Best OVERALL ceiling 11M, NOT cold, Mageblood chase only. Buy Tul cold final first unless Mageblood money ready. Click gear icon pins tooltip.',
 'rows':[
  row('Weapon Set I','Agnar Vampiric Longsword single Giant Blood fubgun','9, Strength 14, Dexterity 11 (tripled 42/33 Giant Blood)',
      'Added Cold Damage per Player Level 4 to 7 best, minimum 3 to 6; Life Leech 10% minimum; Critical Hit Chance +7% minimum',
      'Cold engine, Fangs of Agnar, single sword plus shield','Freeze penetration only part of tri-element damage','About 2.8-3.1 Divine Orb Dec 29 2026','Agnar',None,1),
  row('Off hand',"Chernobog's Pillar Blacksteel Tower Shield",'61, Strength 86',
      'Block Chance high roll; Armour increased 100-150%; Fire Resistance +30-40%; Chaos Resistance +23-29%',
      'Gain 1% damage as Fire per 1% Block, Raise Shield, Block 50% total','Fire scaling, not cold','About 0.11 Divine Orb / 39 Exalted Orbs Dec 29 2026',"Chernobog's Pillar",None,2),
  row('Weapon Set II Engage set','Greentusk Sanctuary Sword x2 Engage set (derived, set II not inspected)','10, Strength 11, Dexterity 15',
      'Cheapest copies; Engage fills Frenzy Charges','Charge engine','Weapon Set II equipment not inspected on fubgun, derived','About 5-10 Exalted Orbs each','Greentusk',None,3),
  row('Body armour','Morior Invictus Grand Regalia +70 Spirit copy','65, Strength 41, Dexterity 41, Intelligence 41',
      'Spirit per socket filled modifier mandatory, +70 Spirit total shown; Life and resistances socket lines',
      'Spirit 220 pool enables Conflux/Blasphemy stack','Exact Spirit copy premium unverified, screenshot exact copy','Base 4.7-7.15 Divine Orb Dec 29 2026, Spirit copy more','Morior Invictus',None,4),
  row('Helmet','Constricting Command Viper Cap','38, Dexterity 54',
      'Require 2-4 fewer enemies to be Surrounded, best 4; maximum Life +80-120; all Attributes +10-15',
      'Surrounded scaling always on in packs','Cannot guarantee Surrounded alone on boss','About 0.15 Divine Orb / 58 Exalted Orbs Dec 29 2026','Constricting Command',None,5),
  row('Amulet','Portent Amulet rare (fubgun Rapture Charm)','check exact copy',
      'maximum Life +70 minimum; +1 Level of Melee Skills if cheap; resistances to cap 75/75/76/75; attributes Strength/Dexterity/Intelligence',
      'Gem levels and attribute ladder 210/146/131','Exact rolls unverified','Rare price by roll, screenshot exact copy','Portent Amulet','Stellar Amulet',6),
  row('Ring 1','Topaz Ring rare (fubgun Morbid Eye)','check exact copy',
      'maximum Life +60 minimum; Lightning Resistance implicit plus Fire/Cold/Chaos Resistance to cap; flat elemental damage if cheap',
      'Resistance cap and tri-element flat damage','Exact rolls unverified','Rare price by roll','Topaz Ring',None,7),
  row('Ring 2','Topaz Ring rare second ring (fubgun Dire Grasp)','check exact copy',
      'maximum Life +60 minimum; resistances to cap; attributes if needed',
      'Resistance cap','Exact rolls unverified','Rare price by roll','Topaz Ring',None,8),
  row('Belt','Mageblood Utility Belt','55',
      'Mage Legacies exact copy screenshot mandatory: movement speed, skill speed, resistances, critical hit chance legacies best; duplicate legacy boosts all',
      'Permanent legacy bonuses, 20% flask recovery instant, charm slots, movement 175%','COST WALL about 493-540 Divine Orb, buy LAST or never','About 493-540 Divine Orb Dec 28-29 2026, rising, re-check live','Mageblood',None,9),
  row('Gloves','Ornate Mitts rare (fubgun Gloom Grasp)','check exact copy',
      'maximum Life +70 minimum; Attack Speed; +1 Level of Melee Skills if cheap; resistances',
      'Gem level and speed','Exact rolls unverified','Rare price by roll','Ornate Mitts','Doubled Gauntlets',10),
  row('Boots','Ornate Greaves rare (fubgun Storm League)','check exact copy',
      'Movement Speed 30% minimum; maximum Life +70 minimum; resistances to cap',
      'Movement 175% total with Mageblood','Exact rolls unverified','Rare price by roll','Ornate Greaves','Stacked Sabatons',11),
  row('Charms and flask',"Olroth's Resolve + Melting Maelstrom + Nascent Hope / Beira's Anguish / Valako's Roar charms",'check exact copies',
      'Unique flasks and charms exact copies screenshot; Stone/Thawing still mandatory before Mageblood stage',
      'Flask recovery instant with Mageblood, charm defence','Charm slot count verify exact Mageblood copy','Flasks about 0.1 Divine Orb each Dec 29 2026, charms by copy',"Olroth's Resolve",'Ultimate Life Flask',12),
  row('Jewels','From Nothing + Heart of the Well + Megalomaniac + Pale Sovereign Demand + Plague Joy Ruby','20 jewels',
      'From Nothing Blood Magic radius 14% increased Attributes; Megalomaniac Battle Trance/Endless Circuit/Primal Sundering; Pale Sovereign exact Affinity screenshot',
      'Attribute, notable and affinity scaling','Exact-copy prices unverified, Pale about 32 Divine base sources conflict 12-35',
      'Base From Nothing 0.05 Divine, Megalomaniac about 1 Divine, Heart 0.79 Divine, Pale about 32 Divine Dec 29 2026 exact copies more','From Nothing',None,13),
 ]}
stages = d['gearProgression']['stages']
stages[:] = [s for s in stages if 'fubgun' not in s['stage'].lower()] + [stage]
d['gearProgression']['note'] = ('Climb Tul cold first. Stage 97 fubgun best overall tri-element shield is Mageblood chase, '
 'Stage 97 Bozo block tanky/value. Click gear icon pins tooltip open.')

assert all(json.dumps(x,sort_keys=True)==others[x['id']] for x in k['builds']
           if x['id']!='gemling-cold-eviscerate'), 'other builds changed'
P.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding='utf-8')
print('updated', b['name'], 'stages', len(stages), 'gemLinks', len(d['gemLinks']))
