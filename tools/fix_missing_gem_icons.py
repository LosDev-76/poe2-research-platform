#!/usr/bin/env python3
"""Fix missing gem/skill icons Jack reported on Radiance Shaman (2026-12-22),
sweeping every build for the same gap.

Root cause: Radiance/Incinerate/Flameblast/Solar Orb icons were written only
on detail.gemLinks[].iconUrl, but assets/app.js gemIconEntry() resolves icons
from the shared gemIcons lookup (then skills[]) and never reads the gemLink
icon. Ember Fusillade / Searing Flame / Blazing Glare and the key uniques had
no icon anywhere. Same pattern existed in older builds (Oil Grenade, Cyclone,
Eviscerate, CI Assassin, Trap Infiltrator, ...).

Fix: resolve each name against the PoE2 Wiki MediaWiki API, HEAD-verify
(200 + image/*), write into gemIcons, and backfill gemLinks[].iconUrl.
Aliases map display names to the wiki file's base name. Names with no wiki
icon file (Seismic Upheaval, Minion Mastery, Blinding Potency, Demon Magus,
generic Purity aura) stay on the SVG/initial fallback and are reported.
Idempotent. Run: python3 tools/fix_missing_gem_icons.py
Then: python3 research_engine.py export
"""
import json, re, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KJ = ROOT / "data/knowledge.json"
UA = {"User-Agent": "PoE2ResearchPlatform/1.0 (personal research; respects robots)"}
API = "https://www.poe2wiki.net/api.php"

# display name -> wiki base name (only where they differ)
ALIASES = {
    "Candlemaker's Incinerate": "Incinerate",
    "Skeletal Warriors": "Skeletal Warrior",
    "Skeletal Snipers": "Skeletal Sniper",
    "Skeletal Clerics": "Skeletal Cleric",
    "Vitality Support": "Vitality",
    "Clarity Support": "Clarity",
    "Companion: Zekoa, the Headcrusher": "Tame Beast",
    "Companion: Diretusk Boar": "Tame Beast",
    "Herald of Blood / Attrition": "Herald of Blood",
}
# Every gem/skill/support/unique name that rendered without an icon in the
# 2026-12-22 audit (Radiance Shaman first, then the all-build sweep).
NAMES = [
    # Radiance Shaman
    "Radiance", "Incinerate", "Candlemaker's Incinerate", "Flameblast",
    "Solar Orb", "Ember Fusillade", "Blazing Glare", "Searing Flame",
    "Searing Flame III", "Ignite", "Swift Affliction",
    "Radiant Grief", "Candlemaker", "The Searing Touch", "Solerai's Radiance",
    "Fireflower", "Cracklecreep", "Runeseeker's Call",
    # shared / pick-order
    "Uncut Support Gem",
    # Oil Grenade Gemling
    "Incendiary Shot", "Rapid Shot", "Tornado", "Nova Projectiles",
    "Short Fuse", "Short Fuse II", "Multishot", "Multishot I",
    "Belly of the Beast", "Redemption",
    # Cyclone / Eviscerate / Gemling Flex
    "Bloodied Blade", "Charged Slash", "Intimidate", "Eviscerate",
    "Heightened Charges", "Close Combat", "Rapid Attacks",
    "Charge Profusion", "Ancestral Call", "Herald of Blood", "Attrition",
    "Herald of Blood / Attrition", "Echoing Strikes", "Perforate",
    "Defensive Stance", "Greentusk",
    # Trap Infiltrator
    "Concussive Trap", "Dart Traps", "Freezing Trap", "Null Trap",
    # Slam Titan / Ice Nova / Totem Shaman
    "Perfect Strike", "Abundant Remnants", "Vitality Support",
    "Clarity Support",
    # CI Dagger Assassin
    "Blade of Night", "Shadow Assault", "Shadow Extraction", "Conceal",
    "Deatheater", "Explosive Retreat", "Assassin's Mark", "Reprieve",
    "Eclipse", "Glorious Carnage", "Grim Bargain", "Elemental Penetration",
    # Minion / Companion
    "Skeletal Warriors", "Skeletal Snipers", "Skeletal Clerics",
    "Skeletal Warrior", "Skeletal Sniper", "Skeletal Cleric",
    "Companion: Zekoa, the Headcrusher", "Companion: Diretusk Boar",
    "Wild Protector", "Feeding Frenzy",
    # key uniques named inside prose chips in other builds
    "Headhunter", "Tangletongue", "Visage of Ayah", "Vertex",
    "Prospero's Coin", "Sacred Flame", "Oro's Sacrifice",
    "Painter's Servant", "Enfolding Dawn", "Hammer of the Church",
]
UNRESOLVED_KNOWN = ["Seismic Upheaval", "Minion Mastery", "Blinding Potency",
                    "Demon Magus", "Purity aura (sceptre)"]


def api(params):
    url = API + "?format=json&" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def candidates(base):
    return [f"{base} inventory icon.png", f"{base} skill icon.png",
            f"{base} I inventory icon.png"]


def head_ok(url):
    try:
        req = urllib.request.Request(url, headers=UA, method="HEAD")
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status == 200 and r.headers.get_content_type().startswith("image/")
    except Exception:
        return False


def clean(name):
    n = re.sub(r"\s*\(.*\)\s*$", "", str(name)).strip()
    return n.split(" / ")[0].split(" + ")[0].strip()


def main():
    k = json.loads(KJ.read_text(encoding="utf-8"))
    gi = k.setdefault("gemIcons", {})
    bases = {n: ALIASES.get(n, n) for n in NAMES}
    cand = {n: candidates(b) for n, b in bases.items()}
    all_files = list(dict.fromkeys(f for v in cand.values() for f in v))
    found = {}
    for i in range(0, len(all_files), 50):
        d = api({"action": "query", "prop": "imageinfo", "iiprop": "url|mime",
                 "titles": "|".join("File:" + f for f in all_files[i:i + 50])})
        for p in d["query"]["pages"].values():
            ii = p.get("imageinfo", [{}])[0]
            if ii.get("url") and str(ii.get("mime", "")).startswith("image/"):
                found[p["title"].removeprefix("File:")] = ii["url"]
        time.sleep(0.3)
    resolved = {}
    for n in NAMES:
        for f in cand[n]:
            if f in found:
                resolved[n] = (found[f], f)
                break
    urls = list({u for u, _ in resolved.values()})
    with ThreadPoolExecutor(8) as ex:
        ok = dict(zip(urls, ex.map(head_ok, urls)))
    resolved = {n: v for n, v in resolved.items() if ok.get(v[0])}
    added = []
    for n, (u, f) in sorted(resolved.items()):
        entry = {"iconUrl": u, "iconSource": f"PoE2 Wiki file: {f}"}
        if gi.get(n) != entry:
            gi[n] = entry
            added.append(n)
    k["gemIcons"] = dict(sorted(gi.items()))
    # Backfill gemLink icons from the shared lookup (incl. pre-existing hits
    # like Frost Bomb / Entangle that never got a gemLink iconUrl).
    backfilled = 0
    for b in k["builds"]:
        for gl in b["detail"].get("gemLinks", []):
            hit = gi.get(clean(gl["skill"])) or gi.get(gl["skill"])
            if hit and gl.get("iconUrl") != hit["iconUrl"]:
                gl["iconUrl"], gl["iconSource"] = hit["iconUrl"], hit["iconSource"]
                backfilled += 1
    KJ.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
    missing = [n for n in NAMES if n not in resolved]
    print(f"resolved {len(resolved)}/{len(NAMES)}; gemIcons updated: {added}")
    print(f"gemLinks backfilled: {backfilled}; gemIcons total: {len(gi)}")
    print(f"still no wiki icon: {missing + UNRESOLVED_KNOWN}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
