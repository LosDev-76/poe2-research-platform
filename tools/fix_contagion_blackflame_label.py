#!/usr/bin/env python3
"""Label Contagion OPTIONAL Blackflame-chaos-variant only on Solar Furnace + Radiance Shaman.

Elemental Cracklecreep version does not need Contagion: Contagion spreads chaos DoT,
so it only spreads Radiance ignite when Blackflame ring turns ignite into chaos damage.
Early leveling (1-15, retire 16) and POSA Cast on Block snapshot mentions stay, labelled.
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data/knowledge.json"
d = json.loads(P.read_text())
LABEL = "Contagion (OPTIONAL — Blackflame chaos variant only)"
NOTE = ("OPTIONAL Blackflame chaos variant only — NOT needed in elemental Cracklecreep version. "
        "Contagion spreads chaos DoT; it only spreads Radiance ignite if Blackflame ring turns ignite into chaos damage. "
        "Elemental version: Cracklecreep/Searing Touch spread is enough, skip Contagion after level 16. "
        "Early use only: level-2 gem (Red Vale), cast on lowest-life pack mob then Entangle, keep low, retired 16.")
REPL = [
 ("Packs: Radiance ON, walk. Contagion only dense packs.",
  "Packs: Radiance ON, walk (elemental Cracklecreep spread). No Contagion — OPTIONAL Blackflame chaos variant only."),
 ("Cast on Block (Svalinn): Contagion inside trigger + Magnified Area II + Boundless Energy II + Energy Retention. Contagion is skill in trigger, not support.",
  "OPTIONAL Blackflame chaos variant only — Cast on Block (Svalinn, POSA snapshot/derived): Contagion inside trigger + Magnified Area II + Boundless Energy II + Energy Retention. Only spreads ignite with Blackflame ring; elemental Cracklecreep version skip. Contagion is skill in trigger, not support."),
 ("Boss Flameblast (POSA) or Incinerate (Solar) full tier5. Cast on Block Contagion auto spread.",
  "Boss Flameblast (POSA) or Incinerate (Solar) full tier5. Cast on Block Contagion auto-spread ONLY in OPTIONAL Blackflame chaos variant (POSA snapshot); elemental Cracklecreep version skip."),
 ("Cast on Block + Contagion auto-spread (POSA). Only in wand setup, check Str64",
  "Cast on Block + Contagion auto-spread ONLY with Blackflame chaos variant (POSA snapshot/derived); elemental Cracklecreep skip Contagion. Only in wand setup, check Str64"),
 ("Svalinn req60/64Str (Cast on Block Contagion, block)",
  "Svalinn req60/64Str (block; Cast on Block Contagion only in OPTIONAL Blackflame chaos variant)"),
 ("Ashcaller+Svalinn Cast on Block Contagion,",
  "Ashcaller+Svalinn Cast on Block Contagion (POSA snapshot — OPTIONAL Blackflame chaos variant only, not elemental Cracklecreep core),"),
 ("then Ashcaller wand + Svalinn shield req60/64Str Cast on Block Contagion (POSA)",
  "then Ashcaller wand + Svalinn shield req60/64Str (Cast on Block Contagion only in OPTIONAL Blackflame chaos variant, POSA snapshot)"),
 ("Svalinn: lucky block, Cast on Block Contagion, low damage-from-blocked-hits roll",
  "Svalinn: lucky block, low damage-from-blocked-hits roll; Cast on Block Contagion only in OPTIONAL Blackflame chaos variant"),
 ("Svalinn is POSA endgame auto-Contagion.",
  "Svalinn is POSA endgame shield; auto-Contagion only in OPTIONAL Blackflame chaos variant, elemental Cracklecreep version does not need Contagion."),
 ("No Cast on Block Contagion (POSA Svalinn plan)",
  "No Cast on Block (Contagion only matters in OPTIONAL Blackflame chaos variant / POSA Svalinn plan)"),
]
def repl(o):
    if isinstance(o, dict): return {k: repl(v) for k, v in o.items()}
    if isinstance(o, list): return [repl(v) for v in o]
    if isinstance(o, str):
        for a, b in REPL: o = o.replace(a, b)
    return o
for b in d["builds"]:
    if b["id"] not in ("solar-furnace-shaman", "radiance-shaman"): continue
    b["skills"] = [s for s in b.get("skills", []) if s != "Contagion"]
    nb = repl(b); b.clear(); b.update(nb)
    for g in b["detail"].get("gemLinks", []):
        if g.get("skill") == "Contagion":
            g["skill"] = LABEL; g["notes"] = NOTE
            g["note"] = "1.0.1: Contagion spreads Poison/chaos DoT — ignite spread needs Blackflame chaos conversion; elemental version uses Cracklecreep/Searing Touch/Wildfire."
    for s in b["detail"].get("skillBar", {}).get("slots", []):
        if s.get("skill") == "Contagion":
            s["skill"] = LABEL
            s["use"] = "Early 1-15 only, retire 16. Elemental Cracklecreep version: leave empty/skip. Only re-add with Blackflame ring."
            s["stage"] = "OPTIONAL Blackflame only"
P.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print("done")

# --- Full Solar Furnace recheck additions (idempotent) ---
d = json.loads(P.read_text())
for b in d["builds"]:
    if b["id"] not in ("solar-furnace-shaman", "radiance-shaman"): continue
    if "Withering Presence" not in b["skills"]:
        b["skills"].append("Withering Presence")
    gl = b["detail"].setdefault("gemLinks", [])
    if not any(g.get("skill","").startswith("Withering Presence") for g in gl):
        gl.append({"skill":"Withering Presence","supports":["Prolonged Duration II","Chaos Mastery"],
          "notes":"30 Spirit aura. Withered = 5% increased Damage over Time taken per stack, up to 10 stacks — boosts Radiance ignite in elemental version too (no Blackflame needed). Spirit total: Blasphemy 60 + Mana Remnants 30 + Withering Presence 30 = 120; Sacred Flow +40 Spirit per empty charm slot covers it (keep Ruby Charm only, other slots empty — also Magnum Opus charm effect). Supports Prolonged Duration II + Chaos Mastery; 4 sockets add Cannibalism I + Clarity II (MoM mana regen). Magnified Area cannot support it.",
          "iconUrl":"https://www.poe2wiki.net/images/5/5b/Contagion_inventory_icon.png","iconSource":"representative chaos aura icon — verify exact Withering Presence icon"})
    for g in gl:
        if g.get("skill")=="Blazing Glare" and "Elemental Focus" not in (g.get("notes") or ""):
            g["notes"]=(g.get("notes") or "")+" Elemental Focus here stops Blazing Glare low ignite replacing Radiance ignite (Mobalytics)."
    for r in b["detail"].get("gearBySlot",[]):
        if r.get("slot")=="Rings x2":
            r["endgameOption"]="Elemental (Jack): keep Cracklecreep + rare Prismatic Light Radius 15% ring. Blackflame ring = OPTIONAL chaos variant only (then Contagion spreads ignite, replaces Cracklecreep)."
        if r.get("slot")=="Gloves" and "Blight Clutches" not in r.get("endgameOption",""):
            r["endgameOption"]+=" Example owned: Blight Clutches Commander Gauntlets req70, ignite magnitude 35%, lightning res 24% — equip at 70, keep Candlemaker stash for boss test."
        if r.get("slot")=="Belt":
            r["priorities"]=r["priorities"].replace("MUST 2-3 charm slots","MUST 2 charm slots (1.0 belt max 2; +Ancient Vows +Idol of Maxarius = 4 total)")
P.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print("recheck additions done")
d = json.loads(P.read_text())
for b in d["builds"]:
    if b["id"] not in ("solar-furnace-shaman", "radiance-shaman"): continue
    lv = b["detail"].setdefault("gemLevelGuide", [])
    if not any(x.get("skill")=="Withering Presence" for x in lv):
        lv.append({"skill":"Withering Presence","priority":"After Sacred Flow","action":"Level with character","target":"Level 16 at char 66, 17 at 72","requirement":"30 Spirit, Int","quality":"Optional","why":"Withered stacks boost Radiance DoT taken; Prolonged Duration II + Chaos Mastery."})
P.write_text(json.dumps(d, indent=1, ensure_ascii=False))
