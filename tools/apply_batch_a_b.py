#!/usr/bin/env python3
"""Batch A (P0 fixes) + Batch B (P1 missing systems) from
~/workspace/poe2-systems-research-2026-12-24.md (audit 2026-12-24, patch 1.0.1).
Idempotent: safe to re-run. Icons HEAD-verified 200 image/png 2026-12-24
(PoE2 Wiki hashed paths). Decay has no inventory icon (404) -> mechanics
entry with original SVG medallion per site pattern. Bosses/mechanics stay
SVG per hybrid-art rule."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"
d = json.loads(P.read_text())
W = "https://www.poe2wiki.net/images/"
ICON = {
 "Orb of Alchemy": W+"9/9f/Orb_of_Alchemy_inventory_icon.png",
 "Orb of Annulment": W+"4/4c/Orb_of_Annulment_inventory_icon.png",
 "Vaal Orb": W+"2/2c/Vaal_Orb_inventory_icon.png",
 "Orb of Chance": W+"8/86/Orb_of_Chance_inventory_icon.png",
 "Jeweller's Orbs": W+"1/18/Lesser_Jeweller's_Orb_inventory_icon.png",
 "Orb of Extraction": W+"7/73/Orb_of_Extraction_inventory_icon.png",
 "Quality currencies": W+"b/bc/Glassblower's_Bauble_inventory_icon.png",
 "Cobra Lash": W+"f/f0/Cobra_Lash_inventory_icon.png",
 "Herald of Plague": W+"0/09/Herald_of_Plague_inventory_icon.png",
 "Toxic Residue": W+"9/98/Toxic_Residue_inventory_icon.png",
 "Soulrend": W+"9/96/Soulrend_inventory_icon.png",
 "Rending Staff": W+"b/b8/Rending_Staff_inventory_icon.png",
 "Atziri's Disdain": W+"b/b5/Atziri's_Disdain_inventory_icon.png",
 "Plaguefinger": W+"5/58/Plaguefinger_inventory_icon.png",
 "Slivertongue": W+"9/96/Slivertongue_inventory_icon.png",
 "Prospero's Coin": W+"f/fd/Prospero's_Coin_inventory_icon.png",
}
SRC = "PoE2 Wiki inventory icon (HEAD-verified 2026-12-24)"

def sub_all(obj, pairs):
    if isinstance(obj, str):
        s = obj
        for a, b in pairs: s = s.replace(a, b)
        return s
    if isinstance(obj, dict): return {k: sub_all(v, pairs) for k, v in obj.items()}
    if isinstance(obj, list): return [sub_all(v, pairs) for v in obj]
    return obj

# ---------- A1 Sacred Flow sweep ----------
d = sub_all(d, [
 ("Sacred Flow (15-20 Spirit per empty charm slot in 1.0.1, was 12-18; NOT +40",
  "Sacred Flow (+40 Spirit per empty charm slot; 15-20 is Prospero's Coin's lesser mod, raised 12-18 to 15-20 in 1.0.1"),
 ("Sacred Flow 15-20 Spirit/empty charm slot (was 12-18; 3 empty = 45-60 Spirit, not 120)",
  "Sacred Flow +40 Spirit/empty charm slot (3 empty = 120 Spirit; 15-20 is Prospero's Coin, not the ascendancy)"),
 ("Sacred Flow 15-20 Spirit/empty slot (3 empty = 45-60)",
  "Sacred Flow +40 Spirit/empty slot (3 empty = 120)"),
 ("Sacred Flow: leave slots empty (15-20 Spirit each in 1.0.1, was 12-18)",
  "Sacred Flow: leave slots empty (+40 Spirit each; Prospero's Coin lesser mod is the 15-20 one)"),
 ("1.0.1: Sacred Flow 15-20 Spirit per empty slot (was 12-18)",
  "Sacred Flow +40 Spirit per empty slot (Prospero's Coin lesser mod 15-20, was 12-18)"),
 ("Sacred Flow 15-20 Spirit per empty slot (1.0.1)",
  "Sacred Flow +40 Spirit per empty slot (Prospero's Coin lesser mod is 15-20)"),
 ("Sacred Flow 15-20 Spirit", "Sacred Flow +40 Spirit"),
 ("Sacred Flow 15–20 Spirit", "Sacred Flow +40 Spirit"),
 ("3 empty = 45-60", "3 empty = 120"),
 ("Sacred Flow +40 Spirit/empty charm slot (1.0.1, was 12-18)",
  "Sacred Flow +40 Spirit/empty charm slot (15-20 is Prospero's Coin)"),
])
# A5 Forgemaster unlock
d = sub_all(d, [
 ("Mektul unlocks the Forgemaster's Bench",
  "Oswald unlocks the Forgemaster's Bench (Treasures of Utzaal / Hammer of Kamasa)"),
 ("unlocked by Mektul in Act 3 Molten Vault",
  "unlocked via Oswald (Treasures of Utzaal / Hammer of Kamasa)"),
])
# A3 Venom Draught
d = sub_all(d, [
 ("Venom Draught pick-one — 25% increased Stun Threshold, 30% increased Elemental Ailment Threshold, or 25% increased Mana Regeneration Rate; reported permanent, pick for your actual problem.",
  "Venom Draught pick-one — Stone: 25% increased Stun Threshold; Veil: 30% increased Elemental Ailment Threshold; Clarity: 25% increased Mana Regeneration Rate. Respecable in 1.0 on the passive screen (poe2db 'cannot change' text is stale) — pick for your actual problem, swap later."),
])
# A4 Poisonburst synergy + Soul Extraction label
d = sub_all(d, [
 ("Contagion spreads each poison to a single enemy in 1.0 (reported)",
  "1.0.1: Contagion (and Herald of Plague) spread Poison to 3-5 enemies — real synergy now"),
 ("reported about 1,516 chaos DPS with Decay vs about 152 without",
  "reported about 1,516 additional chaos DPS from Decay on top of about 152 base = about 1,668 combined at gem level 20"),
])

def mech(name): return next(m for m in d["mechanics"] if m["name"] == name)
def upsert(lst, entry, key="name"):
    for i, e in enumerate(lst):
        if e.get(key) == entry[key]: lst[i] = {**e, **entry}; return
    lst.append(entry)

# ---------- A2 Block / Evasion ----------
m = mech("Block")
m["detail"] = "Passive block works in all directions; 50% default cap, raisable. Active block is frontal with a Heavy Stun meter."
m["numbers"] = "Default block chance cap 50%, raisable by nodes/ascendancy. Passive block has blocked from all directions since 0.1.0d (old 'front only' text was wrong). Active (raised-shield) block is frontal only and builds Heavy Stun. Turtle Charm: take 15% of blocked damage."
m["playerTips"] = ["Passive block covers every direction — positioning matters for active block and ground effects, not passive block.",
 "Block is avoidance, not mitigation — pair with Armour/ES/Life for hits that get through."]
m["howItWorks"] = [h for h in m["howItWorks"] if "front" not in h.lower() and "behind" not in h.lower()] + [
 "Passive block chance applies to hits from every direction — nothing special about attacks from behind.",
 "Active block (holding a shield skill up) only covers the front and fills a Heavy Stun meter.",
 "Blocked hits deal no damage unless a modifier says otherwise (Turtle Charm: 15% of blocked damage taken)."]
m = mech("Evasion / Deflection")
m["detail"] = "Evasion avoids all hits except red-flash boss skills (cap 95%), including spell and area hits since 0.3.0. Deflected hits deal 40% less damage."
m["howItWorks"] = [h for h in m["howItWorks"] if "area" not in h.lower()] + [
 "Since 0.3.0 evasion rolls against every hit — attacks, spells and area hits — except red-flash (unavoidable) boss skills.",
 "Deflection works even on red-flash hits: a deflected hit deals 40% less damage (cap 95%)."]
if "40%" not in m["numbers"]: m["numbers"] += " Deflected hits deal 40% less damage."
# Ward correction
m = mech("Runic Ward")
m["detail"] = "Fatal-hit buffer: Ward absorbs a killing hit down to 1 Life, then regenerates 5%/s. Also a spendable resource for some skills."
m["numbers"] = "Regenerates 5% per second. Only triggers on a hit that would kill you (leaves you at 1 Life). Ward damage costs Honour in trials (1.0). Sorcery Ward (Witchhunter) capped at 5,000 in 1.0 is a separate mechanic."
# Attributes rates
m = mech("Attributes")
m["numbers"] = ("Travel nodes: +5 to chosen Strength/Dexterity/Intelligence (planner selector). "
 "1 Strength = +2 Life; 1 Dexterity = +6 Accuracy (was +5 pre-0.3.0 — stale pages exist); 1 Intelligence = +2 Mana. "
 "+6 Accuracy per character level. Support capacity: every 5 Str/Dex/Int = 1 red/green/blue support across all skills (floored) — e.g. 100 Int = 20 blue supports.")
m["howItWorks"] = [h for h in m["howItWorks"] if "small passive" not in h.lower()] + [
 "Attribute travel (connector) nodes grant +5 to one attribute you choose on allocation; the planner on this site has the same selector.",
 "Changing an attribute choice / refunding reportedly costs half the gold of a normal passive refund (verify in game)."]
# Spirit expansion
m = mech("Spirit")
m["numbers"] = ("Campaign skulls: 30+30+40 = 100 permanent Spirit (Act 1 King in the Mists, Act 3 Ignagduk, Act 5 Gemcrust), "
 "+10 Uhtred's Boon reported (110). Sceptre base +100 Spirit; flat prefixes on body/amulet about +30 to +61 by item level; only the active weapon set counts. "
 "Blasphemy reserves 60 Spirit per curse (120 for two, before efficiency). Sacred Flow (Shaman) +40 Spirit per empty charm slot (6 empty = +240); "
 "Prospero's Coin lesser mod of the same name is 15-20. Reservation efficiency divides the cost; normal support cost multipliers do not raise reservation, flat-Spirit supports do.")
m["howItWorks"] = m["howItWorks"] + [
 "Whispers of Doom is a keystone (+1 curse limit) and doubles curse activation delay; Lich alternative: Incessant Cacophony.",
 "Two Blasphemy curses = 120 Spirit before efficiency — plan the pool before taking the keystone."]
# Ailments numbers/table
m = mech("Ailments")
m["table"] = {"title": "Ailment magnitudes (1.0.1)", "headers": ["Ailment", "Magnitude", "Duration / notes"], "rows": [
 ["Poison", "20% of phys+chaos hit per second", "4s; stack limit starts at 1"],
 ["Bleed", "30% of phys hit per second", "8s on monsters; 100% more while moving / Aggravated; strongest only"],
 ["Ignite", "20% of fire hit per second", "5s; Flammability buildup"],
 ["Shock", "20% increased damage taken", "8s"],
 ["Chill", "30-50% slow", "Magnitude scales with hit"],
 ["Freeze / Electrocute", "Buildup-based", "Freeze/pin consume 1/2/3 by enemy rarity"],
 ["Withered", "5% increased DoT taken per stack", "Max 10 stacks (50%)"],
 ["Decay", "Chaos DoT stored on enemy", "See Decay entry — Soulrend/Soul Extraction cash it out"]]}
m["howItWorks"] = m["howItWorks"] + [
 "Elemental Ailment Threshold = 50% of max Life (bleed/poison excluded); Stun Threshold = 100% of max Life.",
 "1.0.1: Herald of Plague and Contagion spread Poison to 3-5 enemies; Cobra Lash spreads regular poison (not necrotic).",
 "Necrotic Poison is exempt from the poison limit; a gas cloud applies 1 stack while standing in it.",
 "Corrupted Blood reworked: life loss on damage taken, capped at half your Life. Armour Break 15s; Fully Broken +25% phys taken; Sundered +25%."]

# ---------- B: new mechanics entries ----------
def M(name, detail, numbers, how, tips, table=None, conf="high"):
    e = {"name": name, "detail": detail, "numbers": numbers, "howItWorks": how,
         "playerTips": tips, "kind": "verified-community", "confidence": conf}
    if table: e["table"] = table
    upsert(d["mechanics"], e)

M("Damage Math: Increased vs More",
  "Increased/reduced modifiers add into one bucket; each more/less multiplier applies separately.",
  "Example: 100 base, +50% increased and +50% increased = 200. 100 base, 50% more and 50% more = 225.",
  ["All 'increased' and 'reduced' damage of the relevant type sums first: total = base x (1 + sum increased - sum reduced).",
   "Each 'more' / 'less' modifier then multiplies the result on its own — that is why support gems with 'more' beat similar 'increased' passives.",
   "Spell-damage prefixes on caster weapons grant more damage (not increased) in 1.0."],
  ["Stack increased until ~150-200%, then chase more multipliers, gem levels and penetration/exposure."])
M("Penetration, Exposure & Curses",
  "Penetration only helps hits. Exposure and curses lower resistance for hits AND damage over time.",
  "Exposure default -30% elemental resistance, 4s. Elemental Weakness -46% to -59% by level; Despair -41% to -49% chaos. Curse limit 1, 1.5s activation delay.",
  ["Order: exposure/curses/shock lower the enemy's effective resistance first; penetration then ignores part of what remains — penetration is wasted once resistance is already at or below 0.",
   "Penetration and critical strikes apply to hits only, never to DoT ticks (ignite, poison, Decay, Essence Drain).",
   "Same-element Exposure does not stack. Curses have reduced effect on rare/unique enemies (15/30/50% less) and an enemy-level cap.",
   "Whispers of Doom (keystone) raises the curse limit by 1 but doubles activation delay."],
  ["DoT builds: buy curse magnitude and exposure, skip penetration. Hit builds: penetration after exposure."])
M("Accuracy",
  "Attacks roll accuracy vs evasion; spells and minions ignore accuracy.",
  "Reported formula: hit% = Accuracy x 1.25 x 100 / (Accuracy + Evasion x 0.3), clamped 5-100%. Distance falloff up to 90% less accuracy at 9m+ (reported).",
  ["Only attacks check accuracy. Spells always hit; minion attacks use their own accuracy.",
   "Dexterity grants +6 Accuracy per point and you gain +6 Accuracy per character level.",
   "Long-range bow/crossbow shots lose accuracy with distance — point-blank is a real damage gain."],
  ["If attack hits feel inconsistent, check the character sheet hit chance vs your level before buying damage."],
  conf="medium")
M("Hit vs Damage over Time",
  "Hits scale with crit and penetration; DoT ticks scale with magnitude, duration and resistance reduction.",
  "Crit default bonus +100% (2x). Penetration/crit: hits only. Exposure/curses/shock/Withered: hits and DoT.",
  ["A skill can have both parts (e.g. Poisonburst Arrow hit + poison). Modifiers for one part do not scale the other.",
   "Ignite (Radiance), poison and Decay builds gain nothing from penetration or crit chance/multiplier.",
   "DoT scaling order: gem level / base magnitude, increased+mores, curse/exposure, Withered, duration."],
  ["Check every 'damage' mod: does it say hit, ailment, or damage over time?"])
M("Crit in 1.0 (detail)",
  "Default crit bonus +100% (double damage). 1.0 removed almost all tree/jewel crit chance.",
  "Increased crit chance multiplies base chance; flat +X% adds to base first. Critical Weakness +1% total crit chance per stack, max 10.",
  ["Crit applies to hits only — ignite/poison/Decay ticks never crit.",
   "Base crit comes from the weapon/gem; flat additions are far stronger than increased chance."],
  ["Do not copy 0.5 crit trees; crit chance sources moved to gear."])
# rename guard: keep single crit entry
d["mechanics"] = [m for m in d["mechanics"] if m["name"] != "Crit in 1.0 (detail)"]
m = mech("Crit in 1.0")
m["numbers"] = ("Default crit bonus +100% (2x damage). Increased crit chance multiplies base; flat +X% crit chance adds to base first. "
 "Critical Weakness +1% total crit chance per stack, max 10. 1.0 removed almost all tree/jewel crit chance. Crit is hits only — DoT ticks never crit.")
M("Decay",
  "Chaos DoT stored on the enemy by Essence Drain/Contagion; Soulrend and Soul Extraction cash it out in a burst.",
  "Generation at gem 20: Contagion 47/s, Essence Drain 227.4/s, Profane Ritual 326.1/s, Decaying Hex 198.3/s. "
  "Soulrend 101.1 + 1,010.7 with Decay = 1,111.8 DPS, removes Decay at 1,778.8/s, 0.8s debuff. "
  "Soul Extraction 151.6 + 1,516 = 1,667.6 combined, removes 2,668.1/s.",
  ["Decay builds up while Essence Drain/Contagion tick; it is a bank, not instant damage.",
   "Soulrend drains Decay about 6.5x faster than Essence Drain + Contagion generate it — the cash-out is a short burst window, not sustained DPS.",
   "Wait 2-3 seconds of Decay build-up before cashing out on bosses; refresh Essence Drain after."],
  ["Soul Bank Lich rotation: Contagion -> Essence Drain -> wait -> Soulrend. No inventory icon exists for Decay (debuff, not a gem)."])
M("Guard & Ward",
  "Guard absorbs hit damage before Energy Shield/Life. Runic Ward is a fatal-hit buffer to 1 Life.",
  "Guard: hits only, one Guard at a time, max 200% of Life. Ward: regenerates 5%/s, triggers only on a killing hit, Ward damage costs Honour in trials.",
  ["Hit order: evasion -> deflection/block -> armour/resistances -> Guard -> Energy Shield -> Life -> Ward at 1 Life.",
   "Guard does not stop damage over time (Fireflower self-ignite ticks bypass it — charges also drain fast).",
   "Ward is also a spendable resource for some skills; spending it removes your death save."],
  ["Guard charms help vs hit bursts, not vs ignite/poison/Decay ticks."])
M("Life, Mana & Resources",
  "Life/Mana bases, Rage, charges, Glory, Heat, flasks — the resource rules in one place.",
  "Life base 28, +12/level, +2/Strength; low life at 35% or below. Mana base 34, +4/level, +2/Intelligence, regen 4%/s. "
  "Rage: 1% more attack damage per Rage, max 30, decays 5/s after a 4s pause. Charges: max 3, 15s, no inherent bonus. "
  "Banners cost 200 Glory + 30 Spirit. Flasks: 10 charges per use, 60-75 max, 9 tiers to level 60.",
  ["Heat (Rapid Shot): overheat lockout removed in 1.0.",
   "Glory is skill-specific (banners and some slams); it is not a generic pool.",
   "Charges do nothing by themselves in PoE 2 — only effects that consume or scale with them matter."],
  ["Mana tight early on casters: Intelligence travel nodes (+2 Mana each) double as support capacity."])
M("Gem System",
  "Uncut gems, sockets, quality, lineage supports and the 9-gem limit.",
  "Uncut Skill 1-20, Spirit 4-20, Support 1-5 (supports are fixed tier: no level/quality/corruption). Max 9 equipped gems. "
  "Sockets 2->5 via Lesser/Greater/Perfect Jeweller's Orb (3/4/5 sockets, area levels 25/45/65). Gem level 20 needs about character level 90.",
  ["Granted skills (from uniques) scale their sockets with item/skill level.",
   "Gemcutter's Prism: +5% quality, cap 20% (23% corrupted). Quality on items defaults to 20% cap, hard cap 50% with special sources.",
   "Lineage supports: not cuttable from uncut gems, about level 65, 1 copy per character (count reported 12-13, unresolved).",
   "Essence Drain above level 20 needs +gem levels/corruption, not levelling (454.8 DPS at 20, 2,368.1 at 30 reported).",
   "Perfect Jeweller's Orb straight-to-5 vs sequential-only is unresolved — verify in game before spending."],
  ["Level your main gem first; supports do not level."],
  conf="medium")
M("Weapon-Set Locking",
  "Skills can lock to a weapon set and auto-swap; 24 weapon-set passive points.",
  "24 weapon-set points from campaign (25 with Olroth reported). Only the active weapon set's Spirit/stats count.",
  ["Tick the weapon-set lock on a skill and using it swaps to that set automatically.",
   "Weapon-set passive points allocate separately per set — auras/Spirit from the inactive set do not apply."],
  ["Check Spirit after swapping sets; a sceptre in set 2 does not pay for set 1 auras."])
M("Trials & Ascendancy Points",
  "Sekhemas (Barya) or Chaos (Ultimatum): 2 points per trial, 8 total.",
  "Points 1-2 and 3-4: Barya area 60+ (3 floors) or Ultimatum 10 rounds. Points 5-6 and 7-8: Barya area 75+ (4 floors + Zarokh) or Ultimatum 10 rounds + 3 Fates + Trialmaster.",
  ["Honour Resistance relics cap at 75%; Ward damage costs Honour in 1.0.",
   "Chaos trial key level reported 65 vs 75 — check the key tooltip before buying."],
  ["Buy/carry the 75+ Barya before planning points 7-8; they gate the last ascendancy notable."],
  table={"title": "Ascendancy trials", "headers": ["Points", "Sekhemas (Barya)", "Chaos (Ultimatum)"], "rows": [
   ["1-2", "Area 60+, 3 floors", "10 rounds"],
   ["3-4", "Area 60+, 3 floors", "10 rounds"],
   ["5-6", "Area 75+, 4 floors + Zarokh", "10 rounds + 3 Fates + Trialmaster"],
   ["7-8", "Area 75+, 4 floors + Zarokh", "10 rounds + 3 Fates + Trialmaster"]]})
M("Respec & Refund Costs",
  "Passive refunds cost gold and scale with level; ascendancy x5, attribute choice x0.5 (reported).",
  "Reported gold per passive: level 50 = 1,089; level 70 = 2,145; level 90 = 5,081.",
  ["Venom Draught choice is respecable on the passive screen in 1.0.",
   "Attribute travel choice change reportedly costs half a normal passive refund."],
  ["Fix attribute choices early; they are the cheap refunds."],
  table={"title": "Refund gold (reported)", "headers": ["Level", "Per passive", "Ascendancy (x5)", "Attribute (x0.5)"], "rows": [
   ["50", "1,089", "5,445", "545"], ["70", "2,145", "10,725", "1,073"], ["90", "5,081", "25,405", "2,541"]]},
  conf="medium")
M("Item Levels & Affix Breakpoints",
  "Caster +gem-level prefixes are item-level gated. Magic = 1 prefix + 1 suffix; Rare = 3 + 3.",
  "Staff +chaos levels: +3 at ilvl 36, +4 at ilvl 55, +5 at ilvl 78. Wand +chaos: +3 at ilvl 48, +4 at ilvl 75. "
  "Caps cut in 1.0: staff +4 all / +5 type, wand +3 / +4, focus +1 all. Old 'ilvl 36 +4 staff' guides are pre-1.0.",
  ["Check item level before crafting/buying a caster weapon — a low-ilvl base can never roll the top +levels.",
   "Augment sockets: body armour / two-handers 2, other gear 1, jewellery 0. Runes tier at levels 15/30/50; overwriting destroys the old rune, Extraction destroys the item.",
   "Vaal Orb outcomes: 4 buckets, about 25% each community-tested; GGG weights unpublished."],
  ["Soul Bank Lich: +4 chaos staff needs ilvl 55+, +5 needs ilvl 78+."],
  table={"title": "+Chaos spell levels by item level", "headers": ["Base", "+3", "+4", "+5"], "rows": [
   ["Staff", "ilvl 36", "ilvl 55", "ilvl 78"], ["Wand", "ilvl 48", "ilvl 75", "—"]]})

# ---------- B: skills ----------
def S(name, role, scaling, syn, note, typ="Skill", weapon="Any", tags=None):
    upsert(d["skills"], {"name": name, "role": role, "scaling": scaling, "synergies": syn,
      "note": note, "type": typ, "weapon": weapon, "tags": tags or [],
      "iconUrl": ICON[name], "iconSource": SRC,
      "kind": "verified-community", "confidence": "high"})
S("Soulrend", "Decay cash-out (granted by Rending Staff, req level 33 / 60 Int): burst chaos damage that drains stored Decay.",
  "101.1 DPS base + 1,010.7 with Decay = 1,111.8 at gem 20; removes Decay 1,778.8/s, 0.8s debuff. Chaos levels, Withered, curse magnitude.",
  ["Essence Drain + Contagion build the Decay bank first", "Despair + Dark Effigy boss setup", "Derange support adds Energy Shield cost — socket when ES pool is safe"],
  "Burst window, not sustained: drains Decay ~6.5x faster than ED+Contagion generate it.", tags=["Chaos", "DoT"])
S("Cobra Lash", "Chaos attack that spreads regular poison in 1.0.1 (not necrotic poison).",
  "Attack damage, poison magnitude, poison stack limit.",
  ["Herald of Plague / Contagion poison spread 3-5 (1.0.1)", "Toxic Residue support"],
  "Reworked in 1.0.1 to spread poison.", weapon="Dagger / Claw", tags=["Chaos", "Poison", "Attack"])
S("Herald of Plague", "Spirit herald: poison kills spread Poison to 3-5 nearby enemies (1.0.1).",
  "Poison magnitude and stack limit; reserves Spirit.",
  ["Poisonburst Arrow / Cobra Lash clear", "Contagion spread stacks with it"],
  "1.0.1 spread buff; check Spirit reservation in game (tooltip lines incomplete in fetched text).", tags=["Chaos", "Poison", "Herald"])
S("Toxic Residue", "Tier 3 support (+5 Dexterity requirement): projectiles through a poison cloud poison on hit, 15% more poison magnitude.",
  "Poison magnitude; needs a poison cloud source (Gas Arrow).",
  ["Gas Arrow cloud + Poisonburst Arrow", "Cobra Lash poison spread"],
  "New in 1.0.1.", typ="Support", tags=["Poison", "Support"])
for s in d["skills"]:
    if s["name"] == "Contagion":
        s["synergies"] = list(dict.fromkeys(s["synergies"] + ["1.0.1: spreads Poison to 3-5 enemies (with Herald of Plague)"]))
    if s["name"] == "Essence Drain" and "above 20" not in s["scaling"]:
        s["scaling"] += " Above gem 20 needs +gem levels/corruption, not levelling."

# ---------- B: items ----------
def I(name, slot, note, why, who, alt, detail):
    while len(detail.get("mods", [])) < 3:
        detail["mods"] = detail.get("mods", []) + ["Full mod list: see poe2db source link"]
    upsert(d["items"], {"name": name, "slot": slot, "note": note, "whyItMatters": why,
      "whoUses": who, "alternatives": alt, "iconUrl": ICON[name], "bigIconUrl": ICON[name],
      "iconSource": SRC, "kind": "verified-community", "confidence": "high",
      "detail": {"itemClass": slot, "priceTier": "Check trade (volatile)", **detail}})
I("Rending Staff", "Weapon (staff)",
  "Grants Soulrend. Requires level 33, 60 Intelligence. Soul Bank Lich / ED Lich cash-out weapon.",
  "Only source of Soulrend: turns stored Decay into boss burst. Buy order #1 for Soul Bank Lich.",
  "Soul Bank Lich, Essence Drain Lich", "Rare staff with +4/+5 chaos levels (ilvl 55/78) for pure ED scaling, no Soulrend.",
  {"baseType": "Staff (unique)", "requirements": "Level 33, 60 Int", "grantedSkill": "Soulrend",
   "mods": ["Grants Soulrend", "Minimum buy: +3 chaos spell levels, spell damage, cast speed; best +4/+5 with Wither magnitude"],
   "detailConfidence": "high (poe2db, 2026-12-24)", "detailSource": "https://poe2db.tw/us/Rending_Staff",
   "dropSource": "Trade/drop; check roll and price before paying."})
I("Atziri's Disdain", "Helmet",
  "Requires level 40, 58 Intelligence. Core Lich defence helmet.",
  "Gain 10-15% of maximum Life as extra maximum Energy Shield; 10% of damage taken bypasses Energy Shield (the downside).",
  "Lich (Soul Bank / ED), ES casters", "Rare ES helmet with life + resistances.",
  {"baseType": "Gold Circlet", "requirements": "Level 40, 58 Int",
   "mods": ["+(60-100) maximum Mana", "(10-20)% increased Rarity of Items found",
            "Gain (10-15)% of maximum Life as extra maximum Energy Shield",
            "10% of damage taken bypasses Energy Shield"],
   "detailConfidence": "high (poe2db, 2026-12-24)", "detailSource": "https://poe2db.tw/us/Atziri%27s_Disdain",
   "dropSource": "Trade/drop; check roll (Life-as-ES %) and price."})
I("Plaguefinger", "Gloves",
  "Requires level 4, 6 Dexterity, 6 Intelligence. Cannot inflict elemental ailments.",
  "Poison glove option from level 4; elemental ailment block kills ignite/shock hybrid plans.",
  "Poison builds (Pathfinder/Chayula)", "Rare gloves with life, resistances, attack speed.",
  {"baseType": "Gloves (unique)", "requirements": "Level 4, 6 Dex, 6 Int",
   "mods": ["Cannot inflict elemental ailments"],
   "detailConfidence": "medium (audit 2026-12-24)", "detailSource": "https://poe2db.tw/us/Plaguefinger",
   "dropSource": "Trade/drop."})
I("Slivertongue", "Weapon (bow)",
  "Base version requires level 39, 70 Dexterity. Runeforged version requires level 55, 97 Dexterity — both are correct, different versions.",
  "Built-in fork frees the Fork support socket. Check which version a listing is before paying.",
  "Bow builds (Poisonburst/Lightning Arrow)", "Rare bow with high physical/elemental damage and attack speed.",
  {"baseType": "Bow (unique)", "requirements": "Base: level 39, 70 Dex. Runeforged: level 55, 97 Dex",
   "mods": ["Built-in fork (Fork support not needed)"],
   "detailConfidence": "high (audit 2026-12-24)", "detailSource": "https://poe2db.tw/us/Slivertongue",
   "dropSource": "Trade/drop; runeforged is the upgraded version."})
I("Prospero's Coin", "Amulet (lesser mod note)",
  "Its lesser 'Sacred Flow' mod grants 15-20 Spirit per empty charm slot (raised 12-18 in 1.0.1; existing coins unchanged). Not the Shaman ascendancy node (+40).",
  "Explains the 15-20 vs +40 confusion: coin mod 15-20, Sacred Flow ascendancy +40 per empty slot.",
  "Charm-slot Spirit builds", "Rare amulet with +gem levels, Spirit, resistances.",
  {"baseType": "Amulet (unique)", "requirements": "Check listing",
   "mods": ["Lesser Sacred Flow: 15-20 Spirit per empty charm slot (1.0.1)"],
   "detailConfidence": "high (audit 2026-12-24)", "detailSource": "https://poe2db.tw/us/Prospero%27s_Coin",
   "dropSource": "Trade/drop; pre-1.0.1 coins keep 12-18."})

# ---------- A5/B: crafting ----------
def C(name, effect, icon=True):
    e = {"name": name, "effect": effect, "kind": "verified-community", "confidence": "high"}
    if icon: e.update(iconUrl=ICON[name], iconSource=SRC)
    upsert(d["crafting"], e)
C("Orb of Alchemy", "Normal item -> Rare with 4 random modifiers")
C("Orb of Annulment", "Removes one random modifier from a Magic or Rare item")
C("Vaal Orb", "Corrupts an item: 4 outcome buckets (about 25% each, community-tested; GGG weights unpublished) — can add a socket/implicit, reroll, or do nothing")
C("Orb of Chance", "Normal item -> Unique of that base, or the item is destroyed")
C("Jeweller's Orbs", "Lesser/Greater/Perfect: raise gem sockets to 3/4/5 (area levels 25/45/65). Perfect straight-to-5 vs sequential-only unresolved — verify before spending")
C("Orb of Extraction", "Removes a socketed rune/soul core but destroys the item — warning: never on gear you keep")
C("Quality currencies", "Glassblower's Bauble (flasks), Armourer's Scrap (armour), Blacksmith's Whetstone (weapons), Arcanist's Etcher (granted-skill quality only), Gemcutter's Prism (+5% gem quality, cap 20%, 23% corrupted). Item quality default cap 20%, hard cap 50%")
C("Catalysts / Fluxes / Alloys / Liquid Emotions", "Jewellery quality (Catalysts), resistance conversion (Fluxes), and league crafting materials — entries added 2026-12-24, exact values to verify on poe2db before spending", icon=False)
for c in d["crafting"]:
    if c["name"] == "Forgemaster's Bench":
        c["effect"] = "Unlock via Oswald (Treasures of Utzaal / Hammer of Kamasa): 3 matching items -> 1 (reforging); also combines essences/runes/waystones"
    if c["name"] == "Recombinator" and "disabled" not in c["effect"].lower():
        c["effect"] += " — disabled, not restored in 1.0"

# ---------- A7: bosses + temple ----------
def B(name, where, test, unlock, mech_, tips, rewards):
    upsert(d["bosses"], {"name": name, "where": where, "test": test, "howToUnlock": unlock,
      "mechanics": mech_, "tips": tips, "rewards": rewards,
      "kind": "verified-community", "confidence": "medium"})
B("Kulemak", "Pinnacle (Abyss)", "Endgame pinnacle check (added 2026-12-24 audit)",
  "Abyss pinnacle route — exact fragment/key requirements to verify in game before buying keys.",
  ["Mechanics not yet researched on this site — labelled gap, do not buy keys blind."],
  ["Cap resistances, bring boss single-target; research the fight before spending keys."],
  "Pinnacle rewards (verify current drop table).")
B("Bodach", "Pinnacle", "Endgame pinnacle check",
  "Pinnacle route — verify unlock in game.",
  ["Mechanics not yet researched on this site — labelled gap."],
  ["Research before spending keys."], "Pinnacle rewards (verify).")
B("Tangmazu", "Pinnacle (Delirium)", "Endgame pinnacle check",
  "Delirium pinnacle route — verify unlock in game.",
  ["Mechanics not yet researched on this site — labelled gap."],
  ["Research before spending keys."], "Pinnacle rewards (verify).")
B("Aberration", "Pinnacle", "Endgame pinnacle check",
  "Pinnacle route — verify unlock in game.",
  ["Mechanics not yet researched on this site — labelled gap."],
  ["Research before spending keys."], "Pinnacle rewards (verify).")
B("Atziri, Queen of the Vaal", "Atziri's Temple (pinnacle)", "Temple pinnacle; one of six core endgame mechanics",
  "Atziri's Temple endgame mechanic — build/run the Temple, then face Atziri. Verify current unlock steps in game.",
  ["Temple is a core 1.0 endgame mechanic alongside Breach, Delirium, Ritual, Expedition and Abyss.",
   "Fight mechanics not yet researched on this site — labelled gap."],
  ["Do not spend Temple keys until the fight is researched; cap chaos resistance first."],
  "Temple/pinnacle rewards (verify current drop table).")
B("Sevira", "Pinnacle", "Endgame pinnacle check",
  "Pinnacle route — verify unlock in game.",
  ["Mechanics not yet researched on this site — labelled gap."],
  ["Research before spending keys."], "Pinnacle rewards (verify).")
upsert(d["farming"], {"name": "Atziri's Temple", "kind": "verified-community", "confidence": "medium",
  "detail": "Sixth core endgame mechanic (with Breach, Delirium, Ritual, Expedition, Abyss). Temple runs lead to pinnacle Atziri. Exact room/key economy to verify in game — labelled gap."})
upsert(d["farming"], {"name": "Barya farming (4th ascendancy)", "kind": "verified-community", "confidence": "medium",
  "detail": "Djinn Barya area level 75+ (key about T11+ maps, area 75) or trade. 4 floors + Zarokh for points 7-8. Honour Resistance relics cap 75%; Ward damage costs Honour. If nobody sells, farm T11+ waystones for the key drop."})

# ---------- A6: atlas keystones / point pools ----------
atlas = d["passiveTreeAtlas"]
atlas["nodes"] = [n for n in atlas["nodes"] if n["name"] != "Dance with Death"]
KS = [
 ("Emergency Aid", "Your Companions use your Life Flask when reaching Low Life.", "Companion builds", 700, 330),
 ("Trarthan Ingenuity", "Use Grenade skills with any main-hand martial weapon; grenades consume 10 Mana Flask charges.", "Grenade Mercenary variants", 860, 470),
 ("Arcane Archery", "Equip a Wand while wielding a Bow; 50% less bonuses from the wand.", "Bow + wand hybrid", 640, 520),
 ("Withering Disintegration", "Withered you inflict also increases Chaos Hit Damage Taken; you deal no Damage over Time.", "Chaos hit (not DoT) builds", 430, 300),
 ("Indomitable Will", "Modifiers adding % of max Energy Shield to Stun/Ailment Threshold add % of max Mana instead.", "Mana-stack casters", 520, 210),
 ("Embrace the Night", "No Spirit; Nightguard pool 100 +10/level reserves instead of losing ES/Life, 5s.", "Nightguard defence builds", 760, 240),
]
for name, eff, used, x, y in KS:
    upsert(atlas["nodes"], {"id": "ks-" + name.lower().replace(" ", "-").replace("'", ""),
      "name": name, "type": "keystone", "effect": eff + " (GGG tree export 1.0.0)", "usedBy": used, "x": x, "y": y})
atlas["gaps"] = [g for g in atlas["gaps"] if "Dance with Death" not in g and "63 jewel" not in g] + [
 "Dance with Death removed in 1.0 (existing characters got a free refund); six new keystones added. Keystone effects from GGG poe2-skilltree-export 1.0.0.",
 "Jewel socket count conflicts: site previously 63, audit sources 60, tree export meta 67 — verify in planner before planning around a count.",
 "Planner tree data is 1.0.0 while the game is 1.0.1 — node stats may differ after 1.0.1 changes."]
upsert(d["passiveTree"], {"name": "Point pools", "kind": "verified-community", "confidence": "high",
  "detail": "123 passive points base (99 from levels + 24 quest); 125 max in Conquerors league (+1 Martyr of the First Edict, +1 Olroth's Boon). Pathfinder 129. Weapon-set points 24 (25 with Olroth reported). Planner tree data 1.0.0, game 1.0.1."})
for p in d["passiveTree"]:
    if p["name"] == "Jewel sockets":
        p["detail"] = "Socket count conflicts (60 audit / 63 old site / 67 tree-export meta) — verify in planner. Sockets sit behind notables, off the attribute highways."
# Abyssal Lich alternate
for c in d["classes"]:
    if c["name"] == "Witch" and not any("Abyssal" in a for a in c["ascendancies"]):
        c["ascendancies"].append("Abyssal Lich (alternate)")

# ---------- B: patches hotfixes + poe.ninja snapshot ----------
def patch(version, title, date, detail, source):
    if not any(p["version"] == version for p in d["patches"]):
        d["patches"].insert(1, {"version": version, "title": title, "date": date,
          "detail": detail, "source": source, "kind": "verified-community", "confidence": "medium"})
patch("1.0.1 Hotfixes 1-4", "Post-1.0.1 hotfixes", "2026-12-23 to 2026-12-24",
  "Hotfixes 1-4 live by Dec 24, 2026. 1.0.1 highlights: Contagion/Herald of Plague spread Poison to 3-5, Toxic Residue + Scattered Fragments supports, Prospero's Coin lesser Sacred Flow 12-18 -> 15-20 (existing coins unchanged), Sacred Flow ascendancy stays +40/empty slot. Stormweaver merge requires re-allocation.",
  "https://pathofexile2.com/community/post/24252")
patch("Meta snapshot 2026-12-24", "poe.ninja ladder shares (dated)", "2026-12-24",
  "Softcore Trade, 124,047 tracked (poe.ninja via dated citation): Master-at-Arms 23.1%, Chayula 14.0%, Infiltrator 8.5%, Gemling 5.6%, Knight/Deadeye 5.5%, Infernalist 5.4%, Titan/Assassin 4.5%, Lich 1.82% (Dec 21), Warbringer 0.44%. Tier lists on this site predate 1.0.1 (9-22 Dec) — treat tiers as of 22 Dec. Shield Wall S = Maxroll build list only (A in site synthesis, Warbringer consensus B).",
  "https://poe.ninja/poe2/builds")

# ---------- §15 build-page corrections ----------
for b in d["builds"]:
    det = b.get("detail") or {}
    if b["id"] == "soul-bank-lich":
        for line in [
          "Decay burst caveat: Soulrend drains Decay ~6.5x faster than ED+Contagion generate it (1,778.8/s out vs ~274/s in at gem 20) — cash-out is a short burst window, not sustained DPS.",
          "Whispers of Doom is a keystone and doubles curse activation delay; Lich alternative Incessant Cacophony if Despair feels slow.",
          "Essence Drain above gem 20 needs +gem levels/corruption (454.8 DPS at 20, 2,368.1 at 30 reported)."]:
            if line not in det["gaps"]: det["gaps"].append(line)
    if b["id"] in ("radiance-shaman", "solar-furnace-shaman"):
        for line in [
          "Fireflower self-damage is 100 fire per ignite at base, 120 at 20% quality — check your copy's quality before judging the downside.",
          "Penetration and crit do not scale Radiance ignite (DoT ticks); buy curse/exposure/ignite magnitude instead."]:
            if line not in det["gaps"]: det["gaps"].append(line)
    if "poisonburst" in b["id"]:
        for line in [
          "8-poison claim is conditional: (1 + Stacking + Building + Escalating = 4) x2 Overwhelming Toxicity, duration halved 4s->2s; fewer nodes = 6 poisons.",
          "Penetration does not scale poison ticks; 1.0.1 Contagion/Herald of Plague spread Poison to 3-5."]:
            if line not in det["gaps"]: det["gaps"].append(line)
    if b["id"] == "shield-wall-warbringer" and "0.44%" not in b["summary"]:
        b["summary"] += " Warbringer ladder share 0.44% (poe.ninja 2026-12-24); ascendancy consensus B — S is one list's build grade, not the ascendancy."
# Fireflower quality qualify in gear rows
d = sub_all(d, [
 ("take 120 fire/ignite", "take 120 fire/ignite at 20% quality (100 base)"),
 ("120 fire per ignite = ~30 taken/enemy at 75% fire",
  "120 fire per ignite at 20% quality (100 base) = ~30 taken/enemy at 75% fire"),
])
# meta note
if "Batch A+B" not in d["meta"]["detailResearch"]:
    d["meta"]["detailResearch"] += " Batch A+B systems audit applied 2026-12-24 (Sacred Flow +40 sweep, Block/Evasion, keystones, pinnacles, damage/ailment/resource tables)."
P.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print("builds", len(d["builds"]), "mechanics", len(d["mechanics"]), "skills", len(d["skills"]),
      "items", len(d["items"]), "crafting", len(d["crafting"]), "bosses", len(d["bosses"]),
      "patches", len(d["patches"]), "atlas nodes", len(atlas["nodes"]))
