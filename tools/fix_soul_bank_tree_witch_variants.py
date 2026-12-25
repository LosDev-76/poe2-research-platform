#!/usr/bin/env python3
"""Soul Bank Lich tree: Witch class-variant node correction (Jack, 2026-12-25).

Jack's in-game tooltip showed Living Death (minions) where the site tree
allocated "Rapid Recharge" (17973). PoE2 class-variant passives: for Witch,
Rapid Recharge becomes Living Death (minion life/revive) and Raw Power
becomes Raw Destruction; Principal Infusion (64046) becomes Entropy
(20% chaos damage, 18% duration) — a core ED Lich notable the site tree
was missing. Verified poe2k Witch passives + Path of Muffins 1.0.1.

Swap (123/123 kept): OUT 17973 Living Death, 22691 its ES-Delay path node,
7706 Crypt Acolyte (corpse-consumed damage, dead in GPU rotation).
IN 22314, 45522 (Witch: spell/chaos smalls), 64046 Entropy.
Leveling stage: Entropy in, Necrolyte + 2 weak smalls deferred.
Idempotent. Run after fix_soul_bank_rending_mods.py, then:
python3 research_engine.py export
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"
OUT = [17973, 22691, 7706]
IN = [22314, 45522, 64046]


def swap(ids, out, inn):
    ids = [i for i in ids if i not in out]
    for i in inn:
        if i not in ids:
            ids.append(i)
    return ids


def main():
    k = json.loads(P.read_text(encoding="utf-8"))
    b = next(x for x in k["builds"] if x["id"] == "soul-bank-lich")
    d = b["detail"]
    ta = d["treeAllocation"]
    ta["nodeIds"] = swap(ta["nodeIds"], OUT, IN)
    ta["stages"]["endgame"] = swap(ta["stages"]["endgame"], OUT, IN)
    # leveling: Entropy path in; Necrolyte/Essence Infusion/attr leaf later
    # (517 + 31644 are branch connectors — must stay or stage disconnects)
    ta["stages"]["leveling"] = swap(ta["stages"]["leveling"],
                                    [14799, 42077, 30979], IN)
    if 517 not in ta["stages"]["leveling"]:  # repair first-cut version
        ta["stages"]["leveling"] = swap(ta["stages"]["leveling"],
                                        [42077, 30979], [517, 31644])
    ta["stages"]["earlyMaps"] = swap(ta["stages"]["earlyMaps"], [], IN)
    # targets: drop wrong/weak, rename Witch variants, add Entropy
    targets = [t for t in ta["targets"] if t["id"] not in (17973, 7706)]
    for t in targets:
        if t["id"] == 51184:
            t["name"] = "Raw Destruction (Witch)"
            t["why"] = ("Witch variant of Raw Power: 16% increased Spell "
                        "Damage, +10 Intelligence (minion part unused). "
                        "Entropy, Potent Incantation, Lingering Horror, "
                        "Void, Dark Entries are the damage rush.")
    if not any(t["id"] == 64046 for t in targets):
        targets.insert(2, {
            "name": "Entropy (Witch)", "id": 64046, "role": "core",
            "why": "Witch variant of Principal Infusion: 20% increased "
                   "Chaos Damage, 18% increased Skill Effect Duration. "
                   "Act 2 core — NOT Living Death/Rapid Recharge, which "
                   "is minion-only for Witch and must never be taken.",
            "note": ""})
    ta["targets"] = targets
    ta["source"] = ("Derived from ED Contagion Lich allocation, completed "
                    "to 123/123 with 2 tree jewel sockets (47055 chaos "
                    "cluster, 50864 curse cluster) on GGG tree export "
                    "1.0.0; Witch class-variant nodes corrected "
                    "2026-12-25 (Entropy in, Living Death out — planner "
                    "shows generic names, in-game Witch names differ). "
                    "Single always-on allocation; no weapon-set split "
                    "modelled (guides use set 1/set 2 curse points).")
    gap = ("Witch variant nodes: planner labels are generic — in game "
           "Raw Power=Raw Destruction, Principal Infusion=Entropy, "
           "Rapid Recharge=Living Death (minion, NEVER take). "
           "Weapon-set passive split not modelled; allocation is "
           "always-on main tree.")
    if gap not in ta["gaps"]:
        ta["gaps"].append(gap)
    b["passive"] = b["passive"].replace(
        "Raw Power, Potent Incantation",
        "Raw Destruction, Entropy, Potent Incantation").replace(
        "Insightfulness, Rapid Recharge, Lingering Whispers, "
        "Crypt Acolyte, Illuminated Crown",
        "Insightfulness, Lingering Whispers, Illuminated Crown")
    d["passivePriorities"] = [
        p.replace("Chaos core: Raw Power, Potent Incantation",
                  "Chaos core: Raw Destruction, Entropy, "
                  "Potent Incantation")
         .replace("Insightfulness, Rapid Recharge, Lingering Whispers, "
                  "Crypt Acolyte (Decay path), Illuminated Crown",
                  "Insightfulness, Lingering Whispers, Illuminated Crown")
        for p in d["passivePriorities"]]
    if not any("Living Death" in p for p in d["passivePriorities"]):
        d["passivePriorities"].insert(1,
            "NEVER take Living Death (planner name Rapid Recharge) — "
            "Witch variant is minion-only, dead points for Soul Bank. "
            "Level 31 order: Entropy + Lingering Horror done, then "
            "Void -> Whispers of Doom -> Dark Entries.")
    P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + "\n",
                 encoding="utf-8")
    print("soul-bank tree witch variants fixed:",
          len(ta["nodeIds"]), "points")


if __name__ == "__main__":
    main()
