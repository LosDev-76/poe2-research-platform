#!/usr/bin/env python3
"""Complete Eviscerate gem links 2026-12-28. Why incomplete: simple 2-button
version deliberately emptied buff supports and excluded War Banner/Infernal Cry.
Now list every skill; main loop stays Engage+Eviscerate, War/Infernal optional boss.
Verified poe2db: Herald supports Magnified II t3/Brutality II t2/Heft t5;
War Prolonged II t3/Magnified II t3. Spirit 30+30+30=90/100, supports no Spirit.
Brutality II is on Herald only (physical explosion), NOT Eviscerate, Sisters safe.
Then research_engine.py export. Local only."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent; P=ROOT/'data/knowledge.json'
k=json.loads(P.read_text()); b=[x for x in k['builds'] if x['id']=='eviscerate-master-at-arms'][0]; d=b['detail']
old={g['skill']:g for g in d['gemLinks']}
def link(skill,supports,notes,icon=None):
 g={'skill':skill,'supports':supports,'notes':notes}
 if skill in old:
  for f in ('iconUrl','iconSource'):
   if f in old[skill]: g[f]=old[skill][f]
 if icon: g['iconUrl'],g['iconSource']=icon
 return g
W='https://www.poe2wiki.net/images/'
d['gemLinks']=[
 old['Eviscerate'], old['Engage'],
 link('Herald of Blood',['Magnified Area II','Brutality II','Heft'],
  'PASSIVE Spirit, always ON, not a button. 30 Spirit, all weapon sets. Supports verified poe2db: Magnified Area II tier 3 (item level 33, bigger explosion), Brutality II tier 2 (item level 16, explosion physical only — socketed on Herald ONLY, never Eviscerate, so Sisters elemental extra stays), Heft tier 5 (item level 55). No extra Spirit cost. Lesser Jeweller 3rd socket.'),
 link('War Banner',['Prolonged Duration II','Magnified Area II'],
  'OPTIONAL BOSS button, passive Spirit reserve 30, all weapon sets. Turn ON once; press only at full Glory to place banner at boss feet (25% more Attack damage, 25% increased Attack Speed). Supports verified poe2db tier 3 item level 33 both: Prolonged Duration II longer banner, Magnified Area II bigger aura. Same Magnified Area II copy on Herald and War Banner is allowed (ordinary support, different skills). No extra Spirit cost. Skip pressing on packs — main loop stays 2 buttons.',
  (W+'9/91/War_Banner_inventory_icon.png','PoE2 Wiki file: War Banner inventory icon.png')),
 link('Attrition',[],
  'PASSIVE Spirit, always ON, not a button. 30 Spirit, all weapon sets. NO supports — leave sockets empty; Vitality/Clarity supports would reserve extra Spirit and only 10 remains. Boss value: damage vs Rare/Unique rises every 2 seconds in Presence, Culling Strike after about 35 seconds.'),
 link('Infernal Cry',['Raging Cry','Echoing Cry','Tireless'],
  'OPTIONAL BOSS layer only, NOT part of simple 2-button loop, no Spirit reserve. Weapon Set III (Pinpoint) if Manifold taken, else Weapon Set I. Press before Engage+Eviscerate on bosses for Rage + damage as extra Fire; recast when empowered attacks end. Supports from full guides (Definitiv/WGE): Raging Cry, Echoing Cry, Tireless. Do not socket Brutality on Eviscerate with this — it would nullify Infernal Cry fire and Sisters elemental.',
  (W+'5/56/Infernal_Cry_inventory_icon.png','PoE2 Wiki file: Infernal Cry inventory icon.png')),
 link('Blood of the Arena',[],
  'GRANTED by ascendancy Formative Years -> Pit Fighter. Not a gem: no socket, no supports, no Spirit, no button. Physical hits cause Blood Loss, kills leech Life — pays Blood Price Life costs. Listed so the skill list is complete; do not try to cut or socket it.'),
]
b['skills']=['Eviscerate — Weapon Set I','Engage — Weapon Set II (two Greentusk)','Herald of Blood — passive Spirit 30','War Banner — passive Spirit 30, optional boss press','Attrition — passive Spirit 30, no supports','Infernal Cry — optional boss only, Weapon Set III','Blood of the Arena — granted ascendancy, no gem']
b['supports']=('Spirit plan 100 total: Herald of Blood 30 + War Banner 30 + Attrition 30 = 90 reserved, 10 left; supports add no Spirit. '
 'Eviscerate: Heightened Charges, Momentum (test), Vampirism, Heavy Swing, Close Combat II. Engage: Rapid Attacks II, Charge Profusion II, Ancestral Call II. '
 'Herald of Blood: Magnified Area II, Brutality II, Heft. War Banner: Prolonged Duration II, Magnified Area II. Attrition: no supports. '
 'Infernal Cry optional boss: Raging Cry, Echoing Cry, Tireless. Blood of the Arena granted, no gem.')
d['defenses']=[x for x in d['defenses'] if 'Herald of Blood passive' not in x]+[
 'Spirit 100: Herald of Blood 30 + War Banner 30 + Attrition 30 = 90, 10 left; buff supports reserve no extra Spirit']
d['rotation']=[
 'Normal pack: Engage once, Eviscerate once. Repeat. That is the whole rotation.',
 'Rare enemy: Engage, Eviscerate, repeat; dodge roll the slam between cycles.',
 'Boss simple: Engage, Eviscerate, dodge telegraph, repeat; count cycles.',
 'Boss optional layer: place War Banner at full Glory, Infernal Cry, then Engage -> Eviscerate. Only if Jack wants extra buttons on bosses.',
 'Passive always ON: Herald of Blood, War Banner reserve, Attrition (90/100 Spirit). Blood of the Arena granted by ascendancy.']
# skill bar
sb=d['skillBar']; sb['note']=('SUGGESTED keybinds, not official, rebind freely. Main loop exactly TWO buttons Engage+Eviscerate. War Banner/Infernal Cry optional boss keys only; '
 'Herald of Blood/Attrition passive toggles ON once, Blood of the Arena granted no button.')
sb['slots']=[s for s in sb['slots'] if 'Herald' not in s['skill']]+[
 {'key':'E','skill':'War Banner (optional boss)','use':'Place at boss feet only at full Glory. Never on packs.','stage':'Boss optional'},
 {'key':'Q2 / mouse side','skill':'Infernal Cry (optional boss)','use':'Before Engage on bosses only. Skip entirely for simple version.','stage':'Boss optional'},
 {'key':'—','skill':'Herald of Blood / Attrition / Blood of the Arena','use':'Herald+Attrition passive Spirit ON once (War Banner reserve also ON). Blood of the Arena granted ascendancy, no gem/button. Spirit 90/100.','stage':'Passive only'}]
sb['rotation']=d['rotation']
# gem level guide complete
gl={g['skill']:g for g in d['gemLevelGuide']}
for name,why in [('War Banner','30 Spirit reserve; level as attributes allow, banner aura scales. Optional boss press only.'),
 ('Infernal Cry','Optional boss only; level late, Weapon Set III. Skip for simple loop.'),
 ('Blood of the Arena','Granted ascendancy skill, no gem to level.')]:
 gl[name]={'skill':name,'priority':'Optional' if name!='Blood of the Arena' else 'Granted','action':'Level late if used' if name!='Blood of the Arena' else 'Nothing to cut or level','target':'As requirements allow' if name!='Blood of the Arena' else 'Ascendancy level','requirement':'Check tooltip; never let requirements turn Spirit buffs off','quality':'Low','why':why}
gl['Herald of Blood']['why']='Passive 30 Spirit + Magnified Area II/Brutality II/Heft. Never let requirements turn it off.'
gl['Attrition'].update(priority='Passive',action='Keep ON, no supports',why='Passive 30 Spirit, no supports. Spirit total 90/100 with Herald+War Banner.')
d['gemLevelGuide']=[gl[s] for s in ['Engage','Eviscerate','Herald of Blood','War Banner','Attrition','Infernal Cry','Blood of the Arena']]
# pick order: replace spirit rows + append buff supports
po=[e for e in d['gemPickOrder'] if e['pick'] not in ('Herald of Blood','Attrition') and e.get('when')!='Spirit 100 complete setup']
base=max(e['order'] for e in po)
extra=[
 ('spirit','Herald of Blood','ON always, 30 Spirit. Supports Magnified Area II + Brutality II + Heft.'),
 ('support','Magnified Area II','For Herald of Blood, tier 3 item level 33. Second copy later for War Banner allowed.'),
 ('support','Brutality II','For Herald of Blood ONLY, tier 2 item level 16. Never on Eviscerate (Sisters).'),
 ('support','Heft','For Herald of Blood, tier 5 item level 55, last Herald support.'),
 ('spirit','War Banner','ON reserve 30 Spirit, optional boss press at full Glory.'),
 ('support','Prolonged Duration II','For War Banner, tier 3 item level 33.'),
 ('support','Magnified Area II (2nd copy)','For War Banner, tier 3. Ordinary support reuse across skills allowed.'),
 ('spirit','Attrition','ON always, 30 Spirit, NO supports. Total Spirit 90/100, 10 left.'),
 ('skill','Infernal Cry (optional boss)','Weapon Set III, supports Raging Cry + Echoing Cry + Tireless. Skip for simple loop.'),
]
for i,(t,pick,why) in enumerate(extra,1):
 e={'order':base+i,'when':'Spirit 100 complete setup','gemType':t,'pick':pick,'why':why}
 if t=='support': e['forSkill']='Herald of Blood' if 'Herald' in why else 'War Banner'
 po.append(e)
for i,e in enumerate(po,1): e['order']=i
d['gemPickOrder']=po
# gaps dedupe + replace skipped line
seen=[]; 
for g in d['gaps']:
 if g.startswith('Skipped on purpose'): g='War Banner + Infernal Cry are OPTIONAL boss layer only, listed complete; simple main loop remains Engage+Eviscerate. Sandblast/Charged Slash/Bloodied Blade still skipped.'
 if g not in seen: seen.append(g)
d['gaps']=seen+['Gem links completed 2026-12-28: previously buff supports were emptied and War Banner/Infernal Cry excluded by simple-version design, which read as incomplete. Now every skill listed with supports, Spirit 90/100, weapon sets; Blood of the Arena granted no gem.']
P.write_text(json.dumps(k,ensure_ascii=False,indent=1)+'\n')
print('gemlinks complete',[(g['skill'],g['supports']) for g in d['gemLinks']])
