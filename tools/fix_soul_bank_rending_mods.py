#!/usr/bin/env python3
"""Soul Bank Lich: Rending Staff affix item-level wording.

Jack found no Withered Magnitude on level-33 Rending Staffs (2026-12-25).
poe2db verified: Withered Magnitude of Turmoil 19-29% ilvl50, of Entropy
31-37% ilvl78 (wand/staff); Decay inflicted of Rot ilvl45, of Putrefaction
ilvl75; Curse Magnitudes of Affliction ilvl45, of Torment ilvl75. None can
roll on the level-33 buy. Idempotent. Run after fix_soul_bank_withering.py,
then: python3 research_engine.py export
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"
GATES = ("Affix gates (poe2db): Withered Magnitude ilvl50+ (of Turmoil "
         "19-29%, of Entropy 31-37% ilvl78), Decay inflicted ilvl45+, "
         "Curse Magnitudes ilvl45+ — none roll on a level-33 staff.")


def main():
    k = json.loads(P.read_text(encoding="utf-8"))
    b = next(x for x in k["builds"] if x["id"] == "soul-bank-lich")
    d = b["detail"]

    w = d["gearBySlot"][0]
    w["priorities"] = ("Req 33/60 Int, grants Soulrend. Level-33 buy: "
                       "+Level of Chaos Spell Skills (ilvl36+ for +3) > "
                       "more spell damage > cast speed. NO Withered "
                       "Magnitude at 33 — that suffix needs ilvl50+.")
    w["budgetOption"] = ("Level 33: Rending Staff ilvl36+ with +3 chaos "
                         "levels, more spell damage, cast speed. Do not "
                         "search Withered Magnitude / Decay / curse mods "
                         "yet (ilvl45-50+).")
    w["endgameOption"] = ("Later upgrade ilvl50+: +4 chaos (ilvl55+) / +5 "
                          "(ilvl78+), more spell damage, cast speed, "
                          "Withered Magnitude (ilvl50+), Decay inflicted "
                          "or Curse Magnitudes (ilvl45+). Downside: "
                          "two-handed, no focus ES.")

    g = d["endgameGearGuide"]
    g["note"] = ("Checked 2026-12-24 vs poe2db.tw + Mobalytics ED Lich "
                 "(Dec 20 2026); affix gates rechecked 2026-12-25. "
                 "Minimums are shopping floors; prices volatile — "
                 "screenshot before paying. Scaling: chaos levels > "
                 "chaos damage > Withered Magnitude (ilvl50+ staff) > "
                 "Decay inflicted (ilvl45+) > Curse Magnitudes (ilvl45+) "
                 "> cast speed. " + GATES)
    r = g["rows"][0]
    r["minStats"] = ("LEVEL 33 BUY: ilvl36+ staff, +3 to Level of Chaos "
                     "Spell Skills, more spell damage, cast speed. "
                     "Withered Magnitude impossible here (ilvl50+). "
                     "Later: +4 ilvl55+ / +5 ilvl78+, Withered Magnitude, "
                     "Decay inflicted / Curse Magnitudes ilvl45+.")
    r["why"] = ("Chaos levels scale ED, Contagion, Dark Effigy and "
                "Soulrend together; Soulrend is the Decay cash-out. "
                "Level-33 value is +levels + more spell damage only.")
    r["downside"] = ("Two-handed: no focus, less ES than wand+focus. "
                     "Withered/Decay/curse suffixes are later ilvl45-50+ "
                     "upgrades, not level-33 shopping filters.")
    g["buyOrder"][0] = ("1 Rending Staff at 33 (ilvl36+, +3 chaos, more "
                        "spell damage, cast speed; NO Withered Magnitude)")
    if not any("Withered Magnitude" in s for s in g["skip"]):
        g["skip"].append("Paying extra / searching Withered Magnitude on a "
                         "level-33 staff — suffix needs ilvl50+")

    d["budgetUpgrades"][0] = (
        "1. Rending Staff at 33: ilvl36+ for +3 chaos levels, more spell "
        "damage, cast speed (Withered Magnitude ilvl50+ later; +4 ilvl55+, "
        "+5 ilvl78+)")
    d["endgameScaling"][0] = (
        "Chaos spell levels (staff + amulet) main axis; staff +4 ilvl55+, "
        "+5 ilvl78+, Withered Magnitude suffix ilvl50+ (of Entropy ilvl78+)")
    d["endgameScaling"][1] = (
        "Chaos damage > Withered Magnitude (staff ilvl50+) > Decay "
        "inflicted (ilvl45+) > Curse Magnitudes (ilvl45+) > cast speed "
        "(chaos scales Decay, spell damage does not)")

    for it in k.get("items", []):
        if it.get("name") == "Rending Staff":
            mods = it["detail"]["mods"]
            mods = [m for m in mods if "Minimum buy" not in m
                    and "Affix gates" not in m]
            mods.append("Level-33 buy: ilvl36+ for +3 chaos spell levels, "
                        "more spell damage, cast speed")
            mods.append(GATES)
            mods.append("Later upgrade: +4 chaos ilvl55+, +5 ilvl78+, "
                        "Withered Magnitude / Decay / curse suffixes")
            it["detail"]["mods"] = mods

    P.write_text(json.dumps(k, ensure_ascii=False, indent=1) + "\n",
                 encoding="utf-8")
    print("rending staff affix gates fixed")


if __name__ == "__main__":
    main()
