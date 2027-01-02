#!/usr/bin/env python3
"""Add build #35 Decay Stacking Acolyte (Jack ordered 2027-01-02). NO PUSH.
Simple Winter's Bite frozen Decay version Jack is levelling in chat.
Idempotent: replaces build by id, appends sources if missing.
Then run: python3 research_engine.py export
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"
k = json.loads(P.read_text())

SRC = [
 ("https://poe2db.tw/Daggers","poe2db Daggers and dagger skill tiers: Shroud/Ethereal Knives tier 1, Whirling Blades tier 7, Blade Vortex tier 11, Eclipse tier 13; Winter's Bite required level 1, checked 2027-01-02"),
 ("https://poe2db.tw/Winters_Bite","poe2db Winter's Bite Glass Shank required level 1; patch 1.0.1 guaranteed freeze only once per enemy, checked 2027-01-02"),
 ("https://poe2db.tw/us/Buff","poe2db Herald of Chayula: non-Herald Attack Hits inflict Decay, killing blows consume Decay for Chaos explosions not based on weapon, Dreamer's Wrath detonates early, checked 2027-01-02"),
 ("http://exile.codex-wiki.com/builds/poe-2-build-guide-s-tier-decay-stacking-monk-made-simple/","Exile Codex S-Tier Decay Stacking Monk Made Simple, patch 1.0, last updated 2026-12-30, CHRIX video Dec 29 2026, checked 2027-01-02"),
 ("https://worstguidesever.com/poe2-decay-acolyte-chayula-dagger-build/","WGE PoE2 Decay Chayula Dagger Build 1.0.1, updated late Dec 2026: maps about 100 Exalted, bosses properly about 11 Divine guide claim, checked 2027-01-02"),
 ("https://pathofexile2build.com/acolyte-of-chayula/build","Decay Stacking Acolyte guide checked 24 December 2026 for patch 1.0: best Acolyte build claim, Chaos Inoculation from about 4,000 Energy Shield guide claim, checked 2027-01-02"),
 ("http://metaexpress.pages.dev/en/path-of-exile-2/acolyte-de-chayula/","poe.ninja Dec 21 2026 sample via MetaExpress: Acolyte 14.1% of characters, Engulf in Darkness 26.3% of Acolyte players, dual daggers 97%, Chaos Inoculation 64%, checked 2027-01-02"),
 ("https://mobalytics.gg/poe-2/builds/acolyte-of-decay-whirling-blades","Mobalytics Acolyte of Decay endgame guide updated Dec 17 2026: Herald Decay, Whirling Blades, Dreamer's Wrath, optional Benevolence/Blackflame ignite variant, checked 2027-01-02"),
 ("https://ninthskygames.com/en/poe2/guides/whirling-blades-acolyte-of-chayula","NinthSky Whirling Blades Acolyte guide 1.0.0c published 2026-12-23: quarterstaff to level 22, act-by-act gems, gear bases, passive targets, checked 2027-01-02"),
 ("https://poe2db.tw/Durability_II","poe2db Durability II supported gems include Blade Vortex tier 11, checked 2027-01-02 audit"),
 ("https://poe2db.tw/us/Deadly_Herald","poe2db Deadly Herald: +20 Spirit additional reservation, 30% more Herald damage, checked 2027-01-02 audit"),
 ("http://Poe2db.tw/Sap_of_Nightmares","poe2db Sap of Nightmares: Leech recovers based on Chaos Damage as well as Physical Damage; not taken in simple core, checked 2027-01-02 audit"),
 ("https://poe2db.tw/us/Longshot_I","poe2db Longshot I support, Herald of Chayula compatible, checked 2027-01-02 audit"),
]
have = {s["url"] for s in k["sources"]}
for url,note in SRC:
    if url not in have:
        k["sources"].append({"name":note,"type":"guide","url":url,"use":"Decay Stacking Acolyte #35, checked 2027-01-02"})

# Missing real gem icons (Mobalytics / NinthSky CDN, checked 2027-01-02)
WIKI="https://www.poe2wiki.net/images/"
MOB="https://cdn.mobalytics.gg/cdn-cgi/image/format=auto,width=80,height=80/assets/poe-2/images/game/Art/2DArt/SkillIcons/"
MOBS="https://cdn.mobalytics.gg/cdn-cgi/image/format=auto,width=48/assets/poe-2/images/game/Art/2DItems/Gems/New/NewSupport/"
NS="https://ninthskygames.com/img/poe2/skills/"
ICONS={
 "Whirling Blades":("https://cdn.poe2db.tw/image/1.0.0/Whirling_Blades.webp","poe2db CDN icon: Whirling_Blades.webp"),
 "Herald of Chayula":("https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/HeraldofChayulaSkillIcon.webp","poe2db CDN exact icon HeraldofChayulaSkillIcon.webp, HTTP 200 checked 2027-01-02 audit"),
 "Dreamer's Wrath":(WIKI+"7/73/Herald_of_Blood_inventory_icon.png","PoE2 Wiki Herald representative icon; Dreamer's Wrath exact icon not in allowed host set"),
 "Into the Breach":("https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/MonkBreachWalk.webp","poe2db CDN exact icon MonkBreachWalk.webp, HTTP 200 checked 2027-01-02 audit"),
 "Ricochet I":("https://www.poe2wiki.net/images/f/f5/Ricochet_I_inventory_icon.png","PoE2 Wiki file: Ricochet I inventory icon.png"),
 "Longshot I":("https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/Support/FarCombatSupport.webp","poe2db CDN exact Longshot icon FarCombatSupport.webp, HTTP 200 checked 2027-01-02 audit"),
 "Longshot II":("https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/Support/FarCombatSupport.webp","poe2db CDN exact Longshot icon FarCombatSupport.webp, HTTP 200 checked 2027-01-02 audit"),
 "Deadly Herald":("https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/Support/DeadlyHeraldsSupport.webp","poe2db CDN exact icon DeadlyHeraldsSupport.webp, HTTP 200 checked 2027-01-02 audit"),
 "Harmonic Remnants I":("https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/Support/RushedRemnantsSupport.webp","poe2db CDN exact Harmonic Remnants icon RushedRemnantsSupport.webp, HTTP 200 checked 2027-01-02 audit"),
 "Harmonic Remnants II":("https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/Support/RushedRemnantsSupport.webp","poe2db CDN exact Harmonic Remnants icon RushedRemnantsSupport.webp, HTTP 200 checked 2027-01-02 audit"),
 "Abundant Remnants I":(WIKI+"c/c6/Abundant_Remnants_I_inventory_icon.png","PoE2 Wiki file: Abundant Remnants I inventory icon.png"),
 "Abundant Remnants II":(WIKI+"c/c6/Abundant_Remnants_I_inventory_icon.png","PoE2 Wiki file: Abundant Remnants I inventory icon.png"),
 "Remnant Resonance":("https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/Support/InterludeSupport.webp","poe2db CDN exact Remnant Resonance icon InterludeSupport.webp, HTTP 200 checked 2027-01-02 audit"),
 "Rapid Casting I":(WIKI+"1/16/Rapid_Casting_I_inventory_icon.png","PoE2 Wiki file: Rapid Casting I inventory icon.png"),
 "Dominus' Grasp":("https://cdn.poe2db.tw/image/Art/2DItems/Gems/New/NewSupport/Lineage/LineageMercy.webp","poe2db CDN exact Dominus Grasp icon LineageMercy.webp, HTTP 200 checked 2027-01-02 audit"),
 "Durability I":("https://cdn.poe2db.tw/image/art/2dart/skillicons/support/4k/durabilitysupport.webp","poe2db CDN exact Durability icon durabilitysupport.webp, HTTP 200 checked 2027-01-02 audit"),
 "Durability II":("https://cdn.poe2db.tw/image/art/2dart/skillicons/support/4k/durabilitysupport.webp","poe2db CDN exact Durability icon durabilitysupport.webp, HTTP 200 checked 2027-01-02 audit"),
}
gi=k.setdefault("gemIcons",{})
for n,(u,s) in ICONS.items():
    gi[n]={"iconUrl":u,"iconSource":s}

# Derived shortest-path union from Monk start SIX 44683 in repo GGG planner 1.0.0.
# Targets: Flow Like Water, Flow State, Killer Instinct, Tenfold Attacks, Apostle of Decay,
# Pure Chaos, Necrolyte, Dark Entries, Patient Barrier, Melding, Remnant Attraction,
# Sharpened Storm, Blighted Blade, Empowering Remnants, Wither Away, Spectral Ward,
# Subterfuge Mask, Enhanced Reflexes, Mindful Awareness, Chaos Inoculation (late only),
# Pure Energy, Rapid Recharge, Shimmering. Union = 123.
NODE_IDS=[10364,42857,7576,33866,49220,14725,34233,55342,17248,53960,8975,61196,56045,11604,17088,42750,37691,56453,50635,25971,30555,4203,49046,8569,46034,41029,25557,4059,10382,48736,61403,14446,53756,21377,45922,2226,58022,5186,6800,32438,55149,47177,42064,56176,33104,14799,3251,10131,46554,42999,4925,19779,63891,63074,50755,19355,62230,11672,48030,62436,3215,42339,60974,1506,16387,51741,57821,31765,722,3419,30973,49320,52215,56366,35755,54058,62001,4423,42736,60685,1826,39037,57710,8616,46819,13909,62679,40985,26762,35380,44373,26034,42805,56838,34324,52980,44343,55276,13411,34136,29479,50469,32701,26598,33366,10944,55193,14658,12253,35696,24070,58397,2334,65091,51707,21336,62984,56349,2254,4748,17973,62841,53941]
assert len(NODE_IDS)==123 and len(set(NODE_IDS))==123
ASC_IDS=[32771,34817,1347,50098,11771,52395,24475,59759]

SLOT_ICONS={
 "Weapon Set I main dagger":{"iconUrl":"https://cdn.poe2db.tw/image/Art/2DItems/Weapons/OneHandWeapons/Daggers/Uniques/Nevermelt.webp","iconSource":"poe2db CDN exact Winter Bite icon Nevermelt.webp, HTTP 200 checked 2027-01-02 audit"},
 "Weapon Set I off-hand dagger":{"iconUrl":WIKI+"4/4a/Ethereal_Knives_inventory_icon.png","iconSource":"PoE2 Wiki dagger representative icon; exact dagger base art varies by stage"},
 "Helmet":{"iconUrl":WIKI+"9/94/Ancestral_Mail_inventory_icon.png","iconSource":"PoE2 Wiki representative helmet icon; exact Energy Shield helmet art varies by base"},
 "Body armour":{"iconUrl":WIKI+"9/94/Ancestral_Mail_inventory_icon.png","iconSource":"PoE2 Wiki representative body armour icon; exact hybrid body armour art varies by base"},
 "Gloves":{"iconUrl":WIKI+"4/43/Moulded_Mitts_inventory_icon.png","iconSource":"PoE2 Wiki file: Moulded Mitts inventory icon.png (representative gloves)"},
 "Boots":{"iconUrl":WIKI+"0/0c/Bronze_Greaves_inventory_icon.png","iconSource":"PoE2 Wiki file: Bronze Greaves inventory icon.png (representative boots)"},
 "Belt":{"iconUrl":WIKI+"6/69/Plate_Belt_inventory_icon.png","iconSource":"PoE2 Wiki file: Plate Belt inventory icon.png (representative belt)"},
 "Amulet":{"iconUrl":WIKI+"a/a1/Jade_Amulet_inventory_icon.png","iconSource":"PoE2 Wiki file: Jade Amulet inventory icon.png (representative amulet)"},
 "Ring 1":{"iconUrl":WIKI+"3/3e/Iron_Ring_inventory_icon.png","iconSource":"PoE2 Wiki file: Iron Ring inventory icon.png (representative ring)"},
 "Ring 2":{"iconUrl":WIKI+"3/3e/Iron_Ring_inventory_icon.png","iconSource":"PoE2 Wiki file: Iron Ring inventory icon.png (representative ring)"},
 "Charms":{"iconUrl":WIKI+"6/69/Plate_Belt_inventory_icon.png","iconSource":"PoE2 Wiki representative charm slot icon; exact charm art varies"},
 "Jewels":{"iconUrl":WIKI+"a/a1/Jade_Amulet_inventory_icon.png","iconSource":"PoE2 Wiki representative jewel icon; exact jewel art varies"},
 "Flasks":{"iconUrl":WIKI+"a/a1/Jade_Amulet_inventory_icon.png","iconSource":"PoE2 Wiki representative flask slot icon; exact flask art varies"},
}
def gear(slot,name,req,min_stats,why,downside):
    r={"slot":slot,"name":name,"req":req,"status":"RECOMMENDED","minStats":min_stats,"why":why,"downside":downside,
       "price":"Check live trade and listing age before buying; dated guide budget claims only, no price promised."}
    r.update(SLOT_ICONS[slot]); return r

ROWS=[
 gear("Weapon Set I main dagger","Winter's Bite Glass Shank (main hand, equip from level 22 when Herald of Chayula is online)",
  "Required level 1 (poe2db, checked 2027-01-02). Equip only when Herald of the Dreamer is taken; before that it has almost no damage",
  "Unique dagger, no rare prefix and suffix search. Wanted: the Winter's Bite freeze and impale lines themselves. Patch 1.0.1: guaranteed freeze only once per enemy. Buy the cheapest copy; damage rolls do not drive Decay.",
  "Freezes a healthy enemy on the opening blow and leaves five Impales on a Frozen enemy for Blade Vortex to extract on bosses. Herald of Chayula Decay does the killing, not dagger damage.",
  "Downside: no Physical Damage, useless before Herald of Chayula. Since patch 1.0.1 the guaranteed freeze works once per enemy, so what survives the first freeze hits back."),
 gear("Weapon Set I off-hand dagger","Rare fast dagger: Moon Dagger (level 20) then Engraved Knife (27), Bloodletting Dagger (39), Phantom Kris (49), Winged Dagger (61) by stage",
  "Moon Dagger required level 20, 25 Dexterity, 19 Intelligence. Engraved Knife level 27, 33 Dexterity, 24 Intelligence. Bloodletting Dagger level 39, 46 Dexterity, 33 Intelligence. Phantom Kris level 49, 57 Dexterity, 40 Intelligence. Winged Dagger level 61, 69 Dexterity, 49 Intelligence (poe2db Daggers, checked 2027-01-02)",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum search: increased Attack Speed 15% or higher (suffix); Adds Physical Damage to Attacks (prefix); Leech Mana or gain Mana on Kill (suffix). Recommended endgame: +2 to Level of all Attack Skills is an essence-only suffix from Perfect Essence of Battle at item level 72 or higher, not a normal roll and not a prefix; with increased Attack Speed and Leech Mana that fills all 3 suffixes, no room for Dexterity or Intelligence on this dagger. Increased Chaos Damage is not a legal normal dagger modifier, do not search it here. Sort by Attack Speed and Attack Skill levels, not weapon damage per second. Levels to Melee Skills do not help Herald of Chayula, Whirling Blades, Ethereal Knives or Blade Vortex. Winged Dagger base is slow at 1.40 attacks per second with chain plus 1, a tradeoff not a straight upgrade; Honed Dagger required level 72, 88 Dexterity, 67 Intelligence, 1.90 attacks per second is the fastest endgame base.",
  "Attack speed and Attack Skill levels raise hits per second and Decay per hit. Herald of Chayula level decides Decay per hit, so essence +2 to Level of all Attack Skills is the big damage buy.",
  "Downside: a high physical damage dagger with slow speed and no Attack Skill levels is wasted currency here."),
 gear("Helmet","Rare Evasion and Energy Shield helmet",
  "Buy at your current level; check required level, Dexterity and Intelligence on the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: maximum Energy Shield, maximum Life +80 or higher while hybrid, one elemental resistance +30% or higher. Recommended: 300 Energy Shield or higher total on the item, maximum Life +100 or higher while hybrid, two elemental resistances +35% or higher, Chaos Resistance +15% or higher.",
  "Helmet is a large Energy Shield slot and finishes resistance caps. Chaos Resistance note: with Chayula Gift chaos cap is 85% and resistance is doubled, about 43% raw caps it before Chaos Inoculation; after Chaos Inoculation chaos resistance is worthless, swap those suffixes to elemental resistances or attributes.",
  "Downside: after a late Chaos Inoculation swap maximum Life does nothing; rebuy only after the 6,000 Energy Shield gate decision."),
 gear("Body armour","Rare Evasion and Energy Shield body armour",
  "Buy at your current level; check required level, Dexterity and Intelligence on the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: maximum Energy Shield, maximum Life +100 or higher while hybrid, resistances toward 75% Fire, Cold and Lightning caps from the whole set. Recommended: 500 Energy Shield or higher total on the item, increased Evasion and Energy Shield 80% or higher, Chaos Resistance +20% or higher, faster start of Energy Shield Recharge if cheap.",
  "Largest Energy Shield slot. Energy Shield pool is the Chaos Inoculation gate: 6,000 or higher for Jack before swapping. Apostle of Decay 10% reduced maximum Life and Energy Shield works against this gate, count it in the total.",
  "Downside: high Energy Shield plus resistances is premium; buy Energy Shield and resistances first."),
 gear("Gloves","Rare gloves with Attack Speed and Mana Leech",
  "Buy at your current level; check required level on the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: increased Attack Speed 10% or higher, Leech Mana, maximum Life or maximum Energy Shield. Recommended: increased Attack Speed 15% or higher, Adds Physical Damage to Attacks, one elemental resistance +30% or higher, Chaos Resistance +15% or higher.",
  "Attack Speed is more Decay hits. Mana Leech here is Physical Attack Damage leech only in this core, Sap of Nightmares is not taken, so Herald chaos explosions do not leech; knife physical hits are small, so Mana Regeneration, gain Mana on Kill and Mana Flask carry most mana. Attack Speed plus Leech Mana plus one resistance fills all 3 suffixes.",
  "Downside: attack speed plus leech plus resistances together is premium; buy speed and leech first."),
 gear("Boots","Rare Energy Shield boots with Movement Speed",
  "Buy at your current level; check required level on the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: increased Movement Speed 20% or higher while levelling, maximum Life, one elemental resistance. Recommended: increased Movement Speed 30% or higher, 200 Energy Shield or higher total on the item, two elemental resistances +35% or higher.",
  "Movement Speed is map speed between packs. Energy Shield total depends on base: Dexterity and Intelligence boots have no standalone flat Energy Shield prefix, Intelligence boots do, check the base before paying for 200 Energy Shield.",
  "Downside: 30% Movement Speed plus high Energy Shield plus two resistances is premium; accept 25% while levelling."),
 gear("Belt","Rare Life, Energy Shield and resistance belt with Strength if needed",
  "Buy at your current level; check required level on the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: maximum Life +100 or higher while hybrid (prefix), two elemental resistances +30% or higher (suffixes). Recommended: maximum Mana or Armour prefix, Chaos Resistance +20% or higher before Chaos Inoculation only, Strength +20 or higher suffix only if a support gem needs it. Maximum Energy Shield is not a legal ordinary belt roll, do not search it here. Optional Coward Legacy belt gives minus Strength, then Strength must come from tree and other gear.",
  "Belt finishes Life, resistances and the small Strength requirement for supports.",
  "Downside: do not pay for Strength you do not need; check support tooltips first."),
 gear("Amulet","Rare amulet with Projectile Skill levels, Spirit and Energy Shield",
  "Buy at your current level; + to Level of all Projectile Skills needs a high item level, check the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: Spirit +30 or higher prefix from item level 16 if Wind Dancer, Deadly Herald and Ghost Dance do not fit, maximum Energy Shield or maximum Life prefix, one elemental resistance +25% or higher suffix. Recommended: maximum Energy Shield and increased Energy Shield prefixes, Dexterity or Intelligence suffix if short, Chaos Resistance before Chaos Inoculation only. Plus 1 to Level of all Projectile Skills is a suffix luxury: it raises Whirling Blades and Ethereal Knives only, not Herald of Chayula Decay and not Blade Vortex, buy it last.",
  "Spirit fits Wind Dancer 30, Deadly Herald plus 20 and Ghost Dance 30, total 80 Spirit listed. Energy Shield and resistances outrank Projectile levels for Decay.",
  "Downside: every wanted stat on one amulet is expensive; buy Spirit, Energy Shield and resistances first, Projectile levels last."),
 gear("Ring 1","Rare ring with increased Chaos Damage, Mana Regeneration and resistances",
  "Buy at your current level; check required level on the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: increased Chaos Damage prefix, Mana Regeneration Rate suffix, one elemental resistance +30% or higher suffix. Recommended: increased Chaos Damage high roll and maximum Life +70 or higher while hybrid as prefixes, then pick only 3 suffixes total from Mana Regeneration Rate, elemental resistance, Chaos Resistance before Chaos Inoculation, Dexterity or Intelligence, Leech Mana. Maximum Energy Shield is not a legal ordinary ring roll, do not search it here.",
  "Chaos Damage scales Decay explosions. Leech in this core is Physical Attack Damage only because Sap of Nightmares is not taken; Herald chaos explosions do not leech on ring, gloves or weapon.",
  "Downside: do not buy leech expecting Herald explosions to sustain you; mana comes from Mana Regeneration, gain Mana on Kill and Mana Flask first."),
 gear("Ring 2","Rare ring with increased Chaos Damage, Mana Regeneration and resistances",
  "Buy at your current level; check required level on the listing",
  "Legal rare limit 3 prefixes + 3 suffixes. Minimum: increased Chaos Damage prefix or maximum Life prefix, Mana Regeneration Rate suffix, one elemental resistance +30% or higher suffix. Recommended: maximum Life prefix while hybrid, then pick 3 suffixes total from two elemental resistances, Chaos Resistance before Chaos Inoculation only, Dexterity or Intelligence if short. Maximum Energy Shield is not a legal ordinary ring roll.",
  "Second ring finishes resistance caps, mana and attributes.",
  "Downside: do not sacrifice Dexterity and Intelligence requirements for damage; unequippable daggers do zero Decay."),
 gear("Charms","Thawing Charm and Stone Charm",
  "Check required level on each charm listing",
  "Minimum: Thawing Charm for Freeze protection window; Stone Charm for Stun protection window, important before any Chaos Inoculation swap. Optional Nascent Hope unique Thawing Charm required level 12, Energy Shield recharge starts on use, not permanent immunity, price recheck. Recommended: add a third charm for Bleeding or Poison if belt charm slots allow.",
  "Freeze and Stun break the Shroud into Whirling Blades rhythm and interrupt Blade Vortex on bosses.",
  "Downside: charm charges are limited; safety window, not permanent immunity."),
 gear("Jewels","Rare jewels with Chaos Damage, Energy Shield and Attack Speed",
  "Check required level on each jewel listing",
  "Minimum per jewel: increased Chaos Damage or maximum Energy Shield plus a resistance or attribute. Recommended: increased Chaos Damage, maximum Energy Shield, increased Attack Speed with Daggers or Projectile Speed, and Chaos Resistance. Heart of the Well Diamond jewel limited to 1 with 4 random desecrated modifiers is a later optional unique; damage gained as extra Chaos Damage is one possible roll, not guaranteed, price recheck live.",
  "Jewels push Chaos Damage and the 6,000 Energy Shield gate without breaking gear slots.",
  "Downside: perfect four-stat jewels are chase items; buy two useful stats first."),
 gear("Flasks","Instant Life Flask and Mana Flask; after Chaos Inoculation, Energy Shield and utility flasks",
  "Check required level on each flask listing; upgrade flask base every act",
  "Minimum: highest Life Flask you can equip with instant recovery if available, highest Mana Flask for Blade Vortex boss mana. Recommended: quality and charges gained suffixes; after Chaos Inoculation at 6,000 or higher Energy Shield, replace Life Flask value with utility and keep an instant option only if a guide stage uses it.",
  "Mana is tight around level 40 in long boss fights; flask discipline keeps Blade Vortex running.",
  "Downside: Life Flask does nothing after Chaos Inoculation; do not invest in it late."),
]
for i,r in enumerate(ROWS,1):
    r2={"order":i}; r2.update(r); ROWS[i-1]=r2

def stage(name,levels,note,rows): return {"stage":name,"levels":levels,"note":note,"rows":rows}
def srow(slot,name,req,min_stats):
    r={"slot":slot,"name":name,"req":req,"status":"CHECKPOINT","minStats":min_stats}
    r.update(SLOT_ICONS[slot]); return r
GP_STAGES=[
 stage("Stage 1-15 · Quarterstaff start","1-15","Glacial Cascade from Renly first gem, Frozen Locus from Clearfell Abandoned Stash second gem. Aim Glacial Cascade tip at the pack and at the Frozen Locus crystal on bosses. Do not buy Winter's Bite yet.",[
  srow("Weapon Set I main dagger","Best rare Quarterstaff you can equip (dagger switch is level 22)","Check required level, Dexterity and Intelligence on the listing","Highest physical damage quarterstaff you can afford; upgrade when clear slows."),
  srow("Boots","Rare boots with Movement Speed","Buy at your current level","Increased Movement Speed, maximum Life, one resistance."),
  srow("Body armour","Rare Evasion and Energy Shield body armour","Buy at your current level","Maximum Life, Energy Shield, resistances toward caps."),
 ]),
 stage("Stage 16-21 · Prepare the switch","16-21","Keep quarterstaff skills. Prepare two daggers in stash: Winter's Bite plus a fast rare dagger. Pack test: Glacial Cascade tip clears a normal pack in 1-2 casts.",[
  srow("Weapon Set I main dagger","Winter's Bite in stash, do not equip yet","Required level 1; equip at level 22 with Herald of Chayula","Cheapest copy; damage rolls do not matter."),
  srow("Weapon Set I off-hand dagger","Moon Dagger rare, fast","Required level 20, 25 Dexterity, 19 Intelligence","Increased Attack Speed, Adds Physical Damage to Attacks, Mana Leech or Mana on Kill."),
  srow("Helmet","Rare Evasion and Energy Shield helmet","Buy at your current level","Maximum Life, Energy Shield, one resistance."),
 ]),
 stage("Stage 22-30 · Decay starts","22-30","First trial Herald of the Dreamer, switch dual daggers. Mapping test: Shroud then Whirling Blades, Decay explosions chain the pack. One throw per normal pack is the pass test.",[
  srow("Weapon Set I main dagger","Winter's Bite equipped","Required level 1","Freeze and impale lines only; patch 1.0.1 freeze once per enemy."),
  srow("Weapon Set I off-hand dagger","Moon Dagger then Engraved Knife rare","Moon Dagger level 20; Engraved Knife level 27, 33 Dexterity, 24 Intelligence","Increased Attack Speed first, Mana Leech, Adds Physical Damage to Attacks."),
  srow("Ring 1","Rare ring, Chaos Damage and Mana Regeneration","Buy at your current level","Increased Chaos Damage, Mana Regeneration Rate, one resistance."),
  srow("Gloves","Rare gloves, Attack Speed and Mana Leech","Buy at your current level","Increased Attack Speed 10% or higher, Leech Mana."),
 ]),
 stage("Stage 31-44 · Into the Breach and Blade Vortex","31-44","Act 3 Waking Dream, purple flames. Wind Dancer after Ignagduk +30 Spirit. Level 41 Blade Vortex boss only. GPU test at level 41 before any Divine spending: temperature and frames per second in a dense pack.",[
  srow("Weapon Set I main dagger","Winter's Bite","Required level 1","Keep the same copy."),
  srow("Weapon Set I off-hand dagger","Bloodletting Dagger rare","Required level 39, 46 Dexterity, 33 Intelligence","Increased Attack Speed, Mana Leech, Adds Physical Damage to Attacks. Increased Chaos Damage is not a legal dagger roll."),
  srow("Amulet","Rare amulet, Spirit and resistances","Buy at your current level","Spirit for Wind Dancer, maximum Life or Energy Shield, one resistance."),
  srow("Boots","Rare boots, Movement Speed 25% or higher","Buy at your current level","Increased Movement Speed 25% or higher, maximum Life, Energy Shield."),
 ]),
 stage("Stage 45-53 · Act 4 full switch, Eclipse","45-53","Whirling Blades on everything. Eclipse at level 52. Second GPU test at level 52 with Eclipse and chain explosions before Divine spending.",[
  srow("Weapon Set I main dagger","Winter's Bite","Required level 1","Keep the same copy."),
  srow("Weapon Set I off-hand dagger","Phantom Kris rare","Required level 49, 57 Dexterity, 40 Intelligence","Increased Attack Speed 15% or higher, Mana Leech, Adds Physical Damage to Attacks. Plus 2 to Level of all Attack Skills is essence-only suffix item level 72 or higher, not yet."),
  srow("Body armour","Rare Evasion and Energy Shield body armour","Buy at your current level","Maximum Energy Shield, maximum Life, resistances toward 75% caps."),
  srow("Ring 2","Rare ring, Chaos Resistance and resistances","Buy at your current level","Chaos Resistance +20% or higher target, elemental resistances capped from whole set."),
 ]),
 stage("Stage 54-65 · Campaign finish","54-65","Benevolence from level 54 is optional endgame variant only, not core. Finish resistances, Energy Shield pool grows. No Chaos Inoculation yet.",[
  srow("Weapon Set I main dagger","Winter's Bite","Required level 1","Keep the same copy."),
  srow("Weapon Set I off-hand dagger","Winged Dagger rare, slow chain tradeoff; Honed Dagger at level 72 is fastest","Winged Dagger required level 61, 69 Dexterity, 49 Intelligence, 1.40 attacks per second; Honed Dagger level 72, 88 Dexterity, 67 Intelligence, 1.90 attacks per second","Increased Attack Speed, Mana Leech, Adds Physical Damage to Attacks. Essence plus 2 Attack Skills only at item level 72 or higher."),
  srow("Helmet","Rare Energy Shield helmet","Buy at your current level","300 Energy Shield target, resistances, Chaos Resistance."),
  srow("Belt","Rare belt, Life, Energy Shield, resistances","Buy at your current level","Maximum Life, two resistances, Strength only if support needs it."),
 ]),
 stage("Stage early maps · Decay chain test","66-80","Map test: Shroud, one Whirling Blades, pack chains. Tanky rare: extra throws then Dreamer's Wrath. Dated guide budget claims only: starter about 15 Chaos in one Dec 2026 guide, maps about 100 Exalted in another; recheck live trade, no price promised.",[
  srow("Weapon Set I main dagger","Winter's Bite","Required level 1","Keep the same copy; optional Legacy of Winter's Bite rune from level 65 only after price check."),
  srow("Weapon Set I off-hand dagger","Rare dagger +2 to Level of all Attack Skills","Check required level, Dexterity and Intelligence on the listing","Essence plus 2 to Level of all Attack Skills suffix item level 72 or higher, increased Attack Speed 20% or higher, Mana Leech; those 3 suffixes are full. No increased Chaos Damage dagger roll exists."),
  srow("Body armour","High Energy Shield body armour","Check listing","500 Energy Shield target, resistances capped 75%, Chaos Resistance high."),
  srow("Jewels","Rare jewels, Chaos Damage and Energy Shield","Check listing","Increased Chaos Damage, maximum Energy Shield, resistance or attribute."),
 ]),
 stage("Stage endgame · Chaos Inoculation gate","81-100","Chaos Inoculation ONLY at 6,000 or higher Energy Shield for Jack. Other guides say 4,000 to 6,000; Jack gate is the safer 6,000. Optional variants labelled: Engulf in Darkness dagger, Crit Widowhail weapon set 2, Fast Decay Benevolence ignite. None are core rotation.",[
  srow("Weapon Set I main dagger","Winter's Bite core; Engulf in Darkness dagger optional variant only","Winter's Bite required level 1; optional dagger check listing","Core stays Winter's Bite. Optional Engulf dagger is a different variant, price and rotation change, do not mix silently."),
  srow("Weapon Set I off-hand dagger","Rare dagger +2 to Level of all Attack Skills, fast base","Check listing","Essence plus 2 to Level of all Attack Skills suffix, increased Attack Speed 20% or higher, Mana Leech; suffixes full, attributes from other gear."),
  srow("Body armour","High Energy Shield body armour","Check listing","Energy Shield total across gear 6,000 or higher before Chaos Inoculation; stun protection from charms and passives."),
  srow("Amulet","Rare amulet Spirit, Energy Shield, resistances; Projectile levels last","Check listing","Spirit for Wind Dancer 30 plus Deadly Herald 20 plus Ghost Dance 30 equals 80 total, Energy Shield, resistances. Projectile levels do not raise Decay."),
 ]),
]

detail={
 "basis":"sourced-guide-derived",
 "confidence":"medium-high for core Decay meta; untested in Jack hands, Jack has no Monk yet on 2027-01-02 and is levelling step by step",
 "verification":"Researched 2027-01-02: poe2db Daggers, Winter's Bite and Herald of Chayula; Exile Codex Decay Stacking Made Simple updated 2026-12-30; WGE Decay Chayula 1.0.1 late Dec 2026; Decay guide checked 24 Dec 2026; poe.ninja Dec 21 2026 sample via MetaExpress; Mobalytics Acolyte of Decay updated Dec 17 2026; NinthSky Whirling Blades Acolyte 2026-12-23. Audit 2027-01-02 poe2db Durability II, Deadly Herald, Sap of Nightmares, Longshot I and exact poe2db icons. Tree derived from repo GGG planner data tag 1.0.0 fetched 2026-12-25; game patch 1.0.1 gap labelled.",
 "sources":[{"creator":"checked 2027-01-02","title":n,"url":u} for u,n in SRC],
 "leveling":[
  "Level 1: Glacial Cascade from Renly first Uncut Skill Gem. Clearfell Abandoned Stash second gem: Frozen Locus. Concentrated Area first support into Glacial Cascade, then Cold Attunement, Ice Bite I into Frozen Locus.",
  "Level 1-21 quarterstaff. Aim Glacial Cascade tip at pack and Frozen Locus crystal. Attribute nodes Dexterity or Intelligence only when gem or gear needs it; no Strength yet unless a support tooltip demands it.",
  "Level 22 plus first trial Herald of the Dreamer: switch dual daggers. Winter's Bite main hand required level 1, equip only when Herald of Chayula online. Rare fast dagger off hand.",
  "Act 3: Waking Dream Into the Breach, purple flames. Campaign Spirit plus 30 Act 1, plus 30 Act 3 Ignagduk total 60, plus 40 Act 5 total 100. Wind Dancer 30 Spirit after Ignagduk in this plan; it fits earlier only if no other 30 Spirit skill is running. Deadly Herald adds plus 20 Spirit, Wind Dancer plus Deadly Herald equals 50 and fits at 60. Ghost Dance plus 30 brings total to 80, needs Act 5 Spirit or Spirit on gear. Level 41 Blade Vortex boss only.",
  "Act 4 full switch Whirling Blades on everything. Eclipse level 52. GPU temperature and frames per second test at level 41 and 52 before Divine spending.",
  "Chaos Inoculation ONLY at 6,000 or higher Energy Shield for Jack. Other guides say 4,000 to 6,000; Jack gate is safer."],
 "ascendancyOrder":[
  "1. Herald of the Dreamer (grants Herald of Chayula and Dreamer's Wrath; Decay starts here)",
  "2. Waking Dream (grants Into the Breach; collect Flames of Chayula)",
  "3. Lucid Dreaming, Choice of Power (all flames purple; Remnants 50% increased effect, collected from 50% further away)",
  "4. Chayula's Gift (+10% maximum Chaos Resistance, 20% Physical Damage taken as Chaos Damage, Chaos Resistance doubled)",
  "Optional alternatives replace Chayula's Gift, they are not a fifth notable: Sap of Nightmares makes Leech recover based on Chaos Damage as well as Physical Damage, only then do Herald explosions leech; Archon of Chayula unlocks after endgame Breach quest for boss burst. Simple core keeps Chayula's Gift, so no explosion leech."],
 "passivePriorities":[
  "Act 1 Monk start: attack damage nodes, Flow Like Water, Flow State, Killer Instinct, Tenfold Attacks.",
  "Decay and Chaos: Apostle of Decay (41% increased Decay inflicted, 10% reduced maximum Life and Energy Shield), Pure Chaos, Necrolyte, Dark Entries (+1 to Level of all Chaos Skills), Wither Away.",
  "Remnants: Remnant Attraction, Empowering Remnants. Purple flames from Choice of Power; downside all purple means no red Life leech flame and no blue Mana leech flame sustain.",
  "Dagger projectiles: Sharpened Storm, Blighted Blade.",
  "Energy Shield and Evasion: Mindful Awareness, Melding, Patient Barrier, Spectral Ward, Subterfuge Mask, Enhanced Reflexes, Pure Energy, Rapid Recharge, Shimmering.",
  "Chaos Inoculation node is in the 123 point endgame allocation but allocate it ONLY at 6,000 or higher Energy Shield; before that keep Life and Energy Shield hybrid and spend the point on Energy Shield or resistances.",
  "Derived allocation: 123 points shortest-path union from Monk start in repo GGG planner data tag 1.0.0, game patch 1.0.1 gap labelled. Not copied from a guide author."],
 "keyUniques":[
  "Winter's Bite Glass Shank (required level 1): only unique needed to start. Freeze opening blow, five Impales on Frozen enemy. Patch 1.0.1 guaranteed freeze once per enemy.",
  "Optional later, labelled variant only: Engulf in Darkness trigger dagger, Widowhail crit weapon set 2, Benevolence Fast Decay ignite weapon set 2, Heart of the Well jewel, Nascent Hope. None are core rotation.",
  "No expensive weapon damage dagger: Decay explosion ignores weapon damage. Buy Attack Speed and Attack Skill levels."],
 "rotation":[
  "Maps, 2 buttons: Shroud into pack, Whirling Blades. Herald of Chayula Decay explosions chain kills. Tanky rare still standing: extra Whirling Blades throws, then Dreamer's Wrath.",
  "Boss: Shroud, Whirling Blades at full Life so Winter's Bite freezes and impales, throw again during freeze, hold Blade Vortex close to extract Impales and stack Decay, Dreamer's Wrath after a few seconds. Release Blade Vortex to dodge; blades keep circling.",
  "Eclipse from level 52 when ready: extra knives from Stealth. Ethereal Knives fills Glory and stacks Decay at range when needed.",
  "Always on: Herald of Chayula ascendancy base 0 Spirit, Deadly Herald support adds plus 20 Spirit; Into the Breach ascendancy 0 Spirit; Wind Dancer 30 Spirit after Ignagduk; Ghost Dance 30 Spirit later. Total listed 80 Spirit when all online. Campaign Spirit 60 after Act 3 fits Wind Dancer plus Deadly Herald equals 50; Ghost Dance needs Act 5 total 100 or Spirit on gear.",
  "Dreamer's Wrath too often wastes stacks; let Decay build for a few seconds on bosses, about 1 second after pressing the target takes no new Decay in guide data, do not spam. Check Herald of Chayula and Dreamer's Wrath weapon set tabs separately. Stacked Decay can push boss phase behaviour, do not get greedy at half health."],
 "defenses":[
  "Life and Energy Shield hybrid first. Chaos Inoculation ONLY at 6,000 or higher Energy Shield for Jack, with stun protection. Other guides say 4,000 to 6,000; safer gate chosen after Duelist one-hit deaths.",
  "Evasion, Energy Shield pool, Wind Dancer Evasion stages and Gale Force, Ghost Dance Energy Shield recovery later.",
  "Chayula's Gift: 20% Physical Damage taken as Chaos Damage, Chaos Resistance doubled, +10% maximum Chaos Resistance.",
  "Fire, Cold and Lightning Resistance capped at 75% from whole gear set. Before Chaos Inoculation with Chayula Gift chaos cap 85% doubled, about 43% raw caps it; after Chaos Inoculation chaos resistance is worthless. Thawing Charm and Stone Charm for Freeze and Stun windows.",
  "Downside: close range bossing, several buttons with timing, mana tight around level 40, Winter's Bite freeze once per enemy since patch 1.0.1."],
 "budgetUpgrades":[
  "Buy order: 1) Winter's Bite cheapest copy. 2) Fast rare off-hand dagger upgrades by base stage. 3) Boots Movement Speed and Life. 4) Gloves Attack Speed and Mana Leech. 5) Rings Chaos Damage and Mana Regeneration. 6) Body armour and helmet Energy Shield and resistances. 7) Amulet Spirit then Projectile Skill levels. 8) Off-hand dagger +2 to Level of all Attack Skills. 9) Jewels Chaos Damage and Energy Shield. 10) Optional variants only after core works and GPU test passes.",
  "Dated guide budget claims only, not live prices: starter gear about 15 Chaos in NinthSky Dec 2026 guide count; maps about 100 Exalted and bosses properly about 11 Divine in WGE 1.0.1 guide. Recheck live trade and listing age before every buy.",
  "Skip early: Chaos Inoculation before 6,000 Energy Shield, Benevolence, Widowhail, Engulf in Darkness dagger, high physical damage slow dagger, Melee Skill levels."],
 "endgameScaling":[
  "Herald of Chayula level: Decay per hit grows with Herald level; +2 to Level of all Attack Skills dagger and Dark Entries +1 Chaos Skills raise it. Ascendancy Herald levels with character, level 20 at character level 90 in guide data.",
  "More hits: Attack Speed, Chain, Ricochet, Fork, Dominus' Grasp from level 65 guide claim, Sharpened Storm double projectiles chance.",
  "Chaos Damage scaling: Pure Chaos, rings increased Chaos Damage, purple flames Choice of Power, Wither Away.",
  "Energy Shield pool to 6,000 or higher, then Chaos Inoculation. Ladder examples are references, not promises.",
  "Optional endgame variants labelled: Engulf in Darkness Ethereal Knives Eclipse, Crit Widowhail Dreamer's Wrath weapon set 2, Fast Decay Benevolence chaos ignite. Each changes gear, supports and rotation; do not mix into core silently."],
 "mappingTips":[
  "Shroud into pack, one Whirling Blades, Decay chain, move. One throw per normal pack is the pass test from Act 4.",
  "Pick up purple flames as you move; each grants stacking extra Chaos Damage for eight seconds in guide data.",
  "GPU downside for GTX 1660 SUPER: 20 or more knives plus chain explosions, effect-density analysis not measured temperature. Test temperature and frames per second at level 41 and 52 before Divine spending; lower effect settings if hot."],
 "bossingTips":[
  "Start boss at full Life: Shroud, Whirling Blades freeze and impale, second throw during freeze, hold Blade Vortex close, Dreamer's Wrath after a few seconds.",
  "Patch 1.0.1: Winter's Bite guaranteed freeze once per enemy. Do not save the opening blow; start with it, then dodge when freeze ends.",
  "Mana tight in long fights: Mana Regeneration rings and amulet, gain Mana on Kill, Mana Flask discipline. Mana Leech is Physical Attack Damage only without Sap of Nightmares, Herald explosions do not leech in this core.",
  "Do not use Excision or Living Lightning in Jack simple Blade Vortex link: Excision merges impales into fewer stronger blades and slows Decay stacking in guide data; Living Lightning impale extraction is reported broken after patch 1.0.1 in Mobalytics guide updated 2026-12-17, ladder copies do not prove it works."],
 "gaps":[
  "Proven meta build generally, untested in Jack hands. Jack has no Monk yet on 2027-01-02; character creation, name, level and purchases unconfirmed.",
  "Passive tree derived shortest-path union from Monk start in repo GGG planner data tag 1.0.0 fetched 2026-12-25; game patch 1.0.1 gap labelled. Verify node names in game before refunding.",
  "Chaos Inoculation gate conflict: guides say about 4,000, about 5,500 with Coward's Legacy, or about 6,000 Energy Shield. Jack page uses 6,000 or higher safer gate.",
  "Budget figures are dated Dec 2026 guide claims, not live trade prices. Recheck before buying.",
  "Spirit: Herald of Chayula base 0 plus Deadly Herald 20, Into the Breach 0, Wind Dancer 30, Ghost Dance 30, total 80 Spirit listed. Campaign Spirit plus 30 Act 1, plus 30 Act 3, plus 40 Act 5 equals 100. Keep gem levels where Dexterity and Intelligence pass; lower gem level before attribute gear. Wind Dancer gem level 10 needs 65 Dexterity, do not level it past your Dexterity.",
  "Attributes endgame guide target about 45 Strength, 90 Dexterity, 80 Intelligence. Derived tree gives plus 46 Dexterity, plus 23 Intelligence, plus 10 Strength and 8% increased Dexterity; gear must supply the rest. Support gems add plus 5 of their attribute requirement. Lower gem level before attribute gear.",
  "Audit 2027-01-02 fixed: Blade Vortex supports verified, Deadly Herald Spirit, essence-only plus 2 Attack Skills suffix, illegal Chaos Damage dagger and Energy Shield ring and belt rolls removed, Sap of Nightmares leech claim corrected, exact poe2db icons.",
  "Pack kill, boss kill, GPU temperature, mana and death rate are checkpoints, not promised results."],
 "roadmapStageSkills":["Glacial Cascade","Whirling Blades","Whirling Blades","Whirling Blades","Whirling Blades","Whirling Blades","Whirling Blades","Whirling Blades"],
 "gemLinks":[
  {"skill":"Whirling Blades","supports":["Rapid Attacks II","Chain III","Ricochet II","Fork","Dominus' Grasp"],
   "notes":"MAIN CLEAR, dual daggers required, tier 7 gem, character level 22. Early: Rapid Attacks I, Chain I. Act 3 add Ricochet I. Act 4 Chain II and Fork. Endgame Chain III from area level 55 support tier, Rapid Attacks II, Ricochet II. Dominus' Grasp lineage support requires level 65, one copy per skill, optional, price recheck. Shroud first for extra knives from Stealth."},
  {"skill":"Herald of Chayula","supports":["Magnified Area II","Longshot II","Deadly Herald","Chaos Mastery"],
   "notes":"MAIN DAMAGE, granted by ascendancy Herald of the Dreamer, any martial weapon, base 0 Spirit. Early: Magnified Area I, Longshot I. Deadly Herald adds plus 20 Spirit reserved and 30% more Herald damage, add when Spirit total fits. Longshot II then Chaos Mastery later; ladder endgame alternatives Execute III or Close Combat II replace Longshot, optional only. Non-Herald Attack Hits inflict Decay; killing blows consume Decay for Chaos explosions not based on weapon. Herald level grows with character, level 20 at character level 90."},
  {"skill":"Dreamer's Wrath","supports":[],"notes":"Boss and tanky rare detonate. Granted with Herald of Chayula, not a separate gem to cut, shares Herald supports. Press after Decay stacks for a few seconds; too often wastes stacks and about 1 second after pressing target takes no new Decay in guide data. Chains to other Decayed enemies. Check weapon set tab separately from Herald."},
  {"skill":"Shroud","supports":["Conceal"],"notes":"Dash into Stealth, extra knives on next Whirling Blades, tier 1 dagger gem. Conceal generates Darkness in guide data."},
  {"skill":"Ethereal Knives","supports":["Ricochet II","Chain II","Rapid Attacks II"],
   "notes":"Ranged Decay stack and Eclipse Glory filler, tier 1 dagger gem. Early Ricochet I only. Stealth version does not Hit, so it applies no Decay from Stealth; standard throw does. Optional Engulf variant uses it more; core mapping stays Shroud into Whirling Blades."},
  {"skill":"Blade Vortex","supports":["Rapid Attacks II","Durability II","Magnified Area II"],
   "notes":"BOSS ONLY from level 41, tier 11 dagger gem, dagger required. Verified link audit 2027-01-02: WGE 1.0.1 three-link Rapid Attacks II, Durability II, Magnified Area II; poe2db Durability II supported gems include Blade Vortex; poe.ninja Acolytes use same core. Early tier I versions Rapid Attacks I, Durability I, Magnified Area I. Hold close to extract Winter Bite Impales into circling blades; every blade touch stacks Decay. Release to dodge. Do not use Impale support, it stops extraction. Excision optional only, merges impales and slows Decay stacking. Living Lightning reported broken after 1.0.1, excluded from simple core. Chain, Fork and Ricochet do not support Blade Vortex, it is not a projectile skill."},
  {"skill":"Eclipse","supports":["Glorious Carnage","Rapid Casting II"],"notes":"From level 52, tier 13 gem, any martial weapon or unarmed, not dagger only, needs 100 Glory. Early Rapid Casting I, endgame Rapid Casting II. Press when Glory ready; attacks count from Stealth for extra knives in guide data."},
  {"skill":"Into the Breach","supports":["Harmonic Remnants II","Abundant Remnants II","Remnant Resonance"],
   "notes":"Granted by ascendancy Waking Dream, not a separate gem to cut, 0 Spirit reservation even though some databases label it Spirit type. Early Harmonic Remnants I, Abundant Remnants I, tier II later, Remnant Resonance last. Choice of Power makes all flames purple, no red or blue sustain flames."},
  {"skill":"Wind Dancer","supports":[],"notes":"Always on, 30 Spirit, after Ignagduk plus 30 Spirit in Act 3 in this plan. Dexterity is the gate: gem level 10 needs 65 Dexterity, level 20 needs 157 Dexterity. Keep gem level where Dexterity passes; lower gem level before attribute gear."},
  {"skill":"Ghost Dance","supports":["Cooldown Recovery II"],"notes":"Later always on, 30 Spirit. Early Cooldown Recovery I, endgame Cooldown Recovery II. Total Spirit with Wind Dancer and Deadly Herald is 80, needs Act 5 campaign Spirit total 100 or Spirit on gear. Energy Shield recovery on hit. Keep gem level where Dexterity and Intelligence pass."},
  {"skill":"Glacial Cascade","supports":["Cold Attunement","Concentrated Area"],"notes":"LEVELLING level 1-21 quarterstaff only. First gem from Renly. Aim tip at pack and Frozen Locus crystal. Replace at level 22 dagger switch."},
  {"skill":"Frozen Locus","supports":["Ice Bite I"],"notes":"LEVELLING level 1-21 quarterstaff only. Second gem from Clearfell Abandoned Stash. Place next to boss, Glacial Cascade tip into crystal."}],
 "gearBySlot":[dict({"slot":r["slot"],"priorities":r["why"],"budgetOption":r["name"]+" — "+r["req"],"endgameOption":r["minStats"],"iconUrl":r["iconUrl"],"iconSource":r["iconSource"]}) for r in ROWS],
 "gemPickOrderBasis":"derived","gemPickOrderConfidence":"medium-high, derived from checked guides and poe2db tiers; exact campaign drop order untested",
 "gemPickOrderGaps":["Exact uncut gem drop order in campaign not verified; pick by tier availability.","Support tier availability by character level must be checked in game before spending."],
 "gemPickOrder":[
  {"order":1,"when":"Level 1 Renly","gemType":"skill","pick":"Glacial Cascade","why":"First gem, quarterstaff clear to level 21"},
  {"order":2,"when":"Clearfell Abandoned Stash","gemType":"skill","pick":"Frozen Locus","why":"Second gem, boss crystal combo"},
  {"order":3,"when":"First support gem","gemType":"support","pick":"Concentrated Area","why":"Glacial Cascade tip easier to land","forSkill":"Glacial Cascade"},
  {"order":4,"when":"Next support","gemType":"support","pick":"Cold Attunement","why":"Glacial Cascade cold damage","forSkill":"Glacial Cascade"},
  {"order":5,"when":"Next support","gemType":"support","pick":"Ice Bite I","why":"Frozen Locus freeze","forSkill":"Frozen Locus"},
  {"order":6,"when":"Before level 22","gemType":"skill","pick":"Shroud","why":"Stealth dash for dagger switch"},
  {"order":7,"when":"Before level 22","gemType":"skill","pick":"Ethereal Knives","why":"Ranged Decay stack and Glory filler"},
  {"order":8,"when":"Level 22 tier 7","gemType":"skill","pick":"Whirling Blades","why":"Main clear, Decay carrier"},
  {"order":9,"when":"Level 22","gemType":"support","pick":"Rapid Attacks I","why":"Whirling Blades speed","forSkill":"Whirling Blades"},
  {"order":10,"when":"Level 22","gemType":"support","pick":"Chain I","why":"Knives jump between enemies","forSkill":"Whirling Blades"},
  {"order":11,"when":"First trial","gemType":"support","pick":"Magnified Area I","why":"Herald of Chayula explosion area","forSkill":"Herald of Chayula"},
  {"order":12,"when":"First trial","gemType":"support","pick":"Longshot I","why":"Herald of Chayula projectile distance damage","forSkill":"Herald of Chayula"},
  {"order":13,"when":"Dagger switch","gemType":"support","pick":"Conceal","why":"Shroud Darkness","forSkill":"Shroud"},
  {"order":14,"when":"Act 3","gemType":"support","pick":"Ricochet I","why":"Ethereal Knives and Whirling Blades bounce","forSkill":"Ethereal Knives"},
  {"order":15,"when":"Act 3 second trial","gemType":"support","pick":"Harmonic Remnants I","why":"Into the Breach remnants","forSkill":"Into the Breach"},
  {"order":16,"when":"Act 3 second trial","gemType":"support","pick":"Abundant Remnants I","why":"Into the Breach more remnants","forSkill":"Into the Breach"},
  {"order":17,"when":"After Ignagduk +30 Spirit","gemType":"spirit","pick":"Wind Dancer","why":"30 Spirit Evasion and knockback"},
  {"order":18,"when":"Level 41 tier 11","gemType":"skill","pick":"Blade Vortex","why":"Boss Decay stack from Impales"},
  {"order":19,"when":"Act 4","gemType":"support","pick":"Chain II","why":"Whirling Blades more jumps","forSkill":"Whirling Blades"},
  {"order":20,"when":"Act 4","gemType":"support","pick":"Fork","why":"Whirling Blades more knives","forSkill":"Whirling Blades"},
  {"order":21,"when":"Act 4","gemType":"support","pick":"Deadly Herald","why":"Herald of Chayula damage, adds plus 20 Spirit reserved","forSkill":"Herald of Chayula"},
  {"order":22,"when":"Level 52 tier 13","gemType":"skill","pick":"Eclipse","why":"Stealth knives burst"},
  {"order":23,"when":"Act 6","gemType":"support","pick":"Rapid Attacks II","why":"Whirling Blades tier II speed","forSkill":"Whirling Blades"},
  {"order":24,"when":"Act 6","gemType":"support","pick":"Ricochet II","why":"Knives bounce tier II","forSkill":"Whirling Blades"},
  {"order":25,"when":"When Spirit allows","gemType":"spirit","pick":"Ghost Dance","why":"30 Spirit Energy Shield recovery"},
  {"order":26,"when":"Level 41 boss link","gemType":"support","pick":"Rapid Attacks I then II","why":"Blade Vortex extraction speed, tier I early tier II endgame","forSkill":"Blade Vortex"},
  {"order":27,"when":"Level 41 boss link","gemType":"support","pick":"Durability I then II","why":"Blade Vortex blades last longer, poe2db verified","forSkill":"Blade Vortex"},
  {"order":28,"when":"Level 41 boss link","gemType":"support","pick":"Magnified Area I then II","why":"Blade Vortex extraction radius","forSkill":"Blade Vortex"},
  {"order":29,"when":"Area 55 support tier","gemType":"support","pick":"Chain III","why":"Whirling Blades endgame chain, replaces Chain II","forSkill":"Whirling Blades"},
  {"order":30,"when":"Act 5 or maps","gemType":"support","pick":"Rapid Casting II","why":"Eclipse endgame, Rapid Casting I early","forSkill":"Eclipse"},
  {"order":31,"when":"Level 65 lineage","gemType":"support","pick":"Dominus' Grasp","why":"Optional lineage support requires level 65, knives jump more often, price recheck","forSkill":"Whirling Blades"},
  {"order":32,"when":"When sockets allow","gemType":"jeweller","pick":"Greater Jeweller's Orb","why":"Open Whirling Blades, Herald of Chayula and Blade Vortex support slots first","forSkill":"Whirling Blades"}],
 "treeAllocation":{"class":"Monk","ascendancy":"Monk3","ascendancyName":"Acolyte of Chayula",
  "nodeIds":NODE_IDS,"points":123,"ascendancyNodeIds":ASC_IDS,"ascendancyPoints":8,
  "coreNodeIds":NODE_IDS[:85],"corePoints":85,
  "stages":{"leveling":NODE_IDS[:35],"core":NODE_IDS[:85],"earlyMaps":NODE_IDS[:105],"endgame":NODE_IDS},
  "basis":"derived-from-priorities","confidence":"medium, derived and untested in Jack hands",
  "source":"Repo GGG official poe2-skilltree-export tag 1.0.0 commit 73854d1d3484e99dac5a4f82f3b6e0ab9ee45c18 fetched 2026-12-25; game patch 1.0.1 gap labelled",
  "gaps":["Derived shortest-path union from Monk start SIX node 44683, not an exact poe.ninja Acolyte tree copy.","Planner tree 1.0.0 versus game 1.0.1; verify node names in game before refunding.","Chaos Inoculation node in endgame allocation; allocate only at 6,000 or higher Energy Shield."],
  "attributeNote":"Endgame guide target about 45 Strength, 90 Dexterity, 80 Intelligence. Derived tree gives plus 46 Dexterity, plus 23 Intelligence, plus 10 Strength, 8% increased Dexterity; gear supplies the rest. Dagger ladder Moon 25 Dexterity 19 Intelligence to Winged 69 Dexterity 49 Intelligence, Honed 88 Dexterity 67 Intelligence. Support gems add plus 5 attribute. Lower gem level before buying attribute gear.",
  "note":"Monk start node 44683 excluded from nodeIds following existing site convention. Targets: Flow Like Water, Flow State, Killer Instinct, Tenfold Attacks, Apostle of Decay, Pure Chaos, Necrolyte, Dark Entries, Patient Barrier, Melding, Remnant Attraction, Sharpened Storm, Blighted Blade, Empowering Remnants, Wither Away, Spectral Ward, Subterfuge Mask, Enhanced Reflexes, Mindful Awareness, Pure Energy, Rapid Recharge, Shimmering, Chaos Inoculation late only.",
  "targets":[{"name":n,"id":i,"role":"core","why":n+" derived target, verify tooltip in game; planner 1.0.0, game 1.0.1"} for n,i in [
    ("Flow Like Water",49220),("Flow State",34233),("Killer Instinct",56453),("Tenfold Attacks",25971),
    ("Apostle of Decay",2226),("Pure Chaos",55149),("Necrolyte",14799),("Dark Entries",63074),
    ("Patient Barrier",62230),("Melding",3215),("Remnant Attraction",1506),("Sharpened Storm",62001),
    ("Blighted Blade",4423),("Empowering Remnants",40985),("Wither Away",44373),("Spectral Ward",34324),
    ("Subterfuge Mask",55193),("Enhanced Reflexes",51707),("Mindful Awareness",62984),
    ("Pure Energy",2254),("Rapid Recharge",17973),("Shimmering",53941),("Chaos Inoculation",56349)]],
  "ascendancyTargets":[{"name":"Herald of the Dreamer","id":34817,"why":"1. Herald of the Dreamer, Herald of Chayula Decay"},
   {"name":"Waking Dream","id":50098,"why":"2. Waking Dream, Into the Breach flames"},
   {"name":"Lucid Dreaming","id":52395,"why":"3. Lucid Dreaming Choice of Power, purple flames"},
   {"name":"Chayula's Gift","id":59759,"why":"4. Chayula's Gift, Physical taken as Chaos, Chaos Resistance doubled"}]},
 "skillBar":{"basis":"suggested","note":"SUGGESTED keybinds, not official, rebind freely. Maps 2 buttons: Shroud, Whirling Blades. Boss adds Blade Vortex and Dreamer's Wrath. Eclipse when ready.",
  "slots":[
   {"key":"LMB","skill":"Move","use":"Movement","stage":"Always"},
   {"key":"Q","skill":"Shroud","use":"Stealth dash into pack","stage":"Every pack"},
   {"key":"RMB","skill":"Whirling Blades","use":"Main clear, Decay carrier","stage":"Every pack"},
   {"key":"W","skill":"Blade Vortex","use":"Boss Decay stack, hold close","stage":"Boss level 41+"},
   {"key":"E","skill":"Dreamer's Wrath","use":"Detonate Decay on boss or tanky rare","stage":"Boss"},
   {"key":"R","skill":"Eclipse","use":"Stealth knives burst when Glory ready","stage":"Level 52+"},
   {"key":"Space","skill":"Ethereal Knives","use":"Ranged stack and Glory filler","stage":"Optional"},
   {"key":"Aura","skill":"Herald of Chayula","use":"Always on, ascendancy base 0 Spirit, Deadly Herald plus 20","stage":"Always on"},
   {"key":"Aura","skill":"Into the Breach","use":"Always on, ascendancy, 0 Spirit","stage":"Always on"},
   {"key":"Aura","skill":"Wind Dancer","use":"Always on, 30 Spirit","stage":"Act 3+"},
   {"key":"Aura","skill":"Ghost Dance","use":"Always on, 30 Spirit later","stage":"Later"}]},
 "gemLevelGuide":[
  {"skill":"Whirling Blades","priority":"1 highest","action":"Level as Dexterity and Intelligence allow","target":"Highest level attributes pass; gem level 20 needs character level 90 in guide data","requirement":"Tier 7 gem, character level 22, dual daggers","quality":"Later","why":"Main clear and Decay carrier"},
  {"skill":"Herald of Chayula","priority":"ascendancy","action":"No gem to level, ascendancy skill levels with character","target":"Level 20 at character level 90 in guide data; +2 Attack Skills dagger raises effective level","requirement":"Herald of the Dreamer notable","quality":"Not applicable","why":"Decay per hit and explosion damage"},
  {"skill":"Dreamer's Wrath","priority":"ascendancy","action":"No gem to level, Herald detonate skill","target":"Herald of the Dreamer notable","requirement":"Ascendancy points","quality":"Not applicable","why":"Detonate Decay on bosses"},
  {"skill":"Blade Vortex","priority":"2 boss","action":"Level as attributes allow","target":"Highest level attributes pass","requirement":"Tier 11 gem, character level 41, dagger required; gem level 18 needs character level 78, 75 Dexterity, 75 Intelligence","quality":"Later","why":"Boss Decay stack"},
  {"skill":"Shroud","priority":"3 careful","action":"Keep gem level where attributes pass","target":"Moderate level","requirement":"Tier 1 dagger gem, check tooltip","quality":"Later","why":"Stealth dash"},
  {"skill":"Ethereal Knives","priority":"3 filler","action":"Level as attributes allow","target":"Moderate level","requirement":"Tier 1 dagger gem, check tooltip","quality":"Later","why":"Ranged stack and Glory"},
  {"skill":"Eclipse","priority":"3 burst","action":"Level as attributes allow","target":"Moderate level","requirement":"Tier 13 gem, character level 52, any martial weapon or unarmed, 100 Glory","quality":"Later","why":"Stealth knives"},
  {"skill":"Into the Breach","priority":"ascendancy","action":"No gem to level, ascendancy skill","target":"Waking Dream notable, Lucid Dreaming Choice of Power","requirement":"Ascendancy points","quality":"Not applicable","why":"Purple flames"},
  {"skill":"Wind Dancer","priority":"3 careful","action":"Keep gem level where Dexterity passes, lower gem level before attribute gear","target":"Moderate level","requirement":"30 Spirit, Dexterity gate: gem level 10 needs 65 Dexterity, level 20 needs 157","quality":"Later","why":"Evasion and knockback"},
  {"skill":"Ghost Dance","priority":"4 later","action":"Keep gem level where Dexterity and Intelligence pass","target":"Moderate level","requirement":"30 Spirit, total listed 80 with Wind Dancer and Deadly Herald","quality":"Later","why":"Energy Shield recovery"},
  {"skill":"Glacial Cascade","priority":"levelling","action":"Level while levelling only","target":"Replace at level 22","requirement":"Tier 1 Monk gem, quarterstaff","quality":"Later","why":"Level 1-21 clear"},
  {"skill":"Frozen Locus","priority":"levelling","action":"Level while levelling only","target":"Replace at level 22","requirement":"Tier 1 Monk gem, quarterstaff","quality":"Later","why":"Level 1-21 boss combo"}],
 "gemLevelNote":"Gem level max 20 base; attribute rule: a lower gem level that you can equip beats a higher gem level that breaks Dexterity or Intelligence. Cut the gem level before buying attribute gear.",
 "gameplaySteps":{"note":"Maps 2 buttons. Boss several buttons with timing. GPU knives and chain explosions heavier on GTX 1660 SUPER, effect-density analysis not measured; test at level 41 and 52.",
  "play":[
   {"id":"pack","title":"Pack — Shroud, Whirling Blades, Decay chain","tag":"Every pack","skills":["Shroud","Whirling Blades"],"steps":["Shroud into the pack for Stealth extra knives.","Whirling Blades once; Herald of Chayula Decay explosions chain kills.","Move to next pack. One throw per normal pack from Act 4 is the pass test."]},
   {"id":"rare","title":"Tanky rare — extra throws, Dreamer's Wrath","tag":"Rare","skills":["Whirling Blades","Dreamer's Wrath"],"steps":["Two or three Whirling Blades throws to stack Decay.","Dreamer's Wrath to detonate; chain cleans Decayed trash around it."]},
   {"id":"boss","title":"Boss — freeze, Blade Vortex, detonate","tag":"Boss","skills":["Shroud","Whirling Blades","Blade Vortex","Dreamer's Wrath"],"steps":["Shroud in, Whirling Blades at full Life: Winter's Bite freezes and impales. Patch 1.0.1 freeze once per enemy.","Second throw during freeze, then hold Blade Vortex close to extract Impales and stack Decay.","Dreamer's Wrath after a few seconds. Release Blade Vortex to dodge; blades keep circling."]},
   {"id":"eclipse","title":"Eclipse — Glory ready burst","tag":"Level 52+","skills":["Ethereal Knives","Eclipse","Whirling Blades"],"steps":["Ethereal Knives fills Glory if Eclipse not ready.","Eclipse, then Whirling Blades with Stealth extra knives.","GPU check here at level 52 before Divine spending."]}]},
 "stepByStepNote":"Checkpoints are tests, not promises. Stop and fix gear if a checkpoint fails. Chaos Inoculation only at 6,000 or higher Energy Shield.",
 "stepByStepGuide":[
  {"stage":"Stage 1-15 · Quarterstaff start","levels":"1-15","goal":"Glacial Cascade and Frozen Locus online","gear":["Best quarterstaff","Movement Speed boots","Life and resistances"],"tree":["Monk start toward Flow Like Water"],"gems":["Glacial Cascade from Renly","Frozen Locus from Clearfell Abandoned Stash","Concentrated Area first support"],"play":["Glacial Cascade tip at pack, Frozen Locus plus tip on bosses"],"ascendancy":["None yet"],"campaign":["Beira checkpoint: name, level, Skills screenshot"],"rotation":["Frozen Locus, Glacial Cascade tip"],"extras":["Do not buy Winter's Bite yet"],"buyOrder":["Quarterstaff upgrade","Boots Movement Speed"]},
  {"stage":"Stage 16-21 · Prepare switch","levels":"16-21","goal":"Daggers ready in stash","gear":["Winter's Bite in stash","Moon Dagger rare fast"],"tree":["Flow State, Killer Instinct, Tenfold Attacks path"],"gems":["Cold Attunement","Ice Bite I","Shroud and Ethereal Knives prepared"],"play":["1-2 Glacial Cascade casts per normal pack pass test"],"ascendancy":["First trial next"],"campaign":["Dexterity and Intelligence for Moon Dagger level 20"],"rotation":["Quarterstaff combo"],"extras":["Equip Winter's Bite only at level 22"],"buyOrder":["Winter's Bite cheapest","Moon Dagger fast rare"]},
  {"stage":"Stage 22-30 · Decay starts","levels":"22-30","goal":"First Decay chain test","gear":["Winter's Bite equipped","Engraved Knife stage dagger","Chaos Damage ring"],"tree":["Toward Apostle of Decay and Pure Chaos"],"gems":["Whirling Blades Rapid Attacks I Chain I","Herald of Chayula Magnified Area I Longshot I","Shroud Conceal"],"play":["Shroud, one Whirling Blades, chain pack pass test"],"ascendancy":["Herald of the Dreamer"],"campaign":["Patch 1.0.1 freeze once per enemy"],"rotation":["Shroud then Whirling Blades"],"extras":["Ethereal Knives Ricochet I filler"],"buyOrder":["Off-hand dagger speed","Gloves Attack Speed Mana Leech","Ring Chaos Damage"]},
  {"stage":"Stage 31-44 · Flames and Blade Vortex","levels":"31-44","goal":"Boss combo and GPU test","gear":["Bloodletting Dagger stage","Amulet Spirit","Boots Movement Speed 25%"],"tree":["Necrolyte, Melding, Remnant Attraction"],"gems":["Into the Breach Harmonic Abundant Remnants I","Wind Dancer after Ignagduk","Blade Vortex level 41 boss only"],"play":["Boss freeze, Blade Vortex, Dreamer's Wrath; GPU test level 41"],"ascendancy":["Waking Dream"],"campaign":["Mana tight around level 40"],"rotation":["Maps 2 buttons, boss combo"],"extras":["No Divine spending before GPU test"],"buyOrder":["Dagger upgrade","Amulet Spirit","Energy Shield gear"]},
  {"stage":"Stage 45-53 · Act 4 and Eclipse","levels":"45-53","goal":"Full switch clear speed","gear":["Phantom Kris stage dagger","Energy Shield body armour"],"tree":["Dark Entries, Patient Barrier, Sharpened Storm path"],"gems":["Whirling Blades Chain II Fork","Herald Deadly Herald Longshot II","Eclipse level 52"],"play":["One throw per pack, Eclipse burst, GPU test level 52"],"ascendancy":["Lucid Dreaming Choice of Power when points allow"],"campaign":["Purple flames always"],"rotation":["Shroud, Whirling Blades, Eclipse when ready"],"extras":["Benevolence optional variant only"],"buyOrder":["Dagger Attack Skill levels","Energy Shield and resistances"]},
  {"stage":"Stage 54-65 · Campaign finish","levels":"54-65","goal":"Resistances capped, Energy Shield growing","gear":["Winged Dagger stage","Energy Shield helmet","Belt resistances"],"tree":["Blighted Blade, Empowering Remnants, Wither Away"],"gems":["Tier II supports Act 6","Ghost Dance when Spirit allows"],"play":["Pack chain test, boss mana test"],"ascendancy":["Chayula's Gift last"],"campaign":["No Chaos Inoculation yet"],"rotation":["Maps 2 buttons, boss combo"],"extras":["Dominus' Grasp level 65 optional price recheck"],"buyOrder":["Off-hand +2 Attack Skills","Jewels Chaos Damage Energy Shield"]},
  {"stage":"Stage early maps · Chain test","levels":"66-80","goal":"Map clear and rare detonate","gear":["+2 Attack Skills dagger","500 Energy Shield body armour target"],"tree":["Spectral Ward, Subterfuge Mask, Enhanced Reflexes"],"gems":["Herald Chaos Mastery later","Remnant Resonance later"],"play":["One throw pack, Dreamer's Wrath tanky rare"],"ascendancy":["All four notables"],"campaign":["Dated budget claims recheck live"],"rotation":["Shroud, Whirling Blades, detonate rare"],"extras":["Optional variants labelled only"],"buyOrder":["Dagger +2 Attack Skills","Energy Shield upgrades"]},
  {"stage":"Stage endgame · Chaos Inoculation gate","levels":"81-100","goal":"6,000 Energy Shield then swap decision","gear":["Energy Shield total 6,000 or higher","Stun protection charms"],"tree":["123 points, Chaos Inoculation last"],"gems":["Full links, Dominus' Grasp optional"],"play":["Boss kill time and death rate measure"],"ascendancy":["Complete"],"campaign":["Guides say 4,000-6,000, Jack gate 6,000"],"rotation":["Maps 2 buttons, boss combo"],"extras":["Engulf, Crit Widowhail, Fast Decay Benevolence optional variants"],"buyOrder":["Energy Shield first","Chaos Inoculation swap decision last"]}],
 "endgameGearGuide":{"title":"Decay Stacking Acolyte gear — one pick per slot, buy order",
  "note":"Full market search stats written out, no abbreviations. Legal rare limit 3 prefixes + 3 suffixes unless stated. Check live trade and listing age before buying; dated guide budget claims only.",
  "current":"Jack has no Monk yet on 2027-01-02, levelling step by step in chat. Character creation, name, level and purchases unconfirmed. Core simple Winter's Bite version; optional variants labelled.",
  "targets":["Level 22 Decay chain test pass","Act 4 one Whirling Blades throw per normal pack","Boss freeze, Blade Vortex, Dreamer's Wrath combo","Resistances 75% Fire, Cold, Lightning; Chaos Resistance high","Chaos Inoculation only at 6,000 or higher Energy Shield","GPU temperature and frames per second test at level 41 and 52 before Divine spending","Patch 1.0.1 Winter's Bite freeze once per enemy"],
  "rows":ROWS},
 "gearProgression":{"basis":"derived checkpoints, prices dated guide claims only","note":"Stage rows for the gear doll. Pack test at every stage.","stages":GP_STAGES},
}

build={
 "id":"decay-stacking-acolyte","name":"Decay Stacking Acolyte — Monk Acolyte of Chayula Dual Daggers",
 "class":"Monk","ascendancy":"Acolyte of Chayula","mainSkill":"Whirling Blades","kind":"ai-analysis",
 "tier":"S","mapping":5,"bossing":4,"difficulty":"Medium","budget":"Low to Medium, expensive optional variants",
 "confidence":"medium-high","version":"1.0.1","tags":["decay","acolyte-of-chayula","dual-daggers","winters-bite","herald-of-chayula","chaos","energy-shield"],
 "creator":"Jack ordered 2027-01-02. Simple Winter's Bite frozen Decay version from checked Dec 2026 guides; proven meta build generally, untested in Jack hands, Jack has no Monk yet and is levelling step by step.",
 "summary":"Monk Acolyte of Chayula Decay Stacking dual daggers. Level 1-21 quarterstaff Glacial Cascade and Frozen Locus, level 22 Herald of the Dreamer switch to Winter's Bite plus fast rare dagger. Maps Shroud then Whirling Blades, Herald of Chayula Decay explosions chain packs. Boss freeze and impale, hold Blade Vortex, Dreamer's Wrath detonate. Chaos Inoculation only at 6,000 or higher Energy Shield for Jack. Patch 1.0.1 Winter's Bite freeze once per enemy. GPU knives and chain explosions test at level 41 and 52.",
 "strengths":["Proven best Acolyte meta in Dec 2026 guides and poe.ninja sample; dual daggers 97% of Engulf players in Dec 21 sample",
  "Maps 2 buttons: Shroud then Whirling Blades, Decay chain explosions",
  "Weapon damage does not drive Decay; Winter's Bite required level 1 is only unique needed to start",
  "Cheap start dated guide claims; Attack Speed and Attack Skill levels scale hits and Decay per hit",
  "Boss freeze, impale, Blade Vortex stack and Dreamer's Wrath detonate"],
 "weaknesses":["Boss close range, several buttons with timing; mana tight around level 40",
  "Patch 1.0.1 Winter's Bite guaranteed freeze only once per enemy",
  "GPU knives plus chain explosions heavier on GTX 1660 SUPER, effect-density analysis not measured; test level 41 and 52",
  "Chaos Inoculation early kills build; Jack gate 6,000 or higher Energy Shield",
  "Optional Engulf, Crit Widowhail and Fast Decay Benevolence variants change gear and rotation; do not mix silently",
  "Untested in Jack hands; Jack has no Monk yet on 2027-01-02"],
 "skills":["Whirling Blades","Herald of Chayula","Dreamer's Wrath","Shroud","Ethereal Knives","Blade Vortex","Eclipse","Into the Breach","Wind Dancer","Ghost Dance"],
 "supports":"Whirling Blades: Rapid Attacks II, Chain III endgame, Ricochet II, Fork, Dominus Grasp optional level 65. Herald of Chayula: Magnified Area II, Longshot II, Deadly Herald plus 20 Spirit, Chaos Mastery. Blade Vortex boss: Rapid Attacks II, Durability II, Magnified Area II verified audit 2027-01-02. Early tier I supports by stage.",
 "gear":["Winter's Bite main hand from level 22, required level 1",
  "Rare fast off-hand dagger by base stage, endgame +2 to Level of all Attack Skills",
  "Energy Shield and Evasion helmet, body armour, boots; gloves Attack Speed and Mana Leech",
  "Rings increased Chaos Damage and Mana Regeneration; amulet Spirit then Projectile Skill levels"],
 "passive":"Monk start derived 123 points: Flow Like Water, Flow State, Killer Instinct, Tenfold Attacks, Apostle of Decay, Pure Chaos, Necrolyte, Dark Entries, Patient Barrier, Melding, Remnant Attraction, Sharpened Storm, Blighted Blade, Empowering Remnants, Wither Away, Spectral Ward, Subterfuge Mask, Enhanced Reflexes, Mindful Awareness, Chaos Inoculation late only at 6,000 Energy Shield. Ascendancy Herald of the Dreamer, Waking Dream, Lucid Dreaming Choice of Power, Chayula's Gift. Derived GGG planner 1.0.0, game 1.0.1 gap labelled.",
 "progression":{"leveling":["Level 1-21 quarterstaff Glacial Cascade and Frozen Locus","Level 22 Herald of the Dreamer dual dagger Decay switch"],
  "earlyMaps":["Act 4 one throw per pack test, Eclipse level 52 GPU test","Resistances capped, Energy Shield pool growing, no Chaos Inoculation yet"],
  "endgame":["Chaos Inoculation only at 6,000 or higher Energy Shield","Optional Engulf, Crit Widowhail, Fast Decay Benevolence variants labelled, not core"],
  "kind":"ai-analysis","note":"Proven meta generally, untested in Jack hands. Checkpoints are tests, not promises."},
 "sources":[u for u,_ in SRC],
 "verification":detail["verification"],
 "detail":detail,
}
k["builds"]=[b for b in k["builds"] if b["id"]!=build["id"]]+[build]
note=" Decay Stacking Acolyte #35 added 2027-01-02 (Monk Acolyte of Chayula dual daggers simple Winter's Bite version, Jack ordered, 35 builds, local only not pushed)."
if "Decay Stacking Acolyte #35" not in k["meta"]["detailResearch"]:
    k["meta"]["detailResearch"]+=note
k["meta"]["researchedAt"]="2027-01-02"
P.write_text(json.dumps(k,ensure_ascii=False,indent=1))
print("builds",len(k["builds"]),"last",k["builds"][-1]["id"])
