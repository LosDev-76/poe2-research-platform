#!/usr/bin/env python3
"""Add Spirit pick to Radiance/Solar Furnace Shaman (Jack 2026-12-22 wasted
an Uncut Spirit Gem on Herald of Ash after being told to cut it).
Researched 2026-12-22:
- Herald of Ash: tier 4, 30 Spirit, Requires Any Martial Weapon, triggers
  only on non-Herald Attack overkill -- staff/wand spell build cannot use it.
- Mana Remnants: tier 4, 30 Spirit (fits Act 1's 30 Spirit), Int, no weapon
  requirement; 25% chance Mana Remnant on killing an enemy affected by an
  Elemental Ailment (Ignite counts) -- feeds Incinerate mana. ExFluent
  endgame Radiance Shaman runs it (with MoM).
- Blasphemy: tier 8, 60 Spirit per curse -- NOT cuttable/usable at 16 with
  30 Spirit; Act 3 Azak Bog gives +30 Spirit (60 total) + Uncut Spirit lvl10.
  Radiance: swap/add Blasphemy + Elemental Weakness then (drop Mana Remnants
  until more Spirit). Solar Furnace: curse stays self-cast for Incinerate
  fuel, so keep Mana Remnants.
- Gem Reshaping (Hooded One, in town): cut Spirit gem -> Uncut Spirit Gem
  same level for gold, quality lost. Nothing wasted but gold.
Idempotent."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/knowledge.json"

SPIRIT_LINK = {
 "skill": "Mana Remnants",
 "supports": [],
 "iconUrl": "https://www.poe2wiki.net/images/d/d3/Mana_Remnants_inventory_icon.png",
 "iconSource": "PoE2 Wiki file: Mana Remnants inventory icon.png",
 "notes": ("SPIRIT pick from Act 1 (tier 4, 30 Spirit = all your Spirit, Int, NO weapon "
   "requirement). Ignite kills spawn Mana Remnants (25%) -- walk over them, mana feeds "
   "Incinerate. Do NOT cut Herald of Ash: it requires a Martial Weapon and Attack overkill, "
   "staff/wand cannot use it. Blasphemy is tier 8 / 60 Spirit per curse -- not yet at 16.")}

def fix(b, solar):
    d = b["detail"]
    # gemLinks: ensure Mana Remnants card, no Herald card
    links = [g for g in d["gemLinks"] if g["skill"] not in ("Mana Remnants", "Herald of Ash")]
    # insert after Radiance card
    idx = next((i for i, g in enumerate(links) if g["skill"] == "Radiance"), 0)
    links.insert(idx + 1, dict(SPIRIT_LINK))
    d["gemLinks"] = links
    # gemPickOrder: insert Spirit pick after Volcano (order 5), renumber
    picks = [p for p in d["gemPickOrder"] if p["pick"] != "Mana Remnants"]
    spirit = {"order": 0, "when": "Act 1 · first Uncut Spirit Gem", "gemType": "spirit",
              "pick": "Mana Remnants",
              "why": ("30 Spirit, no weapon requirement; Ignite kills drop mana remnants. "
                      "NOT Herald of Ash (martial weapon only, staff cannot use)."),
              "forSkill": "Mana Remnants"}
    pos = next((i for i, p in enumerate(picks) if p["pick"].startswith("Volcano")), 4)
    picks.insert(pos + 1, spirit)
    later = ({"order": 0, "when": "Act 3 · Azak Bog +30 Spirit", "gemType": "spirit",
              "pick": "Keep Mana Remnants (curse self-cast)",
              "why": "60 Spirit total. Solar Furnace self-casts Elemental Weakness for Incinerate "
                     "fuel, so no Blasphemy (tier 8, 60/curse); keep Mana Remnants, add Arctic "
                     "Armour (30) only if defence needed.",
              "forSkill": "Mana Remnants"} if solar else
             {"order": 0, "when": "Act 3 · Azak Bog +30 Spirit", "gemType": "spirit",
              "pick": "Blasphemy + Elemental Weakness",
              "why": "60 Spirit total, Uncut Spirit lvl 10 cuts tier-8 Blasphemy (60/curse). "
                     "Swap Mana Remnants out until more Spirit (Act 5 / amulet) lets both run.",
              "forSkill": "Blasphemy"})
    picks = [p for p in picks if p["pick"] not in ("Blasphemy + Elemental Weakness",
                                                  "Keep Mana Remnants (curse self-cast)")]
    picks.append(later)
    for i, p in enumerate(picks, 1):
        p["order"] = i
    d["gemPickOrder"] = picks
    # leveling line
    line = ("Spirit: Act 1 first Uncut Spirit Gem -> Mana Remnants (30 Spirit, no weapon "
            "requirement, Ignite kills drop mana). NEVER Herald of Ash on staff/wand "
            "(martial weapon + Attack overkill only). Wrong cut? Hooded One Gem Reshaping "
            "in town returns the Uncut Spirit Gem for gold (quality lost).")
    if not any("Mana Remnants (30 Spirit" in s for s in d["leveling"]):
        d["leveling"].insert(1, line)
    if "Mana Remnants" not in b["skills"]:
        b["skills"].append("Mana Remnants")

def main():
    k = json.loads(DATA.read_text(encoding="utf-8"))
    for b in k["builds"]:
        if b["id"] == "radiance-shaman": fix(b, solar=False); print("fixed", b["id"])
        if b["id"] == "solar-furnace-shaman": fix(b, solar=True); print("fixed", b["id"])
    DATA.write_text(json.dumps(k, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
