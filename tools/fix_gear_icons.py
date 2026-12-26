#!/usr/bin/env python3
"""Fill missing gear-row icons for every build (Solar Furnace first reported).

Audit 2026-12-27: gear rows in endgameGearGuide / socketGearGuide /
gearProgression / gearBySlot with empty iconUrl rendered as bare text or
SVG medallion only (89 rows: solar-furnace 27, eviscerate 36, shadow 26;
shadow gearBySlot also reused one skill icon for every slot).

Fix: resolve each row's named item/base on the PoE2 Wiki MediaWiki API
(same hotlink exception + HEAD verification as tools/fetch_build_icons.py);
fall back to a representative base icon already used elsewhere on the site,
labelled "(representative ...)" in iconSource. Also repairs the one broken
icon URL found site-wide (Minion Splash II -> Minion Splash I file).
"""
import json, re, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KJ = ROOT / "data" / "knowledge.json"
UA = {"User-Agent": "PoE2ResearchPlatform/1.0 (personal research; respects robots)"}
API = "https://www.poe2wiki.net/api.php"

# Preferred wiki item/base names per missing row (exact unique first,
# representative base last). Keyed by (build id, row name).
PREF = {
 # Solar Furnace endgame
 ("solar-furnace-shaman","Rare Prismatic Ring (or Amethyst Ring if chaos wins)"): ["Prismatic Ring"],
 ("solar-furnace-shaman","Ashcaller (Searing Wand)"): ["Ashcaller","Searing Wand","Withered Wand"],
 ("solar-furnace-shaman","Rare shield/buckler now → Svalinn later (POSA)"): ["Svalinn","Aegis Buckler"],
 ("solar-furnace-shaman","Radiant Grief (Lace Hood) — replacement"): ["Radiant Grief"],
 ("solar-furnace-shaman","Cloak of Flame (Silk Robe)"): ["Cloak of Flame","Silk Robe","Gladiator Armour"],
 ("solar-furnace-shaman","Candlemaker now → rare Signet Cuffs / Commander Gauntlets"): ["Candlemaker"],
 ("solar-furnace-shaman","Entropy Dash — Embroidered Boots (owned)"): ["Entropy Dash","Embroidered Boots","Hunting Shoes"],
 ("solar-furnace-shaman","Solerai's Radiance (Plate Belt)"): ["Solerai's Radiance","Plate Belt","Ornate Belt"],
 ("solar-furnace-shaman","Fireflower (Solar Amulet) + Magnum Opus anoint later"): ["Fireflower","Solar Amulet"],
 ("solar-furnace-shaman","Cracklecreep (Ruby Ring)"): ["Cracklecreep","Ruby Ring"],
 ("solar-furnace-shaman","Ruby Charm — Guard enchant"): ["Ruby Charm"],
 ("solar-furnace-shaman","Runeseeker's Call + Sunsplinter (ExFluent alternative)"): ["Runeseeker's Call","Sunsplinter","Withered Wand"],
 ("solar-furnace-shaman","Transcendent Life/Mana Flask + Sapphire Jewel"): ["Transcendent Life Flask","Sapphire"],
 # Solar Furnace socket guide
 ("solar-furnace-shaman","Artificer’s Orb caps"): ["Artificer's Orb"],
 ("solar-furnace-shaman","Runeseeker's Call (Runic Fork wand)"): ["Runeseeker's Call","Withered Wand"],
 ("solar-furnace-shaman","Atziri’s Splendour (Sacrificial Regalia)"): ["Atziri's Splendour","Sacrificial Regalia","Gladiator Armour"],
 ("solar-furnace-shaman","Morior Invictus (Grand Regalia)"): ["Morior Invictus","Grand Regalia","Gladiator Armour"],
 ("solar-furnace-shaman","Greymake (Brimmed Helm)"): ["Greymake","Brimmed Helm","Hooded Mask"],
 ("solar-furnace-shaman","The Bringer of Rain (Decorated Helm)"): ["The Bringer of Rain","Decorated Helm","Hooded Mask"],
 ("solar-furnace-shaman","Darkness Enthroned (Fine Belt)"): ["Darkness Enthroned","Fine Belt","Ornate Belt"],
 ("solar-furnace-shaman","Mahuxotl’s Machination (Omen Crest Shield)"): ["Mahuxotl's Machination","Omen Crest Shield","Aegis Buckler"],
 ("solar-furnace-shaman","Serle’s Grit (Kalguuran Forgehammer)"): ["Serle's Grit","Serle's Masterwork","Kalguuran Forgehammer","Studded Greatclub"],
 ("solar-furnace-shaman","Grasping Ring (rare base)"): ["Grasping Ring","Prismatic Ring"],
 ("solar-furnace-shaman","Corona Amulet (rare base)"): ["Corona Amulet","Corona of the Sun","Solar Amulet"],
 ("solar-furnace-shaman","Stalking Belt (rare base)"): ["Stalking Belt","Stalking Panther","Ornate Belt"],
 ("solar-furnace-shaman","Exceptional drop (+1 socket)"): ["Artificer's Orb"],
 ("solar-furnace-shaman","Corruption +1 socket (Vaal Orb)"): ["Vaal Orb"],
 # Eviscerate (Duelist slot art as representative where rare-only)
 ("eviscerate-master-at-arms","Claymore then Greatsword rare two-handed sword"): ["Claymore","Greatsword","Arced Blade"],
 ("eviscerate-master-at-arms","Greentusk x2 unique one-handed sword"): ["Greentusk","Vampiric Longsword"],
 ("eviscerate-master-at-arms","Rare armour and evasion boots"): ["Bronze Greaves"],
 ("eviscerate-master-at-arms","Rare armour and evasion body armour"): ["Ancestral Mail"],
 ("eviscerate-master-at-arms","Rare armour and evasion helmet"): ["Closed Helm"],
 ("eviscerate-master-at-arms","Rare armour and evasion gloves"): ["Moulded Mitts"],
 ("eviscerate-master-at-arms","Rare Jade Amulet or Stellar Amulet"): ["Jade Amulet"],
 ("eviscerate-master-at-arms","Rare ring life and resistance"): ["Iron Ring"],
 ("eviscerate-master-at-arms","Rare ring mana leech or life"): ["Iron Ring"],
 ("eviscerate-master-at-arms","Rare Plate Belt"): ["Plate Belt","Rawhide Belt"],
 ("eviscerate-master-at-arms","Rare Emerald and Sapphire jewels"): ["Sapphire"],
 ("eviscerate-master-at-arms","Ultimate Life Flask, Ultimate Mana Flask, Thawing Charm, Stone Charm"): ["Ultimate Life Flask","Thawing Charm"],
 # Shadow solo leveling
 ("shadow-solo-leveling-assassin","Skinning Knife now, Engraved Knife, Obsidian Dagger, Mail Breaker, Phantom Kris, Honed Dagger rare dagger"): ["Skinning Knife","Phantom Kris","Obsidian Dagger"],
 ("shadow-solo-leveling-assassin","Second rare dagger same ladder, Spectral Kris or Ornate Knife endgame"): ["Spectral Kris","Ornate Knife","Phantom Kris"],
 ("shadow-solo-leveling-assassin","Rare evasion and Energy Shield boots, Daggerfoot Shoes endgame base"): ["Daggerfoot Shoes","Lattice Sandals"],
 ("shadow-solo-leveling-assassin","Rare Assassin Garb evasion and Energy Shield body armour"): ["Assassin Garb"],
 ("shadow-solo-leveling-assassin","Rare Grinning Mask evasion and Energy Shield helmet"): ["Grinning Mask","Hooded Mask"],
 ("shadow-solo-leveling-assassin","Rare Secured Wraps or War Wraps evasion and Energy Shield gloves"): ["Secured Wraps","War Wraps","Spiral Wraps"],
 ("shadow-solo-leveling-assassin","Rare Jade Amulet or Stellar Amulet"): ["Jade Amulet"],
 ("shadow-solo-leveling-assassin","Rare ring life leech and resistance"): ["Amethyst Ring"],
 ("shadow-solo-leveling-assassin","Rare ring mana leech or life and resistance"): ["Amethyst Ring"],
 ("shadow-solo-leveling-assassin","Rare Plate Belt, Coward Legacy endgame option"): ["Coward's Legacy","Plate Belt","Utility Belt"],
 ("shadow-solo-leveling-assassin","Prospero Coins x2 plus rare Emerald and Sapphire jewels"): ["Sapphire"],
 ("shadow-solo-leveling-assassin","Ultimate Life Flask, Ultimate Mana Flask, Thawing Charm, Stone Charm"): ["Ultimate Life Flask","Thawing Charm"],
}
# gearBySlot slot -> representative base name (builds with empty/wrong slot art)
SLOT_BASE = {
 "weapon set 1 main sword":"Claymore","weapon set engage":"Greentusk",
 "weapon main hand":"Skinning Knife","weapon off hand":"Obsidian Dagger",
 "boots":"Bronze Greaves","body armour":"Ancestral Mail","helmet":"Closed Helm",
 "gloves":"Moulded Mitts","amulet":"Jade Amulet","ring 1":"Iron Ring",
 "ring 2":"Iron Ring","belt":"Plate Belt","jewels":"Sapphire",
 "jewels and coins":"Sapphire","flask and charms":"Thawing Charm",
}
SHADOW_SLOT_BASE = {
 "weapon main hand":"Skinning Knife","weapon off hand":"Obsidian Dagger",
 "boots":"Daggerfoot Shoes","body armour":"Assassin Garb","helmet":"Grinning Mask",
 "gloves":"Secured Wraps","amulet":"Jade Amulet","ring 1":"Amethyst Ring",
 "ring 2":"Amethyst Ring","belt":"Coward's Legacy","jewels and coins":"Sapphire",
 "flask and charms":"Thawing Charm",
}
FALLBACK = {  # last-resort representative already verified on site
 "Claymore":"Arced Blade","Greatsword":"Arced Blade","Greentusk":"Vampiric Longsword",
 "Plate Belt":"Ornate Belt","Skinning Knife":"Phantom Kris","Daggerfoot Shoes":"Lattice Sandals",
 "Grinning Mask":"Hooded Mask","Secured Wraps":"Spiral Wraps","Coward's Legacy":"Utility Belt",
 "Ultimate Life Flask":"Thawing Charm","Transcendent Life Flask":"Sapphire",
}

def api(params):
    url = API + "?format=json&" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def batch_imageinfo(filenames):
    found = {}
    for i in range(0, len(filenames), 50):
        chunk = filenames[i:i+50]
        d = api({"action":"query","prop":"imageinfo","iiprop":"url|mime",
                 "titles":"|".join("File:"+f for f in chunk)})
        for p in d["query"]["pages"].values():
            ii = p.get("imageinfo",[{}])[0]
            if ii.get("url") and str(ii.get("mime","")).startswith("image/"):
                found[p["title"].removeprefix("File:")] = ii["url"]
        time.sleep(0.3)
    return found

def head_ok(url):
    try:
        req = urllib.request.Request(url, headers=UA, method="HEAD")
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status == 200 and r.headers.get_content_type().startswith("image/")
    except Exception:
        return False

def main():
    k = json.loads(KJ.read_text(encoding="utf-8"))
    # existing verified icons by base name, from anywhere in data
    existing = {}
    def walk(o):
        if isinstance(o, dict):
            u, s = o.get("iconUrl"), o.get("iconSource") or ""
            m = re.match(r"PoE2 Wiki file: (.+?) inventory icon\.png", s)
            if u and m: existing.setdefault(m.group(1), (u, s))
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(k)
    # candidate wiki names
    names = set()
    for prefs in PREF.values(): names.update(prefs)
    names.update(SLOT_BASE.values()); names.update(SHADOW_SLOT_BASE.values())
    names.update(FALLBACK.values())
    files = {n: f"{n} inventory icon.png" for n in names}
    found = batch_imageinfo(sorted(set(files.values())))
    resolved = {}
    for n, f in files.items():
        if f in found: resolved[n] = (found[f], f"PoE2 Wiki file: {f}")
        elif n in existing: resolved[n] = existing[n]
    print("resolved names:", sorted(resolved))
    print("unresolved names:", sorted(names - set(resolved)))
    urls = list({u for u,_ in resolved.values()})
    with ThreadPoolExecutor(8) as ex:
        ok = dict(zip(urls, ex.map(head_ok, urls)))
    bad = [u for u,v in ok.items() if not v]
    print(f"HEAD verified {sum(ok.values())}/{len(urls)} bad={bad}")
    resolved = {n:v for n,v in resolved.items() if ok.get(v[0])}

    def pick(prefs):
        for i,n in enumerate(prefs):
            if n in resolved:
                u,s = resolved[n]
                if i>0 and "(representative" not in s:
                    s = s + f" (representative base for {prefs[0]})"
                return u,s,n
            fb = FALLBACK.get(n)
            if fb and fb in resolved:
                u,s = resolved[fb]
                return u, s + f" (representative base for {prefs[0]})", fb
        return None

    before = after = 0
    def fix_row(build_id, row):
        nonlocal before, after
        if row.get("iconUrl"): return
        before += 1
        prefs = PREF.get((build_id, row.get("name")))
        if not prefs:
            print("NO PREF", build_id, row.get("name")); return
        hit = pick(prefs)
        if not hit:
            print("NO ICON", build_id, row.get("name"), prefs); return
        row["iconUrl"], row["iconSource"] = hit[0], hit[1]
        after += 1

    for b in k["builds"]:
        det = b.get("detail") or {}
        gp = det.get("gearProgression") or {}
        for st in gp.get("stages") or []:
            for r in st.get("rows") or []: fix_row(b["id"], r)
        for r in (gp.get("resMax") or {}).get("rows") or []: fix_row(b["id"], r)
        for key in ("endgameGearGuide","socketGearGuide"):
            for r in (det.get(key) or {}).get("rows") or []: fix_row(b["id"], r)
        # gearBySlot: fill empty; shadow: replace wrong all-same skill icon
        for g in det.get("gearBySlot") or []:
            wrong = (b["id"]=="shadow-solo-leveling-assassin"
                     and "Blade_of_Night" in (g.get("iconUrl") or ""))
            if g.get("iconUrl") and not wrong: continue
            before += 1
            table = SHADOW_SLOT_BASE if b["id"].startswith("shadow") else SLOT_BASE
            base = table.get((g.get("slot") or "").lower())
            if not base:
                print("NO SLOT BASE", b["id"], g.get("slot")); continue
            hit = pick([base])
            if not hit:
                print("NO SLOT ICON", b["id"], g.get("slot"), base); continue
            g["iconUrl"], g["iconSource"] = hit[0], hit[1]
            after += 1
    # broken gem icon found in audit
    gi = k.get("gemIcons") or {}
    if "Minion Splash II" in gi and "Minion Splash I" in gi:
        gi["Minion Splash II"] = {
            "iconUrl": gi["Minion Splash I"]["iconUrl"],
            "iconSource": gi["Minion Splash I"]["iconSource"] +
                          " (representative; Minion Splash II file 404 on wiki)"}
        print("fixed Minion Splash II broken URL")
    print(f"missing before={before} fixed={after}")
    KJ.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__":
    main()
