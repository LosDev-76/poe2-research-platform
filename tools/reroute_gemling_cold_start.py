#!/usr/bin/env python3
"""Forces of Nature start reroute for build #32 Gemling Cold Eviscerate.

Jack approved 2026-12-29: "Forces of Nature version, push gear + tree
together". The reused Duelist allocation took Mercenary start notables
Remorseless/Ricochet (projectile, wasted for melee). This reroutes the
Mercenary start through the attribute highway (42350 -> 61438 -> 28510 ->
10247, same route Cyclone/Oro trees already use), saving 4 points spent on
Battle-hardened (56910) + Forces of Nature cluster (30905, 64140, 3985).
Verified connected 123/123 on GGG 1.0.0 planner data; ascendancy unchanged.
Idempotent. Regenerates data chunks via research_engine.export_data_js.
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
KJ = ROOT / "data" / "knowledge.json"

REMOVE = [97, 14254, 13081, 44605, 8092, 59028, 41210, 43578]
BRIDGE = [42350, 61438, 28510, 56910, 10247]  # attribute highway + Battle-hardened
FORCES = [30905, 64140, 3985]                 # after 34201


def reroute(ids, include_forces):
    rest = [x for x in ids if x not in REMOVE and x not in BRIDGE
            and x not in FORCES and x not in (59779, 28370, 63526, 49657)]
    out = [59779] + BRIDGE + [28370, 63526, 49657] + rest
    if include_forces:
        i = out.index(34201)
        out = out[:i + 1] + FORCES + out[i + 1:]
    return out


def main():
    k = json.loads(KJ.read_text(encoding="utf-8"))
    b = next(x for x in k["builds"] if x["id"] == "gemling-cold-eviscerate")
    d = b["detail"]
    ta = d["treeAllocation"]
    before = {x["id"]: json.dumps(x, sort_keys=True)
              for x in k["builds"] if x["id"] != b["id"]}

    ta["nodeIds"] = reroute(ta["nodeIds"], True)
    ta["coreNodeIds"] = reroute(ta["coreNodeIds"], True)
    ta["stages"]["leveling"] = reroute(ta["stages"]["leveling"], False)
    ta["stages"]["core"] = reroute(ta["stages"]["core"], True)
    ta["stages"]["earlyMaps"] = reroute(ta["stages"]["earlyMaps"], True)
    ta["stages"]["endgame"] = reroute(ta["stages"]["endgame"], True)
    assert len(ta["nodeIds"]) == 123 and len(set(ta["nodeIds"])) == 123
    assert len(ta["coreNodeIds"]) == 85 and ta["corePoints"] == 85
    assert len(ta["stages"]["leveling"]) == 41
    assert len(ta["stages"]["core"]) == 85
    assert len(ta["stages"]["earlyMaps"]) == 85
    assert len(ta["stages"]["endgame"]) == 123
    assert not (set(REMOVE) & set(ta["nodeIds"]))
    assert len(ta["ascendancyNodeIds"]) == 8

    targets = [t for t in ta["targets"] if t["id"] not in (44605, 41210, 56910, 3985)]
    targets = [
        {"name": "Battle-hardened", "id": 56910, "role": "core",
         "why": "Battle-hardened: 20% increased Armour and Evasion Rating, "
                "hits against you have 20% reduced Critical Damage Bonus, "
                "+5 Strength and Dexterity. Taken on the Mercenary start "
                "attribute highway, replaces the wasted projectile start "
                "notables."},
        {"name": "Forces of Nature", "id": 3985, "role": "core",
         "why": "Forces of Nature: Attack Damage Penetrates 15% of Enemy "
                "Elemental Resistances, reached through two 12% increased "
                "Elemental Attack Damage nodes. Direct cold damage for Agnar "
                "and Herald of Ice, stacks with Agnar penetration against "
                "Frozen enemies and helps most on bosses that do not freeze."},
    ] + targets
    ta["targets"] = targets

    b["passive"] = (
        "Mercenary start rerouted 2026-12-29 through the attribute highway "
        "(no projectile start notables): Battle-hardened, Forces of Nature "
        "(15% elemental penetration), Unwavering Stance, sword/attack/cold "
        "damage, Combat Prowess, For Battle, Cruel Methods jewel socket, "
        "Life/Armour/Evasion/Stun Threshold, Giant Blood OPTIONAL endgame "
        "only for second sword. Derived allocation 123/123, not author-exact.")
    d["passivePriorities"][0] = (
        "Take in order: Mercenary start attribute highway (4 attribute "
        "nodes, +20 to any Attribute), Battle-hardened (20% increased "
        "Armour and Evasion Rating, hits against you have 20% reduced "
        "Critical Damage Bonus, +5 Strength and Dexterity), Unwavering "
        "Stance (4 points via 3 attribute nodes — Cannot be Light Stunned, "
        "Engage/Eviscerate not interrupted; downside Sprinting speed bonus "
        "halved, Heavy Stun and boss knockback still possible, keep Stone "
        "Charm), Forces of Nature in core (Attack Damage Penetrates 15% of "
        "Enemy Elemental Resistances)")
    ta["attributeNote"] = (
        "Start reroute adds +20 to any Attribute from 4 attribute bridge "
        "nodes (assign to meet Strength/Dexterity and Intelligence). "
        "Eviscerate gem 11 needs 41 Strength / 41 Dexterity, gem 20 needs "
        "86/86. Herald of Ice gem 11 needs 41 Dexterity / 41 Intelligence, "
        "gem 15 needs 62/62, do not force gem 20 86 Intelligence. Supports "
        "add about +20 Strength, +25 Dexterity, +35 Intelligence. Dual "
        "Agnar Giant Blood requirement 42 Strength / 33 Dexterity per sword.")
    ta["source"] = (
        "Derived allocation on GGG 1.0.0 tree with Mercenary start reroute "
        "2026-12-29 (attribute highway + Battle-hardened + Forces of "
        "Nature, no projectile start notables; Jack approved Forces of "
        "Nature version), Gemling ascendancy nodes from Oil Grenade Gemling "
        "allocation. Not author-exact.")
    d["gaps"] = [g for g in d["gaps"] if "Remorseless" not in g]
    note = ("Mercenary start reroute 2026-12-29: attribute highway replaces "
            "projectile start notables, saved 4 points spent on "
            "Battle-hardened + Forces of Nature; verified connected 123/123 "
            "on GGG 1.0.0 planner data, game patch 1.0.1.")
    if note not in d["gaps"]:
        d["gaps"].append(note)
    for step in d.get("stepByStepGuide", []):
        step["tree"] = [
            t.replace(
                "Allocate Remorseless, Ricochet (Mercenary start projectile "
                "notables, pathing cost only), Unwavering Stance, "
                "sword/attack/Life path",
                "Allocate Mercenary start attribute highway, "
                "Battle-hardened, Unwavering Stance, sword/attack/Life path")
            for t in step.get("tree", [])]

    blob = json.dumps(b)
    assert "Remorseless" not in blob and "Ricochet" not in blob, "stale text"
    after = {x["id"]: json.dumps(x, sort_keys=True)
             for x in k["builds"] if x["id"] != b["id"]}
    assert before == after, "other builds changed"

    KJ.write_text(json.dumps(k, ensure_ascii=False, indent=1) + "\n",
                  encoding="utf-8")
    import research_engine
    research_engine.export_data_js(k)
    print("reroute applied: nodeIds", len(ta["nodeIds"]),
          "core", len(ta["coreNodeIds"]),
          "leveling", len(ta["stages"]["leveling"]),
          "start", ta["nodeIds"][:9])
    return 0


if __name__ == "__main__":
    sys.exit(main())
