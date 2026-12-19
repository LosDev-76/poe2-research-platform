#!/usr/bin/env python3
"""Build the dedicated Resistance guide data (guideDetail.resistances).

Research 2026-12-19 (1.0): penalty steps Act2 -10 ... Act6 -50, endgame
-60 at area level 65, corroborated by PoE2 Wiki Resistance page +
ConquestCapped (1.0 game data) + RaidDex (1.0) + ExileDB (game files).
GGG 1.0 notes never published the Act 5-6 steps, so those two steps are
labelled reported, not official. Icons: PoE2 Wiki, HEAD-verified here.
Idempotent. Run, then: python3 research_engine.py export
"""
import json, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KJ = ROOT / "data" / "knowledge.json"
UA = {"User-Agent": "PoE2ResearchPlatform/1.0 (personal research)"}

ICONS = {
 "Ruby Ring": "https://www.poe2wiki.net/images/9/9b/Ruby_Ring_inventory_icon.png",
 "Sapphire Ring": "https://www.poe2wiki.net/images/3/30/Sapphire_Ring_inventory_icon.png",
 "Topaz Ring": "https://www.poe2wiki.net/images/9/99/Topaz_Ring_inventory_icon.png",
 "Prismatic Ring": "https://www.poe2wiki.net/images/4/44/Prismatic_Ring_inventory_icon.png",
 "Amethyst Ring": "https://www.poe2wiki.net/images/6/6d/Amethyst_Ring_inventory_icon.png",
 "Pearlescent Amulet": "https://www.poe2wiki.net/images/7/70/Pearlescent_Amulet_inventory_icon.png",
 "Desert Rune": "https://www.poe2wiki.net/images/4/4a/Desert_Rune_inventory_icon.png",
 "Glacial Rune": "https://www.poe2wiki.net/images/3/30/Glacial_Rune_inventory_icon.png",
 "Storm Rune": "https://www.poe2wiki.net/images/a/a3/Storm_Rune_inventory_icon.png",
 "Ruby Charm": "https://www.poe2wiki.net/images/7/70/Ruby_Charm_inventory_icon.png",
 "Sapphire Charm": "https://www.poe2wiki.net/images/3/3c/Sapphire_Charm_inventory_icon.png",
 "Topaz Charm": "https://www.poe2wiki.net/images/1/16/Topaz_Charm_inventory_icon.png",
 "Amethyst Charm": "https://www.poe2wiki.net/images/f/f1/Amethyst_Charm_inventory_icon.png",
 "Essence of Insulation": "https://www.poe2wiki.net/images/4/45/Essence_of_Insulation_inventory_icon.png",
 "Essence of Thawing": "https://www.poe2wiki.net/images/2/21/Essence_of_Thawing_inventory_icon.png",
 "Essence of Grounding": "https://www.poe2wiki.net/images/7/72/Essence_of_Grounding_inventory_icon.png",
 "Essence of Ruin": "https://www.poe2wiki.net/images/5/54/Essence_of_Ruin_inventory_icon.png",
 "Goldrim": "https://www.poe2wiki.net/images/5/58/Goldrim_inventory_icon.png",
 "Soul Core of Tacati": "https://www.poe2wiki.net/images/d/d9/Soul_Core_of_Tacati_inventory_icon.png",
 "Soul Core of Citaqualotl": "https://www.poe2wiki.net/images/e/e9/Soul_Core_of_Citaqualotl_inventory_icon.png",
 "Purity of Fire": "https://www.poe2wiki.net/images/8/87/Purity_of_Fire_skill_icon.png",
 "Purity of Ice": "https://www.poe2wiki.net/images/0/07/Purity_of_Ice_skill_icon.png",
 "Purity of Lightning": "https://www.poe2wiki.net/images/9/96/Purity_of_Lightning_skill_icon.png",
 "Impurity": "https://www.poe2wiki.net/images/1/17/Impurity_skill_icon.png",
 "Biostatic Ring": "https://www.poe2wiki.net/images/7/70/Biostatic_Ring_inventory_icon.png",
 "Heavy Belt": "https://www.poe2wiki.net/images/8/83/Heavy_Belt_inventory_icon.png",
 "Warrior Greathelm": "https://www.poe2wiki.net/images/7/76/Warrior_Greathelm_inventory_icon.png",
}

def head_ok(url):
    try:
        req = urllib.request.Request(url, headers=UA, method="HEAD")
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status == 200 and r.headers.get_content_type().startswith("image/")
    except Exception:
        return False

def icon(name):
    url = ICONS.get(name)
    if url and head_ok(url):
        kind = "skill icon" if "skill_icon" in url else "inventory icon"
        return {"iconUrl": url, "iconSource": f"PoE2 Wiki file: {name} {kind}.png"}
    print(f"icon unverified, fallback: {name}")
    return {}

def main():
    k = json.loads(KJ.read_text(encoding="utf-8"))
    verified = {n: icon(n) for n in ICONS}
    print(f"icons verified {sum(1 for v in verified.values() if v)}/{len(ICONS)}")

    def e(name, **kw):
        return {"name": name, **verified.get(name, {}), **kw}

    guide = {
     "kind": "verified-community", "confidence": "high",
     "researchedAt": "2026-12-19",
     "summary": "Cap 75% fire/cold/lightning before maps. Penalty reaches -60%, so you need 135% total of each element. Chaos: no penalty, build it after elemental caps.",
     "caps": [
      {"label": "Default cap", "value": "75%", "note": "Fire, cold, lightning, chaos"},
      {"label": "Hard ceiling", "value": "90%", "note": "Only with +maximum resistance"},
      {"label": "Maps penalty", "value": "-60%", "note": "Area level 65+ (Tier 1 Waystone)"},
      {"label": "Total needed", "value": "135%", "note": "Per element, before penalty"},
      {"label": "After campaign rewards", "value": "~120%", "note": "Gear + tree, if all +15% rewards taken"},
      {"label": "Chaos penalty", "value": "None", "note": "75% on sheet = 75% total"},
     ],
     "damageTable": [
      {"resistance": "75% (cap)", "taken": 250, "note": "Baseline"},
      {"resistance": "60%", "taken": 400, "note": "60% more damage than cap"},
      {"resistance": "50%", "taken": 500, "note": "Double damage vs cap"},
      {"resistance": "30%", "taken": 700, "note": "Campaign floor, not maps"},
      {"resistance": "0%", "taken": 1000, "note": "Four times cap damage"},
      {"resistance": "-60%", "taken": 1600, "note": "No gear in maps: 6.4x cap"},
     ],
     "penalty": [
      {"stage": "Act 1", "areaLevel": "1+", "penalty": 0, "needed": 75, "status": "confirmed"},
      {"stage": "Act 2", "areaLevel": "16+", "penalty": -10, "needed": 85, "status": "confirmed"},
      {"stage": "Act 3", "areaLevel": "33+", "penalty": -20, "needed": 95, "status": "confirmed"},
      {"stage": "Act 4", "areaLevel": "45+", "penalty": -30, "needed": 105, "status": "confirmed"},
      {"stage": "Act 5", "areaLevel": "54+", "penalty": -40, "needed": 115, "status": "reported"},
      {"stage": "Act 6", "areaLevel": "60+", "penalty": -50, "needed": 125, "status": "reported"},
      {"stage": "Maps", "areaLevel": "65+", "penalty": -60, "needed": 135, "status": "confirmed"},
     ],
     "penaltyNote": "Penalty follows area level, not quest completion: late Act 3 (area 45) already uses -30%, late Act 5 (area 60) already uses -50%. Act 5-6 steps: reported by 1.0 guides/game-data sites, never published in GGG 1.0 notes — check character sheet (C) after each act.",
     "checkpoints": [
      {"stage": "Act 1", "boss": "Count Geonor — cold", "target": "Cold as high as possible", "floor": "No element negative", "action": "Sapphire Ring if found. Kill Beira (Clearfell): +10% cold permanent."},
      {"stage": "Act 2", "boss": "Jamanra — lightning", "target": "Lightning near cap", "floor": "Each element 30%+ on sheet", "action": "Topaz Ring. Sisters of Garukhan shrine (Spires of Deshar): +10% lightning permanent. Fire matters mid-act (Rudja, Azarian)."},
      {"stage": "Act 3", "boss": "Doryani — all elements", "target": "All three climbing, none low", "floor": "Each element 30%+ on sheet", "action": "Blackjaw (Jiquani's Machinarium): +10% fire permanent. Fire + lightning for Ketzuli/Zicoatl/Doryani."},
      {"stage": "Act 4", "boss": "Tavakai — physical, fire, cold", "target": "Start capping", "floor": "Weakest element 40%+", "action": "Halls of the Dead tattoos: +5% per element or +5 attribute — take resistance if short."},
      {"stage": "Acts 5-6", "boss": "Lumerius, then The Beast — mixed", "target": "Cap all three by Act 6", "floor": "75% before The Beast", "action": "Fix gaps now: runes, essences, trade. Do not enter maps uncapped."},
      {"stage": "First maps T1-T5", "boss": "Waystone bosses", "target": "75 / 75 / 75 capped", "floor": "Chaos 0%+ and rising", "action": "135% total per element. Overcap buffer for Exposure/curses."},
      {"stage": "Early endgame T6-T10", "boss": "Atlas mechanics", "target": "Capped + overcap buffer", "floor": "Chaos ~30% (community target)", "action": "Chaos on rings/belt/amulet. Read Waystone mods: -maximum resistance, penetration."},
      {"stage": "Late maps T11+", "boss": "Pinnacle prep", "target": "Capped, chaos high", "floor": "Chaos toward 75%", "action": "+maximum resistance sources. ES builds: chaos cap matters most."},
     ],
     "checkpointBasis": "Campaign floor (~30% on sheet, cap before first Waystone) is guide-sourced (ConquestCapped leveling/resistance guides, 1.0). Chaos ~30% early-maps target is community guidance, not a game rule. Act boss elements from RaidDex act-boss table (1.0).",
     "campaignRewards": [
      {"act": "Act 1", "source": "Beira of the Rotten Pack, Clearfell — Head of the Winter Wolf", "reward": "+10% Cold Resistance"},
      {"act": "Act 2", "source": "Sisters of Garukhan shrine, The Spires of Deshar", "reward": "+10% Lightning Resistance"},
      {"act": "Act 3", "source": "Blackjaw, the Remnant, Jiquani's Machinarium — Flame Core", "reward": "+10% Fire Resistance"},
      {"act": "Act 4", "source": "Halls of the Dead tattoos (Ngamahu / Tasalio / Tawhoa)", "reward": "+5% fire / cold / lightning each, or +5 attribute instead"},
      {"act": "Endgame", "source": "Vorana's Boon, Expedition remnants (reported)", "reward": "+5% to all elemental resistances"},
     ],
     "slots": [
      e("Ruby Ring", slot="Rings x2", rank=1, lines=["Implicit: Ruby +20-30% fire · Sapphire cold · Topaz lightning", "Prismatic +7-10% all elemental · Amethyst +7-13% chaos", "Suffixes: single element to +45% (ilvl 82), all-elemental +15-16% (ilvl 68), chaos to +27%"], tip="Easiest slot to fix one missing element. Life + double resist = campaign carry."),
      e("Pearlescent Amulet", slot="Amulet", rank=2, lines=["Pearlescent implicit +7-10% all elemental", "All-elemental suffix +17-18% (ilvl 80)", "Single/dual/chaos suffixes roll here"], tip="All-elemental line covers three gaps with one suffix."),
      e("Heavy Belt", slot="Belt", rank=3, lines=["Life prefix + resistance suffixes", "Chaos suffix rolls here", "Essence target: armour/belt/jewellery"], tip="Life + double resist belt is a classic cheap trade search."),
      e("Warrior Greathelm", slot="Helmet / Body / Gloves / Boots", rank=4, lines=["Resistance suffixes on every armour piece", "Sockets take resistance runes (+10 to +22%)", "Goldrim unique: +25-35% all elemental (leveling)"], tip="Armour resists are the filler. Never sacrifice movement speed on boots for resist alone."),
      e("Desert Rune", slot="Armour sockets (runes)", rank=5, lines=["Desert/Glacial/Storm rune in armour: +10 / +14 / +18 / +22% by tier", "Soul Core of Citaqualotl: +6% all elemental", "Soul Core of Tacati: +13% chaos"], tip="Socket runes in armour, not weapons — in a weapon they add damage. New rune replaces old."),
      e("Ruby Charm", slot="Charms", rank=6, lines=["Ruby/Sapphire/Topaz Charm: +25% matching resistance on hit", "Amethyst Charm: +18% chaos on hit"], tip="Emergency cover only. Charms trigger on hit — they do not replace capping."),
     ],
     "sourcesRanked": [
      {"rank": 1, "title": "Gear suffixes + ring implicits", "detail": "Bulk of your 135%. Rings first, then amulet/belt, armour filler. Dual-resist suffix = one slot, two elements."},
      {"rank": 2, "title": "Campaign permanent rewards", "detail": "Up to +15% per element (Acts 1-4). Free, permanent, never skip. Lowers gear need to ~120%."},
      {"rank": 3, "title": "Runes in armour sockets", "detail": "+10% Lesser to +22% Perfect per socket. Cheapest gap fix while leveling; swap freely."},
      {"rank": 4, "title": "Essences (crafting)", "detail": "Insulation fire / Thawing cold / Grounding lightning / Ruin chaos: magic item becomes rare with guaranteed resist (+11-15% Lesser, +21-25%, +31-35% Greater; chaos +4-7 / +8-11 / +16-19%)."},
      {"rank": 5, "title": "Trade", "detail": "Search life + two resistances on ring/belt/amulet. Set minimums to the exact gap you need."},
      {"rank": 6, "title": "Passive tree + ascendancy", "detail": "Small nodes +5% one element; notables pair resist with damage (All Natural +5% all). Filler only — points are expensive. Acolyte of Chayula: +10% maximum chaos."},
      {"rank": 7, "title": "Auras (sceptre-granted)", "detail": "Purity of Fire/Ice/Lightning +22-41% one element; Impurity +10-29% chaos. Granted by Shrine Sceptre / uniques, not regular gems — build-specific."},
      {"rank": 8, "title": "Charms + flasks", "detail": "Charms +25% on hit (emergency). No resistance flask in 1.0 data checked — do not plan around one."},
     ],
     "essences": [
      e("Essence of Insulation", gives="+11-15 / +21-25 / +31-35% Fire Resistance"),
      e("Essence of Thawing", gives="+11-15 / +21-25 / +31-35% Cold Resistance"),
      e("Essence of Grounding", gives="+11-15 / +21-25 / +31-35% Lightning Resistance"),
      e("Essence of Ruin", gives="+4-7 / +8-11 / +16-19% Chaos Resistance"),
     ],
     "runes": [
      e("Desert Rune", gives="Armour: +10 / +14 / +18 / +22% Fire (Lesser to Perfect)"),
      e("Glacial Rune", gives="Armour: +10 / +14 / +18 / +22% Cold"),
      e("Storm Rune", gives="Armour: +10 / +14 / +18 / +22% Lightning"),
      e("Soul Core of Citaqualotl", gives="Armour: +6% all elemental"),
      e("Soul Core of Tacati", gives="Armour: +13% Chaos"),
     ],
     "maxResist": [
      e("Biostatic Ring", gives="Implicit +1% to all maximum resistances"),
      {"name": "Passive notables", "gives": "Embracing Frost +1% max cold · Electric Blood +1% max lightning · Crystalline Resistance type notables +1-2% (support-gem conditions)"},
      {"name": "Soul Cores (max)", "gives": "Puhuarte gloves +2% max fire · Tzamoto helmet +2% max cold · Xopec boots +2% max lightning"},
      {"name": "Dread Banner", "gives": "+4% all maximum elemental while in banner (30 Spirit)"},
      {"name": "Uniques", "gives": "Rise of the Phoenix +5% max fire · Aegis Aurora/Kaltenhalt +5% max cold · Loreweave sets max 75-80% · Goldrim is flat resist, not max"},
      {"name": "Warnings", "gives": "Rune of the Prism +20% all elemental but -10% maximum · Brass Dome -5 to -10% maximum · Waystone mods -3 to -10% maximum player resistances"},
     ],
     "chaos": [
      "No campaign penalty: sheet value is your real value.",
      "Rarest damage type, but chaos removes double Energy Shield; poison bypasses ES to life.",
      "Campaign: mostly ignore. Maps: build step by step; ~30% early maps is a community target, 75% for chaos-heavy content / ES builds.",
      "Sources: Amethyst Ring implicit +7-13%, chaos suffix to +27% (ring), Soul Core of Tacati +13%, Essence of Ruin, Impurity aura, tree notables (Crypt Acolyte +12% type).",
      "Chaos Inoculation keystone = immune, life becomes 1. Only for ES builds built around it.",
     ],
     "overcap": [
      "Sheet shows capped (uncapped): 75% (113%) means 38 points of buffer.",
      "Exposure -30% default and curses (Elemental Weakness) eat uncapped first. Exactly 75% total drops to 45% under Exposure = double damage.",
      "Aim buffer: capped + at least ~10-30 over for curse/Exposure maps.",
      "Overcap does NOT help vs penetration or -maximum resistance Waystone mods. Maximum resistance does.",
      "Recheck after every gear swap — dropping a resist ring for damage is the classic silent uncap.",
     ],
     "defenceInteraction": [
      "Resistance only cuts its damage type. Armour = physical hits. Evasion/deflection = avoid hits. ES = extra pool, chaos drains it double.",
      "Order: evasion check → deflection/block → armour (physical) + resistances (elemental/chaos) → ES then life.",
      "Capped resists do not fix physical slams; armour does not fix elemental hits. You need both layers your build uses.",
      "Lower elemental damage taken also means weaker ignite/freeze/shock buildup on you.",
     ],
     "trade": [
      "Search order: ring → belt → amulet (resist slots), boots keep movement speed.",
      "Filters: maximum life + fire resistance + cold resistance (rotate elements to your gap). Use pseudo total resistance / total life where available.",
      "Set minimums to your exact missing points (need 23% fire? search 23+, not 40). Round numbers find more listings.",
      "Count filter: at least 2 resistance mods on boots/armour when comparing prices.",
      "Budget rule: life + double resist first; damage/attributes after caps are safe. Prices move — no fixed price claimed here.",
      "SSF/no trade: essence on magic ring/belt, runes in armour, vendor-check every ring base implicit.",
     ],
     "vendor": [
      "No vendor resistance recipe verified in 1.0 sources checked. Do not plan around one.",
      "Check vendors for Ruby/Sapphire/Topaz/Amethyst ring bases — implicit alone is +20-30% one element.",
     ],
     "gaps": [
      "Act 5 (-40%) and Act 6 (-50%) penalty steps are reported by 1.0 guides/game-data sites; GGG 1.0 notes do not publish them. Verify on character sheet.",
      "Sulphite Potion (+10% Lightning Resistance, Blind Beast) disputed between PoE2DB tables and guide lists; not counted anywhere in this guide.",
      "Vorana's Boon +5% all elemental (Expedition) reported by one 1.0 guide; not cross-verified in game data here.",
      "Chaos ~30% early-maps and campaign ~30% floor are community targets, not game rules.",
      "No sourced fixed trade prices (economy moves); search method only.",
      "Flask resistance suffixes not verified in 1.0 data checked; charms are the conditional source listed.",
     ],
     "sources": [
      {"title": "Resistance — Path of Exile 2 Wiki", "url": "https://www.poe2wiki.net/wiki/Resistance"},
      {"title": "PoE 2 Resistances Explained (1.0) — ConquestCapped, updated 13 Dec 2026", "url": "https://conquestcapped.com/guides/path-of-exile-2/resistances/"},
      {"title": "Resistances: Penalty per Act and Cap — RaidDex (1.0)", "url": "https://raiddex.com/en/path-of-exile-2/guides/resistances"},
      {"title": "PoE2 resistances: how much you need in maps — ExileDB (game files, updated 17 Dec 2026)", "url": "https://exiledb.com/guides/resistance-after-campaign"},
      {"title": "Act Bosses 1 to 6 — RaidDex (boss damage types)", "url": "https://raiddex.com/en/path-of-exile-2/guides/act-bosses"},
      {"title": "PoE 2 Essences List — ConquestCapped", "url": "https://conquestcapped.com/guides/path-of-exile-2/essences/"},
      {"title": "Runes & Soul Cores — RaidDex", "url": "https://raiddex.com/en/path-of-exile-2/guides/runes-soul-cores"},
      {"title": "PoE 2 Trade Site guide — Mobalytics", "url": "https://mobalytics.gg/poe-2/guides/poe2-trade-site"},
     ],
    }
    k.setdefault("guideDetail", {})["resistances"] = guide

    # keep Mechanics + Beginner consistent with verified steps
    for m in k["mechanics"]:
        if m["name"] == "Resistances":
            m["numbers"] = ("Cap 75%, max 90%. Penalty by area level: Act 1 0%, Act 2 -10% (85% total), "
                            "Act 3 -20% (95%), Act 4 -30% (105%), Act 5 -40% (115%, reported), "
                            "Act 6 -50% (125%, reported), maps area 65+ -60% (135% total). "
                            "Permanent +10% each: Beira cold (Act 1), Sisters of Garukhan lightning (Act 2), "
                            "Blackjaw fire (Act 3); Act 4 tattoos +5% each. Chaos: no penalty. "
                            "Full guide: Resistances page.")
    bp = k["beginnerPath"]
    bp["gaps"] = [g.replace(
        "Acts 5-6 resistance-penalty steps are not published in 1.0 notes; endgame -60% is a 0.5 reference — verify on character sheet.",
        "Acts 5-6 resistance-penalty steps (-40%/-50%) are reported by 1.0 guides/game-data sites but not published in GGG 1.0 notes — verify on character sheet. See Resistance guide.")
        for g in bp["gaps"]]

    have = {s.get("url") for s in k["sources"]}
    for s in guide["sources"]:
        if s["url"] not in have:
            k["sources"].append({"name": s["title"], "type": "guide", "url": s["url"],
                                 "use": "Resistance guide research (2026-12-19)"})
    KJ.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")
    print("resistance guide written; sources total", len(k["sources"]))

if __name__ == "__main__":
    main()
