#!/usr/bin/env python3
"""Add level-66 endgame gear guide to Solar Furnace (idempotent)."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
P=ROOT/'data/knowledge.json'
k=json.loads(P.read_text())
rows=[
 dict(order=1,slot='Ring 2 (buy first)',name='Rare Prismatic Ring (or Amethyst Ring if chaos wins)',req='35 (Amethyst 20)',status='BUY NOW — chaos 0%, cold 59%, lightning 74%',
 minStats='Light Radius 12-15%, life 50+, chaos res 20%+, cold res 20%+ and/or lightning res 10%+; Prismatic implicit +7-10% all elemental, Amethyst implicit +7-13% chaos',
 why='One slot fixes maps resistance + chaos + Radiance area/ignite magnitude. Fire damage 20%+ is bonus only (1.0.1 ring fire mods buffed).',
 downside='Perfect Light+life+chaos+cold/lightning is luxury-priced; do not chase fire damage/chaos both at Divine prices.',
 price='Chaos–low Divine tier. SKIP 34 Divine listing seen; screenshot price before paying.'),
 dict(order=2,slot='Weapon (test)',name='Ashcaller (Searing Wand)',req='45',status='BUY/TEST — POSA direction',
 minStats='Gain 50% of Damage as Extra Fire Damage; ancestral-boost rolls as high as cheap copy allows; Desert Rune sockets if present',
 why='POSA/KallTorak wand transition: extra fire scales Radiance; frees off-hand for block shield vs staff.',
 downside='Loses The Searing Touch 100% Ignite/Flammability + spread. Keep staff in stash; swap back if packs stop dying alone. No +Fire levels on wand.',
 price='Cheap tier in guides (~1 Exalted snapshot, volatile). SKIP Divine-priced copies.'),
 dict(order=3,slot='Off-hand',name='Rare shield/buckler now → Svalinn later (POSA)',req='Rare: ≤66 · Svalinn copy-dependent 60 foil / 78 regular, 64 Str',status='BUY RARE NOW; Svalinn LATER — Jack Str 56 < 64',
 minStats='Rare: block 25%+, life 60+, cold/lightning/chaos res 25%+ total, armour/ES. Svalinn: lucky block, Cast on Block Contagion, low damage-from-blocked-hits roll',
 why='Block defence + resistance/chaos while Ashcaller tested; Svalinn is POSA endgame auto-Contagion.',
 downside='Svalinn regular copies can require level 78 (Cast on Block level) — read listing req before paying. Chernobog\u2019s Pillar req61/86 Str and Sunsplinter req59/83 Dex also fail Jack\u2019s current attributes.',
 price='Rare Chaos tier. Svalinn: screenshot req+price; SKIP if req >66 or luxury Divine before resistance cap.'),
 dict(order=4,slot='Helmet',name='Radiant Grief (Lace Hood) — replacement',req='16 · 25 Dex',status='OWNED corrupted 4-socket — KEEP; buy replacement later',
 minStats='Uncorrupted, Radiance cap 18-19 (20 endgame via Perfect Flux), life 40+, fire res 30%+, Light Radius fixed 30%; then Perfect Jeweller\u2019s Orb to 5 supports + Fire Mastery',
 why='Radiance level is biggest damage stat; 5th socket Fire Mastery.',
 downside='Current corrupted helmet cannot use Jeweller\u2019s Orb. Do not pay for “high Light Radius roll” — fixed. Cap 20/Perfect Flux is late (level 78-84 guides).',
 price='Cap 18-19 cheap–Chaos/low tier snapshot. SKIP Divine 5-socket luxury at 66.'),
 dict(order=5,slot='Body armour',name='Cloak of Flame (Silk Robe)',req='22 · 37 Int (Jack copy req30)',status='OWNED — sockets FILLED, equip as-is',
 minStats='Owned copy: fire res 50%, reduced Ignite Duration 48%, cold 18%, lightning 18%, Bonded life40/mana40, 2 filled sockets',
 why='50% physical taken as fire pairs with fire cap/max-fire; filled runes already give cold/lightning/life/mana.',
 downside='No base life/cold/lightning. NEVER overwrite filled sockets with Greater Body Rune/Idol of Maxarius — old rune destroyed. Magnum setup needs a different/empty-socket Cloak later.',
 price='Owned 5 Chaos candidate. Replacement only for empty sockets + same rolls, screenshot first.'),
 dict(order=6,slot='Gloves',name='Candlemaker now → rare Signet Cuffs / Commander Gauntlets',req='Candlemaker 12 · Signet 61/42Str/42Int · Commander 70/48Str/48Dex',status='OWNED Candlemaker — keep until rare wins',
 minStats='Rare: Ignite Magnitude 20%+, damaging ailments 10%+ faster, life 80+, cold/lightning/chaos res; Commander ExFluent example 26% ignite, 15% faster',
 why='Candlemaker doubled Flammability + 30-50% fire damage boosts Radiance itself; rare ailment gloves win late with life/resistance.',
 downside='Candlemaker -(10-20)% cold res, no life — part of cold 59% problem. Commander req70 not yet; Legacy of Candlemaker rune is last luxury.',
 price='Rare Chaos–low Divine. SKIP Legacy rune (~60 Divine snapshot) and perfect ailment gloves now.'),
 dict(order=7,slot='Boots',name='Entropy Dash — Embroidered Boots (owned)',req='65 · 52 Dex',status='OWNED — endgame boots, do not replace',
 minStats='Owned: movement 35%, life 87, cold res 44%, lightning res 44%, evasion 355',
 why='Movement is clear speed + defence for walking Radiance; life + dual resistance already endgame.',
 downside='No chaos/Light Radius — fix chaos on ring/shield/gloves instead. Dex52 required (Jack 57 OK).',
 price='Owned 1 Divine. SKIP 10-35 Divine movement-35% listings seen.'),
 dict(order=8,slot='Belt',name="Solerai's Radiance (Plate Belt)",req='45',status='OWNED — keep 2-charm copy',
 minStats='2 charm slots mandatory, Light Radius 10-20%, fire res 30-50%, ignites on Blinded 80-100% faster, Blazing Glare',
 why='Blind + faster ignites + Light Radius; 2 slots enable Magnum Opus 4-slot setup later.',
 downside='No life/cold/lightning — swapping it in dropped cold/lightning; fix elsewhere, do not remove belt.',
 price='Owned. Perfect 20% Light/Blazing19 copies 10-14 Divine seen = SKIP tier for any rebuy; low roll only.'),
 dict(order=9,slot='Amulet',name='Fireflower (Solar Amulet) + Magnum Opus anoint later',req='52',status='OWNED Fireflower — boss/sparse only until Magnum',
 minStats='Owned +4 Fire Skills, take 120 fire/ignite. Endgame anoint Magnum Opus: Potent Liquid Ferocity → Liquid Despair → Concentrated Liquid Isolation',
 why='+Fire levels = Radiance damage; Magnum Opus +100% Charm Effect per empty slot makes Ruby Guard permanent-ish.',
 downside='120 fire per ignite = ~30 taken/enemy at 75% fire; pack20 ≈600 burst. Beacon dense zones meanwhile. Magnum replaces Chakra of Sight (one anoint). Needs 4 charm slots: Solerai 2 + Ancient Vows 1 + Idol of Maxarius 1, 3 empty.',
 price='Magnum materials ~9-10.5 Divine Dec snapshot = endgame, not now. SKIP 7 Divine Fireflower+Chakra luxury rebuy.'),
 dict(order=10,slot='Ring 1',name='Cracklecreep (Ruby Ring)',req='8',status='OWNED — keep',
 minStats='Fire res implicit, ignite spread; no life, no Light Radius',
 why='Spread clears beyond Radiance radius; POSA/ExFluent keep it.',
 downside='No life/Light/chaos — Ring 2 must carry those. Blackflame variant is a different chaos-ignite build, not a drop-in.',
 price='Owned. Do not buy “Light Radius Cracklecreep” — it cannot roll it.'),
 dict(order=11,slot='Charm',name='Ruby Charm — Guard enchant',req='5 (Jack copy 48)',status='OWNED Guard 327 — keep, upgrade late',
 minStats='Owned: Guard 327, 54% charges gained, +25% fire res, 23 Chaos. Endgame Guard 480+, charges gained/reduced charges per use',
 why='Fireflower self-hit triggers Guard + Blazing Glare.',
 downside='20/40 charges, 4s = only 2 triggers; charges drain fast in packs — normal until Magnum Opus + empty slots.',
 price='Owned. SKIP 4 Divine charm; Guard 395 vs 400 negligible.'),
 dict(order=12,slot='Weapon luxury',name="Runeseeker's Call + Sunsplinter (ExFluent alternative)",req='65 · 114 Int / Sunsplinter 59 · 83 Dex',status='LATER — Jack Int 116 OK, Dex 57 < 83',
 minStats='Perfect Desert Runes x5: extra fire + Bonded Ignite Magnitude (ExFluent 180% extra / 300% ignite total)',
 why='Highest Shaman ceiling via Wisdom of the Maji Bonded runes.',
 downside='Luxury price + Sunsplinter Dex83 gate; POSA Ashcaller+Svalinn is Jack\u2019s chosen target first.',
 price='Luxury Divine tier. SKIP until resistance/chaos capped and POSA setup working.'),
 dict(order=13,slot='Flasks / Jewels',name='Transcendent Life/Mana Flask + Sapphire Jewel',req='Flask ≤66 · Jewel socket',status='Fill gaps cheap',
 minStats='Life flask instant/recovery, mana flask sustain; Sapphire Jewel ignite magnitude + ailments faster + life/resistance/chaos',
 why='Sustain + cheap ignite scaling; jewel can carry chaos/resistance gap.',
 downside='Time-Lost/Pale Sovereign jewels are endgame luxury; do not buy before ring/shield fixes.',
 price='Chaos tier. SKIP Divine jewels now.'),
]
guide={
 'title':'Endgame gear — Jack level 66 maps (POSA target)',
 'note':'Checked 2026-12-24 vs poe2db.tw/Mobalytics database, ExFluent Mobalytics Dec 21, KallTorak Dec 22, poe.ninja POSA_HoboMaxxing lvl91. Minimums are derived shopping floors; prices volatile — screenshot before paying.',
 'current':'Jack lvl66: life 1267, ES 243, mana 552, Spirit 74, Str56/Dex57/Int116, fire 75% (174), cold 59%, lightning 74%, chaos 0%. Maps penalty -60: need 135 total/element. Fix cold +16, lightning +1, chaos 30-40% first (75% red maps/pinnacle).',
 'targets':['Resistance 75/75/75 in maps (135 total each), chaos 30-40% now → 75% late','Life 1400+ (POSA 1552), movement 35% owned, Light Radius 90%+ → 100%+','Block 50%+ with shield setup (POSA 55%), armour + physical-taken-as-fire','Radiance cap 18-19 → 20 + Fire Mastery; Fireflower permanent only with Magnum Opus Guard'],
 'rows':rows,
 'buyOrder':['1 Ring 2 Prismatic/Amethyst (cold+lightning+chaos+Light)','2 Ashcaller cheap test + rare block shield (resistance/chaos)','3 Greater/Perfect Glacial Rune only in EMPTY armour socket if cold still <75 (never Cloak filled sockets)','4 Uncorrupted Radiant Grief cap18-19 → Perfect Jeweller 5 sockets','5 Rare ailment gloves Signet61 now / Commander70 later','6 Magnum Opus materials + empty-socket Cloak/Idol setup','7 Svalinn (check copy req/Str64) / Runeseeker luxury last'],
 'skip':['Solerai perfect 10-14 Divine, boots movement35% 10-35 Divine, Prismatic 34 Divine, Ruby Charm 4 Divine','Svalinn/Chernobog/Sunsplinter copies whose req/Str/Dex Jack cannot equip','Overwriting Cloak filled runes; Divine 5-socket helmet; Legacy of Candlemaker rune now','Crit/spell-damage/leech gear — Radiance is fire DoT, cannot crit, leech does not work'],
}
for b in k['builds']:
 if b['id']=='solar-furnace-shaman':
  b['detail']['endgameGearGuide']=guide
  # update stale level line
  b['detail']['leveling']=[x.replace('You are here (56).','Done.').replace('Levels 57-65:','Levels 57-65:') for x in b['detail']['leveling']]
  if not any('level 66' in x for x in b['detail']['leveling']):
   b['detail']['leveling'].insert(5,'Level 66 maps (Jack now): cold 59/lightning 74/chaos 0 — ring fix first, Ashcaller+shield test, POSA target. See Gear tab endgame guide.')
P.write_text(json.dumps(k,indent=1,ensure_ascii=False)+'\n')
print('endgame gear rows',len(rows))
