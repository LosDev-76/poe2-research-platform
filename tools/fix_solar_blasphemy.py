#!/usr/bin/env python3
"""Solar Furnace: add Blasphemy aura option (Jack lvl39, 100 Spirit, 2026-12-23).
Researched: Blasphemy tier8, 60 Spirit/curse, socketed curse aura, less magnitude.
Solar conflict: EW in Blasphemy cannot self-cast for Incinerate fuel; need second EW copy self-cast, curse limit 1 so aura curse remains, cast only spends mana/fuel.
Idempotent."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
DATA=ROOT/'data/knowledge.json'
k=json.loads(DATA.read_text())
for b in k['builds']:
 if b['id']!='solar-furnace-shaman': continue
 d=b['detail']
 links=[g for g in d['gemLinks'] if g['skill']!='Blasphemy + Elemental Weakness (aura option)']
 card={'skill':'Blasphemy + Elemental Weakness (aura option)','supports':[],'notes':'OPTIONAL at 90+ Spirit: Blasphemy 60 + Mana Remnants 30. Socket Elemental Weakness INSIDE Blasphemy, turn ON. Aura curse weaker (less magnitude) but automatic clear. IMPORTANT: that copy cannot self-cast for Incinerate fuel — cut a SECOND Elemental Weakness copy for boss pre-fuel casts.'}
 idx=next((i for i,g in enumerate(links) if g['skill']=='Mana Remnants'),0)
 links.insert(idx+1,card);d['gemLinks']=links
 picks=[p for p in d['gemPickOrder'] if p['pick'] not in ('Blasphemy + Elemental Weakness (90+ Spirit)','Keep Mana Remnants (curse self-cast)')]
 picks.append({'order':0,'when':'90+ Spirit · optional aura','gemType':'spirit','pick':'Blasphemy + Elemental Weakness (90+ Spirit)','why':'60+30 Mana Remnants. Socket EW inside Blasphemy. Cut second EW copy self-cast boss fuel.','forSkill':'Blasphemy'})
 for i,p in enumerate(picks,1):p['order']=i
 d['gemPickOrder']=picks
 line='Optional aura at 90+ Spirit: Blasphemy (60) + Elemental Weakness socketed inside + Mana Remnants (30). Second Elemental Weakness copy self-cast for Incinerate fuel.'
 if line not in d['leveling']:d['leveling'].append(line)
 for s in ('Blasphemy',):
  if s not in b['skills']:b['skills'].append(s)
 print('fixed',b['id'])
DATA.write_text(json.dumps(k,indent=1,ensure_ascii=False)+'\n')
