#!/usr/bin/env python3
"""Add Unwavering Stance to Eviscerate Master at Arms tree path (2026-12-28).

Jack (level 70, Giant's Blood taken) dying to stun/knock; advised Unwavering
Stance. Shortest path from existing allocation: 16725 (allocated, pos 24) ->
54811 -> 57703 -> 16845 (3x +5 Attribute) -> 14540 Unwavering Stance = 4 pts.
Refunded to stay 123/123: Light on your Feet branch tail (58827, 3608
Battle Dance, 20749, 55131 Light on your Feet) - 'extra' target, first
refund candidate. Giant's Blood endgame path unchanged.
"""
import json
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data/knowledge.json"
k = json.loads(P.read_text(encoding="utf-8"))
b = next(x for x in k["builds"] if x["id"] == "eviscerate-master-at-arms")
d = b["detail"]; ta = d["treeAllocation"]
ids = list(ta["nodeIds"])
assert 14540 not in ids and len(ids) == 123

# verify path on official tree data in repo
payload = ""
for i in range(1, 40):
    f = ROOT / "assets" / f"tree-{i}.js"
    if not f.exists(): break
    payload += json.loads(f.read_text(encoding="utf-8").split(".push(", 1)[1].rstrip(");\n"))
tree = json.loads(payload); N = tree["nodes"]
by = {n[0]: i for i, n in enumerate(N)}
adj = [[] for _ in N]
for a, bb in tree["edges"]: adj[a].append(bb); adj[bb].append(a)
alloc = {by[x] for x in ids}
prev = {}; q = deque()
for a in alloc: prev[a] = -1; q.append(a)
target = by[14540]
while q:
    c = q.popleft()
    if c == target: break
    for nb in adj[c]:
        if nb not in prev and N[nb][6] < 0 and N[nb][3] != 6:
            prev[nb] = c; q.append(nb)
path = []; c = target
while c != -1: path.append(N[c][0]); c = prev[c]
path = path[::-1]
assert path == [16725, 54811, 57703, 16845, 14540], path
assert N[target][4] == "Unwavering Stance"

removed = [58827, 3608, 20749, 55131]  # Light on your Feet branch tail
for r in removed: assert r in ids
new_ids = [x for x in ids if x not in removed]
pos = new_ids.index(16725)
new_ids[pos+1:pos+1] = [54811, 57703, 16845, 14540]
assert len(new_ids) == 123 and len(set(new_ids)) == 123
# connectivity: every allocated node reachable from first node via allocated edges
alloc2 = {by[x] for x in new_ids}; root = by[new_ids[0]]
seen = {root}; st = [root]
while st:
    c = st.pop()
    for nb in adj[c]:
        if nb in alloc2 and nb not in seen: seen.add(nb); st.append(nb)
assert seen == alloc2, f"disconnected {alloc2-seen}"

core_len = 85  # was 81; +4 Unwavering path, same former core notables inside
ta.update({
    "nodeIds": new_ids,
    "coreNodeIds": new_ids[:core_len],
    "corePoints": core_len,
    "points": 123,
    "stages": {"leveling": new_ids[:44], "core": new_ids[:core_len],
               "earlyMaps": new_ids[:core_len], "endgame": new_ids},
    "source": "Re-audited 2026-12-28: meta notables (Sisters trio, Blood Rush, For Battle, Cruel Methods + jewel) auto-pathed on GGG tree; Unwavering Stance added 2026-12-28 (4 pts via 54811/57703/16845 attribute nodes, Light on your Feet branch refunded) for Light Stun immunity; dead block notables removed, Giant's Blood optional endgame. Not an author exact tree. Weapon-set points listed in passivePriorities, not modelled in planner v1.",
    "gaps": ["Derived tree, not author-exact; weapon-set points (30 per set) listed in text, not allocated in planner v1",
             "Giant's Blood optional endgame only, second sword + attributes first; block nodes removed, no shield",
             "Unwavering Stance: Cannot be Light Stunned, sprint hits cause 35% Heavy Stun buildup instead of instant knockdown; downside Movement Speed bonus from Sprinting is halved. Heavy Stun/knockback still possible."],
    "note": f"123/123 passive, core {core_len}, ascendancy 8/8 Master at Arms (Manifold Master taken). Unwavering Stance in leveling path (Light Stun immunity). Engage Weapon Set II, Eviscerate Weapon Set I.",
})
targets = [t for t in ta["targets"] if t["name"] != "Light on your Feet"]
us = {"name": "Unwavering Stance", "id": 14540, "role": "core",
      "why": "Unwavering Stance: Cannot be Light Stunned — Engage/Eviscerate no longer interrupted, leech keeps flowing; hits while Sprinting only cause 35% Heavy Stun buildup instead of instant knockdown",
      "note": "Take in leveling (path: 3 attribute nodes 54811 -> 57703 -> 16845 -> Unwavering Stance, 4 points). Downside: Movement Speed bonus from Sprinting is halved. Heavy Stun after ~3 sprint hits and boss knockback still possible — keep Stone Charm, raise Life."}
# insert after Armed to the Teeth (early order)
idx = next(i for i, t in enumerate(targets) if t["name"] == "Armed to the Teeth")
targets.insert(idx + 1, us)
ta["targets"] = targets

# readable order text
pp = d["passivePriorities"]
pp[0] = ("Take in order: Guts and Glory, Armed to the Teeth, Unwavering Stance (4 points via 3 attribute nodes — "
         "Cannot be Light Stunned, sprint hits only 35% Heavy Stun buildup; downside sprint speed bonus halved), "
         "Overwhelm, Singular Purpose, Combat Prowess, Blood Rush, For Battle, Cruel Methods + jewel socket beside it")
if not any("Unwavering Stance" in x for x in pp[1:]):
    pp.insert(1, "Stun fix (Jack level 70, Giant's Blood taken): Unwavering Stance is already in the leveling path above — "
                 "Light Stun immunity stops Engage/Eviscerate interrupts. Still keep Stone Charm, Heavy Belt implicit, "
                 "Life 2,200+; Heavy Stun/knockback from boss slams still needs Dodge Roll.")
b["passive"] = ("Duelist start: Guts and Glory, Armed to the Teeth, Unwavering Stance (Cannot be Light Stunned; "
                "sprint bonus halved), two-handed sword damage (Overwhelm, Singular Purpose), Combat Prowess, "
                "Blood Rush, For Battle, Cruel Methods + jewel socket, Sisters trio + Aspect of the Sisters, "
                "Tempered Defences / Prism Guard armour. No block nodes (no shield), Giant's Blood endgame only "
                "with second sword. Derived allocation 123/123 re-audited 2026-12-28, not an author's exact tree.")
# step guide tree lines
for s in d.get("stepByStepGuide", []):
    tree_lines = s.get("tree") or []
    if s.get("stage", "").startswith("Stage 2") and not any("Unwavering" in x for x in tree_lines):
        tree_lines.append("Unwavering Stance allocated in leveling path (gold path on Passives tab): Cannot be Light Stunned; downside sprint speed bonus halved. If stun deaths continue, check Life/resistances/Stone Charm — Heavy Stun and knockback are not removed.")
        s["tree"] = tree_lines
P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Unwavering Stance added at order pos {new_ids.index(14540)} (leveling), removed {removed}, 123/123 core {core_len}, targets {len(targets)}")
