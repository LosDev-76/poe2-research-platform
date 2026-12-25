#!/usr/bin/env python3
"""Class-variant passive audit fix (Jack, 2026-12-25).

Planner now displays GGG overridePairs variants per class. This fixes the
build data to match in-game names/effects for each build's class:
- ED Contagion Lich: Raw Power -> Raw Destruction; ADD Entropy path
  (22314, 45522, 64046) — Mobalytics ED Lich guides take Entropy Act 1;
  site allocation was missing it. 107 -> 110 pts, stages stay 40/80.
- Minion Infernalist: Elemental Force -> Power of the Dead; ADD Raw
  Destruction 51184 (adjacent, minions 16% — text said respec out based on
  generic spell-only Raw Power). 108 -> 109.
- Cyclone Duelist: Battle-hardened -> Untouchable, Feel no Pain ->
  Effortless Grace; ADD Guts and Glory path (38779, 44605) — guide-listed
  Remorseless wrongly skipped as projectile; Duelist variant is melee.
  121 -> 123.
- CI Assassin: Crashing Wave -> Assassinate. Totem Shaman: Devoted
  Protector -> Bastion of the Forest. Soul Bank: drop "(Witch)" suffixes,
  fix Living Death warning + stale generic-label gap note.
- Minion Spirit Walker text: Honed Instincts -> Primal Instinct (Huntress).
Mercenary/Ranger/Sorceress generic names are correct for those classes and
are left alone. Idempotent. Then: python3 research_engine.py export
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"


def rename_text(obj, pairs):
    if isinstance(obj, dict):
        return {k: rename_text(v, pairs) for k, v in obj.items()}
    if isinstance(obj, list):
        return [rename_text(v, pairs) for v in obj]
    if isinstance(obj, str):
        for a, b in pairs:
            obj = obj.replace(a, b)
        return obj
    return obj


def add_nodes(ta, add, stage_add):
    for i in add:
        if i not in ta["nodeIds"]:
            ta["nodeIds"].append(i)
    ta["points"] = len(ta["nodeIds"])
    for stage, ids in stage_add.items():
        cur = ta["stages"][stage]
        # prepend so boundary shifts move old tail nodes, not the new core
        ta["stages"][stage] = [i for i in ids if i not in cur] + cur


def shift_stage_boundary(ta, stage, nxt, count):
    """Move last `count` nodes of stage into next stage (keep sizes)."""
    cur, nxt_ids = ta["stages"][stage], ta["stages"][nxt]
    moved = [i for i in cur[-count:] if i not in nxt_ids]
    ta["stages"][stage] = cur[:-count] if len(cur) > count else cur
    ta["stages"][nxt] = moved + [i for i in nxt_ids if i not in moved]


def main():
    k = json.loads(P.read_text(encoding="utf-8"))
    builds = {b["id"]: b for b in k["builds"]}

    # --- ED Contagion Lich ---
    b = builds["ed-contagion-lich"]
    b["detail"] = rename_text(b["detail"], [("Raw Power", "Raw Destruction")])
    ta = b["detail"]["treeAllocation"]
    if 64046 not in ta["nodeIds"]:
        add_nodes(ta, [22314, 45522, 64046],
                  {"leveling": [22314, 45522, 64046],
                   "earlyMaps": [22314, 45522, 64046],
                   "endgame": [22314, 45522, 64046]})
        shift_stage_boundary(ta, "leveling", "earlyMaps", 3)
        shift_stage_boundary(ta, "earlyMaps", "endgame", 3)
    if not any(t["id"] == 64046 for t in ta["targets"]):
        ta["targets"].insert(1, {
            "id": 64046, "name": "Entropy", "role": "core",
            "why": "Witch variant: 20% increased Chaos Damage, 18% increased "
                   "Skill Effect Duration. Act 1 core (Mobalytics ED Lich); "
                   "was missing from this allocation — fixed 2026-12-25."})
    for t in ta["targets"]:
        if t["id"] == 51184:
            t["name"] = "Raw Destruction"

    # --- Minion Infernalist ---
    b = builds["minion-infernalist"]
    b["detail"] = rename_text(b["detail"], [
        ("Raw Power, Elemental Force — leveling only, respec out",
         "Raw Destruction, Power of the Dead — Witch variants, minion damage, keep"),
        ("Raw Power, Empowering Remains", "Empowering Remains"),
        ("Elemental Force", "Power of the Dead"),
        ("spell damage near Witch start (Power of the Dead)",
         "Witch-start minion damage (Power of the Dead, Raw Destruction)"),
    ])
    ta = b["detail"]["treeAllocation"]
    if 51184 not in ta["nodeIds"]:
        add_nodes(ta, [51184], {"leveling": [51184], "earlyMaps": [51184],
                                "endgame": [51184]})
        shift_stage_boundary(ta, "leveling", "earlyMaps", 1)
        shift_stage_boundary(ta, "earlyMaps", "endgame", 1)
    if not any(t["id"] == 51184 for t in ta["targets"]):
        ta["targets"].insert(1, {
            "id": 51184, "name": "Raw Destruction", "role": "core",
            "why": "Witch variant: minions deal 16% increased Damage, 16% "
                   "increased Spell Damage, +10 Intelligence. Adjacent to "
                   "the Witch start — was wrongly treated as generic "
                   "spell-only and left out; fixed 2026-12-25."})
    for t in ta["targets"]:
        if t["id"] == 3823:
            t["name"] = "Power of the Dead"

    # --- Cyclone Duelist ---
    b = builds["cyclone-master-at-arms"]
    b["detail"] = rename_text(b["detail"], [
        ("Battle-hardened", "Untouchable"),
        ("Feel no Pain", "Effortless Grace"),
        ("Skip Remorseless + Ricochet: guide lists them, but both are "
         "projectile notables — projectile damage/chain is wasted on "
         "Cyclone; the west path reaches the same melee notables without them",
         "Guts and Glory taken (guide's Remorseless — Duelist variant is "
         "15% attack damage, not projectile). Skip Armed to the Teeth "
         "(guide's Ricochet): melee variant, but 4 points and the tree is full"),
        ("guide lists Remorseless/Ricochet at 1-23, but both are projectile "
         "notables (official stats) and neither is needed for travel — "
         "removed from recommended tree, west melee path used instead",
         "guide lists Remorseless/Ricochet at 1-23; Duelist variants are "
         "Guts and Glory / Armed to the Teeth (melee). Guts and Glory added "
         "2026-12-25 (121->123); Armed to the Teeth skipped, tree full"),
    ])
    ta = b["detail"]["treeAllocation"]
    if 44605 not in ta["nodeIds"]:
        add_nodes(ta, [38779, 44605], {"endgame": [38779, 44605]})
    if not any(t["id"] == 44605 for t in ta["targets"]):
        ta["targets"].insert(2, {
            "id": 44605, "name": "Guts and Glory", "role": "core",
            "why": "Duelist variant: 15% increased Attack "
                   "Damage, 10% increased Damage if you've Killed Recently, "
                   "+5 Strength and Dexterity. Guide-listed; was wrongly "
                   "skipped as projectile — fixed 2026-12-25."})
    for t in ta["targets"]:
        if t["id"] == 56910:
            t["name"] = "Untouchable"
        if t["id"] == 44836:
            t["name"] = "Effortless Grace"

    # --- Renames only ---
    b = builds["ci-dagger-assassin-topzkung"]
    b["detail"] = rename_text(b["detail"], [("Crashing Wave", "Assassinate")])
    b = builds["totem-shaman"]
    b["detail"] = rename_text(b["detail"],
                              [("Devoted Protector", "Bastion of the Forest")])
    b = builds["minion-spirit-walker"]
    b["detail"] = rename_text(b["detail"], [
        ("Honed Instincts, Careful Aim",
         "Primal Instinct (Huntress variant of Honed Instincts), Careful Aim"),
        ("(Honed Instincts, Careful Aim",
         "(Primal Instinct, Careful Aim")])

    # --- Soul Bank wording ---
    b = builds["soul-bank-lich"]
    b["detail"] = rename_text(b["detail"], [
        ("Raw Destruction (Witch)", "Raw Destruction"),
        ("Entropy (Witch)", "Entropy"),
        ("NEVER take Living Death (planner name Rapid Recharge)",
         "NEVER take Living Death"),
        ("Witch variant of Raw Power: ", "Raw Destruction: "),
        ("Witch-start spell damage: Raw Power,", "Witch-start spell damage: Raw Destruction,"),
        ("Witch variant of Principal Infusion: ", "Entropy: "),
        ("NOT Living Death/Rapid Recharge, which is minion-only",
         "NOT Living Death, which is minion-only"),
        ("Witch variant nodes: planner labels are generic — in game Raw "
         "Power=Raw Destruction, Principal Infusion=Entropy, Rapid "
         "Recharge=Living Death (minion, NEVER take).",
         "Witch variant nodes shown with in-game names (Entropy, Raw "
         "Destruction); Living Death is minion-only, NEVER take."),
        ("Witch chaos/ES core: Raw Power,", "Witch chaos/ES core: Raw Destruction, Entropy,"),
    ])

    P.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
    for bid in ["ed-contagion-lich", "minion-infernalist", "cyclone-master-at-arms"]:
        ta = builds[bid]["detail"]["treeAllocation"]
        print(bid, ta["points"],
              {s: len(v) for s, v in ta["stages"].items()})
    print("done")


if __name__ == "__main__":
    main()
