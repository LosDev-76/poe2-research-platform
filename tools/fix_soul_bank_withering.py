#!/usr/bin/env python3
"""Soul Bank Lich: add Withering Presence gem link/skill bar + Spirit plan.

Jack found Withering Presence missing from Gem Links/skills/skill bar
(2026-12-25). Verified: poe2db recommended supports Prolonged Duration I,
Clarity I, Mysticism I, Prolonged Duration II, Chaos Mastery; Clarity I
adds +10 Spirit reservation. poe.ninja Dec 23 ED Lich: Withering 96%,
Blasphemy 99%, Convalescence 82%. Idempotent. Run after
improve_soul_bank_best.py, then: python3 research_engine.py export
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"
ICON = "https://www.poe2wiki.net/images/f/f3/Withering_Presence_inventory_icon.png"
SPIRIT = ("Spirit plan: Act 1-2 Withering Presence ON (30). Act 3 Blasphemy "
          "Temporal Chains ON (60); if total Spirit <90, Withering OFF "
          "temporary only. At 90+ Spirit both auras ON (100 with Clarity I "
          "socketed, +10 reservation). Endgame optional Convalescence +30 "
          "= 120 base / 130 with Clarity (Spirit on amulet/body).")
LINK = {
    "skill": "Withering Presence",
    "supports": ["Prolonged Duration I", "Clarity I", "Mysticism I",
                 "Prolonged Duration II", "Chaos Mastery"],
    "notes": ("AURA toggle ON once, never press in combat. Act 1 King in the "
              "Mists, 30 Spirit: Withers nearby enemies (more chaos DoT "
              "taken). Act 3: Blasphemy (60) joins; total Spirit <90 = "
              "Withering OFF temporary, 90+ = both ON (100 with Clarity I, "
              "+10 reservation). Endgame Convalescence optional +30. "
              "Supports poe2db-verified; Magnified Area CANNOT support it."),
    "iconUrl": ICON,
    "iconSource": "PoE2 Wiki file: Withering Presence inventory icon.png",
}


def main():
    k = json.loads(P.read_text(encoding="utf-8"))
    k.setdefault("gemIcons", {})["Mysticism I"] = {
        "iconUrl": "https://www.poe2wiki.net/images/f/f1/Mysticism_I_inventory_icon.png",
        "iconSource": "PoE2 Wiki file: Mysticism I inventory icon.png"}
    b = next(x for x in k["builds"] if x["id"] == "soul-bank-lich")
    d = b["detail"]

    if "Withering Presence" not in b["skills"]:
        b["skills"].insert(b["skills"].index("Blasphemy") + 1,
                           "Withering Presence")
    if "Withering Presence:" not in b["supports"]:
        b["supports"] = b["supports"].replace(
            "Blasphemy: Temporal Chains, Slow Potency.",
            "Blasphemy: Temporal Chains, Slow Potency. Withering Presence: "
            "Prolonged Duration I, Clarity I (later Mysticism I, Chaos Mastery).")

    links = [g for g in d["gemLinks"] if g["skill"] != "Withering Presence"]
    for g in links:
        if g["skill"] == "Blasphemy":
            g["notes"] = ("Toggle ON once Act 3 (60 Spirit, Ignagduk). Temporal "
                          "Chains aura slows nearby enemies and extends DoTs. "
                          "Whispers of Doom lets Despair run too. Withering "
                          "Presence returns when total Spirit reaches 90+ "
                          "(100 with Clarity I).")
    idx = [g["skill"] for g in links].index("Soul Extraction")
    links.insert(idx, dict(LINK))
    d["gemLinks"] = links

    bar = d["skillBar"]
    bar["slots"] = [s for s in bar["slots"]
                    if s["skill"] != "Withering Presence"]
    for s in bar["slots"]:
        if s["skill"] == "Dark Effigy":
            s["use"] = "Boss-only totem x1 (GPU/mana rule; x2 optional test)."
        if s["skill"] == "Blasphemy":
            s["use"] = "Temporal Chains aura 60 Spirit — toggle ON once Act 3."
    f = [s["skill"] for s in bar["slots"]].index("Blasphemy")
    bar["slots"].insert(f + 1, {
        "key": "Ctrl+F", "skill": "Withering Presence",
        "use": "Wither aura 30 Spirit — ON Act 1-2, both auras at 90+ Spirit.",
        "stage": "Buff ON"})
    bar["rotation"] = [
        "Auras ON before fighting: Withering Presence (Act 1-2; returns at "
        "90+ Spirit) + Blasphemy Temporal Chains (Act 3). Never press in combat.",
        "Packs: Contagion (Q) -> Essence Drain (RMB) -> walk.",
        "Rare: + Soulrend (E) once if alive.",
        "Boss: Despair (T) early -> Contagion -> ED -> Dark Effigy x1 (R) "
        "-> wait 2-3s -> Soulrend (E) -> refresh ED."]

    d["leveling"] = [
        s.replace("Blasphemy + Temporal Chains starts Act 3 at 60 Spirit "
                  "(Withering Presence off).",
                  "Blasphemy + Temporal Chains starts Act 3 at 60 Spirit; "
                  "Withering Presence off only while total Spirit <90, "
                  "both ON at 90+ (100 with Clarity I).")
        for s in d["leveling"]]
    if not any(s.startswith("Spirit plan:") for s in d["passivePriorities"]):
        d["passivePriorities"].append(SPIRIT)
    d["passivePriorities"] = [
        SPIRIT if s.startswith("Spirit plan:") else s
        for s in d["passivePriorities"]]

    # gameplay: boss step + early bands
    boss = d["gameplaySteps"]["play"][2]
    boss["steps"][-1] = ("Auras stay on automatically: Blasphemy + Temporal "
                         "Chains, plus Withering Presence when Spirit 90+. "
                         "Never press them.")
    for e in d["gameplaySteps"]["early"]:
        e["press"] = [
            s.replace("After Ignagduk (+30 Spirit, 60 total): Withering "
                      "Presence OFF, Blasphemy + Temporal Chains ON. "
                      "Whispers of Doom lets Despair run at the same time.",
                      "After Ignagduk (+30 Spirit, 60 total): Blasphemy + "
                      "Temporal Chains ON. Withering Presence OFF only "
                      "temporary while total Spirit <90; both auras ON at "
                      "90+ Spirit (100 with Clarity I). Whispers of Doom "
                      "lets Despair run at the same time.")
            for s in e["press"]]
        if e["band"] == "Levels 31-33" and "Withering Presence" not in e["skills"]:
            e["skills"].append("Withering Presence")
        if e["band"] == "Maps":
            if "Withering Presence" not in e["skills"]:
                e["skills"] += ["Withering Presence", "Blasphemy"]
            chk = ("Spirit: Blasphemy 60 + Withering Presence 30 = 90 "
                   "(100 with Clarity I); optional Convalescence +30 "
                   "endgame = 120/130, Spirit on amulet/body.")
            if chk not in e["check"]:
                e["check"].append(chk)

    # step guide gems
    for st in d["stepByStepGuide"]:
        st["gems"] = [
            s.replace("Level 22 Temporal Chains; ~26 Blasphemy + Temporal "
                      "Chains if 60 Spirit (Slow Potency).",
                      "Act 1 Withering Presence ON (30 Spirit, Prolonged "
                      "Duration I + Clarity I). Level 22 Temporal Chains; "
                      "Act 3 Blasphemy + Temporal Chains (60 Spirit, Slow "
                      "Potency); Withering back ON at 90+ total Spirit.")
            for s in st["gems"]]
        if st["stage"].startswith("Stage 5"):
            g = ("Auras: Blasphemy 60 + Withering Presence 30 = 90 Spirit "
                 "(100 with Clarity I); Convalescence optional +30.")
            if g not in st["gems"]:
                st["gems"].append(g)

    # pick order: insert Withering Act 1, fix Blasphemy timing, renumber
    picks = [p for p in d["gemPickOrder"] if p["pick"] != "Withering Presence"]
    for p in picks:
        if p["pick"] == "Blasphemy":
            p["when"] = "Act 3 · Ignagduk · 60 Spirit"
            p["why"] = ("Temporal Chains aura, toggle ON once. Withering "
                        "Presence returns at 90+ total Spirit.")
        if p["pick"] == "Overabundance II":
            p["why"] = "Optional second Dark Effigy totem (mana/GPU test first)."
    picks.insert(5, {"order": 0, "when": "Act 1 · King in the Mists",
                     "gemType": "spirit", "pick": "Withering Presence",
                     "why": "Wither aura 30 Spirit, ON Act 1-2; both auras at 90+ Spirit.",
                     "forSkill": "Withering Presence"})
    picks.insert(6, {"order": 0, "when": "Support", "gemType": "support",
                     "pick": "Prolonged Duration I",
                     "why": "Withering Presence support 1 (poe2db). Clarity I next (+10 Spirit).",
                     "forSkill": "Withering Presence"})
    for i, p in enumerate(picks, 1):
        p["order"] = i
    d["gemPickOrder"] = picks

    levels = [r for r in d["gemLevelGuide"]
              if r["skill"] != "Withering Presence"]
    idx = [r["skill"] for r in levels].index("Soul Extraction")
    levels.insert(idx, {
        "skill": "Withering Presence", "priority": "3",
        "action": "Level after ED/Contagion", "target": "20 late",
        "requirement": "30 Spirit (+10 Clarity I); both auras at 90+ Spirit",
        "quality": "Low",
        "why": "Wither aura: enemies take more chaos DoT. Toggle ON, never press."})
    d["gemLevelGuide"] = levels

    P.write_text(json.dumps(k, ensure_ascii=False, indent=1) + "\n",
                 encoding="utf-8")
    print("withering presence fixed:", [g["skill"] for g in d["gemLinks"]])


if __name__ == "__main__":
    main()
