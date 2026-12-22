#!/usr/bin/env python3
"""Fix Incinerate support names/tiers (Jack 2026-12-22: 'wrong name?').
Idempotent. Researched 2026-12-22:
- Bare 'Burgeon' does not exist: Burgeon I = tier 1, Burgeon II = tier 4
  (item level 45) [poe2db]. Same pattern Ignite I/II/III (tiers 1/3/5,
  ilvl 33/55), Searing Flame I/II/III (tiers 2/3/4, ilvl 16/33/45),
  Swift Affliction II tier 3 ilvl 33, Fire Exposure tier 4 ilvl 45,
  Considered Casting tier 2 ilvl 16, Fire Mastery tier 5 ilvl 55.
- KallTorak Radiant Grief Ritualist (Mobalytics, Dec 20): Incinerate =
  Searing Flame III, Ignite III, Burgeon II, Considered Casting.
  Fire Exposure is NOT his Incinerate link (Mathil puts it in Blazing
  Glare) -- removed from Incinerate, Fire Mastery = derived 5th.
- Candlemaker's Incinerate (gloves, level 16 swap) is a DIFFERENT skill
  from the real Incinerate gem (tier 9, level 31, 57 Int, fuel). Early
  card now shows only supports cuttable at 16-30; endgame card shows
  KallTorak link + upgrade areas. Radiance swept the same way.
- Mathil poe.ninja snapshot: Flameblast = Searing Flame III, Ignite III,
  Swift Affliction II, Considered Casting, Controlled Destruction;
  Living Bomb adds Fire Mastery; Blazing Glare = Cooldown Recovery II,
  Magnified Area II, Zenith II, Fire Exposure.
"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/knowledge.json"

EARLY_INC = {
 "skill": "Candlemaker's Incinerate (16-30)",
 "supports": ["Burgeon I", "Ignite I", "Searing Flame I", "Considered Casting"],
 "notes": ("EARLY boss channel, granted by Candlemaker gloves -- different skill from the real "
   "Incinerate gem, no fuel. Socket order: Burgeon I + Ignite I first (both tier 1), then "
   "Searing Flame I (tier 2, area 16+), then Considered Casting (tier 2, area 16+) as sockets "
   "open. There is no bare 'Burgeon' gem and no III tiers yet -- do not hunt them at 16. "
   "Cut duplicate Ignite I / Searing Flame I copies: Radiance needs its own.")}

LATE_INC = {
 "skill": "Incinerate (real gem 31+)",
 "supports": ["Burgeon II", "Searing Flame III", "Ignite III", "Considered Casting", "Fire Mastery"],
 "notes": ("ENDGAME link (KallTorak Dec 20: first four; Fire Mastery derived 5th, +1 Fire level). "
   "Real gem tier 9, level 31, 57 Int -- pre-fuel with Elemental Weakness casts. Upgrade path: "
   "keep Burgeon I / Ignite I / Searing Flame I at 31, Ignite II + Searing Flame II at area 33+, "
   "Burgeon II + Searing Flame III at area 45+, Ignite III + Fire Mastery at area 55+. "
   "Fire Exposure is NOT this link (tier 4, area 45+; Mathil sockets it in Blazing Glare).")}

RAD_NOTE = ("Granted by Radiant Grief. EARLY (16): Ignite I + Searing Flame I first, Swift Affliction I "
  "3rd, Fire Attunement 4th. Upgrades: Swift Affliction II + Ignite II + Searing Flame II area 33+, "
  "Searing Flame III area 45+, Ignite III + Fire Mastery area 55+. Endgame list shown. "
  "Scouring Flame (tier 0, Verisium Remnant/trade only, not cuttable) can replace Searing Flame III "
  "-- same family, never both. Never Elemental Focus (stops Ignite).")
SOLAR_RAD_NOTE = ("Granted by Radiant Grief. EARLY (16): Ignite I + Searing Flame I first, Swift Affliction I "
  "3rd, Fire Attunement 4th. Upgrades: Swift Affliction II + Ignite II area 33+, Searing Flame III "
  "area 45+, Ignite III + Fire Mastery area 55+. Endgame list shown assumes Scouring Flame "
  "(tier 0, Verisium Remnant/trade only, not cuttable) replacing Searing Flame III -- same family, "
  "never both; without Scouring, run Searing Flame III. Never Elemental Focus.")

def pick(order, when, typ, name, why, for_skill=None):
    p = {"order": order, "when": when, "gemType": typ, "pick": name, "why": why}
    if for_skill: p["forSkill"] = for_skill
    return p

HEAD = [
 pick(1, "Level 1 · first gem", "skill", "Entangle", "Clear 1-15. LEVEL FIRST before anything."),
 pick(2, "First 2 uncut supports", "support", "Controlled Destruction + Rapid Casting I",
      "Both into Entangle.", "Entangle"),
 pick(3, "Clearfell stash", "skill", "Frost Bomb", "Boss Elemental Exposure all game."),
 pick(4, "Level-2 gem · Red Vale", "skill", "Contagion", "Lowest-life mob, then Entangle. Keep low."),
 pick(5, "Starting staff", "skill", "Volcano (no cut)", "Temporary boss channel. Do NOT level."),
 pick(6, "Level 16 · helmet", "skill", "Radiance", "Granted by Radiant Grief (25 Dex). Turn ON, walk."),
 pick(7, "Level 16 · gloves", "skill", "Candlemaker's Incinerate",
      "Granted by Candlemaker. Early boss channel, different skill from real Incinerate gem."),
 pick(8, "Level 16 supports", "support", "Ignite I + Searing Flame I",
      "Radiance first two sockets (tiers 1 and 2).", "Radiance"),
 pick(9, "Level 16 supports", "support", "Burgeon I + Ignite I (copy)",
      "Candlemaker's Incinerate first two sockets. No bare 'Burgeon' gem exists.",
      "Candlemaker's Incinerate"),
 pick(10, "Area 16+ supports", "support", "Searing Flame I (copy) + Considered Casting",
      "Candlemaker 3rd/4th sockets as they open (both tier 2).", "Candlemaker's Incinerate"),
 pick(11, "Next supports", "support", "Swift Affliction I + Fire Attunement",
      "Radiance 3rd/4th sockets.", "Radiance"),
]

def fix_radiance(b):
    d = b["detail"]
    b["supports"] = ("Radiance early: Ignite I, Searing Flame I, Swift Affliction I, Fire Attunement; "
      "endgame Ignite III, Searing Flame III, Swift Affliction II, Fire Attunement, Fire Mastery. "
      "Candlemaker's Incinerate: Burgeon I, Ignite I, Searing Flame I, Considered Casting. "
      "Never Elemental Focus on Radiance (stops Ignite).")
    links = []
    for g in d["gemLinks"]:
        if g["skill"] == "Radiance":
            g = {**g, "supports": ["Ignite III", "Searing Flame III", "Swift Affliction II",
                                   "Fire Attunement", "Fire Mastery"], "notes": RAD_NOTE}
        elif g["skill"].startswith("Candlemaker"):
            g = {**EARLY_INC, "iconUrl": g.get("iconUrl"), "iconSource": g.get("iconSource"),
                 "notes": EARLY_INC["notes"] + " Retired at Flameblast 53 -- do not over-invest Jeweller's Orbs here."}
            g = {k: v for k, v in g.items() if v}
        elif g["skill"] == "Flameblast":
            g = {**g, "supports": ["Searing Flame III", "Ignite III", "Swift Affliction II",
                                   "Considered Casting", "Controlled Destruction"],
                 "notes": ("Boss skill from level 53 (Mathil poe.ninja snapshot supports). Can centre on "
                   "Solar Orb. Until area 45/55 keep Searing Flame II / Ignite II versions.")}
        links.append(g)
    d["gemLinks"] = links
    d["gemPickOrder"] = HEAD + [
     pick(12, "Area 25+", "jeweller", "Lesser Jeweller's Orb on Radiant Grief",
          "3rd Radiance socket if helmet rolled 2 (skip if already 3-4, e.g. corrupted 4).", "Radiance"),
     pick(13, "Level 30 · staff", "skill", "Solar Orb",
          "Granted by The Searing Touch. Ignite pulses + Flameblast anchor."),
     pick(14, "Area 33+ supports", "support", "Swift Affliction II + Ignite II + Searing Flame II",
          "Tier-3 upgrades for Radiance/Candlemaker links.", "Radiance"),
     pick(15, "Level 45+ · belt", "skill", "Blazing Glare",
          "Granted by Solerai's Radiance. Blind = faster ignites."),
     pick(16, "Area 45+", "jeweller", "Greater Jeweller's Orb on Radiant Grief",
          "4th Radiance socket: Fire Attunement.", "Radiance"),
     pick(17, "Area 45+ supports", "support", "Searing Flame III + Burgeon II",
          "Tier-4 upgrades (Burgeon II only if keeping Candlemaker past 53).", "Radiance"),
     pick(18, "Level 53", "skill", "Flameblast", "Boss skill replaces Candlemaker's Incinerate (Mathil)."),
     pick(19, "Area 55+ supports", "support", "Ignite III + Fire Mastery",
          "Tier-5 endgame Radiance supports.", "Radiance"),
     pick(20, "Area 65+", "jeweller", "Perfect Jeweller's Orb on Radiant Grief",
          "5th Radiance socket: Fire Mastery (+1 Fire level).", "Radiance"),
    ]

def fix_solar(b):
    d = b["detail"]
    b["supports"] = ("Radiance early: Ignite I, Searing Flame I, Swift Affliction I, Fire Attunement; "
      "endgame Scouring Flame (or Searing Flame III), Ignite III, Swift Affliction II, Fire Attunement, "
      "Fire Mastery. Candlemaker's Incinerate (16-30): Burgeon I, Ignite I, Searing Flame I, "
      "Considered Casting. Incinerate gem (31+): Burgeon II, Searing Flame III, Ignite III, "
      "Considered Casting, Fire Mastery. Never Elemental Focus on ignite links.")
    links = []
    for g in d["gemLinks"]:
        if g["skill"] == "Radiance":
            g = {**g, "notes": SOLAR_RAD_NOTE}
            links.append(g)
        elif g["skill"].startswith("Incinerate") or g["skill"].startswith("Candlemaker"):
            icon = {k: g[k] for k in ("iconUrl", "iconSource") if g.get(k)}
            links.append({**EARLY_INC, **icon})
            links.append({**LATE_INC, **icon})
        elif g["skill"] == "Living Bomb":
            g = {**g, "supports": ["Overabundance II", "Rapid Casting II", "Considered Casting", "Fire Mastery"],
                 "notes": ("LATER boss layer (Mathil snapshot; Fire Mastery 4th). Level after Radiance/Incinerate. "
                   "Tier 3, available level 6/14 Int: seed explodes, infusion remnant for Incinerate ground.")}
            links.append(g)
        elif g["skill"] == "Blazing Glare":
            g = {**g, "supports": ["Cooldown Recovery II", "Magnified Area II", "Zenith II", "Fire Exposure"],
                 "notes": ("Granted Solerai's belt (Mathil snapshot supports). Blind = ignites burn faster. "
                   "Fire Exposure lives HERE, not in Incinerate.")}
            links.append(g)
        else:
            links.append(g)
    # dedupe if tool rerun (early+late already present)
    seen, out = set(), []
    for g in links:
        if g["skill"] in seen: continue
        seen.add(g["skill"]); out.append(g)
    d["gemLinks"] = out
    d["gemPickOrder"] = HEAD + [
     pick(12, "Level 22 · 41 Int", "skill", "Elemental Weakness",
          "Self-cast curse; later also fills real Incinerate fuel."),
     pick(13, "Area 25+", "jeweller", "Lesser Jeweller's Orb on Radiant Grief",
          "3rd Radiance socket if helmet rolled 2 (skip if already 3-4, e.g. corrupted 4).", "Radiance"),
     pick(14, "Level 31 · 57 Int", "skill", "Incinerate (real gem)",
          "Boss main from here. Move Burgeon I / Ignite I / Searing Flame I / Considered Casting over; "
          "pre-fuel Elemental Weakness x2-3. Candlemaker gloves retired."),
     pick(15, "Area 33+ supports", "support", "Swift Affliction II + Ignite II + Searing Flame II",
          "Tier-3 upgrades for Radiance/Incinerate links.", "Radiance"),
     pick(16, "After Incinerate", "skill", "Living Bomb",
          "Later boss layer (tier 3, lvl 6/14 Int available early, level later). Seed + infusion."),
     pick(17, "Level 45+ · belt", "skill", "Blazing Glare",
          "Granted by Solerai's Radiance. Blind = faster ignites; Fire Exposure sockets here."),
     pick(18, "Area 45+ supports", "support", "Burgeon II + Searing Flame III",
          "Tier-4 Incinerate/Radiance upgrades.", "Incinerate"),
     pick(19, "Area 45+", "jeweller", "Greater Jeweller's Orb on Radiant Grief",
          "4th Radiance socket: Fire Attunement.", "Radiance"),
     pick(20, "Area 55+ supports", "support", "Ignite III + Fire Mastery",
          "Tier-5 endgame supports (cut copies for Radiance + Incinerate).", "Incinerate"),
     pick(21, "Area 65+", "jeweller", "Perfect Jeweller's Orb on Radiant Grief",
          "5th Radiance socket: Fire Mastery (+1 Fire level).", "Radiance"),
     pick(22, "Trade / Verisium only", "support", "Scouring Flame (optional)",
          "Tier 0, not cuttable. Replaces Searing Flame III in Radiance (same family).", "Radiance"),
    ]
    d["gemPickOrderGaps"] = ["Original untested order derived from sourced unlocks: Radiance 16, "
      "Candlemaker's Incinerate 16-30, real Incinerate 31/57 Int, support tiers area 16/33/45/55."]

def main():
    k = json.loads(DATA.read_text(encoding="utf-8"))
    for b in k["builds"]:
        if b["id"] == "radiance-shaman": fix_radiance(b); print("fixed", b["id"])
        if b["id"] == "solar-furnace-shaman": fix_solar(b); print("fixed", b["id"])
    DATA.write_text(json.dumps(k, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
