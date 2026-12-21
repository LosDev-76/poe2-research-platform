#!/usr/bin/env python3
"""Add Oil Grenade Gemling Legionnaire build (#22). Idempotent."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
DATA=ROOT/"data/knowledge.json"
SRC=[
 {"creator":"VietRPG (published Dec 20 2026; poe.ninja ladder Dec 19)","title":"Oil Grenade Gemling Legionnaire: PoE2 1.0 Mercenary Build","url":"https://www.vietrpg.com/en/guides/path-of-exile-2/builds/oil-grenade-incendiary-shot-gemling-mercenary-build"},
 {"creator":"josiahyeet / Mobalytics (updated Dec 16 2026)","title":"[1.0] Incendiary Gemling - Cheapest and Strongest Starter Ever","url":"https://mobalytics.gg/poe-2/profile/josiahyeet/builds/1-0-incendiary-gemling-cheapest-and-strongest-starter-ever"},
 {"creator":"Metaroad (updated Dec 15 2026, patch 1.0.0b)","title":"Incendiary Shot & Oil Grenade Gemling Build Guide","url":"https://metaroad.gg/poe2/build-guides/grenades-gemling-legionnaire-build-guide"},
]
BUILD={
 "id":"oil-grenade-gemling","name":"Oil Grenade Gemling Legionnaire","class":"Mercenary",
 "ascendancy":"Gemling Legionnaire","tier":"S","difficulty":"Medium","budget":"Low",
 "mainSkill":"Oil Grenade","mapping":5,"bossing":4,"confidence":"medium-high",
 "creator":"josiahyeet / VietRPG ladder synthesis","kind":"community-opinion","version":"1.0",
 "summary":"Cover packs in Oil Grenade, light the oil with Incendiary Shot, and carry burning ground forward map-wide. poe.ninja Dec 19: 5,792 Gemlings lvl85+ with Oil Grenade = 82% of the ascendancy.",
 "strengths":["Cheapest strong starter: T15 on campaign rares, ~10 Chaos crossbow claimed","One-button map clear once oil is burning","No required uniques; scales with crossbow physical/fire damage"],
 "weaknesses":["Build starts at level 31 (Oil Grenade); normal crossbow leveling before","Flying/moving enemies leave the burning ground","Grenade cooldown management; needs quality + Cluster Bombs for smooth throws"],
 "skills":["Oil Grenade","Incendiary Shot","Explosive Grenade","Tornado","Eternal Rage","Rapid Shot"],
 "supports":"Incendiary Shot: Searing Flame III, Ignite III, Swift Affliction II, Fire Attunement, Elemental Armament II. Oil Grenade: Nova Projectiles, Short Fuse II, Encroaching Ground, Magnified Area II, Elemental Focus (never Elemental Focus on Incendiary Shot — it stops Ignite).",
 "gear":["Crossbow high physical/fire damage (300-400 DPS to swap in maps)","Belly of the Beast body (lvl 33, common on ladder)","Life/resistances rares; amulet +projectile levels, Flamekeeper/Immolation anoint"],
 "passive":"Mercenary start toward fire/ignite notables (Searing Heat, Blazing Arms, Ichlotl's Inferno, Arsonist) plus grenade uptime (Grenadier, Cluster Bombs, Utility Ordnance). Endgame attributes ~141 Str / 85 Dex / 76 Int (Tornado needs Int).",
 "tags":["grenade","ignite","starter","ladder meta"],
 "verification":"Ladder-verified endgame (poe.ninja 82% of Gemlings) + josiahyeet guide; VietRPG stages before lvl 66 are their own plan, labelled. 1.0.0c: no announced Oil Grenade/Incendiary changes in local patch update.",
 "sources":[s["url"] for s in SRC],
 "progression":{"kind":"ai-analysis","note":"AI synthesis from this build's sourced data + verified general mechanics. Stage order is guidance, not a sourced node-by-node plan; verify gem swaps/supports in the linked guide.",
  "leveling":["Levels 1-21: Permafrost Bolts freeze + Explosive Grenade finish; Incendiary Shot from level 6.","Level 31: cut Oil Grenade — build starts. Incendiary Shot set 1, Oil Grenade set 2, same crossbow locked to both sets.","Level 41 Tornado on burning ground; ascend Gemling: Essence of Virtue first."],
  "earlyMaps":["Cap resistances 75%, life every slot, crossbow 300-400 DPS physical/fire only (cold/lightning don't feed Ignite).","20% quality on Incendiary Shot + Oil Grenade; Advanced Thaumaturgy alternate quality fixes grenade cooldown.","Eternal Rage at 58 takes all 100 campaign Spirit; Ichlotl's Inferno scales fire per Rage."],
  "endgame":["Scale crossbow physical/fire, Ignite Magnitude, +projectile levels amulet.","Redemption crossbow (lvl 65, grenade set only — cannot fire ammunition) used by 48% of ladder.","Gem Studded fourth ascendancy: balance support colours for all three bonuses."]},
 "detail":{
  "basis":"sourced","confidence":"medium-high",
  "verification":"Endgame gems/passives/gear from poe.ninja ladder characters + josiahyeet Mobalytics guide via VietRPG (Dec 20 2026); pre-66 stages are VietRPG's own plan. Support links cross-checked with Metaroad T15 budget setup.",
  "sources":SRC,
  "leveling":[
   "Levels 1-21: Permafrost Bolts to freeze, Explosive Grenade to finish. Incendiary Shot opens at level 6. You play a normal crossbow Mercenary until 31.",
   "Level 31: cut Oil Grenade — the build starts here. Keep Explosive Grenade: it is a Detonator, its blast lights oil even with no enemy standing in it. Take Cluster Bombs passive around the same time.",
   "Weapon sets: Incendiary Shot locked set 1 ONLY, Oil Grenade set 2; lock the same crossbow to both sets (right-click the Roman numerals). Better crossbow goes with Incendiary Shot if using two.",
   "Level 41: add Tornado — put it on burning ground; it takes up fire, pulls enemies in, reaches flying enemies.",
   "Level 58+: Eternal Rage (100 Spirit = all campaign Spirit) + Ichlotl's Inferno (1% increased Fire damage per Rage).",
   "Quality matters: 20% quality Incendiary Shot + Oil Grenade; Gemling alternate quality (Advanced Thaumaturgy) is what fixes grenade cooldown.",
   "Attributes endgame ~141 Str / 85 Dex / 76 Int — Tornado needs Intelligence, Mercenary starts at 7; attribute nodes first, then rings/amulet."],
  "ascendancyOrder":[
   "1. Essence of Virtue (grants Virtuous Barrier — builds life/defences/regen, loses a little when hit)",
   "2. Advanced Thaumaturgy (gem Quality grants socketed skills an extra effect; Oil Grenade cooldown depends on it)",
   "3. Implanted Gems (choose Bolstering Implants: +2 levels to Strength skills — Oil Grenade, Incendiary Shot, Tornado)",
   "4. Gem Studded (balance support-gem colours for all three bonuses)"],
  "passivePriorities":[
   "Fire/ignite core: Searing Heat, Blazing Arms, Ichlotl's Inferno, Arsonist, Engineered Blaze, Smoke Inhalation, Exposed to the Inferno",
   "Grenade uptime: Grenadier, Cluster Bombs, Utility Ordnance, Multitasking, Volatile Catalyst",
   "Crossbow/heat: Danger Close (needs Heat from Rapid Shot)",
   "Attributes: enough Intelligence for Tornado (endgame ~141 Str / 85 Dex / 76 Int)"],
  "keyUniques":[
   "Belly of the Beast (body, lvl 33, 100-150 life, instant life flasks — 5 of top 9 ladder characters)",
   "Redemption (crossbow, lvl 65, grenade set only: cannot load/fire ammunition — 48% of ladder)",
   "No unique required to start; cheap rares carry T15 per josiahyeet"],
  "rotation":[
   "Packs: Oil Grenade at pack -> Incendiary Shot into an enemy standing in oil -> burning ground ignites the rest. Then aim next Oil Grenade at already-burning enemies; ignited enemy touching new oil lights it, no new shot needed.",
   "Oil lasts 6 seconds: light it early, keep moving. Oil slows 40%, +200% Flammability, -30% elemental resistances (half on bosses) until it burns.",
   "Bosses: Rapid Shot first to build Heat (Incendiary Shot spends 5 Heat for 100% more Ignite Magnitude), fresh oil under boss before old oil ends, Tornado on burning ground.",
   "Never Elemental Focus on Incendiary Shot (stops Ignite). It goes on Oil Grenade instead."],
  "defenses":[
   "Virtuous Barrier from Essence of Virtue (life/defence/regen buffer)",
   "Life on every slot (~2,000 target), armour or armour/evasion hybrid, capped 75% resistances",
   "Oil slow + burning ground clear while moving; Tornado pulls stragglers in"],
  "budgetUpgrades":[
   "1. Crossbow physical/fire damage (replace every few levels; 300-400 DPS for maps)",
   "2. 20% quality Incendiary Shot + Oil Grenade (Gemcutter's Prisms saved for mains)",
   "3. Belly of the Beast (lvl 33) if cheap",
   "4. Amulet +projectile levels; Flamekeeper or Immolation anoint (Ignite Magnitude)",
   "5. Redemption crossbow for grenade set at 65"],
  "endgameScaling":[
   "Crossbow physical/fire hit -> bigger Ignite; Ignite Magnitude supports (Searing Flame III: 40% less hit, 150% more Magnitude)",
   "Eternal Rage + Ichlotl's Inferno fire-per-Rage scaling",
   "Gem levels/quality via Gemling ascendancy; Gem Studded support-colour bonuses"],
  "mappingTips":[
   "Carry ignited ground forward with Oil Grenade one-button once lit.",
   "Nova Projectiles needs Cluster Bombs (second grenade) — each throw then costs 2 of 3 cooldown uses; Grenadier gives a fourth use.",
   "Short Fuse II cuts fuse to ~0.5s at 30% less damage."],
  "bossingTips":[
   "Build Heat with Rapid Shot before Incendiary Shot on bosses.",
   "Re-oil before the 6s oil ends; oil resistance shred is half strength on Unique bosses.",
   "Tornado on burning ground for pull + flying adds."],
  "gaps":[
   "VietRPG has not played the build; pre-level-66 stages are their own plan, endgame follows ladder + josiahyeet.",
   "josiahyeet guide marked WIP (Dec 16); support choices were still being tested at recording.",
   "Elemental Focus on Oil Grenade: 66% of ladder uses it, game text unclear how it affects burning oil — VietRPG setup omits it, Metaroad includes it; labelled variant.",
   "Exact passive order not published node-by-node; tree targets derived from Metaroad notable list, auto-pathed."],
  "gemLinks":[
   {"skill":"Incendiary Shot","supports":["Searing Flame III","Ignite III","Swift Affliction II","Fire Attunement","Elemental Armament II"],"notes":"The match, weapon set 1 only. Big hit = big Ignite. Never Elemental Focus here.","iconUrl":"https://assets.exiledata.com/2dart/skillicons/burstshotincendiary.webp","iconSource":"ExileData skill icon (burstshotincendiary)"},
   {"skill":"Oil Grenade","supports":["Nova Projectiles","Short Fuse II","Encroaching Ground","Magnified Area II","Elemental Focus"],"notes":"Weapon set 2. Nova needs Cluster Bombs passive. Elemental Focus variant: 66% ladder, effect on burning oil unverified.","iconUrl":"https://assets.exiledata.com/2dart/skillicons/oilgrenade.webp","iconSource":"ExileData skill icon (oilgrenade)"},
   {"skill":"Permafrost Bolts","supports":["Elemental Armament I","Ice Bite I"],"notes":"Leveling main 1-30, freeze packs; dropped at Oil Grenade swap.","iconUrl":"https://assets.exiledata.com/2dart/skillicons/burstshotpermafrost.webp","iconSource":"ExileData skill icon (burstshotpermafrost)"},
   {"skill":"Explosive Grenade","supports":["Multishot I"],"notes":"Leveling finisher; Detonator lights oil with no enemy in it.","iconUrl":"https://assets.exiledata.com/2dart/skillicons/explosivegrenade.webp","iconSource":"ExileData skill icon (explosivegrenade)"},
   {"skill":"Tornado","supports":[],"notes":"From level 41 on burning ground; pulls enemies, hits flying. Needs Intelligence.","iconUrl":"https://assets.exiledata.com/2dart/skillicons/druidtornado.webp","iconSource":"ExileData skill icon (druidtornado)"},
   {"skill":"Eternal Rage","supports":[],"notes":"Level 58, 100 Spirit (all campaign Spirit). Pairs Ichlotl's Inferno.","iconUrl":"https://assets.exiledata.com/2dart/skillicons/ceaselessrageskill.webp","iconSource":"ExileData skill icon (ceaselessrageskill)"},
   {"skill":"Rapid Shot","supports":[],"notes":"Boss Heat builder from level 14; same weapon set as Incendiary Shot. 35% of ladder."}],
  "gearBySlot":[
   {"slot":"Crossbow (set 1, Incendiary)","priorities":"High physical + fire damage only; cold/lightning do not feed Ignite","budgetOption":"Any high physical damage crossbow, replace every few levels","endgameOption":"300-400+ DPS physical/fire rare, +projectile levels","iconUrl":"https://www.poe2wiki.net/images/a/a9/Bombard_Crossbow_inventory_icon.png","iconSource":"PoE2 Wiki file: Bombard Crossbow inventory icon.png (representative base)"},
   {"slot":"Crossbow (set 2, grenade)","priorities":"Same crossbow locked to both sets while leveling","budgetOption":"Shared crossbow, sets locked","endgameOption":"Redemption unique (lvl 65, grenade-only, 48% ladder)","iconUrl":"https://www.poe2wiki.net/images/a/a9/Bombard_Crossbow_inventory_icon.png","iconSource":"PoE2 Wiki file: Bombard Crossbow inventory icon.png (representative base)"},
   {"slot":"Body armour","priorities":"Life, resistances, armour/evasion","budgetOption":"Life/resistance rare","endgameOption":"Belly of the Beast (lvl 33, 100-150 life, instant flasks)","iconUrl":"https://www.poe2wiki.net/images/c/cb/Gladiator_Armour_inventory_icon.png","iconSource":"PoE2 Wiki file: Gladiator Armour inventory icon.png (representative base)"},
   {"slot":"Amulet","priorities":"+Projectile skill levels, attributes (Int for Tornado), life","budgetOption":"Attribute/life rare","endgameOption":"+Projectile levels; Flamekeeper or Immolation anoint","iconUrl":"https://www.poe2wiki.net/images/a/a9/Solar_Amulet_inventory_icon.png","iconSource":"PoE2 Wiki file: Solar Amulet inventory icon.png (representative base)"},
   {"slot":"Rings","priorities":"Added fire damage to attacks, life, resistances, attributes","budgetOption":"Fire damage + life rares","endgameOption":"Flat fire/physical, life, resistances, Int if needed","iconUrl":"https://www.poe2wiki.net/images/9/95/Kinetic_Ring_inventory_icon.png","iconSource":"PoE2 Wiki file: Kinetic Ring inventory icon.png (representative base)"},
   {"slot":"Gloves","priorities":"Flat physical/fire damage to attacks, life, resistances","budgetOption":"Damage + life rares","endgameOption":"Flat damage gloves, life/resistances","iconUrl":"https://www.poe2wiki.net/images/3/32/Burnished_Gauntlets_inventory_icon.png","iconSource":"PoE2 Wiki file: Burnished Gauntlets inventory icon.png (representative base)"},
   {"slot":"Boots","priorities":"Movement speed, life, resistances","budgetOption":"Movement-speed rares","endgameOption":"High movement speed + life/resistances","iconUrl":"https://www.poe2wiki.net/images/4/43/Secured_Leggings_inventory_icon.png","iconSource":"PoE2 Wiki file: Secured Leggings inventory icon.png (representative base)"},
   {"slot":"Helmet/belt","priorities":"Life, resistances to 75% cap, attributes","budgetOption":"Life/resistance rares","endgameOption":"Life/resistance rares keeping caps + Int","iconUrl":"https://www.poe2wiki.net/images/0/0f/Closed_Helm_inventory_icon.png","iconSource":"PoE2 Wiki file: Closed Helm inventory icon.png (representative base)"}],
 }
}
def main():
    k=json.loads(DATA.read_text(encoding="utf-8"))
    if any(b["id"]==BUILD["id"] for b in k["builds"]):
        print("already present"); return
    k["builds"].append(BUILD)
    DATA.write_text(json.dumps(k,indent=1,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"added {BUILD['id']}: {len(k['builds'])} builds")
if __name__=="__main__": main()
