#!/usr/bin/env python3
"""Force correct class-start exit for spell Druid builds.

Audit 2026-12-22 (Jack screenshot): every build tree was connected to its
class start, but BFS shortest-path chose the Armour/ES defence exit for
Druid spell builds instead of Spell and Attack Damage (node 50084).
Radiance Shaman is fixed in build_radiance_shaman_tree.py; this script
re-paths Entangle Oracle's existing targets through the spell exit,
banning the Armour/ES exit (13855), keeping the original point budget.
Idempotent: rerunning reproduces the same allocation.
"""
import json
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORCED = {"entangle-oracle": (50084, 13855)}  # build -> (start node, banned exit)


def load_tree():
    payload = ""
    for i in range(1, 40):
        f = ROOT / "assets" / f"tree-{i}.js"
        if not f.exists():
            break
        payload += json.loads(f.read_text(encoding="utf-8").split(".push(", 1)[1].rstrip(");\n"))
    return json.loads(payload)


def main():
    tree = load_tree()
    N = tree["nodes"]
    adj = [[] for _ in N]
    for a, b in tree["edges"]:
        adj[a].append(b)
        adj[b].append(a)
    id2i = {n[0]: i for i, n in enumerate(N)}
    knowledge = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))

    def path(allocated, target, banned):
        prev = {s: -1 for s in allocated}
        q = deque(allocated)
        while q:
            cur = q.popleft()
            if cur == target:
                out = []
                while cur != -1 and cur not in allocated:
                    out.append(cur)
                    cur = prev[cur]
                return out[::-1]
            for nb in adj[cur]:
                if nb not in prev and nb not in banned and N[nb][6] < 0 and N[nb][3] not in (4, 5, 6):
                    prev[nb] = cur
                    q.append(nb)
        return None

    for bid, (start_id, banned_id) in FORCED.items():
        b = next(x for x in knowledge["builds"] if x["id"] == bid)
        ta = b["detail"]["treeAllocation"]
        budget = ta["points"]
        banned = {id2i[banned_id]}
        allocated = {id2i[start_id]}
        order = [id2i[start_id]]
        remaining = list(ta["targets"])
        taken, gaps = [], list(ta.get("gaps") or [])
        while remaining:
            best = None
            for t in remaining:
                cand = id2i[t["id"]]
                p = [] if cand in allocated else path(allocated, cand, banned)
                if p is None:
                    continue
                if best is None or len(p) < best[0]:
                    best = (len(p), t, cand, p)
            if best is None:
                break
            cost, t, cand, p = best
            remaining.remove(t)
            if len(allocated) + cost > budget:
                gaps.append(f"Target '{t['name']}' skipped after spell-start re-path: over {budget} points.")
                continue
            for x in p:
                if x not in allocated:
                    allocated.add(x)
                    order.append(x)
            taken.append(t)
        ids = [N[i][0] for i in order]
        ta["nodeIds"] = ids
        ta["targets"] = taken
        ta["points"] = len(ids)
        ta["stages"] = {"leveling": ids[:40], "earlyMaps": ids[:80], "endgame": ids}
        ta["gaps"] = gaps
        print(f"{bid}: {len(ids)}/{budget} pts, first={ids[:3]}, targets={[t['name'] for t in taken]}")
    (ROOT / "data/knowledge.json").write_text(
        json.dumps(knowledge, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
