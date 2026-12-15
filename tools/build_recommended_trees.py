#!/usr/bin/env python3
"""Build recommended passive allocations for the 18 builds.

Targets = notable/keystone NAMES found verbatim in each build's researched
passivePriorities (knowledge.json), matched exactly against GGG official tree
node names, then greedy auto-pathed from the class start within 123 points.
Ascendancy targets = researched ascendancyOrder names matched in that
ascendancy's nodes, auto-pathed within 8 points.
Basis is always "derived-from-priorities": no guide author's exact planner
allocation was extractable/verifiable, so none is claimed.
Builds with <6 named targets get stat-keyword-derived supplementary targets
(flagged in gaps, confidence low).
"""
import json, re
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEYWORDS = ["physical", "fire", "cold", "lightning", "chaos", "minion", "totem",
            "spell", "area", "mana", "life", "armour", "energy shield",
            "evasion", "critical", "attack speed", "cast speed", "projectile",
            "poison", "bleeding", "elemental", "plant", "fissure"]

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
        adj[a].append(b); adj[b].append(a)
    # main-tree notable/keystone name -> node index (nearest dup resolved later)
    by_name = {}
    for i, n in enumerate(N):
        if n[3] in (1, 2) and n[6] < 0 and n[4]:
            by_name.setdefault(n[4], []).append(i)
    names = sorted(by_name, key=len, reverse=True)
    cls_by_name = {c["name"]: c for c in tree["classes"]}

    def start_for(cls):
        ci = cls_by_name[cls]["index"]
        return next(i for i, n in enumerate(N) if n[3] == 4 and ci in n[7])

    def path(allocated, root, target, allowed):
        prev = {root: -1}; q = deque([root] + list(allocated))
        for s in allocated:
            prev.setdefault(s, -1)
        while q:
            cur = q.popleft()
            if cur == target:
                out = []
                while cur != -1 and cur not in allocated and cur != root:
                    out.append(cur); cur = prev[cur]
                return out[::-1]
            for nb in adj[cur]:
                if nb not in prev and allowed(nb):
                    prev[nb] = cur; q.append(nb)
        return None

    knowledge = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
    for b in knowledge["builds"]:
        det = b["detail"]
        bullets = det.get("passivePriorities") or []
        text = " | ".join(bullets)
        claimed, found = [], []
        for nm in names:  # longest first; claim spans to avoid nested matches
            for m in re.finditer(r"(?<![A-Za-z])" + re.escape(nm) + r"(?![A-Za-z])", text):
                if any(m.start() < e and s < m.end() for s, e in claimed):
                    continue
                claimed.append((m.start(), m.end()))
                why = next((x for x in bullets if nm in x), "")
                found.append((m.start(), nm, why))
                break
        targets = [{"name": nm, "why": why[:160]} for _, nm, why in sorted(found)]
        gaps = []
        if len(targets) < 6:
            kws = [k for k in KEYWORDS if k in text.lower()]
            scored = []
            for i, n in enumerate(N):
                if n[3] == 1 and n[6] < 0 and n[4] not in {t["name"] for t in targets}:
                    hits = sum(1 for k in kws if k in n[5].lower())
                    if hits >= 2:
                        scored.append((-hits, n[4]))
            for _, nm in sorted(scored)[:14]:
                targets.append({"name": nm, "why": f"stat-keyword match ({', '.join(kws[:4])}) — no named notable in source priorities"})
            gaps.append("Source priorities named few/no notables; supplementary targets derived by stat-keyword matching — verify in guide.")
        root = start_for(b["class"])
        allocated, order, taken = set(), [], []
        remaining = list(targets)
        while remaining:
            best = None
            for t in remaining:
                for cand in by_name.get(t["name"], []):
                    if cand in allocated:
                        p = []
                    else:
                        p = path(allocated, root, cand,
                                 lambda j: N[j][6] < 0 and N[j][3] != 6)
                    if p is None:
                        continue
                    cost = len([x for x in p if x not in allocated])
                    if best is None or cost < best[0]:
                        best = (cost, t, cand, p)
            if best is None:
                break
            cost, t, cand, p = best
            remaining.remove(t)
            if len(allocated) + cost > 123:
                gaps.append(f"Target '{t['name']}' skipped: path would exceed 123 points.")
                continue
            for x in p:
                if x not in allocated:
                    allocated.add(x); order.append(x)
            taken.append({**t, "id": N[cand][0]})
        # ascendancy
        asc = next(a for a in cls_by_name[b["class"]]["ascendancies"]
                   if a["name"] == b["ascendancy"])
        ai = tree["ascIds"].index(asc["id"])
        aroot = next(i for i, n in enumerate(N) if n[3] == 5 and n[6] == ai)
        a_alloc, a_order, a_taken = set(), [], []
        for entry in det.get("ascendancyOrder") or []:
            nm = re.split(r"\s*\(|\s+—\s+|\s+-\s+", entry)[0].strip()
            nm = re.sub(r"^(Flex|Target|Variant note):\s*", "", nm)
            cands = [i for i, n in enumerate(N)
                     if n[6] == ai and n[4] and (n[4] == nm or nm.startswith(n[4]) or n[4] in entry)]
            cands = [i for i in cands if N[i][3] != 5]
            if not cands:
                gaps.append(f"Ascendancy node '{nm}' not matched by name in official tree.")
                continue
            cands = [i for i in cands if N[i][0] not in {x["id"] for x in a_taken}]
            if not cands:
                continue
            cand = min(cands, key=lambda i: len(path(a_alloc, aroot, i,
                        lambda j: N[j][6] == ai and N[j][3] != 6) or [9] * 99))
            p = path(a_alloc, aroot, cand, lambda j: N[j][6] == ai and N[j][3] != 6)
            if p is None or len(a_alloc) + len([x for x in p if x not in a_alloc]) > 8:
                gaps.append(f"Ascendancy node '{nm}' skipped: over 8-point budget or unreachable.")
                continue
            for x in p:
                if x not in a_alloc:
                    a_alloc.add(x); a_order.append(x)
            a_taken.append({"name": N[cand][4], "id": N[cand][0], "why": entry[:160]})
        ids = [N[i][0] for i in order]
        det["treeAllocation"] = {
            "class": b["class"], "ascendancy": asc["id"],
            "ascendancyName": b["ascendancy"],
            "nodeIds": ids,
            "ascendancyNodeIds": [N[i][0] for i in a_order],
            "targets": taken, "ascendancyTargets": a_taken,
            "basis": "derived-from-priorities",
            "confidence": "low" if (det.get("basis") == "partial" or len(found) < 6) else "medium",
            "source": "Target notables/keystones named in this build's researched passive priorities; auto-pathed on GGG official tree 1.0.0. Not the guide author's exact tree.",
            "points": len(ids), "ascendancyPoints": len(a_order),
            "stages": {"leveling": ids[:40], "earlyMaps": ids[:80], "endgame": ids},
            "gaps": gaps,
        }
        print(f"{b['id']}: {len(ids)}/123 pts, {len(taken)} targets, "
              f"asc {len(a_order)}/8 ({len(a_taken)} targets), conf {det['treeAllocation']['confidence']}, gaps {len(gaps)}")
    (ROOT / "data/knowledge.json").write_text(
        json.dumps(knowledge, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
