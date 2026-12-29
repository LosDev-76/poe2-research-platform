#!/usr/bin/env python3
"""Icon audit + fix for build #32 Gemling Cold Eviscerate (Jack 2026-12-29).

Research source: PoE2 Wiki MediaWiki API (imageinfo + allimages prefix).
Every replacement icon is HEAD-verified (200 + image/*) before writing.
Replaces representative/wrong art on this build:
  gems: Ice Bite II, Cold Mastery, Mark of Siphoning II, Fangs of Agnar,
        Virtuous Barrier, tier-II supports (exact tier file if it exists)
  gear: body armour, helmet, belt, gloves, charms, jewels rows
Shared gemIcons entries for fixed supports are updated too (exact icon
replaces representative art for every build using that support).
Idempotent. Prints audit counts; exits nonzero if any build icon URL fails.
"""
import json, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KJ = ROOT / "data" / "knowledge.json"
UA = {"User-Agent": "PoE2ResearchPlatform/1.0 (personal research; respects robots)"}
API = "https://www.poe2wiki.net/api.php"

def api(params):
    url = API + "?format=json&" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def batch_imageinfo(filenames):
    found = {}
    for i in range(0, len(filenames), 50):
        chunk = filenames[i:i + 50]
        d = api({"action": "query", "prop": "imageinfo", "iiprop": "url|mime",
                 "titles": "|".join("File:" + f for f in chunk)})
        for p in d["query"]["pages"].values():
            ii = p.get("imageinfo", [{}])[0]
            if ii.get("url") and str(ii.get("mime", "")).startswith("image/"):
                found[p["title"].removeprefix("File:")] = ii["url"]
        time.sleep(0.3)
    return found

def prefix_files(name, limit=30):
    d = api({"action": "query", "list": "allimages",
             "aiprefix": name, "ailimit": limit})
    return [x["name"].replace("_", " ") for x in d["query"]["allimages"]]

def head_ok(url):
    try:
        req = urllib.request.Request(url, headers=UA, method="HEAD")
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status == 200 and r.headers.get_content_type().startswith("image/")
    except Exception:
        return False

# name -> candidate filenames in preference order (exact first)
WANT = {
    # gems with representative art
    "Ice Bite II": ["Ice Bite II inventory icon.png", "Ice Bite II skill icon.png"],
    "Cold Mastery": ["Cold Mastery inventory icon.png", "Cold Mastery skill icon.png"],
    "Mark of Siphoning II": ["Mark of Siphoning II inventory icon.png",
                             "Mark of Siphoning I inventory icon.png",
                             "Mark of Siphoning inventory icon.png"],
    "Fangs of Agnar": ["Fangs of Agnar inventory icon.png",
                       "Fangs of Agnar skill icon.png"],
    "Virtuous Barrier": ["Virtuous Barrier inventory icon.png",
                         "Virtuous Barrier skill icon.png"],
    # tier-II supports: exact tier file if the wiki has one
    "Elemental Armament II": ["Elemental Armament II inventory icon.png"],
    "Close Combat II": ["Close Combat II inventory icon.png"],
    "Rapid Attacks II": ["Rapid Attacks II inventory icon.png"],
    "Ancestral Call II": ["Ancestral Call II inventory icon.png"],
    "Charge Profusion II": ["Charge Profusion II inventory icon.png"],
    "Magnified Area II": ["Magnified Area II inventory icon.png"],
    "Prolonged Duration II": ["Prolonged Duration II inventory icon.png"],
    # gear bases / items with representative art
    "Dastard Armour": ["Dastard Armour inventory icon.png"],
    "Knight Armour": ["Knight Armour inventory icon.png"],
    "Belly of the Beast": ["Belly of the Beast inventory icon.png"],
    "Closed Helm": ["Closed Helm inventory icon.png"],
    "Cowled Helm": ["Cowled Helm inventory icon.png"],
    "Soldier Helm": ["Soldier Helm inventory icon.png"],
    "Ornate Belt": ["Ornate Belt inventory icon.png"],
    "Doubled Gauntlets": ["Doubled Gauntlets inventory icon.png"],
    "Stone Charm": ["Stone Charm inventory icon.png"],
    "Thawing Charm": ["Thawing Charm inventory icon.png"],
    "Sapphire": ["Sapphire inventory icon.png"],
}

# Exact game-file icons on poe2db CDN (DDS path from game data, HEAD-verified):
# Dastard Armour = Art/2DItems/Armours/BodyArmours/Basetypes/BodyStrDex02.dds
# Ice Bite II   = Art/2DItems/Gems/New/NewSupport/IceBiteSupportGem.dds
POE2DB_EXACT = {
    "Dastard Armour": ("https://cdn.poe2db.tw/image/Art/2DItems/Armours/"
                       "BodyArmours/Basetypes/BodyStrDex02.webp",
                       "poe2db CDN exact game icon BodyStrDex02"),
    "Ice Bite II": ("https://cdn.poe2db.tw/image/Art/2DItems/Gems/New/"
                    "NewSupport/IceBiteSupportGem.webp",
                    "poe2db CDN exact game icon IceBiteSupportGem"),
}

def resolve():
    files = [f for v in WANT.values() for f in v]
    found = batch_imageinfo(files)
    out = {n: v for n, v in POE2DB_EXACT.items() if head_ok(v[0])}
    for name, cands in WANT.items():
        for f in cands:
            if f in found:
                out[name] = (found[f], f)
                break
    missing = [n for n in WANT if n not in out]
    for name in missing:  # prefix search fallback, exact-name files only
        base = re.sub(r"\s+(I|II|III)$", "", name)
        for cand in prefix_files(base):
            if cand.lower().startswith(base.lower()) and (
                    cand.endswith("inventory icon.png")
                    or cand.endswith("skill icon.png")):
                got = batch_imageinfo([cand])
                if cand in got:
                    out[name] = (got[cand], cand)
                break
        time.sleep(0.15)
    return out

def main():
    icons = resolve()
    for name in WANT:
        print(("FOUND " if name in icons else "MISSING ") + name
              + (f" -> {icons[name][1]}" if name in icons else ""))
    urls = list({u for u, _ in icons.values()})
    with ThreadPoolExecutor(8) as ex:
        ok = dict(zip(urls, ex.map(head_ok, urls)))
    icons = {n: v for n, v in icons.items() if ok.get(v[0])}
    print(f"HEAD verified {sum(ok.values())}/{len(urls)}")

    k = json.loads(KJ.read_text(encoding="utf-8"))
    b = next(x for x in k["builds"] if x["id"] == "gemling-cold-eviscerate")
    d = b["detail"]
    changed = []

    def set_icon(entry, name, label=None):
        if name not in icons:
            return False
        url, f = icons[name]
        src = f if f.startswith("poe2db") else f"PoE2 Wiki file: {f}"
        src += f" ({label})" if label else ""
        if entry.get("iconUrl") != url or entry.get("iconSource") != src:
            entry["iconUrl"], entry["iconSource"] = url, src
            changed.append(name)
        return True

    # gem links: skill icons
    for gl in d["gemLinks"]:
        clean = re.sub(r"\s*\(.*\)\s*$", "", gl["skill"]).strip()
        set_icon(gl, clean)
    # shared gemIcons for supports/skills fixed here
    for name in WANT:
        if name in icons and name in k.get("gemIcons", {}):
            set_icon(k["gemIcons"][name], name)
    for name in ("Ice Bite II", "Cold Mastery", "Mark of Siphoning II"):
        if name in icons and name not in k["gemIcons"]:
            url, f = icons[name]
            k["gemIcons"][name] = {"iconUrl": url,
                                   "iconSource": f"PoE2 Wiki file: {f}"}
            changed.append(name + " (gemIcons new)")
    k["gemIcons"] = dict(sorted(k["gemIcons"].items()))

    # gear rows: exact base/item art per slot
    slot_icon = {
        "Body armour": ("Dastard Armour", "endgame base; Belly of the Beast/Knight Armour earlier"),
        "Helmet": ("Closed Helm", "later base; Cowled Helm keep first, Soldier Helm level 51"),
        "Belt": ("Ornate Belt", None),
        "Gloves": ("Doubled Gauntlets", None),
        "Charms and flask": ("Stone Charm", "Stone + Thawing + resistance charm"),
        "Jewels": ("Sapphire", "rare Sapphire jewel base"),
    }
    def fix_gear(rows):
        for g in rows:
            hit = slot_icon.get(g.get("slot"))
            if hit:
                set_icon(g, hit[0], hit[1])
    fix_gear(d["gearBySlot"])
    fix_gear(d["endgameGearGuide"]["rows"])
    for stage in d["gearProgression"]["stages"]:
        fix_gear(stage["rows"])

    # Tree name/icon audit: allocated start notables 44605/41210 are the
    # Mercenary variants Remorseless/Ricochet (projectile), NOT the Duelist
    # variants Guts and Glory/Armed to the Teeth. Generic tree node names
    # and atlas icons already show the Mercenary version; page text must
    # match what Jack sees in game. Allocation unchanged (icon/name fix).
    ta = d["treeAllocation"]
    for t in ta["targets"]:
        if t["id"] == 44605:
            t["name"] = "Remorseless"
            t["why"] = ("Remorseless (Mercenary start variant): 15% increased "
                        "Projectile Damage (wasted for melee), 30% increased "
                        "Stun Buildup within 2 metres, +5 Strength and "
                        "Dexterity. Pathing cost of the shared South start; "
                        "Duelist version Guts and Glory does not exist for "
                        "Mercenary.")
        if t["id"] == 41210:
            t["name"] = "Ricochet"
            t["why"] = ("Ricochet (Mercenary start variant): 15% increased "
                        "Projectile Damage, projectiles chain from terrain — "
                        "wasted for melee, taken only as pathing. Duelist "
                        "version Armed to the Teeth does not exist for "
                        "Mercenary.")
    def rename_text(o):
        if isinstance(o, dict):
            return {kk: rename_text(v) for kk, v in o.items()}
        if isinstance(o, list):
            return [rename_text(v) for v in o]
        if isinstance(o, str):
            return (o.replace("Guts and Glory, Armed to the Teeth",
                              "Remorseless, Ricochet (Mercenary start "
                              "projectile notables, pathing cost only)")
                     .replace("Guts and Glory", "Remorseless")
                     .replace("Armed to the Teeth", "Ricochet"))
        return o
    b["detail"] = rename_text(d)
    b["passive"] = rename_text(b["passive"])
    d = b["detail"]
    note = ("Icon/tree audit 2026-12-29: start notables are Mercenary "
            "Remorseless/Ricochet (projectile, pathing cost), not Duelist "
            "Guts and Glory/Armed to the Teeth; names fixed to match "
            "in-game tree and atlas icons.")
    if note not in d["gaps"]:
        d["gaps"].append(note)

    KJ.write_text(json.dumps(k, ensure_ascii=False, indent=1) + "\n",
                  encoding="utf-8")
    print("changed entries:", len(changed), sorted(set(changed)))

    # audit: every icon URL on this build HEAD 200 + image
    audit = {}
    for gl in d["gemLinks"]:
        audit[gl["skill"]] = gl.get("iconUrl")
        for s in gl["supports"]:
            e = k["gemIcons"].get(s)
            audit[s] = e["iconUrl"] if e else None
    for g in d["gearBySlot"]:
        audit["gear:" + g["slot"]] = g.get("iconUrl")
    missing = [n for n, u in audit.items() if not u]
    uniq = list({u for u in audit.values() if u})
    with ThreadPoolExecutor(8) as ex:
        ok2 = dict(zip(uniq, ex.map(head_ok, uniq)))
    bad = [n for n, u in audit.items() if u and not ok2.get(u)]
    print(f"audit: {len(audit)} icon slots, {len(uniq)} unique URLs, "
          f"missing {missing}, bad {bad}")
    rep = [g["slot"] for g in d["gearBySlot"]
           if "representative" in (g.get("iconSource") or "")]
    rep += [gl["skill"] for gl in d["gemLinks"]
            if "representative" in (gl.get("iconSource") or "")]
    print("remaining representative art on build:", rep)
    return 1 if (missing or bad) else 0

if __name__ == "__main__":
    sys.exit(main())
