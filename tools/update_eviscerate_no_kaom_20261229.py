import json, pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
P=ROOT/'data/knowledge.json'
k=json.loads(P.read_text(encoding='utf-8'))
b=next(x for x in k['builds'] if x['id']=='eviscerate-master-at-arms')
d=b['detail']
icons={
 'body':('https://www.poe2wiki.net/images/9/94/Ancestral_Mail_inventory_icon.png','PoE2 Wiki representative body armour icon; Dastard Armour / Morior Invictus art not in verified set'),
 'sword':('https://www.poe2wiki.net/images/6/6c/Claymore_inventory_icon.png','PoE2 Wiki file: Claymore inventory icon.png (representative two-hand sword)'),
 'greentusk':('https://www.poe2wiki.net/images/4/4b/Greentusk_inventory_icon.png','PoE2 Wiki file: Greentusk inventory icon.png'),
 'belt':('https://www.poe2wiki.net/images/9/94/Ancestral_Mail_inventory_icon.png','PoE2 Wiki representative armour icon; Heavy Belt art not in verified set'),
 'amulet':('https://www.poe2wiki.net/images/a/a1/Jade_Amulet_inventory_icon.png','PoE2 Wiki file: Jade Amulet inventory icon.png (representative amulet)'),
 'ring':('https://www.poe2wiki.net/images/a/a1/Jade_Amulet_inventory_icon.png','PoE2 Wiki representative jewellery icon; ring art not in verified set'),
 'boots':('https://www.poe2wiki.net/images/0/0c/Bronze_Greaves_inventory_icon.png','PoE2 Wiki file: Bronze Greaves inventory icon.png (representative boots)'),
 'gloves':('https://www.poe2wiki.net/images/4/43/Moulded_Mitts_inventory_icon.png','PoE2 Wiki file: Moulded Mitts inventory icon.png (representative gloves)'),
 'helmet':('https://www.poe2wiki.net/images/9/94/Ancestral_Mail_inventory_icon.png','PoE2 Wiki representative helmet icon; Blood Price art not in verified set'),
}
# reuse existing exact icons where present
for row in d.get('gearBySlot',[]):
    s=row.get('slot','').lower()
    if 'belt' in s and row.get('iconUrl'): icons['belt']=(row['iconUrl'],row.get('iconSource','existing verified icon'))
    if 'ring' in s and row.get('iconUrl'): icons['ring']=(row['iconUrl'],row.get('iconSource','existing verified icon'))

gear=[
 dict(order=1,slot='Body armour',name='Rare Dastard Armour now; Morior Invictus endgame',req='Dastard Armour 65; Morior Invictus 65',status='RECOMMENDED — NO KAOM',
  minStats='Dastard Armour: explicit maximum Life +180 minimum, +200 good; two elemental resistances +31% minimum each, +36% good; increased Armour and Evasion 60% minimum, 80% good; Stun Threshold +180 if cheap; Chaos Resistance bonus. Morior Invictus endgame: maximum Life per socket, increased global defences, attributes or resistances line — screenshot rolls and sockets before pay.',
  why='Keeps Herald of Blood + War Banner aura damage, carries Life/Armour/resistances Blood Price lacks. Morior later hybrid tanky without losing Spirit.',
  downside='Downside: Life lower than Kaom (Jack does not like Kaom — do not buy it). Morior roll/socket price variance.',
  price='Morior Invictus about 4.4-5.9 Divine checked 2026-12-28, stale — screenshot listing age/rolls. Dastard check live trade.',icon='body'),
 dict(order=2,slot='Weapon Set I second sword',name='Rare Greatsword (73) or Claymore interim, off hand with Giant\'s Blood',req='Greatsword 73; Claymore 51',status='RECOMMENDED',
  minStats='Physical Damage per Second 400 minimum, 450 good; Level of all Melee Skills +3 minimum; increased Attack Speed (Local) 15% minimum, 17% good; increased Physical Damage 110% minimum. Sort Physical Damage per Second.',
  why='Second physical hit leeches, Blood Loss and Herald of Blood stay alive; +Melee levels scale Eviscerate.',
  downside='Downside: Giant\'s Blood triples requirements, halves Life from Strength — attributes must pass with Vaal Artefacts. Skip +4 Melee Greatsword about 17 Divine now.',
  price='Budget +3 target; +4 copy about 17 Divine in Jack market check 2026-12-29 — skip now.',icon='sword'),
 dict(order=3,slot='Weapon Set I main sword',name='Rare Claymore owned (378 Physical Damage per Second, +3 Melee Skills)',req='51, Strength 59, Dexterity 42',status='OWNED KEEPER',
  minStats='Owned copy 378 Physical Damage per Second, +3 to Level of all Melee Skills, 24% increased Attack Speed. Replace only with Greatsword beating Physical Damage per Second and +Melee levels together.',
  why='Main physical damage engine, leech and Blood Loss alive.',
  downside='Downside: lower base than Greatsword; keep until budget Greatsword test passes.',price='Owned',icon='sword'),
 dict(order=4,slot='Weapon Set II Engage',name='Greentusk x2 unique one-handed sword',req='10, Strength 11, Dexterity 15',status='OWNED KEEPER',
  minStats='Both owned, rolls barely matter. Engage locked Weapon Set II only, Eviscerate locked Weapon Set I only.',
  why='Off hand Engage applies/consumes Parried, 3 Frenzy Charges at Engage gem 16, no manual Parry.',
  downside='Downside: never Eviscerate from Greentusk set.',price='Owned',icon='greentusk'),
 dict(order=5,slot='Belt',name='Rare Heavy Belt + Stone Charm',req='50',status='RECOMMENDED',
  minStats='Implicit increased Stun Threshold 25% or higher; maximum Life +100 minimum, +140 good; two elemental resistances +31% each; 2 Charm Slots. Stone Charm in belt.',
  why='Stun Threshold implicit plus Life/resistances, cheap stun-chain fix.',
  downside='Downside: skip expensive Stun Threshold suffix / 5 Divine belt.',price='Check live trade; cheap implicit only',icon='belt'),
 dict(order=6,slot='Amulet',name='Rare Stellar Amulet',req='24',status='RECOMMENDED',
  minStats='Level of all Melee Skills +2 minimum; maximum Life +70 minimum, +100 good; Strength or Dexterity +20 to +25 if short; elemental resistance or Chaos Resistance.',
  why='+Melee levels and attribute repair for Giant\'s Blood.',
  downside='Downside: +3 Melee copy item level 75+ expensive, later.',price='Check live trade',icon='amulet'),
 dict(order=7,slot='Rings',name='Rare Iron Ring / Prismatic Ring / Amethyst Ring x2',req='Check base tooltip',status='RECOMMENDED',
  minStats='Each: maximum Life +70 minimum, +100 good; one elemental resistance +31%; Adds Physical Damage to Attacks if cheap; Chaos Resistance toward 30% total.',
  why='Life, resistance cap, flat Physical converts through Eviscerate scaling.',
  downside='Downside: mana leech useless with Blood Price Blood Magic — do not buy.',price='Check live trade',icon='ring'),
 dict(order=8,slot='Boots',name='Rare Veteran Sabatons',req='65',status='RECOMMENDED',
  minStats='Increased Movement Speed 25% minimum, 30% good; maximum Life +70 minimum, +100 good; one elemental resistance +31%; attribute or Stun Threshold bonus.',
  why='Movement, Life, resistance cap.',
  downside='Downside: do not drop resistances below 75% for movement.',price='Check live trade',icon='boots'),
 dict(order=9,slot='Gloves',name='Entropy Grip owned +2 Melee Skills',req='Check owned tooltip',status='OWNED KEEPER',
  minStats='Keep +2 to Level of all Melee Skills. Replace only with +2 Melee Skills, maximum Life +100, increased Attack Speed 11% or Critical Hit Chance 24%, flat Physical Damage and resistance together.',
  why='+Melee levels scale Eviscerate; owned copy correct.',
  downside='Downside: replacement must beat all lines together, not one line.',price='Owned',icon='gloves'),
 dict(order=10,slot='Helmet',name='Blood Price unique Fierce Greathelm owned',req='51, Strength 73',status='OWNED KEEPER',
  minStats='Owned +220 maximum Life, 92% increased Armour, Blood Magic. Resistances zero — cap elsewhere.',
  why='Blood Magic solves mana, added Physical Damage from Life Cost, high Life/Armour.',
  downside='Downside: skills cost Life, needs Blood of the Arena leech and Life flask. Rare helmet only after Atalui\'s Bloodletting price check.',price='Owned',icon='helmet'),
]
for r in gear:
    u,s=icons[r.pop('icon')]; r['iconUrl']=u; r['iconSource']=s

b.update(
 name='Eviscerate Master at Arms — No-Kaom Tanky Quick Kill',
 creator='Definitiv/Mobalytics Eviscerate (updated Dec 27 2026) + Flash Step (Dec 28 2026) synthesis for Jack, no-Kaom rework 2026-12-29',
 summary='Full physical Eviscerate Master at Arms, no Kaom: rare Dastard Armour now, Morior Invictus endgame, aura kept (Herald of Blood + War Banner + Wind Dancer 90/100 Spirit). Engage fills Frenzy Charges on Greentusk set, Eviscerate spends them on two physical two-handed swords with Giant\'s Blood; boss adds Whispers of the Damned, Sandblast, Infernal Cry, Slicing Winds, Rending Dash. Tanky quick kill: Life 2,400-2,700, resistances 75/75/75, Chaos 30%, Unwavering Stance stun fix.',
 strengths=['Aura kept: Herald of Blood explosions + War Banner boss damage, no Kaom Spirit loss','Quick kill: Engage 3 charges, Eviscerate instant teleport strikes, pack one press target','Tanky: Dastard/Morior Life+Armour, Unwavering Stance, Heavy Belt + Stone Charm, Wind Dancer, leech overflow Abundance','Physical leech/Blood Loss/Herald alive on both swords'],
 weaknesses=['Life lower than Kaom version — Jack does not like Kaom, accepted trade','Boss extra buttons Whispers/Sandblast/Infernal Cry for quick kill','Giant\'s Blood attribute trap: Vaal Artefacts required, second sword must pass attributes','Morior Invictus roll/socket price variance, 4.4-5.9 Divine Dec 28 stale'],
 skills=['Eviscerate — Weapon Set I, two physical two-handed swords','Engage — Weapon Set II, Greentusk x2','Whispers of the Damned — boss before Engage','Sandblast / Infernal Cry / Slicing Winds / Rending Dash — full version boss/map extras','Herald of Blood — passive 30 Spirit','War Banner — 30 Spirit, press rares/boss at full Glory','Wind Dancer — passive 30 Spirit map tanky; Attrition swap boss damage','Blood of the Arena — granted ascendancy'],
 gear=[r['name']+' — '+r['minStats'] for r in gear[:6]],
 passive='Guts and Glory, Armed to the Teeth, Unwavering Stance, Life/Armour/Stun Threshold/resistances, Combat Prowess, Blood Rush, For Battle, Cruel Methods + jewel socket, Giant\'s Blood with second sword, Tempered Defences, Blade Catcher, Polished Iron, Beef',
 supports='Spirit 100: Herald of Blood 30 + War Banner 30 + Wind Dancer 30 = 90/100 map tanky; boss swap Wind Dancer to Attrition 30 damage. Eviscerate Heightened Charges, Close Combat II, Heavy Swing, Momentum test, Vampirism. Engage Rapid Attacks II, Charge Profusion II, Ancestral Call II.',
 verification='No-Kaom rework researched 2026-12-29 patch 1.0.1: Definitiv Mobalytics Dec 27, Flash Step Dec 28, poe.ninja snapshots Dec 19-25, Morior price Dec 28 stale. Jack level 70, Life 1,900 stun deaths, Claymore/Blood Price owned — verify current attributes, ascendancy points, resistances in game before buys.',
 budget='Medium',difficulty='Medium',confidence='medium',tier='S',mapping=5,bossing=5)
b['progression']={'kind':'ai-analysis','note':'No-Kaom rework stages derived from researched guide, verify in game.','earlyMaps':['Level 70-73 test: Life 2,400-2,700, resistances 75/75/75, Chaos 30%, pack one press, boss Whispers cycles.','Budget Greatsword +3 Melee at 73, skip +4 about 17 Divine.'],'endgame':['Morior Invictus good rolls/sockets after test, jewel beside Cruel Methods, +4/+5 Greatsword later.','Separate build #26 Oro Fire Eviscerate exists for fire version; this page physical no-Kaom.'],'leveling':['Jack rework level 70: Vaal Artefacts first (refund Defensive Styles if 6 ascendancy points), Unwavering Stance, Dastard Armour, Heavy Belt + Stone Charm.','Engage gem 16 STOP, Eviscerate quality 20% then base 20.','Test Life 2,400-2,700, resistances 75/75/75, Chaos 30%, pack one Engage + one Eviscerate, boss Whispers cycles.','Morior Invictus endgame only after test passes, screenshot rolls/sockets.']}

d['ascendancyOrder']=[
 '1. Formative Years -> Pit Fighter / Blood of the Arena — physical hits cause Blood Loss, kills leech Life, pays Blood Price Life costs.',
 '2. Manifold Master — third weapon set, free Weapon Mastery each set (Ruin Set I, Determination Engage set), Martial Weapons 20% reduced Attribute Requirements.',
 '3. Traditions of Combat -> Vaal Artefacts NOW — Martial Weapons 30% reduced Attribute Requirements for Giant\'s Blood. If 6 ascendancy points and Defensive Styles/Abundance taken: refund Defensive Styles at Hooded One, take Traditions Vaal, final trial take Abundance back. Commander Sword needing 149 Dexterity means Vaal not active yet.',
 '4. Defensive Styles -> Abundance final trial — Life Leech can Overflow maximum Life. Karui Artefacts later only if Strength 274 / Dexterity 149 without losing Life/resistances.']
d['rotation']=[
 'Normal pack: Engage once (3 Frenzy Charges at gem 16), Eviscerate once. Rending Dash / Slicing Winds to next pack if safe.',
 'Rare: War Banner at full Glory, Engage, Eviscerate; Sandblast/Infernal Cry if rare survives.',
 'Boss: Whispers of the Damned -> Engage -> Eviscerate. Sandblast / Infernal Cry between cycles, dodge telegraph, count cycles and flask use.',
 'Aura map tanky ON: Herald of Blood 30 + War Banner 30 + Wind Dancer 30 = 90/100 Spirit. Boss safe: swap Wind Dancer to Attrition 30 for damage.',
 'Stop Sprinting into packs: Engage in, Unwavering Stance stops Light Stun interrupt, Heavy Stun/boss slam still dodge.']
d['bossingTips']=[
 'Boss quick kill: Whispers of the Damned before Engage, War Banner placed at full Glory, then Eviscerate. Record cycles, lowest Life, flask charges.',
 'Attrition swap for long boss only if Wind Dancer survival not needed.',
 'Fail: Life falls steady, flask empty, pack needs 2+ Eviscerate every pack — fix Life/resistances/tree before sword buys, Morior only after test.']
d['mappingTips']=[
 'PASS: Life 2,400 minimum, 2,700 good; resistances 75/75/75; Chaos Resistance 30%; normal pack one Engage + one Eviscerate; rare 1-2 cycles.',
 'Stun test: small hits do not interrupt Engage/Eviscerate, sprint into pack no instant knockdown. Keep Stone Charm + Heavy Belt.',
 'Do not buy Kaom\'s Heart, Benevolence main-hand/second copy, +4 Melee Greatsword about 17 Divine now, Atalui expensive, mana leech ring, 5 Divine stun belt, Knight/Sunder/Cyclone gear.']
d['defenses']=[
 'Dastard Armour now, Morior Invictus endgame: Life, Armour/Evasion, resistances, global defences — aura kept, no Kaom.',
 'Unwavering Stance: Cannot be Light Stunned, sprint hits 35% Heavy Stun buildup, sprint movement bonus halved.',
 'Heavy Belt implicit Stun Threshold + Stone Charm, Wind Dancer evasion/knockback stages.',
 'Blood of the Arena + Vampirism leech, Abundance overflow final ascendancy.',
 'Resistances 75/75/75, Chaos Resistance 30%, Life 2,400-2,700 level 70-73 test target.']
d['passivePriorities']=[
 'Take in order: Guts and Glory, Armed to the Teeth, Unwavering Stance (4 points via attribute nodes), Life/Armour/Stun Threshold/resistances/Strength, Combat Prowess, Blood Rush, For Battle, Cruel Methods + jewel socket beside it.',
 'Giant\'s Blood keep only with second two-handed sword equipped and attributes pass with Manifold Master + Vaal Artefacts; triples requirements, halves Life from Strength.',
 'Jewel socket beside Cruel Methods after core: melee or sword damage 8-12%, increased Attack Speed 2-4%, Critical Damage Bonus 12-18%, maximum Life or resistance — minimum three useful modifiers.',
 'Then Attack/Melee/Sword damage, Area of Effect, Frenzy Charge, Rage. Avoid evasion/block split and mana nodes with Blood Price.']
d['leveling']=[
 'Jack level 70 rework, no reroll: ascendancy Vaal Artefacts first, Unwavering Stance, Dastard Armour, Heavy Belt + Stone Charm, resistances capped.',
 'Engage gem level 16 STOP, Eviscerate quality 20% first then base gem 20.',
 'Second sword budget +3 Melee Skills at level 73 Greatsword, skip +4 about 17 Divine now.',
 'Morior Invictus endgame after pack/boss/stun test passes.']
d['budgetUpgrades']=[f"{r['order']}. {r['name']} — {r['minStats']} Price: {r['price']}" for r in gear]
d['endgameScaling']=[
 'Morior Invictus good rolls/sockets, Greatsword +4/+5 Melee Skills later, Stellar Amulet +3 Melee item level 75+, jewel beside Cruel Methods, Heart of the Well luxury.',
 'Benevolence + Crest of Ardura dash set only as Flash Step variant later — never Benevolence main-hand for this tanky physical build.',
 'Atalui\'s Bloodletting only after price check, then rare helmet can replace Blood Price.']
d['keyUniques']=[
 'Blood Price helmet owned required level 51 — keeper, Blood Magic, +220 Life owned copy.',
 'Greentusk x2 required level 10 — keeper Engage set.',
 'Entropy Grip gloves +2 Melee Skills owned — keeper until beaten on all lines.',
 'Morior Invictus required level 65 endgame body — Life per socket, global defences, attributes/resistances, 4.4-5.9 Divine Dec 28 stale.',
 'STOP: Kaom\'s Heart (Jack does not like it), Benevolence main-hand, +4 Greatsword 17 Divine now.']
d['gaps']=[
 'No source measured Jack exact level 70 Dastard + Claymore + budget second sword; reversible test required.',
 'DPS snapshots vary 98k-992k by gear/config/date Dec 19-24; no Jack DPS promised.',
 'Morior Invictus price 4.4-5.9 Divine Dec 28 roll/socket variance, stale — screenshot listing age/rolls before pay.',
 'Momentum support teleport interaction test A/B; replace if clear identical.',
 'Current ascendancy points/attributes/resistances verify in game; 149 Dexterity Commander Sword report means Vaal Artefacts not active.']
d['verification']='No-Kaom rework 2026-12-29: Definitiv Dec 27, Flash Step Dec 28, poe.ninja Dec 19-25 snapshots, Morior price Dec 28 stale. Tree allocation reused 123/123 core 85 with Unwavering Stance, Giant\'s Blood, jewel socket beside Cruel Methods; ascendancy order changed to Vaal before Abundance.'
d['gearBySlot']=[{k:r[k] for k in ('slot','name','req','minStats','why','downside','price','iconUrl','iconSource')} for r in gear]
# gearBySlot renderer may expect budgetOption/endgameOption/priorities
for row,r in zip(d['gearBySlot'],gear):
    row['budgetOption']=r['name']; row['endgameOption']=r['minStats']+' Price: '+r['price']; row['priorities']=r['why']+' '+r['downside']
d['endgameGearGuide']={'title':'Eviscerate no-Kaom tanky quick kill gear — buy order (one recommended per slot, full statistics)',
 'note':'NO KAOM. Dastard Armour now, Morior Invictus endgame, aura kept. Morior 4.4-5.9 Divine checked 2026-12-28 stale, screenshot rolls/sockets/listing age. Skip +4 Melee Greatsword about 17 Divine now, Benevolence main-hand, mana leech ring, 5 Divine stun belt.',
 'current':'Jack level 70, Life 1,900 stun deaths, Claymore + Blood Price + Greentusk owned, Giant\'s Blood taken, Vaal Artefacts not active yet (Commander Sword 149 Dexterity report).',
 'targets':['Life 2,400 minimum, 2,700 good','Resistances 75/75/75, Chaos Resistance 30%','Normal pack one Engage + one Eviscerate, rare 1-2 cycles','Boss Whispers -> Engage -> Eviscerate cycles/flask recorded','Small hits no interrupt, sprint pack no instant knockdown'],
 'rows':gear}
d['gearProgression']={'basis':'derived stages, verified required levels','note':'Stage 1 level 70 rework Dastard, Stage 2 level 73 Greatsword budget, Stage 3 Morior endgame. Aura kept every stage, no Kaom.',
 'stages':[
  {'stage':'Stage 1 · Level 70 no-Kaom rework','levels':'70','note':'Vaal Artefacts, Unwavering Stance, Dastard Armour, Heavy Belt, resistances capped, test pack/boss/stun.','rows':[{k:r[k] for k in ('slot','name','req','minStats','iconUrl','iconSource')} for r in gear[:5]]},
  {'stage':'Stage 2 · Level 73 budget Greatsword','levels':'73','note':'Second sword +3 Melee Skills, skip +4 about 17 Divine. Stellar amulet, rings, Veteran Sabatons.','rows':[{k:r[k] for k in ('slot','name','req','minStats','iconUrl','iconSource')} for r in gear[5:9]]},
  {'stage':'Stage 3 · Morior endgame','levels':'75+','note':'Morior Invictus good rolls/sockets after test passes, jewel beside Cruel Methods, +4/+5 Greatsword later.','rows':[{k:gear[0][k] for k in ('slot','name','req','minStats','iconUrl','iconSource')},{k:gear[9][k] for k in ('slot','name','req','minStats','iconUrl','iconSource')}]}]}

gem_icons={name:url for name,url in k.get('gemIcons',{}).items()}
def gl(skill,supports,notes):
    r={'skill':skill,'supports':supports,'notes':notes}
    if skill in gem_icons: r['iconUrl']=gem_icons[skill]; r['iconSource']='Site gem icon set (real skill icon)'
    return r
d['gemLinks']=[
 gl('Eviscerate',['Heightened Charges','Close Combat II','Heavy Swing','Momentum','Vampirism'],'MAIN DAMAGE Weapon Set I only, two physical two-handed swords. Base gem max 20 character 90 Strength/Dexterity 86, quality 20% first = 4 strikes per Frenzy Charge. Supports: Heightened Charges tier 2, Close Combat II tier 5, Heavy Swing tier 4, Momentum tier 2 TEST A/B, Vampirism tier 1 leech.'),
 gl('Engage',['Rapid Attacks II','Charge Profusion II','Ancestral Call II'],'BUTTON 1 Greentusk Weapon Set II only. Gem level 16 STOP = 3 Frenzy Charges, higher cost only.'),
 gl('Whispers of the Damned',[],'BOSS extra button before Engage, practical gem 15-17, base max 20 Dexterity/Intelligence 86, cooldown 6 seconds. Must save boss cycle.'),
 gl('Sandblast',[],'Full version boss/map extra, base max 20, level as attributes allow. Armour break value physical build.'),
 gl('Infernal Cry',['Raging Cry','Echoing Cry','Tireless'],'Full version boss extra before Engage, base max 20 practical 19, Rage + extra Fire.'),
 gl('Slicing Winds',[],'Full version movement/damage extra, base max 20 practical 19, level as attributes allow.'),
 gl('Rending Dash',[],'Panic/movement/cull, base max 20 practical 19, Frenzy on kill, Blood Loss consume leech. Not Engage replacement on boss.'),
 gl('Herald of Blood',['Magnified Area II','Brutality II','Heft'],'AURA 30 Spirit ON once, all weapon sets. Explosion physical. Base max 20, level late by attributes.'),
 gl('War Banner',['Prolonged Duration II','Magnified Area II'],'30 Spirit reserve ON, press rares/boss at full Glory. Base max 20 character 90 Strength/Dexterity 86, level late.'),
 gl('Wind Dancer',[],'AURA 30 Spirit map tanky ON once, evasion stages/knockback. Base max 20 Dexterity 157, keep lower if Dexterity short. Total aura 90/100.'),
 gl('Attrition',[],'BOSS SWAP for Wind Dancer, 30 Spirit, no supports. Long boss damage ramp/Culling. Do not run with Wind Dancer, Spirit would exceed.'),
 gl('Blood of the Arena',[],'Granted ascendancy, no gem/button/Spirit. Blood Loss + kill leech pays Blood Price.')]
d['gemLevelGuide']=[
 {'skill':'Eviscerate','priority':'1 — quality then level','action':'Quality 20% first, base gem to max 20','target':'Base 20, quality 20%','requirement':'Base 20: character 90, Strength 86, Dexterity 86','quality':'20% = 4 strikes per Frenzy Charge','why':'Main damage. Supports Heightened Charges tier2, Close Combat II tier5, Heavy Swing tier4, Momentum tier2 TEST, Vampirism tier1.'},
 {'skill':'Engage','priority':'2 — STOP 16','action':'Level to 16 then stop','target':'16 STOP','requirement':'Gem 16: character 66, Strength 64, Dexterity 64','quality':'Low','why':'3 Frenzy Charges one hit with Greentusk.'},
 {'skill':'Whispers of the Damned','priority':'Boss','action':'Practical 15-17, max 20 late','target':'15-17 practical, 20 max','requirement':'Gem 20 Dexterity/Intelligence 86','quality':'Later','why':'Boss damage per press before Engage.'},
 {'skill':'Sandblast','priority':'Full version extra','action':'Level as attributes allow, practical 19, max 20','target':'19 practical, 20 max','requirement':'Check tooltip attributes','quality':'Later','why':'Armour break boss/map.'},
 {'skill':'Infernal Cry','priority':'Full version boss','action':'Practical 19, max 20','target':'19 practical, 20 max','requirement':'Check tooltip attributes','quality':'Later','why':'Rage + extra Fire before Engage.'},
 {'skill':'Slicing Winds','priority':'Full version extra','action':'Practical 19, max 20','target':'19 practical, 20 max','requirement':'Check tooltip attributes','quality':'Later','why':'Movement/damage extra.'},
 {'skill':'Rending Dash','priority':'Panic/movement','action':'Practical 19, max 20','target':'19 practical, 20 max','requirement':'Check tooltip attributes','quality':'Later','why':'Cull, Frenzy on kill, Blood Loss leech.'},
 {'skill':'Herald of Blood','priority':'Aura late','action':'Max 20, Spirit 30 every level, level by attributes','target':'20 max','requirement':'Spirit 30','quality':'Later','why':'Pack explosions physical.'},
 {'skill':'War Banner','priority':'Aura late','action':'Max 20, Spirit 30, press rares/boss full Glory','target':'20 max','requirement':'Gem 20 character 90 Strength/Dexterity 86, Spirit 30','quality':'Later','why':'25% more Attack Damage boss.'},
 {'skill':'Wind Dancer','priority':'Aura map tanky','action':'Max 20, keep lower if Dexterity short','target':'20 max practical by Dexterity','requirement':'Gem 20 Dexterity 157, Spirit 30','quality':'Later','why':'Evasion/knockback survival. Total aura 90/100.'},
 {'skill':'Attrition','priority':'Boss swap','action':'Swap in for Wind Dancer long boss, no supports','target':'20 max practical by attributes','requirement':'Spirit 30','quality':'Later','why':'Boss ramp/Culling, never with Wind Dancer together.'},
 {'skill':'Blood of the Arena','priority':'Granted','action':'No gem to level','target':'Granted','requirement':'Pit Fighter ascendancy','quality':'n/a','why':'Blood Loss leech.'}]
d['gemLevelNote']='GEM MAX LEVEL DETAIL no-Kaom: Eviscerate quality 20% first, base max 20 character 90 Strength/Dexterity 86. Engage STOP 16. Whispers practical 15-17 max 20. Sandblast/Infernal Cry/Slicing Winds/Rending Dash practical 19 max 20. Aura Herald/War/Wind 30 Spirit each total 90/100, Wind Dancer Dexterity 157 at 20 keep lower, Attrition boss swap for Wind Dancer.'
# gem pick order
picks=[('Eviscerate','skill','Quality 20%, base max 20'),('Engage','skill','STOP 16, 3 charges'),('Heightened Charges','support','Tier 2'),('Vampirism','support','Tier 1 leech'),('Heavy Swing','support','Tier 4'),('Close Combat II','support','Tier 5'),('Momentum','support','Tier 2 TEST'),('Herald of Blood','spirit','30 Spirit aura'),('War Banner','spirit','30 Spirit, boss press'),('Wind Dancer','spirit','30 Spirit map tanky, total 90/100'),('Attrition','spirit','Boss swap for Wind Dancer'),('Whispers of the Damned','skill','Boss 15-17'),('Sandblast','skill','Full version'),('Infernal Cry','skill','Full version boss'),('Slicing Winds','skill','Full version'),('Rending Dash','skill','Panic/movement'),('Lesser Jeweller\'s Orb','jeweller','3rd support socket Eviscerate'),('Greater Jeweller\'s Orb','jeweller','4th support socket'),('Perfect Jeweller\'s Orb','jeweller','5th support socket')]
d['gemPickOrder']=[{'order':i+1,'when':'No-Kaom rework level 70','gemType':t,'pick':n,'why':w,'forSkill':'Eviscerate' if t=='support' else n} for i,(n,t,w) in enumerate(picks)]
d['gemPickOrderGaps']=['Momentum teleport interaction test A/B.','Whispers/Sandblast/Infernal/Slicing/Rending exact support links check in-game menu before cutting expensive tiers.']
d['skillBar']={'basis':'suggested','note':'SUGGESTED keybinds, not official, rebind freely. Full buttons, forget 2-button limit. Aura Herald/War/Wind ON once 90/100 Spirit, Attrition boss swap for Wind Dancer.',
 'slots':[{'key':'Q','skill':'Engage','use':'Fill 3 Frenzy Charges Greentusk set','stage':'Every pack/boss'},
 {'key':'RMB','skill':'Eviscerate','use':'Spend charges two physical swords','stage':'Every pack/boss'},
 {'key':'E','skill':'War Banner','use':'Place rares/boss full Glory','stage':'Rare/boss'},
 {'key':'R','skill':'Whispers of the Damned','use':'Before Engage boss','stage':'Boss'},
 {'key':'T','skill':'Sandblast','use':'Boss/map extra','stage':'Full version'},
 {'key':'F','skill':'Infernal Cry','use':'Before Engage boss','stage':'Boss'},
 {'key':'Mouse side','skill':'Rending Dash','use':'Panic/movement/cull','stage':'Emergency'},
 {'key':'Space','skill':'Dodge Roll','use':'Telegraph escape','stage':'Defence'},
 {'key':'—','skill':'Herald of Blood / Wind Dancer / Blood of the Arena','use':'Passive ON, Attrition boss swap Wind Dancer','stage':'Passive'}],
 'rotation':d['rotation']}
d['gameplaySteps']={'note':'NO KAOM full physical Eviscerate. Aura Herald of Blood + War Banner + Wind Dancer 90/100 Spirit map, Attrition boss swap. Vaal Artefacts first, Unwavering Stance, Dastard Armour, Life 2,400-2,700, resistances 75/75/75, Chaos 30%.',
 'play':[
  {'id':'pack','title':'Normal pack — Engage, Eviscerate','tag':'Every pack','skills':['Engage','Eviscerate','Herald of Blood'],'steps':['Engage once Greentusk set, 3 Frenzy Charges at gem 16.','Eviscerate once two physical swords, Herald of Blood explosions finish pack.','Rending Dash/Slicing Winds next pack if safe. Do not Sprint into pack.'],'rule':'PASS one Engage + one Eviscerate normal pack, rare 1-2 cycles, Life 2,400-2,700, resistances capped.'},
  {'id':'rare','title':'Rare — War Banner, Engage, Eviscerate','tag':'Rares','skills':['War Banner','Engage','Eviscerate'],'steps':['Place War Banner at full Glory.','Engage, Eviscerate.','Sandblast/Infernal Cry if rare survives, dodge slam.'],'rule':'Rare 1-2 cycles, no stun interrupt.'},
  {'id':'boss','title':'Boss — Whispers, Engage, Eviscerate','tag':'Bosses','skills':['Whispers of the Damned','War Banner','Engage','Eviscerate'],'steps':['Attrition swap for Wind Dancer if boss safe/long.','Whispers of the Damned, War Banner full Glory, Engage, Eviscerate.','Sandblast/Infernal Cry between cycles, dodge telegraph, count cycles/flask/lowest Life.'],'rule':'FAIL flask empty or Life steady fall: fix Life/resistances/tree before Morior/sword buys.'}]}
d['stepByStepNote']='Jack level 70 no-Kaom rework checklist. Verify ascendancy points, Strength/Dexterity, Life, resistances before buys. Vaal Artefacts first, Dastard Armour, test, Morior endgame.'
d['stepByStepGuide']=[
 {'stage':'Stage 1 · Level 70 rework fix','levels':'70','goal':'Vaal Artefacts, Unwavering Stance, Dastard Armour, Life/resistances test','steps':['Refund Defensive Styles if 6 points, take Traditions Vaal; final trial Abundance.','Allocate Unwavering Stance, Heavy Belt + Stone Charm, Dastard Armour Life/resistances.','Aura Herald/War/Wind 90/100, Engage 16, Eviscerate quality 20%.','Test Life 2,400-2,700, resistances 75/75/75, Chaos 30%, pack/boss/stun.']},
 {'stage':'Stage 2 · Level 73 budget Greatsword','levels':'73','goal':'Second sword +3 Melee, attributes pass','steps':['Greatsword Physical Damage per Second 400/450, +3 Melee, Attack Speed local 15/17, Physical Damage 110%.','Skip +4 Greatsword about 17 Divine now.','Stellar amulet, rings, Veteran Sabatons Life/resistances.']},
 {'stage':'Stage 3 · Morior endgame','levels':'75+','goal':'Morior Invictus after test passes','steps':['Screenshot Morior rolls/sockets/listing age, 4.4-5.9 Divine Dec 28 stale.','Jewel beside Cruel Methods three useful modifiers.','+4/+5 Greatsword later only.']}]
# tree notes preserve nodeIds
ta=d['treeAllocation']
ta['note']='123/123 passive, core 85, Master at Arms. No-Kaom rework: Unwavering Stance, Giant\'s Blood second sword, jewel socket beside Cruel Methods. Ascendancy order Blood Arena -> Manifold -> Traditions Vaal now -> Defensive Abundance final.'
ta['attributeNote']='Vaal Artefacts + Manifold Master attribute reduction required for Giant\'s Blood second sword. Verify Strength/Dexterity tooltip before buys; 149 Dexterity requirement means Vaal not active.'
ta['source']='No-Kaom rework 2026-12-29: Unwavering Stance, Giant Blood second sword, Cruel Methods jewel socket, Vaal before Abundance.'
ta['gaps']=['Tree allocation derived/reused, not author-exact.','Jewel beside Cruel Methods after core, three useful modifiers.']
for t in ta.get('targets',[]):
    if t.get('name')=='[Jewel] Socket': t['why']='Jewel socket beside Cruel Methods: melee/sword damage 8-12%, Attack Speed 2-4%, Critical Damage Bonus 12-18%, Life/resistance, minimum three useful modifiers.'
    if t.get('name')=="Giant's Blood": t['why']='Giant\'s Blood only second two-hand sword equipped and attributes pass with Vaal Artefacts; triples requirements, halves Life from Strength.'
k['meta']['researchedAt']='2026-12-29'
P.write_text(json.dumps(k,indent=1,ensure_ascii=False)+'\n',encoding='utf-8')
print('updated',b['name'],'gear rows',len(gear),'gemLinks',len(d['gemLinks']))
