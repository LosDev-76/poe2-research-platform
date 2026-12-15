"""Merge per-class gear research JSON files into data/knowledge.json.

Research files (research-gear-*.json in repo root) share one schema:
  {"classes": [{name, defence, needs, archetypes[], upgradeOrder[],
                confidence, basis, gaps[], sources[{title,url}],
                slots[{slot, iconUrl, iconSource, bases, mustHave[],
                       niceToHave[], avoid[], budget, endgame}]}]}

Adds classes[].gearGuide and registers new sources in the global list,
then regenerates the chunked data files via research_engine.export_data_js().
Local only — pushing is Jack's call.
"""
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import research_engine as engine  # noqa: E402


def main():
    knowledge = engine.load_knowledge()
    by_name = {c["name"]: c for c in knowledge["classes"]}
    known_urls = {s["url"] for s in knowledge["sources"]}
    merged, sources_added, icons = [], 0, 0
    for path in sorted(glob.glob(str(ROOT / "research-gear-*.json"))):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        for entry in data["classes"]:
            name = entry["name"]
            assert name in by_name, f"unknown class {name} in {path}"
            assert len(entry["slots"]) == 10, f"{name}: {len(entry['slots'])} slots"
            for slot in entry["slots"]:
                assert len(slot["mustHave"]) >= 3, f"{name}/{slot['slot']}"
                assert slot["iconUrl"].startswith("https://"), f"{name}/{slot['slot']}"
                icons += 1
            guide = {k: entry[k] for k in
                     ("defence", "needs", "archetypes", "upgradeOrder",
                      "confidence", "gaps", "sources", "slots")}
            guide["basis"] = "sourced" if entry["basis"] == "full" else "partial"
            by_name[name]["gearGuide"] = guide
            merged.append(name)
            for src in entry["sources"]:
                if src["url"] not in known_urls:
                    known_urls.add(src["url"])
                    knowledge["sources"].append({
                        "name": src["title"],
                        "type": "database" if "poe2wiki.net" in src["url"] else "guide",
                        "url": src["url"],
                        "use": "Gear by Class research (2026-12-15)",
                    })
                    sources_added += 1
    assert sorted(merged) == sorted(by_name), f"coverage {merged}"
    knowledge["meta"]["detailResearch"] = (
        "18 builds with detailed guides (12 full, 6 partial), per-class gear "
        "guides for all 10 classes (slot stat priorities + real base icons), "
        "plus detailed beginner, crafting, boss, farming, mechanics, item "
        "and skill guides. Gaps are shown per section.")
    out = ROOT / "data" / "knowledge.json"
    out.write_text(json.dumps(knowledge, ensure_ascii=False, indent=1,
                              sort_keys=True) + "\n", encoding="utf-8")
    engine.export_data_js(knowledge)
    print(f"merged {len(merged)}/10 classes, {icons} slot icons, "
          f"{sources_added} new sources (total {len(knowledge['sources'])})")


if __name__ == "__main__":
    main()
