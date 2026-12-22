#!/usr/bin/env python3
"""Fetch real skill/support/item icons for build detail pages.

Source: PoE2 Wiki MediaWiki API (imageinfo + allimages prefix search).
Every icon URL is HEAD-verified (200 + image/*) before being written.
Writes into data/knowledge.json:
  - gemIcons: {clean name: {iconUrl, iconSource}} shared lookup
  - builds[].detail.gemLinks[].iconUrl/iconSource
  - builds[].detail.gearBySlot[].iconUrl/iconSource (class gear-guide art)
  - skills[] missing iconUrl filled (e.g. Soul Extraction)
Hybrid-art rule: real icons only for gems/items; banners stay original SVG.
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

def clean_skill(name):
    n = re.sub(r"\s*\(.*\)\s*$", "", str(name)).strip()
    n = n.split(" / ")[0].split(" + ")[0].split(" -> ")[0].strip()
    n = re.sub(r"\s*\(.*\)\s*$", "", n).strip()
    return n

def clean_support(name):
    n = re.sub(r"\s*\(.*\)\s*$", "", str(name)).strip()
    return n

def base_name(name):
    """Strip trailing roman tier: 'Elemental Armament II' -> 'Elemental Armament'."""
    return re.sub(r"\s+(I|II|III|IV|V)$", "", name).strip()

def candidates(name):
    out = []
    for n in dict.fromkeys([name, base_name(name)]):
        out += [f"{n} inventory icon.png", f"{n} skill icon.png",
                f"{n} I inventory icon.png"]
    return list(dict.fromkeys(out))

def batch_imageinfo(filenames):
    """filenames -> {filename: url} for existing files."""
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

def prefix_search(name):
    try:
        d = api({"action": "query", "list": "allimages",
                 "aiprefix": name, "ailimit": 20})
    except Exception:
        return None
    imgs = [x["name"].replace("_", " ") for x in d["query"]["allimages"]]
    for suffix in ("inventory icon.png", "skill icon.png"):
        for img in imgs:
            if img.lower().endswith(suffix):
                return img
    return None

def head_ok(url):
    try:
        req = urllib.request.Request(url, headers=UA, method="HEAD")
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status == 200 and r.headers.get_content_type().startswith("image/")
    except Exception:
        return False

def main():
    k = json.loads(KJ.read_text(encoding="utf-8"))
    names = {}  # clean name -> kind
    for b in k["builds"]:
        d = b["detail"]
        for gl in d["gemLinks"]:
            names[clean_skill(gl["skill"])] = "skill"
            for s in gl.get("supports", []):
                names[clean_support(s)] = "support"
        for s in d.get("gemPickOrder", []):
            names[clean_skill(s["pick"].split(",")[0].split(" then ")[0])] = "skill"
        for u in d.get("keyUniques", []):
            names[clean_skill(u.split(" — ")[0].split(" - ")[0])] = "item"
    for s in k["skills"]:
        if not s.get("iconUrl"):
            names[s["name"]] = "skill"
    # drop obvious non-gem phrases
    drop = [n for n in names if len(n) < 3 or n.lower().startswith(
        ("level ", "upgrade", "extra slot", "lesser", "greater", "perfect",
         "wind dancer, then"))]
    for n in drop:
        del names[n]
    print(f"names to resolve: {len(names)}")

    cand = {}
    all_files = []
    for n in names:
        cand[n] = candidates(n)
        all_files += cand[n]
    found = batch_imageinfo(list(dict.fromkeys(all_files)))
    icons = {}
    for n in names:
        for f in cand[n]:
            if f in found:
                icons[n] = (found[f], f)
                break
    missing = [n for n in names if n not in icons]
    print(f"batch hits: {len(icons)}, prefix search for {len(missing)}")
    extra_files = {}
    for n in missing:
        f = prefix_search(n) or prefix_search(base_name(n))
        if f:
            extra_files[n] = f
        time.sleep(0.15)
    if extra_files:
        found2 = batch_imageinfo(list(extra_files.values()))
        for n, f in extra_files.items():
            if f in found2:
                icons[n] = (found2[f], f)
    missing = [n for n in names if n not in icons]
    print(f"resolved: {len(icons)}/{len(names)}; missing: {missing}")

    urls = list({u for u, _ in icons.values()})
    with ThreadPoolExecutor(8) as ex:
        ok = dict(zip(urls, ex.map(head_ok, urls)))
    bad = [u for u, v in ok.items() if not v]
    print(f"HEAD verified {sum(ok.values())}/{len(urls)}; bad: {bad}")
    icons = {n: v for n, v in icons.items() if ok.get(v[0])}

    gem_icons = {n: {"iconUrl": u, "iconSource": f"PoE2 Wiki file: {f}"}
                 for n, (u, f) in sorted(icons.items())}
    # Preserve every previously verified icon this run did not re-resolve
    # (ExileData icons, granted skills like Radiance, key uniques added by
    # tools/fix_missing_gem_icons.py) instead of dropping them on rerun —
    # dropping Radiance/Incinerate/Flameblast/Solar Orb is what Jack saw.
    for n, old in (k.get("gemIcons") or {}).items():
        if n not in gem_icons and old.get("iconUrl"):
            gem_icons[n] = old
    gem_icons = dict(sorted(gem_icons.items()))
    k["gemIcons"] = gem_icons

    gl_total = gl_icon = sup_total = sup_icon = 0
    for b in k["builds"]:
        d = b["detail"]
        for gl in d["gemLinks"]:
            gl_total += 1
            hit = gem_icons.get(clean_skill(gl["skill"]))
            if hit:
                gl["iconUrl"], gl["iconSource"] = hit["iconUrl"], hit["iconSource"]
                gl_icon += 1
            else:
                gl.pop("iconUrl", None); gl.pop("iconSource", None)
            for s in gl.get("supports", []):
                sup_total += 1
                if clean_support(s) in gem_icons or base_name(clean_support(s)) in gem_icons:
                    sup_icon += 1
        # gear slot icons from class gear guide (same mapping as app.js)
        guide = next((c.get("gearGuide") for c in k["classes"]
                      if c["name"] == b["class"]), None)
        rules = [("body armour", "Body armour"), ("helmet", "Helmet"),
                 ("gloves", "Gloves"), ("boots", "Boots"), ("amulet", "Amulet"),
                 ("rings", "Rings"), ("ring", "Rings"), ("belt", "Belt"),
                 ("charm", "Charm"), ("quiver", "Offhand"), ("focus", "Offhand"),
                 ("shield", "Offhand"), ("buckler", "Offhand"),
                 ("offhand", "Offhand"), ("off hand", "Offhand"),
                 ("weapon", "Weapon"), ("bow", "Weapon"), ("crossbow", "Weapon"),
                 ("spear", "Weapon"), ("wand", "Weapon"), ("staff", "Weapon"),
                 ("quarterstaff", "Weapon"), ("sword", "Weapon"),
                 ("mace", "Weapon"), ("sceptre", "Weapon"), ("dagger", "Weapon"),
                 ("talisman", "Weapon"), ("trap", "Weapon"), ("flask", "Charm"),
                 ("jewel", "Amulet")]
        for g in d["gearBySlot"]:
            low = g["slot"].lower()
            best, best_at = None, 10 ** 9
            for kw, slot in rules:
                at = low.find(kw)
                if 0 <= at < best_at:
                    best, best_at = slot, at
            hit = None
            if guide and best:
                hit = next((x for x in guide["slots"]
                            if x["slot"].lower().startswith(best.lower())), None)
            # Never overwrite a build-specific gear icon (e.g. Radiant Grief
            # helmet) with generic class-guide slot art.
            if hit and not g.get("iconUrl"):
                g["iconUrl"], g["iconSource"] = hit["iconUrl"], hit["iconSource"]
    for s in k["skills"]:
        if not s.get("iconUrl") and s["name"] in gem_icons:
            s["iconUrl"] = gem_icons[s["name"]]["iconUrl"]
            s["iconSource"] = gem_icons[s["name"]]["iconSource"]
    KJ.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"gemLinks with icon: {gl_icon}/{gl_total}; "
          f"supports with icon: {sup_icon}/{sup_total}; "
          f"gemIcons entries: {len(gem_icons)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
