#!/usr/bin/env python3
"""Apply official GGG 1.0.1 patch audit. Idempotent.
Source: https://pathofexile2.com/community/post/24252 (read in full 2026-12-24)
Then run: python3 research_engine.py export
"""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"
k = json.loads(P.read_text(encoding="utf-8"))
URL = "https://pathofexile2.com/community/post/24252"

def add(lst, text):
    if text not in lst: lst.append(text)
def append_text(obj, key, text):
    if text not in obj.get(key, ""):
        obj[key] = (obj.get(key, "").rstrip() + " " + text).strip()
def replace_all(obj, old, new):
    if isinstance(obj, dict):
        for kk in obj: obj[kk] = replace_all(obj[kk], old, new)
    elif isinstance(obj, list):
        return [replace_all(x, old, new) for x in obj]
    elif isinstance(obj, str):
        return obj.replace(old, new)
    return obj

# --- global correction: Sacred Flow was never +40; 1.0.1 = 15-20 (was 12-18)
k = replace_all(k, "Sacred Flow (+40 Spirit per empty charm slot",
                "Sacred Flow (15-20 Spirit per empty charm slot in 1.0.1, was 12-18; NOT +40")
k = replace_all(k, "Sacred Flow +40 Spirit/empty charm slot",
                "Sacred Flow 15-20 Spirit/empty charm slot (1.0.1, was 12-18)")
k = replace_all(k, "Sacred Flow +40 Spirit/empty", "Sacred Flow 15-20 Spirit/empty")
k = replace_all(k, "Sacred Flow: leave slots empty (+40 Spirit each)",
                "Sacred Flow: leave slots empty (15-20 Spirit each in 1.0.1, was 12-18)")
k = replace_all(k, "Sacred Flow +40 Spirit per empty slot",
                "Sacred Flow 15-20 Spirit per empty slot (1.0.1)")
# stale Turning of the Seasons exposure claim
k = replace_all(k, "keep exposure up, stay close enough for Radiance + Turning of the Seasons Exposure.",
                "keep Frost Bomb exposure up, stay close enough for Radiance. (1.0.1: Turning of the Seasons = gain 15-18% of Damage as extra random Element, was 10-15% — not Exposure.)")
# stale Cyclone 'buffs not shipped'
k = replace_all(k, "GGG's announced Cyclone buffs had not shipped as of 1.0.0c Hotfix 5.",
                "1.0.1 shipped the Cyclone buff: ~28% more base Damage at all levels, significantly shorter minimum channel time and faster recovery after the skill ends.")
k = replace_all(k, "Announced Cyclone buffs not yet shipped as of Hotfix 5.",
                "1.0.1: ~28% more base Damage at all levels, shorter minimum channel + faster recovery.")

k["meta"]["patch"] = "1.0.1 (Dec 2026)"
k["meta"]["gameVersion"] = "1.0.1"
k["meta"]["researchedAt"] = "2026-12-24"

patch = {"version": "1.0.1",
 "title": "Traps/crossbow/Cyclone buffs, Firestarter -15%, Burnout +1 Fire Skills, Sevira pinnacle fix",
 "date": "2026-12-23",
 "detail": ("New: Toxic Residue + Scattered Fragments supports; Goldshaper/Gatecrasher/Zalatl's Ire enabled; Bat Idol, Enriched Crimson/Bloodstone Amulets, "
  "Sanguar essences/mods, Bloodvial of Eldra shield/foci/buckler mods, 2 Vampiric Shrines. Conquerors: Sevira +50% Life, correct pinnacle loot, Corrupted Blood, "
  "unlimited revives/no pause; cheaper Commander map power, auto-resume queues, Warlords T15+ only, retry battle button. Skills: crossbow mana down "
  "(Fragmentation ~-10%, Ice Shards ~-33%, Rapid Shot ~-50%, Galvanic ~-62%, Armour Piercing ~-59%, Shockburst ~-20%), Streamlined Rounds no mana multiplier, "
  "ammo reload indicator; Cyclone ~28% more base Damage + shorter min channel/recovery, Worldcutter +15% (Blood pools +40%), Intimidate shockwaves 100% more Stun "
  "Buildup and 7 at lvl20; traps: multiple traps one cooldown + arc spread (Weaver's excluded), active limit 7 (was 5), Contingency Plan +2 thrown, Multitrap +2 thrown/"
  "20% less damage/-1 cooldown count, Cluster Trap instant detonate, Fire Trap 160-449%, Poison Trap 100% more Flammability Magnitude, Freezing/Concussive/Detonate changes; "
  "Contagion + Herald of Plague spread Poison to 3-5 enemies; Cobra Lash spreads poison, Blade Vortex move penalty 35%, Shadow Extraction backstab 197-374%, "
  "Molten Fissure aftershocks 40% less (was 70%); Living Bomb quality 30% more Ignite Magnitude (was 20% more Flammability). Tree: Firestarter enemies ignited by you "
  "-15% Fire Resistance (was -5%), Burnout +1 Level of all Fire Skills, Adaptive Skin +2% max res, new Harmony of Elements (+1% all max elemental res, 25% Exposure Effect) "
  "and Infinite Incantation clusters, Explosives Expert trap notable (Prospero's Pact moved), Breath clusters +elemental damage, flammability passives +fire/ignite. "
  "Ascendancy: many Prospero's Coin mods buffed (existing items unchanged), Sacred Flow 15-20 Spirit/empty charm slot (was 12-18), Turning of the Seasons gain 15-18% "
  "extra random Element (was 10-15%), Stormweaver Shaper of Storms+Winter merged (re-allocate), Oracle Entwined Realities Very Large radius, Infiltrator Cadigan's Forge "
  "nerf, Soul Collector hidden killstreak bonuses removed + new milestones. Uniques: Verisium upgrades incl. Greentusk; Gloomform cooldown change REMOVED (tooltip "
  "misleading, functionality unchanged). Items: ring elemental-damage mods buffed + ~50% more common, amulet spell-damage mods buffed, cast speed 25% more common "
  "(Divine Orb updates existing items). Bug fixes: Spirit of the Primate disabled, Incinerate move penalty fixed, Candlemaker's Incinerate can gain stages again, "
  "Spell Totem Flameblast fixed, 7 client crashes."),
 "kind": "official-fact", "confidence": "high", "source": URL}
k["patches"] = [patch] + [p for p in k["patches"] if p["version"] != "1.0.1"]
if not any(s["url"] == URL for s in k["sources"]):
    k["sources"].append({"name": "GGG 1.0.1 patch notes", "type": "official", "url": URL,
                         "use": "Traps/crossbow/Cyclone, Firestarter/Burnout, Sacred Flow/Turning Seasons, Sevira, new supports/uniques"})

builds = {b["id"]: b for b in k["builds"]}

# --- per-build 1.0.1 audit (every build gets a tailored line)
audit = {
 "solar-furnace-shaman": "1.0.1 BUFFED: Firestarter (in core) now -15% enemy Fire Resistance (was -5%); Burnout notable now +1 Level of all Fire Skills (10 pts from core79 on 1.0.0 tree data — swap candidate vs late faster-ignite/chaos notables, test before refunding); Living Bomb quality now 30% more Ignite Magnitude (quality it); Candlemaker's Incinerate stage bug fixed + Incinerate move penalty fixed; Sacred Flow 15-20 Spirit/empty slot (was 12-18, site +40 was wrong, corrected); Turning of the Seasons 15-18% extra random Element makes it a real alternative again vs Sacred Flow; Contagion poison spread 3-5 does NOT spread ignite (Blackflame chaos-ignite variant only); ring fire-damage mods buffed/more common (Prismatic shopping easier, Divine updates existing). No Radiance/Fireflower/Magnum nerf.",
 "radiance-shaman": "1.0.1 BUFFED: Firestarter (in core) -15% enemy Fire Resistance (was -5%); Burnout +1 Level of all Fire Skills (10 pts from core79, swap candidate, test first); Living Bomb quality 30% more Ignite Magnitude; Candlemaker's Incinerate stages fixed; Sacred Flow 15-20 Spirit/empty slot (site +40 corrected); Turning of the Seasons 15-18% extra random Element alternative; Contagion poison spread is not ignite spread without Blackflame; ring fire mods buffed. No Radiance nerf.",
 "cyclone-master-at-arms": "1.0.1 BUFFED: Cyclone ~28% more base Damage at all levels + shorter minimum channel/recovery (tap-channel and stance refresh feel better); Worldcutter +15% damage, Blood pools +40%; Intimidate shockwaves 100% more Stun Buildup, 7 at lvl20; Greentusk gains Verisium upgrade. Re-check DPS/mana after patch before buying weapon upgrades.",
 "gemling-flex": "1.0.1: Cyclone ~28% more base Damage + shorter channel/recovery buffs the Cyclone variant; Intimidate shockwaves buffed.",
 "eviscerate-master-at-arms": "1.0.1: no Eviscerate change; Cyclone alternative buffed ~28% (switch comparison shifts toward Cyclone); Greentusk Verisium upgrade; Intimidate shockwaves buffed.",
 "oil-grenade-gemling": "1.0.1: no Oil Grenade/Incendiary Shot change; Rapid Shot mana cost ~-50% (Heat building cheaper), Fragmentation ~-10%, Galvanic ~-62%, Armour Piercing ~-59%; Streamlined Rounds mana multiplier removed; Gatecrasher unique crossbow enabled (unverified for grenades — check stats before buying); Poison Trap 100% more Flammability Magnitude is a trap, not this build. Mana gear pressure drops.",
 "crossbow-tactician": "1.0.1 BUFFED: crossbow mana down (Fragmentation ~-10%, Ice Shards ~-33%, Rapid Shot ~-50%, Galvanic ~-62%, Armour Piercing ~-59%, Shockburst ~-20%), Streamlined Rounds no mana multiplier, ammo reload indicator; Gatecrasher unique crossbow enabled (verify stats).",
 "permafrost-witchhunter": "1.0.1: Fragmentation Rounds mana ~-10%, Ice Shards ~-33%; no Permafrost change listed.",
 "trap-infiltrator": "1.0.1 BIG BUFF: multiple traps share one cooldown + arc spread (clear scales, Weaver's excluded), active trap limit 7 (was 5), Contingency Plan +2 thrown (was +1), Multitrap +2 thrown/20% less damage/-1 cooldown count (can lock skill if no cooldowns), Cluster Trap instant detonate, Fire Trap 160-449%, Poison Trap 100% more Flammability, Freezing Trap extra Ice Fragment per Impale, Concussive Trap explosive projectiles, Detonate is now a spell in a large radius, new Explosives Expert notable (40% crit damage traps, 15% reduced detonation time; Prospero's Pact moved). NERF: Target Cadigan's Forge only removes base reservation (support reservation now counts). Tree data on site is 1.0.0 — Explosives Expert not in planner yet, allocate in game.",
 "ed-contagion-lich": "1.0.1 BUFFED: Contagion spreads Poison to 3-5 enemies at gem lvls 1-20 (was 1) — poison layers spread with ED/Contagion clear; Toxic Residue new support (verify fit); ring chaos-damage mods buffed/more common.",
 "chayula-chaos": "1.0.1: Herald of Plague spreads Poison to 3-5 enemies (gem lvls 8-20, was 1); Contagion poison spread 3-5; Toxic Residue new support to test.",
 "poisonburst-pathfinder": "1.0.1: Herald of Plague poison spread 3-5 enemies (was 1) helps clear chains; Contagion poison spread 3-5; Toxic Residue new support to test; Running Assault coin mod buffed is Assassin, not Pathfinder.",
 "ci-dagger-assassin-topzkung": "1.0.1: Shadow Extraction backstab 197-374% (was 147-281%); Blade Vortex move penalty 35% + blades last longer; Prospero's Coin mods buffed but existing items unchanged (new coins only); Soul Collector hidden killstreak damage/move bonuses REMOVED, new milestones 150 (+30% damage) / 450 (+10% move speed), milestones saved per-instance; Reaper's Touch 15s duration. Snapshot DPS pre-1.0.1 — re-check before copying.",
 "ice-nova-stormweaver": "1.0.1: Shaper of Storms + Shaper of Winter merged into Shaper of Storms — Stormweavers who took either must re-allocate ascendancy points; new Infinite Incantation (cast speed per echo) + Harmony of Elements (+1% max res, Exposure) clusters near Witch start; Breath of Ice +cold damage. Planner tree is 1.0.0, new clusters not shown.",
 "minion-infernalist": "1.0.1: Demon Magus AI improved (casts while moving, follows player); Contagion/Living Bomb mentions are not core — Living Bomb quality now ignite magnitude, ignore for minions.",
 "slam-titan": "1.0.1: Molten Fissure aftershocks 40% less damage (was 70% less) buffs fissure slams; Hulking Form replaced (7% life, 10% extra phys, 10% attack AoE, existing items auto-updated) if Titan variant used it.",
 "shield-wall-warbringer": "1.0.1: Molten Fissure aftershock buff (40% less, was 70%) if fissure skills used; no Shield Wall change listed.",
 "totem-shaman": "1.0.1: Sacred Flow 15-20 Spirit/empty charm slot (was 12-18) — empty-charm Spirit maths improves slightly, still verify 2-totem reservation in game; Spell Totem Flameblast + Power Charge bugs fixed; Turning of the Seasons 15-18% extra random Element.",
 "entangle-oracle": "1.0.1: Oracle Entwined Realities radius Medium -> Very Large (near pre-1.0) — keystone-radius allocation much stronger; Sacred Flow/Turning Seasons Shaman changes do not apply to Oracle.",
 "companion-spirit-walker-phivu": "1.0.1: no direct companion change listed; Keeper of the Flame coin mod is Assassin-only. Snapshot pre-1.0.1.",
 "ice-shot-deadeye": "1.0.1: no Ice Shot/Deadeye change listed; ring cold-damage mods buffed/more common helps shopping.",
 "lightning-spear-amazon": "1.0.1: no Lightning Spear change listed; ring lightning-damage mods buffed/more common.",
 "minion-spirit-walker": "1.0.1: no direct minion/companion change listed.",
 "whirling-martial-artist": "1.0.1: no Whirling Assault change listed; Blade Vortex buffs are Shadow, not Martial Artist.",
}
for bid, note in audit.items():
    b = builds[bid]
    append_text(b["detail"], "verification", note)
    if URL not in b["sources"]: b["sources"].append(URL)
    if not any(s["url"] == URL for s in b["detail"]["sources"]):
        b["detail"]["sources"].append({"creator": "Grinding Gear Games", "title": "GGG 1.0.1 patch notes", "url": URL})

# --- Shaman detail fixes
for bid in ("solar-furnace-shaman", "radiance-shaman"):
    d = builds[bid]["detail"]
    add(d["passivePriorities"],
        "1.0.1: Firestarter (already core) now -15% enemy Fire Resistance (was -5%) — core is stronger, no refund. Burnout now +1 Level of all Fire Skills + ignites 15% faster: 10 pts from core79 (1.0.0 tree data) — endgame swap candidate vs Dependable Ward/late faster-ignite notables; test in game/planner before refunding, do not break 123/123 blindly. New Harmony of Elements (+1% all max elemental res, 25% Exposure Effect) + Adaptive Skin +2% are Witch-area defence options, not in 1.0.0 planner data.")
    add(d["passivePriorities"],
        "1.0.1 ascendancy: Sacred Flow 15-20 Spirit/empty charm slot (was 12-18; 3 empty = 45-60 Spirit, not 120). Turning of the Seasons gain 15-18% extra random Element (was 10-15%) — damage alternative if Spirit is already enough; POSA Sacred Flow still wins when empty slots fund Blasphemy/Mana Remnants.")
    add(d["gaps"],
        "1.0.1 (Dec 23): planner tree data is still GGG 1.0.0 export — Burnout/Firestarter text, Harmony of Elements/Infinite Incantation clusters not in planner tooltips yet; allocate by name in game. POSA snapshot is pre-1.0.1.")
    for st in d.get("stepByStepGuide", []):
        if st["levels"] == "46-56":
            st["extras"] = st["extras"].rstrip() + " 1.0.1: Firestarter -15% fire res (core, free buff), Candlemaker stages + Incinerate move penalty fixed, Living Bomb quality = 30% more Ignite Magnitude (quality it), ring fire-damage mods buffed (Prismatic without fire damage still fine; with fire damage now cheaper/better, Divine updates existing ring)."
            st["tree"] = st["tree"] + ["1.0.1: keep Firestarter core (-15% fire res). Burnout +1 Fire Skills is 10 pts away — endgame swap test, not a level-56 refund."]
        if st["levels"] == "66-80":
            st["extras"] = st["extras"].rstrip() + " 1.0.1: Sacred Flow 15-20 Spirit/empty slot (3 empty = 45-60); Turning Seasons 15-18% extra element is the damage alternative if Spirit suffices."
    # gemLinks: Living Bomb note
    for gl in d["gemLinks"]:
        if "Living Bomb" in gl["skill"]:
            append_text(gl, "note", "1.0.1 quality: 30% more Ignite Magnitude (was 20% more Flammability) — Gemcutter quality now worth it.")
        if "Contagion" in gl["skill"]:
            append_text(gl, "note", "1.0.1: Contagion spreads Poison to 3-5 enemies — poison only, ignite spread still needs Cracklecreep/Searing Touch/Wildfire or Blackflame chaos conversion.")

# --- Cyclone / Oil / Trap rotations
d = builds["cyclone-master-at-arms"]["detail"]
add(d["rotation"], "1.0.1: Cyclone ~28% more base damage + shorter minimum channel — short tap-channels between stance refreshes are now efficient; Worldcutter Blood pools +40% if used.")
d = builds["oil-grenade-gemling"]["detail"]
add(d["rotation"], "1.0.1: Rapid Shot mana ~-50% — Heat building before Incendiary Shot is much cheaper; mana gear/flask pressure drops, do not over-buy mana regen.")
d = builds["trap-infiltrator"]["detail"]
add(d["rotation"], "1.0.1: throw multiple traps on ONE cooldown (arc spread, limit 7); Contingency Plan +2 thrown and Multitrap +2 thrown/20% less damage — re-test throw counts, Multitrap -1 cooldown count can lock the skill. Cluster Trap detonates immediately now.")
add(d["passivePriorities"], "1.0.1: Explosives Expert notable (40% increased Critical Damage Bonus with Traps, 15% reduced Trap Detonation Time) on main trap cluster; Prospero's Pact moved next to Throatseeker. Site planner is 1.0.0 tree — node not shown yet.")
add(d["gaps"], "1.0.1 trap rework invalidates pre-patch throw/cooldown maths and Cadigan's Forge reservation — re-verify links in game before spending.")

# --- skills database
for s in k["skills"]:
    if s["name"] == "Cyclone":
        append_text(s, "note", "1.0.1: ~28% more base Damage, shorter minimum channel + recovery.")
    if s["name"] == "Contagion":
        append_text(s, "note", "1.0.1: spreads Poison to 3-5 enemies (was 1).")
    if s["name"] == "Fragmentation Rounds":
        append_text(s, "note", "1.0.1: mana cost ~-10%.")
    if s["name"] == "Galvanic Rounds":
        append_text(s, "note", "1.0.1: mana cost ~-62%.")
    if s["name"] == "Cluster Trap":
        append_text(s, "note", "1.0.1: bomb projectiles detonate immediately; trap limit 7, multiple traps share one cooldown.")
    if s["name"] == "Blade Vortex":
        append_text(s, "note", "1.0.1: channel move penalty 35% (was 70%), blades last longer vs normal/magic.")
    if s["name"] == "Support Gems (general)":
        append_text(s, "note", "1.0.1 adds Toxic Residue + Scattered Fragments supports (fit unverified — test before buying).")

# --- farming / bosses / crafting / charms
f = k["guideDetail"]["farming"]
add(f["atlasProgression"], "1.0.1 Conquerors: Commander map power cost reduced, queues auto-resume when troops return, Warlords only in T15+ maps, retry-battle button; Sevira is now a true pinnacle (+50% Life, pinnacle loot, Corrupted Blood, unlimited revives, no pause) — bring Corrupted Blood mitigation (Staunching) and do not pause-plan the fight. Spirit of the Primate temporarily disabled (no invincible apes).")
if not any(s["url"] == URL for s in f["sources"]):
    f["sources"].append({"creator": "Grinding Gear Games", "title": "GGG 1.0.1 patch notes", "url": URL})
c = k["guideDetail"]["crafting"]
add(c["currencyPriority"], "1.0.1: ring elemental-damage + amulet spell-damage mods buffed and more common; Divine Orb updates existing jewellery to new ranges — Divine good rings/amulets before replacing them. New Sanguar/Bloodbound essences + Bloodvial shield/foci/buckler mods (values unverified).")
if not any(s["url"] == URL for s in c["sources"]):
    c["sources"].append({"creator": "Grinding Gear Games", "title": "GGG 1.0.1 patch notes", "url": URL})
ch = k["guideDetail"]["charms"]
append_text(ch, "summary", "1.0.1: Sacred Flow 15-20 Spirit per empty slot (was 12-18).")

P.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
print("patched to", k["meta"]["patch"], "| patches:", [p["version"] for p in k["patches"]][:3],
      "| builds audited:", len(audit))
