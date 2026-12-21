#!/usr/bin/env python3
"""Add staged gear-progression table (31 -> endgame) to Oil Grenade Gemling.
Icons resolved + HEAD-verified via PoE2 Wiki MediaWiki API; missing -> SVG fallback in UI.
Idempotent: replaces detail.gearProgression.
"""
import json, time, urllib.parse, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
KJ = ROOT / "data" / "knowledge.json"
UA = {"User-Agent": "PoE2ResearchPlatform/1.0 (personal research; respects robots)"}
API = "https://www.poe2wiki.net/api.php"

def api(params):
    url = API + "?format=json&" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.load(r)

def resolve(names):
    files = {}
    cands = []
    for n in names:
        for suf in ("inventory icon.png", "skill icon.png"):
            cands.append(f"{n} {suf}")
    for i in range(0, len(cands), 50):
        d = api({"action": "query", "prop": "imageinfo", "iiprop": "url|mime",
                 "titles": "|".join("File:" + f for f in cands[i:i+50])})
        for p in d["query"]["pages"].values():
            ii = p.get("imageinfo", [{}])[0]
            if ii.get("url") and str(ii.get("mime", "")).startswith("image/"):
                files[p["title"].removeprefix("File:")] = ii["url"]
        time.sleep(0.3)
    out = {}
    for n in names:
        for suf in ("inventory icon.png", "skill icon.png"):
            f = f"{n} {suf}"
            if f in files:
                # HEAD verify
                try:
                    req = urllib.request.Request(files[f], headers=UA, method="HEAD")
                    with urllib.request.urlopen(req, timeout=20) as r:
                        if r.status == 200 and r.headers.get_content_type().startswith("image/"):
                            out[n] = {"iconUrl": files[f], "iconSource": f"PoE2 Wiki file: {f}"}
                except Exception:
                    pass
                break
    return out

# (slot, name, iconName, req, minStats)
STAGES = [
 ("Stage 1 · Wear now", "Level 31 · wear until ~45", "Wear-until ~45 (derived): buy req ≤31 with raised life/resistance floors so pieces last 10–15 levels. Oil Grenade unlocks; no uniques required.", [
  ("Rings ×2", "Rare Ruby Ring / Sapphire Ring / Topaz Ring", "Ruby Ring", "8 / 12 / 16", "Pick the base matching your missing resistance (Ruby=fire, Sapphire=cold, Topaz=lightning); life 70+, resistances 45%+ total each (wear to ~45), flat fire/physical"),
  ("Helmet", "Rare Cowled Helm", "Cowled Helm", "26", "Life 70+, resistances 35%+ total (wear to ~45)"),
  ("Amulet", "Rare Stellar Amulet", "Stellar Amulet", "25", "+5–7 all Attributes implicit, life 60+, resistances 30%+; +1 Projectile Skills if cheap"),
  ("Belt", "Rare Ornate Belt / Plate Belt", "Ornate Belt", "31 / 24", "Item level 30+, implicit 2 charm slots, life 90+, resistances 35%+ (wear to ~50)"),
 ]),
 ("Stage 2 · Equip at 33", "Level 33 · wear until ~50", "Wear-until ~50 (derived, Belly to endgame). Damage + sustain jump. Belly has no resistances — other slots must cover caps.", [
  ("Crossbow (both sets)", "Rare Bombard Crossbow", "Bombard Crossbow", "33", "80%+ increased Physical Damage, flat physical/fire, DPS 110+ (wear to ~50); no cold/lightning (doesn't feed Ignite)"),
  ("Body armour", "Belly of the Beast", "Belly of the Beast", "33", "Life roll 130+ (range 100–150), non-corrupted so flask overflow stays; instant life flasks"),
  ("Gloves", "Rare Doubled Gauntlets", "Doubled Gauntlets", "33", "Flat fire/physical damage, life 60+, resistances 25%+ (wear to ~50)"),
  ("Boots", "Rare Stacked Sabatons", "Stacked Sabatons", "33", "Movement speed 25%+, life 60+, resistances 35%+ (wear to ~50)"),
  ("Rings upgrade (buy later, wear at 35)", "Rare Prismatic Ring ×2", "Prismatic Ring", "35", "Buy later — cannot wear at 31. Implicit +7–10% all elemental resistances, life 70+, flat fire/physical, resistances 55%+ total each"),
 ]),
 ("Stage 3 · Tornado + supports", "Levels 41–45 · wear until ~60", "Wear-until ~60 (derived). Tornado needs Intelligence (41 Str / 41 Int at 41) — attributes from nodes + amulet/rings.", [
  ("Skill", "Tornado", "Tornado", "41", "Cast on burning ground: pulls enemies in, reaches flying enemies"),
  ("Support switch", "Searing Flame III on Incendiary Shot", "Searing Flame", "45", "40% less hit damage, 150% more Ignite Magnitude — ignite strength switch"),
  ("Amulet upgrade", "Rare amulet +1 Projectile Skills", "Stellar Amulet", "≤45", "+1 Projectile Skills, life, resistances, Intelligence if short"),
  ("All slots", "Rare life/resistance upgrades", "Cowled Helm", "≤45", "Keep elemental resistances capped as campaign penalty grows; life every slot"),
 ]),
 ("Stage 4 · Maps", "Levels 58–65 · wear into maps/endgame", "Wear into maps/endgame (derived). Eternal Rage takes all 100 campaign Spirit. Cap resistances 75% before maps.", [
  ("Spirit skill", "Eternal Rage", "Eternal Rage", "58", "100 Spirit; Ichlotl's Inferno scales fire damage per Rage"),
  ("Crossbow (set 1)", "Rare crossbow, physical/fire only", "Bombard Crossbow", "58–65", "300–400 DPS physical/fire for maps, +Projectile Skills levels"),
  ("Crossbow (set 2, optional)", "Redemption", "Redemption", "65", "Grenade set only (cannot fire ammunition); optional comfort, ~48% of ladder"),
  ("Defences", "Life/resistance rares, capped", "Belly of the Beast", "58–65", "Resistances 75% capped, life every slot, Belly instant-flask sustain"),
 ]),
 ("Stage 5 · Endgame", "T15+", "No unique required to start; these are scaling targets, buy only when resistances stay capped.", [
  ("Crossbow (set 1)", "Rare Infernal Crossbow", "Bombard Crossbow", "Endgame", "Physical/fire damage + Projectile Skills levels; Perfect Iron Rune + Soul Core of Puhuarte (Ignite Magnitude)"),
  ("Crossbow alt", "Rare Siege Crossbow", "Bombard Crossbow", "Endgame", "Fires an extra grenade — helps Oil Grenade spread"),
  ("Amulet (expensive, later)", "Defiance of Destiny", "Defiance of Destiny", "Endgame", "Recovers ~30% missing life before a hit; most expensive piece, add later"),
  ("Body armour", "Belly of the Beast (centrepiece)", "Belly of the Beast", "33+", "Instant flask recovery that overflows maximum life; check corrupted copies kept overflow"),
  ("Defences", "Capped resistances, ~2,000 life", "Stacked Sabatons", "T15", "75% elemental cap (135% total needed in maps before campaign rewards), chaos resistance after"),
 ]),
]
RES_MAX = {
 "title": "If resistances max (75/75/75) — best gear",
 "note": "Elemental resistances capped? Stop buying resistance mods — every suffix now buys damage, life, or chaos resistance. Floors are derived so each buy wears 10–20 levels; keep caps after every swap (check character sheet, campaign penalty grows).",
 "rows": [
  ("1 · Crossbow (both sets)", "Rare Bombard → Cannonade → Infernal Crossbow", "Bombard Crossbow", "33 → 59 → endgame", "Priority #1: physical/fire DPS highest you can afford (110+ at 33, 300–400 maps), +1–2 Projectile Skills; no cold/lightning, no crit"),
  ("2 · Amulet", "Rare Stellar Amulet +Projectile Skills", "Stellar Amulet", "25+", "+1 Projectile Skills now, +2 later; life 60+, attributes/Intelligence; resistance suffix only if a swap uncaps you"),
  ("3 · Gloves", "Rare Doubled Gauntlets", "Doubled Gauntlets", "33", "Flat fire + flat physical damage to attacks, life 60+; attack speed bonus"),
  ("4 · Rings ×2", "Rare Prismatic Ring / Ruby Ring", "Prismatic Ring", "35 / 8", "Flat fire/physical, life 70+; implicit resistance is free cap insurance, don't pay for more resistance suffixes"),
  ("5 · Boots", "Rare Stacked Sabatons", "Stacked Sabatons", "33", "Movement speed 30%, life 60+; chaos resistance suffix next"),
  ("6 · Helmet", "Rare Cowled Helm", "Cowled Helm", "26", "Life 70+, armour/evasion, chaos resistance; skip Thrillsteel (no life)"),
  ("7 · Belt", "Rare Ornate Belt / Plate Belt", "Ornate Belt", "31 / 24", "Life 90+, 2 charm slots (item level 30+), chaos resistance; no-life belt = wasted slot"),
  ("8 · Body armour", "Belly of the Beast", "Belly of the Beast", "33", "Life roll 130+, non-corrupted; instant flask sustain, wear to endgame"),
  ("Later · Amulet", "Defiance of Destiny", "Defiance of Destiny", "Endgame", "Expensive tank amulet (~30% missing life before hit); buy only after crossbow + caps secure"),
 ],
 "priorities": [
  "Spend order: crossbow DPS/projectile levels → amulet +Projectile → flat fire/physical gloves+rings → life everywhere → chaos resistance (0–30% campaign, toward 75% maps).",
  "Wasted mods now: extra elemental resistance (over cap), critical damage bonus (Ignite build, no crit scaling), life leech (Ignite is DoT).",
  "After every buy re-check 75/75/75 — one resistance swap can uncap you as campaign penalty steps up.",
 ],
}
WARNINGS = [
 "Don't buy Thrillsteel as main helmet: Onslaught only, no life/resistances — rare Cowled Helm is safer.",
 "Don't chase Astramentis: expensive, no life/resistances; rare Stellar Amulet covers attributes.",
 "Prismatic Ring is req 35 — buy later, wear at 35 (Stage 2 row); at 31 wear Ruby/Sapphire/Topaz matching your missing resistance.",
 "Sinew Belt maxes at 1 charm slot; for 2 slots buy Ornate/Plate Belt item level 30+.",
 "Life leech not needed: Ignite is damage over time, leech only works on hits. Sustain = Belly instant flask + Virtuous Barrier + life.",
 "Never Elemental Focus on Incendiary Shot (stops Ignite). On Oil Grenade it is a disputed variant: 66% of ladder uses it, effect on burning oil unverified — labelled variant, not default.",
]

def main():
    k = json.loads(KJ.read_text(encoding="utf-8"))
    b = next(x for x in k["builds"] if x["id"] == "oil-grenade-gemling")
    icon_names = sorted({r[2] for _, _, _, rows in STAGES for r in rows} | {r[2] for r in RES_MAX["rows"]})
    icons = resolve(icon_names)
    print("icons resolved", len(icons), "/", len(icon_names), "missing:", [n for n in icon_names if n not in icons])
    stages = []
    for title, levels, note, rows in STAGES:
        stages.append({"stage": title, "levels": levels, "note": note, "rows": [
            {"slot": s, "name": n, "req": req, "minStats": ms,
             **icons.get(icon, {"iconUrl": "", "iconSource": ""})}
            for s, n, icon, req, ms in rows]})
    b["detail"]["gearProgression"] = {
        "basis": "sourced stages + derived minima (labelled)",
        "note": "Researched Dec 2026 (VietRPG / josiahyeet / ConquestCapped / Phandrel guides + item databases). Minimum numbers are derived shopping floors raised so each stage wears 10–20 levels (31→~45, 33→~50, 41–45→~60, 58–65→maps/endgame), not guide-published exact rolls; verify price/resistance total before buying.",
        "stages": stages, "warnings": WARNINGS,
        "resMax": {"title": RES_MAX["title"], "note": RES_MAX["note"],
                   "priorities": RES_MAX["priorities"],
                   "rows": [{"slot": s, "name": n, "req": req, "minStats": ms,
                             **icons.get(icon, {"iconUrl": "", "iconSource": ""})}
                            for s, n, icon, req, ms in RES_MAX["rows"]]}}
    print("resMax rows", len(RES_MAX["rows"]))
    KJ.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
    print("gearProgression stages", len(stages), "rows", sum(len(s["rows"]) for s in stages))

if __name__ == "__main__":
    main()
