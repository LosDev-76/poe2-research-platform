#!/usr/bin/env python3
"""Add build #34 Chayula Shield Executioner (Jack approved 2027-01-01). NO PUSH.
Monk/Acolyte of Chayula Eviscerate, simple 2-button, fast Energy Shield recharge mix.
NOT the 1000-Divine Chaos Inoculation version as starting point. Life+ES hybrid first.
Idempotent: replaces build by id, appends sources if missing.
Then run: python3 research_engine.py export
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"
k = json.loads(P.read_text())

SRC = [
 ("https://mobalytics.gg/poe-2/profile/okanfenwa-z63g4t/builds/e9333205-8443-4872-bd23-43eb45d23fe2?variant=Endgame%20(Lv%2090)","Mobalytics Chayula Eviscerate Herald Decay Explosions Monk guide, updated Dec 20 2026, checked 2027-01-01"),
 ("https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/DCLPOE-5087/Velvet_Shroud","poe.ninja level 98 Acolyte of Chayula Eviscerate 21M reference, checked 2027-01-01"),
 ("https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/angeltess92-0223/chayulashier","poe.ninja level 96 Acolyte of Chayula Chaos Inoculation Eviscerate, Energy Shield 6265 recharge 783 per second, checked 2027-01-01"),
 ("https://orbwise.org/guides/kali-chaos-flicker?lang=en","Acolyte of Chayula chaos Eviscerate tiers guide Dec 22 2026: low tier 10-20 Divine Agnar from level 80, checked 2027-01-01"),
 ("https://www.poe2wiki.net/wiki/Energy_Shield","PoE2 Wiki Energy Shield recharge: 12.5% per second after 4 second delay, faster start formula, checked 2027-01-01"),
 ("https://poe2db.tw/us/Eviscerate","poe2db Eviscerate gem data, checked 2027-01-01"),
]
have = {s["url"] for s in k["sources"]}
for url,note in SRC:
    if url not in have:
        k["sources"].append({"name":note,"type":"guide","url":url,"use":"Chayula Shield Executioner #34 derived, checked 2027-01-01"})

# Derived shortest-path union from Monk start (SIX node 44683, shared Shadow/Monk start)
# in repo GGG planner data tag 1.0.0; targets verified present in planner nodes.
NODE_IDS = [52980,44343,55276,13411,34136,29479,50469,32701,26598,19880,11472,40270,14658,12253,41017,14262,15671,48773,41873,55995,57970,21537,24825,16460,6772,60505,28050,21280,30047,18882,26786,42250,16484,18923,17118,27078,30323,9005,10201,10364,55342,17248,53960,8975,61196,56045,11604,17088,16387,51741,57821,26034,42805,56838,34324,33366,10944,55193,35696,24070,58397,2334,65091,51707,31765,722,29959,60362,56265,62841,53941,30555,4203,42736,60685,2254,4748,17973,49046,8569,46034,41029,25557,4059,10382,48736,3251,3628,64474,31630,36623,61403,14446,58022,26762,35380,44373,61312,56841,13341,63255,14340,58109,65424,63267,50273,4377,45488,3131,2394,17686,43575,41512,13419,14958,17548,42857,7576,33866,49220,21336,62984,17367]
assert len(NODE_IDS)==123 and len(set(NODE_IDS))==123
# Ascendancy Monk3 exact planner paths: Herald of the Dreamer, Archon (behind Chayula's Gift), Sap of Nightmares
ASC_IDS = [32771,34817,24475,59759,60251,34567,36788,25781]

WIKI="https://www.poe2wiki.net/images/"
SLOT_ICONS={
 "Weapon Set I main sword":{"iconUrl":WIKI+"4/4b/Greentusk_inventory_icon.png","iconSource":"PoE2 Wiki representative One Hand Sword icon; levelling sword base varies"},
 "Weapon Set I second sword":{"iconUrl":WIKI+"4/4b/Greentusk_inventory_icon.png","iconSource":"PoE2 Wiki representative One Hand Sword icon; levelling sword base varies"},
 "Weapon Set II Engage":{"iconUrl":WIKI+"4/4b/Greentusk_inventory_icon.png","iconSource":"PoE2 Wiki file: Greentusk inventory icon.png"},
 "Off hand Weapon Set II Engage":{"iconUrl":WIKI+"4/4b/Greentusk_inventory_icon.png","iconSource":"PoE2 Wiki file: Greentusk inventory icon.png"},
 "Helmet":{"iconUrl":WIKI+"9/94/Ancestral_Mail_inventory_icon.png","iconSource":"PoE2 Wiki representative helmet icon; exact Energy Shield helmet art not in verified set"},
 "Body armour":{"iconUrl":WIKI+"9/94/Ancestral_Mail_inventory_icon.png","iconSource":"PoE2 Wiki representative body armour icon; exact hybrid body armour art not in verified set"},
 "Gloves":{"iconUrl":WIKI+"4/43/Moulded_Mitts_inventory_icon.png","iconSource":"PoE2 Wiki file: Moulded Mitts inventory icon.png (representative gloves)"},
 "Boots":{"iconUrl":WIKI+"0/0c/Bronze_Greaves_inventory_icon.png","iconSource":"PoE2 Wiki file: Bronze Greaves inventory icon.png (representative boots)"},
 "Belt":{"iconUrl":WIKI+"6/69/Plate_Belt_inventory_icon.png","iconSource":"PoE2 Wiki file: Plate Belt inventory icon.png (representative belt)"},
 "Amulet":{"iconUrl":WIKI+"a/a1/Jade_Amulet_inventory_icon.png","iconSource":"PoE2 Wiki file: Jade Amulet inventory icon.png (representative amulet)"},
 "Ring 1":{"iconUrl":WIKI+"3/3e/Iron_Ring_inventory_icon.png","iconSource":"PoE2 Wiki file: Iron Ring inventory icon.png (representative ring)"},
 "Ring 2":{"iconUrl":WIKI+"3/3e/Iron_Ring_inventory_icon.png","iconSource":"PoE2 Wiki file: Iron Ring inventory icon.png (representative ring)"},
 "Charms":{"iconUrl":WIKI+"6/69/Plate_Belt_inventory_icon.png","iconSource":"PoE2 Wiki representative charm slot icon; exact charm art not in verified set"},
 "Jewels":{"iconUrl":WIKI+"a/a1/Jade_Amulet_inventory_icon.png","iconSource":"PoE2 Wiki representative jewel icon; exact jewel art not in verified set"},
}
def gear(slot,name,req,min_stats,why,downside):
    r={"slot":slot,"name":name,"req":req,"status":"RECOMMENDED","minStats":min_stats,"why":why,"downside":downside,
       "price":"Check live trade before buying; no price promised."}
    r.update(SLOT_ICONS[slot]); return r

SWORD_STATS=("Legal rare limit 3 prefixes + 3 suffixes. Prefixes: increased Physical Damage 120% minimum, 150% or higher good; "
 "Adds Physical Damage to Attacks high roll; Adds Chaos Damage to Attacks if cheap. Suffixes: increased Attack Speed 15% minimum, 20% or higher good; "
 "increased Critical Hit Chance 20% minimum, 30% or higher good; +2 to Level of all Melee Skills minimum, +3 or higher good. "
 "Both swords close in damage and speed; dual wield Attack Speed uses the average of both weapons. Upgrade the pair every 10 levels while levelling.")
ROWS=[
 gear("Weapon Set I main sword","Strongest rare One Hand Sword you can equip (main hand); endgame Agnar Vampiric Longsword with Giant's Blood",
  "Levelling sword: check required level, Strength and Dexterity on the listing. Agnar endgame: required level 9, 14 Strength, 11 Dexterity before Giant's Blood triples martial weapon attribute requirements",
  SWORD_STATS,
  "Eviscerate hits with both weapons separately, so two equal swords. Endgame dual Agnar plus Original Sin ring converts all damage to Chaos and Herald of Ice freezes and explodes packs; labelled expensive late tier, low tier guide estimate 10-20 Divine from level 80, prices recheck live, do not promise.",
  "Downside: no physical shield in off hand ever; a shield removes the second Eviscerate weapon hit. Giant's Blood attribute requirements are severe; do not buy Agnar pair before attributes pass."),
 gear("Weapon Set I second sword","Matching rare One Hand Sword (off hand); endgame second Agnar Vampiric Longsword with Giant's Blood",
  "Check required level, Strength and Dexterity on the listing; Giant's Blood triples martial weapon attribute requirements",
  SWORD_STATS,
  "Second separate Eviscerate hit. Match main hand damage and speed closely.",
  "Downside: a slow or weak off hand drags the whole skill down because Attack Speed is averaged."),
 gear("Weapon Set II Engage","Greentusk Sanctuary Sword (main hand, Engage set)","Required level 10, 11 Strength, 15 Dexterity",
  "Damage roll does not matter. Buy any cheap copy; the Parried mechanic is the reason for the pair.",
  "Main-hand Greentusk makes Engage hits count as consuming Parried without removing it, so Engage fills Frenzy Charges without manually pressing Parry.",
  "Downside: never Eviscerate on this set. Lock Engage to Weapon Set II and Eviscerate to Weapon Set I."),
 gear("Off hand Weapon Set II Engage","Greentusk Sanctuary Sword (off hand, Engage set)","Required level 10, 11 Strength, 15 Dexterity",
  "Damage roll does not matter. Buy any cheap copy.",
  "Off-hand Greentusk makes Engage apply Parried on hit. Together one Engage press fills Frenzy Charges.",
  "Downside: both copies required; one Greentusk alone does not run the engine."),
 gear("Helmet","Rare Energy Shield helmet with recharge rate","Buy at your current level; endgame base required level about 65-75, check the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: 300 Energy Shield or higher total on the item; maximum Life +100 or higher while Life and Energy Shield hybrid; one elemental resistance +30% or higher. Recommended: 400 Energy Shield or higher; increased Energy Shield Recharge Rate; two elemental resistances +35% or higher; Chaos Resistance +15% or higher.",
  "Helmet is a big Energy Shield slot and can carry increased Energy Shield Recharge Rate, part of the 50% or higher recharge rate target.",
  "Downside: pure Energy Shield helmet gives no Evasion for Ghost Dance; balance with Evasion on body armour and boots."),
 gear("Body armour","Rare Evasion and Energy Shield body armour with faster recharge start","Buy at your current level; endgame base required level about 65-75, check the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: 350 Energy Shield or higher total on the item; maximum Life +120 or higher while hybrid; Fire Resistance, Cold Resistance and Lightning Resistance from the whole gear set capped at 75% each. Recommended: faster start of Energy Shield Recharge suffix; increased Evasion and Energy Shield 80% or higher; Chaos Resistance +20% or higher; Spirit +30 or higher if a fourth persistent skill is wanted later.",
  "Body armour is the largest Energy Shield slot and rolls faster start of Energy Shield Recharge. Target across gear and tree: 100% or higher faster start, cutting the 4 second recharge delay to about 2 seconds.",
  "Downside: faster start plus high Energy Shield plus resistances is premium; buy Energy Shield and resistances first, faster start second."),
 gear("Gloves","Rare gloves with Melee Skill levels and Energy Shield","Buy at your current level; + to Level of all Melee Skills roll needs a high item level, check the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: +1 to Level of all Melee Skills; maximum Energy Shield; one elemental resistance +30% or higher. Recommended: +2 to Level of all Melee Skills; maximum Life +90 or higher while hybrid; increased Attack Speed 10% or higher; two resistances +30% or higher.",
  "Melee Skill levels raise Eviscerate and Engage damage directly.",
  "Downside: +2 Melee Skill gloves with Energy Shield and resistances are expensive; buy +1 first."),
 gear("Boots","Rare Energy Shield boots with Movement Speed","Buy at your current level; endgame base required level about 65-75, check the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: 200 Energy Shield or higher total on the item; increased Movement Speed 25% or higher; one elemental resistance +30% or higher. Recommended: 250 Energy Shield or higher; increased Movement Speed 30% or higher; maximum Life +100 or higher while hybrid; two resistances +35% or higher.",
  "Movement Speed is map speed between packs; boots carry solid Energy Shield.",
  "Downside: 30% Movement Speed plus high Energy Shield plus two resistances is premium; accept 25% while levelling."),
 gear("Belt","Rare Life, Energy Shield and resistance belt","Buy at your current level",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: maximum Life +120 or higher while hybrid; two elemental resistances +30% or higher; Strength or Dexterity if attributes are short. Recommended: maximum Energy Shield; Chaos Resistance +20% or higher; increased Energy Shield Recharge Rate if the roll is available on the listing.",
  "Belt finishes Life, resistances and attribute requirements cheaply.",
  "Downside: after a late Chaos Inoculation swap maximum Life does nothing; only rebuy the belt after the swap decision, not before."),
 gear("Amulet","Rare amulet with Melee Skill levels, Spirit and Energy Shield","Buy at your current level; + to Level of all Melee Skills roll needs a high item level, check the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: +1 to Level of all Melee Skills; Spirit +20 or higher; one elemental resistance +25% or higher. Recommended: +2 or +3 to Level of all Melee Skills; maximum Energy Shield; increased Energy Shield; Chaos Resistance +15% or higher; Strength or Dexterity if short.",
  "Amulet carries Melee Skill levels plus Spirit for the 90 Spirit persistent setup plus Energy Shield scaling.",
  "Downside: every wanted stat on one amulet is expensive; buy Melee levels plus Spirit first."),
 gear("Ring 1","Rare ring with added Chaos Damage, Energy Shield and resistances; endgame Original Sin late tier","Buy at your current level; Original Sin check required level and live price on the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: Adds Chaos Damage to Attacks or Adds Physical Damage to Attacks; maximum Energy Shield or maximum Life +70 or higher while hybrid; one elemental resistance +30% or higher. Recommended: high Adds Chaos Damage to Attacks roll; two resistances +30% or higher; Chaos Resistance +20% or higher. Original Sin endgame: converts all damage to Chaos, expensive late tier only, price recheck live.",
  "Flat added damage is multiplied by both swords hitting separately. Original Sin is the chaos conversion key for the dual Agnar Herald of Ice endgame.",
  "Downside: do not buy Original Sin early; the simple version works without it and prices move."),
 gear("Ring 2","Rare ring with added Chaos Damage, Energy Shield and resistances","Buy at your current level",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: Adds Chaos Damage to Attacks or Adds Physical Damage to Attacks; maximum Energy Shield or maximum Life +70 or higher while hybrid; Chaos Resistance +15% or higher or one elemental resistance +30% or higher. Recommended: high added damage roll; two resistances +30% or higher; Strength or Dexterity if short.",
  "Second ring finishes resistance caps and attribute requirements.",
  "Downside: do not sacrifice Strength and Dexterity requirements for damage; unequippable swords do zero damage."),
 gear("Charms","Thawing Charm and Stone Charm","Check required level on each charm listing",
  "Minimum: Thawing Charm for Freeze immunity window; Stone Charm for Stun protection window, important before any Chaos Inoculation swap. Recommended: add a third charm for Bleeding or Poison if belt charm slots allow; Bleeding and Poison bypass Energy Shield while hybrid.",
  "Freeze and Stun break the Engage into Eviscerate rhythm and interrupt Convalescence.",
  "Downside: charm charges are limited; safety window, not permanent immunity."),
 gear("Jewels","Rare jewels with Chaos Damage, Energy Shield and recharge","Check required level on each jewel listing",
  "Minimum per jewel: increased Chaos Damage or maximum Energy Shield plus a resistance or attribute. Recommended: increased Chaos Damage, maximum Energy Shield, faster start of Energy Shield Recharge or increased Energy Shield Recharge Rate, and increased Freeze Buildup for the late Herald of Ice tier.",
  "Jewels push the 100% faster start and 50% recharge rate targets without breaking gear slots.",
  "Downside: perfect four-stat jewels are chase items; buy two useful stats first."),
]
for i,r in enumerate(ROWS,1):
    r2={"order":i}; r2.update(r); ROWS[i-1]=r2

def stage(name,levels,note,rows): return {"stage":name,"levels":levels,"note":note,"rows":rows}
def srow(slot,name,req,min_stats):
    r={"slot":slot,"name":name,"req":req,"status":"CHECKPOINT","minStats":min_stats}
    r.update(SLOT_ICONS[slot]); return r
GP_STAGES=[
 stage("Stage 1-40 · Sword levelling","1-40","Buy a sword from Renly with Clearfell gold or stash a sword plus Bloodied Blade and Engage from another character. Monk starts with a quarterstaff. Pack test with Sword Slash and Bloodied Blade; Eviscerate is not available yet.",[
  srow("Weapon Set I main sword","Best rare One Hand Sword you can equip","Check required level, Strength and Dexterity on the listing","Highest physical damage per second you can afford; upgrade every 10 levels. Attribute nodes mostly Strength, some Dexterity."),
  srow("Weapon Set I second sword","Matching rare One Hand Sword","Check required level, Strength and Dexterity on the listing","Close in damage and speed to the main hand."),
  srow("Weapon Set II Engage","Greentusk Sanctuary Sword x2 from level 10","Required level 10, 11 Strength, 15 Dexterity","Any cheap copies; Parried mechanic only."),
  srow("Body armour","Rare Evasion and Energy Shield body armour","Buy at your current level","Maximum Life, Energy Shield, resistances toward 75% caps."),
  srow("Boots","Rare boots with Movement Speed","Buy at your current level","Increased Movement Speed 20% or higher while levelling, maximum Life, one resistance."),
 ]),
 stage("Stage 41 · Eviscerate starts","41","Pack test: 1 Engage + 1 Eviscerate clears a normal pack, Decay explosions chain the rest. Three Eviscerate presses for one pack means swords, tree or gear are too weak; fix before pushing tier. Squishy until Life, resistances and third ascendancy.",[
  srow("Weapon Set I main sword","Best rare One Hand Sword you can equip at level 41","Check required level, Strength and Dexterity on the listing","Highest physical damage per second you can afford; increased Physical Damage and increased Attack Speed first."),
  srow("Weapon Set I second sword","Matching rare One Hand Sword","Check required level, Strength and Dexterity on the listing","Close in damage and speed; both weapons hit separately."),
  srow("Weapon Set II Engage","Greentusk Sanctuary Sword x2","Required level 10, 11 Strength, 15 Dexterity","Keep the same pair forever."),
  srow("Helmet","Rare Energy Shield helmet","Buy at your current level","Energy Shield, maximum Life, one resistance; recharge rate roll if cheap."),
  srow("Body armour","Rare Evasion and Energy Shield body armour","Buy at your current level","350 Energy Shield target later; now maximum Life and resistances capped toward 75%."),
 ]),
 stage("Stage 60 · Early maps, recharge targets","60","Check recharge numbers on the character panel: faster start of Energy Shield Recharge toward 100% (delay about 2 seconds), increased Energy Shield Recharge Rate toward 50%. Base recharge is 12.5% per second after a 4 second delay. Convalescence emergency test: shield almost gone, press it, recharge must start instantly and not be interrupted.",[
  srow("Weapon Set I main sword","Rare One Hand Sword upgrade","Check listing","Increased Physical Damage 120% or higher, increased Attack Speed 15% or higher, + to Level of all Melee Skills if affordable."),
  srow("Weapon Set I second sword","Matching rare One Hand Sword","Check listing","Match main hand damage and speed."),
  srow("Weapon Set II Engage","Greentusk Sanctuary Sword x2","Required level 10, 11 Strength, 15 Dexterity","Keep the same pair."),
  srow("Body armour","Rare Evasion and Energy Shield body armour with faster start of Energy Shield Recharge","Buy at your current level","350 Energy Shield or higher, faster start suffix, resistances capped at 75% from the whole set."),
  srow("Amulet","Rare amulet with Melee Skill levels and Spirit","Check listing","90 Spirit persistent setup: Convalescence 30, Ghost Dance 30, Wind Dancer 30."),
 ]),
 stage("Stage 80 · Agnar late tier opens","80","Expensive late tier, not the starting point: dual Agnar with Giant's Blood plus Original Sin plus Herald of Ice. Guide low tier estimate 10-20 Divine from level 80; prices recheck live, do not promise. Only swap after Giant's Blood attributes pass and GPU temperature test with Herald explosions.",[
  srow("Weapon Set I main sword","Agnar Vampiric Longsword with Giant's Blood","Required level 9, 14 Strength, 11 Dexterity before Giant's Blood triples martial weapon attribute requirements","Top added Cold Damage per level roll first; check live price and listing age."),
  srow("Weapon Set I second sword","Second Agnar Vampiric Longsword with Giant's Blood","Giant's Blood triples martial weapon attribute requirements","Match quality and added Cold roll; both swords hit separately."),
  srow("Ring 1","Original Sin ring, chaos conversion","Check required level and live price","Converts all damage to Chaos for Herald of Ice freeze explosions; expensive late tier only."),
  srow("Weapon Set II Engage","Greentusk Sanctuary Sword x2","Required level 10, 11 Strength, 15 Dexterity","Keep the same pair."),
 ]),
 stage("Stage late · Chaos Inoculation only after Energy Shield target","90","Chaos Inoculation ONLY after 4,500-5,000 or higher Energy Shield with faster recharge and stun protection. Before that Life and Energy Shield hybrid is safer. Ladder Acolyte examples reach 6,265 to 12,120 Energy Shield; that is endgame gear, not a starting promise.",[
  srow("Body armour","High Energy Shield body armour, faster start of Energy Shield Recharge","Check listing","Energy Shield total across gear 4,500-5,000 or higher before Chaos Inoculation; stun threshold from passives and charms."),
  srow("Helmet","High Energy Shield helmet, increased Energy Shield Recharge Rate","Check listing","400 Energy Shield or higher target."),
  srow("Boots","High Energy Shield boots, Movement Speed 30% or higher","Check listing","250 Energy Shield or higher target."),
 ]),
]

detail={
 "basis":"original-derived",
 "confidence":"medium: Herald Decay Eviscerate core sourced from Mobalytics guide and poe.ninja Acolyte examples; fast Energy Shield recharge mix derived for Jack and untested in Jack hands",
 "verification":"Researched 2027-01-01: Mobalytics Chayula Eviscerate guide updated Dec 20 2026, poe.ninja Acolyte of Chayula Eviscerate examples, Acolyte chaos tiers guide Dec 22 2026, PoE2 Wiki Energy Shield recharge. Tree derived from repo GGG planner data tag 1.0.0 fetched 2026-12-25; game patch 1.0.1 gap labelled. Simple 2-button version Jack approved 2027-01-01, not the 1000-Divine Chaos Inoculation version as starting point.",
 "sources":[{"creator":"checked 2027-01-01","title":n,"url":u} for u,n in SRC],
 "leveling":[
  "Level 1-40: Sword Slash plus Bloodied Blade plus Engage plus Rending Dash. Monk starts with a quarterstaff; buy a sword from Renly with Clearfell gold or stash a sword plus Bloodied Blade and Engage from another character. Attribute nodes mostly Strength, some Dexterity; high Strength and Dexterity requirements are the Monk pain point.",
  "Level 41: Eviscerate starts (gem level 11, character level 41, 41 Strength, 41 Dexterity). Engage on Greentusk pair Weapon Set II, Eviscerate on sword pair Weapon Set I.",
  "Pack test every stage: 1 Engage + 1 Eviscerate clears a normal pack, Herald of Chayula Decay explosions chain the rest. Three Eviscerate presses for one pack means fix swords, tree or gear before pushing tier.",
  "Squishy until Life, resistances and third ascendancy. Life and Energy Shield hybrid first; Chaos Inoculation only after 4,500-5,000 or higher Energy Shield with faster recharge and stun protection.",
  "Endgame dual Agnar Giant's Blood plus Original Sin plus Herald of Ice is an expensive late tier from about level 80, guide low tier estimate 10-20 Divine, prices recheck live, do not promise."],
 "ascendancyOrder":[
  "1. Herald of the Dreamer (Herald of Chayula Decay explosions on killing blows)",
  "2. Archon of Chayula (boss burst, 20% more Physical and Chaos Damage; LOCKED until endgame Breach quest, label: not campaign power)",
  "3. Sap of Nightmares (leech recovers based on Chaos Damage as well as Physical Damage)",
  "4. Chayula's Gift (+10% maximum Chaos Resistance, 20% Physical Damage taken as Chaos Damage, Chaos Resistance doubled)",
  "Guide variant order note: Mobalytics guide lists Chaos Damage, Herald of the Dreamer, Archon of Chayula, Sap of Nightmares, Chayula's Gift small-node pathing; planner path to Archon passes through Chayula's Gift, so take Gift when points allow and Archon after its quest unlocks."],
 "passivePriorities":[
  "Monk start (shared SIX start node 44683): Frenetic, Fervour (+1 Maximum Frenzy Charges), Short Temper (Rage source for Rageforged II), Savagery.",
  "Energy Shield recharge: Rapid Recharge, Convalescence notable, Shimmering, Spectral Ward, Subterfuge Mask; target 100% or higher faster start of Energy Shield Recharge and 50% or higher increased Energy Shield Recharge Rate across tree, gear and jewels.",
  "Defence: Enhanced Reflexes, Mindful Awareness, Evasion plus Energy Shield hybrid gear, Ghost Dance and Wind Dancer.",
  "Damage: Throatseeker, Moment of Truth, Cross Strike, Blade Flurry, Heavy Weaponry, Wither Away for Withered scaling.",
  "Attributes: Strength and Dexterity nodes as needed; sword and gem requirements checked before buying.",
  "Derived allocation: 123 points shortest-path union from Monk start in repo GGG planner data tag 1.0.0, game patch 1.0.1 gap labelled. Not copied from a guide author."],
 "keyUniques":[
  "Greentusk Sanctuary Sword x2 (required level 10, 11 Strength, 15 Dexterity): Engage charge engine, damage roll does not matter.",
  "Agnar Vampiric Longsword x2 endgame with Giant's Blood: expensive late tier, only after attributes pass.",
  "Original Sin ring endgame: converts all damage to Chaos for Herald of Ice freeze explosions, expensive late tier, price recheck live.",
  "No physical shield off-hand: Eviscerate hits with both weapons, a shield removes the second weapon hit. Shield in this build name means Energy Shield recharge."],
 "rotation":[
  "Maps, 2 buttons: Engage (Weapon Set II Greentusk pair fills Frenzy Charges and Rage) then Eviscerate (Weapon Set I sword pair spends charges; both swords hit separately; Herald of Chayula Decay explosions chain kills).",
  "Boss optional: War Banner first, Engage to maximum charges, Archon of Chayula at 100 Glory when unlocked, Eviscerate. Never Eviscerate a boss with 1 charge.",
  "Convalescence emergency only: press when Energy Shield is almost gone; recharge starts instantly and cannot be interrupted for its duration. Not in normal rotation.",
  "Always on, never press in rotation: Herald of Chayula (ascendancy), Ghost Dance, Wind Dancer, Into the Breach if taken. Persistent Spirit: Convalescence 30 + Ghost Dance 30 + Wind Dancer 30 = 90 Spirit.",
  "Lock Eviscerate to Weapon Set I and Engage to Weapon Set II so weapon swapping is automatic."],
 "defenses":[
  "Fast Energy Shield recharge: base recharge 12.5% of maximum Energy Shield per second after a 4 second delay; target 100% or higher faster start of Energy Shield Recharge (delay about 2 seconds) and 50% or higher increased Energy Shield Recharge Rate.",
  "Convalescence 30 Spirit emergency recharge, Ghost Dance 30 Spirit Ghost Shrouds recover Energy Shield based on Evasion when hit, Wind Dancer 30 Spirit Evasion stages and Gale Force knockback. Total 90 Spirit.",
  "Life and Energy Shield hybrid first. Chaos Inoculation ONLY after 4,500-5,000 or higher Energy Shield with faster recharge and stun protection; labelled late swap, not starting point.",
  "Chayula's Gift: 20% Physical Damage taken as Chaos Damage, Chaos Resistance doubled, +10% maximum Chaos Resistance. Sap of Nightmares leech from Chaos Damage.",
  "Fire, Cold and Lightning Resistance capped at 75% from the whole gear set. Thawing Charm and Stone Charm for Freeze and Stun windows; Bleeding and Poison bypass Energy Shield while hybrid.",
  "Downside: evasive, not naturally tanky. One big Physical hit through Evasion and Deflection can kill; squishy until third ascendancy. Tank score 4/5 is endgame with recharge targets met, untested by Jack."],
 "budgetUpgrades":[
  "Buy order: 1) Greentusk pair. 2) Levelling sword pair upgrades every 10 levels. 3) Boots Movement Speed and Life. 4) Body armour Energy Shield and resistances. 5) Helmet Energy Shield and recharge rate. 6) Gloves and amulet +1 to Level of all Melee Skills, amulet Spirit. 7) Rings added Chaos Damage and resistances. 8) Faster start of Energy Shield Recharge body armour and jewels. 9) Sword pair with +2 to Level of all Melee Skills. 10) Late tier dual Agnar plus Original Sin only after attributes, currency and GPU test.",
  "Skip early: Chaos Inoculation before 4,500-5,000 Energy Shield, Original Sin, dual Agnar Giant's Blood, physical shield off-hand, extra buttons beyond War Banner and Archon on bosses.",
  "Check live trade before every buy; no prices promised. Agnar and Original Sin prices recheck live."],
 "endgameScaling":[
  "Scores labelled endgame and untested by Jack: Map 5/5, Boss 5/5, Tank 4/5 with recharge targets and Archon unlocked. Campaign and early maps are lower; Archon is locked until endgame Breach quest.",
  "Eviscerate gem level and 20% quality, + to Level of all Melee Skills on swords, gloves and amulet, Chaos Damage scaling, Withered from Withering Touch.",
  "Dual Agnar Giant's Blood plus Original Sin plus Herald of Ice chaos freeze explosions, expensive late tier from about level 80.",
  "Energy Shield pool and recharge scaling; ladder Acolyte examples 6,265 to 12,120 Energy Shield with recharge 783 to 2,140 per second are endgame references, not promises.",
  "Execute III later stage only with a reliable Low Life or Chaos Inoculation setup checked in game; otherwise keep the fifth support slot flexible."],
 "mappingTips":[
  "Engage into the pack, Eviscerate once, Decay explosions chain, move. Killing blows add Eviscerate strikes and extend the skill.",
  "Pack test every stage: 1 Engage + 1 Eviscerate per normal pack.",
  "GPU downside for GTX 1660 SUPER: Decay and Herald explosions are heavier than Twin Messer physical crit. Check temperature and frames per second in dense maps before the Herald of Ice late tier; lower effect settings if hot."],
 "bossingTips":[
  "War Banner, Engage to maximum charges, Archon of Chayula at 100 Glory when unlocked, Eviscerate. Never Eviscerate a boss with 1 charge.",
  "Archon locked until endgame Breach quest; boss score before unlock is lower and must be measured.",
  "Convalescence is the emergency shield button; save it for almost-empty Energy Shield, it cannot be used at full Energy Shield."],
 "gaps":[
  "Fast Energy Shield recharge mix derived for Jack from sourced Herald Decay core; exact mix untested in Jack hands. Map 5/5, Boss 5/5, Tank 4/5 are endgame labels, not campaign promises.",
  "Passive tree derived shortest-path union from Monk start in repo GGG planner data tag 1.0.0 (fetched 2026-12-25); game patch 1.0.1 gap labelled. Node names verified present in planner data.",
  "Archon of Chayula locked until endgame Breach quest. Ascendancy order follows Jack approved guide order with variant note; planner path to Archon passes Chayula's Gift.",
  "Spirit: Convalescence 30 + Ghost Dance 30 + Wind Dancer 30 = 90 Spirit. Gem levels limited by Strength, Dexterity and Intelligence; keep persistent gem levels where attributes pass, do not chase gem level 20 blindly.",
  "Prices not checked for this page; Agnar low tier 10-20 Divine is a Dec 22 2026 guide estimate, recheck live trade with listing age before buying.",
  "Pack kill, boss kill, GPU temperature, recharge delay and death rate are test checkpoints, not promised results."],
 "roadmapStageSkills":["Sword Slash","Sword Slash","Sword Slash","Eviscerate","Eviscerate","Eviscerate","Eviscerate","Eviscerate"],
 "gemLinks":[
  {"skill":"Eviscerate","supports":["Close Combat II","Heightened Charges","Chaos Attunement","Withering Touch","Rageforged II","Execute III"],
   "notes":"MAIN DAMAGE, Weapon Set I sword pair, both swords hit separately. Six support slots shown like the in-game skill menu. Rageforged II spends Rage; Rage III on Engage plus Short Temper passive are the Rage sources. Execute III is the later stage support; use it only with a reliable Low Life or Chaos Inoculation setup checked in game. Eviscerate needs at least 1 Frenzy Charge; 20% quality gives 4 strikes per charge consumed."},
  {"skill":"Engage","supports":["Charge Profusion II","Ancestral Call II","Rapid Attacks II","Rage III"],
   "notes":"CHARGE ENGINE, Weapon Set II Greentusk pair. Four support slots in the simple version. Gem level 16 stop point for 3 Frenzy Charges. Rage III feeds Rageforged II on Eviscerate."},
  {"skill":"Herald of Chayula","supports":[],"notes":"Ascendancy Herald of the Dreamer. Attack hits inflict Decay, killing blows explode in Chaos Damage and chain packs. No Spirit reservation from ascendancy."},
  {"skill":"Convalescence","supports":[],"notes":"Emergency only, 30 Spirit. Press when Energy Shield almost gone; recharge starts instantly and cannot be interrupted for its duration. Cannot be used at full Energy Shield."},
  {"skill":"Ghost Dance","supports":[],"notes":"Always on, 30 Spirit. Ghost Shrouds recover Energy Shield based on Evasion when hit. Keep gem level where Dexterity and Intelligence pass."},
  {"skill":"Wind Dancer","supports":[],"notes":"Always on, 30 Spirit. Evasion stages and Gale Force knockback when hit. Keep gem level where Dexterity passes, do not chase gem level 20 blindly."},
  {"skill":"War Banner","supports":[],"notes":"Boss optional. Place before Engage and Eviscerate on bosses."},
  {"skill":"Archon of Chayula","supports":[],"notes":"Boss burst when unlocked after endgame Breach quest. At 100 Glory, 20% more Physical and Chaos Damage. Locked during campaign."},
  {"skill":"Sword Slash","supports":[],"notes":"Levelling level 1-40 only, replaced by Eviscerate at level 41."},
  {"skill":"Bloodied Blade","supports":[],"notes":"Levelling level 1-40 only, with Engage and Rending Dash."},
  {"skill":"Rending Dash","supports":[],"notes":"Movement and escape, levelling and maps. Not core damage rotation."}],
 "gearBySlot":[dict({"slot":r["slot"],"priorities":r["why"],"budgetOption":r["name"]+" — "+r["req"],"endgameOption":r["minStats"],"iconUrl":r["iconUrl"],"iconSource":r["iconSource"]}) for r in ROWS],
 "gemPickOrderBasis":"derived","gemPickOrderConfidence":"medium, derived from Mobalytics guide order and ladder links; exact campaign drop order untested",
 "gemPickOrderGaps":["Exact uncut gem drop order in campaign not verified; pick by tier availability.","Support tier availability by character level must be checked in game before spending."],
 "gemPickOrder":[
  {"order":1,"when":"Level 1-40","gemType":"skill","pick":"Sword Slash","why":"Levelling damage until Eviscerate"},
  {"order":2,"when":"Level 1-40","gemType":"skill","pick":"Bloodied Blade","why":"Levelling damage with Engage"},
  {"order":3,"when":"Before level 41","gemType":"skill","pick":"Engage","why":"Frenzy Charge engine with Greentusk pair, gem level 16 stop"},
  {"order":4,"when":"Level 1-40","gemType":"skill","pick":"Rending Dash","why":"Movement and escape"},
  {"order":5,"when":"Level 41","gemType":"skill","pick":"Eviscerate","why":"Main damage from character level 41"},
  {"order":6,"when":"When Spirit allows","gemType":"spirit","pick":"Ghost Dance","why":"30 Spirit Energy Shield recovery on hit"},
  {"order":7,"when":"When Spirit allows","gemType":"spirit","pick":"Wind Dancer","why":"30 Spirit Evasion and knockback"},
  {"order":8,"when":"When Spirit allows","gemType":"spirit","pick":"Convalescence","why":"30 Spirit emergency Energy Shield recharge"},
  {"order":9,"when":"Support tier available","gemType":"support","pick":"Close Combat II","why":"Eviscerate melee damage","forSkill":"Eviscerate"},
  {"order":10,"when":"Support tier available","gemType":"support","pick":"Heightened Charges","why":"Eviscerate charge payoff","forSkill":"Eviscerate"},
  {"order":11,"when":"Support tier available","gemType":"support","pick":"Chaos Attunement","why":"Eviscerate extra Chaos Damage","forSkill":"Eviscerate"},
  {"order":12,"when":"Support tier available","gemType":"support","pick":"Withering Touch","why":"Eviscerate Withered scaling","forSkill":"Eviscerate"},
  {"order":13,"when":"Support tier available","gemType":"support","pick":"Rage III","why":"Engage Rage source for Rageforged II","forSkill":"Engage"},
  {"order":14,"when":"After Rage III","gemType":"support","pick":"Rageforged II","why":"Eviscerate spends Rage for more damage","forSkill":"Eviscerate"},
  {"order":15,"when":"Support tier available","gemType":"support","pick":"Charge Profusion II","why":"Engage Frenzy Charge generation","forSkill":"Engage"},
  {"order":16,"when":"Support tier available","gemType":"support","pick":"Ancestral Call II","why":"Engage extra strikes","forSkill":"Engage"},
  {"order":17,"when":"Support tier available","gemType":"support","pick":"Rapid Attacks II","why":"Engage speed","forSkill":"Engage"},
  {"order":18,"when":"Boss stage","gemType":"skill","pick":"War Banner","why":"Boss optional damage banner"},
  {"order":19,"when":"Late stage","gemType":"support","pick":"Execute III","why":"Later Eviscerate support, only with reliable Low Life or Chaos Inoculation setup checked","forSkill":"Eviscerate"},
  {"order":20,"when":"When sockets allow","gemType":"jeweller","pick":"Greater Jeweller's Orb","why":"Open Eviscerate and Engage support slots first","forSkill":"Eviscerate"}],
 "treeAllocation":{"class":"Monk","ascendancy":"Monk3","ascendancyName":"Acolyte of Chayula",
  "nodeIds":NODE_IDS,"points":123,"ascendancyNodeIds":ASC_IDS,"ascendancyPoints":8,
  "coreNodeIds":NODE_IDS[:85],"corePoints":85,
  "stages":{"leveling":NODE_IDS[:55],"core":NODE_IDS[:85],"earlyMaps":NODE_IDS[:105],"endgame":NODE_IDS},
  "basis":"derived-from-priorities","confidence":"medium, derived and untested in Jack hands",
  "source":"Repo GGG official poe2-skilltree-export tag 1.0.0 commit 73854d1d3484e99dac5a4f82f3b6e0ab9ee45c18 fetched 2026-12-25; game patch 1.0.1 gap labelled",
  "gaps":["Derived shortest-path union from Monk start (SIX node 44683), not an exact poe.ninja Acolyte tree copy.","Planner tree 1.0.0 versus game 1.0.1; verify node names in game before refunding.","Archon of Chayula locked until endgame Breach quest."],
  "attributeNote":"Strength and Dexterity are the Monk pain point; attribute nodes mostly Strength, some Dexterity. Check sword and gem requirements before buying; Giant's Blood triples martial weapon attribute requirements in the late tier.",
  "note":"Monk start node 44683 excluded from nodeIds following existing site convention. Targets: Frenetic, Fervour, Short Temper, Spectral Ward, Subterfuge Mask, Enhanced Reflexes, Throatseeker, Shimmering, Rapid Recharge, Convalescence, Wither Away, Savagery, Cross Strike, Blade Flurry, Heavy Weaponry, Moment of Truth, Mindful Awareness.",
  "targets":[{"name":n,"id":i,"role":"core","why":n+" derived target, verify tooltip in game; planner 1.0.0, game 1.0.1"} for n,i in [
    ("Frenetic",40270),("Fervour",21537),("Short Temper",10201),("Spectral Ward",34324),("Subterfuge Mask",55193),
    ("Enhanced Reflexes",51707),("Throatseeker",56265),("Shimmering",53941),("Rapid Recharge",17973),("Convalescence",36623),
    ("Wither Away",44373),("Savagery",63255),("Cross Strike",45488),("Blade Flurry",2394),("Heavy Weaponry",41512),
    ("Moment of Truth",17548),("Mindful Awareness",62984)]],
  "ascendancyTargets":[{"name":"Herald of the Dreamer","id":34817,"why":"1. Herald of the Dreamer, Decay explosions"},
   {"name":"Archon of Chayula","id":34567,"why":"2. Archon of Chayula boss burst, locked until endgame Breach quest"},
   {"name":"Sap of Nightmares","id":25781,"why":"3. Sap of Nightmares, leech from Chaos Damage"},
   {"name":"Chayula's Gift","id":59759,"why":"4. Chayula's Gift, Physical taken as Chaos, Chaos Resistance doubled; planner path to Archon passes here"}]},
 "skillBar":{"basis":"suggested","note":"SUGGESTED keybinds, not official, rebind freely. Normal mapping 2 buttons: Engage, Eviscerate. Boss optional War Banner and Archon. Convalescence emergency only. Ghost Dance and Wind Dancer always on.",
  "slots":[
   {"key":"LMB","skill":"Move","use":"Movement","stage":"Always"},
   {"key":"Q","skill":"Engage","use":"Fill Frenzy Charges and Rage, Weapon Set II","stage":"Every pack"},
   {"key":"RMB","skill":"Eviscerate","use":"Main damage, spend charges, Weapon Set I","stage":"Every pack"},
   {"key":"W","skill":"War Banner","use":"Boss optional","stage":"Boss"},
   {"key":"E","skill":"Archon of Chayula","use":"Boss burst at 100 Glory, locked until endgame quest","stage":"Boss endgame"},
   {"key":"R","skill":"Convalescence","use":"Emergency Energy Shield recharge only","stage":"Emergency"},
   {"key":"Space","skill":"Rending Dash","use":"Movement and escape","stage":"Optional"},
   {"key":"Aura","skill":"Ghost Dance","use":"Always on, 30 Spirit","stage":"Always on"},
   {"key":"Aura","skill":"Wind Dancer","use":"Always on, 30 Spirit","stage":"Always on"}]},
 "gemLevelGuide":[
  {"skill":"Eviscerate","priority":"1 highest","action":"Level as attributes allow, quality 20%","target":"Highest level Strength and Dexterity pass; gem level 19 needs character level 84, 80 Strength, 80 Dexterity; gem level 20 needs character level 90, 86 Strength, 86 Dexterity","requirement":"Gem level 11 character level 41, 41 Strength, 41 Dexterity","quality":"20%","why":"Main damage; 20% quality gives 4 strikes per Frenzy Charge consumed"},
  {"skill":"Engage","priority":"2 stop at 16","action":"Level to 16 then stop","target":"16","requirement":"Check Strength and Dexterity on gem tooltip","quality":"Later","why":"3 Frenzy Charges from gem level 16"},
  {"skill":"Convalescence","priority":"3 emergency","action":"Keep gem level where attributes pass","target":"Moderate level","requirement":"Check gem tooltip; 30 Spirit","quality":"Later","why":"Emergency Energy Shield recharge"},
  {"skill":"Ghost Dance","priority":"3 careful","action":"Keep gem level moderate","target":"Moderate level","requirement":"Dexterity and Intelligence, check gem tooltip; 30 Spirit","quality":"Later","why":"Energy Shield recovery on hit"},
  {"skill":"Wind Dancer","priority":"3 careful","action":"Keep gem level where Dexterity passes","target":"Moderate level","requirement":"High levels need very high Dexterity, check gem tooltip; 30 Spirit","quality":"Later","why":"Evasion and knockback"},
  {"skill":"War Banner","priority":"4 boss","action":"Keep gem level where attributes pass","target":"Moderate level","requirement":"Check gem tooltip","quality":"Later","why":"Boss optional"},
  {"skill":"Herald of Chayula","priority":"ascendancy","action":"No gem to level, ascendancy skill","target":"Herald of the Dreamer notable","requirement":"Ascendancy points","quality":"Not applicable","why":"Decay explosions"},
  {"skill":"Archon of Chayula","priority":"ascendancy locked","action":"No gem to level, ascendancy skill locked until endgame Breach quest","target":"Archon notable after quest","requirement":"Ascendancy points plus endgame quest","quality":"Not applicable","why":"Boss burst"},
  {"skill":"Sword Slash","priority":"levelling","action":"Level while levelling only","target":"Replace at level 41","requirement":"Check gem tooltip","quality":"Later","why":"Levelling damage"},
  {"skill":"Bloodied Blade","priority":"levelling","action":"Level while levelling only","target":"Replace at level 41","requirement":"Check gem tooltip","quality":"Later","why":"Levelling damage"},
  {"skill":"Rending Dash","priority":"5 optional","action":"Keep gem level where attributes pass","target":"Moderate level","requirement":"Check gem tooltip","quality":"Later","why":"Movement and escape"}],
 "gemLevelNote":"Gem level max 20 base; attribute rule: a lower gem level that you can equip beats a higher gem level that breaks Strength, Dexterity or Intelligence. Cut the gem level before buying attribute gear.",
 "gameplaySteps":{"note":"2 buttons normal mapping. Scores Map 5/5 Boss 5/5 Tank 4/5 are endgame labels untested by Jack. Decay and Herald explosions heavier on GTX 1660 SUPER; check temperature in dense maps.",
  "play":[
   {"id":"pack","title":"Pack — Engage, Eviscerate, Decay chain","tag":"Every pack","skills":["Engage","Eviscerate"],"steps":["Engage into the pack on Weapon Set II Greentusk pair; Frenzy Charges and Rage fill.","Eviscerate on Weapon Set I sword pair; both swords hit separately, Decay explosions chain kills and extend Eviscerate.","Move to next pack. One Engage plus one Eviscerate per normal pack is the pass test."]},
   {"id":"boss","title":"Boss — War Banner, Engage, Archon, Eviscerate","tag":"Boss","skills":["War Banner","Engage","Archon of Chayula","Eviscerate"],"steps":["War Banner first.","Engage to maximum charges; never Eviscerate a boss with 1 charge.","Archon of Chayula at 100 Glory when unlocked, then Eviscerate. Archon locked until endgame Breach quest."]},
   {"id":"shield","title":"Shield emergency — Convalescence","tag":"Emergency","skills":["Convalescence"],"steps":["Energy Shield almost gone: press Convalescence, recharge starts instantly and cannot be interrupted.","Dodge out, let recharge finish, re-enter with Engage.","Check targets: 100% or higher faster start (delay about 2 seconds), 50% or higher recharge rate."]},
   {"id":"escape","title":"Escape — Rending Dash out","tag":"Optional","skills":["Rending Dash"],"steps":["Rending Dash out of ground effects or a bad pack.","Re-enter with Engage when safe."]}]},
 "stepByStepNote":"Checkpoints are tests, not promises. Stop and fix gear if a checkpoint fails.",
 "stepByStepGuide":[
  {"stage":"Stage 1-40 · Sword levelling","levels":"1-40","goal":"Reach Eviscerate","gear":["Sword pair upgrades every 10 levels","Greentusk pair from level 10"],"tree":["Monk start toward Frenetic, attribute nodes mostly Strength"],"gems":["Sword Slash","Bloodied Blade","Engage","Rending Dash"],"play":["Sword skills clear packs, Engage fills charges"],"ascendancy":["Herald of the Dreamer first when trial done"],"campaign":["Buy sword from Renly or stash from another character"],"rotation":["Bloodied Blade, Engage, Sword Slash"],"extras":["Ghost Dance and Wind Dancer when Spirit allows"],"buyOrder":["Greentusk pair","Sword pair","Boots Movement Speed"]},
  {"stage":"Stage 41 · Eviscerate starts","levels":"41","goal":"First pack test","gear":["Best sword pair at level 41","Energy Shield helmet and body armour"],"tree":["Fervour, Short Temper, Spectral Ward area"],"gems":["Eviscerate","Engage","Convalescence when Spirit allows"],"play":["1 Engage + 1 Eviscerate per normal pack pass test"],"ascendancy":["Herald of the Dreamer Decay explosions"],"campaign":["Squishy until Life, resistances and third ascendancy"],"rotation":["Engage then Eviscerate"],"extras":["War Banner bosses"],"buyOrder":["Sword pair","Body armour Energy Shield and resistances"]},
  {"stage":"Stage 60 · Early maps recharge","levels":"60","goal":"Recharge targets","gear":["Faster start of Energy Shield Recharge body armour","Amulet Melee levels and Spirit"],"tree":["Rapid Recharge, Convalescence notable, Shimmering"],"gems":["90 Spirit persistent setup complete"],"play":["Pack test, Convalescence emergency test, GPU temperature test"],"ascendancy":["Sap of Nightmares leech"],"campaign":["Resistances capped 75%, Chaos Resistance up"],"rotation":["2 buttons maps, War Banner bosses"],"extras":["Check recharge delay about 2 seconds at 100% faster start"],"buyOrder":["Faster start gear and jewels","Gloves and amulet Melee levels"]},
  {"stage":"Stage 80 · Agnar late tier","levels":"80","goal":"Expensive late tier decision","gear":["Dual Agnar Giant's Blood","Original Sin ring"],"tree":["Finish derived allocation"],"gems":["Herald of Ice late tier"],"play":["GPU temperature test with Herald explosions before committing"],"ascendancy":["Archon after endgame Breach quest unlock"],"campaign":["Prices recheck live, 10-20 Divine guide estimate not promised"],"rotation":["Engage then Eviscerate, Archon bosses"],"extras":["Skip late tier if attributes or currency not ready"],"buyOrder":["Attributes first","Agnar pair","Original Sin last"]},
  {"stage":"Stage late · Chaos Inoculation check","levels":"90","goal":"Only after Energy Shield target","gear":["Energy Shield total 4,500-5,000 or higher","Stun protection"],"tree":["123 point derived allocation complete"],"gems":["Execute III late support check"],"play":["Boss kill time measure, death rate measure"],"ascendancy":["Chayula's Gift and Archon complete"],"campaign":["Chaos Inoculation is a late swap, not starting point"],"rotation":["2 buttons maps, War Banner and Archon bosses, Convalescence emergency"],"extras":["Scores Map 5/5 Boss 5/5 Tank 4/5 endgame untested by Jack"],"buyOrder":["Energy Shield upgrades","Then Chaos Inoculation swap decision"]}],
 "endgameGearGuide":{"title":"Chayula Shield Executioner gear — one pick per slot, buy order",
  "note":"Full market search stats written out, no abbreviations. Legal rare limit 3 prefixes + 3 suffixes unless stated. Check live trade and listing age before buying; no prices promised.",
  "current":"Jack Monk level and gear unconfirmed; adoption, purchases and respec unconfirmed. Simple 2-button version, fast Energy Shield recharge mix derived and untested in Jack hands.",
  "targets":["Level 41 pack test pass","90 Spirit: Convalescence 30, Ghost Dance 30, Wind Dancer 30","100% or higher faster start of Energy Shield Recharge, delay about 2 seconds","50% or higher increased Energy Shield Recharge Rate","Resistances 75% Fire, Cold, Lightning; Chaos Resistance high","Chaos Inoculation only after 4,500-5,000 or higher Energy Shield","Map 5/5 Boss 5/5 Tank 4/5 endgame labels untested by Jack"],
  "rows":ROWS},
 "gearProgression":{"basis":"derived checkpoints, prices not checked","note":"Stage rows for the gear doll. Pack test at every stage.","stages":GP_STAGES},
}

build={
 "id":"chayula-shield-executioner","name":"Chayula Shield Executioner — Monk Acolyte of Chayula Eviscerate",
 "class":"Monk","ascendancy":"Acolyte of Chayula","mainSkill":"Eviscerate","kind":"ai-analysis",
 "tier":"S","mapping":5,"bossing":5,"difficulty":"Medium","budget":"Medium, expensive late tier",
 "confidence":"medium","version":"1.0.1","tags":["derived","untested","eviscerate","acolyte-of-chayula","chaos","energy-shield","recharge","decay"],
 "creator":"Build for Jack, approved 2027-01-01: simple 2-button Monk Acolyte of Chayula Eviscerate with fast Energy Shield recharge mix. Herald Decay core sourced from Mobalytics guide Dec 20 2026 and poe.ninja Acolyte examples; recharge mix derived and untested in Jack hands. Not the 1000-Divine Chaos Inoculation version as starting point.",
 "summary":"Jack approved 2027-01-01: Monk Acolyte of Chayula, Engage then Eviscerate 2 buttons, Herald of Chayula Decay explosions chain packs, War Banner and Archon boss optional, Convalescence emergency only. Fast Energy Shield recharge: Convalescence, Ghost Dance and Wind Dancer 30 Spirit each, 90 total; target 100% or higher faster start (4 second delay to about 2 seconds) and 50% or higher recharge rate. Life and Energy Shield hybrid first, Chaos Inoculation only after 4,500-5,000 Energy Shield. Scores Map 5/5, Boss 5/5, Tank 4/5 are endgame labels untested by Jack; Archon locked until endgame Breach quest.",
 "strengths":["2-button rotation: Engage then Eviscerate; War Banner and Archon boss optional, Convalescence emergency only",
  "Herald of Chayula Decay explosions chain packs and extend Eviscerate killing blows",
  "Fast Energy Shield recharge mix: 100% or higher faster start target, 50% or higher recharge rate target, Convalescence instant uninterrupted recharge",
  "Chayula's Gift Physical taken as Chaos and Sap of Nightmares Chaos leech",
  "Endgame ceiling Map 5/5 Boss 5/5 Tank 4/5 labelled endgame untested by Jack"],
 "weaknesses":["Squishy until Life, resistances and third ascendancy; evasive not naturally tanky, one big Physical hit can kill",
  "Archon of Chayula locked until endgame Breach quest; campaign boss power lower",
  "Decay and Herald explosions heavier on GTX 1660 SUPER than physical crit; GPU temperature test required",
  "Strength and Dexterity attribute pain on Monk; Giant's Blood late tier attribute requirements severe",
  "Dual Agnar plus Original Sin late tier expensive, guide estimate 10-20 Divine low tier from level 80, prices recheck live",
  "Chaos Inoculation only after 4,500-5,000 Energy Shield with stun protection; early swap kills the build"],
 "skills":["Eviscerate","Engage","Herald of Chayula","Convalescence","Ghost Dance","Wind Dancer","War Banner","Archon of Chayula","Rending Dash"],
 "supports":"Eviscerate: Close Combat II, Heightened Charges, Chaos Attunement, Withering Touch, Rageforged II, Execute III later. Engage: Charge Profusion II, Ancestral Call II, Rapid Attacks II, Rage III.",
 "gear":["Rare One Hand Sword pair Weapon Set I, upgrade every 10 levels; endgame dual Agnar Giant's Blood late tier",
  "Greentusk Sanctuary Sword x2 Weapon Set II Engage set (required level 10)",
  "Energy Shield helmet, Evasion and Energy Shield body armour with faster start of Energy Shield Recharge, Energy Shield boots",
  "Gloves and amulet + to Level of all Melee Skills, amulet Spirit; rings added Chaos Damage; Original Sin late tier only"],
 "passive":"Monk start derived 123 points: Frenetic, Fervour, Short Temper, Spectral Ward, Subterfuge Mask, Enhanced Reflexes, Throatseeker, Shimmering, Rapid Recharge, Convalescence, Wither Away. Ascendancy Herald of the Dreamer, Archon of Chayula, Sap of Nightmares, Chayula's Gift. Derived from GGG planner 1.0.0, game 1.0.1 gap labelled.",
 "progression":{"leveling":["Level 1-40 Sword Slash, Bloodied Blade, Engage, Rending Dash; buy sword Renly or stash","Level 41 Eviscerate starts, pack test 1 Engage + 1 Eviscerate"],
  "earlyMaps":["Level 60 recharge targets: 100% faster start, 50% recharge rate, 90 Spirit persistent setup","Squishy until third ascendancy, Life and Energy Shield hybrid"],
  "endgame":["Level 80 dual Agnar Giant's Blood plus Original Sin plus Herald of Ice expensive late tier, prices recheck live","Chaos Inoculation only after 4,500-5,000 Energy Shield; Archon after endgame Breach quest"],
  "kind":"ai-analysis","note":"Scores Map 5/5 Boss 5/5 Tank 4/5 endgame labels untested by Jack. Checkpoints are tests, not promises."},
 "sources":[u for u,_ in SRC],
 "verification":detail["verification"],
 "detail":detail,
}
k["builds"]=[b for b in k["builds"] if b["id"]!=build["id"]]+[build]
note=" Chayula Shield Executioner #34 added 2027-01-01 (Monk Acolyte of Chayula Eviscerate simple 2-button fast Energy Shield recharge, Jack approved, 34 builds)."
if "Chayula Shield Executioner #34" not in k["meta"]["detailResearch"]:
    k["meta"]["detailResearch"]+=note
k["meta"]["researchedAt"]="2027-01-01"
P.write_text(json.dumps(k,ensure_ascii=False,indent=1))
print("builds",len(k["builds"]),"last",k["builds"][-1]["id"])
