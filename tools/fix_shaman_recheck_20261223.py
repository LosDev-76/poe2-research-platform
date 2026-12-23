#!/usr/bin/env python3
"""Recheck Radiance/Solar Shaman vs poe2db + ExFluent Mobalytics (Dec 21)
+ poe.ninja POSA_HoboMaxxing lvl91 (fetched Dec 23). Jack lvl56 detail rule.
Fixes: Searing Touch req16 not 30; Radiant Grief Light Radius FIXED 30% (no roll);
Beacon Spirit total 40-45; Solar progression Flameblast copy-paste; Fireflower
100 base (120 with 20% catalyst quality) + Guard charges + Magnum Opus recipe/
slots vs Chakra conflict; Venom Veil + Kaom/Rakiata respecable, conditional;
wand+shield transition (Ashcaller/Svalinn Cast on Block Contagion, Runeseeker/
Sunsplinter); Solerai low-roll/interim belt; Cloak/Velour rows; Sacred Flow note;
GPU-light note. Idempotent."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent; DATA=ROOT/'data/knowledge.json'
k=json.loads(DATA.read_text())
POSA='https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/Forzelotte-5144/POSA_HoboMaxxing'
def add(lst,line):
    if line not in lst: lst.append(line)
def repl(lst,old,new):
    for i,x in enumerate(lst):
        if old in x: lst[i]=x.replace(old,new)
for b in k['builds']:
    if b['id'] not in ('radiance-shaman','solar-furnace-shaman'): continue
    d=b['detail']; solar=b['id'].startswith('solar')
    # --- clear req/stat errors (poe2db) ---
    repl(d['keyUniques'],'The Searing Touch — Pyrophyte Staff, req 30 / 31 Int',
         'The Searing Touch — Pyrophyte Staff, req 16 / 31 Int (poe2db; Solar Orb level scales with item, req 30 was a high-roll Solar Orb level, not equip req)')
    repl(d['keyUniques'],'Fireflower — amulet, +1-4 Fire Skill levels, ignites YOU on ignite (endgame only, see defenses)',
         'Fireflower — Solar Amulet req 52, +1-4 Fire Skill levels, +10-15 Spirit, take 100 fire damage per enemy ignited (120 at 20% catalyst quality — Jack\'s copy); endgame only, see defenses')
    add(d['keyUniques'],'Cloak of Flame — Silk Robe req 22 / 37 Int, 50% physical taken as fire, fire res 30-50%, reduced Ignite Duration 30-50%, NO life/cold/lightning (poe2db)')
    add(d['keyUniques'],'Ashcaller wand + Svalinn tower shield req 60 / 64 Str (Cast on Block) — POSA endgame wand+shield; or Runeseeker\'s Call req 65 / 114 Int + Sunsplinter (ExFluent)')
    # gearBySlot fixes
    for g in d['gearBySlot']:
        if g['slot']=='Helmet':
            g['priorities']='Radiant Grief req16/25Dex, Radiance cap 18-19, life 30-50, fire res 25-35%, Light Radius FIXED 30% (not a roll — do not pay for "high Light Radius")'
        if g['slot']=='Weapon':
            g['budgetOption']='The Searing Touch req16/31Int if price sane (100% Ignite + 100% Flammability Magnitude, ignite spread); else rare fire staff/wand'
            g['endgameOption']='Wand+shield transition: Ashcaller + Svalinn req60/64Str Cast on Block (POSA) OR Runeseeker\'s Call req65/114Int + Sunsplinter (ExFluent). Keep staff until Radiance kills packs alone — losing Searing Touch spread/flammability early hurts clear'
        if g['slot']=='Off-hand':
            g['endgameOption']='Svalinn req60/64Str (Cast on Block Contagion, block) / Sunsplinter Array buckler (ExFluent) / rare life+res+block. Downside: Str req, no staff spread'
        if g['slot']=='Body armour':
            g['endgameOption']='Cloak of Flame req22/37Int: fire res 40%+, reduced Ignite Duration 40%+, 2 sockets; downside NO life/cold/lightning — only if cold/lightning stay 75% after swap. Corrupted OK if sockets/rolls good; never overwrite filled rune sockets (old rune destroyed)'
        if g['slot']=='Amulet':
            g['budgetOption']='Beacon of Azis req30: 30% Light Radius, +40-45 Spirit total (10-15 implicit +30), +60-100 mana, NO life/resistances; Igniferis req65 25% Light Radius'
            g['endgameOption']='Fireflower req52 +4 Fire Skills. Anoint choice: Chakra of Sight (+30% Light Radius, Liquid Despair+Despair+Disgust) EARLY vs Magnum Opus (Guard setup) ENDGAME — one anoint per amulet, Magnum replaces Chakra'
        if g['slot']=='Belt':
            g['priorities']="Solerai's Radiance req45, MUST 2-3 charm slots, Light Radius 10-20%, fire res 30-50%, armour 140-180, NO life/cold/lightning"
            g['budgetOption']='Interim rare Plate Belt req25 ilvl30+ 2 charm slots life70+ cold/lightning res25%+ each. Solerai\'s: accept LOW roll (Light Radius 10-14%, fire res 30-39%) — perfect 18-20%/Blazing Glare 19 copies were 6-20 Divine Dec 23, skip'
        if g['slot']=='Rings x2':
            g['budgetOption']='Cracklecreep req8 (fire res 20-30%, ignite spread, NO life, NO Light Radius) + rare Prismatic Ring req35 Light Radius 12-15% life50+ cold/lightning res'
        if g['slot']=='Boots':
            g['budgetOption']='Threaded Shoes req16 movement20%+ life40+; Hunting Shoes req33 movement20%+ (25% tier needs ilvl46+) life60+'
            g['endgameOption']='Velour Shoes req54 40Dex/40Int movement25%+ life60+ cold/lightning res30%+ (check Dex40) or Duskblight req61 Light Radius 20-30%'
    # gear progression rows
    gp=d['gearProgression']
    gp['note']='Rechecked Dec 23 2026 vs poe2db.tw item data, ExFluent Mobalytics Dec 21, poe.ninja POSA_HoboMaxxing lvl91. Minimum numbers are derived shopping floors (wear 10-20 levels), not guide rolls. Prices volatile — screenshot before buying. Recheck resistances 75/75/75 + Dex/Int req after every swap.'
    for st in gp['stages']:
        st['note']=st['note'].replace('Solar Orb staff at 30','Searing Touch equip at 16 if owned')
        st['note']=st['note'].replace('Solerai\'s blind belt + Flameblast boss swap. Don\'t buy Fireflower yet unless max fire res/armour/recovery ready.',
            'Solerai\'s blind belt (accept low roll, 2 slots first) + boss swap. Fireflower at 52 only with Guard/Magnum plan — see defenses; Beacon for dense packs meanwhile.')
        for r in st['rows']:
            if r['name'].startswith('Radiant Grief'):
                r['minStats']='Radiance cap 18-19 preferred (16 minimum), life 30-50, fire res 25-35%, Light Radius FIXED 30% (not a roll); corrupted locks Jeweller\'s Orb — 4 support sockets is fine, do not chase Divine 5-socket early; wear to endgame'
            if r['name'].startswith('Cracklecreep'):
                r['minStats']='Req8, fire res 20-30%, ignites spread 1.5m; NO life, NO Light Radius — other ring carries Light Radius/life/cold-lightning'
            if r['name'].startswith('Beacon of Azis'):
                r['minStats']='Beacon req30: 30% Light Radius, +40-45 Spirit total, +60-100 mana, NO life/resistances (check cap after swap); Igniferis req65 25% Light Radius; wear until Fireflower defence ready'
            if 'Hunting Shoes / Bladed' in r['name']:
                r['name']='Rare Hunting Shoes'; r['req']='33 · 26 Dex/Int'
                r['minStats']='Movement 20%+ (25% tier ilvl46+), life 60+, resistances 30%+; wear to ~54 Velour Shoes req54'
            if r['name'].startswith("Solerai's Radiance"):
                r['minStats']='MUST 2-3 charm slots first; accept low roll Light Radius 10-14%, fire res 30-39%, ignites 80-89% faster on Blinded; NO life/cold/lightning. Perfect 18%+/Blazing 19 at 6+ Divine = skip (Dec 23). Interim rare Plate Belt if Divine-priced'
            if r['name'].startswith('Fireflower'):
                r['minStats']='+4 Fire Skill levels aim (+3 minimum), Spirit 10-15; take 100 fire/ignite (120 at 20% quality). Anoint Chakra early OR Magnum Opus endgame (not both). ONLY with Guard charm + max fire res plan — see defenses'
            if 'Aegis Buckler' in r['name']:
                r['name']='Svalinn (Cast on Block) / rare shield'; r['req']='60 · 64 Str'
                r['minStats']='Block, life/resistances; Cast on Block + Contagion auto-spread (POSA). Only in wand setup, check Str64'
    # defenses: Fireflower detail (Jack lvl56 lesson)
    d['defenses']=[x for x in d['defenses'] if not x.startswith('Fireflower ONLY')]
    add(d['defenses'],'Fireflower maths: 100 fire per ignite (120 at 20% quality) = 25-30 taken per enemy at 75% fire res; pack of 20 ignites ≈500-600 burst. Life regen does NOT fix it (ExFluent endgame ~4.5 regen), leech does NOT work (Radiance is DoT, not a hit)')
    add(d['defenses'],'Fireflower defence = Ruby Charm Guard + Magnum Opus: Ruby Charm req5 +25% fire res, enchant Also grants Guard 300+ (charges 20/40, 4s = only 2 triggers, charges drain fast in packs — normal). Magnum Opus anoint +100% Charm Effect per EMPTY charm slot (recipe Potent Liquid Ferocity -> Liquid Despair -> Concentrated Liquid Isolation, ~9-10 Divine Dec snapshot, endgame): 4 slots = Solerai\'s 2 + Ancient Vows +1 + Idol of Maxarius body +1, only Ruby Charm equipped, 3 empty. Until then: Beacon dense zones, Fireflower bosses/sparse only')
    add(d['defenses'],'Campaign choices (respecable in 1.0 on Passive Skill screen / Hooded One Refund Passives, not permanent): Venom Draught of the Veil = 30% Elemental Ailment Threshold (POSA pick); Kaom\'s Lesson +30% Armour/Evasion/ES for hybrid ES/evasion vs Rakiata\'s Lesson 15% Armour applies to Elemental + Deflection for armour/block setups (POSA armour 1307/block 55% uses Rakiata) — pick by your gear, swap later free of reroll')
    add(d['defenses'],'GPU-light (GTX 1660 SUPER): Radiance walking clear is low effect-density; avoid adding Contagion/Wildfire spread + Flameblast spam in dense packs if GPU heats — Radiance + Blasphemy aura alone clears, boss skill single casts')
    # ascendancy note Sacred Flow
    add(d['ascendancyOrder'],'Variant (POSA lvl91): Sacred Flow (+40 Spirit per empty charm slot) instead of Turning of the Seasons when running Magnum Opus empty-slot Guard — Spirit for Blasphemy+Withering Presence+Mana Remnants. Order derived, no author order published')
    # leveling campaign rewards
    add(d['leveling'],'Campaign rewards: Act 2 Ancient Vows +1 charm slot (Sun Clan 30% Charm Effect Duration helps Ruby Guard uptime; Kabala 30% charges gained also fine — respecable). Act 3 Venom Draught of the Veil. Act 4 Kaom vs Rakiata by gear (see defenses). All respecable on Passive Skill screen in 1.0')
    # Solar progression copy-paste fix
    if solar:
        prog=b.get('progression',{})
        for stage in prog.values():
            if isinstance(stage,list):
                for i,x in enumerate(stage):
                    if 'Flameblast replaces Incinerate' in x:
                        stage[i]='Boss: pre-fuelled Incinerate gem (31+) in Radiance range; Flameblast 53 is the proven fallback if channel feels bad/crashes — same gear, zero reroll'
        repl(d['leveling'],'Level 53: Flameblast replaces Incinerate as boss skill (no cooldown in 1.0); The Searing Touch staff grants Solar Orb — Flameblast can centre on the Orb.',
             'Level 53: Flameblast unlocks as boss FALLBACK (Solar Furnace keeps pre-fuelled Incinerate main; swap only if channel interrupts/crashes). Searing Touch Solar Orb anchors Flameblast if used.')
    # gaps update Magnum
    d['gaps']=[x for x in d['gaps'] if 'Magnum Opus empty-charm' not in x]
    add(d['gaps'],'POSA_HoboMaxxing (poe.ninja lvl91, Dec 23): Radiance 25 / 1.8M DoT, Flameblast boss, Ashcaller+Svalinn Cast on Block Contagion, Sacred Flow, Rakiata, Veil, Sun Clan, MoM, rarity 106% — endgame snapshot, do not copy gear/chaos res 16% at campaign level. Prices Dec 23 volatile (Solerai perfect roll 6-20 Divine seen in trade)')
    # sources
    src={'creator':'poe.ninja POSA_HoboMaxxing (Forzelotte, lvl91, fetched Dec 23 2026)','title':'POSA_HoboMaxxing Shaman Radiance snapshot','url':POSA}
    if src not in d['sources']: d['sources'].append(src)
    if POSA not in b['sources']: b['sources'].append(POSA)
    for url in ('https://poe2db.tw/us/Fireflower','https://poe2db.tw/us/Solerais_Radiance'):
        pass  # poe2db cited in text; keep source list guide-focused
    print('rechecked',b['id'])
DATA.write_text(json.dumps(k,indent=1,ensure_ascii=False)+'\n')
