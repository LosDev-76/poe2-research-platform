#!/usr/bin/env python3
"""Original Solar Furnace Shaman variant. Idempotent.
Researched 2026-12-22: Mathil Dec19/poe.ninja, Ham_CoW poe.ninja lvl98,
ExFluent Dec20, KallTorak Dec21. Mix is ORIGINAL + UNTESTED, labelled.
Boss idea: pre-fuel Incinerate (KallTorak: Flameblast weaker on bosses)
+ Living Bomb seed/infusion (Mathil) + Frost Bomb exposure + self-cast
Elemental Weakness (curse AND fuel) + Blazing Glare blind faster ignites,
while Radiance clears. Not a copy of any author build."""
import copy, json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
DATA=ROOT/"data/knowledge.json"
def main():
    k=json.loads(DATA.read_text(encoding="utf-8"))
    base=copy.deepcopy(next(b for b in k["builds"] if b["id"]=="radiance-shaman"))
    b=base; d=b["detail"]
    b.update(id="solar-furnace-shaman",name="Solar Furnace Shaman (Original)",
      tier="A",difficulty="Medium",budget="Medium",mainSkill="Radiance + Incinerate",
      mapping=5,bossing=4,confidence="low",
      creator="Original mix — Mathil/Ham_CoW/ExFluent/KallTorak research",
      kind="ai-analysis",
      summary="PROVEN-components variant (exact mix untested): Radiance walking clear (Mathil) + pre-fuelled Incinerate boss channel (KallTorak: stronger boss than Flameblast) + Living Bomb seed (Mathil) + Frost Bomb exposure + self-cast Elemental Weakness that also fills Incinerate fuel. Boss method proven by KallTorak lvl97; exact Shaman mix untested.",
      strengths=["Boss: Incinerate pre-fuelled before channel, no ramp downtime","Three layers on boss: Radiance + Incinerate ground ignite + Living Bomb explosion","Same cheap level-16 Radiance clear start"],
      weaknesses=["UNTESTED original mix — boss speed is theory from sourced mechanics, not a played result","Channel = stand still; mobile bosses/stuns break Incinerate (Flameblast fallback)","More buttons than Mathil one-button version"],
      skills=["Radiance","Incinerate","Living Bomb","Frost Bomb","Elemental Weakness","Blazing Glare","Contagion"],
      supports="Radiance endgame: Scouring Flame (or Searing Flame III), Ignite III, Swift Affliction II, Fire Attunement, Fire Mastery. Candlemaker's Incinerate (16-30): Burgeon I, Ignite I, Searing Flame I, Considered Casting. Incinerate gem (31+): Burgeon II, Searing Flame III, Ignite III, Considered Casting, Fire Mastery. Never Elemental Focus on ignite links. (Early/late tiers: tools/fix_incinerate_supports.py)",
      passive="Same derived Druid spell-start tree as Radiance Shaman: core fire/ignite/Light Radius first (hide extra), full 123 unhide later. Intelligence main, 25 Dexterity helmet.",
      tags=["ignite","original","untested","bossing","light radius","incinerate"],
      verification="Original synthesis researched 2026-12-22 from Mathil Dec19 + poe.ninja snapshot, Ham_CoW poe.ninja lvl98 (Radiance 768k DoT endgame), ExFluent Dec20, KallTorak Dec21 (Incinerate fuel, Flameblast weaker boss). No author plays this exact mix; labelled untested.")
    b["sources"]=b["sources"]+["https://mobalytics.gg/poe-2/builds/radiant-grief-righteous-fire-ritualist",
      "https://poe.ninja/poe2/builds/streamers/character/Mathil-3128/elmoFireRF",
      "https://lockit.gg/poe2/wiki/gem/incinerate/"]
    d.update(basis="original-derived",confidence="low",
      verification=b["verification"])
    d["sources"]=d["sources"]+[
      {"creator":"KallTorak (Dec 21 2026)","title":"Radiant Grief Ritualist — Incinerate fuel boss method","url":"https://mobalytics.gg/poe-2/builds/radiant-grief-righteous-fire-ritualist"},
      {"creator":"Mathil poe.ninja snapshot","title":"elmoFireRF Shaman — Living Bomb/Frost Bomb layers","url":"https://poe.ninja/poe2/builds/streamers/character/Mathil-3128/elmoFireRF"},
      {"creator":"Game data 1.0.0.2.4 (Dec 21 2026)","title":"Incinerate gem: tier 9, level 31, 57 Int, fuel 5s cap","url":"https://lockit.gg/poe2/wiki/gem/incinerate/"}]
    d["leveling"]=[
      "Levels 1-15: Entangle + Contagion clear, Frost Bomb bosses, Living Bomb seed on rares (tier 3, early). Save for Radiant Grief.",
      "Level 16: Radiant Grief (25 Dex) Radiance ON walk clear. Candlemaker gloves Incinerate bosses Act 2.",
      "Level 31: cut real Incinerate gem (tier 9, 57 Int) — boss main from here, do NOT swap to Flameblast at 53 unless Incinerate crashes/mobile boss. Pre-fuel: cast Elemental Weakness 2-3x (curse + mana spent = fuel, cap 5s) before channel.",
      "Acts 4-6: Solerai's Radiance belt blind, Light Radius rings ilvl30+, life/resistances cap. Attributes Intelligence main, Dex 25 helmet only.",
      "Maps: Fireflower/Runeseeker's Call only with self-ignite defence (76-77%+ max fire res, armour, recovery) — same warning as Radiance Shaman."]
    d["rotation"]=[
      "Packs: Radiance ON, walk. Contagion only dense packs.",
      "Boss: Frost Bomb under boss -> Living Bomb seed on boss -> Elemental Weakness x2-3 (fills Incinerate fuel + curse) -> stay in Radiance range, take a hit for Blazing Glare blind if safe -> channel Incinerate full fuel, release to dodge, re-fuel with curse/Frost Bomb.",
      "Why faster (theory): fuel pre-loaded = full-strength channel immediately; Living Bomb explodes from your damage and drops infusion remnant for Incinerate ignited ground; blind makes ignites burn faster; exposure+curse lower fire resistance. Layers, not one ignite.",
      "Fallback: Flameblast + Solar Orb (Mathil) if boss too mobile or Incinerate crashes (KallTorak reported crashes for some players)."]
    d["bossingTips"]=[
      "Incinerate gem level 31/57 Int, fuel cap 5 seconds, cannot gain fuel while channelling — pre-fuel is the whole trick.",
      "Unwavering Stance / stun protection helps channel not break (KallTorak).",
      "Ham_CoW endgame proof ceiling: Radiance 27 = 768k DoT lvl98 with expensive gear — do not expect that on budget."]
    d["gaps"]=[
      "ORIGINAL UNTESTED: nobody published this exact mix; boss-speed claim is mechanics theory, verify in game before spending big.",
      "Spirit budget for Blasphemy/Withering Presence not used here — self-cast curse chosen for fuel; if Spirit allows, test later.",
      "Tree copied derived Radiance core/full 123 (same scaling); MoM endgame (Mathil/Ham) optional respec, not in tree.",
      "Prices volatile Dec 21-22 snapshot; check trade."]
    d["gemLinks"]=[
      {"skill":"Radiance","supports":["Scouring Flame","Ignite III","Swift Affliction II","Fire Attunement","Fire Mastery"],"notes":"Granted Radiant Grief. Ham/Mathil endgame supports. Never Elemental Focus."},
      {"skill":"Candlemaker's Incinerate (16-30)","supports":["Burgeon I","Ignite I","Searing Flame I","Considered Casting"],"notes":"Early boss channel from gloves. No bare 'Burgeon' gem; III tiers come area 45/55."},
      {"skill":"Incinerate (real gem 31+)","supports":["Burgeon II","Searing Flame III","Ignite III","Considered Casting","Fire Mastery"],"notes":"KallTorak link + Fire Mastery 5th. Real gem level 31/57 Int, pre-fuel Elemental Weakness. Fire Exposure belongs in Blazing Glare, not here."},
      {"skill":"Living Bomb","supports":["Overabundance II","Rapid Casting II","Considered Casting"],"notes":"Mathil layer: seed explodes, infusion remnant for Incinerate ground."},
      {"skill":"Frost Bomb","supports":["Potent Exposure","Rapid Casting II"],"notes":"Exposure under boss."},
      {"skill":"Elemental Weakness","supports":["Heightened Curse","Unleash"],"notes":"Self-cast: curse + mana spent fills Incinerate fuel (KallTorak)."},
      {"skill":"Blazing Glare","supports":["Blinding Potency","Cooldown Recovery II"],"notes":"Granted Solerai's belt. Blind = ignites burn faster."},
      {"skill":"Contagion","supports":[],"notes":"Pack spread, optional."}]
    # gem pick order: insert Incinerate/Living Bomb emphasis
    d["gemPickOrderBasis"]="derived"; d["gemPickOrderConfidence"]="low"
    d["gemPickOrderGaps"]=["Original untested order derived from sourced unlocks: Radiance 16, Incinerate 31/57Int."]
    if d.get("treeAllocation"):
        d["treeAllocation"]["source"]="Original variant: same derived Radiance core/full 123 tree (fire/ignite/Light Radius), Druid spell start 50084. Core hide/unhide toggle works. Untested."
        d["treeAllocation"]["confidence"]="low"
    k["builds"]=[x for x in k["builds"] if x["id"]!=b["id"]]+[b]
    DATA.write_text(json.dumps(k,indent=1,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"solar-furnace-shaman: {len(k['builds'])} builds")
if __name__=="__main__": main()
