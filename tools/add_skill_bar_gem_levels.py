#!/usr/bin/env python3
"""Add suggested skill-slot bar + gem level-up priority to every build.

Research basis (2026-12-24):
- WASD default skill keys: LMB/MMB/RMB/Q/E/R/T/F, Ctrl+Q/E/R/T/F second set.
  Assignments here are SUGGESTED, not official/guide keybinds.
- Gems level only with a higher Uncut gem (max 20); level+attribute req
  rise each level; main damage first, curses/marks/movement lower.
- Quality: Gemcutter's Prism +5% each, cap 20%; check tooltip bonus.
Solar Furnace / Radiance overrides are hand-written from guide notes.
Idempotent.
"""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data/knowledge.json"
D = json.loads(P.read_text(encoding="utf-8"))

KEYS = ["RMB", "Q", "E", "R", "T", "F", "MMB", "Ctrl+Q", "Ctrl+E", "Ctrl+R", "Ctrl+T", "Ctrl+F"]
BUFF_RE = re.compile(r"herald|blasphemy|arctic armour|purity|wind dancer|ghost dance|shard scavenger|grim bargain|trinity|presence|sigil|banner|convalescence|mana remnants|radiance$|eternal rage", re.I)
UTIL_RE = re.compile(r"mark|bomb|offering|curse|weakness|despair|intimidate|cry|escape|shroud|fortifying|engage|gladiator", re.I)

def clean(s): return re.sub(r"\s*\(.*\)\s*$", "", str(s)).strip()

def role(gl, b):
    n = gl["skill"].lower()
    if "optional" in n or "variant" in n: return "Optional"
    if clean(gl["skill"]).lower() in b["mainSkill"].lower() or b["mainSkill"].lower() in clean(gl["skill"]).lower(): return "Main skill"
    if BUFF_RE.search(n): return "Buff / Spirit — toggle ON"
    if UTIL_RE.search(n): return "Utility"
    return "Damage"

SOLAR_SLOTS = [
 ("LMB", "Move (Entangle 1–15)", "Walk packs — Radiance does the work. Early: Entangle here.", "1–15 Entangle, then move"),
 ("RMB", "Incinerate (real gem 31+)", "Boss channel. 16–30 use Candlemaker's Incinerate here instead.", "Boss"),
 ("Q", "Frost Bomb", "Boss Exposure first, refresh when it expires.", "Boss / rare"),
 ("E", "Elemental Weakness (self-cast copy)", "Cast 2–3x before boss = Incinerate fuel + curse.", "Boss setup"),
 ("R", "Living Bomb", "Seed on boss before channel; infusion remnant.", "Boss layer"),
 ("T", "Contagion", "Dense packs only. Retire after 16 unless Blackflame later.", "Optional pack"),
 ("F", "Flameblast (fallback)", "Only if Incinerate feels bad / crashes. Not core.", "Fallback"),
 ("Ctrl+Q", "Radiance", "Toggle ON once. Never spam.", "Buff ON"),
 ("Ctrl+E", "Mana Remnants", "Toggle ON (30 Spirit).", "Buff ON"),
 ("Ctrl+R", "Blasphemy + Elemental Weakness (aura option)", "Toggle ON at 90+ Spirit (60). EW socketed inside.", "Buff ON"),
 ("Auto", "Blazing Glare", "Granted by Solerai's belt — triggers when hit, no slot needed.", "Auto"),
]
SOLAR_LEVELS = [
 ("Radiance", "1 — highest (gear)", "Level via helmet cap, not Uncut", "Cap 18–19, then 20 endgame", "25 Dex helmet; +Fire Skill levels only", "Granted — no Prism; Fireflower +4 is the jump", "Every Radiance level = big clear damage. +Spell levels do NOT scale it."),
 ("Incinerate (real gem 31+)", "1 — highest (cut gem)", "Level up first", "20", "57 Int at 31, rises each level — check tooltip", "High — 20% after supports", "Boss damage scales with gem level. Do not level past your Int."),
 ("Entangle", "1 early, then stop", "Level up first 1–15, retire 16", "As high as req allows pre-16", "Int rises each level", "No — save Prisms", "Campaign clear until Radiant Grief."),
 ("Frost Bomb", "2", "Level up second", "20 late", "Int rises; keep Exposure relevant vs enemy level", "Medium — check tooltip", "Boss Exposure all game; upgrade when enemy level outgrows it."),
 ("Living Bomb", "3", "Level up after Incinerate", "20", "14 Int start, rises", "High — 1.0.1 quality = 30% more Ignite Magnitude", "Boss seed/infusion layer."),
 ("Blasphemy + Elemental Weakness (aura option)", "4", "Level up after damage gems", "20 late", "Int rises; 60 Spirit reserved", "Medium — check tooltip", "Aura curse effect; never before Incinerate levels."),
 ("Elemental Weakness (self-cast copy)", "Keep low–mid", "Do NOT over-level", "Enough for 41 Int / mana fuel", "41 Int at char 22 (gem lvl 7 cut)", "Low", "Job is spending mana for fuel; high level = Int/mana strain."),
 ("Mana Remnants", "Low", "Level up late", "20 endgame only", "Int; 30 Spirit", "Low — check tooltip", "Mana sustain, not damage."),
 ("Candlemaker's Incinerate (16-30)", "Granted", "No Uncut — scales with gloves", "Glove roll", "17 Int gloves", "No Prism on granted skill", "Upgrade its supports (Burgeon/Ignite/Searing tiers) instead."),
 ("Blazing Glare", "Granted", "No Uncut — belt roll", "Belt Blazing Glare level", "Req 45 belt", "No Prism on granted skill", "Blind uptime; supports matter more."),
 ("Contagion", "Do not level", "Keep low, retire 16", "Level-2 gem", "Int — keep low", "No", "Early pack spread only."),
 ("Volcano", "Do not level", "Never spend Uncut on it", "Starting skill", "—", "No", "Temporary boss channel 1–15."),
]
RAD_SLOTS = [
 ("LMB", "Move (Entangle 1–15)", "Walk packs — Radiance does the work.", "1–15 Entangle, then move"),
 ("RMB", "Flameblast", "Boss skill from 53; Candlemaker's Incinerate before.", "Boss"),
 ("Q", "Frost Bomb", "Boss Exposure first.", "Boss / rare"),
 ("E", "Solar Orb", "Granted by Searing Touch; boss layer with Flameblast.", "Boss"),
 ("R", "Living Bomb", "Seed on boss if taken.", "Boss layer"),
 ("T", "Contagion", "Dense packs only.", "Optional pack"),
 ("Ctrl+Q", "Radiance", "Toggle ON once.", "Buff ON"),
 ("Ctrl+E", "Mana Remnants", "Toggle ON (30 Spirit).", "Buff ON"),
 ("Ctrl+R", "Blasphemy + Elemental Weakness (aura option)", "Toggle ON at 90+ Spirit.", "Buff ON"),
 ("Auto", "Blazing Glare", "Solerai's belt, triggers when hit.", "Auto"),
]

def generic(b):
    links = b["detail"].get("gemLinks") or []
    main = None
    for gl in links:
        if role(gl, b) == "Main skill": main = gl; break
    main = main or (links[0] if links else {"skill": b["mainSkill"]})
    ordered = [main] + [g for g in links if g is not main and role(g,b) in ("Damage","Utility")] \
              + [g for g in links if g is not main and role(g,b) not in ("Damage","Utility")]
    slots = [("LMB", "Move", "Movement / interact. Put main here only in WASD mode if you prefer.", "Always")]
    for i, gl in enumerate(ordered[:11]):
        r = role(gl, b)
        use = {"Main skill":"Main damage — press/hold most","Damage":"Secondary damage","Utility":"Setup / cooldown — press before main",
               "Buff / Spirit — toggle ON":"Toggle ON once, do not spam","Optional":"Optional — only if you took it"}[r]
        slots.append((KEYS[i], gl["skill"], use, r))
    levels = []
    for gl in links:
        notes = (gl.get("notes") or "") + " " + (gl.get("note") or "")
        r = role(gl, b)
        if re.search(r"do not (spend|level)|never level|do NOT spend", notes, re.I):
            act, pri = "Do not level", "Never"
        elif re.search(r"keep low|keep it low|low level", notes, re.I):
            act, pri = "Keep low", "Low"
        elif re.search(r"level this first|level first|level up first", notes, re.I) or gl is main:
            act, pri = "Level up first", "1 — highest"
        elif r == "Damage":
            act, pri = "Level up after main", "2"
        elif r == "Utility":
            act, pri = "Level up late / keep usable", "3"
        elif r.startswith("Buff"):
            act, pri = "Level up late", "Low"
        else:
            act, pri = "Level up only if used", "Optional"
        granted = bool(re.search(r"granted by|grants skill", notes, re.I))
        if granted:
            act, pri = "Granted — no Uncut, scales with item", "Gear"
        levels.append({
            "skill": gl["skill"], "priority": pri, "action": act,
            "target": "Item roll / cap" if granted else ("Keep low" if act in ("Keep low","Do not level") else "20 (as req allows)"),
            "requirement": "Check tooltip — level + Str/Dex/Int req rises each gem level; do not level past your attributes",
            "quality": "No Prism on granted skill" if granted else ("High — main skill to 20%" if gl is main else "After main — check tooltip bonus first"),
            "why": (notes.strip()[:180] or r),
        })
    return slots, levels

for b in D["builds"]:
    d = b["detail"]
    if b["id"] == "solar-furnace-shaman":
        slots, levels = SOLAR_SLOTS, [
            {"skill":s,"priority":p,"action":a,"target":t,"requirement":req,"quality":q,"why":w}
            for s,p,a,t,req,q,w in SOLAR_LEVELS]
    elif b["id"] == "radiance-shaman":
        slots, levels = RAD_SLOTS, generic(b)[1]
        # Radiance/Incinerate-style overrides by name
        for lv in levels:
            if lv["skill"] == "Radiance":
                lv.update(priority="1 — highest (gear)", action="Level via helmet cap, not Uncut",
                          target="Cap 18–19, then 20 endgame", requirement="25 Dex helmet; +Fire Skill levels only",
                          quality="Granted — no Prism", why="Every Radiance level = big clear damage.")
            if "Flameblast" in lv["skill"]:
                lv.update(priority="1 — highest (cut gem)", action="Level up first", quality="High — 20% after supports")
    else:
        slots, levels = generic(b)
    d["skillBar"] = {
        "basis": "suggested",
        "note": "SUGGESTED keybinds (WASD defaults LMB/MMB/RMB/Q/E/R/T/F + Ctrl second set) — not official, rebind freely. Click-to-move: LMB stays Move, shift skills one key right.",
        "slots": [{"key":k,"skill":s,"use":u,"stage":st} for k,s,u,st in slots],
        "rotation": d.get("rotation") or [],
    }
    d["gemLevelGuide"] = levels
    d["gemLevelNote"] = ("Gems do not gain XP: level with a higher Uncut gem, max 20. "
        "Level + attribute requirement rises each level — never level past your Str/Dex/Int or the gem turns off. "
        "Quality: Gemcutter's Prism +5% each to 20%, main skill first, check tooltip bonus. "
        "Supports do not level — cut higher tiers (area 16/33/45/55).")

# sources
urls = {s["url"] for s in D.get("sources", [])}
for title, url in [
 ("PoE2 default keybinds WASD skill slots", "https://allthings.how/path-of-exile-2-pc-controls/"),
 ("PoE2 skill gems guide: uncut levels, quality, attributes", "https://www.gamesteed.org/guide/skill-gems-guide"),
]:
    if url not in urls:
        D["sources"].append({"title": title, "url": url, "kind": "guide", "checkedAt": "2026-12-24"})

P.write_text(json.dumps(D, indent=1, ensure_ascii=False), encoding="utf-8")
print("builds updated", len(D["builds"]))
