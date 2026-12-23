#!/usr/bin/env python3
"""Add detailed step-by-step guide (levels 1-90+) to Radiance + Solar Furnace Shaman.
Idempotent. Sources checked 2026-12-23: poe2db.tw, ExFluent Mobalytics Dec 21,
poe.ninja POSA_HoboMaxxing lvl91. Minimum stats are derived shopping floors."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data/knowledge.json"
d = json.loads(P.read_text())

def stages(boss):
    # boss: "Incinerate" (Solar) or "Flameblast" (Radiance)
    return [
 {"stage":"Stage 1 · Levels 1-15 · Pre-helmet","levels":"1-15",
  "goal":"Reach 16 fast, save currency. No Radiance yet.",
  "gear":["Boots rare Frayed/Threaded Shoes req5/16: movement 15-20%+, life. Buy first, wear to ~30.",
          "Weapon starting Voltaic Staff / rare Withered Wand req1: spell/fire damage, Int. Downside: Chiming Staff req25 is NOT early.",
          "Rings rare Ruby req8 / Sapphire req12: life30+, resistance gap. Amulet rare Lapis req8: Int implicit, life/mana.",
          "Other slots: drops only, life + resistance. Do not buy uniques yet."],
  "gems":["1st Uncut Skill: Entangle — LEVEL FIRST. Supports Controlled Destruction + Rapid Casting I.",
          "Frost Bomb (Clearfell stash): boss exposure, level 2nd, keep all game.",
          "Contagion level-2 gem (Red Vale): cast lowest-life mob, then Entangle. Keep low, retire 16.",
          "Volcano (starting staff): boss channel only, DO NOT level. Ember Fusillade optional 14 (tier5, 28 Int).",
          "Spirit: 1st Uncut Spirit -> Mana Remnants tier4, 30 Spirit, no weapon req. NEVER Herald of Ash (martial weapon only). Wrong cut: Hooded One reshape for gold."],
  "tree":["Druid SPELL exit (50084), not Armour/ES exit. Core ignite/Light Radius/life first.",
          "Refund/never take: spell damage, crit, cold/lightning/minion nodes (Radiance is fire DoT, not spell, cannot crit)."],
  "ascendancy":"None yet. Attributes: Int main, get 25 Dex ready for helmet at 16.",
  "campaign":"Act1 Beira +10% cold resistance (claim). Spirit skull Act1 +30.",
  "rotation":"Packs: Contagion lowest-life -> Entangle. Boss: Frost Bomb under boss -> Volcano channel, dodge, repeat.",
  "extras":"Charm: Staunching/Thawing from drops. Jewel/rune/anoint: none yet, save currency.",
  "buyOrder":"1 movement boots -> 2 save for Radiant Grief + Candlemaker. Downside: spending early delays level-16 switch."},
 {"stage":"Stage 2 · Levels 16-30 · Radiance switch","levels":"16-30",
  "goal":"Radiance ON, walk clear. Fix cold/lightning (Candlemaker penalty).",
  "gear":["Helmet Radiant Grief req16/25Dex: Radiance cap18-19 preferred (16 min), life30-50, fire25-35%, Light Radius FIXED30%. Corrupted locks Jeweller's Orb; 4 sockets fine, skip Divine 5-socket.",
          "Gloves Candlemaker req12/17Int: grants Incinerate, doubled Flammability, 30-50% fire dmg. Downside -(10-20)% cold res, no life.",
          "Weapon The Searing Touch req16/31Int if price sane: 100% Ignite + 100% Flammability Magnitude, ignite spread, Solar Orb. Wear to maps.",
          "Ring1 Cracklecreep req8: fire res, ignite spread. NO life, NO Light Radius.",
          "Ring2 rare Sapphire req12: cold implicit25-30%, lightning15%+, life30+. Boots Threaded req16: movement20%+, life40+.",
          "Body rare Marabout Garb req16: life60+, cold+lightning30%+ total, 2 sockets Glacial/Storm runes +14% each."],
  "gems":["Radiance supports: Ignite I (tier1) + Searing Flame I (tier2, area16+) first, Swift Affliction I 3rd, Fire Attunement 4th. Never Elemental Focus.",
          "Candlemaker Incinerate: Burgeon I + Ignite I (copy) first, Searing Flame I (copy) + Considered Casting (tier2) as sockets open. Duplicate supports need own copies.",
          "Elemental Weakness lvl22/41Int self-cast. Lesser Jeweller's Orb area25+ = 3rd Radiance socket (skip if already 3-4).",
          "Spirit 30: Mana Remnants ON. Blasphemy tier8/60 not yet."],
  "tree":["Core: Burning Nature, Flamekeeper, Molten Carapace, Cirel of Tarth's Light, Immolation, Heatproof.",
          "Keep life/armour. Refund spell/crit if taken."],
  "ascendancy":"1st trial Act2: Reactive Growth (Adaptation, 10% less elemental taken).",
  "campaign":"Act2 Ancient Vows +1 charm slot: Sun Clan (30% Charm Effect Duration, Ruby Guard uptime) or Kabala (30% charges gained); respecable. Sisters +10% lightning res.",
  "rotation":"Packs: Radiance ON, WALK through (do not sprint into packs: hit while sprinting = knockdown). Boss: Frost Bomb -> Candlemaker Incinerate channel in Radiance range.",
  "extras":"Runes: Desert Rune weapon sockets (extra fire + Bonded ignite, Shaman). Armour runes Glacial/Storm for cold/lightning cap. Charm Staunching+Thawing.",
  "buyOrder":"1 Radiant Grief -> 2 Candlemaker -> 3 Cracklecreep -> 4 cold/lightning fix -> 5 Searing Touch. Screenshot resistances after swap (net, not gross)."},
 {"stage":"Stage 3 · Levels 31-45 · Boss gem + Light Radius","levels":"31-45",
  "goal":"Real boss skill, Light Radius rings, resistances climb with act penalty.",
  "gear":["Amulet Beacon of Azis req30: Light Radius30%, Spirit+40-45 total, mana60-100. Downside no life/resistance: check cap after swap. Igniferis req65 later.",
          "Rings rare ilvl30+: Light Radius10-15% each, life60+, resistances35%+ total. Prismatic Ring req35: +7-10 all elemental implicit, Light Radius12-15%, life50+.",
          "Belt rare Plate/Ornate req25/31 ilvl30+: 2 charm slots, life80+, resistances30%+. Boots Hunting Shoes req33/26DexInt: movement20%+ (25% tier ilvl46+), life60+.",
          "Gloves: KEEP Candlemaker (doubled Flammability boosts Radiance). Swap 33+ only rare Goldcast Cuffs/Intricate Gloves life60+, cold+lightning35%+; weak ignites = Candlemaker back.",
          "Body rare Wayfarer Jacket req28 or Cloak of Flame req22 only if cold/lightning stay75 without body."],
  "gems":([ "Incinerate real gem lvl31/57Int tier9: move Burgeon I/Ignite I/Searing Flame I/Considered Casting over. Pre-fuel Elemental Weakness x2-3. Candlemaker GLOVES stay equipped.",
           "Living Bomb tier3: boss seed, level after Radiance/Incinerate."] if boss=="Incinerate" else
          ["Flameblast later 53; until then Candlemaker Incinerate boss. Living Bomb tier3 seed optional.",
           "Solar Orb from Searing Touch for packs/boss centre."]),
  "gems_extra":["Area33+ tier3 upgrades: Swift Affliction II, Ignite II, Searing Flame II (copies per skill).",
           "Spirit 60-90: Mana Remnants30; at 90+ add Blasphemy60 + Elemental Weakness INSIDE it. Second EW copy self-cast for fuel. Aura supports later Ritualistic Curse + Magnified Area II; Heightened/Unleash only self-cast copy."],
  "tree":["Core finish: Melting Flames, Fulmination, Pyromancer, Slow Burn, Firestarter. Jewel socket: rare Sapphire Jewel ignite magnitude + ailments faster + life/resistance. Right-click removes jewel free."],
  "ascendancy":"2nd: Wisdom of the Maji (Bonded rune/idol mods).",
  "campaign":"Act3 Venom Draught of the Veil: 30% Elemental Ailment Threshold (respecable Passive screen/Hooded One). Blackjaw +10% fire res. Spirit skull Act3 +30.",
  "rotation":("Boss: Frost Bomb -> Living Bomb -> Elemental Weakness x2-3 fuel -> Incinerate channel in Radiance range, release to dodge." if boss=="Incinerate" else "Boss: Frost Bomb -> Flameblast/Solar Orb, stay in Radiance range."),
  "extras":"Anoint later Chakra of Sight +30% Light Radius (Liquid Despair+Despair+Disgust) on Beacon/Fireflower, not tree (22pts waste).",
  "buyOrder":"1 Beacon -> 2 Light Radius ring -> 3 2-charm belt -> 4 Hunting Shoes. Downside: Beacon/Fireflower-type uniques drop life/resistance, recheck 75/75/75."},
 {"stage":"Stage 4 · Levels 46-56 · Jack now","levels":"46-56",
  "goal":"Solerai's belt, tier4 supports, Fireflower test safely. You are here (56).",
  "gear":["Belt Solerai's Radiance req45: MUST 2-3 charm slots, accept low roll Light Radius10-14%, fire30-39%, ignites80-89% faster Blinded, Blazing Glare granted. Downside no life/cold/lightning. Perfect18%+/Blazing19 at 6-20 Divine = SKIP. Interim rare Plate Belt req25 ilvl30+ 2 slots life70+ cold/lightning25%+.",
          "Body Cloak of Flame req22: 50% physical taken as fire, fire40%+, reduced ignite40%+, 2 sockets. If sockets filled (cold/lightning18% + Bonded life/mana) DO NOT overwrite runes.",
          "Boots Velour Shoes req54/40Dex40Int: movement25%+, life60+, cold/lightning30%+. Check Dex40 first.",
          "Amulet Fireflower req52: +4 Fire Skills, Spirit10-15, mana regen30-40%, Chakra anoint +30% Light Radius. DOWNSIDE 100 fire/ignite (120 at 20% quality) = 25-30 taken/enemy at 75% fire res, pack20 ~500-600 burst.",
          "Ring Prismatic req35 Light Radius12-15% life50+; Cracklecreep other slot."],
  "gems":["Area45+ tier4: Searing Flame III x2 copies (Radiance+Incinerate), Burgeon II (Incinerate). Need 3x Uncut Support IV.",
          "Greater Jeweller's Orb area45+ = 4th Radiance socket Fire Attunement (skip if corrupted 4 already).",
          "Blazing Glare (Solerai's): Fire Exposure sockets HERE, not Incinerate. Elemental Focus in Blazing Glare so weak ignite does not replace yours (POSA/ExFluent).",
          "Spirit 90-100: Blasphemy60+EW inside + Mana Remnants30 ON. Check G panel reservations."],
  "tree":["Refund: Self Immolation without One With Flame+Heatproof, spell/crit, Chakra on tree, Turning Seasons later -> Sacred Flow.",
          "Order 56-65: Mind Over Matter if mana ready -> One With Flame -> Self Immolation only at 135% reduced ignite on you -> jewel sockets -> Searing Heat."],
  "ascendancy":"3rd: Sacred Flow +40 Spirit/empty charm slot (value grows with empty slots). Refund Turning of the Seasons for it when slots exist.",
  "campaign":"Act4 Kaom vs Rakiata conditional: Kaom +30% Armour/Evasion/ES hybrid; Rakiata 15% Armour applies Elemental + Deflection armour/block (POSA). Respecable, swap by gear. Ancient Vows/Sun already +1 charm.",
  "rotation":"Dense packs: Beacon of Azis, walk Radiance+Blasphemy. Boss/sparse: Fireflower. Do not sprint into packs.",
  "extras":"Charm Ruby Charm req5 +25% fire res, enchant Also grants Guard300+ (Jack Guard327/23Chaos good). Charges20/40, 4s = 2 triggers, drain fast = normal. Guard absorbs hits before life/ES, not DoT. Leech/regen do NOT fix Fireflower (Radiance DoT, endgame regen ~4.5).",
  "buyOrder":"1 Ruby Guard charm (done) -> 2 Solerai's low-roll 2-slot OR interim Plate -> 3 Prismatic Light Radius ring -> 4 Velour25%. Skip Magnum Opus now (~9-10 Divine), skip Idol into filled Cloak sockets."},
 {"stage":"Stage 5 · Levels 57-65 · Maps entry","levels":"57-65",
  "goal":"Cap resistances for maps (-60 penalty, need 135 total/element before rewards), wand+shield option opens.",
  "gear":["Weapon keep Searing Touch until Radiance kills packs alone, then Ashcaller wand + Svalinn shield req60/64Str Cast on Block Contagion (POSA) OR Runeseeker's Call req65/114Int + Sunsplinter (ExFluent, +2 Fire, max res).",
          "Helmet Radiant Grief cap18-19 uncorrupted replacement later; Perfect Jeweller's area65+ = 5th socket Fire Mastery. Corrupted 4-socket keep until then.",
          "Gloves rare ailment: ignite magnitude20%+, ailments faster, life70+, resistances. Commander Gauntlets/Signets style endgame, Embroidered req54 budget only.",
          "Boots movement25-30%, life70+, chaos res start 30%+. Belt Solerai's 2-slot must."],
  "gems":["Area55+ tier5: Ignite III + Fire Mastery copies (Radiance+Incinerate/Flameblast). Perfect Jeweller's area65+ 5th socket.",
          "Radiance endgame: Scouring Flame (tier0 Verisium/trade, replaces Searing III, never both) or Searing Flame III + Ignite III + Swift Affliction II + Fire Attunement + Fire Mastery.",
          "Cast on Block (Svalinn): Contagion inside trigger + Magnified Area II + Boundless Energy II + Energy Retention. Contagion is skill in trigger, not support."],
  "tree":["Jewel sockets x3: Sapphire/Ruby jewels ignite magnitude + ailments faster + life/resistance; Time-Lost expensive later.",
          "Mind Over Matter only if mana pool/regen ready (50% less mana recovery downside)."],
  "ascendancy":"4th: Avatar of Evolution (physical taken as elemental + Adaptation). POSA four complete: Reactive Growth, Wisdom of the Maji, Sacred Flow, Avatar of Evolution.",
  "campaign":"All campaign rewards claimed: Veil, Kaom/Rakiata by gear, Sun/Ancient Vows charm, Spirit skulls. Respec choices free on Passive screen.",
  "rotation":"Maps: walk Radiance, Blasphemy aura, boss Frost Bomb + boss skill. GPU-light: avoid Contagion/Wildfire + Flameblast spam dense if GTX1660S heats.",
  "extras":"Runes Desert/Greater Desert weapon; armour resistance runes to cap, then life. Charm Ruby Guard + Staunching/Thawing swap by boss.",
  "buyOrder":"1 resistance cap -> 2 Solerai's 2-slot -> 3 wand/shield OR Runeseeker's -> 4 ailment gloves. Screenshot price+resistances before Divine buys."},
 {"stage":"Stage 6 · Levels 66-80 · Magnum setup","levels":"66-80",
  "goal":"Fireflower permanent via Magnum Opus Guard, Light Radius 100%+.",
  "gear":["Amulet Fireflower +4/+5, anoint Magnum Opus (replaces Chakra: one anoint/amulet). Recipe Potent Liquid Ferocity -> Liquid Despair -> Concentrated Liquid Isolation, ~9-10 Divine snapshot.",
          "Charm slots total4: Solerai's2 + Ancient Vows1 + Idol of Maxarius body1. Only Ruby Charm Guard480+ equipped, 3 slots EMPTY (+100% Charm Effect/empty, Sacred Flow +40 Spirit/empty).",
          "Body Cloak of Flame with Idol socket only if empty socket; filled sockets do not overwrite. Max fire res76-79% target.",
          "Rings Light Radius15%+ each, life70+, resistances, rarity later. Belt Solerai's Light Radius18%+ now worth paying."],
  "gems":["All tier5 supports done. Quality: Radiance/Incinerate/Flameblast gems first, Blasphemy/EW second.",
          "Spirit: Sacred Flow empty slots fund Blasphemy+Mana Remnants+extra aura; check unreserved mana for MoM."],
  "tree":["65-90 order: Smoke Inhalation -> Incendiary -> Arsonist -> Illuminated Crown (Light Radius) -> Dependable Ward (chaos). Self Immolation safe at 135% reduced ignite on you, Molten Carapace always up via Fireflower."],
  "ascendancy":"POSA four locked. No Turning of the Seasons.",
  "campaign":"No new rewards; respec Kaom->Rakiata if armour/block gear arrives.",
  "rotation":"Walk packs Fireflower ON, Guard auto-triggers from self-hit. Boss single casts, GPU-light.",
  "extras":"Jewels ignite/ailments faster, Pale Sovereign/Time-Lost luxury. Anoint Magnum only, Chakra moves to helmet Raven-Touched Shard luxury later.",
  "buyOrder":"1 Magnum Opus -> 2 Ruby Guard480+ -> 3 Idol of Maxarius (empty body socket) -> 4 Light Radius rings. Downside: empty charm slots = no bleed/freeze charm, swap for bosses."},
 {"stage":"Stage 7 · Levels 81-90+ · POSA endgame target","levels":"81-90+",
  "goal":"POSA_HoboMaxxing lvl91: Radiance25, 1.8M DoT, rarity106%, res75/75/75/16 chaos, life1552, armour1307, block55%.",
  "gear":["Helmet Radiant Grief cap20 (Perfect Flux 78-84), 5 sockets, Light Radius30% fixed.",
          "Weapon Ashcaller+Svalinn Cast on Block (POSA) or Runeseeker's Call+Sunsplinter (ExFluent 505k). Pick one path, do not buy both.",
          "Fireflower +5/+6 luxury, Magnum Opus, Solerai's 2-slot high Light Radius, Cloak of Flame, ailment gloves, movement30% boots, rarity100%+ last (damage/defence first).",
          "Rings/amulet rarity only after resistances/life/Light Radius capped. Chaos res raise from POSA16 toward 75 for pinnacle."],
  "gems":["Radiance25 via helmet20 + Fireflower + Fire Mastery. Supports Scouring/Searing III, Ignite III, Swift II, Fire Attunement, Fire Mastery.",
          "Boss Flameblast (POSA) or Incinerate (Solar) full tier5. Cast on Block Contagion auto spread."],
  "tree":["123/123 POSA order complete. Tempered Defences/Knight of Tarcus swap only if armour/block gear, dropping faster-ignite notables is trade-off."],
  "ascendancy":"Reactive Growth, Wisdom of the Maji, Sacred Flow, Avatar of Evolution.",
  "campaign":"Veil, Rakiata (armour/block POSA), Sun Clan charm. All respecable.",
  "rotation":"Walking simulator: Radiance+Blasphemy+Guard auto, Flameblast/Incinerate bosses only. GPU-light single casts.",
  "extras":"Endgame jewels/runes/anoint luxury last: Legacy of Candlemaker rune, Raven-Touched Chakra helmet, Time-Lost jewels. Prices volatile, screenshot first.",
  "buyOrder":"1 cap20 helmet/5th socket -> 2 Fireflower+5 -> 3 rarity gear -> 4 luxury jewels/runes. Downside: rarity gear drops life/resistance, recheck caps every swap."},
    ]

for bid,boss in [("radiance-shaman","Flameblast"),("solar-furnace-shaman","Incinerate")]:
    b=[x for x in d["builds"] if x["id"]==bid][0]
    det=b["detail"]
    sg=stages(boss)
    for s in sg: s["gems"]=s.get("gems",[])+s.pop("gems_extra",[])
    det["stepByStepGuide"]=sg
    det["stepByStepNote"]=("Detailed step-by-step full guide, levels 1-90+, checked 2026-12-23 vs poe2db.tw, "
      "ExFluent Mobalytics Dec 21, poe.ninja POSA_HoboMaxxing lvl91 (endgame target). "
      "Gear minimums are derived shopping floors (wear 10-20 levels); prices volatile, screenshot before buying. "
      "GPU-light for GTX 1660 SUPER: Radiance walking, boss single casts.")
    # fix known wrong gem pick line
    for p in det.get("gemPickOrder",[]):
        if "Candlemaker gloves retired" in p.get("why",""):
            p["why"]=p["why"].replace("Candlemaker gloves retired.","Candlemaker GLOVES stay equipped (doubled Flammability boosts Radiance); swap only to rare life60+/cold-lightning35%+ gloves.")
    # leveling summary lines per stage for roadmap
    det["leveling"]=[f"Levels {s['levels']}: {s['goal']}" for s in det["stepByStepGuide"]]

P.write_text(json.dumps(d,indent=1,ensure_ascii=False))
print("step guide added both builds")
