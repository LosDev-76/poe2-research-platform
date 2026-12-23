#!/usr/bin/env python3
"""Rework Radiance/Solar tree extra + ascendancy toward POSA_HoboMaxxing (lvl91, poe.ninja Dec 23 2026).
Core 79 (Druid spell exit 50084) unchanged. Extra reordered: MoM, One With Flame,
Self Immolation (only after reduction stack), 3 jewel sockets, faster-ignite notables,
Illuminated Crown, Dependable Ward = exactly 123. Ascendancy = POSA four.
Idempotent."""
import json
from collections import deque
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def load_tree():
    payload = ""
    for i in range(1, 40):
        f = ROOT / "assets" / f"tree-{i}.js"
        if not f.exists(): break
        payload += json.loads(f.read_text(encoding="utf-8").split(".push(", 1)[1].rstrip(");\n"))
    return json.loads(payload)

tree = load_tree(); N = tree["nodes"]
adj = [[] for _ in N]
for a, b in tree["edges"]: adj[a].append(b); adj[b].append(a)
byid = {n[0]: i for i, n in enumerate(N)}
byname = {}
for i, n in enumerate(N):
    if n[4] and n[6] < 0: byname.setdefault(n[4], []).append(i)
druid = next(c for c in tree["classes"] if c["name"] == "Druid")
root = next(i for i, n in enumerate(N) if n[3] == 4 and druid["index"] in n[7])
banned = {byid[13855]}  # Armour/ES exit, wrong start for Radiance

def path(alloc, target, allowed):
    prev = {root: -1}; q = deque([root] + list(alloc))
    for s in alloc: prev.setdefault(s, -1)
    while q:
        cur = q.popleft()
        if cur == target:
            out = []
            while cur != -1 and cur not in alloc and cur != root:
                out.append(cur); cur = prev[cur]
            return out[::-1]
        for nb in adj[cur]:
            if nb not in prev and allowed(nb): prev[nb] = cur; q.append(nb)
    return None

EXTRA = [
    ("Mind Over Matter", "POSA keystone: damage from Mana before Life. Take only when mana pool/regen ready (50% less Mana Recovery); refund this 1 pt if Incinerate starves"),
    ("One With Flame", "50% reduced Ignite Magnitude on you — take BEFORE Self Immolation"),
    ("Self Immolation", "Ignites reflected to you + 40% reduced Ignite on you. ONLY with Heatproof 30 + travel 15 + One With Flame 50 + this 40 = 135% total, else refund"),
    ("JEWEL", "Jewel socket 1: ignite magnitude / life / Light Radius jewel"),
    ("JEWEL", "Jewel socket 2: ignite magnitude / life / resistance jewel"),
    ("JEWEL", "Jewel socket 3 (POSA runs 3 jewels): Time-Lost/From Nothing endgame, rare Sapphire now"),
    ("Searing Heat", "100% Flammability Magnitude, ignites 10% faster"),
    ("Smoke Inhalation", "Ignites 12% faster + ailment duration"),
    ("Incendiary", "60% Flammability Magnitude"),
    ("Arsonist", "Ignites deal damage 18% faster"),
    ("Illuminated Crown", "20% Light Radius (Radiance area + ignite magnitude)"),
    ("Dependable Ward", "+8% Chaos Resistance (POSA chaos 16% is endgame rarity tradeoff, do not copy at 56)"),
]
ASC = ["Reactive Growth", "Wisdom of the Maji", "Sacred Flow", "Avatar of Evolution"]
ASC_WHY = {
    "Reactive Growth": "1. Reactive Growth (Adaptation, 10% less elemental damage taken — POSA pick, close-range defence)",
    "Wisdom of the Maji": "2. Wisdom of the Maji (Bonded rune/idol modifiers — Desert Rune Ignite Magnitude, POSA pick)",
    "Sacred Flow": "3. Sacred Flow (+40 Spirit per empty charm slot — POSA pick, replaces Turning of the Seasons; value grows with Solerai's 2-slot + Ancient Vows + Idol of Maxarius empty slots)",
    "Avatar of Evolution": "4. Avatar of Evolution (physical taken as elemental + double Adaptation — POSA pick)",
}
PRIORITIES = [
    "KEEP core (79 pts, Druid SPELL exit 50084, not Armour/ES exit 13855): Burning Nature, Flamekeeper, Molten Carapace, Cirel of Tarth's Light, Immolation, Melting Flames, Fulmination, Pyromancer, Slow Burn, Firestarter, Heatproof",
    "Level 56-65 order (extra, in tree order): Mind Over Matter (1 pt from core, only if mana ready) -> One With Flame -> Self Immolation (only at 135% reduced ignite on you total) -> 3x Jewel Socket -> Searing Heat",
    "Level 65-90 order: Smoke Inhalation -> Incendiary -> Arsonist -> Illuminated Crown (20% Light Radius) -> Dependable Ward (+8% chaos) = 123/123",
    "REFUND if allocated: Self Immolation without One With Flame + Heatproof (reflected ignites drain you), any Spell Damage notables (Radiance is not a spell, +Fire Skill levels only), any Critical notables (Radiance cannot crit), cold/lightning/minion/attack clusters, Armour/ES start exit nodes, Chakra of Sight allocated on tree (22 pts — anoint it or Magnum Opus instead)",
    "Ascendancy POSA four: Reactive Growth -> Wisdom of the Maji -> Sacred Flow -> Avatar of Evolution. Refund Turning of the Seasons for Sacred Flow when empty charm slots exist",
    "Campaign (respecable): Sun Clan +1 charm slot, Venom Draught of the Veil, Rakiata's Lesson if armour/block (POSA) else Kaom's Lesson hybrid — swap free on Passive Skill screen",
]

k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
for b in k["builds"]:
    if b["id"] not in ("radiance-shaman", "solar-furnace-shaman"): continue
    d = b["detail"]; ta = d["treeAllocation"]
    core_ids = ta["coreNodeIds"]
    alloc = {byid[i] for i in core_ids}; order = [byid[i] for i in core_ids]
    targets = [t for t in ta["targets"] if t.get("role") == "core"]
    for name, why in EXTRA:
        if name == "JEWEL":
            cands = [i for i, n in enumerate(N) if n[3] == 3 and n[6] < 0 and i not in alloc]
            label = "Jewel Socket"
        else:
            cands = [i for i in byname[name] if i not in alloc]; label = name
        best = None
        for cand in cands:
            p = path(alloc, cand, lambda j: N[j][6] < 0 and N[j][3] != 6 and j not in banned)
            if p is not None and (best is None or len(p) < len(best[1])): best = (cand, p)
        assert best, name
        for x in best[1]:
            alloc.add(x); order.append(x)
        targets.append({"name": label, "why": why, "id": N[best[0]][0], "role": "extra", "note": why})
    assert len(order) == 123, len(order)
    # ascendancy POSA four
    asc = next(a for a in druid["ascendancies"] if a["name"] == "Shaman")
    ai = tree["ascIds"].index(asc["id"])
    aroot = next(i for i, n in enumerate(N) if n[3] == 5 and n[6] == ai)
    a_alloc = set(); a_order = []; a_taken = []
    for name in ASC:
        cand = next(i for i, n in enumerate(N) if n[6] == ai and n[4] == name)
        # path within ascendancy from aroot/a_alloc
        prev = {aroot: -1}; q = deque([aroot] + list(a_alloc))
        for s in a_alloc: prev.setdefault(s, -1)
        while q:
            cur = q.popleft()
            if cur == cand: break
            for nb in adj[cur]:
                if nb not in prev and N[nb][6] == ai and N[nb][3] != 6: prev[nb] = cur; q.append(nb)
        p = []; cur = cand
        while cur != -1 and cur not in a_alloc and cur != aroot:
            p.append(cur); cur = prev[cur]
        for x in p[::-1]:
            a_alloc.add(x); a_order.append(x)
        a_taken.append({"name": name, "id": N[cand][0], "why": ASC_WHY[name][:160]})
    assert len(a_order) == 8, (len(a_order), [N[i][4] for i in a_order])
    ids = [N[i][0] for i in order]
    ta.update(nodeIds=ids, ascendancyNodeIds=[N[i][0] for i in a_order], targets=targets,
              ascendancyTargets=a_taken, points=123, corePoints=len(core_ids),
              ascendancyPoints=8,
              stages={"core": core_ids, "leveling": ids[:40], "earlyMaps": ids[:80], "endgame": ids},
              source="POSA_HoboMaxxing endgame target (poe.ninja lvl91 Dec 23 2026: MoM keystone, Sacred Flow/Reactive Growth/Wisdom of the Maji/Avatar of Evolution, Sun Clan, Veil, Rakiata) step-by-step from lvl56. Core 79 derived fire/ignite/Light Radius (Mathil/ExFluent), extra reordered POSA-first auto-pathed on GGG tree 1.0.0. POSA exact node list not published in text fetch — notables beyond keystone/ascendancy are derived, labelled.",
              gaps=["POSA exact passive node list not in poe.ninja text fetch — keystone/ascendancy/campaign verified, extra notable order derived from POSA stats + KallTorak/ExFluent tree priorities.",
                    "Mind Over Matter at 56 is conditional on mana pool/regen; Self Immolation conditional on 135% reduced ignite on you. Both labelled in targets."])
    d["passivePriorities"] = PRIORITIES
    d["ascendancyOrder"] = [ASC_WHY[n] for n in ASC]
    b["passive"] = "POSA target: Druid spell-exit core fire/ignite/Light Radius (79), then Mind Over Matter, One With Flame + Self Immolation (135% reduced ignite), 3 jewel sockets, faster-ignite notables, Illuminated Crown. Ascendancy Reactive Growth/Wisdom of the Maji/Sacred Flow/Avatar of Evolution."
    print(b["id"], len(ids), [t["name"] for t in targets], [t["name"] for t in a_taken])
(ROOT / "data/knowledge.json").write_text(json.dumps(k, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
