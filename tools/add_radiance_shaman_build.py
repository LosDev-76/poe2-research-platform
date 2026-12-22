#!/usr/bin/env python3
"""Add Radiance Shaman build (#23). Idempotent (replaces existing entry).
Researched 2026-12-22: Mathil Dec 19, ExFluent Dec 20, GameRant Dec 20,
RaidRelay twink guide Dec 21, ExilesBase/KallTorak Light Radius data.
Gear minima/wear stages are derived shopping floors, labelled in data.
"""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
DATA=ROOT/"data/knowledge.json"
SRC=[
 {"creator":"Mathilification (Dec 19 2026)","title":"Radiance Shaman Build – PoE 2 1.0","url":"https://www.poebuilds.cc/poe2/build/aYxBDyHPX98"},
 {"creator":"ExFluent (Dec 20 2026)","title":"Radiance Shaman Build – PoE 2 1.0","url":"https://www.poebuilds.cc/poe2/build/SCcymEVijd8"},
 {"creator":"ExFluent / Mobalytics (Dec 21 2026)","title":"Radiance shaman - walking simulator 1.0","url":"https://mobalytics.gg/poe-2/profile/exfluent/builds/radiance-shaman-walking-simulator"},
 {"creator":"GameRant (Dec 20 2026)","title":"Path of Exile 2 Has a Cheap One-Button OP Build","url":"https://gamerant.com/path-of-exile-2-poe2-radiant-grief-radiance-ignite-build/"},
 {"creator":"RaidRelay (Dec 21 2026)","title":"PoE 2 Twink Leveling Guide 1.0 — Radiant Grief for All Classes","url":"https://raidrelay.com/poe-2-radiant-grief-leveling"},
 {"creator":"ExilesBase / KallTorak data (Dec 22 2026)","title":"Radiant Grief Ritualist: PoE 2 1.0 walking build (Light Radius tables)","url":"https://exilesbase.com/blog/poe2-radiant-grief-ritualist"},
]
W="https://www.poe2wiki.net/images/"
def icon(path,name): return {"iconUrl":W+path,"iconSource":f"PoE2 Wiki file: {name} inventory icon.png"}
def row(slot,name,req,stats,path,iconname):
    return {"slot":slot,"name":name,"req":req,"minStats":stats,**icon(path,iconname)}
BUILD={
 "id":"radiance-shaman","name":"Radiance Shaman","class":"Druid","ascendancy":"Shaman",
 "tier":"A","difficulty":"Easy","budget":"Low","mainSkill":"Radiance","mapping":5,"bossing":3,
 "confidence":"medium","creator":"Mathil / ExFluent synthesis","kind":"community-opinion","version":"1.0",
 "summary":"One-button walking ignite: Radiant Grief helmet (level 16) grants Radiance, which ignites every enemy around you. Light Radius scales BOTH its area and Ignite Magnitude. Walk through packs; Incinerate then Flameblast (53) for bosses. Mathil endgame ~75k Radiance DoT.",
 "strengths":["No buttons for packs from level 16 — walk and everything burns","Cheap start: Radiant Grief is the only required unique","Scales hard: every Radiance gem level + Light Radius is a big jump"],
 "weaknesses":["Bosses slow until Flameblast at 53; Radiance alone is weak single-target","Fireflower endgame amulet ignites YOU — needs max fire resistance/armour/recovery first","Helmet has no life/resistances worth counting; other slots must cover caps"],
 "skills":["Radiance","Candlemaker's Incinerate","Flameblast","Solar Orb","Frost Bomb","Ember Fusillade"],
 "supports":"Radiance: Ignite III, Searing Flame III, Swift Affliction II, Fire Attunement, Fire Mastery (5th socket, +1 Fire Skill level). Never Elemental Focus on Radiance (stops Ignite).",
 "gear":["Radiant Grief Lace Hood (req 16, buy Radiance cap 18-19, Perfect Flux to 20 late)","Light Radius rings (ilvl 30+, up to 15% each) + life/resistances","Solerai's Radiance belt (2 charm slots) — ignites faster on Blinded","Fireflower amulet endgame (+Fire Skill levels, self-ignite danger)"],
 "passive":"Druid start to fire/ignite + Light Radius notables (Cirel of Tarth's Light, Flamekeeper, Immolation, Searing Heat, Firestarter, Arsonist), life/armour, Chakra of Sight anoint (+30% Light Radius). Intelligence main, 25 Dexterity for helmet.",
 "tags":["ignite","one-button","walking","starter","light radius"],
 "verification":"Mathil Dec 19 + ExFluent Dec 20 snapshots, GameRant Dec 20, RaidRelay Dec 21 support order/prices, ExilesBase Light Radius tables Dec 22. No author node-by-node tree published: tree derived, labelled. Prices volatile Dec 21 snapshot only.",
 "sources":[s["url"] for s in SRC],
 "progression":{"kind":"ai-analysis","note":"AI synthesis from sourced data below. Stage order guidance; verify gem swaps in linked guides.",
  "leveling":["Levels 1-15: Entangle + Contagion clear, Frost Bomb bosses, Ember Fusillade at 14. Save currency for Radiant Grief.","Level 16: equip Radiant Grief (25 Dex) — Radiance on, walk through packs. Candlemaker gloves Incinerate for bosses/rares.","Level 53: Flameblast replaces Incinerate for single target; Solar Orb from Searing Touch staff."],
  "earlyMaps":["Cap resistances 75%, life every slot, Light Radius on both rings, Solerai's Radiance belt.","Radiance supports to 5 sockets (Perfect Jeweller's on helmet), Fire Mastery last.","Chakra of Sight anoint +30% Light Radius."],
  "endgame":["Fireflower +Fire levels only with 76-77%+ max fire resistance, armour, recovery (it ignites you).","Runeseeker's Call wand + Perfect Desert Runes (Bonded Ignite Magnitude via Wisdom of the Maji).","Perfect Flux Radiant Grief cap to 20; stack Light Radius 100%+."]},
 "detail":{
  "basis":"sourced","confidence":"medium",
  "verification":"Core loop/gear from Mathil (Dec 19) + ExFluent (Dec 20/21); support order + level-16 switch RaidRelay Dec 21; Light Radius sources ExilesBase Dec 22. Ascendancy order and tree derived (no author order published), labelled in gaps.",
  "sources":SRC,
  "leveling":[
   "Act 1 levels 1-15 (pre-helmet): Entangle level 1 + Contagion clear, Frost Bomb under bosses (Elemental Exposure), Ember Fusillade at level 14 (28 Int) for rares. Any spell staff/wand with spell/fire damage; movement-speed boots first buy.",
   "Level 16 switch: equip Radiant Grief Lace Hood (needs 25 Dexterity — take Dexterity nodes/gear before 16). Turn Radiance ON. Walk through packs, they ignite and die behind you. Buy a helmet with Radiance cap 18-19 if affordable; cap 16 minimum, never the Runemastered version (req 38) for leveling.",
   "Act 2 levels 16-27: Radiance clear, Candlemaker gloves grant Incinerate for bosses/rares (channel between dodges, stay in Radiance range, Frost Bomb under boss). First ascendancy ~22-26.",
   "Act 3 levels 28-40: same loop, add Light Radius ring (ilvl 30+), life/resistances every slot. Bosses are the slow part — Incinerate + Frost Bomb exposure, do not stand in slams to keep channeling.",
   "Acts 4-6 levels 41-65: level 45+ Solerai's Radiance belt (Blazing Glare blinds, ignites faster on Blinded). Level 53: Flameblast replaces Incinerate as boss skill (no cooldown in 1.0); The Searing Touch staff grants Solar Orb — Flameblast can centre on the Orb.",
   "Attributes: Intelligence main (staff/spells), 25 Dexterity for helmet, Strength only for gear requirements. Resistance penalty grows each act — recheck 75/75/75 after every swap."],
  "ascendancyOrder":[
   "1. Turning of the Seasons (Enemies in your Presence have Exposure — free boss damage while standing close)",
   "2. Reactive Growth (Adapt to elemental hits, 10% less elemental damage taken — close-range defence)",
   "3. Wisdom of the Maji (Bonded rune/idol modifiers — Desert Rune Ignite Magnitude endgame)",
   "4. Avatar of Evolution (physical taken as elemental + Adaptation — tankier walking)"],
  "passivePriorities":[
   "Light Radius + fire core: Cirel of Tarth's Light, Flamekeeper, Immolation, Burning Nature, Slow Burn",
   "Ignite/Flammability: Searing Heat, Firestarter, Fulmination, Incendiary, Arsonist, Smoke Inhalation, Melting Flames",
   "Self-ignite defence (Fireflower later): Molten Carapace, Heatproof, Pyromancer",
   "Life, armour, resistances, Intelligence; Chakra of Sight as amulet anoint (+30% Light Radius), not allocated"],
  "keyUniques":[
   "Radiant Grief — Lace Hood, req 16 / 25 Dex, grants Radiance (buy cap 18-19, Perfect Flux to 20 at 78-84)",
   "Candlemaker — gloves, grant Incinerate, Flammability Magnitude doubled (boss skill until 53)",
   "The Searing Touch — Pyrophyte Staff, req 30 / 31 Int, grants Solar Orb, ignites spread",
   "Solerai's Radiance — Plate Belt, 2 charm slots, Blazing Glare blinds, ignites 80-100% faster on Blinded",
   "Fireflower — amulet, +1-4 Fire Skill levels, ignites YOU on ignite (endgame only, see defenses)",
   "Cracklecreep — ring, ignites spread (until Blackflame/endgame rings)",
   "Runeseeker's Call — wand req 65 / 114 Int, Desert Runes gain extra fire + Bonded Ignite Magnitude (ExFluent endgame)"],
  "rotation":[
   "Packs: Radiance ON, walk through. No buttons. Loot behind you.",
   "Rares/bosses pre-53: Frost Bomb under boss -> stay in Radiance range -> channel Candlemaker's Incinerate, release to dodge.",
   "Bosses 53+: Solar Orb near boss -> Flameblast centred on Orb/boss, keep Radiance range, Frost Bomb exposure up.",
   "Never Elemental Focus on Radiance/Incinerate/Flameblast ignite links — it stops Ignite. Elemental Focus only inside Blazing Glare (belt) so its ignite does not replace yours."],
  "defenses":[
   "Life every slot, resistances capped 75/75/75, armour + armour-applies-to-elemental where possible",
   "Reactive Growth Adaptation + Avatar of Evolution physical-taken-as-elemental",
   "Fireflower ONLY with 76-77%+ maximum fire resistance, high armour, recovery — it deals fire damage to you every ignite; early = death",
   "Movement speed is defence: you clear by walking, boots 25-30% always"],
  "budgetUpgrades":[
   "1. Radiant Grief cap 18-19 (Dec 21 snapshot ~2 Exalted-12.8 Exalted volatile — check trade, do not overpay)",
   "2. Candlemaker gloves + Cracklecreep ring (boss damage + ignite spread)",
   "3. Light Radius rings ilvl 30+ (10-15% each) with life/resistances",
   "4. Solerai's Radiance 2-charm-slot belt (level 45+)",
   "5. 5th Radiance socket (Perfect Jeweller's) for Fire Mastery",
   "6. Fireflower +4 Fire levels (only when self-ignite defence ready), Chakra of Sight anoint"],
  "endgameScaling":[
   "Radiance gem level: helmet cap 20 (Perfect Flux) + Fire Mastery + Fireflower +Fire levels — biggest damage stat",
   "Light Radius 100%+: helmet 30 + rings 15x2 + belt 10-20 + Chakra of Sight anoint 30 = area AND Ignite Magnitude",
   "Bonded Desert Runes via Wisdom of the Maji: Perfect = 36% damage as extra fire, 60% Ignite Magnitude each (ExFluent)",
   "Only +levels to Fire Skills scale Radiance — +Spell/+Attack levels do NOT (Radiance is Buff/Persistent/AoE/Fire, not a spell)"],
  "mappingTips":[
   "Walk, do not stop for stragglers; ignite spread (Searing Touch/Cracklecreep) cleans behind you.",
   "Blazing Glare needs you hit (or Fireflower self-hit) to blind — then ignites burn faster.",
   "If Radiance stops igniting after a gear swap: unequip belt+helmet+amulet, re-equip all three (known bug workaround)."],
  "bossingTips":[
   "Pre-53 bosses are slow by design: Frost Bomb exposure + Incinerate channel in dodge windows.",
   "53+ Flameblast on Solar Orb; keep exposure up, stay close enough for Radiance + Turning of the Seasons Exposure.",
   "Swap a resistance/Guard charm in for boss damage type; Ruby Charm Guard variant in ExFluent setup."],
  "gaps":[
   "No Mathil/ExFluent node-by-node passive order or ascendancy order published — ascendancy order + full tree derived from Shaman nodes/snapshots, labelled.",
   "Prices are Dec 21 2026 snapshot and moving fast (Radiant Grief +494% that week) — verify trade before buying.",
   "Perfect Flux level requirement reported 78 (KallTorak) vs 84 (ExilesBase) — verify in game before planning.",
   "ExFluent Magnum Opus empty-charm + Mind Over Matter variant is endgame-optional, not in core gear stages.",
   "Gem/skill icons verified via PoE2 Wiki (tools/fix_missing_gem_icons.py); rerun it after re-adding this build."],
  "gemLinks":[
   {"skill":"Radiance","supports":["Ignite III","Searing Flame III","Swift Affliction II","Fire Attunement","Fire Mastery"],"iconUrl":"https://www.poe2wiki.net/images/c/cb/Radiance_skill_icon.png","iconSource":"PoE2 Wiki file: Radiance skill icon.png","notes":"Granted by Radiant Grief. Support order per RaidRelay Dec 21. Fire Mastery 5th socket = +1 Fire level. Never Elemental Focus."},
   {"skill":"Candlemaker's Incinerate","supports":[],"iconUrl":"https://www.poe2wiki.net/images/2/2c/Incinerate_skill_icon.png","iconSource":"PoE2 Wiki file: Incinerate skill icon.png","notes":"Granted by Candlemaker gloves. Boss channel until Flameblast 53. Flammability Magnitude doubled by gloves."},
   {"skill":"Flameblast","supports":[],"iconUrl":"https://www.poe2wiki.net/images/4/4d/Flameblast_skill_icon.png","iconSource":"PoE2 Wiki file: Flameblast skill icon.png","notes":"Boss skill from level 53 (Mathil). Can centre on Solar Orb. Supports not published in sources — derived: ignite/fire supports, verify in guide."},
   {"skill":"Solar Orb","supports":[],"iconUrl":"https://www.poe2wiki.net/images/8/89/Solar_Orb_skill_icon.png","iconSource":"PoE2 Wiki file: Solar Orb skill icon.png","notes":"Granted by The Searing Touch (level 18). Pulses ignite close enemies; Flameblast target anchor."},
   {"skill":"Frost Bomb","supports":[],"notes":"Level 1. Elemental Exposure under bosses all game."},
   {"skill":"Entangle","supports":[],"notes":"Level 1-15 clear with Contagion, retired at Radiant Grief 16."},
   {"skill":"Ember Fusillade","supports":[],"notes":"Level 14 (28 Int) rare/boss help pre-16; optional after switch."}],
  "gearBySlot":[
   {"slot":"Helmet","priorities":"Radiant Grief, Radiance cap 18-19, Light Radius roll","budgetOption":"Radiant Grief cap 16+","endgameOption":"Cap 20 via Perfect Flux, 5 sockets, Fire Mastery",**icon("7/74/Radiant_Grief_inventory_icon.png","Radiant Grief")},
   {"slot":"Weapon","priorities":"+Fire Skill levels, fire/spell damage, Light Radius wand early","budgetOption":"Rare wand/staff fire damage + Light Radius (ilvl 30+)","endgameOption":"The Searing Touch (Solar Orb) or Runeseeker's Call + Desert Runes",**icon("9/90/Chiming_Staff_inventory_icon.png","Chiming Staff")},
   {"slot":"Off-hand","priorities":"Life, resistances, block (wand setup)","budgetOption":"Rare buckler/shield life+resistances","endgameOption":"Sunsplinter Array buckler (ExFluent) / rare life+res+block",**icon("f/ff/Aegis_Buckler_inventory_icon.png","Aegis Buckler")},
   {"slot":"Body armour","priorities":"Life 80+, resistances, armour","budgetOption":"Life/resistance rare","endgameOption":"Cloak of Flame (phys taken as fire, ExFluent variant) or high life/armour rare",**icon("c/cb/Gladiator_Armour_inventory_icon.png","Gladiator Armour")},
   {"slot":"Gloves","priorities":"Candlemaker (Incinerate) then life/resistances","budgetOption":"Candlemaker unique","endgameOption":"Rare life/resistances/attributes (Commander Gauntlets base)",**icon("2/2f/Candlemaker_inventory_icon.png","Candlemaker")},
   {"slot":"Boots","priorities":"Movement speed 25-30%, life, resistances","budgetOption":"Movement-speed rare (Hunting Shoes base)","endgameOption":"30% movement, life 70+, resistances/chaos",**icon("c/ca/Hunting_Shoes_inventory_icon.png","Hunting Shoes")},
   {"slot":"Belt","priorities":"Solerai's Radiance 2 charm slots, Light Radius","budgetOption":"Rare Plate/Ornate Belt ilvl 30+ 2 charms life+res","endgameOption":"Solerai's Radiance (Blazing Glare blind)",**icon("0/00/Ornate_Belt_inventory_icon.png","Ornate Belt")},
   {"slot":"Amulet","priorities":"Light Radius anoint, life, resistances, Intelligence","budgetOption":"Beacon of Azis / Igniferis (Light Radius) or rare Solar Amulet","endgameOption":"Fireflower +Fire levels + Chakra of Sight anoint (defence ready only)",**icon("a/a9/Solar_Amulet_inventory_icon.png","Solar Amulet")},
   {"slot":"Rings x2","priorities":"Light Radius 10-15% each (ilvl 30+), life, resistances","budgetOption":"Cracklecreep (spread) + rare Light Radius ring","endgameOption":"Two rare Light Radius 15% rings life/res, or Blackflame variant",**icon("9/9b/Ruby_Ring_inventory_icon.png","Ruby Ring")}],
  "gemPickOrder":[
   {"order":1,"when":"Level 1 · Act 1","gemType":"skill","pick":"Entangle","why":"Pre-helmet clear 1-15."},
   {"order":2,"when":"Level 1 · Act 1","gemType":"skill","pick":"Contagion","why":"Clear partner with Entangle."},
   {"order":3,"when":"Level 1 · Act 1","gemType":"skill","pick":"Frost Bomb","why":"Boss Elemental Exposure all game."},
   {"order":4,"when":"First uncut supports","gemType":"support","pick":"Ignite, then Searing Flame","why":"Save for Radiance at 16; upgrade to III tiers later.","forSkill":"Radiance"},
   {"order":5,"when":"Level 14 · tier V","gemType":"skill","pick":"Ember Fusillade","why":"Rare/boss help before helmet (28 Int)."},
   {"order":6,"when":"Level 16 · helmet","gemType":"skill","pick":"Radiance","why":"Granted by Radiant Grief. Turn ON, walk. Needs 25 Dex."},
   {"order":7,"when":"Level 16 · gloves","gemType":"skill","pick":"Candlemaker's Incinerate","why":"Granted by Candlemaker. Boss channel until 53."},
   {"order":8,"when":"Area 25+","gemType":"jeweller","pick":"Lesser Jeweller's Orb on Radiant Grief","forSkill":"Radiance","why":"3rd Radiance socket: Swift Affliction II."},
   {"order":9,"when":"Next uncut supports","gemType":"support","pick":"Swift Affliction, then Fire Attunement","why":"Radiance sockets 3-4.","forSkill":"Radiance"},
   {"order":10,"when":"Level 30 · staff","gemType":"skill","pick":"Solar Orb","why":"Granted by The Searing Touch. Ignite pulses + Flameblast anchor."},
   {"order":11,"when":"Area 45+","gemType":"jeweller","pick":"Greater Jeweller's Orb on Radiant Grief","forSkill":"Radiance","why":"4th Radiance socket: Fire Attunement."},
   {"order":12,"when":"Level 45+ · belt","gemType":"skill","pick":"Blazing Glare","why":"Granted by Solerai's Radiance. Blind = faster ignites. Elemental Focus inside it only."},
   {"order":13,"when":"Level 53","gemType":"skill","pick":"Flameblast","why":"Boss skill replaces Incinerate (Mathil). Centre on Solar Orb."},
   {"order":14,"when":"Area 65+","gemType":"jeweller","pick":"Perfect Jeweller's Orb on Radiant Grief","forSkill":"Radiance","why":"5th Radiance socket: Fire Mastery (+1 Fire level)."},
   {"order":15,"when":"Endgame support","gemType":"support","pick":"Fire Mastery","why":"Last Radiance support, +1 Fire Skill level.","forSkill":"Radiance"}],
  "gemPickOrderBasis":"derived","gemPickOrderConfidence":"medium",
  "gemPickOrderGaps":["Radiance support order sourced (RaidRelay Dec 21); pre-16 order derived from Druid leveling guides.","Flameblast supports not published in Mathil/ExFluent snapshots."],
  "gearProgression":{
   "basis":"sourced stages + derived minima (labelled)",
   "note":"Researched Dec 22 2026 (Mathil/ExFluent/GameRant/RaidRelay/ExilesBase). Minimum numbers are derived shopping floors so each stage wears 10-20 levels, not guide-published rolls. Prices Dec 21 snapshot, volatile — check trade. Recheck resistances 75/75/75 after every swap.",
   "stages":[
    {"stage":"Stage 1 · Pre-helmet","levels":"Level 1-15 · wear until 16 switch","note":"Spend almost nothing. Save for Radiant Grief + Candlemaker. Movement speed boots only real buy.",
     "rows":[
      row("Boots","Rare Hunting Shoes","low","Movement speed 15-20%+, life; wear to ~30 if 20%+","c/ca/Hunting_Shoes_inventory_icon.png","Hunting Shoes"),
      row("Weapon","Rare Chiming Staff / Withered Wand","low","Spell/fire damage, Intelligence; any upgrade drop","9/90/Chiming_Staff_inventory_icon.png","Chiming Staff"),
      row("Rings x2","Rare Ruby Ring / Sapphire Ring","8 / 12","Life 30+, resistance matching gap; wear to ~30","9/9b/Ruby_Ring_inventory_icon.png","Ruby Ring"),
      row("Amulet","Rare Lapis Amulet","low","Intelligence implicit, life/mana; wear to ~30","5/59/Lapis_Amulet_inventory_icon.png","Lapis Amulet")]},
    {"stage":"Stage 2 · Radiance switch","levels":"Level 16 · wear until ~35","note":"Build starts. 25 Dexterity for helmet. Radiance cap on helmet = future damage, buy 18-19 if price sane.",
     "rows":[
      row("Helmet","Radiant Grief (Lace Hood)","16 · 25 Dex","Radiance cap 18-19 preferred (16 minimum), Light Radius roll high; wear to endgame (Perfect Flux cap 20 late)","7/74/Radiant_Grief_inventory_icon.png","Radiant Grief"),
      row("Gloves","Candlemaker","16","Grants Incinerate, Flammability Magnitude doubled; boss skill to 53","2/2f/Candlemaker_inventory_icon.png","Candlemaker"),
      row("Ring 1","Cracklecreep","check req","Ignites spread to nearby enemies; wear until endgame rings","9/9b/Ruby_Ring_inventory_icon.png","Ruby Ring"),
      row("Boots","Rare Hunting Shoes","low","Movement 20-25%, life 40+, resistances 25%+ total; wear to ~40","c/ca/Hunting_Shoes_inventory_icon.png","Hunting Shoes"),
      row("Body armour","Rare Gladiator Armour / life rare","low","Life 60+, resistances 30%+ total; wear to ~40","c/cb/Gladiator_Armour_inventory_icon.png","Gladiator Armour")]},
    {"stage":"Stage 3 · Campaign core","levels":"Level 30-45 · wear until ~55","note":"Light Radius rings start ilvl 30. Solar Orb staff at 30. Resistances must climb with act penalty.",
     "rows":[
      row("Weapon","The Searing Touch (Pyrophyte Staff)","30 · 31 Int","Grants Solar Orb, ignites spread; wear to maps/endgame variant","9/90/Chiming_Staff_inventory_icon.png","Chiming Staff"),
      row("Rings x2","Rare Ruby/Sapphire/Topaz Ring ilvl 30+","8/12/16","Light Radius 10-15% EACH, life 60+, resistances 35%+ total each; wear to ~60","9/9b/Ruby_Ring_inventory_icon.png","Ruby Ring"),
      row("Amulet","Beacon of Azis / Igniferis","check req","Light Radius 25-30%, Spirit/life; wear until Fireflower ready","a/a9/Solar_Amulet_inventory_icon.png","Solar Amulet"),
      row("Belt","Rare Ornate Belt / Plate Belt","31 / 24","Ilvl 30+, 2 charm slots, life 80+, resistances 30%+; wear until Solerai's","0/00/Ornate_Belt_inventory_icon.png","Ornate Belt"),
      row("Boots","Rare Hunting Shoes / Bladed Shoes","low","Movement 25-30%, life 60+, resistances 30%+; wear to ~60","e/e2/Bladed_Shoes_inventory_icon.png","Bladed Shoes")]},
    {"stage":"Stage 4 · Boss + belt","levels":"Level 45-53 · wear until maps ~65","note":"Solerai's blind belt + Flameblast boss swap. Don't buy Fireflower yet unless max fire res/armour/recovery ready.",
     "rows":[
      row("Belt","Solerai's Radiance (Plate Belt)","45+ buy","MUST be 2 charm slots, Light Radius 10-20%, Blazing Glare blind; wear to endgame","0/00/Ornate_Belt_inventory_icon.png","Ornate Belt"),
      row("Gloves","Rare Embroidered Gloves","check req","Life 70+, resistances 35%+, Intelligence/Dexterity as needed; Candlemaker retired at 53","4/44/Embroidered_Gloves_inventory_icon.png","Embroidered Gloves"),
      row("Body armour","Rare Gladiator Armour","check req","Life 90+, resistances 40%+, armour; wear to maps","c/cb/Gladiator_Armour_inventory_icon.png","Gladiator Armour"),
      row("Off-hand (wand variant)","Rare Aegis Buckler","check req","Life 60+, resistances 30%+, block; only if wand not staff","f/ff/Aegis_Buckler_inventory_icon.png","Aegis Buckler")]},
    {"stage":"Stage 5 · Maps / endgame","levels":"Level 65+ · wear to endgame","note":"Gem levels + Light Radius 100%+. Fireflower self-ignite: 76-77%+ max fire resistance, armour, recovery FIRST.",
     "rows":[
      row("Amulet","Fireflower","endgame"," +3-4 Fire Skill levels (aim +4), Chakra of Sight anoint +30% Light Radius; ONLY with self-ignite defence","a/a9/Solar_Amulet_inventory_icon.png","Solar Amulet"),
      row("Weapon","Runeseeker's Call (Runic Fork wand)","65 · 114 Int","Perfect Desert Runes: extra fire + Bonded 60% Ignite Magnitude each (Wisdom of the Maji)","c/c9/Withered_Wand_inventory_icon.png","Withered Wand"),
      row("Rings x2","Rare Prismatic Ring ilvl 30+","35","Light Radius 15% each, life 70+, resistances 40%+ total; cap insurance implicit","4/44/Prismatic_Ring_inventory_icon.png","Prismatic Ring"),
      row("Boots","Rare Bladed Shoes","check req","Movement 30%, life 70+, resistances/chaos; Duskblight Light Radius variant optional","e/e2/Bladed_Shoes_inventory_icon.png","Bladed Shoes"),
      row("Body armour","Cloak of Flame / high life rare","endgame","Physical taken as fire (ExFluent) or life 100+, resistances, armour","c/cb/Gladiator_Armour_inventory_icon.png","Gladiator Armour")]}],
   "dontBuy":[
    "Runemastered Radiant Grief for leveling (req 38, misses level 16 switch)",
    "Fireflower early — self-ignite kills without max fire resistance/armour/recovery",
    "+Spell Skill levels expecting Radiance scaling — Radiance is not a spell, only +Fire Skills count",
    "Elemental Focus on Radiance (stops Ignite); crit/attack damage mods (wasted)",
    "1-charm-slot Solerai's Radiance — buy 2-slot version only"]}
 }
}
def main():
    k=json.loads(DATA.read_text(encoding="utf-8"))
    old=[b for b in k["builds"] if b["id"]==BUILD["id"]]
    if old and old[0].get("detail",{}).get("treeAllocation"):
        BUILD["detail"]["treeAllocation"]=old[0]["detail"]["treeAllocation"]
    k["builds"]=[b for b in k["builds"] if b["id"]!=BUILD["id"]]+[BUILD]
    DATA.write_text(json.dumps(k,indent=1,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"radiance-shaman: {len(k['builds'])} builds")
if __name__=="__main__": main()
