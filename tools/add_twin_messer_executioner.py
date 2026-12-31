#!/usr/bin/env python3
"""Add build #33 Twin Messer Executioner (Jack decided 2027-01-01). NO PUSH.
Shadow/Assassin dual One Hand Sword (Messer x2) physical crit Eviscerate.
No Commander Sword, no Benevolence, no Agnar. Custom/untested on Assassin.
Idempotent: replaces build by id, appends sources/icons if missing.
Then run: python3 research_engine.py export
"""
import copy, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"
k = json.loads(P.read_text())
MOB = "https://cdn.poe2db.tw/image/Art/2DItems/Weapons/OneHandWeapons/OneHandSwords/Basetypes/"
ICONS = {
 "Messer": (MOB+"1HSword09.webp", "poe2db Messer page image, checked 2027-01-01"),
 "Kopis": (MOB+"1HSword11.webp", "poe2db one hand sword base art path, cross-checked Mobalytics database list, checked 2027-01-01"),
 "Sabre": (MOB+"1HSword04.webp", "poe2db one hand sword base art path, cross-checked Mobalytics database list, checked 2027-01-01"),
 "Machete": (MOB+"1HSword07.webp", "poe2db one hand sword base art path, cross-checked Mobalytics database list, checked 2027-01-01"),
}
for name,(url,src) in ICONS.items():
    k.setdefault("gemIcons", {})[name] = {"iconUrl": url, "iconSource": src}

SRC = [
 ("https://mobalytics.gg/poe-2/database/weapons/messer","Mobalytics database Messer: required level 77, 78 Strength, 98 Dexterity, Physical Damage 52-78, Critical Hit Chance 5%, Attacks per Second 1.50, checked 2027-01-01"),
 ("https://mobalytics.gg/poe-2/database/one-handed-swords","Mobalytics database one-handed sword bases list (Kopis, Sabre, Machete, Messer), checked 2027-01-01"),
 ("https://poe2db.tw/us/Eviscerate","poe2db Eviscerate gem data, checked 2027-01-01"),
 ("https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/Shinojigen-4243/KeidzuOdyssey","poe.ninja level 97 Eviscerate Assassin reference (Giant's Blood Agnar version; ascendancy/support pattern only, not copied), checked 2027-01-01"),
 ("https://www.poe2wiki.net/wiki/Dual_wielding","PoE2 Wiki dual wielding mechanics: both weapons hit separately, average Attack Speed, checked 2027-01-01"),
]
have = {s["url"] for s in k["sources"]}
for url,note in SRC:
    if url not in have:
        k["sources"].append({"name":note,"type":"database","url":url,"use":"Twin Messer Executioner #33 derived, checked 2027-01-01"})

NODE_IDS = [52980,44343,55276,13411,5702,24647,56045,11604,17088,42750,37691,56453,43691,21746,32701,26598,14658,12253,41017,45012,64462,53150,16387,51741,57821,31765,722,29959,60362,56265,61196,13419,14958,17548,48198,15975,62984,35696,24070,58397,2334,65091,51707,62841,53941,17283,19156,16705,42379,3463,4328,24165,8908,13711,30562,26034,42805,56838,34324,33366,10944,55193,29517,65009,60505,28050,21280,30047,18882,26786,14340,58109,65424,63267,50273,4377,45488,3131,2394,17686,43575,41512,18451,13341,63255,19880,11472,40270,14262,15671,48773,41873,55995,57970,21537,42250,16484,18923,24922,34201,17316,62986,60173,4238,2408,56761,48531,13987,7604,19074,17372,17118,27078,30323,9005,10201,34621,38541,61601,55088,34168,8975,10364]
assert len(NODE_IDS)==123 and len(set(NODE_IDS))==123
ASC_IDS = [43404,1053,49159,12799,36460,29307,25344,11312]

def gear(slot,name,req,min_stats,why,downside,price="Check live trade before buying; no price promised.",icon=None):
    r={"slot":slot,"name":name,"req":req,"status":"RECOMMENDED","minStats":min_stats,"why":why,"downside":downside,"price":price}
    if icon: r["iconUrl"],r["iconSource"]=ICONS[icon]
    return r

MESSER_STATS=("Each sword, legal rare limit 3 prefixes + 3 suffixes. Prefixes: increased Physical Damage 120% minimum, 150% or higher good; "
 "Adds Physical Damage to Attacks high roll; third prefix Adds Cold Damage to Attacks or Adds Lightning Damage to Attacks only if cheap, otherwise a useful physical damage hybrid roll. "
 "Suffixes: increased Attack Speed 15% minimum, 20% or higher good; increased Critical Hit Chance 20% minimum, 30% or higher good; +2 to Level of all Melee Skills minimum, +3 or higher good. "
 "Minimum test target 450 physical damage per second or higher each sword; good target 600 or higher each. Both swords close in damage and speed.")
ROWS=[
 gear("Weapon Set I main sword","Rare Messer One Hand Sword (main hand)","Required level 77, 78 Strength, 98 Dexterity; base Physical Damage 52-78, Attacks per Second 1.50, Critical Hit Chance 5%",MESSER_STATS,
  "Final base Jack chose. Both weapons hit separately on Eviscerate, so two equal swords beat one strong plus one weak sword. Dual wield Attack Speed uses the average of both weapons.",
  "Downside: physical damage is reduced by enemy Armour; no freeze defence; two good rare swords cost more than one Agnar or two Benevolence; do not buy before level 77 and 98 Dexterity are ready.",icon="Messer"),
 gear("Weapon Set I second sword","Rare Messer One Hand Sword (off hand)","Required level 77, 78 Strength, 98 Dexterity; base Physical Damage 52-78, Attacks per Second 1.50, Critical Hit Chance 5%",MESSER_STATS,
  "Second separate Eviscerate hit. Match the main hand damage and speed closely.",
  "Downside: a slow or weak off hand drags the whole skill down because Attack Speed is averaged.",icon="Messer"),
 gear("Weapon Set II Engage","Greentusk Sanctuary Sword (main hand, Engage set)","Required level 10, 11 Strength, 15 Dexterity","Damage roll does not matter. Buy any cheap copy; the Parried mechanic is the reason for the pair.",
  "Main-hand Greentusk makes Engage hits count as consuming Parried without removing it, so Engage fills Frenzy Charges without manually pressing Parry.",
  "Downside: Engage damage is tiny on this set; never Eviscerate while this set is active. Lock Engage to Weapon Set II and Eviscerate to Weapon Set I so swapping is automatic."),
 gear("Off hand Weapon Set II Engage","Greentusk Sanctuary Sword (off hand, Engage set)","Required level 10, 11 Strength, 15 Dexterity","Damage roll does not matter. Buy any cheap copy.",
  "Off-hand Greentusk makes Engage apply Parried on hit. Together with the main-hand copy, one Engage press fills Frenzy Charges.",
  "Downside: both copies are required; one Greentusk alone does not run the engine."),
 gear("Helmet","Rare Evasion and Energy Shield helmet","Buy at your current level; endgame base required level about 65-75, check the listing","Legal rare limit 3 prefixes + 3 suffixes. Minimum: maximum Life +120 or higher; Evasion Rating and Energy Shield hybrid defence roll; one elemental resistance +30% or higher. Recommended: maximum Life +150 or higher; two elemental resistances +35% or higher; Chaos Resistance +15% or higher; Dexterity or Strength if attributes are short.",
  "Subterfuge Mask passive gives Evasion Rating per item Energy Shield on helmet, so a hybrid helmet pays twice.",
  "Downside: hybrid helmet Life rolls compete with defence prefixes; cap resistances on other slots if needed."),
 gear("Body armour","Rare Evasion and Energy Shield body armour","Buy at your current level; endgame base required level about 65-75, check the listing","Legal rare limit 3 prefixes + 3 suffixes. Minimum: maximum Life +150 or higher; increased Evasion and Energy Shield 60% or higher; Fire Resistance, Cold Resistance and Lightning Resistance from the whole gear set capped at 75% each. Recommended: maximum Life +200 or higher; increased Evasion and Energy Shield 90% or higher; Chaos Resistance +20% or higher; Spirit +30 or higher only if a fourth persistent skill is wanted later.",
  "Spectral Ward passive gives maximum Energy Shield per item Evasion on body armour. Evasion plus Energy Shield plus Ghost Dance is the defence layer.",
  "Downside: no Armour base, so physical hits that land hurt; Evasion, Ghost Shrouds, Wind Dancer knockback and Life pool must carry."),
 gear("Gloves","Rare Evasion and Energy Shield gloves with Melee Skill levels","Buy at your current level; + to Level of all Melee Skills roll needs a high item level, check the listing","Legal rare limit 3 prefixes + 3 suffixes. Minimum: +1 to Level of all Melee Skills; maximum Life +80 or higher; one elemental resistance +30% or higher. Recommended: +2 to Level of all Melee Skills; maximum Life +110 or higher; increased Attack Speed 10% or higher; two resistances +30% or higher.",
  "Melee Skill levels raise Eviscerate and Engage damage directly and are the strongest glove suffix for this build.",
  "Downside: +2 Melee Skill gloves with Life and resistances are expensive; buy +1 first and upgrade later."),
 gear("Boots","Rare Evasion and Energy Shield boots","Buy at your current level; endgame base required level about 65-75, check the listing","Legal rare limit 3 prefixes + 3 suffixes. Minimum: increased Movement Speed 25% or higher; maximum Life +100 or higher; one elemental resistance +30% or higher. Recommended: increased Movement Speed 30% or higher; maximum Life +130 or higher; two resistances +35% or higher; Dexterity if short of 98.",
  "Movement Speed is map speed between packs; Engage already teleports into the pack.",
  "Downside: 30% Movement Speed plus Life plus two resistances is a premium combination; accept 25% while levelling."),
 gear("Belt","Rare Life and resistance belt first; Coward's Legacy later only if Chaos Resistance stays safe","Rare belt buy at your current level; Coward's Legacy required level check on listing before buying","Rare belt minimum: maximum Life +120 or higher; two elemental resistances +30% or higher; Strength or Dexterity if attributes are short. Recommended: maximum Life +160 or higher; Chaos Resistance +20% or higher. Coward's Legacy later: only equip after checking Chaos Resistance with its Despair curse applied; Execute III support is only used after Coward's Legacy is equipped, otherwise keep Vampirism.",
  "Belt is the cheapest big Life and resistance slot while levelling. Coward's Legacy enables the Execute III low-Life damage stage later.",
  "Downside: Coward's Legacy curses you with Despair and lowers Chaos Resistance; equipping it early can kill you. Skip it until Chaos Resistance is safely capped after the curse."),
 gear("Amulet","Rare amulet with Melee Skill levels, Life, Spirit and Critical Damage Bonus","Buy at your current level; + to Level of all Melee Skills roll needs a high item level, check the listing","Legal rare limit 3 prefixes + 3 suffixes. Minimum: +1 to Level of all Melee Skills; maximum Life +80 or higher; one elemental resistance +25% or higher. Recommended: +2 or +3 to Level of all Melee Skills; maximum Life +110 or higher; Spirit +30 or higher; Critical Damage Bonus +25% or higher; Dexterity or Strength if short.",
  "Amulet carries Melee Skill levels plus Critical Damage Bonus, the two biggest damage multipliers after the swords.",
  "Downside: every wanted stat on one amulet is expensive; buy Melee levels plus Life first, add Spirit and Critical Damage Bonus later."),
 gear("Ring 1","Rare ring with added Physical Damage, Life and resistances","Buy at your current level","Legal rare limit 3 prefixes + 3 suffixes. Minimum: Adds Physical Damage to Attacks; maximum Life +70 or higher; one elemental resistance +30% or higher. Recommended: high Adds Physical Damage to Attacks roll; maximum Life +90 or higher; two resistances +30% or higher; Critical Damage Bonus if cheap.",
  "Flat added Physical Damage is multiplied by both swords hitting separately.",
  "Downside: flat damage plus Life plus two resistances on one ring is premium; split resistances across both rings."),
 gear("Ring 2","Rare ring with added Physical Damage, Life and resistances","Buy at your current level","Legal rare limit 3 prefixes + 3 suffixes. Minimum: Adds Physical Damage to Attacks; maximum Life +70 or higher; Chaos Resistance +15% or higher or one elemental resistance +30% or higher. Recommended: high Adds Physical Damage to Attacks roll; maximum Life +90 or higher; Chaos Resistance +25% or higher; Dexterity or Strength if short of 98 Dexterity or 78 Strength.",
  "Second ring finishes resistance caps and attribute requirements for the Messer pair.",
  "Downside: do not sacrifice the 98 Dexterity requirement for damage; an unequippable Messer does zero damage."),
 gear("Charms","Thawing Charm and Stone Charm","Check required level on each charm listing","Minimum: Thawing Charm for Freeze immunity window; Stone Charm for Stun protection window. Recommended: add a third charm for Bleeding or Poison if belt charm slots allow.",
  "Freeze and Stun are the two stops that break the Engage into Eviscerate rhythm.",
  "Downside: charm charges are limited; they are a safety window, not permanent immunity."),
 gear("Jewels","Rare jewels with Critical Damage Bonus, Attack Speed, Life and resistances","Check required level on each jewel listing","Minimum per jewel: Critical Damage Bonus or increased Attack Speed plus maximum Life or a resistance. Recommended: Critical Damage Bonus, increased Critical Hit Chance, increased Attack Speed while Dual Wielding, and maximum Life on the same jewel if affordable.",
  "Jewel sockets on the derived tree convert spare points into crit and Life.",
  "Downside: perfect four-stat jewels are chase items; buy two useful stats first."),
]
for i,r in enumerate(ROWS,1):
 r2={"order":i}; r2.update(r); ROWS[i-1]=r2

def stage(name,levels,note,rows): return {"stage":name,"levels":levels,"note":note,"rows":rows}
def srow(slot,name,req,min_stats,icon=None):
    r={"slot":slot,"name":name,"req":req,"status":"CHECKPOINT","minStats":min_stats}
    if icon: r["iconUrl"],r["iconSource"]=ICONS[icon]
    return r
GP_STAGES=[
 stage("Stage 41 · Eviscerate starts","41","Pack test: 1 Engage + 1 Eviscerate clears a normal pack. Three Eviscerate presses for one pack means swords, tree or gear are too weak; fix before pushing tier.",[
  srow("Weapon Set I main sword","Best rare One Hand Sword you can equip at level 41","Check required level, Strength and Dexterity on the listing","Highest physical damage per second you can afford; increased Physical Damage and increased Attack Speed first."),
  srow("Weapon Set I second sword","Matching rare One Hand Sword","Check required level, Strength and Dexterity on the listing","Close in damage and speed to the main hand; both weapons hit separately."),
  srow("Weapon Set II Engage","Greentusk Sanctuary Sword x2","Required level 10, 11 Strength, 15 Dexterity","Any cheap copies; Parried mechanic only."),
  srow("Body armour","Rare Evasion and Energy Shield body armour","Buy at your current level","Maximum Life, resistances toward 75% caps."),
  srow("Boots","Rare boots with Movement Speed","Buy at your current level","Increased Movement Speed 20% or higher while levelling, maximum Life, one resistance."),
 ]),
 stage("Stage 51 · Kopis","51","Kopis base Critical Hit Chance 8% helps the crit build before Messer. Same pack test: 1 Engage + 1 Eviscerate per normal pack.",[
  srow("Weapon Set I main sword","Rare Kopis One Hand Sword","Required level 51; check Strength and Dexterity on the listing","Base Critical Hit Chance 8%. Search increased Physical Damage 100% or higher, increased Attack Speed 12% or higher, increased Critical Hit Chance 20% or higher.",icon="Kopis"),
  srow("Weapon Set I second sword","Rare Kopis One Hand Sword","Required level 51; check Strength and Dexterity on the listing","Match main hand damage and speed.",icon="Kopis"),
  srow("Weapon Set II Engage","Greentusk Sanctuary Sword x2","Required level 10, 11 Strength, 15 Dexterity","Keep the same pair; no upgrade needed."),
  srow("Gloves","Rare gloves, +1 to Level of all Melee Skills if affordable","Check listing","Maximum Life and one resistance minimum."),
  srow("Amulet","Rare amulet, +1 to Level of all Melee Skills if affordable","Check listing","Maximum Life and one resistance minimum."),
 ]),
 stage("Stage 71 · Sabre","71","Sabre stage before Messer. Start planning 98 Dexterity and 78 Strength now so level 77 is not blocked.",[
  srow("Weapon Set I main sword","Rare Sabre One Hand Sword","Required level 71; check Strength and Dexterity on the listing","Increased Physical Damage 120% or higher, increased Attack Speed 15% or higher, increased Critical Hit Chance 20% or higher.",icon="Sabre"),
  srow("Weapon Set I second sword","Rare Sabre One Hand Sword","Required level 71; check Strength and Dexterity on the listing","Match main hand damage and speed.",icon="Sabre"),
  srow("Weapon Set II Engage","Greentusk Sanctuary Sword x2","Required level 10, 11 Strength, 15 Dexterity","Keep the same pair."),
  srow("Body armour","Rare Evasion and Energy Shield body armour upgrade","Buy at your current level","Maximum Life +150 or higher, resistances capped at 75% from the whole set."),
  srow("Ring 1","Rare ring with Adds Physical Damage to Attacks","Buy at your current level","Maximum Life and resistances; Dexterity if short of 98."),
 ]),
 stage("Stage 75 · Machete temporary, only if cheap","75","Machete is a temporary stage only if cheap; slower Attacks per Second 1.35. Skip it and save currency for Messer if prices are close.",[
  srow("Weapon Set I main sword","Rare Machete One Hand Sword, only if cheap","Required level 75; check Strength and Dexterity on the listing","Only buy if clearly cheaper than waiting two levels for Messer; do not overspend here.",icon="Machete"),
  srow("Weapon Set I second sword","Rare Machete One Hand Sword, only if cheap","Required level 75; check Strength and Dexterity on the listing","Match main hand; skip the stage entirely if expensive.",icon="Machete"),
  srow("Weapon Set II Engage","Greentusk Sanctuary Sword x2","Required level 10, 11 Strength, 15 Dexterity","Keep the same pair."),
 ]),
 stage("Stage 77 · Twin Messer final base","77","Final base Jack chose. Do not buy the pair before level 77, 78 Strength and 98 Dexterity are all ready. Pack test again at this stage before raising map tier.",[
  srow("Weapon Set I main sword","Rare Messer One Hand Sword","Required level 77, 78 Strength, 98 Dexterity",MESSER_STATS,icon="Messer"),
  srow("Weapon Set I second sword","Rare Messer One Hand Sword","Required level 77, 78 Strength, 98 Dexterity",MESSER_STATS,icon="Messer"),
  srow("Weapon Set II Engage","Greentusk Sanctuary Sword x2","Required level 10, 11 Strength, 15 Dexterity","Keep the same pair forever; damage roll never matters."),
  srow("Belt","Rare Life and resistance belt; Coward's Legacy later only if Chaos Resistance stays safe","Check listing","Execute III only after Coward's Legacy; otherwise Vampirism."),
 ]),
]

WIKI="https://www.poe2wiki.net/images/"
SLOT_ICONS={
 "Weapon Set II Engage":{"iconUrl":WIKI+"4/4b/Greentusk_inventory_icon.png","iconSource":"PoE2 Wiki file: Greentusk inventory icon.png"},
 "Off hand Weapon Set II Engage":{"iconUrl":WIKI+"4/4b/Greentusk_inventory_icon.png","iconSource":"PoE2 Wiki file: Greentusk inventory icon.png"},
 "Helmet":{"iconUrl":WIKI+"9/94/Ancestral_Mail_inventory_icon.png","iconSource":"PoE2 Wiki representative helmet icon; exact hybrid helmet art not in verified set"},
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

for r in ROWS:
    if "iconUrl" not in r and r["slot"] in SLOT_ICONS: r.update(SLOT_ICONS[r["slot"]])
for st in GP_STAGES:
    for r in st["rows"]:
        if "iconUrl" not in r:
            r.update(SLOT_ICONS.get(r["slot"], {"iconUrl":ICONS["Messer"][0],"iconSource":"poe2db Messer base art, representative One Hand Sword icon for levelling stage"}))
detail={
 "basis":"original-derived",
 "confidence":"medium-low: physical Eviscerate core proven on other ascendancies, exact Twin Messer Assassin version custom and untested in Jack hands",
 "verification":"Researched 2027-01-01: Mobalytics database Messer and one-handed swords, poe2db Eviscerate, poe.ninja level 97 Eviscerate Assassins for ascendancy and support pattern, PoE2 Wiki dual wielding. Tree derived from repo GGG planner data tag 1.0.0 fetched 2026-12-25; game patch 1.0.1 gap labelled. No Commander Sword, no Benevolence, no Agnar by Jack decision 2027-01-01.",
 "sources":[{"creator":"checked 2027-01-01","title":n,"url":u} for u,n in SRC],
 "leveling":[
  "Level 1-40: level with any Shadow skill that clears; Eviscerate starts at level 41 (gem level 11 requires character level 41, 41 Strength, 41 Dexterity). Strength is the early constraint on Shadow (starting 7 Strength, 11 Dexterity, 11 Intelligence); take Strength on tree and gear early.",
  "Level 41 checkpoint: Engage (Greentusk pair, Weapon Set II) into Eviscerate (Weapon Set I). Pack test: 1 Engage + 1 Eviscerate clears a normal pack. If three Eviscerate presses are needed for one pack, swords, tree or gear are too weak; stop and fix before pushing map tier.",
  "Level 51 Kopis stage: base Critical Hit Chance 8% pair. Level 71 Sabre stage. Level 75 Machete only if cheap. Level 77 Messer + Messer final base, requires 78 Strength and 98 Dexterity; plan attributes from level 71.",
  "Engage gem level 16 gives 3 Frenzy Charges per full Engage (gem levels 1-7 give 1, 8-15 give 2, 16 or higher give 3). Stop levelling Engage at 16 unless attributes are free.",
  "Do not buy the Messer pair before you can equip both. A sword in the stash does zero damage."],
 "ascendancyOrder":[
  "1. Prospero's Blade (first trial)",
  "2. Reaper's Touch (15% more damage against Rare and Unique enemies; culls Normal and Magic enemies by spending stacks)",
  "3. Soul Collector (behind Reaper's Touch)",
  "4. Elusive Shade / Into The Shadows (take this third instead of Soul Collector if dying while levelling, Soul Collector last)",
  "Skip for this sword build: Lethal Venom, First Blood, Dark Fortune."],
 "passivePriorities":[
  "Shadow start, north-east tree: Killer Instinct, Honed Blade, Throatseeker (50% increased Critical Damage Bonus but 20% reduced Critical Hit Chance; Assassin crit and sword Critical Hit Chance must compensate), Moment of Truth, Assassinate (Shadow variant of node 34168), Finish the Job.",
  "Defence: Mindful Awareness, Enhanced Reflexes, Immaterial, Inner Faith, Spectral Ward, Subterfuge Mask; Evasion plus Energy Shield hybrid gear.",
  "Dual wield and sword speed: Cross Strike, Blade Flurry, Versatile Arms, Rapid Strike, Reaching Strike, Heavy Weaponry.",
  "Frenzy and Rage engine: Savagery, Frenetic, Fervour (+1 Maximum Frenzy Charges), Short Temper (Gain Rage on Melee Hit after spending a Frenzy Charge recently; feeds Rageforged II).",
  "Attributes: Proficiency (+25 Dexterity) is on the path; attribute nodes take Strength or Dexterity as needed for 78 Strength and 98 Dexterity at level 77.",
  "Derived and untested allocation: 123 points from repo GGG planner data tag 1.0.0, game patch 1.0.1 gap labelled. Not copied from a guide author."],
 "keyUniques":[
  "Greentusk Sanctuary Sword x2 (required level 10, 11 Strength, 15 Dexterity): the Engage charge engine, damage roll does not matter.",
  "Coward's Legacy belt later, only if Chaos Resistance remains safe after its Despair curse; enables Execute III. Until then rare Life and resistance belt plus Vampirism.",
  "No Commander Sword, no Benevolence, no Agnar: Jack decision 2027-01-01. Weapons are rare Messer One Hand Swords."],
 "rotation":[
  "Maps, 2 buttons: Engage (Weapon Set II Greentusk pair fills Frenzy Charges and Rage) then Eviscerate (Weapon Set I Messer pair spends charges; both swords hit separately).",
  "Boss optional third button: Assassin's Mark first, then Engage, Eviscerate, repeat.",
  "Rending Dash is optional escape and movement only, not core rotation.",
  "Always on, never press in rotation: Herald of Ash, Ghost Dance, Wind Dancer (30 Spirit each, 90 Spirit total).",
  "Lock Eviscerate to Weapon Set I and Engage to Weapon Set II so weapon swapping is automatic."],
 "defenses":[
  "Evasion Rating plus Energy Shield hybrid gear, Ghost Dance Ghost Shrouds recover Energy Shield based on Evasion when hit, Wind Dancer Evasion stages and Gale Force knockback when hit.",
  "Life pool from every rare slot; Fire, Cold and Lightning Resistance capped at 75% from the whole gear set; Chaos Resistance as high as affordable, mandatory check before Coward's Legacy.",
  "Thawing Charm and Stone Charm for Freeze and Stun windows.",
  "Downside: no Armour base and no shield block; physical hits that land hurt. Do not stand in boss slams."],
 "budgetUpgrades":[
  "Buy order: 1) Greentusk pair (cheap, engine first). 2) Level 41 rare sword pair. 3) Boots with Movement Speed and Life. 4) Body armour Life and resistances. 5) Level 51 Kopis pair. 6) Gloves and amulet +1 to Level of all Melee Skills. 7) Rings with Adds Physical Damage to Attacks. 8) Level 71 Sabre pair. 9) Level 77 Messer pair, minimum 450 physical damage per second each. 10) +2 Melee Skill gloves and amulet. 11) Messer upgrade to 600 or higher physical damage per second each. 12) Coward's Legacy plus Execute III only after Chaos Resistance check.",
  "Skip: Machete stage if expensive, Commander Sword, Benevolence, Agnar, Herald of Ice (cold build only), Herald of Blood (needs Blood Loss setup not planned here), Infernal Cry and War Banner and Sandblast (extra buttons, skip until boss damage test fails), Berserk (high Strength and toggle management).",
  "Check live trade before every buy; no prices are promised on this page."],
 "endgameScaling":[
  "Eviscerate gem level and 20% quality (4 strikes per Frenzy Charge consumed at 20% quality), + to Level of all Melee Skills on both swords, gloves and amulet.",
  "Messer pair from 450 to 600 or higher physical damage per second each, matched damage and speed.",
  "Critical Damage Bonus on amulet, rings and jewels; Throatseeker and Moment of Truth scale crit payoff.",
  "Coward's Legacy plus Execute III stage after Chaos Resistance is safe; Killer Instinct low-Life damage then applies.",
  "Untested ceiling: no damage, map speed or boss speed number is promised for this exact Assassin version until Jack plays the pack and boss tests."],
 "mappingTips":[
  "Engage into the pack, Eviscerate once, move. Killing blows add strikes (Normal +1, Magic +2, Rare and Unique +3), so dense packs chain.",
  "Pack test every stage: 1 Engage + 1 Eviscerate per normal pack. Three presses means fix gear before raising tier.",
  "GPU-light note for GTX 1660 SUPER: two-button melee with no minion army, no persistent burning ground and no herald explosion chain like Oil Grenade; Herald of Ash overkill explosions still need a temperature and frames per second check in dense maps."],
 "bossingTips":[
  "Assassin's Mark, Engage, Eviscerate, repeat. Reaper's Touch gives 15% more damage against Rare and Unique enemies.",
  "Physical damage is reduced by boss Armour and there is no freeze defence like the Agnar cold version; boss kill time is untested on Assassin and must be measured, not promised.",
  "If boss damage fails the test, Sandblast is the first optional extra button to reconsider; it is skipped in the simple version."],
 "gaps":[
  "CUSTOM AND UNTESTED on Assassin: physical Eviscerate support core is proven on other ascendancies (Duelist Master at Arms ladder builds), this exact Twin Messer Assassin version is not proven in Jack hands.",
  "Passive tree derived from repo GGG planner data tag 1.0.0 (fetched 2026-12-25); game patch is 1.0.1, gap labelled. Allocation is derived, not an exact poe.ninja Assassin tree copy.",
  "Gem-level attribute warning: do not level Wind Dancer or Herald of Ash to gem level 20 blindly. High gem levels require very high Dexterity (Wind Dancer about 157 Dexterity at level 20 in checked sources) and very high Strength (Herald of Ash up to about 157 Strength). Keep persistent skill gem levels where attributes pass; Ghost Dance needs Dexterity and Intelligence, keep it moderate.",
  "Spirit: Herald of Ash 30 + Ghost Dance 30 + Wind Dancer 30 = 90 Spirit; campaign Spirit rewards total 100, leaving 10 spare before gear Spirit.",
  "Prices not checked for this page; check live trade with listing age before buying. Messer pair cost is the main budget risk.",
  "Pack kill, boss kill, GPU temperature and death rate at levels 41, 51, 71, 75 and 77 are test checkpoints, not promised results."],
 "gemLinks":[
  {"skill":"Eviscerate","supports":["Close Combat II","Heightened Charges","Momentum","Rageforged II","Heft","Vampirism"],
   "notes":"MAIN DAMAGE, Weapon Set I Messer pair, both swords hit separately. Six support slots shown like the in-game skill menu. Rageforged II spends Rage; Rage III on Engage plus Short Temper passive are the Rage sources. Later stage: replace Vampirism with Execute III only after Coward's Legacy is equipped and Chaos Resistance is safe. Eviscerate needs at least 1 Frenzy Charge; 20% quality gives 4 strikes per charge consumed."},
  {"skill":"Engage","supports":["Charge Profusion II","Ancestral Call II","Ancestral Advantage","Rapid Attacks II","Rage III"],
   "notes":"CHARGE ENGINE, Weapon Set II Greentusk pair. Five support slots. Gem level 16 stop point for 3 Frenzy Charges. Rage III here feeds Rageforged II on Eviscerate."},
  {"skill":"Herald of Ash","supports":[],"notes":"Always on, 30 Spirit. Overkill explosion and Ignite pack help. Do not level to gem level 20 blindly; high levels need very high Strength. Keep gem level where Strength passes."},
  {"skill":"Ghost Dance","supports":[],"notes":"Always on, 30 Spirit. Ghost Shrouds recover Energy Shield based on Evasion when hit. Needs Dexterity and Intelligence; keep gem level moderate."},
  {"skill":"Wind Dancer","supports":[],"notes":"Always on, 30 Spirit. Evasion stages and Gale Force knockback when hit. Do not level to gem level 20 blindly; level 20 needs about 157 Dexterity in checked sources. Keep gem level where Dexterity passes."},
  {"skill":"Assassin's Mark","supports":[],"notes":"Boss only, optional third button. Apply before Engage and Eviscerate on Rare and Unique enemies."},
  {"skill":"Rending Dash","supports":[],"notes":"Optional escape and movement only. Not core rotation, skip if buttons feel crowded."}],
 "gearBySlot":[dict({"slot":r["slot"],"priorities":r["why"],"budgetOption":r["name"]+" — "+r["req"],"endgameOption":r["minStats"]}, **({"iconUrl":r["iconUrl"],"iconSource":r["iconSource"]} if "iconUrl" in r else SLOT_ICONS.get(r["slot"],{}))) for r in ROWS],
 "gemPickOrderBasis":"derived","gemPickOrderConfidence":"medium-low, derived from proven physical Eviscerate core on other ascendancies; exact Assassin order untested",
 "gemPickOrderGaps":["Exact uncut gem drop order in campaign not verified; pick by tier availability.","Support tier availability by character level must be checked in game before spending."],
 "gemPickOrder":[
  {"order":1,"when":"Level 41","gemType":"skill","pick":"Eviscerate","why":"Main damage, tier 11, starts at character level 41"},
  {"order":2,"when":"Before level 41","gemType":"skill","pick":"Engage","why":"Frenzy Charge engine with Greentusk pair, gem level 16 stop"},
  {"order":3,"when":"When Spirit allows","gemType":"spirit","pick":"Herald of Ash","why":"30 Spirit, overkill pack help, keep gem level where Strength passes"},
  {"order":4,"when":"When Spirit allows","gemType":"spirit","pick":"Ghost Dance","why":"30 Spirit, Energy Shield recovery on hit"},
  {"order":5,"when":"When Spirit allows","gemType":"spirit","pick":"Wind Dancer","why":"30 Spirit, Evasion and knockback, keep gem level where Dexterity passes"},
  {"order":6,"when":"Support tier available","gemType":"support","pick":"Close Combat II","why":"Eviscerate melee damage","forSkill":"Eviscerate"},
  {"order":7,"when":"Support tier available","gemType":"support","pick":"Heightened Charges","why":"Eviscerate charge payoff","forSkill":"Eviscerate"},
  {"order":8,"when":"Support tier available","gemType":"support","pick":"Momentum","why":"Eviscerate damage while moving between strikes","forSkill":"Eviscerate"},
  {"order":9,"when":"Support tier available","gemType":"support","pick":"Rage III","why":"Engage Rage source for Rageforged II","forSkill":"Engage"},
  {"order":10,"when":"After Rage III","gemType":"support","pick":"Rageforged II","why":"Eviscerate spends Rage for more damage","forSkill":"Eviscerate"},
  {"order":11,"when":"Support tier available","gemType":"support","pick":"Heft","why":"Eviscerate physical damage","forSkill":"Eviscerate"},
  {"order":12,"when":"Support tier available","gemType":"support","pick":"Vampirism","why":"Eviscerate sustain until Coward's Legacy stage","forSkill":"Eviscerate"},
  {"order":13,"when":"Support tier available","gemType":"support","pick":"Charge Profusion II","why":"Engage Frenzy Charge generation","forSkill":"Engage"},
  {"order":14,"when":"Support tier available","gemType":"support","pick":"Ancestral Call II","why":"Engage extra strikes","forSkill":"Engage"},
  {"order":15,"when":"Support tier available","gemType":"support","pick":"Ancestral Advantage","why":"Engage strike damage","forSkill":"Engage"},
  {"order":16,"when":"Support tier available","gemType":"support","pick":"Rapid Attacks II","why":"Engage speed","forSkill":"Engage"},
  {"order":17,"when":"Boss stage","gemType":"skill","pick":"Assassin's Mark","why":"Boss optional third button"},
  {"order":18,"when":"Optional","gemType":"skill","pick":"Rending Dash","why":"Escape and movement only"},
  {"order":19,"when":"After Coward's Legacy","gemType":"support","pick":"Execute III","why":"Replaces Vampirism only after Coward's Legacy and Chaos Resistance check","forSkill":"Eviscerate"},
  {"order":20,"when":"When sockets allow","gemType":"jeweller","pick":"Greater Jeweller's Orb","why":"Open Eviscerate and Engage support slots first","forSkill":"Eviscerate"}],
 "treeAllocation":{"class":"Shadow","ascendancy":"Shadow1","ascendancyName":"Assassin",
  "nodeIds":NODE_IDS,"points":123,"ascendancyNodeIds":ASC_IDS,"ascendancyPoints":8,
  "coreNodeIds":NODE_IDS[:85],"corePoints":85,
  "stages":{"leveling":NODE_IDS[:55],"core":NODE_IDS[:85],"earlyMaps":NODE_IDS[:105],"endgame":NODE_IDS},
  "basis":"derived-from-priorities","confidence":"medium-low, derived and untested on Assassin",
  "source":"Repo GGG official poe2-skilltree-export tag 1.0.0 commit 73854d1d3484e99dac5a4f82f3b6e0ab9ee45c18 fetched 2026-12-25; game patch 1.0.1 gap labelled",
  "gaps":["Derived shortest-path allocation from Shadow start, not an exact poe.ninja Assassin tree copy.","Planner tree 1.0.0 versus game 1.0.1; verify node names in game before refunding."],
  "attributeNote":"Plan 78 Strength and 98 Dexterity by level 77 for Messer pair; Proficiency +25 Dexterity on path, attribute nodes take Strength or Dexterity as needed.",
  "note":"Shadow start node 44683 excluded from nodeIds following existing site convention. Targets: Killer Instinct, Honed Blade, Throatseeker, Moment of Truth, Mindful Awareness, Enhanced Reflexes, Immaterial, Inner Faith, Spectral Ward, Subterfuge Mask, Cross Strike, Blade Flurry, Heavy Weaponry, Savagery, Frenetic, Fervour, Versatile Arms, Rapid Strike, Reaching Strike, Short Temper, Finish the Job, Assassinate (Shadow variant).",
  "targets":[{"name":'Killer Instinct',"id":56453,"role":"core","why":'Killer Instinct derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Honed Blade',"id":53150,"role":"core","why":'Honed Blade derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Throatseeker',"id":56265,"role":"core","why":'Throatseeker derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Moment of Truth',"id":17548,"role":"core","why":'Moment of Truth derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Mindful Awareness',"id":62984,"role":"core","why":'Mindful Awareness derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Enhanced Reflexes',"id":51707,"role":"core","why":'Enhanced Reflexes derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Immaterial',"id":19156,"role":"core","why":'Immaterial derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Inner Faith',"id":30562,"role":"core","why":'Inner Faith derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Spectral Ward',"id":34324,"role":"core","why":'Spectral Ward derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Subterfuge Mask',"id":55193,"role":"core","why":'Subterfuge Mask derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Cross Strike',"id":45488,"role":"core","why":'Cross Strike derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Blade Flurry',"id":2394,"role":"core","why":'Blade Flurry derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Heavy Weaponry',"id":41512,"role":"core","why":'Heavy Weaponry derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Savagery',"id":63255,"role":"core","why":'Savagery derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Frenetic',"id":40270,"role":"core","why":'Frenetic derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Fervour',"id":21537,"role":"core","why":'Fervour derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Versatile Arms',"id":4238,"role":"core","why":'Versatile Arms derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Rapid Strike',"id":7604,"role":"core","why":'Rapid Strike derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Reaching Strike',"id":17372,"role":"core","why":'Reaching Strike derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Short Temper',"id":10201,"role":"core","why":'Short Temper derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Finish the Job',"id":61601,"role":"core","why":'Finish the Job derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'},{"name":'Assassinate',"id":34168,"role":"core","why":'Assassinate derived target, verify tooltip in game; planner 1.0.0, game 1.0.1'}],
  "ascendancyTargets":[{"name":"Prospero's Blade","id":1053,"why":"1. Prospero's Blade first"},{"name":"Reaper's Touch","id":12799,"why":"2. Reaper's Touch, Rare and Unique damage"},{"name":"Soul Collector","id":29307,"why":"3. Soul Collector behind Reaper's Touch"},{"name":"Into The Shadows","id":11312,"why":"4. Elusive Shade / Into The Shadows, third if dying"}]},
 "skillBar":{"basis":"suggested","note":"SUGGESTED keybinds, not official, rebind freely. Normal mapping 2 buttons: Engage, Eviscerate. Boss optional Assassin's Mark. Rending Dash optional escape. Herald of Ash, Ghost Dance, Wind Dancer always on.",
  "slots":[
   {"key":"LMB","skill":"Move","use":"Movement","stage":"Always"},
   {"key":"Q","skill":"Engage","use":"Fill Frenzy Charges and Rage, Weapon Set II","stage":"Every pack"},
   {"key":"RMB","skill":"Eviscerate","use":"Main damage, spend charges, Weapon Set I","stage":"Every pack"},
   {"key":"W","skill":"Assassin's Mark","use":"Boss only","stage":"Rare and Unique"},
   {"key":"Space","skill":"Rending Dash","use":"Optional escape","stage":"Optional"},
   {"key":"Aura","skill":"Herald of Ash","use":"Always on, 30 Spirit","stage":"Always on"},
   {"key":"Aura","skill":"Ghost Dance","use":"Always on, 30 Spirit","stage":"Always on"},
   {"key":"Aura","skill":"Wind Dancer","use":"Always on, 30 Spirit","stage":"Always on"}]},
 "gemLevelGuide":[
  {"skill":"Eviscerate","priority":"1 highest","action":"Level as attributes allow, quality 20%","target":"Highest level Strength and Dexterity pass; gem level 19 needs character level 84, 80 Strength, 80 Dexterity; gem level 20 needs character level 90, 86 Strength, 86 Dexterity","requirement":"Gem level 11 character level 41, 41 Strength, 41 Dexterity","quality":"20%","why":"Main damage; 20% quality gives 4 strikes per Frenzy Charge consumed"},
  {"skill":"Engage","priority":"2 stop at 16","action":"Level to 16 then stop","target":"16","requirement":"Check Strength and Dexterity on gem tooltip","quality":"Later","why":"3 Frenzy Charges from gem level 16"},
  {"skill":"Herald of Ash","priority":"3 careful","action":"Keep gem level where Strength passes, do not chase level 20","target":"Moderate level","requirement":"High levels need very high Strength, up to about 157 at level 20 in checked sources","quality":"Later","why":"30 Spirit overkill pack help"},
  {"skill":"Ghost Dance","priority":"3 careful","action":"Keep gem level moderate","target":"Moderate level","requirement":"Dexterity and Intelligence, check gem tooltip","quality":"Later","why":"30 Spirit Energy Shield recovery"},
  {"skill":"Wind Dancer","priority":"3 careful","action":"Keep gem level where Dexterity passes, do not chase level 20","target":"Moderate level","requirement":"Level 20 needs about 157 Dexterity in checked sources","quality":"Later","why":"30 Spirit Evasion and knockback"},
  {"skill":"Rending Dash","priority":"5 optional","action":"Keep gem level where attributes pass","target":"Moderate level","requirement":"Check gem tooltip","quality":"Later","why":"Optional escape"},
  {"skill":"Assassin's Mark","priority":"4 boss","action":"Level where Intelligence passes","target":"Moderate level","requirement":"Check gem tooltip","quality":"Later","why":"Boss optional"}],
 "gemLevelNote":"Gem level max 20 base; attribute rule: a lower gem level that you can equip beats a higher gem level that breaks Strength, Dexterity or Intelligence. Cut the gem level before buying attribute gear.",
 "gameplaySteps":{"note":"2 buttons normal mapping. Custom and untested on Assassin; pack test every checkpoint. GPU-light relative to Oil Grenade, check GTX 1660 SUPER temperature with Herald of Ash in dense maps.",
  "play":[
   {"id":"pack","title":"Pack — Engage, Eviscerate","tag":"Every pack","skills":["Engage","Eviscerate"],"steps":["Engage into the pack on Weapon Set II Greentusk pair; Frenzy Charges and Rage fill.","Eviscerate on Weapon Set I Messer pair; both swords hit separately and killing blows add strikes.","Move to next pack. One Engage plus one Eviscerate per normal pack is the pass test."]},
   {"id":"rare","title":"Rare — Mark, Engage, Eviscerate","tag":"Rare","skills":["Assassin's Mark","Engage","Eviscerate"],"steps":["Assassin's Mark on the Rare enemy.","Engage to fill charges.","Eviscerate; repeat Engage and Eviscerate until dead."]},
   {"id":"boss","title":"Boss — Mark, Engage, Eviscerate repeat","tag":"Boss","skills":["Assassin's Mark","Engage","Eviscerate"],"steps":["Assassin's Mark first.","Engage, Eviscerate, dodge the slam, repeat.","Measure kill time honestly; boss speed is untested on this Assassin version."]},
   {"id":"escape","title":"Escape — Rending Dash out","tag":"Optional","skills":["Rending Dash"],"steps":["Rending Dash out of ground effects or a bad pack.","Re-enter with Engage when safe."]}]},
 "stepByStepNote":"Checkpoints are tests, not promises. Stop and fix gear if a checkpoint fails.",
 "stepByStepGuide":[
  {"stage":"Stage 41 · Eviscerate starts","levels":"41","goal":"First pack test","gear":["Greentusk pair","Rare One Hand Sword pair"],"tree":["Shadow start toward Killer Instinct and Honed Blade"],"gems":["Eviscerate","Engage","Herald of Ash when Spirit allows"],"play":["1 Engage + 1 Eviscerate per normal pack pass test"],"ascendancy":["Prospero's Blade first"],"campaign":["Strength gear early, Shadow starts low Strength"],"rotation":["Engage then Eviscerate"],"extras":["Ghost Dance and Wind Dancer when Spirit allows"],"buyOrder":["Greentusk pair first","Sword pair second"]},
  {"stage":"Stage 51 · Kopis","levels":"51","goal":"Crit base upgrade","gear":["Rare Kopis pair, base Critical Hit Chance 8%"],"tree":["Throatseeker and Moment of Truth area"],"gems":["Engage toward gem level 16"],"play":["Repeat pack test"],"ascendancy":["Reaper's Touch second"],"campaign":["Resistances toward 75% caps"],"rotation":["Engage then Eviscerate"],"extras":["Assassin's Mark for Rare enemies"],"buyOrder":["Kopis pair","Boots Movement Speed"]},
  {"stage":"Stage 71 · Sabre","levels":"71","goal":"Pre-Messer stage, plan attributes","gear":["Rare Sabre pair","Dexterity and Strength gear toward 98 and 78"],"tree":["Fervour, Short Temper, dual wield speed nodes"],"gems":["Eviscerate quality 20% chase"],"play":["Repeat pack test, first boss kill time measure"],"ascendancy":["Soul Collector third, or Elusive Shade third if dying"],"campaign":["Chaos Resistance up before any Coward's Legacy thought"],"rotation":["Mark, Engage, Eviscerate on bosses"],"extras":["Check GPU temperature in dense maps"],"buyOrder":["Sabre pair","Gloves and amulet Melee levels"]},
  {"stage":"Stage 75 · Machete temporary","levels":"75","goal":"Only if cheap","gear":["Rare Machete pair only if cheap, otherwise save for Messer"],"tree":["Finish core allocation"],"gems":["No change"],"play":["Repeat pack test"],"ascendancy":["Last ascendancy points"],"campaign":["Do not overspend two levels before Messer"],"rotation":["Engage then Eviscerate"],"extras":["Skip stage if expensive"],"buyOrder":["Save currency for Messer pair"]},
  {"stage":"Stage 77 · Twin Messer","levels":"77","goal":"Final base equip and test","gear":["Rare Messer pair, 450 or higher physical damage per second each minimum"],"tree":["123 point derived allocation complete at high level"],"gems":["Execute III only after Coward's Legacy"],"play":["Pack test, boss test, GPU temperature test before raising tier"],"ascendancy":["Elusive Shade / Into The Shadows last, or Soul Collector last if Elusive taken third"],"campaign":["78 Strength and 98 Dexterity confirmed before buying"],"rotation":["2 buttons maps, Mark bosses"],"extras":["Coward's Legacy Chaos Resistance check"],"buyOrder":["Messer pair","Then 600 or higher physical damage per second upgrade"]}],
 "endgameGearGuide":{"title":"Twin Messer Executioner gear — one pick per slot, buy order",
  "note":"Full market search stats written out, no abbreviations. Legal rare limit 3 prefixes + 3 suffixes unless stated. Check live trade and listing age before buying; no prices promised.",
  "current":"Jack Shadow level and gear unconfirmed after 2026-12-27; adoption, purchases and respec unconfirmed. Custom and untested on Assassin.",
  "targets":["Level 41 pack test pass","Level 51 Kopis pair","Level 71 Sabre pair plus attribute plan","Level 77 Messer pair 450 or higher physical damage per second each","Resistances 75% Fire, Cold, Lightning; Chaos Resistance safe before Coward's Legacy","90 Spirit persistent skills, gem levels where attributes pass"],
  "rows":ROWS},
 "gearProgression":{"basis":"derived checkpoints, prices not checked","note":"Stage rows for the gear doll. Pack test at every stage.","stages":GP_STAGES},
}

build={
 "id":"twin-messer-executioner","name":"Twin Messer Executioner — Shadow Assassin Dual Sword Eviscerate",
 "class":"Shadow","ascendancy":"Assassin","mainSkill":"Eviscerate","kind":"ai-analysis",
 "tier":"B","mapping":4,"bossing":3,"difficulty":"Medium","budget":"High (two rare Messer swords)",
 "confidence":"medium-low","version":"1.0.1","tags":["derived","custom","untested","eviscerate","assassin","physical","crit","dual-sword","messer"],
 "creator":"CUSTOM build for Jack, decided 2027-01-01: dual One Hand Sword, no Commander Sword, no Benevolence, no Agnar. Physical Eviscerate core proven on other ascendancies; exact Twin Messer Assassin version untested in Jack hands.",
 "summary":"Jack chosen build 2027-01-01: Shadow Assassin, Weapon Set I rare Messer + Messer (required level 77, 78 Strength, 98 Dexterity), Weapon Set II Greentusk pair for Engage. Two buttons: Engage fills Frenzy Charges, Eviscerate spends them with both swords hitting separately. Herald of Ash, Ghost Dance and Wind Dancer always on, 90 Spirit total. Custom and untested on Assassin; pack test at levels 41, 51, 71, 75 and 77 before trusting map or boss speed.",
 "strengths":["2-button rotation: Engage then Eviscerate; Assassin's Mark boss only","Both Messer swords hit separately on Eviscerate; matched pair scales with flat Physical Damage, Melee Skill levels and Critical Damage Bonus","Greentusk pair removes manual Parry from the rotation","GPU-light relative to Oil Grenade on GTX 1660 SUPER: no minion army, no persistent burning ground, no herald explosion chain; Herald of Ash still needs temperature check","Physical crit identity Jack chose; no Commander Sword, no Benevolence, no Agnar"],
 "weaknesses":["CUSTOM AND UNTESTED on Assassin: no promised map speed, boss speed or damage number until Jack tests checkpoints","Physical damage reduced by enemy Armour; no freeze defence, no chaos bypass","Two good rare Messer swords cost more than one Agnar or two Benevolence; minimum 450, good 600 or higher physical damage per second each","98 Dexterity and 78 Strength required at level 77; do not buy before both attributes and level are ready","Throatseeker reduces Critical Hit Chance 20%; crit gear must compensate","Persistent skill gem levels limited by attributes; level 20 Wind Dancer and Herald of Ash need very high Dexterity and Strength"],
 "skills":["Eviscerate","Engage","Herald of Ash","Ghost Dance","Wind Dancer","Assassin's Mark","Rending Dash"],
 "supports":"Eviscerate: Close Combat II, Heightened Charges, Momentum, Rageforged II, Heft, Vampirism (Execute III later with Coward's Legacy). Engage: Charge Profusion II, Ancestral Call II, Ancestral Advantage, Rapid Attacks II, Rage III.",
 "gear":["Rare Messer One Hand Sword x2 Weapon Set I (required level 77, 78 Strength, 98 Dexterity)","Greentusk Sanctuary Sword x2 Weapon Set II Engage set (required level 10)","Evasion and Energy Shield helmet, body armour, gloves, boots; + to Level of all Melee Skills gloves and amulet","Rare Life and resistance belt first, Coward's Legacy later only if Chaos Resistance stays safe"],
 "passive":"Shadow start derived 123 points: Killer Instinct, Honed Blade, Throatseeker, Moment of Truth, Assassinate, Finish the Job, Evasion and Energy Shield defence, dual wield speed, Fervour, Short Temper. Ascendancy Prospero's Blade, Reaper's Touch, Soul Collector, Elusive Shade / Into The Shadows. Derived from GGG planner 1.0.0, game 1.0.1 gap labelled, untested.",
 "progression":{"leveling":["Level 41 Eviscerate starts, pack test 1 Engage + 1 Eviscerate","Level 51 Kopis pair, base Critical Hit Chance 8%"],
  "earlyMaps":["Level 71 Sabre pair, plan 78 Strength and 98 Dexterity","Level 75 Machete only if cheap"],
  "endgame":["Level 77 Messer pair 450 or higher physical damage per second each, upgrade to 600 or higher","Coward's Legacy plus Execute III only after Chaos Resistance check"],
  "kind":"ai-analysis","note":"Checkpoints are tests, not promises. Custom and untested on Assassin."},
 "sources":[u for u,_ in SRC],
 "verification":detail["verification"],
 "detail":detail,
}
k["builds"]=[b for b in k["builds"] if b["id"]!=build["id"]]+[build]
note=" Twin Messer Executioner #33 added 2027-01-01 (CUSTOM/UNTESTED Shadow Assassin dual Messer physical crit Eviscerate, Jack decision no Commander/Benevolence/Agnar, 33 builds)."
if "Twin Messer Executioner #33" not in k["meta"]["detailResearch"]:
    k["meta"]["detailResearch"]+=note
k["meta"]["researchedAt"]="2027-01-01"
P.write_text(json.dumps(k,ensure_ascii=False,indent=1))
print("builds",len(k["builds"]),"last",k["builds"][-1]["id"])
