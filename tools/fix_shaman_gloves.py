#!/usr/bin/env python3
"""Pro-gamer gloves verdict Dec 23: Candlemaker keep-until-beaten, rare ailment gloves endgame. Idempotent."""
import json, pathlib
P=pathlib.Path(__file__).resolve().parent.parent/'data'/'knowledge.json'
d=json.loads(P.read_text())
for b in d['builds']:
 if b['id'] not in ('radiance-shaman','solar-furnace-shaman'): continue
 det=b['detail']
 for g in det['gearBySlot']:
  if g['slot']=='Gloves':
   g.update(priorities='Candlemaker until rare beats it; endgame ailment magnitude + ignite magnitude + ailments faster + life/resistances',
    budgetOption='Candlemaker req12 (keep past 31 if Radiance ignites feel weak); swap rare Goldcast Cuffs req33 / Intricate Gloves req33 life60+ cold/lightning res35%+ only when resistances/life gain beats doubled Flammability',
    endgameOption='Rare Commander Gauntlets req70 48Str/48Dex (ExFluent) or Signet Cuffs req61 42Str/42Int (Mathil): ignite magnitude 20%+, damaging ailments faster 10%+, life80+, resistances/chaos; Legacy of Candlemaker rune optional last (~60 Div Dec snapshot)')
 for st in det['gearProgression']['stages']:
  rows=st['rows']
  if st['stage'].startswith('Stage 3'):
   if not any(r['slot']=='Gloves' for r in rows):
    rows.append({'slot':'Gloves','name':'Candlemaker -> Rare Goldcast Cuffs / Intricate Gloves','req':'12 / 33','minStats':'DO NOT auto-sell Candlemaker at 31: doubled Flammability + 30-50% fire damage still boosts Radiance. Swap at 33 only to life60+, cold/lightning resistances 35%+ total, mana/Int; if ignites feel weak put Candlemaker back. Wear rare to ~55','iconUrl':'https://www.poe2wiki.net/images/2/2f/Candlemaker_inventory_icon.png','iconSource':'PoE2 Wiki file: Candlemaker inventory icon.png'})
  if st['stage'].startswith('Stage 4'):
   for r in rows:
    if r['slot']=='Gloves':
     r.update(name='Rare Signet Cuffs / Embroidered Gloves (budget)',req='61 · 42Str/42Int / 54 · 67Int',minStats='Life80+, resistances35%+, mana/Int; ailment/ignite magnitude if Decay mods roll. Embroidered is budget defence only, NOT best-in-slot')
  if st['stage'].startswith('Stage 5'):
   if not any(r['slot']=='Gloves' for r in rows):
    rows.append({'slot':'Gloves','name':'Rare Commander Gauntlets (ExFluent endgame)','req':'70 · 48Str/48Dex', 'minStats':'Ignite Magnitude 20%+, Damaging Ailments deal damage 10%+ faster, Exposure Effect bonus, life80+, resistances/chaos. Socket Courtesan Mannan Rune of Cruelty / Katla Gloom Decay. Legacy of Candlemaker rune = last luxury, not required','iconUrl':'https://www.poe2wiki.net/images/2/2f/Candlemaker_inventory_icon.png','iconSource':'PoE2 Wiki file: Candlemaker inventory icon.png (representative)'})
 # keyUniques candlemaker line
 det['keyUniques']=[k.replace('boss skill until 53','boss skill; keep until rare ailment gloves beat doubled Flammability, do not auto-sell at 31') for k in det['keyUniques']]
P.write_text(json.dumps(d,indent=1,ensure_ascii=False))
print('gloves fixed')
