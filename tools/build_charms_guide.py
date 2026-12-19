#!/usr/bin/env python3
"""Build the dedicated Charms guide data (guideDetail.charms).

Research 2026-12-20 (1.0): max 6 slots; belt implicit 1-2 (2-slot roll
needs ilvl 30+; GGG 1.0 notes via patch-note mirrors: belt implicit
+1-2, was +1-3; cap 6, was 3). Ancient Vows Act 2 +1 either choice.
Hunter's Talisman +1 (official tree export in repo: node 33099, 17 pts
shortest from Duelist start, +9 extra from Cyclone recommended tree).
Rune of Liberation weapon +1 (lvl 15), Idol of Maxarius body +1
(lvl 50), Ritualist Intricate Sigils +1, Bijouborne +2 over implicit
(lvl 44), Pragmatism +1-3 but charms cannot be used (GGG rework),
Conqueror/Bloodmark belt suffix +1 (ilvl 65, single mod-db source).
Charm bases/charges: ConquestCapped 13 Dec 2026 agrees with PoE2 Wiki
charm table on every charge number (20/40, Thawing 40/40, Golden
80/80); wiki slot text is stale (cap 3, belt 1-3 at ilvl 60+).
Cleansing Charm (40) is 13th base in ConquestCapped only.
Icons: PoE2 Wiki MediaWiki API lookup + HEAD verify. Idempotent.
Run, then: python3 research_engine.py export
"""
import json, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KJ = ROOT / "data" / "knowledge.json"
UA = {"User-Agent": "PoE2ResearchPlatform/1.0 (personal research)"}
API = "https://www.poe2wiki.net/api.php"

NAMES = ["Ruby Charm","Sapphire Charm","Topaz Charm","Stone Charm",
 "Silver Charm","Thawing Charm","Staunching Charm","Antidote Charm",
 "Dousing Charm","Grounding Charm","Amethyst Charm","Cleansing Charm",
 "Golden Charm","Heavy Belt","Double Belt","Rune of Liberation",
 "Idol of Maxarius","Bijouborne","Pragmatism","Liquid Paranoia"]

def resolve_icons():
    files = [f"{n} inventory icon.png" for n in NAMES]
    url = API + "?" + urllib.parse.urlencode({
        "action": "query", "prop": "imageinfo", "iiprop": "url|mime",
        "format": "json", "titles": "|".join("File:" + f for f in files)})
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.load(r)
    found = {}
    for p in d["query"]["pages"].values():
        ii = p.get("imageinfo", [{}])[0]
        if ii.get("url") and str(ii.get("mime", "")).startswith("image/"):
            found[p["title"].removeprefix("File:")] = ii["url"]
    out = {}
    for n in NAMES:
        u = found.get(f"{n} inventory icon.png")
        ok = False
        if u:
            try:
                req = urllib.request.Request(u, headers=UA, method="HEAD")
                with urllib.request.urlopen(req, timeout=20) as r:
                    ok = r.status == 200 and r.headers.get_content_type().startswith("image/")
            except Exception:
                ok = False
        if ok:
            out[n] = {"iconUrl": u, "iconSource": f"PoE2 Wiki file: {n} inventory icon.png"}
        else:
            print(f"icon unverified, fallback: {n}")
    print(f"icons verified {len(out)}/{len(NAMES)}")
    return out

def main():
    k = json.loads(KJ.read_text(encoding="utf-8"))
    verified = resolve_icons()
    def e(name, **kw):
        return {"name": name, **verified.get(name, {}), **kw}

    guide = {
     "kind": "verified-community", "confidence": "high",
     "researchedAt": "2026-12-20",
     "summary": "Start 0 slots, max 6. Belt gives 1-2, Act 2 quest +1 = 3 slots while leveling. The last 3 cost a passive, a weapon socket and a body socket — endgame, not Act 2.",
     "caps": [
      {"label": "Max slots (1.0)", "value": "6", "note": "Was 3 before 1.0"},
      {"label": "Belt implicit", "value": "1-2", "note": "2-slot roll needs ilvl 30+"},
      {"label": "Ancient Vows (Act 2)", "value": "+1", "note": "Either clan choice"},
      {"label": "Leveling total", "value": "3", "note": "2-slot belt + quest"},
      {"label": "Thawing + Stone", "value": "Default 2", "note": "Freeze + stun cover"},
      {"label": "Swap slot", "value": "Boss element", "note": "Topaz vs Jamanra (Act 2)"},
     ],
     "progression": [
      {"stage": "Act 1", "slots": "1", "how": "Any belt (1-slot implicit)", "pick": "Stone (8) or element charm for weakest resist"},
      {"stage": "Act 2", "slots": "2", "how": "Ancient Vows +1 (permanent)", "pick": "Thawing + Stone"},
      {"stage": "Act 2-3", "slots": "3", "how": "2-slot belt (ilvl 30+) + quest", "pick": "Thawing + Stone + boss element"},
      {"stage": "Mid campaign", "slots": "4", "how": "Rune of Liberation in weapon — weapon-set trap, see warning", "pick": "+ Staunching (18) or Antidote (24)"},
      {"stage": "Endgame", "slots": "5-6", "how": "Hunter's Talisman (tree/instil) + Idol of Maxarius (body, lvl 50)", "pick": "+ Dousing/Grounding (32), Amethyst/Cleansing (40), Golden (50) last"},
     ],
     "slotSources": [
      {"rank": 1, "when": "Act 2 — do first", "title": "Ancient Vows quest", "slots": "+1",
       "lines": ["Kabala Clan Relic: snakes in Keth (also Lost City / Buried Shrines)",
                 "Sun Clan Relic: Bone Pits (off Mastodon Badlands)",
                 "Altar by Valley of the Titans waypoint — insert both, pick a clan"],
       "tip": "Free and permanent. Both choices give the slot; swap choice at altar any time."},
      {"rank": 2, "when": "Act 2-3 belt", "title": "Belt implicit 2 slots", "slots": "2 total",
       "lines": ["Belt implicit is 1-2 slots in 1.0 (was 1-3)",
                 "2-slot roll only on ilvl 30+ belts — check tooltip, not base name",
                 "Some special bases stay 1 slot"],
       "tip": "Buy: ilvl 30+, 2 slots, life + resistances. Slots first, implicit flavour second."},
      {"rank": 3, "when": "Level 15+ weapon", "title": "Rune of Liberation (weapon)", "slots": "+1",
       "lines": ["Socket in weapon: +1 Charm Slot (limit 1)",
                 "Costs a weapon damage-rune socket",
                 "Only counts while that weapon set is active — see warning below"],
       "tip": "Skip while leveling if you swap weapon sets. Damage rune usually wins early."},
      {"rank": 4, "when": "Tree / amulet", "title": "Hunter's Talisman notable", "slots": "+1",
       "lines": ["Passive notable: +1 Charm Slot (south-east / Dex side)",
                 "Duelist start: 17 points shortest path, mostly attribute travel",
                 "Cyclone tree: +9 extra points off the recommended path — a detour",
                 "Or instil amulet: 3x Liquid Paranoia"],
       "tip": "Cyclone: instil it later, do not path 9 points for one slot while leveling."},
      {"rank": 5, "when": "Level 50+ body", "title": "Idol of Maxarius (body armour)", "slots": "+1",
       "lines": ["Socket in body armour: +1 Charm Slot (limit 1, requires level 50)",
                 "Costs a body socket (life/armour/resist rune or soul core)",
                 "In a sceptre it gives flask charges instead — wrong slot, no charm slot"],
       "tip": "Endgame sixth slot. Not available to a level 23 character."},
     ],
     "alternatives": [
      e("Bijouborne", gives="Unique Double Belt (lvl 44): +2 slots on top of 1-2 implicit = up to 4 from belt. 20-30% charges gained, 10-50% reduced duration. Replaces rune/idol.", confidence="high"),
      e("Pragmatism", gives="Unique Maji Platemail: +1-3 slots, BUT charms cannot be used — Wildwood Empowerment bonuses instead. Not normal charm cover.", confidence="high (GGG 1.0 rework)"),
      {"name": "Intricate Sigils (Ritualist)", "gives": "Huntress Ritualist ascendancy: +1 slot, 20% more Charm Charges gained. Ritualist only.", "confidence": "high"},
      {"name": "Conqueror / Bloodmark belt suffix", "gives": "+1 Charm Slot belt suffix, ilvl 65 (Bloodmark pool). One mod-database source — verify on trade tooltip.", "confidence": "medium"},
      {"name": "Legacy of Elevore (removed)", "gives": "Old +1 slot rune effect removed in 1.0. Do not plan around old guides.", "confidence": "high"},
     ],
     "ancientVows": {
      "steps": [
       "Keth: kill snakes → Kabala Clan Relic (green quest text). Also drops Lost City / Buried Shrines.",
       "Bone Pits (via Mastodon Badlands): kill Sun Clan enemies → Sun Clan Relic.",
       "Valley of the Titans: medallion altar beside waypoint. Insert both relics (hold Alt if UI closes).",
       "Pick a clan. Both give +1 Charm Slot. Revisit altar to swap any time.",
      ],
      "choices": [
       {"clan": "Kabala (serpents)", "bonus": "+1 slot, 30% increased Charm Charges gained",
        "verdict": "Take while leveling — recommended"},
       {"clan": "Sun (hyenas)", "bonus": "+1 slot, 30% increased Charm Effect Duration",
        "verdict": "Later, if charms already refill easily"},
      ],
      "why": "Leveling charms fail by being empty (Thawing costs all 40 charges, 1 use), not by ending 0.9s early. Charges gained fixes the empty problem; duration only stretches a buff that already fired. Boss fights with few adds make this worse. Swap to Sun later if uptime is fine — choice is reversible.",
     },
     "bases": [
      e("Ruby Charm", level=5, trigger="Take fire hit", effect="+25% fire resistance, 4s", charges="20 / 40", uses=2, stage="Boss swap"),
      e("Sapphire Charm", level=5, trigger="Take cold hit", effect="+25% cold resistance, 4s", charges="20 / 40", uses=2, stage="Boss swap"),
      e("Topaz Charm", level=5, trigger="Take lightning hit", effect="+25% lightning resistance, 4s", charges="20 / 40", uses=2, stage="Jamanra Act 2"),
      e("Stone Charm", level=8, trigger="Become stunned", effect="Cannot be stunned, 3s", charges="20 / 40", uses=2, stage="Default"),
      e("Silver Charm", level=10, trigger="Affected by slow", effect="Speed unaffected by slows, 3s", charges="20 / 40", uses=2, stage="Slow maps"),
      e("Thawing Charm", level=12, trigger="Become frozen", effect="Immune freeze + chill, 3s", charges="40 / 40", uses=1, stage="Default"),
      e("Staunching Charm", level=18, trigger="Start bleeding", effect="Immune to bleeding, 3s", charges="30 / 40", uses=1, stage="Act 3+"),
      e("Antidote Charm", level=24, trigger="Become poisoned", effect="Immune to poison, 3s", charges="20 / 40", uses=2, stage="Act 3+"),
      e("Dousing Charm", level=32, trigger="Become ignited", effect="Immune ignite, removes burning, 3s", charges="30 / 40", uses=1, stage="Fire bosses"),
      e("Grounding Charm", level=32, trigger="Become shocked", effect="Immune to shock, 3s", charges="30 / 40", uses=1, stage="Shock bosses"),
      e("Amethyst Charm", level=40, trigger="Take chaos hit", effect="+18% chaos resistance, 4s", charges="30 / 40", uses=1, stage="Maps"),
      e("Cleansing Charm", level=40, trigger="Become cursed", effect="Immune to curses, 3s", charges="20 / 40", uses=2, stage="Curse maps"),
      e("Golden Charm", level=50, trigger="Kill rare/unique", effect="15% increased rarity, 1s", charges="80 / 80", uses=1, stage="Last, luxury"),
     ],
     "chargesNote": "Charges = cost per use / max held. Thawing 40/40 = one use then empty — reduced-charges-used suffix or Ornate Belt implicit turns 30-40 cost charms into 2-use charms. Refill: kills, wells, checkpoints. Removing a charm empties it — swap before checkpoint, not mid-fight. Same-type charms: only one fires at a time.",
     "stages": [
      {"stage": "1 slot (Act 1)", "picks": ["Stone Charm"], "note": "Stun chains kill early. Element charm if one resist is far behind."},
      {"stage": "2 slots (Act 2 quest)", "picks": ["Thawing Charm", "Stone Charm"], "note": "Default pair for most builds."},
      {"stage": "3 slots (2-slot belt)", "picks": ["Thawing Charm", "Stone Charm", "Topaz Charm"], "note": "Third slot = boss element. Jamanra = lightning → Topaz."},
      {"stage": "Boss swap", "picks": ["Ruby Charm", "Sapphire Charm", "Topaz Charm"], "note": "Swap third slot per boss element. Resist charms do nothing if already capped — they cover Exposure/curse dips."},
      {"stage": "4-5 slots", "picks": ["Staunching Charm", "Antidote Charm", "Dousing Charm", "Grounding Charm"], "note": "Add the ailment that actually kills you. Bleed/poison bypass ES."},
      {"stage": "6 slots (endgame)", "picks": ["Amethyst Charm", "Cleansing Charm", "Golden Charm"], "note": "Golden rarity last — defence charms prevent deaths first."},
     ],
     "belt": [
      "Search: ilvl 30+, Has 2 Charm Slots, maximum life, two resistances. Set resist minimums to your exact gap.",
      "Implicit flavour (Double Belt charges gained, Ornate reduced charges used, Long duration) is a bonus — never trade the 2nd slot or life/resists for it while leveling.",
      "A 1-slot belt + Ancient Vows = 2 slots. Replacing it with 2-slot = 3. That jump is worth more than small life/resist upgrades.",
      "Endgame: flask/charm charge prefixes compete with life — caps and life first, charge sustain after.",
     ],
     "weaponSetWarning": {
      "title": "Weapon-set trap: Rune of Liberation",
      "lines": [
       "Slot only exists while the weapon set holding the rune is ACTIVE.",
       "Swap sets → slot disappears → a charm drops out (and loses charges).",
       "Cyclone Master at Arms swaps set 1 (2H clear) / Greentusk set for single target — one rune = charm flickers on every swap.",
       "Fixes: rune in BOTH sets (2 damage sockets lost), or skip rune and take slot from belt/quest/instil/idol.",
       "Also costs a weapon damage-rune socket in that set. Early: damage usually wins.",
      ],
     },
     "rules": [
      "Charms fire automatically on trigger — no button. No charges = no effect.",
      "Cannot refire while its buff is active. Different charm types can overlap.",
      "Magic charms only (no rare): 1 prefix + 1 suffix. Best suffix: reduced charges used / charges per second.",
      "Quality increases duration. Charm quality drops on items; Glassblower's Bauble is flasks only.",
      "Empty slots can be a build choice: Sacred Flow +40 Spirit per empty slot, Magnum Opus +100% effect per empty slot. Oasis keystone: no charms, 30% more flask recovery.",
     ],
     "gaps": [
      "PoE2 Wiki Charm page slot text is stale (cap 3, belt 1-3 at ilvl 60+ — pre-1.0). Its charge table matches ConquestCapped exactly; slot rules here follow GGG 1.0 notes (cap 6, belt implicit +1-2) + 1.0 guides.",
      "Cleansing Charm (lvl 40, curse immunity) appears in ConquestCapped 1.0 list (13 bases) but not the older wiki table (12 bases) — labelled from one 1.0 source.",
      "Conqueror/Bloodmark belt suffix +1 slot (ilvl 65): one mod-database source, not cross-verified in game data here. Check trade tooltip before paying for it.",
      "Bijouborne total depends on its implicit roll (1-2 + 2 = 3-4 from belt). Pragmatism slot roll 1-3 and charms cannot trigger — Wildwood bonuses not detailed here.",
      "Hunter's Talisman distances measured on repo tree data (GGG export 1.0.0): 17 pts from Duelist start, +9 from Cyclone recommended tree. Other classes differ.",
      "No fixed trade prices claimed — economy moves. Search method only.",
     ],
     "sources": [
      {"title": "PoE 2 Charms and Flasks Explained (1.0) — ConquestCapped, updated 13 Dec 2026", "url": "https://conquestcapped.com/guides/path-of-exile-2/charms-flasks/"},
      {"title": "Charm — Path of Exile 2 Wiki (charge table; slot text pre-1.0)", "url": "https://www.poe2wiki.net/index.php?title=Charm&direction=prev&oldid=40778"},
      {"title": "How to unlock all six Charm slots in Path of Exile 2 — Destructoid (1.0)", "url": "https://www.destructoid.com/how-to-unlock-all-six-charm-slots-in-path-of-exile-2/"},
      {"title": "PoE 2 How to Get 6 Charm Slots (1.0) — GamerBlurb, 19 Dec 2026", "url": "https://gamerblurb.com/articles/poe-2-how-to-get-6-charm-slots-10"},
      {"title": "Ancient Vows Quest Guide — Epiccarry, updated 19 Dec 2026 (1.0)", "url": "https://epiccarry.com/blogs/path-of-exile-2-ancient-vows-quest-guide-relic-locations-tips/"},
      {"title": "PoE 2 1.0.0 patch notes (GGG notes mirror: cap 6, belt implicit +1-2, Pragmatism rework)", "url": "https://exilenexus.com/poe2/patch-notes/1.0.0?type=general"},
      {"title": "Belts modifiers — PoE2Way mod database (Bloodmark +1 Charm Slot, ilvl 65)", "url": "https://www.poe2way.com/db/belts/en"},
     ],
    }
    k.setdefault("guideDetail", {})["charms"] = guide

    # --- fix stale charm-slot lines everywhere (sweep 2026-12-20) ---
    fixes = 0
    def fix_str(s):
        nonlocal fixes
        orig = s
        s = s.replace("2-3 charm slots (ilvl 60+)", "2 charm slots (ilvl 30+ belt)")
        s = s.replace("3-charm rare", "2-slot-belt rare (+ quest slot = 3 charms)")
        s = s.replace("Charm slots (implicit +1-2 in 1.0)",
                      "Charm slots (belt implicit 1-2; 2-slot roll ilvl 30+)")
        s = s.replace("charm slots (implicit +1-2 in 1.0)",
                      "charm slots (belt implicit 1-2; 2-slot roll ilvl 30+)")
        s = s.replace("1.0 raised charm slots to 6 — belt implicits can add +1–2 more",
                      "Max 6 slots in 1.0: belt implicit 1-2 (2-slot roll ilvl 30+) + Ancient Vows +1 + Hunter's Talisman / Rune of Liberation / Idol of Maxarius +1 each — see Charms guide")
        s = s.replace("Belt implicits now grant +1-2 slots, Rune of Liberation adds one from a weapon.",
                      "Slots: belt implicit 1-2 (2-slot roll ilvl 30+), Ancient Vows Act 2 +1, then Hunter's Talisman, Rune of Liberation (weapon) and Idol of Maxarius (body) +1 each. See Charms guide.")
        s = s.replace("Charm-slot cap conflicts: old wiki says 3, 1.0 guides say up to 6 — verify in game",
                      "Charm slots: max 6 in 1.0 (belt 1-2 + quest +1 + passive/rune/idol) — see Charms guide; old wiki cap-3 text is stale")
        if s != orig:
            fixes += 1
        return s
    def walk(o):
        if isinstance(o, dict):
            return {kk: walk(v) for kk, v in o.items()}
        if isinstance(o, list):
            return [walk(v) for v in o]
        if isinstance(o, str):
            return fix_str(o)
        return o
    # do not rewrite the guide we just wrote
    saved = k["guideDetail"].pop("charms")
    k = walk(k)
    k["guideDetail"]["charms"] = saved
    print(f"stale-line fixes: {fixes}")

    # Mechanics: add Charms card if absent
    if not any(m["name"] == "Charms" for m in k["mechanics"]):
        k["mechanics"].append({
         "name": "Charms", "kind": "verified-community", "confidence": "high",
         "detail": "Auto-trigger trinkets: freeze, stun, bleed, poison, shock, ignite, curse and resistance cover. Max 6 slots in 1.0.",
         "numbers": "Belt implicit 1-2 slots (2-slot roll ilvl 30+), Ancient Vows Act 2 +1, Hunter's Talisman +1, Rune of Liberation (weapon) +1, Idol of Maxarius (body, lvl 50) +1. Default pair: Thawing + Stone. Full guide: Charms page.",
         "howItWorks": [
          "Charms fire automatically when their trigger happens, if they hold enough charges. No manual use.",
          "Charges refill from kills, wells and checkpoints. Removing a charm empties it.",
          "Same-type charms: only one fires at a time. Resistance charms cannot push past the 75% cap."],
         "playerTips": [
          "Act 2: do Ancient Vows (Kabala + Sun relics → Valley of the Titans altar), take Kabala charges-gained while leveling.",
          "Third slot = boss element charm (Topaz vs Jamanra). Swap before checkpoint so it refills.",
          "Rune of Liberation only counts in the active weapon set — weapon-swap builds lose the slot on swap."]})
        print("mechanics Charms card added")

    have = {s.get("url") for s in k["sources"]}
    for s in guide["sources"]:
        if s["url"] not in have:
            k["sources"].append({"name": s["title"], "type": "guide", "url": s["url"],
                                 "use": "Charms guide research (2026-12-20)"})
    KJ.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
    print("charms guide written; sources total", len(k["sources"]))

if __name__ == "__main__":
    main()
