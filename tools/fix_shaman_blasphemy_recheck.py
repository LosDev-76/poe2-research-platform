#!/usr/bin/env python3
"""Recheck Blasphemy both Shaman builds Jack 2026-12-23.
ExFluent endgame: Blasphemy+EW Ritualistic Curse+Magnified Area II, Mana Remnants, 124 Spirit.
Radiance missing card/pick chronological; Solar clarify aura vs self-cast supports.
Idempotent."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent;DATA=ROOT/'data/knowledge.json'
k=json.loads(DATA.read_text())
for b in k['builds']:
 if b['id'] not in ('radiance-shaman','solar-furnace-shaman'):continue
 d=b['detail'];solar=b['id'].startswith('solar')
 name='Blasphemy + Elemental Weakness (aura option)' if solar else 'Blasphemy + Elemental Weakness'
 links=[g for g in d['gemLinks'] if not g['skill'].startswith('Blasphemy')]
 card={'skill':name,'supports':['Ritualistic Curse','Magnified Area II'],'iconUrl':'https://www.poe2wiki.net/images/a/af/Blasphemy_inventory_icon.png','iconSource':'PoE2 Wiki file: Blasphemy inventory icon.png','notes':('90+ Spirit with Mana Remnants (60+30). Socket Elemental Weakness INSIDE Blasphemy. Aura copy supports Ritualistic/Magnified endgame; Heightened/Unleash only on SECOND self-cast EW copy for Incinerate fuel.' if solar else '60 Spirit/curse. Socket Elemental Weakness INSIDE Blasphemy. At 60 total swap Mana Remnants out; at 90+ run both. Endgame supports Ritualistic Curse + Magnified Area II (ExFluent).')}
 idx=next((i for i,g in enumerate(links) if g['skill']=='Mana Remnants'),0);links.insert(idx+1,card);d['gemLinks']=links
 # Solar EW rename clarify
 for g in d['gemLinks']:
  if solar and g['skill']=='Elemental Weakness':g['skill']='Elemental Weakness (self-cast copy)';g['notes']='SECOND copy, self-cast boss: Heightened Curse + Unleash, mana spent fills Incinerate fuel. Aura copy sits inside Blasphemy.'
 picks=[p for p in d['gemPickOrder'] if 'Blasphemy' not in p['pick']]
 pick={'order':0,'when':'90+ Spirit · optional aura' if solar else 'Act 3 · 60 Spirit, both at 90+','gemType':'spirit','pick':'Blasphemy + Elemental Weakness (90+ Spirit)' if solar else 'Blasphemy + Elemental Weakness','why':card['notes'],'forSkill':'Blasphemy'}
 if solar:picks.append(pick)
 else:
  pos=next((i for i,p in enumerate(picks) if p['when'].startswith('Area 33')),len(picks));picks.insert(pos,pick)
 for i,p in enumerate(picks,1):p['order']=i
 d['gemPickOrder']=picks
 line=('Optional aura at 90+ Spirit: Blasphemy (60) + Elemental Weakness socketed inside + Mana Remnants (30). Second Elemental Weakness copy self-cast for Incinerate fuel.' if solar else 'Spirit upgrade: Blasphemy + Elemental Weakness socketed inside (60 Spirit/curse). At 60 total swap Mana Remnants out; at 90+ run both.')
 if line not in d['leveling']:d['leveling'].append(line)
 if 'Blasphemy' not in b['skills']:b['skills'].append('Blasphemy')
 print('fixed',b['id'])
DATA.write_text(json.dumps(k,indent=1,ensure_ascii=False)+'\n')
