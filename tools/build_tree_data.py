#!/usr/bin/env python3
"""Convert GGG's official PoE2 passive-tree export into compact local parts.

Source: https://github.com/grindinggear/poe2-skilltree-export (tag 1.0.0)
Usage:
  curl -L -o /tmp/data.json https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/1.0.0/data.json
  python3 tools/build_tree_data.py /tmp/data.json [--tag 1.0.0] [--commit <sha>]
Writes assets/tree-1.js..tree-N.js (chunked <60KB each for GitHub push limits).
Tree data + atlas COORDINATES are kept locally; the atlas IMAGES themselves
(skills/frame/background webp) are hotlinked at runtime from jsDelivr's mirror
of the official repo at the same tag, with styled-circle fallback offline.
Binary art is never bundled or pushed.
"""
import argparse, json, sys, urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHUNK = 60000
# node type codes
T = dict(small=0, notable=1, keystone=2, jewel=3, start=4, ascStart=5,
         mastery=6, attribute=7, choice=8)

def node_type(n):
    if n.get("classStartIndex") is not None: return T["start"]
    if n.get("isAscendancyStart"): return T["ascStart"]
    if n.get("isKeystone"): return T["keystone"]
    if n.get("isJewelSocket"): return T["jewel"]
    if n.get("isMastery"): return T["mastery"]
    if n.get("isMultipleChoice") or n.get("isMultipleChoiceOption"): return T["choice"]
    if n.get("isNotable"): return T["notable"]
    if n.get("isGenericAttribute"): return T["attribute"]
    return T["small"]

def convert(d, tag, commit):
    nodes = {k: v for k, v in d["nodes"].items() if "x" in v}
    ids = list(nodes.keys())
    idx = {k: i for i, k in enumerate(ids)}
    asc_ids = sorted({n["ascendancyId"] for n in nodes.values() if n.get("ascendancyId")})
    asc_idx = {a: i for i, a in enumerate(asc_ids)}
    rows = []
    for k in ids:
        n = nodes[k]
        stats = "\n".join(n.get("stats") or [])
        rows.append([int(k), round(n["x"]), round(n["y"]), node_type(n),
                     n.get("name") or "", stats,
                     asc_idx[n["ascendancyId"]] if n.get("ascendancyId") else -1,
                     n.get("classStartIndex") or []])
    edges = set()
    for k, n in nodes.items():
        for o in (n.get("out") or []) + (n.get("in") or []):
            if o in idx and o != k:
                a, b = sorted((idx[k], idx[o]))
                edges.add((a, b))
    # Curved connections: GGG "connections" entries with orbitX/orbitY are
    # drawn in game as arcs around that centre (cluster wheels such as the
    # Sisters trio). Preserve them; dropping them made the planner draw
    # straight chords and cluster shapes stopped matching the game.
    arcs = {}
    for k, n in nodes.items():
        for c in n.get("connections") or []:
            o = c.get("to")
            if o in idx and o != k and c.get("orbitX") is not None:
                a, b = sorted((idx[k], idx[o]))
                arcs[(a, b)] = [a, b, round(c["orbitX"]), round(c["orbitY"])]
    classes = []
    for ci, c in enumerate(d["classes"]):
        ascs = [{"id": a["id"], "name": a["name"]} for a in c.get("ascendancies", []) if a.get("name")]
        classes.append({"name": c["name"], "index": ci, "ascendancies": ascs})
    # Class/ascendancy variant passives: same graph node, different in-game
    # name/effects per class (e.g. Witch 64046 Entropy, not Principal
    # Infusion). overridePairs: graphNodeId -> skillOverrides id. Pairs whose
    # graph node is absent from the export (2 stale Druid pairs in 1.0.0) are
    # skipped and counted, never invented.
    def variant_map(pairs):
        out, skipped = {}, 0
        for gid, oid in (pairs or {}).items():
            ov = d.get("skillOverrides", {}).get(str(oid))
            if gid not in nodes or not ov:
                skipped += 1
                continue
            out[gid] = [ov.get("name") or "", "\n".join(ov.get("stats") or []),
                        T["notable"] if ov.get("isNotable") else T["small"]]
        return out, skipped
    variants, asc_variants, skipped_pairs = {}, {}, 0
    for c in d["classes"]:
        vm, sk = variant_map(c.get("overridePairs"))
        skipped_pairs += sk
        if vm: variants[c["name"]] = vm
        for a in c.get("ascendancies", []):
            vm, sk = variant_map(a.get("overridePairs"))
            skipped_pairs += sk
            if vm: asc_variants[a["id"]] = vm
    counts = {
        "nodes": len(rows), "edges": len(edges),
        "keystones": sum(1 for r in rows if r[3] == T["keystone"]),
        "notables": sum(1 for r in rows if r[3] == T["notable"]),
        "jewelSockets": sum(1 for r in rows if r[3] == T["jewel"]),
        "mastery": sum(1 for r in rows if r[3] == T["mastery"]),
        "ascendancyNodes": sum(1 for r in rows if r[6] >= 0),
        "classVariantNodes": sum(len(v) for v in variants.values()),
        "ascVariantNodes": sum(len(v) for v in asc_variants.values()),
        "skippedVariantPairs": skipped_pairs,
        "classStarts": sum(1 for r in rows if r[3] == T["start"]),
    }
    return {
        "meta": {"source": "GGG official poe2-skilltree-export", "repo": "grindinggear/poe2-skilltree-export",
                 "tag": tag, "commit": commit, "fetched": date.today().isoformat(),
                 "counts": counts, "bounds": [d["min_x"], d["min_y"], d["max_x"], d["max_y"]]},
        "classes": classes, "ascIds": asc_ids, "nodes": rows,
        "variants": variants, "ascVariants": asc_variants,
        "edges": [list(e) for e in sorted(edges)],
        "arcs": [arcs[k] for k in sorted(arcs)],
    }

CDN = "https://cdn.jsdelivr.net/gh/grindinggear/poe2-skilltree-export@{tag}/assets/"
CLASSES_BG = ["warrior","ranger","huntress","witch","sorceress","mercenary",
              "monk","druid","duelist","shadow"]

def fetch_json(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)

def build_art(d, tag, assets_dir=None):
    """Atlas coordinate maps: node -> icon rect, frames, class backgrounds."""
    def load(name):
        if assets_dir:
            return json.load(open(Path(assets_dir) / name, encoding="utf-8"))
        return fetch_json(CDN.format(tag=tag) + name)
    skills = load("skills.json")["frames"]
    icon_rect, icons = {}, []
    for key, v in skills.items():
        path = key.split(":", 1)[1]
        f = v["frame"]
        icon_rect[path] = len(icons)
        icons.append([f["x"], f["y"], f["w"], f["h"]])
    nodes = {k: v for k, v in d["nodes"].items() if "x" in v}
    node_icon, by_type = [], {}
    type_names = {v: k for k, v in T.items()}
    for n in nodes.values():
        idx = icon_rect.get(n.get("icon") or "", -1)
        node_icon.append(idx)
        tn = type_names[node_type(n)]
        tot, got = by_type.get(tn, (0, 0))
        by_type[tn] = (tot + 1, got + (1 if idx >= 0 else 0))
    frames = {k.split(":", 1)[1]: [v["frame"]["x"], v["frame"]["y"],
                                    v["frame"]["w"], v["frame"]["h"]]
              for k, v in load("frame.json")["frames"].items()}
    backgrounds = {}
    for cls in CLASSES_BG:
        bj = load(f"background-{cls}.json")["frames"]
        rects = [bj[k]["frame"] for k in sorted(bj, key=lambda k: int(k.rsplit("Class",1)[1]))]
        backgrounds[cls] = {"file": f"background-{cls}.webp",
                            "rects": [[r["x"], r["y"], r["w"], r["h"]] for r in rects]}
    def variant_icons(pairs_by_key):
        out = {}
        for key, pairs in pairs_by_key.items():
            m = {}
            for gid, oid in (pairs or {}).items():
                if gid not in nodes: continue
                ov = d.get("skillOverrides", {}).get(str(oid)) or {}
                idx = icon_rect.get(ov.get("icon") or "", -1)
                if idx >= 0: m[gid] = idx
            if m: out[key] = m
        return out
    var_icons = variant_icons({c["name"]: c.get("overridePairs") for c in d["classes"]})
    asc_var_icons = variant_icons({a["id"]: a.get("overridePairs")
                                   for c in d["classes"] for a in c.get("ascendancies", [])})
    mapped = sum(1 for i in node_icon if i >= 0)
    return {"meta": {"source": "GGG official poe2-skilltree-export atlas coordinates",
                     "tag": tag, "cdn": CDN.format(tag=tag),
                     "coverage": {"mapped": mapped, "total": len(node_icon),
                                  "byType": {k: list(v) for k, v in sorted(by_type.items())}}},
            "icons": icons, "nodeIcon": node_icon, "frames": frames,
            "variantIcons": var_icons, "ascVariantIcons": asc_var_icons,
            "backgrounds": backgrounds}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data_json")
    ap.add_argument("--tag", default="1.0.0")
    ap.add_argument("--commit", default="73854d1d3484e99dac5a4f82f3b6e0ab9ee45c18")
    ap.add_argument("--skip-art", action="store_true",
                    help="only regenerate tree parts; keep existing tree-art parts")
    ap.add_argument("--assets-dir", default=None,
                    help="dir with atlas JSONs; default: fetch from jsDelivr mirror of the tag")
    a = ap.parse_args()
    d = json.load(open(a.data_json, encoding="utf-8"))
    payload = json.dumps(convert(d, a.tag, a.commit), ensure_ascii=False, separators=(",", ":"))
    chunks = [payload[i:i + CHUNK] for i in range(0, len(payload), CHUNK)]
    assets = ROOT / "assets"
    for old in assets.glob("tree-[0-9]*.js"):
        old.unlink()
    for i, chunk in enumerate(chunks, 1):
        (assets / f"tree-{i}.js").write_text(
            "window.__TREE_PARTS=(window.__TREE_PARTS||[]);"
            f"window.__TREE_PARTS.push({json.dumps(chunk, ensure_ascii=False)});\n", encoding="utf-8")
    (assets / "tree-parts.json").write_text(json.dumps({"parts": len(chunks)}), encoding="utf-8")
    print(f"wrote {len(chunks)} parts, {len(payload)} chars payload")
    if a.skip_art:
        print("skipped art (existing tree-art parts kept)")
        print(json.dumps(json.loads(payload)["meta"], indent=1))
        return
    art = build_art(d, a.tag, a.assets_dir)
    apayload = json.dumps(art, ensure_ascii=False, separators=(",", ":"))
    achunks = [apayload[i:i + CHUNK] for i in range(0, len(apayload), CHUNK)]
    for old in assets.glob("tree-art-*.js"):
        old.unlink()
    for i, chunk in enumerate(achunks, 1):
        (assets / f"tree-art-{i}.js").write_text(
            "window.__TREE_ART_PARTS=(window.__TREE_ART_PARTS||[]);"
            f"window.__TREE_ART_PARTS.push({json.dumps(chunk, ensure_ascii=False)});\n", encoding="utf-8")
    print(f"wrote {len(achunks)} art parts, coverage {art['meta']['coverage']['mapped']}/{art['meta']['coverage']['total']}")
    print(json.dumps(json.loads(payload)["meta"], indent=1))

if __name__ == "__main__":
    main()
