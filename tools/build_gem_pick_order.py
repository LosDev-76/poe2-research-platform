#!/usr/bin/env python3
"""Add detail.gemPickOrder to every build in data/knowledge.json.

Order is taken from each build's researched leveling steps / gem links
(detail.leveling, detail.gemLinks). Basis per build:
  sourced = a primary guide publishes the leveling gem order (steps below
            follow it; support tier upgrades follow the generic uncut-gem
            drop schedule)
  derived = order assembled from the build's gem links + tier unlocks;
            exact guide order not published / build is partial.
Unverified unlock tiers are written as "when available", never invented.
Gem-system facts (1.0): skill tiers I/III/V/VII/IX/XI/XIII at char
1/6/14/22/31/41/52; spirit tiers IV/VIII/XIV at char 10/26/58; uncut
support levels 1-5 drop from area 1/16/33/45/55; Lesser/Greater/Perfect
Jeweller's Orb -> 3/4/5 slots, drop area 25/45/65; gems level only via a
higher uncut gem; Hooded One reshapes cut -> uncut for gold.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "knowledge.json"


def S(when, pick, why, for_skill=None):
    return ("skill", when, pick, why, for_skill)


def SP(when, pick, why, for_skill=None):
    return ("spirit", when, pick, why, for_skill)


def SUP(when, pick, why, for_skill):
    return ("support", when, pick, why, for_skill)


def J(when, pick, why, for_skill):
    return ("jeweller", when, pick, why, for_skill)


LEVEL_RULE = "Gems do not level from combat — spend higher uncut gems here first."


def jewellers(main, second=None, third=None):
    steps = [J("Area 25+", "Lesser Jeweller's Orb → 3rd slot",
               "First extra socket goes to the main skill.", main),
             J("Area 45+", "Greater Jeweller's Orb → 4th slot",
               "Main skill again before spreading sockets.", main)]
    if second:
        steps.append(J("Next Lesser/Greater orb", "Extra slot",
                       "Then widen the second damage skill.", second))
    steps.append(J("Area 65+", "Perfect Jeweller's Orb → 5th slot",
                   "Finish the main link first.", main))
    if third:
        steps.append(J("Spare orbs", "Extra slots",
                       "Utility links last.", third))
    return steps


# build id -> (basis, confidence, gaps, steps)
# Synced 2026-12-20 to data/knowledge.json: the 2026-12-19 mismatch audit
# hand-edited gemPickOrder in knowledge.json, leaving this script stale —
# rerunning it would have regressed 18 builds. This file is the source of
# truth again; rerunning it must be idempotent except for intended edits.
ORDERS = {
"crossbow-tactician": ("sourced", "medium-high",
 ["Cold Exposure timing (~level 45) is guide-reported; Efficiency II swap if mana-starved.", "Optional Galvanic/Stormblast lightning variant has links but no pick-order branch (Fork is never picked) — treat as unverified variant, not a setup to follow step by step."],
 [
  S("Level 1 · tier I", "Permafrost Bolts", "Main skill — cut this first; freezes packs."),
  S("Level 1 · tier I", "Fragmentation Rounds", "Shatter skill; only fire into frozen enemies."),
  S("Level 1 · tier I", "Frost Bomb", "Exposure for rares and bosses; Intelligence/spell tab in gemcutting."),
  SUP("First uncut supports", "Elemental Armament I, then Ice Bite I", "First two supports, in this order.", "Permafrost Bolts"),
  SUP("Next uncut supports", "Elemental Armament I, then Concentrated Area", "Shatter damage.", "Fragmentation Rounds"),
  SP("Char 10 · spirit tier IV", "Herald of Ice", "30 Spirit; shattered enemies explode into neighbours. Leave unsupported early."),
  S("Char 22 · tier VII", "Freezing Mark", "Boss freeze help."),
  SP("Char 26 · spirit tier VIII", "Shard Scavenger", "30 Spirit — needs the Act 3 skull for 60 total with Herald of Ice. Consuming freeze refills the magazine."),
  SUP("After 1st ascendancy", "Bidding I, then Cold Attunement", "Supporting Fire comes from Unleash Hell! (ascendancy, not a gem pick).", "Supporting Fire"),
  SUP("~Level 45", "Cold Exposure (3rd support)", "Now triggers on freeze. Mana-starved? Efficiency II instead; Frost Bomb still exposes.", "Permafrost Bolts"),
  SP("Acts 4–6, after A Solid Plan", "Wind Dancer, then Herald of Ash", "Reservation halved by ascendancy, so layer both."),
  SP("Level 58+ · spirit tier XIV", "Eternal Rage", "50 Spirit, only if reservation allows."),
  S("Every higher uncut skill gem", "Level Permafrost Bolts, then Fragmentation Rounds", "Gems do not level from combat — spend higher uncut gems here first."),
  SUP("Uncut support L3–L5 drops", "Upgrade to tier II/III versions", "Save level 4–5 uncut supports for Permafrost/Fragmentation.", "Permafrost Bolts"),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Permafrost Bolts"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Permafrost Bolts"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Fragmentation Rounds"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Permafrost Bolts"),
 ]),

"trap-infiltrator": ("derived", "medium",
 ["Guide order conflicts (ascendancy first pick); support links are level-78 snapshots, not a leveling order.", "Exact unlock tiers for trap skills unverified — written as when available."],
 [
  S("Level 1 · starting weapon", "Shrapnel Trap", "Free on trap weapons; impale applicator."),
  S("Act 1, when available", "Freezing Trap", "First crafted skill per guide plan; freeze first."),
  S("Act 1, when available", "Concussive Trap", "Shatter payoff on frozen enemies."),
  SUP("First uncut supports", "Ice Bite", "Freeze payoff support.", "Freezing Trap"),
  S("Act 2 trial", "Dart Traps (ascendancy)", "From Target: The Lord's Labyrinth — or Expert Planning first; guides disagree, pick one."),
  SUP("Uncut support L2+", "Chain I, then Ricochet II, then Fork (or Excision per other snapshot — pick one)", "Darts extract impales across packs.", "Dart Traps"),
  S("Level 41", "Null Trap", "Chaos explosion; pack clear opens here."),
  SUP("When available", "Chaos Attunement", "Null Trap link per guide summary.", "Null Trap"),
  S("Level 52+ · do not rush", "Cluster Trap", "Mana-hungry; guides swap at 58–78 or after 3rd ascendancy."),
  SUP("Uncut support L3+", "Brutality II, Heft, Rearm II, Concentrated Area, Close Combat II (5th, level 84 record)", "Endgame Cluster link, in this priority.", "Cluster Trap"),
  SUP("Late campaign", "Living Lightning II", "Only with lightning damage on gear.", "Dart Traps"),
  S("Every higher uncut skill gem", "Level your current main trap first", "Gems do not level from combat — spend higher uncut gems here first. Do not level Cluster Trap before you swap to it."),
  J("Save for Cluster swap (58-78), orb drops area 25+", "Lesser Jeweller's Orb → 3rd slot", "Cluster Trap unlocks at 52 and swaps in at 58-78 — save the orb, or spend it on your current main trap and re-spend later.", "Cluster Trap (after swap)"),
  J("Save for Cluster swap (58-78), orb drops area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Cluster Trap (after swap)"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Dart Traps"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Cluster Trap (after swap)"),
 ]),

"chayula-chaos": ("sourced", "medium",
 ["Toxic Growth unlock reported level 12 and 14 — verify in game.", "Act 1 slow without a bow; Lightning Arrow route to Act 4 is the reported alternative.", "Ghost Dance/Wind Dancer are named as defensive layers but have no link, pick step or Spirit budget (30 Spirit each) — add only with Spirit gear beyond Plague Bearer + Herald of Plague."],
 [
  S("Level 1 · save a tier I gem", "Poisonburst Arrow", "Main skill; Monk starts with quarterstaff until a bow drops."),
  SUP("First uncut supports", "Escalating Poison (Bursting Plague is tier 2, area 16+ — add it then)", "Poison chain first.", "Poisonburst Arrow"),
  S("Char 6 · tier III", "Vine Arrow", "Plant slows and takes poison under bosses."),
  SUP("Next uncut supports", "Swift Affliction I (Deliberation is tier 3, area 33+ — add it then)", "Vine Arrow link.", "Vine Arrow"),
  S("Level 10", "Plague Bearer", "Stores poison damage; release near max."),
  SUP("Next uncut supports", "Magnified Area I (Chaos Mastery is tier 5, area 55+ — add it then)", "Plague Bearer link.", "Plague Bearer"),
  S("Level 14 (one guide: 12)", "Toxic Growth", "Single-target core; poison the pustules with Poisonburst Arrow."),
  SUP("Next uncut supports", "Concentrated Area, then Escalating Poison", "More area damage per pustule burst.", "Toxic Growth"),
  S("Char 22 · tier VII", "Gas Arrow", "Boss setup cloud."),
  SUP("Uncut support L2+", "Deadly Poison I, then Persistent Ground I", "Gas Arrow link.", "Gas Arrow"),
  SP("Level 26+ · spirit tier VIII", "Herald of Plague", "Spreads poison on kill once Spirit allows."),
  SUP("Late campaign", "Bursting Plague", "Herald link; supports raise reservation, add last. Repulsion is a curse skill, not a support — do not socket it here.", "Herald of Plague"),
  S("Every higher uncut skill gem", "Level Poisonburst Arrow, then Toxic Growth", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Poisonburst Arrow"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Poisonburst Arrow"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Toxic Growth"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Poisonburst Arrow"),
 ]),

"gemling-flex": ("derived", "medium-low",
 ["Guide is explicitly WIP / pre-launch plan; Cyclone swap timing is gear-dependent."],
 [
  S("Level 1 · tier I", "Bloodied Blade", "Act 1–3 leveling main."),
  SUP("First uncut supports", "Rage I, then Rapid Attacks I", "Bloodied Blade link.", "Bloodied Blade"),
  S("Act 1, when available", "Charged Slash", "Second leveling skill."),
  SUP("Next uncut supports", "Rapid Attacks I, then Elemental Armament I", "Charged Slash link.", "Charged Slash"),
  S("Act 1, when available", "War Banner", "Single-target support."),
  S("Act 1, when available", "Intimidate", "Warcry shockwave-empowered attacks."),
  SUP("Acts 2–3", "Lightning Attunement", "Add to Charged Slash.", "Charged Slash"),
  SUP("Acts 2–3", "Prolonged Duration I", "War Banner uptime.", "War Banner"),
  SUP("Acts 2–3", "Tireless", "Intimidate link.", "Intimidate"),
  S("Acts 4–6, when 4-link ready", "Cyclone", "Swap only once a Greater Jeweller's Orb gives 4 supports."),
  SUP("At Cyclone swap", "Burgeon I, Momentum, Brutality II, Ancestral Call I (II is tier 5, area 55+)", "In this priority order.", "Cyclone"),
  S("Every higher uncut skill gem", "Level Charged Slash first, Cyclone after swap", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Save for Cyclone swap (Acts 4-6), orb drops area 25+", "Lesser Jeweller's Orb → 3rd slot", "Cyclone swaps in Acts 4-6 — save the orb, or spend it on Charged Slash and re-spend later.", "Cyclone (after swap)"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Cyclone (after swap)"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Charged Slash"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Cyclone (after swap)"),
 ]),

"ice-shot-deadeye": ("sourced", "medium",
 ["Ascendancy order disputed between guides.", "Endgame link supports (Barrage/Freezing Mark/Herald of Ice sets, Snipe Elemental Armament II) and Ice-Tipped Arrows (level 31) have no pick steps — cut them late-campaign as sockets open."],
 [
  S("Level 1 · tier I", "Lightning Arrow", "Act 1 clear until the Ice Shot swap."),
  S("Act 1, when available", "Lightning Rod", "Place under boss, shoot through rods."),
  SUP("First uncut supports", "Rapid Attacks I, then Elemental Armament I", "Move these to Ice Shot at level 14.", "Lightning Arrow"),
  SUP("Next uncut support", "Concentrated Area", "Rod boss damage.", "Lightning Rod"),
  SP("Act 1 Freythorn · save it", "Herald of Ice", "Cut from the Spirit gem, turn on at the level 14 swap; unsupported early."),
  S("Level 14 · tier V gem", "Ice Shot", "Swap main skill here; do not downgrade bow DPS to swap."),
  SUP("At swap", "Ice Bite I (3rd support)", "Rapid Attacks I + Elemental Armament I move over from Lightning Arrow.", "Ice Shot"),
  S("Act 2 · second tier V gem", "Barrage", "Freeze buildup before Ice Shot."),
  S("Levels 21–31", "Snipe", "Release on flash; shatters frozen targets."),
  SUP("Next uncut supports", "Concentrated Area, then Window of Opportunity I", "Window only once timing is consistent.", "Snipe"),
  S("Levels 21–31 · weapon set 2", "Freezing Mark", "Own bow/quiver on set 2."),
  SP("Act 3", "Wind Dancer", "Second Spirit skill (60 Spirit total)."),
  SUP("Acts 4–6 · per-gem tiers (Elemental Armament II L2, Ice Bite II/Fork L3, Rapid Attacks II L4 area 45+)", "Elemental Armament II, Ice Bite II, Rapid Attacks II, Fork", "Upgrade core supports to tier II, then add Fork.", "Ice Shot"),
  S("Every higher uncut skill gem", "Level Ice Shot first (Lightning Arrow before swap)", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Ice Shot"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Ice Shot"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Snipe"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Ice Shot"),
 ]),

"lightning-spear-amazon": ("derived", "medium",
 ["Lightning Spear unlock reported level 5 and tier III/level 6 — verify in game.", "Endgame support set is theorycraft/ladder-reported, not one played guide.", "Persistent skills are not Spirit-budgeted: Herald of Thunder 30 + Wind Dancer 30 = 60 (Act 3 skull), Combat Frenzy variant adds more — state your set total before adding.", "Frost Bomb/Parry/Disengage/Primal Strikes are picked or rotated with no Gem Links entry or named supports."],
 [
  S("Level 1 · tier I", "Explosive Spear", "Tough enemies; Parry + Disengage combo on Geonor."),
  S("Act 1, when available", "Frost Bomb", "Clear/exposure; keep gem level low to save attributes."),
  S("Level 5–6 · tier III", "Lightning Spear", "Pack clear; spends Frenzy Charges to split."),
  SUP("First uncut supports", "Lightning Attunement, then Elemental Armament I", "Upgrade Elemental Armament to II when L3+ supports drop.", "Lightning Spear"),
  S("Tier III gems", "Cull the Weak", "Frenzy generation, alternates with Lightning Spear."),
  SUP("Next uncut supports", "Charge Profusion I, then Rage I", "Cull the Weak link.", "Cull the Weak"),
  SP("Char 10 · spirit tier IV", "Herald of Thunder", "30 Spirit pack clear; unsupported early."),
  S("~Level 15", "Sniper's Mark", "Frenzy Charges on crit/consume."),
  S("~Level 15, when available", "Storm Lance", "Boss lances; Explosive Spear detonates them."),
  SUP("Next uncut support", "Lightning Attunement", "Storm Lance link.", "Storm Lance"),
  SUP("Levels 46–65", "Volt, then Innervate", "Volt charges while moving; Deliberation is tier 3 (area 33+) — cut it for Lightning Spear then; Fork can replace it at high damage.", "Lightning Spear"),
  S("Every higher uncut skill gem", "Level Lightning Spear first", "Gems do not level from combat — spend higher uncut gems here first. Keep Frost Bomb low."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Lightning Spear"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Lightning Spear"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Storm Lance"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Lightning Spear"),
 ]),

"ed-contagion-lich": ("sourced", "medium-high",
 ["Chain tier on Essence Drain (II vs III) differs by guide stage — verify in planner.", "Pick order covers leveling links; endgame utility supports (Chaos Mastery, Chaotic Freeze, Withering Touch, Dark Effigy/Soul Extraction sets, curse supports) are in Gem Links but not sequenced as picks — cut them as sockets open."],
 [
  S("Level 1 · pick 1", "Unearth", "Starting skill per guide pick order."),
  S("Level 1 · pick 2", "Contagion", "Spread vehicle for Essence Drain."),
  S("Act 1 · pick 3", "Volcano", "Early single target."),
  S("Act 1 · pick 4", "Entangle", "Clear support."),
  S("Level 3 gem, after Rust King · pick 5", "Essence Drain", "Main skill from here."),
  S("Level 5 gem, Manor Ramparts", "Bonestorm", "Boss damage until Soul Extraction."),
  SUP("Act 2", "Zenith I, then Considered Casting", "Bonestorm link.", "Bonestorm"),
  SP("Act 1–2 Spirit gem", "Ravenous Swarm or Withering Presence", "Both reported; Withering Presence returns in maps either way."),
  S("Act 3", "Dark Effigy", "Two totems on bosses."),
  SUP("Area 45+ supports (tier 4)", "Overabundance II first, then Urgent Totems II / Efficiency II", "Overabundance gives the second totem.", "Dark Effigy"),
  SP("Act 3", "Blasphemy + Temporal Chains", "Always-on slow aura."),
  S("Act 3", "Despair", "Boss curse; Cursed Ground in maps."),
  S("Act 4+", "Soul Extraction", "Boss payoff; consumes Decay."),
  SUP("Late campaign", "Chain, Swift Affliction, Rapid Casting (tier II/III as they drop)", "Essence Drain link in this priority; Deliberation swap on bosses in one guide.", "Essence Drain"),
  SUP("Late campaign", "Unleash, Rapid Casting II, Magnified Area II", "Contagion link.", "Contagion"),
  SP("Early maps", "Withering Presence, then Convalescence", "Quality Withering Presence first; Sigil of Power comes from Chiming Staff set 2."),
  S("Every higher uncut skill gem", "Level Essence Drain, then Contagion", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Act 2, first Lesser orb", "Lesser Jeweller's Orb → 3rd slot", "Guide order: Essence Drain, then Dark Effigy, Despair, Contagion.", "Essence Drain"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Essence Drain first.", "Essence Drain"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish Essence Drain.", "Essence Drain"),
 ]),

# Cyclone staging (ConquestCapped, updated Dec 16; ARPGDB/Ronarray agree):
# Charged Slash main 1-46, full Cyclone 46+ once Greentusk + Wake owned.
# First Uncut VII cuts Cyclone (do not main it yet); higher uncuts level
# Charged Slash first. Gladiator's Prowess + Blade Conduit are tier IX
# (char 31, two separate Uncut IX gems). First Lesser Jeweller's Orb goes
# to Charged Slash, not Cyclone.
"cyclone-master-at-arms": ("derived", "medium",
 ["Guide is WIP; Cyclone swap depends on owning Wake of Destruction + Greentusk (set 3 off-hand) — guides stage full Cyclone at 46+, so do not force the swap at 31.",
  "No supports sourced for Engage / Gladiator's Prowess / Blade Conduit — run them unsupported (utility) until a guide names supports; do not invent a link."],
 [
  S("Level 1 · tier I", "Bloodied Blade", "Hold to enter Ready Stance."),
  SUP("First uncut support", "Rage I, then Rapid Attacks I", "Rage ASAP per guide; Rapid Attacks is the second Bloodied Blade support in the link.", "Bloodied Blade"),
  S("Act 1, when available", "Charged Slash", "Campaign main skill (levels 1–46)."),
  SUP("Next uncut supports", "Rapid Attacks I, then Elemental Armament I, then Lightning Attunement", "Lightning Attunement is in the Charged Slash link — with it, avoid fire/cold damage swords. Upgrade Elemental Armament to II at levels 23–46.", "Charged Slash"),
  S("Level 1 · tier I (cut early, spare tier I gem)", "Engage", "Parried/Frenzy Charge setup for the Greentusk loop later. Lock Engage to weapon set 3 at the Cyclone swap (rest set 1). No supports sourced — run unsupported."),
  S("Act 1, when available", "Sword Slash", "Tough-boss swap from Ready Stance."),
  SUP("Next uncut supports", "Concentrated Area, then Brutality I", "Sword Slash link.", "Sword Slash"),
  SP("First Spirit gem", "Herald of Ash", "30 Spirit — your only Herald for now. Later swap (not add) to Herald of Blood once Blood Stance/Blood of the Arena; next campaign Spirit is Act 3 Ignagduk +30 (60 total). Trinity is elemental-variant only."),
  S("Act 1–2, when available", "Intimidate", "Warcry shockwaves snapshot into Cyclone."),
  SUP("Next uncut supports", "Tireless, then Second Wind I", "Intimidate link.", "Intimidate"),
  S("Char 22 · tier VII (guides: ~level 23) · first Uncut VII", "Cyclone — cut it, do not main it yet", "Yes: spend the first Uncut VII cutting Cyclone, not levelling Charged Slash. Charged Slash stays main levels 23–46; higher uncut gems after this level Charged Slash first."),
  SUP("Levels 23–46", "Defensive Stance, then Ancestral Advantage", "Bloodied Blade stage supports per ConquestCapped; Elemental Armament II on Charged Slash in the same stage.", "Bloodied Blade"),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First orb goes to Charged Slash, your current main (1–46) — not Cyclone. Lightning Attunement is the 3rd support.", "Charged Slash"),
  S("Char 31 · tier IX · first Uncut IX", "Gladiator's Prowess", "Both stances. Lock to weapon set 3 at the Cyclone swap, with Engage (rest set 1). No supports sourced — run unsupported."),
  S("Char 31 · tier IX · second Uncut IX", "Blade Conduit", "Shocked Ground until Wake of Destruction is owned. Needs its own Uncut IX gem, separate from Gladiator's Prowess. No supports sourced — run unsupported."),
  SUP("At Cyclone swap (~46, items owned)", "Rage, Burgeon I, Close Combat I, Ancestral Call I", "Swap only once Greentusk (set 3 off-hand) + Wake of Destruction (or Blade Conduit shocked ground until Wake) + Gladiator's Prowess are ready; Engage + Gladiator's Prowess locked set 3, rest set 1. Guides stage full Cyclone 46+ — do not force the swap at 31. Always run a Rage support.", "Cyclone"),
  S("Every higher uncut skill gem (after first VII cuts Cyclone)", "Level Charged Slash first, Cyclone after swap", "Gems do not level from combat — spend higher uncut gems on the current main first, not on Engage / Gladiator's Prowess / Blade Conduit."),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "For Cyclone at the ~46 swap (Ancestral Call I is the 4th support). Items not owned yet? Save it — Charged Slash stays main.", "Cyclone (after swap)"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Only if a 5th Cyclone support is named — current link lists 4 supports; otherwise spend the Perfect orb elsewhere.", "Cyclone (after swap)"),
  J("Spare orbs", "Extra slots", "Utility links last (Intimidate / Bloodied Blade).", "Intimidate / Bloodied Blade"),
 ]),

"shield-wall-warbringer": ("sourced", "medium-high",
 ["Exact leveling support names not sourced; Shield Wall lineage supports are drops, not picks.", "Herald of Ash is an early Spirit pick with no endgame link recorded — drop it when Spirit is needed elsewhere; endgame amulet Spirit priority is for that reservation."],
 [
  S("Level 1 · tier I", "Boneshatter", "Prime stun, Boneshatter explodes the pack."),
  S("Level 1 · tier I", "Rolling Slam", "Stun primer."),
  S("Act 1, when available", "Earthquake", "Jagged Ground for totems."),
  S("First level 6 gem", "Shockwave Totem", "Pulse totems inside Earthquake ground."),
  SP("Early Spirit gem", "Herald of Ash", "Alongside the slam kit."),
  S("Level 22 · level 7 gem", "Shield Wall", "Main skill swap; save gold for a high-Armour shield."),
  S("Level 22", "Fortifying Cry", "Guard + detonation; level first with Shield Wall."),
  S("Level 22, when available", "Infernal Cry", "Empowers attacks; keep low level if mana tight."),
  S("Acts 3–6, when available", "Sunder", "Boss finisher once armour broken."),
  S("When Glory allows", "War Banner", "Boss uptime."),
  S("When available", "Leap Slam or Shield Charge", "Movement that also detonates."),
  SUP("Boss swap (Close Combat II is tier 5, area 55+)", "Concentrated Area, then Close Combat II", "Only if boss damage is low; lineage supports are found, not cut.", "Shield Wall"),
  S("Every higher uncut skill gem", "Level Shield Wall, Fortifying Cry, Sunder first", "Gems do not level from combat — spend higher uncut gems here first. Keep Infernal Cry low if mana is tight."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Shield Wall"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Shield Wall"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Sunder"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Shield Wall"),
 ]),

"minion-spirit-walker": ("derived", "medium-low",
 ["Exact supports for skeletal minions not sourced; save uncut supports + ~5,000 gold for the Act 2 respec.", "Ghost Dance is named in Defenses but has no link/pick entry and its 30 Spirit reservation is not in the Spirit budget — add it only if Spirit allows."],
 [
  S("Acts 1–2 · crossbow kit", "Explosive Grenade", "Leveling clear to ~22; save supports for minions."),
  S("Acts 1–2", "Permafrost Bolts", "Freeze while leveling."),
  S("Acts 1–2, when available", "Flash Grenade, then Gas Grenade", "Crossbow kit fillers."),
  S("Act 2 trial ~22", "Wild Protector (ascendancy)", "Respec passives into minions here."),
  SP("Act 2+", "Skeletal Warriors, then Skeletal Snipers", "Army core; Wolf Pack also reported."),
  S("Act 3", "Tame Beast → Mighty Silverfist", "Tame in Jungle Ruins; second beast or Wolf Pack next."),
  SUP("Saved uncut supports", "Minion Splash I, Rapid Attacks I, Feeding Frenzy I (II is tier 4, area 45+)", "Melee companion core, in this order.", "Wild Protector / Mighty Silverfist"),
  S("Act 3+", "Pain Offering", "Minion damage buff."),
  SP("Act 3+", "Ravenous Swarm", "Armour break support."),
  S("Acts 4–6", "Freezing Mark, later Sniper's Mark", "Mark swap as build matures."),
  SP("Early maps", "Skeletal Clerics (1–3)", "Healers once Spirit allows."),
  S("Every higher uncut gem", "Level companion/minion gems first", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Wild Protector / Mighty Silverfist"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Wild Protector / Mighty Silverfist"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Skeletal Warriors"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Wild Protector / Mighty Silverfist"),
 ]),

"permafrost-witchhunter": ("derived", "medium",
 ["Two routes (direct Witchhunter vs Pohx Tactician-then-swap); spirit order differs by route.", "Herald of Ash is the first Spirit pick on both routes; drop it once Herald of Ice + Shard Scavenger need the Spirit (30 each) — keeping all three is 90+ Spirit."],
 [
  S("Level 1 · weapon set 1", "Permafrost Bolts", "Main skill 1 to endgame; quality this first."),
  S("Level 1 · weapon set 2", "Fragmentation Rounds", "Shatter skill; lock crossbow to both sets."),
  S("Act 1, when available", "Explosive Grenade", "Boss damage (ConquestCapped route; no Multishot)."),
  SUP("First uncut supports", "Ice Bite I, then Elemental Armament I", "Upgrade Elemental Armament to II, add Cold Attunement later.", "Permafrost Bolts"),
  SUP("Next uncut supports", "Elemental Armament I, then Concentrated Area", "Upgrade to II + Elemental Focus late.", "Fragmentation Rounds"),
  SP("First Spirit gem", "Herald of Ash", "First on both routes."),
  SP("When Spirit allows", "Herald of Ice, then Shard Scavenger", "Split across weapon sets; 30 Spirit each (60 combined; Shard Scavenger + Precision I adds +10 more) — not 30 total."),
  S("When available", "Freezing Mark", "Boss freeze speed."),
  SUP("Next uncut supports", "Prolonged Duration I, then Eternal Mark", "Freezing Mark link.", "Freezing Mark"),
  S("Later", "Oil Grenade", "Exposure (Pohx route)."),
  SUP("When available", "Potent Exposure", "Oil Grenade link.", "Oil Grenade"),
  S("Later", "Thunderstorm", "Blazing Critical + Drench setup (Pohx)."),
  S("Every higher uncut skill gem", "Level Permafrost Bolts, then Fragmentation Rounds", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Permafrost Bolts"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Permafrost Bolts"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Fragmentation Rounds"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Permafrost Bolts"),
 ]),

"poisonburst-pathfinder": ("derived", "medium-low",
 ["No clean post-launch primary guide; two reported starts (poison from 1 vs lightning respec).", "Pre-launch support sets contain a removed support — tiers flagged verify.", "Ghost Dance and Mirage Archer are in Gem Links but not in the pick order or Spirit totals (Herald 30 + Wind Dancer 30 + Plague Bearer 30 = 90) — Mirage Archer is weapon-set 2, Ghost Dance needs its own 30 Spirit."],
 [
  S("Level 1 · tier I (route A)", "Poisonburst Arrow", "Main skill from level 1 on the poison start."),
  S("Level 1 · route B alternative", "Lightning Arrow + Lightning Rod", "Lightning start Acts 1–2, respec to poison after first ascendancy."),
  SUP("Act 2 supports (tier 2, area 16+)", "Deadly Poison I, then Bursting Plague", "Upgrade Deadly Poison to II at area 45+ (tier 4, L4 uncut supports).", "Poisonburst Arrow"),
  S("Char 6 · tier III", "Vine Arrow", "Poison plant under bosses."),
  S("Level 14 · tier V", "Toxic Growth", "Boss burst pods."),
  SUP("Next uncut supports", "Concentrated Area, then Long Fuse I", "Upgrade Long Fuse/Deadly Poison to II late.", "Toxic Growth"),
  S("Char 22 · tier VII", "Gas Arrow", "Cloud pops Toxic Growth."),
  SP("Level 26 · spirit tier VIII", "Herald of Plague", "30 Spirit; spreads poison on kill."),
  SUP("Late campaign", "Fork, then Heft, then Escalating Poison", "Fork → Brutality II swap for single target.", "Poisonburst Arrow"),
  S("When available", "Despair", "Boss chaos penetration."),
  SP("Levels 46–65", "Wind Dancer", "Defence layer (60 Spirit total)."),
  S("Level 66+", "Plague Bearer", "90 Spirit total in the reported plan."),
  S("Every higher uncut skill gem", "Level Poisonburst Arrow, then Toxic Growth", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Poisonburst Arrow"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Poisonburst Arrow"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Toxic Growth"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Poisonburst Arrow"),
 ]),

"slam-titan": ("sourced", "medium",
 ["Full 5-link not confirmed; Earthshatter boss variant is secondary-guide only.", "Support names updated to 1.0 names (Stun I, Fire Attunement per icon files); Seismic Upheaval is tier 5 (area 55+), not an Act 2 pick — Upheaval is the likely interim, verify."],
 [
  S("Level 1 · tier I", "Boneshatter", "Pack detonator; Endurance Charges scale with rarity."),
  S("Level 1 · tier I", "Rolling Slam", "Stun primer — keep gem level low, do not level it."),
  S("Act 1, when available", "Perfect Strike", "Act 1 boss skill; release on the red flash."),
  SUP("First uncut supports", "Window of Opportunity, then Fire Attunement", "Perfect Strike link.", "Perfect Strike"),
  SUP("Next uncut supports", "Stun I, then Impact Shockwave / Magnified Area", "Boneshatter link; last two are alternatives.", "Boneshatter"),
  S("Act 2, when available", "Earthshatter", "Second slam core."),
  SUP("Area 55+ support (tier 5)", "Seismic Upheaval", "Replace with Kaom's Madness (lineage drop) when found.", "Earthshatter"),
  S("Act 2, when available", "Leap Slam", "Movement + prime."),
  SUP("Next uncut supports", "Brink, then Stun I", "Leap Slam link.", "Leap Slam"),
  S("Act 2, when available", "Infernal Cry", "Keep low level; triggers Hammer of the Gods."),
  SUP("Next uncut support", "Raging Cry", "Infernal Cry link.", "Infernal Cry"),
  S("Act 3+, when available", "Hammer of the Gods, then Seismic Cry, War Banner", "Boss rotation additions."),
  S("Every higher uncut skill gem", "Level Boneshatter / Earthshatter first", "Gems do not level from combat — spend higher uncut gems here first. Rolling Slam and Infernal Cry stay low."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Boneshatter"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Boneshatter"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Earthshatter"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Boneshatter"),
 ]),

"whirling-martial-artist": ("sourced", "medium-high",
 ["Endgame lineage support swaps are expensive drops, not gem picks.", "Pick order covers the leveling/main links; several endgame utility supports (Hollow Form, Tempest Bell, Killing Palm, Charged Staff, Wind Dancer sets) are in Gem Links but not sequenced as picks."],
 [
  S("Level 1 · tier I", "Glacial Cascade", "Levels 1–23 main; hit with the wave tip."),
  S("Act 1, when available", "Frozen Locus", "Clear."),
  S("Act 1, when available", "Frost Bomb (Freezing Mark is tier VII, ~level 22 — pick it then)", "Boss tools."),
  SUP("First uncut supports", "Concentrated Area, Cold Attunement, Ice Bite I", "In this order; second Cold Attunement + Elemental Armament II later.", "Glacial Cascade"),
  S("Level 23–25", "Storm Wave (unarmed)", "Hollow Palm Technique: drop quarterstaff, empty hands set I."),
  S("Act 2 trial+", "Killing Palm", "Three bells → three Power Charges."),
  S("Act 2+, when available", "Charged Staff", "Spends Power Charges."),
  S("Act 2+, when available", "Falling Thunder", "Refill combo (Siphoning Strike/Devour before it)."),
  S("Campaign end ~41+", "Whirling Assault", "Swap to triple-elemental quarterstaff here."),
  S("Campaign end", "Tempest Bell", "Boss burst multiplier."),
  SUP("At swap", "Rage, Efficiency II, Pinpoint Critical", "Rage III until jewel covers max Rage, then Elemental Armament II.", "Whirling Assault"),
  SUP("Next uncut supports", "Magnified Area II, Ancestral Call I (II is tier 5, ilvl 55+), Elemental Armament II", "Tempest Bell link.", "Tempest Bell"),
  SP("Early endgame", "Trinity, then Herald of Ash", "Needs balanced elements + ~60 Spirit on amulet, or drop Herald."),
  SP("Endgame", "Wind Dancer", "Charge refill when hit."),
  S("Every higher uncut skill gem", "Level current main first (Glacial Cascade → Storm Wave → Whirling Assault)", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Save until Whirling Assault swap (~41), orb drops area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Whirling Assault (after swap)"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Whirling Assault (after swap)"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Tempest Bell"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Whirling Assault (after swap)"),
 ]),

"minion-infernalist": ("sourced", "medium-high",
 ["Full Raging Spirits link not in fetched text.", "Endgame swaps not in pick order: Living Bomb (kept gem level 3) replaces Flame Wall as the Raging Spirits trigger, and Demon Magus moves to Lightning Warp/Ball Lightning/Loyalty — see Gem Links notes."],
 [
  S("Level 1 · tier I", "Contagion", "Act 1 clear with Essence Drain."),
  S("Act 1, when available", "Essence Drain", "Pack damage."),
  S("Act 1, when available", "Unearth", "Corpses → minions."),
  SP("Act 1 Spirit", "Skeletal Warriors (×2), rest in Skeletal Snipers", "Starting army."),
  SP("Freythorn Spirit gem", "Ravenous Swarm", "Armour break + poison."),
  S("Act 2, when available", "Pain Offering", "Boss buff; sacrifices a Skeletal Warrior."),
  S("Act 2, when available", "Flame Wall", "Summons Raging Spirits; keep gem level low."),
  S("Act 2 trial", "Demon Magus (ascendancy)", "Socket Bonestorm + Loyalty for bosses, Essence Drain + Contagion for clear."),
  SP("Act 3, Utzaal", "Bind Spectre: Vaal Guard", "32 Spirit each; swap off Snipers at 4–5 guards."),
  SUP("First uncut supports", "Impale, then Feeding Frenzy I (II is tier 4, ilvl 45+)", "Impale is the strongest support per guide.", "Bind Spectre"),
  SUP("Next uncut supports", "Muster, Rapid Attacks, Multishot (tier II as they drop)", "Spectre link in this priority.", "Bind Spectre"),
  SUP("Late campaign", "Armour Demolisher II, Corrosion", "Cheaper Ravenous Swarm link; Uruk's Smelting is endgame.", "Ravenous Swarm"),
  SP("Endgame", "Convalescence", "ES recovery once ~3,000 ES."),
  S("Every higher uncut gem", "Level spectre/minion gems first; Flame Wall stays low", "Gems do not level from combat — spend higher uncut gems here first."),
  J("First Lesser orb", "Lesser Jeweller's Orb → 3rd slot", "Guide puts the first Lesser on Raging Spirits.", "Raging Spirits"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Then Bind Spectre.", "Bind Spectre"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish Bind Spectre.", "Bind Spectre"),
 ]),

"ice-nova-stormweaver": ("sourced", "medium",
 ["Full Ice Nova support set not in fetched text — do not put Elemental Focus on Ice Nova.", "Frost Wall/Volcano/Mana Tempest are picked and rotated but have no Gem Links entry or named supports; Frostbolt in the skill list is not used in detail (Frost Wall is)."],
 [
  S("Level 1 · tier I", "Frost Bomb", "First pick; keep gem level low (cheap Exposure)."),
  S("Level 1 · tier I", "Ice Nova", "Main freeze/clear; online with Snap at level 3."),
  S("Level 6 · tier III", "Snap", "Consumes freeze; Elemental Focus belongs here only."),
  SUP("Ilvl 33+ support (tier 3)", "Elemental Focus", "Snap link.", "Snap"),
  S("Level 14 · tier V", "Orb of Storms", "Lightning remnants/infusions."),
  SUP("Next uncut supports", "Unleash, then Overabundance", "Orb of Storms link.", "Orb of Storms"),
  S("From level 7, when available", "Volcano, then Mana Tempest", "Volcano held to three charges on early bosses."),
  SUP("Next uncut supports", "Spell Cascade, Overabundance, Abundant Remnants", "Frost Bomb remnant engine (leveling guide lists Overabundance I + Spell Echo).", "Frost Bomb"),
  S("Level 31", "Frost Wall", "Blocks/freezes packs; boss shatter combo."),
  S("When available", "Freezing Mark", "Boss freeze acceleration."),
  SP("Endgame", "Blasphemy + Elemental Weakness", "Boss aura curse."),
  SP("Level 58–74 variant", "Cast on Elemental Ailment + Comet", "Endgame variant only; needs ~100+ Spirit."),
  S("Every higher uncut skill gem", "Level Ice Nova and Snap first", "Gems do not level from combat — spend higher uncut gems here first. Frost Bomb stays low."),
  J("Lesser orbs, in order", "Lesser Jeweller's Orbs → 3rd slots", "Guide order: Frost Wall, then Ice Nova, Snap, Frost Bomb.", "Frost Wall"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Ice Nova first.", "Ice Nova"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish Ice Nova.", "Ice Nova"),
 ]),

"totem-shaman": ("sourced", "medium-high",
 ["Full Spell Totem link not in fetched text; Ancestral Bond timing is tree-dependent.", "No Boots slot was recorded — movement-speed boots still apply for totem repositioning. Thrashing Vines is picked/rotated with no Gem Links entry."],
 [
  S("Level 1 · town gem", "Entangle", "Act 1 clear with Contagion."),
  S("Act 1, Clearfell stash", "Contagion", "Clear partner."),
  SP("Act 1 sceptre", "Skeletal Warriors", "Meat shields from sceptre."),
  S("Act 1 · weapon set II", "Mace Strike", "Single target until level 14."),
  SUP("First uncut support", "Rage I", "Mace Strike link.", "Mace Strike"),
  SP("Act 1 Spirit gem", "Ravenous Swarm", "Early Spirit pick."),
  S("Level 14+", "Bonestorm", "Single target; drop mace/sceptre for staff."),
  SUP("Next uncut support", "Burgeon I", "Upgrade to Burgeon II in Act 4.", "Bonestorm"),
  S("Act 2, when available", "Thunderstorm", "Clear by hand; waters totems later. Keep gem level 5 endgame."),
  S("Mid Act 3", "Spell Totem + Entangle", "Ancestral Bond swap: two totems, remove ALL charms."),
  SUP("At totem swap", "Controlled Destruction", "Spell Totem link end.", "Spell Totem + Entangle"),
  S("Act 3+", "Thrashing Vines", "Single target with Bonestorm."),
  S("Level ~52, before Tavakai", "Ancestral Warrior Totem + Sunder", "Level 13 uncut gems; respec plant nodes (~30,000 gold)."),
  SUP("At swap", "Heavy Swing, Efficiency II, Brutality II, then Heft", "In this priority order.", "Ancestral Warrior Totem + Sunder"),
  SUP("Endgame", "Rapid Casting II, Prolonged Duration II, Overabundance II, Magnified Area II", "Thunderstorm link.", "Thunderstorm"),
  SP("At swap", "Purity aura (sceptre)", "Spirit at swap; Vitality/Clarity if needed."),
  S("Every higher uncut skill gem", "Level Entangle/Bonestorm first, totem skill after swaps", "Gems do not level from combat — spend higher uncut gems here first. Thunderstorm stays level 5."),
  J("Save for swap at ~52 (orb drops area 25+)", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Ancestral Warrior Totem + Sunder (after swap)"),
  J("Save for swap at ~52 (orb drops area 45+)", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Ancestral Warrior Totem + Sunder (after swap)"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Bonestorm"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Only if a 5th Ancestral support is named — current link lists 4 supports; otherwise spend the Perfect orb elsewhere.", "Ancestral Warrior Totem + Sunder (after swap)"),
 ]),

"entangle-oracle": ("sourced", "medium-high",
 ["Branching Fissures I: one guide says retired in 1.0 — verify in game.", "Pick order omits several link supports (Prolonged Duration II, Magnified Area II/Ritualistic Curse, Cooldown Recovery I/Second Wind I, Corrosion) and duplicate copies (Zenith II x3, Considered Casting x2) — cut extra copies as sockets open."],
 [
  S("Level 1 · first town gem", "Entangle", "Main skill all game."),
  S("Act 1, starting", "Volcano", "Boss damage until Bonestorm."),
  S("Act 1, Clearfell stash", "Frost Bomb", "Boss exposure."),
  S("If level-2 gem drops", "Contagion", "Optional clear."),
  SP("Freythorn +30 Spirit", "Ravenous Swarm", "Act 1–2 only; drops when Spirit needed."),
  S("~Level 12–14", "Bonestorm", "Replaces Volcano; inherits its supports."),
  SUP("First uncut supports", "Burgeon I, then Zenith I", "Upgrade both to II in Act 4.", "Bonestorm"),
  S("Act 2, Rathbreaker", "Thunderstorm", "Cast over every Entangle (Overgrow)."),
  SUP("Next uncut supports", "Living Lightning I, then Rapid Casting I", "Upgrade both to II in Act 4.", "Thunderstorm"),
  SUP("When L2 support drops", "Accelerated Growth", "Vines explode when Overgrown — core support.", "Entangle"),
  SUP("Act 2", "Considered Casting", "Bonestorm, later 5th link on Entangle.", "Bonestorm"),
  S("Level 31+ · Act 3", "Thrashing Vines", "Boss damage on slowed/held boss."),
  SUP("Next uncut supports", "Concentrated Area, then Zenith II", "Thrashing Vines link.", "Thrashing Vines"),
  SP("Act 3, Azak Bog Spirit", "Blasphemy + Temporal Chains", "Slow aura."),
  SUP("Act 3", "Branching Fissures I", "Verify in game — another guide says retired in 1.0.", "Entangle"),
  SUP("Act 4", "Zenith II, then Considered Casting (5th link)", "Entangle link completion.", "Entangle"),
  SP("Act 5, after Blighted Crypt", "Convalescence", "ES recharge restart once ES-based."),
  S("Every higher uncut skill gem", "Level Entangle first, then Bonestorm", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Act 3 Lesser orb", "Lesser Jeweller's Orb → 3rd slot", "On Entangle.", "Entangle"),
  J("Act 4, Ngakanu Greater orb", "Greater Jeweller's Orb → 4th slot", "On Entangle.", "Entangle"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Only if a 5th Entangle support is named — current link lists 4 (and Branching Fissures I may be retired); otherwise spend it elsewhere.", "Entangle"),
 ]),

"companion-spirit-walker-phivu": ("derived", "medium",
 ["Final links exact from snapshot; leveling pick order derived, not published by the character owner."],
 [
  S("Acts 1–2", "Huntress spear skills / early Skeletal minions", "Leveling kit; snapshot setup cannot be copied at league start."),
  S("Act 2 trial", "Wild Protector (ascendancy)", "Permanent bear companion, scales to endgame."),
  S("When available", "Tame Beast", "Tame strongest beast; Unique beasts after The Natural Order (Act 3)."),
  SUP("First uncut supports", "Minion Splash I, then Rapid Attacks I", "Companion clear/speed; upgrade to II when higher uncut supports drop.", "Wild Protector"),
  SUP("Next uncut supports", "Feeding Frenzy I, then Minion Mastery later (Feeding Frenzy II tier 4 ilvl 45+, Minion Mastery tier 5 ilvl 55+)", "Snapshot companion package; add Rage III as 5th support.", "Wild Protector"),
  SP("Act 3+", "Skeletal Warriors", "Expendable bodies for Pain Offering."),
  S("Act 3+", "Pain Offering", "Sacrifice skeletons to buff companions; snapshot supports: Sacrificial Offering, Danse Macabre, Magnified Area II, Prolonged Duration II, Efficiency II."),
  SP("Acts 4–6", "Blasphemy + Temporal Chains", "Defensive curse aura (Magnified Area II, Ritualistic Curse, Heightened Curse)."),
  SP("Early maps", "Wind Dancer + Arctic Armour", "Defence triggers/reservations from snapshot."),
  S("Endgame", "Second companion (Diretusk Boar) via Trusted Kinship", "Snapshot links: Magnified Area II, Romira's Requital, Meat Shield I, Lightning Attunement."),
  S("Every higher uncut gem", "Level companion gems first (Zekoa/Wild Protector)", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Wild Protector"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Wild Protector"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Companion: Zekoa, the Headcrusher"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Wild Protector"),
  J("Spare orbs", "Extra slots", "Utility links last.", "Pain Offering"),
 ]),

"ci-dagger-assassin-topzkung": ("derived", "medium",
 ["Final links exact from snapshot; leveling pick order derived, not published by the character owner. Assassin's Mark comes from Marked for Death ascendancy, Purity of Fire from Sacred Flame sceptre — neither is a gem pick."],
 [
  S("Level 1 · tier I", "Dagger Stab", "Main skill from the first gem; elemental crit dagger damage all game (snapshot lvl 25, 945k DPS)."),
  S("Level 1 · tier I", "Shroud", "Stealth entry; Ambush setup for every pack."),
  SUP("First uncut supports", "Elemental Armament I, then Rapid Attacks I", "Elemental damage + speed first; upgrade to II when higher uncut supports drop.", "Dagger Stab"),
  S("Level 6 · tier III", "Blade of Night", "Pack clear Ambush (snapshot trigger link, 355k DPS)."),
  SUP("Next uncut supports", "Elemental Armament I, then Close Combat I", "Clear damage; upgrade to II later.", "Blade of Night"),
  SP("Char 10 · spirit tier IV", "Herald of Ash", "Clear explosions; supports Magnified Area / Elemental Focus as sockets allow."),
  S("Level 22 · tier VII", "Shadow Assault", "Ambush burst for rares/bosses (snapshot 272k DPS)."),
  S("When available", "Shadow Extraction", "Second ambush burst (snapshot 239k DPS); exact unlock tier unverified."),
  SP("When Spirit allows", "Wind Dancer + Ghost Dance", "Defensive triggers from snapshot; add Grim Bargain endgame."),
  S("Level 52 · tier XIII", "Eclipse", "Burst window; snapshot supports Delayed Gratification, Glorious Carnage, Rapid Casting II, Reprieve."),
  SUP("Area 33+ supports", "Elemental Armament II, Rapid Attacks II, Close Combat II", "Tier upgrades on Dagger Stab first, then Blade of Night; add Elemental Penetration + Blazing Critical as sockets open.", "Dagger Stab"),
  S("Every higher uncut gem", "Level Dagger Stab first, then Blade of Night", "Gems do not level from combat — spend higher uncut gems here first."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "First extra socket goes to the main skill.", "Dagger Stab"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again before spreading sockets.", "Dagger Stab"),
  J("Next Lesser/Greater orb", "Extra slot", "Then widen the second damage skill.", "Blade of Night"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish the main link first.", "Dagger Stab"),
  J("Spare orbs", "Extra slots", "Utility links last.", "Shroud"),
 ]),

"eviscerate-master-at-arms": ("derived", "medium",
 ["Support order derived from RaidDex leveling + KeenGamer/Mobalytics links; no single published pick order.",
  "Spirit variant: Herald of Blood + Attrition (60) vs War Banner + Herald of Blood (66) — pick one."],
 [
  S("Level 1 · tier I", "Bloodied Blade", "Hold to enter Ready Stance."),
  S("Act 1, when available", "Charged Slash", "Leveling main 1-40."),
  SUP("First uncut supports", "Rage I, then Rapid Attacks I", "Bloodied Blade link.", "Bloodied Blade"),
  SUP("Next uncut supports", "Rapid Attacks I, then Elemental Armament I, then Lightning Attunement", "Charged Slash link.", "Charged Slash"),
  S("Level 1 · tier I (cut early)", "Engage", "Frenzy Charge generator. Level it to gem 16 max (3 charges/hit), never past 16."),
  S("Char 14 · tier V", "Perforate", "Boss skill while leveling."),
  SP("First Spirit gem", "Herald of Ash, swap to Herald of Blood after Blood of the Arena", "30 Spirit; one Herald at a time."),
  SP("Act 3, 60 Spirit", "Attrition", "Second persistent: Herald of Blood + Attrition = 60."),
  S("Char 31 · tier IX", "Echoing Strikes", "Spend charges on bosses until Eviscerate."),
  S("Char 41 · tier XI · Uncut XI", "Eviscerate", "Main skill swap. Gem 11 needs 41 Str / 41 Dex in set 1. Lock set 1; Engage set 3."),
  SUP("At swap", "Heightened Charges, then Close Combat, then Heavy Swing", "Eviscerate link; later Vampirism / Atalui's Bloodletting.", "Eviscerate"),
  SUP("Next uncut supports", "Rapid Attacks, then Charge Profusion, then Ancestral Call", "Engage link.", "Engage"),
  S("Every higher uncut skill gem", "Level Eviscerate first (Charged Slash before 41); Engage stops at 16", "Gems do not level from combat."),
  J("Area 25+", "Lesser Jeweller's Orb → 3rd slot", "Charged Slash now, Eviscerate after swap.", "Charged Slash / Eviscerate"),
  J("Area 45+", "Greater Jeweller's Orb → 4th slot", "Main skill again.", "Eviscerate"),
  J("Area 65+", "Perfect Jeweller's Orb → 5th slot", "Finish main link.", "Eviscerate"),
 ]),

"oil-grenade-gemling": ("derived", "medium",
 ["Order derived from VietRPG stages + josiahyeet/Metaroad links; no single published pick order. Pre-31 leveling is VietRPG plan.",
  "Elemental Focus on Oil Grenade is a ladder variant (66%), not in VietRPG setup."],
 [
  S("Level 1 \u00b7 tier I", "Permafrost Bolts", "Leveling main: freeze packs until Oil Grenade at 31."),
  S("Level 1 \u00b7 tier I", "Explosive Grenade", "Finisher; later Detonator that lights oil."),
  SUP("First uncut supports", "Elemental Armament I, then Ice Bite I", "Permafrost link.", "Permafrost Bolts"),
  S("Level 6 \u00b7 tier III", "Incendiary Shot", "The match. Set 1 only; never Elemental Focus on it."),
  S("Char 14 \u00b7 tier V", "Rapid Shot", "Boss Heat builder; same set as Incendiary Shot."),
  SUP("Next uncut supports", "Multishot I", "Explosive Grenade link.", "Explosive Grenade"),
  S("Char 31 \u00b7 tier IX", "Oil Grenade", "Build starts. Set 2; lock same crossbow to both sets."),
  SUP("At swap", "Nova Projectiles, then Short Fuse II", "Nova needs Cluster Bombs passive first.", "Oil Grenade"),
  SUP("Next uncut supports", "Searing Flame, then Ignite, then Swift Affliction", "Incendiary link; upgrade tiers as uncut supports drop (III/III/II endgame).", "Incendiary Shot"),
  S("Char 41 \u00b7 tier XI", "Tornado", "On burning ground; needs Intelligence."),
  SUP("Area 33+ supports", "Encroaching Ground, then Magnified Area", "Oil Grenade link; Elemental Focus variant last.", "Oil Grenade"),
  SP("Char 58 \u00b7 spirit tier XIV", "Eternal Rage", "100 Spirit, all campaign Spirit; pairs Ichlotl's Inferno."),
  S("Every higher uncut skill gem", "Level Incendiary Shot first, then Oil Grenade", "Gems do not level from combat. 20% quality both mains."),
  J("Area 25+", "Lesser Jeweller's Orb \u2192 3rd slot", "Permafrost now, Incendiary Shot after swap.", "Permafrost Bolts / Incendiary Shot"),
  J("Area 45+", "Greater Jeweller's Orb \u2192 4th slot", "Incendiary Shot link first.", "Incendiary Shot"),
  J("Next Lesser/Greater orb", "Extra slot", "Then Oil Grenade link.", "Oil Grenade"),
  J("Area 65+", "Perfect Jeweller's Orb \u2192 5th slot", "Finish Incendiary link.", "Incendiary Shot"),
 ]),

}


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    builds = {b["id"]: b for b in data["builds"]}
    assert set(builds) == set(ORDERS), (set(builds) ^ set(ORDERS))
    for bid, (basis, confidence, gaps, raw_steps) in ORDERS.items():
        steps = []
        for i, (gtype, when, pick, why, for_skill) in enumerate(raw_steps, 1):
            step = {"order": i, "when": when, "gemType": gtype,
                    "pick": pick, "why": why}
            if for_skill:
                step["forSkill"] = for_skill
            steps.append(step)
        detail = builds[bid]["detail"]
        detail["gemPickOrder"] = steps
        detail["gemPickOrderBasis"] = basis
        detail["gemPickOrderConfidence"] = confidence
        detail["gemPickOrderGaps"] = gaps
    DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n",
                    encoding="utf-8")
    sourced = sum(1 for v in ORDERS.values() if v[0] == "sourced")
    print(f"gemPickOrder written for {len(ORDERS)} builds "
          f"({sourced} sourced, {len(ORDERS) - sourced} derived)")


if __name__ == "__main__":
    main()
