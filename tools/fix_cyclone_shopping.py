#!/usr/bin/env python3
"""Cyclone shopping guardrails fix (2026-12-20).

Jack (level 28) asked for body-armour names, whether to buy 2x Greentusk,
and which Greentusk stats to buy. Checked against current base/item data:
- Cloaked Mail is level 26 Armour/Evasion but requires 25 Str / 25 Dex;
  Explorer Armour and Belly of the Beast (level 33) require 31 Str / 31 Dex.
  A Strength-default Duelist may not meet the Dex requirement in weapon
  set 1 (Greentusk's Dexterity only applies in set 3), so Steel Plate
  (level 27, 45 Str, pure Armour) is the safe base when Dex is short.
- Pariah's Embrace (unique Cloaked Mail, level 26) gives +50 Spirit and
  +(10-15) to all Attributes but no life or resistances: optional only
  when resistances are already covered and it is cheap.
- Greentusk rolls: Adds (8-12) to (14-20) Physical, (10-15)% Attack
  Speed, +(10-20) Dexterity; the Parried-duration implicit is a fixed
  +1 second (Sanctuary Sword base). The off-hand copy is utility, so buy
  the cheapest non-corrupted copy; do not pay a roll premium. The Parry
  skill itself comes from wielding any one-handed sword in the off-hand,
  not from a Greentusk-specific mod.

Idempotent: rerunning makes no further changes.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "knowledge.json"

BODY_BUDGET = (
    "Cloaked Mail rare (level 26, Armour/Evasion, needs 25 Str / 25 Dex) "
    "with life + resistances if your Dexterity meets it in weapon set 1; "
    "otherwise Steel Plate rare (level 27, pure Armour, 45 Str). "
    "Explorer Armour / Belly of the Beast at 33 need 31 Dex. "
    "Pariah's Embrace (unique, 26, +50 Spirit, +attributes, no life/"
    "resistances) only if cheap and resistances already covered"
)
BODY_PRIORITIES = (
    "Life, resistances, Armour/Evasion, 2 sockets; check the Dexterity "
    "requirement before buying (Greentusk Dexterity only counts in set 3) "
    "(+Spirit only for the elemental Trinity variant)"
)
SET3_PRIORITIES = (
    "Off-hand Greentusk: Engage applies Parried (not a Parry grant itself "
    "— the Parry skill comes from any 1H sword in the off-hand), Engage "
    "again consumes it (Frenzy Charge); Gladiator's Prowess = both "
    "stances; rest set 1. Buy the cheapest non-corrupted copy: rolls "
    "(attack speed 10-15%, Dexterity 10-20, added physical) barely "
    "matter for the off-hand utility copy, Parried +1s implicit is fixed"
)


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    changed = []
    cyc = next(b for b in data["builds"]
               if b["id"] == "cyclone-master-at-arms")["detail"]
    for slot in cyc["gearBySlot"]:
        if slot["slot"] == "Body armour":
            if slot["budgetOption"] != BODY_BUDGET:
                slot["budgetOption"] = BODY_BUDGET
                changed.append("cyclone body armour: named bases + Dex req")
            if slot["priorities"] != BODY_PRIORITIES:
                slot["priorities"] = BODY_PRIORITIES
                changed.append("cyclone body armour: priorities")
        if slot["slot"] == "Weapon set 3":
            if slot["priorities"] != SET3_PRIORITIES:
                slot["priorities"] = SET3_PRIORITIES
                changed.append("cyclone set 3: cheapest Greentusk, rolls")
    if changed:
        DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n",
                        encoding="utf-8")
    print("\n".join(changed) if changed else "no changes (already applied)")


if __name__ == "__main__":
    main()
