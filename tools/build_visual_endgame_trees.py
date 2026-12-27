#!/usr/bin/env python3
"""Visual endgame trees: exact in-game shape from client-derived Atlas data.

Source (pinned): ExileData / RePoE-fork PoE2 1.0.1.2.2 passive_skill_trees/Atlas.json
  https://data.exiledata.dev/poe2/1.0.1.2.2/passive_skill_trees/Atlas.json
  sha256 e0a31d0bc17d0639fff62c9579f6785c8a2b0845ed420a3035b06747886a14a9 (ExileData manifest)
GGG publishes no PoE2 Atlas export; this is extracted from the game client
(metadata/atlasskillgraphs/atlasskillgraph.psg + PassiveSkills tables).
Usage: python3 tools/build_visual_endgame_trees.py /path/to/Atlas.json
Writes guideDetail.endgameTrees into data/knowledge.json (local truth).
Node coordinates: group centre + orbit radius at position_clockwise,
x = gx + r*sin(theta), y = gy - r*cos(theta), theta = 2*pi*pos/skills_per_orbit.
Stored y is already screen-down (root at bottom, tree grows up), verified
against Jack's in-game Breach tree screenshot 2026-12-27.
Icons: game icon .dds basename -> poe2db CDN .webp hotlink (Jack-approved
fan-site icon exception, attribution in footer/guide). No art bundled.
Recommended order: endgame guides draft 2026-12-27 (relax/GPU-safe).
Cumulative points computed by BFS pathing from the allocated set, root and
free nodes cost 0, every other node costs 1.
"""
import collections
import hashlib
import json
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data/knowledge.json"
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/Atlas.json")
raw = SRC.read_bytes()
a = json.loads(raw)
sha = hashlib.sha256(raw).hexdigest()

# guide id -> (subtree id or Generic, title, colour, recommended targets in order, pick notes)
TREES = [
    ("atlas-core-tree", "Generic", "Atlas Core Tree", "#d9b45c",
     ["Scattered Relics", "Eons of Contamination", "Eons of Domination",
      "Adaptive Biology", "Eons of Escalation", "Environment of the Exceptional",
      "Mutating Monsters", "Matriarch's Power", "Divine Power"],
     {"Scattered Relics": "Shrines first: safe power, low density.",
      "Eons of Contamination": "Magic monsters + Irradiated Tablets + Waystones.",
      "Eons of Domination": "Overseer Tablets from Powerful Map Bosses.",
      "Adaptive Biology": "Gateway gate, area level 70+. First danger jump.",
      "Eons of Escalation": "Rare monsters duplicated + Waystones.",
      "Environment of the Exceptional": "Burning Monolith gate, area level 75+. Rare Tablets +1 modifier.",
      "Mutating Monsters": "More rare modifiers. Only when rares die walking.",
      "Matriarch's Power": "Fortress hall boss loot, late.",
      "Divine Power": "Fortress pinnacle boss loot, late."}),
    ("expedition-tree", "Expedition", "Expedition Tree", "#c98a4a",
     ["Steady Development", "Strategic Advantage", "Sown Seeds",
      "Expanding Territory", "Feeling Lucky?", "Calculated Investment",
      "The Quest Continues", "Double or Nothing"],
     {"Steady Development": "Extra Explosive early, extra Remnant later.",
      "Strategic Advantage": "Impact while tanky, Speed later.",
      "Sown Seeds": "Logbook sustain.",
      "Expanding Territory": "More encounters while learning.",
      "Feeling Lucky?": "Liquid Verisium access.",
      "Calculated Investment": "Power early, Quantity on safe chains.",
      "The Quest Continues": "Grand Expedition modifiers + area level.",
      "Double or Nothing": "Keep Nothing while gearing."}),
    ("ritual-tree", "Ritual", "Ritual Tree", "#9a6ac9",
     ["Patient Devotion", "Reborn in Shadow", "Bring Forth the Unseen",
      "Royal Tithe", "Hour of the Nameless", "Ongoing Chants",
      "Umbral Gathering", "Magnanimous Offerings", "Mysterious Rites",
      "Traveller's Woe", "Invigorated Sacrifices", "Spreading Darkness"],
     {"Patient Devotion": "Tempting Offers is on this path. Better altar choices first.",
      "Ongoing Chants": "Take before first Head of the King: Rite runs 6 maps.",
      "Magnanimous Offerings": "After the Bodach pinnacle.",
      "Traveller's Woe": "Tainted rewards choice.",
      "Spreading Darkness": "After the pinnacle."}),
    ("abyss-tree", "Abyss", "Abyss Tree", "#6ac9a8",
     ["Vile Treasures", "Balance of Power", "From Below", "Dark Depths",
      "Sprawling Rupture", "Unholy Influence", "Dark Bloodlines",
      "Lord of the Pit", "Ghastly Relics", "Shadow of Undeath", "Abyssal Ire"],
     {"Vile Treasures": "Choose Omens.",
      "Balance of Power": "Choose Ulaman. Strange Aversions is on this path.",
      "Lord of the Pit": "Proliferation / extra Abyss first. Avoid Agitation early.",
      "Abyssal Ire": "Last: Depths boss chance, area level 78+."}),
    ("fate-of-vaal-tree", "Incursion", "Fate of the Vaal — Temple Tree", "#c94a4a",
     ["Stolen Authority", "Offerings to the Queen", "Training and Preparation",
      "Military Reinforcements", "Protected Treasures", "Expanded Designs",
      "Secrets of the Ancients", "Royal Prerogative", "Riches of the Empire",
      "Atziri's Assets"],
     {"Stolen Authority": "Destabilisation smalls on the path first.",
      "Training and Preparation": "+1 Temple area level.",
      "Secrets of the Ancients": "Check tooltip: 1.0.1 changed it, hotfix touched it.",
      "Atziri's Assets": "Temple Currency/Wealth for steady value."}),
    ("breach-tree", "Breach", "Breach Tree", "#b44ac9",
     ["Moment of Risk", "Reality Wound", "Shape the Chains",
      "Essence Transference", "Sole Purpose", "Growing Wealth",
      "Exquisite Design", "Diverse Control", "Tear Open the Rift"],
     {"Moment of Risk": "Breeding Program is on this path: choose Lavish Wombgifts.",
      "Reality Wound": "Anti-rush: Breach collapses 10 seconds slower.",
      "Shape the Chains": "Grow Quantity first, Empower Rares only when rares die fast.",
      "Tear Open the Rift": "Last, Stronghold spending."}),
    ("delirium-tree", "Delirium", "Delirium Tree", "#7a8ac9",
     ["You can't scare me anymore!", "Is this about me... or you?",
      "I see your true nature now!", "Recurring Nightmares"],
     {"You can't scare me anymore!": "First defensive step. Sell tablets for now.",
      "Recurring Nightmares": "Sole keystone, last, when fog maps are comfortable."}),
]

EXPECTED = {"Generic": 81, "Expedition": 25, "Ritual": 37, "Abyss": 36,
            "Incursion": 37, "Breach": 33, "Delirium": 32}

place = {}
for g in a["groups"]:
    for p in g["passives"]:
        place[p["hash"]] = (g, p)
assert len(place) == 281 == len(a["passives"]), (len(place), len(a["passives"]))

adj = collections.defaultdict(set)
edges = set()
for g in a["groups"]:
    for p in g["passives"]:
        for c in p["connections"]:
            adj[p["hash"]].add(c)
            adj[c].add(p["hash"])
            edges.add(tuple(sorted((p["hash"], c))))

def clean(text):
    text = re.sub(r"\[([^\]|]+)\|([^\]]+)\]", r"\2", text)
    text = re.sub(r"\[([^\]]+)\]", r"\1", text)
    return text.replace("\n", " ").strip()

def subtree_of(v):
    return (v.get("atlas_subtree") or {}).get("id", "Generic")

def node_xy(h):
    g, p = place[h]
    r = a["orbit_radii"][p["radius"]]
    if not r:
        return round(g["x"]), round(g["y"])
    theta = 2 * math.pi * p["position_clockwise"] / a["skills_per_orbit"][p["radius"]]
    return round(g["x"] + r * math.sin(theta)), round(g["y"] - r * math.cos(theta))

def node_type(v):
    if v["is_atlas_root"]:
        return "root"
    if v["is_free"]:
        return "free"
    if v["is_keystone"]:
        return "choice"
    if v["is_notable"]:
        return "notable"
    return "small"

def icon_url(v):
    # Art/2DArt/SkillIcons/passives/AtlasTrees/X.dds -> poe2db CDN webp
    path = v["icon"].rsplit(".", 1)[0]
    return "https://cdn.poe2db.tw/image/" + path + ".webp"

trees = []
for guide_id, sub, title, colour, targets, notes in TREES:
    nodes = [v for v in a["passives"].values() if subtree_of(v) == sub]
    assert len(nodes) == EXPECTED[sub], (sub, len(nodes))
    by_name = {v["name"]: v for v in nodes}
    root = next(v for v in nodes if v["is_atlas_root"])
    # BFS recommended route, cumulative points
    alloc = {root["hash"]}
    pts = 0
    route = []
    for t in targets:
        assert t in by_name, (sub, t)
        h = by_name[t]["hash"]
        if h not in alloc:
            prev = {x: None for x in alloc}
            q = collections.deque(alloc)
            while q:
                x = q.popleft()
                if x == h:
                    break
                for y in adj[x]:
                    if y not in prev:
                        prev[y] = x
                        q.append(y)
            assert h in prev, (sub, t)
            path, x = [], h
            while x is not None and x not in alloc:
                path.append(x)
                x = prev[x]
            for x in path:
                if not a["passives"][str(x)]["is_free"]:
                    pts += 1
                alloc.add(x)
        route.append({"name": t, "hash": h, "points": pts,
                      "note": notes.get(t, "")})
    hashes = {v["hash"] for v in nodes}
    out_nodes = []
    for v in sorted(nodes, key=lambda v: v["hash"]):
        x, y = node_xy(v["hash"])
        out_nodes.append({
            "h": v["hash"], "n": v["name"] or "Start", "t": node_type(v), "x": x, "y": y,
            "icon": icon_url(v),
            "stats": [clean(s) for s in v["stat_text"]],
            "rec": v["hash"] in alloc,
        })
    out_edges = [[u, w] for (u, w) in sorted(edges) if u in hashes and w in hashes]
    xs = [n["x"] for n in out_nodes]
    ys = [n["y"] for n in out_nodes]
    total = sum(1 for v in nodes if not v["is_atlas_root"] and not v["is_free"])
    trees.append({
        "guideId": guide_id, "id": sub, "title": title, "colour": colour,
        "points": total, "nodeCount": len(nodes), "root": root["hash"],
        "bounds": [min(xs), min(ys), max(xs), max(ys)],
        "nodes": out_nodes, "edges": out_edges, "route": route,
    })
    print(sub, len(nodes), "nodes", total, "points", len(out_edges), "edges",
          "route", [(r["name"], r["points"]) for r in route])

# Atlas Masters boards: 4 rows x 3, from endgame guide data; column order
# inside a row is NOT verified (sources disagree) and is labelled as such.
MASTERS = [
    {"id": "hilda", "name": "Hilda's Hunting", "colour": "#c98a4a",
     "rows": [["Breeding Season", "Mighty Prey", "Contagious Carrion"],
              ["Dangerous Game", "Soul Eaters", "Will of the Draíocht"],
              ["Call of the Spirits", "Ancient Inscriptions", "Lethal Adaptation"],
              ["Patient Battue", "Gutting and Skinning", "Claimed Territories"]],
     "picks": ["Mighty Prey", "Breeding Season", "Ancient Inscriptions",
               "Gutting and Skinning"],
     "note": "Mighty Prey first: 25% boss becomes Powerful. Patient Battue only when bossing is easy."},
    {"id": "doryani", "name": "Doryani", "colour": "#6ac9a8",
     "rows": [["Stitch the Flesh", "Archaic Corruption", "Evolutionary Pressure"],
              ["Improved Calibration", "Disengaged Safeties", "Careful Procurement"],
              ["Volatile Connection", "Mechanical Guardians", "Hidden Patterns"],
              ["Dam the River", "Remnants of Greatness", "Head of the Snake"]],
     "picks": ["Stitch the Flesh", "Hidden Patterns", "Remnants of Greatness"],
     "note": "Stitch the Flesh +1 revive while learning. Evolutionary Pressure is juice with danger. Head of the Snake deathless pinnacle only."},
    {"id": "jado", "name": "Jado", "colour": "#9a6ac9",
     "rows": [["Trove Seekers", "In The Wrong Hands", "Unexpected Missions"],
              ["Unforeseen Threats", "Mysterious Gifts", "Secrets of the Azmeri"],
              ["Partial Translations", "Stolen Relics", "Long Days"],
              ["Keen Appraisal", "Untold Histories", "Ancient Activations"]],
     "picks": ["In The Wrong Hands", "Unforeseen Threats", "Partial Translations"],
     "note": "Partial Translations for same-type expensive tablets. Secrets of the Azmeri replaced Eastern Knowledge in 1.0."},
]

# Real master icons: poe2db Masters_of_the_Atlas lists each passive with its
# game icon AtlasMasters/<Master>Keystone<N>.webp in row-major order
# (verified 2026-12-27, all 36 HEAD 200). Rows above follow that order.
for _m, _prefix in zip(MASTERS, ["Hilda", "Doryani", "Jado"]):
    _flat = [n for row in _m["rows"] for n in row]
    assert len(_flat) == 12
    _m["icons"] = {name: ("https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/"
                          f"passives/AtlasMasters/{_prefix}Keystone{i}.webp")
                   for i, name in enumerate(_flat, 1)}

data = {
    "version": "1.0.1.2.2",
    "source": "ExileData / RePoE-fork PoE2 1.0.1.2.2 passive_skill_trees/Atlas.json, extracted from the game client. GGG publishes no PoE2 Atlas export.",
    "sourceUrl": "https://data.exiledata.dev/poe2/1.0.1.2.2/passive_skill_trees/Atlas.json",
    "sourceSha256": sha,
    "iconSource": "Game icons hotlinked from poe2db CDN, property of Grinding Gear Games, unofficial fan guide.",
    "gaps": [
        "Choice-node option lists and unlock-gate text are not in Atlas.json; the guide text below each tree carries the picks and gates.",
        "Masters boards are 4 rows x 3 with 4 points; row order and real icons from poe2db Masters_of_the_Atlas (AtlasMasters keystone icons, verified 2026-12-27).",
        "Connector curves are drawn straight; in game some connectors spline. Node positions and connections are exact game data.",
    ],
    "trees": trees,
    "masters": MASTERS,
}

d = json.loads(P.read_text())
d.setdefault("guideDetail", {})["endgameTrees"] = data
P.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print("endgameTrees written:", len(trees), "trees,",
      sum(t["nodeCount"] for t in trees), "nodes, sha", sha[:12])
