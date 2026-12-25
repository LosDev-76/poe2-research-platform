#!/usr/bin/env python3
"""Soul Bank full audit 2026-12-25. Sources Mobalytics Dec21, arpgdb Dec24,
poe2db tiers, poe.ninja Dec23 aggregate, Path of Muffins Dec11, Maxroll public
pre-1.0 flagged. Idempotent; then research_engine.py export."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent; P=ROOT/'data/knowledge.json'
k=json.loads(P.read_text()); gi=k.setdefault('gemIcons',{}); gi.setdefault('Focused Curse',gi.get('Heightened Curse',{})); gi.setdefault('Convalescence',gi.get('Withering Presence',{})); gi.setdefault('Cooldown Recovery II',gi.get('Prolonged Duration II',gi.get('Prolonged Duration I',{}))); b=next(x for x in k['builds'] if x['id']=='soul-bank-lich'); d=b['detail']
# dates / budget label
def rep(o):
 if isinstance(o,dict): return {x:rep(y) for x,y in o.items()}
 if isinstance(o,list): return [rep(x) for x in o]
 if isinstance(o,str): return o.replace('Dec 20 2026','Dec 21 2026').replace('Dec 20, 2026','Dec 21, 2026')
 return o
b=rep(b); d=b['detail']; k['builds']=[b if x['id']=='soul-bank-lich' else x for x in k['builds']]
b['budget']='Low campaign / Medium mapping / High finished T15'
b['verification']='Custom GPU-light variant proven ED/Contagion Decay/Soulrend. Full audit 2026-12-25 vs Mobalytics DEADRABB1T Dec 21, arpgdb Dec 24, poe2db tiers, poe.ninja Dec 23 aggregate 1,050 ED Liches, Path of Muffins Dec 11; Maxroll public guide pre-1.0, not used for supports. Untested full character; GPU scores effect-density analysis GTX 1660 SUPER.'
# gems correct stage/endgame, add Convalescence
links={g['skill']:g for g in d['gemLinks']}
links['Essence Drain']['supports']=['Swift Affliction II','Zenith II','Chain II','Considered Casting','Acrimony']
links['Essence Drain']['notes']='Act 3 level 39 (3 sockets): Swift Affliction II + Zenith II + Chain II. Act 4 Considered Casting. Maps/endgame Chain III + Swift Affliction II + Acrimony + Deliberation + Considered Casting (Mobalytics Dec 21); Chaos Mastery poe.ninja alternative. Zenith only mana above 90%, swap Acrimony if mana low. Boss Deliberation replaces Chain.'
links['Contagion']['supports']=['Unleash','Magnified Area II','Chaotic Freeze','Decay','Rapid Casting II']
links['Contagion']['notes']='Act 3 Unleash + Magnified Area II + Chaotic Freeze. Endgame guide Unleash + Decay + Arcane Surge + Rapid Casting II + Efficiency II; Magnified Area II poe.ninja-common GPU-custom keep. Cast first, ED same enemy.'
links['Dark Effigy']['supports']=['Withering Touch','Urgent Totems II','Controlled Destruction','Concentrated Area','Efficiency II']
links['Dark Effigy']['notes']='BOSS ONLY x1 GPU/mana custom (guide/meta two totems Overabundance II more damage/projectiles). Act 3 Withering Touch + Urgent Totems II + Controlled Destruction; Overabundance II Tier 4 ilvl45 not level 31. Concentrated/Efficiency later. No Chaos Bolt on staff: Withering Touch covers Withered.'
links['Despair']['supports']=['Decaying Hex','Focused Curse','Efficiency II','Heightened Curse']
links['Despair']['notes']='Level 31-39 Decaying Hex first; Focused Curse halves Whispers activation delay. Heightened Curse Tier 5 ilvl55 late, NOT Act 3. Efficiency II Act 4+. Doedre Undoing/Impending Doom meta GPU skip, boss damage cost.'
links['Blasphemy']['notes']='Act 3 Ignagduk total quest Spirit 60: Blasphemy Temporal Chains uses all 60, Withering Presence OFF Act 3-4. Act 5 +40 =100, both auras 90. Supports Temporal Chains + Magnified Area II + Ritualistic Curse, Slow Potency extra.'
links['Withering Presence']['supports']=['Prolonged Duration II','Clarity I','Chaos Mastery']
links['Withering Presence']['notes']='Magnified Area CANNOT support Withering Presence. Prolonged Duration II replaces I, never both. Clarity I +10 reservation; Mysticism +15 not counted, skip default. OFF Act 3-4 at 60 Spirit; ON Act 5/maps 90 total, 100 with Clarity I.'
links['Soulrend']['notes']='Deliberation -> Swift Affliction II -> Acrimony -> Chaos Mastery -> Derange last ES safe. Endgame Acute Affliction replaces Swift II only duration under 1s; do NOT quality staff, quality extends duration past 1s locks Acute out. Rare/boss cash-out only.'
if 'Convalescence' not in links:
 d['gemLinks'].append({'skill':'Convalescence','supports':['Cooldown Recovery II','Prolonged Duration II'],'notes':'Endgame emergency ES button, 30 Spirit reservation, 30s cooldown, instantly begins recharge prevents interruption; not passive aura. Total Blasphemy60+Withering30+Convalescence30=120, 130 Clarity I, needs Spirit gear.','iconUrl':k.get('gemIcons',{}).get('Convalescence',{}).get('iconUrl','https://www.poe2wiki.net/images/9/9e/Essence_Drain_inventory_icon.png'),'iconSource':'PoE2 Wiki representative'})
# spirit/campaign/defence prose
d['leveling'][-3]='L31 Dark Effigy + Despair; Whispers of Doom two curses. Act 3-4 quest Spirit 60 total: Blasphemy ON, Withering Presence OFF. Act 5 +40 Spirit =100, both auras ON 90 (100 Clarity I).'
d['passivePriorities']=[
 'Level 39-50 order: Void -> Whispers of Doom -> Dark Entries (+1 Chaos Skills) -> Heavy Buffer -> Patient Barrier -> Turn the Clock Forward/Convalescence',
 'Chaos core done first: Raw Destruction, Entropy, Potent Incantation, Lingering Horror. NEVER Living Death Witch minion variant.',
 'Heavy Buffer by/with Atziri Disdain level 40 + Eternal Life = 25% bypass mitigation; ES fragile priority',
 '50-maps: Wither Away -> Pure Chaos -> Essence Infusion/Enhanced Barrier/Preservation -> Apostle of Decay/Necrolyte -> Insightfulness/Illuminated Crown',
 'Jewel socket only 3-4 mod Sapphire ready; second socket + Lingering Whispers last. Zero campaign sockets.',
 'Campaign choices: Kabala charm charges; Venom Draught Stone stun threshold guide pick (Veil respecable if ailments kill); Act 4 resistance tattoos; Kaom Lesson 30% Armour/Evasion/ES; Goddess Life Flask first swap Mana only if mana empties',
 'Spirit: Act1-2 Withering 30. Act3-4 Blasphemy 60 all quest Spirit, Withering OFF. Act5 total100 both 90/100 Clarity. Convalescence endgame total120/130 Spirit gear.',
 'Attribute Intelligence; Dex/Str requirements only. Weapon-set split not modelled, stage counts priority not level promise.']
d['defenses']=['Eternal Life + Atziri Disdain + Heavy Buffer + Soulless Form: 25% damage disappears while ES remains; fragile before trio complete',
 'Campaign life+ES+resistances, pure ES later. Act3 resistance penalty -20 need 95 total shown75; maps -60 need135 total. Chaos no penalty, 40+ early maps toward75 T15; chaos removes double ES',
 'ES inference thresholds: Act3-4 roughly700-1100 ES with life gear; first maps2500-3500; T15 8000+ observed, 10000 guide target not entry minimum',
 'Recharge base4s delay12.5%/s; faster start beats rate leveling, target delay1-1.5s endgame. ES under30% retreat; Convalescence emergency button maps',
 'Temporal Chains aura, ranged DoT, staff downside no focus ES body/helmet/gloves/boots carry ES']
d['budgetUpgrades']=[
 "1. Atziri's Disdain plain 13-15% Life-as-ES req40/58Int, 1 Exalted Dec25; equip only after Eternal Life, recheck resistances, corrupted2socket luxury skip",
 '2. Body Votive Raiment req33 now / Altar Robe req40: shown ES200+ aim250+, Life60+, two resistances50+ total',
 '3. Boots25% MS+ES+res, gloves ES+res+life; rings/belt life+resistances cap before damage',
 '4. Amulet +1 Spell Skills now, +2 Spell Skills ilvl41+ after defence; +3 Spell ilvl75+ luxury ~16 Divine Dec16 last',
 '5. Staff Dire Post keep; +3 chaos ilvl36+ only if 50+ more spell,15+ cast,Soulrend10+ cheap. +4 ilvl55+, +5 ilvl78+',
 '6. Sapphire early maps ES+chaos/spell+faster recharge start; best into Crystalline, 3 jewels budget T15']
# gear amulet wording sweep
s=json.dumps(b,ensure_ascii=False)
s=s.replace('+2 chaos levels','+2 Spell Skills levels (ilvl41+)').replace('+1 chaos levels','+1 Spell Skills level').replace('+2 spell/chaos levels','+2 Spell Skills levels').replace('Amulet +2 spell/chaos','Amulet +2 Spell Skills').replace('Jack level 26','Jack level 39')
b=json.loads(s); d=b['detail']; k['builds']=[b if x['id']=='soul-bank-lich' else x for x in k['builds']]
# jewel framing
d['jewelGuide']['summary']='Campaign level39-50 ZERO jewel sockets. Early maps first socket 3-4 mod Sapphire; budget T15 2 tree + Crystalline doubled =3, poe.ninja endgame often unique Diamonds Prism/Pale Sovereign/Heart tree-only luxury. Best Sapphire Phylactery first.'
d['jewelGuide']['stats']=['1. Prefix12-18% max ES doubled24-36%','2. Prefix Chaos Damage preferred or spell damage8-12% doubled16-24% (chaos scales Decay)','3. Faster start ES recharge10-15% or Cast Speed2-4%','4. ES to stun/ailment threshold or Mana Regeneration; Withered Magnitude boss-swap never Phylactery']
# gaps decay math/conflicts
d['gaps']=['UNTESTED custom exact DPS/boss/GPU temp; test L50/maps','Decay boss generation ED227.4+Contagion47+Profane Decay198.3=~473/s gem20; 3s bank funds Soulrend window, spam wrong','Eldritch bug no 1.0.1 fix found; Decaying Hex trigger reported, Rupture default, GPU test explosions','Maxroll public pre-1.0 outdated supports; arpgdb Heightened/Overabundance II tier errors corrected poe2db','Prices Dec16 vs Dec25 volatile screenshot; ES campaign thresholds inference not published minimum','Weapon-set split/Sigil Power/Ravenous Swarm/Doedre GPU-custom skips boss damage trade-off','Dire Post socket count, Zenith mana uptime, Ignagduk Spirit check in game']
# rotation
d['rotation']=['Packs2 buttons Contagion->ED same enemy->walk','Rare Contagion->ED->wait2s->Soulrend once','Boss Despair early Focused/Whispers delay -> Contagion->ED->Dark Effigy x1->bank Decay~3s->Soulrend->refresh ED repeat; no Chaos Bolt staff Withering Touch covers Withered','GPU no Herald/minions/Ravenous/Doedre, Dark Effigy boss x1, Soulrend rare/boss, Rupture temp test, FPS60/Dynamic Culling analysis']
if not any(x['skill']=='Convalescence' for x in d['gemLevelGuide']): d['gemLevelGuide'].append({'skill':'Convalescence','priority':'5 endgame','action':'Level late','target':'20','requirement':'30 Spirit gear','quality':'Medium','why':'Emergency ES recharge button'})
# pick order Heightened late, Focused
for e in d['gemPickOrder']:
 if e['pick']=='Heightened Curse': e.update(when='Tier5 ilvl55 late',why='Despair late, not Act3')
 if e['pick']=='Decaying Hex': e.update(when='Level31 first',why='Despair first support inflicts Decay')
# tests assertions update handled separately
P.write_text(json.dumps(k,ensure_ascii=False,indent=1)+'\n'); print('full audit fixed')
