#!/usr/bin/env python3
"""Mapping guide for Jack lvl76 Radiance Shaman Tier1, Maraketh, relax/GPU-safe. Research 2026-12-27."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data/knowledge.json"
d = json.loads(P.read_text())

M = {
 "title": "Mapping Guide — Tier 1 to Tier 15 (Radiance Shaman)",
 "intro": "For level 76 Radiance Shaman still on Tier 1 Waystones, Maraketh faction, relax and GPU-safe, few buttons. You are 11 levels over Tier 1 (area level 65): climb fast, do not farm Tier 1, do not juice low tiers.",
 "checklist": [
  "Resistances first: fire 75 / cold 75 / lightning 75 in maps (-60 penalty). Chaos 40-50% by Tier 6, near 75% by Tier 11. Last check cold 59 / chaos 0 was Dec 24 — recheck character sheet before climbing past Tier 6.",
  "Highest Waystone only on Powerful Map Boss node (skull icon). Low Waystone on travel nodes. Boss-rush: kill boss, leave, do not full-clear low tiers.",
  "Hilda camp south-west first: Mighty Prey = 25% chance normal boss becomes Powerful Boss.",
  "Doryani shop every level-up: sells Waystone one tier below highest completed, up to Tier 14, stock refreshes on level.",
  "Stay Maraketh: 37/100 castles on Dec 27 = +37% item rarity in maps free. Switching loses all stronghold buildings."
 ],
 "tiers": [
  {"tier":"Tier 1-5","area":"65-69","roll":"Transmutation + Augmentation (2 modifiers, 4 revives, 1 tablet slot)","goal":"Boss-rush Powerful Bosses, first Precursor Tower, reveal Fortress. Speed over loot."},
  {"tier":"Tier 6-10","area":"70-74","roll":"Alchemy (4 modifiers, 2 revives, 2 tablet slots) once cold capped","goal":"Gateway nodes work at area 70+. Chaos 40-50%. Irradiated/Overseer tablets drop."},
  {"tier":"Tier 11","area":"75","roll":"Alchemy 4 modifiers, 2 tablets","goal":"FARM HERE. Item level 75 gear, near-max rolls. Bank 10+ Tier 11 before pushing."},
  {"tier":"Tier 12-14","area":"76-78","roll":"Alchemy + at most 1 Exalted (5 modifiers, 1 revive)","goal":"Only after 5x Tier 11 deathless, chaos 50%+."},
  {"tier":"Tier 15","area":"79","roll":"6 modifiers = 3 tablet slots, 0 revives — only deathless","goal":"Endgame juice. Tier 16 only Vaal-corrupt Tier 15, bank 10-15 first."}
 ],
 "sustain": [
  "Powerful Map Boss drops Waystone one tier higher. Regular boss drops same tier. Spend highest stone on Powerful Boss node only.",
  "Reforge: 3 Waystones same tier + same rarity at Reforging Bench = 1 Waystone next tier, random modifiers. Reforge surplus only, keep buffer. Tier 1 to Tier 13 by reforge needs huge amount — climb by boss drops.",
  "Every Waystone modifier adds Waystone drop chance. Never run white Waystone except story quest.",
  "Atlas sustain nodes stack to 65% increased Waystones from bosses: 3x Eons 10% each + Adaptive Biology 10% + Mutating Monsters 10% + Environment of the Exceptional 15%.",
  "Overseer Tablet forces Powerful Boss on a normal node — best climbing tablet. Irradiated Tablet +1 area level, does NOT raise Waystone drop tier."
 ],
 "revives": [
  {"mods":"0-1","revives":"5 revives, 6 attempts","tablets":"1 slot"},
  {"mods":"2","revives":"4 revives","tablets":"1 slot"},
  {"mods":"3","revives":"3 revives","tablets":"2 slots"},
  {"mods":"4","revives":"2 revives","tablets":"2 slots"},
  {"mods":"5","revives":"1 revive","tablets":"2 slots"},
  {"mods":"6+","revives":"0 revives — first death ends map","tablets":"3 slots"}
 ],
 "danger": [
  {"mod":"Less maximum Player Resistances","verdict":"REROLL always","why":"75% cap drops to 65-67%, about 32-40% more elemental damage taken. Worst modifier."},
  {"mod":"Monster Damage Penetrates Elemental Resistances","verdict":"REROLL","why":"Goes through capped resistances. Deadly with extra elemental damage or Elemental Weakness curse."},
  {"mod":"Periodically Cursed with Elemental Weakness","verdict":"REROLL until overcapped","why":"Lowers resistances. Overcap above 75% absorbs it first — cold/lightning not overcapped yet."},
  {"mod":"Extra Cold / Extra Chaos damage","verdict":"REROLL on push tier","why":"Hits cold/chaos holes. Extra Fire alone is least bad, fire capped."},
  {"mod":"Monster Critical Chance + Critical Damage","verdict":"REROLL push, careful farm","why":"One crit spike kills walk-in aura build."},
  {"mod":"Shocked Ground","verdict":"REROLL push","why":"Standing in it increases all damage taken. Radiance stands near packs."},
  {"mod":"Monster Elemental Resistances +20-40%","verdict":"CAREFUL","why":"Main Radiance slow-down. Reroll if combined with less curse effect / monster life — boss takes too long."},
  {"mod":"Less effect of Curses","verdict":"CAREFUL","why":"Weakens Elemental Weakness on boss, slower ignite kill."},
  {"mod":"Less Recovery / reduced Flask Charges","verdict":"CAREFUL","why":"Guard, life recovery, flask pressure while standing in aura range."},
  {"mod":"Armoured / Evasive monsters, reduced Extra Damage from Crits","verdict":"FREE for Radiance","why":"Radiance ignite damage over time does not care about armour, evasion, or crit. Best modifiers to accept."}
 ],
 "tablets": [
  {"name":"Overseer Tablet","rank":"1 — climbing","why":"No extra packs. Boss becomes Powerful, drops +1 tier Waystone. Suffix of Pathways = boss Waystones.","downside":"Harder boss. Drops area 70+ after Eons of Domination."},
  {"name":"Irradiated Tablet","rank":"1 — farming","why":"No encounter, +1 area level, higher item level.","downside":"Does not raise Waystone tier. Extra copies do not stack level."},
  {"name":"Expedition Tablet","rank":"2 — relax farm","why":"Self-paced, no timer, choose explosion chain, chest loot. Best league mechanic relax/GPU.","downside":"Use 1-2 copies. Third copy = second Expedition, long map."},
  {"name":"Ritual Tablet","rank":"3","why":"Confined circle, Radiance damage over time suits it, Omens.","downside":"Dense revived packs. Tablet valuable to sell."},
  {"name":"Abyss Tablet","rank":"4","why":"Desecrated crafting.","downside":"Backtracking, density, extra area."},
  {"name":"Breach / Delirium Tablet","rank":"AVOID / SELL","why":"Timer, dense swarm, fog scaling. Worst relax/GPU. Selling funds many Expedition/Overseer tablets.","downside":"Do not stack with Pack Size."}
 ],
 "atlasOrder": [
  "Phase A first points: Shrines path Scattered Relics + Seasonal Blessing (buffs, no dense packs) to Eons of Contamination (110% magic monsters, 10% Waystones, Irradiated Tablets).",
  "Eons of Domination (20% boss rarity, 10% Waystones, Overseer Tablets from Powerful Bosses). Fellow Outcasts Rogue Exiles / Serle's Legacy Summoning Circles help tier climb, low density.",
  "Eons of Escalation last of three Eons: 75% rare monsters, 1 rare duplicated, 10% Waystones — more loot, more danger.",
  "Phase B after Gateway, area 70+ Tier 6+: Adaptive Biology, test, then Mutating Monsters. Each +1 rare modifier, +10% Waystones, +10% tablets. Biggest loot and danger jump.",
  "Choice nodes take Rarity first. Pack Size only if GPU fine. Monster Effectiveness only when Tier 15 rares die in seconds — Effectiveness is danger, not free loot.",
  "Phase C after Burning Monolith, area 75+ Tier 11+: Environment of the Exceptional (15% Waystones, Rare tablets +1 modifier, Exceptional items), Spires of the Precursors, biome masteries non-Effectiveness.",
  "Core tree 75 points total, fills completely, allocated points cannot be refunded in most guides — order matters, final tree same. Points from Fortress icon maps + quests, plain maps give 0.",
  "Atlas Master: Hilda Mighty Prey while climbing. Doryani Stitch the Flesh +1 revive when running 5-6 modifier Waystones. Switch free before map."
 ],
 "faction": [
  "Maraketh Desert Rampart chosen. Dec 27 snapshot 37/100 castles = +37% item rarity in maps for all Maraketh members, free, no siege needed. Ezomyte 34, Karui 29. Counts flip daily, do not switch chasing leader.",
  "Personal castle holder gets extra +25% rarity, but defending against server is not relax. Skip personal holding.",
  "Hunting Grounds near held castles: prefer Bloodbound Rogues, Feeder, Shrines modifiers. Avoid Bloodbound Invasion +25 packs, Scouts +15 packs, Crimson Wildwood — density/GPU.",
  "Stronghold: cheap troop buildings first, Trading Posts later (+70% all troop production total). Commanders clear spare low Waystone maps in real time/offline — true relax farm.",
  "Battles are placement puzzle, not relax mapping. Do storyline/treasury only. Retry restores army, losing does not delete troops.",
  "Bloodvial/Forgemark: save for item level 75+ gear worn 10-20 levels. One reforge per item ever, marked modifiers become Fractured locked. Sell early Bloodvials, buy resistances first.",
  "Switching faction loses every stronghold building, about 8 hour cooldown reported. Switch only for friends or Maraketh collapse below about 20 castles sustained."
 ],
 "juice": [
  "When juice: Tier 11 deathless, cold/lightning capped, chaos 40%+, Atlas sustain nodes taken, 5-modifier maps safe. Then 2 tablets same mechanic + one league tree.",
  "Loot priority: Monster Rarity and Monster Effectiveness pay most, Item Rarity next, Pack Size last for GPU — more bodies, more heat, Radiance already clears packs.",
  "Gear rarity sweet spot 100-150%. Do not sacrifice resistances for rarity above 150%. Castle + Waystone + tablet area rarity multiplies on top.",
  "Death cost: 10% experience from area level 65+, revive consumed, boss resets full life. Die twice same tier/modifier = drop one tier, reroll that modifier type.",
  "GPU rule: skip Breach, Delirium, Abyss stacking. Expedition, Ritual single, Overseer, Irradiated, Essence, Shrines are relax. Kill boss first, mechanic after or skip."
 ],
 "gaps": [
  "Castle counts change hourly; Dec 27 37/34/29 snapshot will move.",
  "Atlas refund and Arbiter repeat points conflict across guides — treat allocation permanent, order only.",
  "Regular boss +1 tier claim in some guides conflicts Mobalytics/Game8 Powerful Boss only rule — trust skull icon, verify from own drops.",
  "Reflect modifier absent current 32-modifier Waystone pool, present old data — reroll only if tooltip shows it.",
  "Tablet prices Dec 25 snapshot volatile, recheck trade before buy/sell.",
  "Current resistances after Dec 24 check unconfirmed — recheck sheet before Tier 6+."
 ],
 "sources": [
  {"creator":"Mobalytics Asmodeus (Dec 2026)","title":"Endgame progression — boss rush, Doryani, Tier 11 farm","url":"https://mobalytics.gg/poe-2/guides/endgame-progression-asmodeus"},
  {"creator":"Mobalytics (Dec 9 2026)","title":"Tablets guide — slots by modifiers","url":"https://mobalytics.gg/poe-2/guides/towers-and-tablets"},
  {"creator":"RaidDex (Dec 26 2026)","title":"Atlas passive tree order","url":"https://raiddex.com/en/path-of-exile-2/guides/atlas-passive-tree"},
  {"creator":"PoExile / Zizaran tips (Dec 12 2026)","title":"Atlas tips checked 1.0","url":"https://poexile.com/news/2026-12-12-maxroll-atlas-tips/"},
  {"creator":"poe2wiki","title":"Waystone tiers and revives","url":"https://www.poe2wiki.net/wiki/Waystone"},
  {"creator":"Gamesteed (Dec 2026)","title":"Waystone modifiers dangerous list","url":"https://www.gamesteed.org/guide/path-of-exile-2-waystone-modifiers-guide"},
  {"creator":"WGE (Dec 25 2026)","title":"Precursor Tablets crafting, prices","url":"https://worstguidesever.com/poe2-precursor-tablet-crafting-guide/"},
  {"creator":"PoEGuru (Dec 27 2026)","title":"Faction castle counts","url":"https://poeguru.com/factions"},
  {"creator":"poe2db","title":"Version 1.0.1 notes","url":"https://poe2db.tw/Version_1.0.1"}
 ]
}
d.setdefault("guideDetail", {})["mapping"] = M
P.write_text(json.dumps(d, indent=1, ensure_ascii=False))

# draft markdown
out = ["# Mapping Guide — Tier 1 to Tier 15 (Radiance Shaman)", "", M["intro"], "", "## Checklist first"]
out += [f"- {x}" for x in M["checklist"]]
out += ["", "## Tier climb", "", "| Tier | Area | Roll | Goal |", "|---|---|---|---|"]
out += [f"| {t['tier']} | {t['area']} | {t['roll']} | {t['goal']} |" for t in M["tiers"]]
for title, key in [("Waystone sustain","sustain"),("Atlas tree order","atlasOrder"),("Maraketh faction castles","faction"),("When to juice / deaths / GPU","juice")]:
    out += ["", f"## {title}"] + [f"- {x}" for x in M[key]]
out += ["", "## Revives and tablet slots", "", "| Modifiers | Revives | Tablets |", "|---|---|---|"]
out += [f"| {r['mods']} | {r['revives']} | {r['tablets']} |" for r in M["revives"]]
out += ["", "## Dangerous modifiers for Radiance", "", "| Modifier | Verdict | Why |", "|---|---|---|"]
out += [f"| {r['mod']} | {r['verdict']} | {r['why']} |" for r in M["danger"]]
out += ["", "## Tablets relax ranking", "", "| Tablet | Rank | Why | Downside |", "|---|---|---|---|"]
out += [f"| {r['name']} | {r['rank']} | {r['why']} | {r['downside']} |" for r in M["tablets"]]
out += ["", "## Conflicts / gaps"] + [f"- {x}" for x in M["gaps"]]
out += ["", "## Sources"] + [f"- {s['creator']}: [{s['title']}]({s['url']})" for s in M["sources"]]
(ROOT / "mapping-guide-draft.md").write_text("\n".join(out) + "\n")
print("mapping guide data + draft written")
