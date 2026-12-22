#!/usr/bin/env python3
"""Fix Shaman gear requirement levels vs item data (Dec 22 recheck). Idempotent."""
import json, pathlib
P=pathlib.Path(__file__).resolve().parent.parent/'data'/'knowledge.json'
d=json.loads(P.read_text())
for b in d['builds']:
 if b['id'] not in ('radiance-shaman','solar-furnace-shaman'): continue
 for st in b['detail']['gearProgression']['stages']:
  for r in st['rows']:
   n=r['name']
   if 'Hunting Shoes' in n and 'Stage 1' in st['stage']:
    r.update(name='Rare Frayed Shoes / Threaded Shoes',req='5 / 16')
   elif 'Hunting Shoes' in n and 'Stage 2' in st['stage']:
    r.update(name='Rare Threaded Shoes',req='16 · 14 Dex/Int',minStats='Movement 20-25%, life 40+, cold/lightning resistances 25%+ total; wear to ~35 (Hunting Shoes req 33 later)')
   elif 'Hunting Shoes' in n:
    r['req']='33 · 26 Dex/Int'
   if 'Chiming Staff' in n:
    r.update(name='Rare Withered Wand / Voltaic Staff (starting)',req='1 / 1',minStats='Spell/fire damage, Intelligence; any upgrade drop (Chiming Staff req 25, not early)')
   if 'Lapis Amulet' in n: r['req']='8'
   if 'Candlemaker'==n:
    r.update(req='12 · 17 Int (swap 16)',minStats='Grants Candlemaker Incinerate, Flammability Magnitude doubled, -(10-20)% cold resistance -- cover cold elsewhere; boss skill to 31/53')
   if n.startswith('Cracklecreep'): r['req']='8'
   if 'Gladiator Armour' in n and 'Stage 2' in st['stage']:
    r.update(name='Rare Marabout Garb',req='16 · 17 Dex/Int',minStats='Life 60+, cold/lightning resistances 30%+ total; wear to ~40 (Gladiator Armour req 58, not early)')
   elif 'Gladiator Armour' in n:
    r['req']='58'
   if 'Searing Touch' in n:
    r.update(req='16 · 31 Int',minStats='Grants Solar Orb (level scales with item), 100% Ignite/Flammability Magnitude, ignites spread; equip at 16 if owned, wear to maps')
   if 'Beacon of Azis' in n:
    r.update(name='Beacon of Azis (30) / Igniferis (65)',req='30 / 65',minStats='Beacon: 30% Light Radius +30 Spirit at 30; Igniferis 25% Light Radius at 65; wear until Fireflower ready')
   if 'Ornate Belt' in n: r['req']='31 / 25'
   if 'Embroidered Gloves' in n: r['req']='54'
   if 'Aegis Buckler' in n: r['req']='61 · 86 Dex'
   if 'Bladed Shoes' in n and 'Stage 5' in st['stage']: r['req']='61 · 45 Dex/Int'
   if n=='Fireflower': r['req']='52'
   if "Solerai's Radiance" in n: r['req']='45'
 # gearBySlot boots/body names
 for g in b['detail']['gearBySlot']:
  if g['slot']=='Boots': g['budgetOption']='Movement-speed rare (Threaded Shoes req16, Hunting Shoes req33)'
  if g['slot']=='Body armour': g['budgetOption']='Life/resistance rare (Marabout Garb req16; Gladiator Armour req58 late)'
P.write_text(json.dumps(d,indent=1,ensure_ascii=False))
print('fixed')
