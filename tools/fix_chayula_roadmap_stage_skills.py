#!/usr/bin/env python3
"""Fix sibling Acolyte roadmap stage skills (audit 2027-01-02). NO PUSH. Idempotent.
chayula-shield-executioner: Sword Slash level 1-40, Eviscerate from 41
(verified Mobalytics Chayula Eviscerate guide updated 2026-12-20; page data agrees).
chayula-chaos: Poisonburst Arrow unlocks character level 1 requires Bow
(Mobalytics database checked 2027-01-02); Act 1 main skill is Poisonburst
Arrow itself after buying a bow at Renly. Falling Thunder starting-skill and
Lightning Arrow Monk levelling claims were unverified, removed.
Then run: python3 research_engine.py export
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"
k = json.loads(P.read_text())
builds = {b["id"]: b for b in k["builds"]}

shield = builds["chayula-shield-executioner"]
shield["detail"]["roadmapStageSkills"] = (
    ["Sword Slash"] * 3 + ["Eviscerate"] * 5)

chaos = builds["chayula-chaos"]
chaos["detail"]["roadmapStageSkills"] = ["Poisonburst Arrow"] * 8
lev = chaos["detail"].get("leveling", [])
for i, line in enumerate(lev):
    if line.startswith("Act 1: Monk starts without a bow"):
        lev[i] = ("Act 1: Poisonburst Arrow unlocks at character level 1 and "
                  "requires a Bow; Monk starts with a quarterstaff, so buy a "
                  "bow from Renly at Clearfell first, then Poisonburst Arrow "
                  "is the Act 1 main skill. Act 1 is reported slow on this "
                  "route. Audit 2027-01-02: Falling Thunder starting skill "
                  "and Lightning Arrow Monk levelling were unverified and "
                  "removed.")
chaos["detail"]["leveling"] = lev

P.write_text(json.dumps(k, ensure_ascii=False, indent=1))
print("shield", shield["detail"]["roadmapStageSkills"])
print("chaos", chaos["detail"]["roadmapStageSkills"])
