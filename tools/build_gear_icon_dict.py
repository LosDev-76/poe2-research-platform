#!/usr/bin/env python3
"""Build exact real gear-icon dictionary for the equipment doll.

Jack 2026-12-29: poe.ninja-style gear doll, real gear icons mandatory.
Extracts every named unique/base mentioned in build gear text, resolves
"<Name> inventory icon.png" on PoE2 Wiki (MediaWiki API), HEAD-verifies
200 + image/*, and prints a JS dictionary literal for assets/app.js.
Generic rare targets with no named base keep their existing row icon
(real representative base art, labelled in the tooltip).
"""
import json, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KJ = ROOT / "data" / "knowledge.json"
UA = {"User-Agent": "PoE2ResearchPlatform/1.0 (personal research; respects robots)"}
API = "https://www.poe2wiki.net/api.php"

SUFFIXES = (r"(?:Crossbow|Bow|Armour|Armor|Helm|Greathelm|Ring|Amulet|Belt|"
            r"Boots|Gauntlets|Wand|Staff|Sword|Longsword|Greatsword|Claymore|"
            r"Mace|Spear|Quiver|Focus|Shield|Buckler|Dagger|Trap|Sceptre|"
            r"Quarterstaff|Talisman|Flask|Charm|Greaves|Sabatons|Mitts|Wraps|"
            r"Tiara|Circlet|Mask|Jacket|Garb|Raiment|Mail|Cuirass|Bracers|"
            r"Shoes|Sandals|Leggings|Cuffs|Gloves|Hood|Crown|Vest|Coat|Robe|"
            r"Mantle|Blade|Knife|Claw|Axe|Greataxe|Hammer|Maul|Orb)")
PAT = re.compile(r"\b([A-Z][A-Za-z']+(?:\s+(?:of|the|[A-Z][A-Za-z']+)){0,3}?\s+"
                 + SUFFIXES + r")\b")
# uniques named without a base suffix in gear text / keyUniques
EXTRA = ["Agnar", "Greentusk", "Blood Price", "Morior Invictus",
         "Belly of the Beast", "Entropy Grip", "Benevolence",
         "Atziri's Disdain", "Enfolding Dawn", "Threaded Light",
         "Ingenuity", "Snakepit", "Doedre's Tenure", "Chiming Staff",
         "Ryslatha's Coil", "Coward's Legacy", "Radiant Grief",
         "Candlemaker", "The Searing Touch", "Solerai's Radiance",
         "Fireflower", "Cracklecreep", "Runeseeker's Call",
         "Cloak of Flame", "Ashcaller", "Svalinn", "Hiltless",
         "Painter's Servant", "Tangletongue", "Levinstone", "Lycosidae",
         "Beacon of Azis", "Headhunter", "Mageblood", "Hyrri's Ire",
         "Cadiro's Gambit", "Pandemonius", "The Pandemonius",
         "Wake of Destruction", "Berek's Grip", "Berek's Pass",
         "Birth of Fury", "Yoke of Suffering", "Beira's Anguish",
         "Thrillsteel", "Kitoko's Current", "Essentia Sanguis",
         "Windripper", "Riptide", "Elysium", "Abyssus", "Kaom's Roots",
         "Rending Staff", "Plaguefinger", "Slivertongue",
         "Prospero's Coin", "Bones of Ullr", "Defiance of Destiny",
         "Chernobog's Pillar", "Belmund's Bane", "Kaom's Heart",
         "Obliterator Bow", "Vampiric Longsword", "Sanctuary Sword",
         "Commander Sword", "Fierce Greathelm", "Ultimate Life Flask",
         "Ultimate Mana Flask", "Stone Charm", "Thawing Charm",
         "Ruby Charm", "Sapphire Charm", "Topaz Charm", "Amethyst Charm",
         "Silver Charm", "Golden Charm", "Dousing Charm", "Grounding Charm",
         "Staunching Charm", "Antidote Charm", "Heart of the Well",
         "Pale Sovereign's Demand", "From Nothing", "Against the Darkness",
         "Megalomaniac", "Voices", "Sapphire", "Ruby", "Emerald",
         "Diamond", "Time-Lost Sapphire", "Time-Lost Ruby",
         "Time-Lost Emerald", "Time-Lost Diamond"]
SKIP = {"Energy Shield", "Rare Plate", "Mana Flask", "Life Flask"}

def clean(name):
    name = re.sub(r"^(Rare|Keep|Owned|Unique|Budget|Skip|Equip|Endgame|Highest|Any|Charms)\s+", "", name.strip())
    return name

def candidates(d):
    names = set(EXTRA)
    texts = []
    for b in d["builds"]:
        det = b["detail"]
        for g in det.get("gearBySlot", []):
            texts += [g["budgetOption"], g["endgameOption"]]
        gp = det.get("gearProgression")
        if gp:
            texts += [r["name"] for s in gp["stages"] for r in s["rows"]]
            texts += [r["name"] for r in (gp.get("resMax") or {}).get("rows", [])]
        for key in ("endgameGearGuide", "socketGearGuide"):
            eg = det.get(key)
            if eg:
                texts += [r["name"] for r in eg["rows"]]
        texts += det.get("keyUniques", [])
    for t in texts:
        for m in PAT.findall(t):
            names.add(clean(m))
    # existing icon filenames are already-verified real bases/uniques
    for b in d["builds"]:
        det = b["detail"]
        rows = list(det.get("gearBySlot", []))
        gp = det.get("gearProgression")
        if gp:
            rows += [r for s in gp["stages"] for r in s["rows"]]
        for key in ("endgameGearGuide", "socketGearGuide"):
            eg = det.get(key)
            if eg:
                rows += eg["rows"]
        for r in rows:
            m = re.search(r"/([^/]+)_inventory_icon\.png", r.get("iconUrl", ""))
            if m:
                names.add(urllib.parse.unquote(m.group(1)).replace("_", " "))
    for i in d["items"]:
        if "(" not in i["name"]:
            names.add(i["name"])
    return sorted(n for n in names if n not in SKIP and len(n) > 2)

def api(params):
    url = API + "?format=json&" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def resolve(names):
    found = {}
    files = [f"{n} inventory icon.png" for n in names]
    for i in range(0, len(files), 50):
        chunk = files[i:i + 50]
        d = api({"action": "query", "prop": "imageinfo",
                 "iiprop": "url|mime",
                 "titles": "|".join("File:" + f for f in chunk)})
        for p in d["query"]["pages"].values():
            ii = p.get("imageinfo", [{}])[0]
            if ii.get("url") and str(ii.get("mime", "")).startswith("image/"):
                title = p["title"].removeprefix("File:")
                found[title.removesuffix(" inventory icon.png")] = ii["url"]
        time.sleep(0.3)
    return found

def head_ok(url):
    try:
        req = urllib.request.Request(url, headers=UA, method="HEAD")
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status == 200 and r.headers.get_content_type().startswith("image/")
    except Exception:
        return False

POE2DB_EXACT = {
    "Dastard Armour": "https://cdn.poe2db.tw/image/Art/2DItems/Armours/BodyArmours/Basetypes/BodyStrDex02.webp",
}

def main():
    d = json.loads(KJ.read_text())
    names = candidates(d)
    found = resolve(names)
    with ThreadPoolExecutor(max_workers=12) as ex:
        ok = dict(zip(found, ex.map(head_ok, found.values())))
    verified = {n: u for n, u in sorted(found.items()) if ok.get(n)}
    for n, u in POE2DB_EXACT.items():
        if head_ok(u):
            verified[n] = u
    missing = [n for n in names if n not in verified]
    print(f"candidates {len(names)} verified {len(verified)} missing {len(missing)}",
          file=sys.stderr)
    print("missing:", ", ".join(missing), file=sys.stderr)
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/gear-icons.json")
    out.write_text(json.dumps({"icons": verified, "missing": missing}, indent=1))
    print(f"wrote {out}", file=sys.stderr)

if __name__ == "__main__":
    main()
