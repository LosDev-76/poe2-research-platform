#!/usr/bin/env python3
"""Idempotent Soul Bank Lich best-version pass (2026-12-25 research).

Run after tools/add_soul_bank_lich.py + tools/add_soul_bank_gameplay.py.
Completes the 107-point tree to 123 with 2 tree jewel sockets, fixes the
7/8 ascendancy allocation, switches the default 3rd/4th ascendancy to
Rupture the Soul / Crystalline Phylactery (Eldritch Empowerment bugged in
1.0.1 per Mobalytics DEADRABB1T Dec 21 2026), adds the jewel guide data,
and makes 1 Dark Effigy the GPU/mana default (2 = optional boss damage).
Local data edit only; regenerate with: python3 research_engine.py export
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "knowledge.json"

# Efficient 16-point completion BFS-verified from the 107-point allocation
# on GGG tree export 1.0.0 (edges are node-array indices):
#  47055 jewel (1) | Insightfulness path (3) | Rapid Recharge path (2) |
#  Lingering Whispers -> 50864 jewel (5) | Crypt Acolyte Decay path (4) |
#  Illuminated Crown (1)  = 16 -> 123 points, 2 tree jewel sockets.
ADD_NODES = [47055, 41372, 6715, 116, 22691, 17973, 36639, 32009, 36814,
             16499, 50864, 8480, 3437, 46643, 7706, 1823]

NEW_TARGETS = [
    {"name": "Jewel Socket (chaos cluster)", "id": 47055, "role": "extra",
     "note": "1 point from the chaos cluster. First tree jewel: rare Sapphire ES + chaos damage. Take in early maps only when a good jewel exists — empty socket = wasted point.",
     "why": "Jewel socket 1 of 2 on tree; campaign: skip, core chaos/ES/Whispers first."},
    {"name": "Insightfulness", "id": 116, "role": "extra",
     "note": "18% increased maximum ES, 12% mana regeneration, 6% increased Intelligence (path: 2x 10% ES + 6% mana regen).",
     "why": "ES pool + mana sustain for Soulrend cash-out."},
    {"name": "Rapid Recharge", "id": 17973, "role": "extra",
     "note": "12% ES recharge rate + 12% faster recharge start (path: 6% faster start).",
     "why": "ES back faster after boss hits; protects Eternal Life layer."},
    {"name": "Lingering Whispers", "id": 16499, "role": "extra",
     "note": "40% curse duration + 10% curse magnitude (path: 3x 20% curse duration), then the second jewel socket.",
     "why": "Despair + Temporal Chains uptime/magnitude; path ends in jewel socket 2."},
    {"name": "Jewel Socket (curse cluster)", "id": 50864, "role": "extra",
     "note": "Second tree jewel, endgame: rare Sapphire, or Prism of Belief (+1-3 Essence Drain levels, luxury, price-check live) once core gear is capped.",
     "why": "Jewel socket 2 of 2 on tree; T15 target = 2 tree jewels + Crystalline Phylactery jewel = 3 jewels total."},
    {"name": "Crypt Acolyte", "id": 7706, "role": "extra",
     "note": "Path gives 3x 17% increased Decay inflicted (51% total); notable +12% chaos resistance. Corpse-consumed damage line is NOT part of the GPU rotation — value is Decay path + chaos resistance.",
     "why": "Decay inflicted = bigger Soul Bank deposits; chaos resistance for maps."},
    {"name": "Illuminated Crown", "id": 1823, "role": "extra",
     "note": "70% increased ES from equipped helmet. Strong with Atziri's Disdain ES-from-life helmet (derived, untested exact value).",
     "why": "1-point ES boost from the helmet slot."},
]

ASC_ORDER = [
    "Soulless Form (mana regen + defence)",
    "Eternal Life (core Lich defence; stronger with Atziri's Disdain + Heavy Buffer)",
    "Rupture the Soul (trial 3 default in 1.0.1: cursed enemies 33% chance to explode for 25% max Life as chaos; Eldritch Empowerment is bugged per Mobalytics Dec 21 2026 — drains ES with random skills, do not take until fixed; test GPU temp, explosions add effects)",
    "Crystalline Phylactery (trial 4, or trial 3 if a good jewel is ready: socket a non-Unique Basic Jewel with 100% increased effect; best jewel ES + chaos damage + cast speed + mana regen; 50% more mana cost if you have no Energy Shield)",
]

JEWEL_GUIDE = {
    "title": "Jewels — 3 total at T15 (2 tree + Crystalline Phylactery)",
    "iconUrl": "https://www.poe2wiki.net/images/3/3d/Sapphire_inventory_icon.png",
    "iconSource": "PoE2 Wiki file: Sapphire inventory icon.png",
    "summary": "Campaign (Jack level 26): ZERO jewel sockets — core chaos/ES/Whispers first, an empty socket is a wasted point. Early maps: first tree socket (1 point off the chaos cluster) when a 3-4 mod Sapphire exists. T15 target: 2 tree sockets + Crystalline Phylactery doubled jewel = 3 jewels, matching poe.ninja ED Lich endgame shape. Third tree socket / Pale Sovereign's Demand / Heart of the Well = post-T15 luxury, skip.",
    "stats": [
        "1. Prefix: (12-18)% increased maximum Energy Shield — doubled in Phylactery: 24-36%",
        "2. Prefix: (8-12)% increased Chaos Damage (scales ED + Contagion + Soulrend + Decay; spell damage does not help Decay) — doubled: 16-24%",
        "3. Suffix: (2-4)% increased Cast Speed — doubled: 4-8%",
        "4. Suffix: (8-12)% increased Mana Regeneration Rate (Soulrend is the mana sink) — doubled: 16-24%; stun threshold suffix only if stuns actually kill",
        "Boss-swap only: (6-9)% increased Withered Magnitude prefix — costs the ES or chaos prefix, never on the Phylactery jewel, only if boss time is the real T15 problem",
        "Skip: ES recharge RATE does not roll on 1.0.1 Sapphires (only faster recharge start 10-15%); ES-from-focus prefix is dead on a staff build",
    ],
    "timing": [
        "Best jewel goes in Crystalline Phylactery first (100% increased effect) — spend there before a second tree socket",
        "Phylactery downside: 50% more mana cost at zero ES — exactly when Eternal Life stops protecting Life; take it only with a jewel worth doubling",
        "Prism of Belief (+1-3 Essence Drain levels, Diamond, tree socket only): late luxury after staff/amulet/resistances; ED-specific price must be checked live, generic copies were ~8.9 Divine pooled 24 Dec 2026",
        "Buy order: staff +3 chaos (33) -> Atziri's Disdain (~40) -> amulet/body/resistances -> first Sapphire -> Phylactery Sapphire -> second tree jewel",
    ],
}


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    b = next(x for x in data["builds"] if x["id"] == "soul-bank-lich")
    d = b["detail"]
    ta = d["treeAllocation"]

    # --- tree: 107 -> 123, 2 jewel sockets ---
    nodes = list(ta["nodeIds"])
    for n in ADD_NODES:
        if n not in nodes:
            nodes.append(n)
    assert len(nodes) == 123 and len(set(nodes)) == 123, len(nodes)
    ta["nodeIds"] = nodes
    ta["points"] = 123
    ta["stages"]["endgame"] = list(nodes)
    have = {t["id"]: t for t in ta["targets"]}
    for t in NEW_TARGETS:
        if t["id"] in have:
            have[t["id"]].update(t)
        else:
            ta["targets"].append(t)
    ta["source"] = ("Derived from ED Contagion Lich allocation, completed to 123/123 "
                    "with 2 tree jewel sockets (47055 chaos cluster, 50864 curse cluster) "
                    "on GGG tree export 1.0.0; jewel count cross-checked vs poe.ninja ED "
                    "Lich endgame (3 jewels incl. Crystalline Phylactery). Soul Bank exact "
                    "tree untested — attribute nodes default Intelligence.")
    ta["gaps"] = [
        "Exact Soul Bank tree untested; completed allocation is derived, test at L33/50/maps",
        "Tree data is GGG export 1.0.0 while game is 1.0.1 — recheck socket paths if GGG ships a 1.0.1 tree export",
        "Eldritch Empowerment bugged in 1.0.1 (Mobalytics Dec 21 2026): default is Rupture the Soul + Crystalline Phylactery; retest Eldritch only after a GGG fix note",
    ]

    # --- ascendancy: fix 7/8 -> 8/8, Rupture + Crystalline default ---
    ta["ascendancyNodeIds"] = [33141, 33570, 36696, 28431,
                               62797, 23352, 58751, 17788]
    ta["ascendancyPoints"] = 8
    ta["ascendancyTargets"] = [
        {"name": "Soulless Form", "id": 33570, "why": ASC_ORDER[0]},
        {"name": "Eternal Life", "id": 28431, "why": ASC_ORDER[1]},
        {"name": "Rupture the Soul", "id": 23352, "why": ASC_ORDER[2]},
        {"name": "Crystalline Phylactery", "id": 17788, "why": ASC_ORDER[3]},
    ]
    d["ascendancyOrder"] = list(ASC_ORDER)
    b["passive"] = ("Witch chaos-DoT/ES core (Raw Power, Potent Incantation, Lingering Horror, "
                    "Void, Dark Entries, Whispers of Doom, Decay notables Apostle of Decay/Necrolyte, "
                    "ES/recharge stack) completed to 123/123 with 2 tree jewel sockets + Insightfulness, "
                    "Rapid Recharge, Lingering Whispers, Crypt Acolyte, Illuminated Crown. Attribute nodes: "
                    "Intelligence default, Dex/Str only for requirements. Ascendancy Soulless Form -> "
                    "Eternal Life -> Rupture the Soul -> Crystalline Phylactery (Eldritch Empowerment "
                    "bugged in 1.0.1 per Mobalytics Dec 21 2026, not default until fixed; Crystalline: "
                    "non-Unique Basic Jewel 100% increased effect, best ES+chaos+cast speed+mana regen, "
                    "50% more mana cost if no ES). Jewels: 0 in campaign, 3 total at T15.")

    # --- jewel guide + priorities ---
    d["jewelGuide"] = JEWEL_GUIDE
    d["passivePriorities"] = [
        "Chaos core: Raw Power, Potent Incantation, Lingering Horror, Void, Dark Entries",
        "Whispers of Doom for Despair + Temporal Chains together (by Act 3; Despair activation delay doubles to ~3s — cast it early on bosses)",
        "Decay notables Apostle of Decay + Necrolyte; Wither Away + Pure Chaos",
        "ES/recharge: Pure Energy, Heavy Buffer, Melding, Dampening Shield, Patient/Enhanced Barrier, Preservation",
        "Endgame completion to 123: Insightfulness, Rapid Recharge, Lingering Whispers, Crypt Acolyte (Decay path), Illuminated Crown + 2 jewel sockets — jewels are an endgame layer, zero sockets in campaign",
        "Attribute nodes: Intelligence default; Dexterity/Strength only for support/gear requirements",
        "Spirit plan: Withering Presence 30 + Blasphemy Temporal Chains 60 = 90 (campaign gives 30/60/100); Clarity I +10 only when Spirit gear covers it; Convalescence +30 needs 120 total (amulet/body +Spirit)",
    ]
    for g in d["gearBySlot"]:
        if g["slot"] == "Jewels":
            g["priorities"] = ("Rare Sapphire: % increased maximum ES, chaos damage, cast speed, "
                               "mana regeneration (2 prefixes + 2 suffixes); Withered magnitude boss-swap only")
            g["budgetOption"] = "Cheap 3-mod Sapphire ES + chaos damage for first tree socket (early maps, not campaign)"
            g["endgameOption"] = ("Best Sapphire ES + chaos + cast speed + mana regen in Crystalline Phylactery "
                                  "(100% increased effect); 2 tree jewels + Phylactery = 3 total at T15")

    # --- Dark Effigy: 1 totem GPU/mana default, 2 optional ---
    d["rotation"][2] = ("Boss: Despair early (Whispers delay ~3s) -> Contagion -> Essence Drain -> "
                        "Dark Effigy x1 (x2 only if mana + GPU test pass; totems drain mana per shot in 1.0) "
                        "-> wait 2-3s Decay build -> Soulrend cash-out -> refresh ED, repeat.")
    d["bossingTips"][0] = ("Despair first (3s activation with Whispers), Dark Effigy x1 default boss-only, "
                           "bank Decay 2-3s, Soulrend cash-out; x2 totems = optional boss damage if mana/GPU allow")
    for g in d["gemLinks"]:
        if g["skill"] == "Dark Effigy":
            g["notes"] = ("BOSS ONLY (GPU rule — never on normal packs). Level 31. Start with ONE totem: "
                          "in 1.0 totem shots drain your mana per use and double totems double effects. "
                          "Overabundance II second totem only after mana + GPU temperature test pass.")
    boss = next(p for p in d["gameplaySteps"]["play"] if p["id"] == "boss")
    boss["steps"][2] = "Place ONE Dark Effigy near the boss, not under your feet (second totem only if mana + GPU test pass)."
    boss["rule"] = ("Dark Effigy is boss-only (GPU rule), 1 totem default — totem shots drain mana in 1.0. "
                    "Dodge while the DoT ticks — never stand still to cast extra skills.")
    if "Dark Effigy" in d["skillBar"].get("rotation", ["", "", ""])[2]:
        d["skillBar"]["rotation"][2] = ("Boss: Despair (T) early -> Contagion -> ED -> Dark Effigy x1 (R) "
                                        "-> wait 2-3s -> Soulrend (E) -> refresh ED.")
    for s in d["stepByStepGuide"]:
        s["rotation"] = s["rotation"].replace("Dark Effigy x2", "Dark Effigy x1 (x2 optional)")
        s["ascendancy"] = (s["ascendancy"]
                           .replace("3rd trial: Eldritch Empowerment (sacrifice 5% max ES per spell for 30% more damage, does not interrupt recharge) if ES pool/recharge ready; otherwise Crystalline Phylactery 3rd and Eldritch 4th.",
                                    "3rd trial: Rupture the Soul (Eldritch Empowerment bugged in 1.0.1, not default); Crystalline Phylactery 3rd instead if a good jewel is ready.")
                           .replace("4th ascendancy when ready: Crystalline Phylactery (basic jewel 100% increased effect; best jewel ES + chaos damage + cast speed; 50% more mana cost if no ES; Rupture the Soul temporary if no good jewel).",
                                    "4th ascendancy: Crystalline Phylactery (non-Unique Basic Jewel 100% increased effect; best jewel ES + chaos + cast speed + mana regen; 50% more mana cost if no ES) — or Rupture the Soul if Crystalline was taken 3rd.")
                           .replace("Eldritch Empowerment + Crystalline Phylactery online once ES pool/recharge and jewel are ready.",
                                    "Rupture the Soul + Crystalline Phylactery online; Eldritch Empowerment only if a GGG fix is verified and ES sustains the 5% sacrifice."))
    for e in d["gameplaySteps"]["early"]:
        e["check"] = [c.replace("Eldritch Empowerment third if ES/recharge ready, Crystalline Phylactery fourth.",
                                "Rupture the Soul third (Eldritch bugged in 1.0.1), Crystalline Phylactery fourth with a good jewel.")
                      for c in e.get("check", [])]

    # --- budget / endgame / gaps / sources ---
    d["budgetUpgrades"] = [
        "1. Rending Staff +3 chaos levels at 33 (item level 36+ for +3; +4 needs ilvl 55+, +5 ilvl 78+)",
        "2. Atziri's Disdain 13-15% Life-as-ES roll ~40 (req 40/58 Int)",
        "3. Amulet +2 spell/chaos levels (T15: +3 all Spell Skills ilvl 75+, Solar Amulet if Spirit short)",
        "4. High-ES body + 25-30% MS boots; elemental 75/75/75 in maps, chaos 40%+ then toward 75%",
        "5. Rings fix resistances/mana, then gloves/belt; first Sapphire jewel early maps",
        "6. Best Sapphire into Crystalline Phylactery, then second tree jewel (3 jewels total at T15)",
    ]
    d["endgameScaling"] = [
        "Chaos spell levels (staff + amulet) main axis; +4 staff ilvl 55+, +5 ilvl 78+",
        "Chaos damage > Withered magnitude > Decay inflicted > curse magnitude > cast speed (chaos scales Decay, spell damage does not)",
        "ES pool + recharge enables Derange safely; Eldritch Empowerment only after bug fix verified",
        "Jewels: 2 tree sockets + Crystalline Phylactery doubled Sapphire = 3 total; Prism of Belief late luxury",
        "Dense maps best content; boss speed from Decay timing (untested exact DPS)",
    ]
    gaps = [g for g in d["gaps"] if "Tree reused" not in g]
    for g in [
        "Tree completed 107 -> 123 with 2 jewel sockets (derived pathing on GGG 1.0.0 export); exact Soul Bank tree still untested",
        "Eldritch Empowerment bug fix not confirmed in 1.0.1 — Rupture the Soul default until GGG note or in-game ES test",
        "Dark Effigy exact mana drain per shot unverified — 1 totem default, add second only after mana/GPU test",
        "Jewel prices volatile (Prism of Belief ED copy especially) — screenshot listing before paying",
    ]:
        if g not in gaps:
            gaps.append(g)
    d["gaps"] = gaps
    urls = {s["url"] for s in d["sources"]}
    for s in [
        {"creator": "PoE2DB", "title": "Crystalline Phylactery — PoE2DB",
         "url": "https://poe2db.tw/us/Crystalline_Phylactery"},
        {"creator": "poe.ninja", "title": "ED Lich endgame jewel shape (3 Base Jewels, Conquerors of Wraeclast)",
         "url": "https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/AcrePOE-2403/AcreCoW"},
    ]:
        if s["url"] not in urls:
            d["sources"].append(s)
        if s["url"] not in b["sources"]:
            b["sources"].append(s["url"])

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("Soul Bank best pass applied: 123 points, 2 tree jewel sockets, "
          "ascendancy 8/8 Rupture+Crystalline, jewelGuide added.")


if __name__ == "__main__":
    main()
