#!/usr/bin/env python3
"""Apply GGG 1.0.0b + 1.0.0c (Hotfix 5) guide corrections. Idempotent.
Verified 2026-12-21 vs official notes:
 1.0.0b https://pathofexile2.com/community/post/8442
 1.0.0c https://pathofexile2.com/community/post/12865
 1.0.0c Hotfix 4 https://pathofexile2.com/community/post/15301
 1.0.0c Hotfix 5 https://pathofexile2.com/community/post/15409
Then run: python3 research_engine.py export
"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "knowledge.json"
k = json.loads(P.read_text(encoding="utf-8"))

def add(lst, text):
    if text not in lst: lst.append(text)
def append_text(obj, key, text):
    if text not in obj.get(key, ""):
        obj[key] = (obj.get(key, "").rstrip() + " " + text).strip()

k["meta"]["patch"] = "1.0.0c Hotfix 5 (Dec 17, 2026 PST)"
k["meta"]["researchedAt"] = "2026-12-21"

new_patches = [
 {"version":"1.0.0c Hotfix 5","title":"Army power floor + Civil Contentment fix","date":"2026-12-17",
  "detail":"Endgame enemy army power can never go below 1800. Invading Citadel bosses from Civil Contentment no longer respawn if you die fighting the map boss.",
  "kind":"official-fact","confidence":"high","source":"https://pathofexile2.com/community/post/15409"},
 {"version":"1.0.0c","title":"Conquerors economy, Sanguar renames, 10 maps, Path Seeker fix","date":"2026-12-16",
  "detail":"Endgame troop recruit/upgrade Gold cost halved; Gold cache for map owner after every endgame Conquerors mission; Veteran (+50% Army Power) and Elite (+100%) troops at Recruitment Outposts. Reforging currencies renamed: Crimson Copper→Sanguar Resin, Crimson Leather→Sanguar Thread, Crimson Silver→Sanguar Oil. Pathfinder Path Seeker fixed (existing picks cleared, re-pick). Blazing Vortex/Tornado Shot/Tempest of the Snowy Peaks tornados: Returning Projectiles cannot be copied. Keeper of the Flame attack speed and Volcano channel speed fixed; Shroud temporary limit removed. 10 endgame maps enabled (Cabaret, Cloister, Colony, Domicile, Ghetto, Mausoleum, Mezzanine, Plaza, Septic, Wharf) + Estate/Farmlands/Prison hideouts. Eviscerate dual-wield text only, no mechanics change.",
  "kind":"official-fact","confidence":"high","source":"https://pathofexile2.com/community/post/12865"},
 {"version":"1.0.0b","title":"Festering Wounds 8s, Viper's Bite mana cost, tornado returns","date":"2026-12-15",
  "detail":"Festering Wounds (Impale extracted from Poisoned enemies) lasts 8s, was 4s. Viper's Bite now costs Mana. Returning Projectiles copied from Blazing Vortex/Tornado Shot tornados deal no damage (finalised in 1.0.0c as cannot be copied). Fragmentation Rounds no longer causes extra Freeze explosions.",
  "kind":"official-fact","confidence":"high","source":"https://pathofexile2.com/community/post/8442"},
]
have = {p["version"] for p in k["patches"]}
k["patches"] = [p for p in new_patches if p["version"] not in have] + k["patches"]
for p in k["patches"]:
    if p["version"] == "1.0.0 Hotfixes 1-9":
        p["detail"] = "Crash fixes; Shroud temporary limit (removed in 1.0.0c); Fragmentation Rounds freeze fix; Blazing Vortex/Tornado Shot returning-projectile fix. Superseded by 1.0.0b/1.0.0c entries above."

for name,url,use in [
 ("GGG 1.0.0b patch notes","https://pathofexile2.com/community/post/8442","Festering Wounds, Viper's Bite, tornado returning projectiles"),
 ("GGG 1.0.0c patch notes","https://pathofexile2.com/community/post/12865","Conquerors economy, Sanguar renames, Path Seeker, maps, Keeper/Volcano/Shroud"),
 ("GGG 1.0.0c Hotfix 4","https://pathofexile2.com/community/post/15301","Cyclone chilled ground + visuals, Cradle of Blood limit"),
 ("GGG 1.0.0c Hotfix 5","https://pathofexile2.com/community/post/15409","Enemy army power floor 1800, Civil Contentment")]:
    if not any(s["url"]==url for s in k["sources"]):
        k["sources"].append({"name":name,"type":"official","url":url,"use":use})

# Farming / Conquerors endgame
f = k["guideDetail"]["farming"]
add(f["atlasProgression"], "1.0.0c Conquerors economy: endgame troop recruit/upgrade Gold cost halved; map owner gets a Gold cache after every endgame mission; Veteran (+50% Army Power) and Elite (+100%) troops at Recruitment Outposts. Enemy army power floor is 1800 in endgame (Hotfix 5) — small-army battles never get easier than that.")
add(f["atlasProgression"], "1.0.0c maps enabled: Cabaret, Cloister, Colony, Domicile, Ghetto, Mausoleum, Mezzanine, Plaza, Septic, Wharf (Act 5 boss versions); Estate/Farmlands/Prison hideouts; Act 5/6 monsters now in maps.")
strat = next(s for s in f["strategies"] if s["title"].startswith("League castles"))
add(strat["steps"], "1.0.0c: endgame troop Gold costs halved and the map owner receives a Gold cache after every endgame mission, so upkeep is cheaper than launch-week guides state. Recruit Veteran (+50% Army Power) / Elite (+100%) troops at Recruitment Outposts; plan for the 1800 enemy army power floor.")
if not any(s["url"].endswith("/12865") for s in f["sources"]):
    f["sources"].append({"creator":"Grinding Gear Games","title":"GGG 1.0.0c patch notes","url":"https://pathofexile2.com/community/post/12865"})

# Crafting Sanguar names
c = k["guideDetail"]["crafting"]
rec = next(r for r in c["recipes"] if r["title"].startswith("League Reforging"))
add(rec["steps"], "1.0.0c rename: Conquerors reforging currencies are now Sanguar Resin (was Crimson Copper), Sanguar Thread (was Crimson Leather), Sanguar Oil (was Crimson Silver), with new art — search/trade under the Sanguar names.")
if not any(s["url"].endswith("/12865") for s in c["sources"]):
    c["sources"].append({"creator":"Grinding Gear Games","title":"GGG 1.0.0c patch notes","url":"https://pathofexile2.com/community/post/12865"})

builds = {b["id"]: b for b in k["builds"]}
pf = builds["poisonburst-pathfinder"]["detail"]
append_text({"x":pf["ascendancyOrder"][3]}, "x", "")  # no-op guard
if "1.0.0c" not in pf["ascendancyOrder"][3]:
    pf["ascendancyOrder"][3] += " — 1.0.0c: Path Seeker was not functioning and is now fixed; existing characters had their starting-point choice cleared and must re-pick."
pf["gaps"] = ["Fourth ascendancy pick Path Seeker (fixed in 1.0.0c, now works; re-pick required) vs Sustainable Practices"
              if g.startswith("Fourth ascendancy") else g for g in pf["gaps"]]
append_text(pf, "verification", "1.0.0b: Festering Wounds now lasts 8s (was 4s) — helps Impale/Poison extraction setups.")

for bid in ("cyclone-master-at-arms", "gemling-flex"):
    append_text(builds[bid]["detail"], "verification",
      "1.0.0c Hotfix 4: Cyclone no longer ignores chilled ground and missing/party-desync visuals fixed; no damage change. GGG's announced Cyclone buffs had not shipped as of 1.0.0c Hotfix 5.")
append_text(builds["eviscerate-master-at-arms"]["detail"], "verification",
  "1.0.0c: Eviscerate dual-wielding behaviour now described in game text — descriptive only, no mechanics change.")
append_text(builds["chayula-chaos"]["detail"], "verification",
  "1.0.0c: Keeper of the Flame had ~half its intended attack speed — fixed, now attacks faster.")

for s in k["skills"]:
    if s["name"] == "Shroud":
        s["note"] = "1.0.0c: temporary limit removed — Shroud can kill and apply damaging ailments again; cooldown-reset bug fixed."
        s["confidence"] = "high"; s["kind"] = "official-fact"
    if s["name"] == "Cyclone":
        append_text(s, "note", "1.0.0c Hotfix 4: no longer ignores chilled ground; visuals fixed. Announced Cyclone buffs not yet shipped as of Hotfix 5.")
    if s["name"] == "Fragmentation Rounds":
        append_text(s, "scaling", "1.0.0b: no longer causes more Freeze consumption explosions than intended.")

P.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
print("patched to", k["meta"]["patch"], "| patches:", [p["version"] for p in k["patches"]])
