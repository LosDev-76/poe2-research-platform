"""Remove Thunder Meteor Gemling from site data (Jack rejected it 'jelek'
2026-12-27, excluded from Knife Cyclone push). Tool script + poster files
stay local in workspace; only site data entry/cross-links/sources removed.
Knife Cyclone becomes build #29. Idempotent.
Then: python3 research_engine.py export
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data/knowledge.json"
k = json.loads(P.read_text(encoding="utf-8"))

k["builds"] = [b for b in k["builds"] if b["id"] != "thunder-meteor-gemling"]
for b in k["builds"]:
    for cross in (
        " ORIGINAL swap variant on same Gemling: Thunder Meteor Gemling (#/build/thunder-meteor-gemling) — Leap/Sunder 3 buttons, no Herald, untested.",
        " ORIGINAL Gemling variant: Thunder Meteor Gemling (#/build/thunder-meteor-gemling) — Thunderstep Leap + Sunder, untested.",
    ):
        b["summary"] = b["summary"].replace(cross, "")
THUNDER_SOURCE_URLS = {
    "https://poexile.com/news/2026-12-25-roy-thunderstep-titan/",
    "https://poe2tools.net/en/poe2-twink-leveling/",
    "https://pathofexile2guide.com/gemling-legionnaire/",
}
k["sources"] = [s for s in k["sources"]
                if "Thunder Meteor" not in s.get("use", "")
                and s.get("url") not in THUNDER_SOURCE_URLS]
k["meta"]["detailResearch"] = (
    "29 builds with detailed guides (20 sourced, 5 partial, 4 original-derived), "
    "per-class gear guides for all 10 classes, plus detailed beginner, crafting, "
    "boss, farming, mechanics, item and skill guides. "
    "Shadow Solo Leveling Assassin #27, Plague Bank Pathfinder #28 added 2026-12-26. "
    "Knife Cyclone Infiltrator #29 added 2026-12-27 (ORIGINAL untested Shadow: "
    "Whirling Blades + Viper Strike + Shroud, max 3 actives, no Blade Vortex/"
    "Eclipse/curse/Herald; four scores map9 boss8 relax9 GPU6 derived).")
k["meta"]["researchedAt"] = "2026-12-27"
P.write_text(json.dumps(k, ensure_ascii=False, separators=(",", ":")),
             encoding="utf-8")
print("builds", len(k["builds"]), "sources", len(k["sources"]),
      "last", k["builds"][-1]["id"])
