#!/usr/bin/env python3
"""Endgame guides hub: all trees + endgame content for Jack lvl76 Radiance Shaman.
Research 2026-12-27, patch 1.0.1. Local only; push is a separate Jack tap.
Writes guideDetail.endgame into data/knowledge.json + endgame-guides-draft.md.
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "data/knowledge.json"
d = json.loads(P.read_text())

def S(creator, title, url):
    return {"creator": creator, "title": title, "url": url}

OFFICIAL = S("GGG official", "Patch 1.0.1 notes", "https://pathofexile2.com/community/post/24252")
POE2DB = S("poe2db", "Version 1.0.1 / item and node data", "https://poe2db.tw/Version_1.0.1")
MOB_END = S("Mobalytics Asmodeus (Dec 2026)", "Endgame progression", "https://mobalytics.gg/poe-2/guides/endgame-progression-asmodeus")
MOB_TAB = S("Mobalytics (Dec 9 2026)", "Tablets guide", "https://mobalytics.gg/poe-2/guides/towers-and-tablets")
RAIDDEX = S("RaidDex (Dec 26 2026)", "Atlas passive tree order", "https://raiddex.com/en/path-of-exile-2/guides/atlas-passive-tree")
POEXILE = S("PoExile (Dec 12 2026)", "Atlas tips checked 1.0", "https://poexile.com/news/2026-12-12-maxroll-atlas-tips/")
WGE_MECH = S("Worst Guides Ever (Dec 2026)", "Which league mechanic first", "https://worstguidesever.com/poe2-which-league-mechanic-first/")
WGE_TAB = S("Worst Guides Ever (Dec 25 2026)", "Precursor Tablet crafting and prices", "https://worstguidesever.com/poe2-precursor-tablet-crafting-guide/")
MAGIC = S("MagicFinder (Dec 2026)", "Atlas passive tree", "https://magicfinder.io/poe2-atlas-passive-tree")
NINTH = S("Ninth Sky Games (Dec 2026)", "Endgame league mechanics", "https://ninthskygames.com/en/poe2/guides/poe2-endgame-league-mechanics")
GAMER = S("GamertagMythras (Dec 2026)", "Atlas passive tree", "https://gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-atlas-passive-tree")
WGE_ABYSS = S("Worst Guides Ever (Dec 2026)", "Abyss farming strategy", "https://worstguidesever.com/poe2-abyss-farming-strategy/")
EXILE_BREACH = S("ExilesBase (Dec 2026)", "Breach farm 1.0", "https://exilesbase.com/blog/poe2-breach-farm-1-0")
CONQUEST_EXP = S("ConquestCapped (Dec 2026)", "Expedition farming Atlas", "https://conquestcapped.com/guides/path-of-exile-2/expedition-farming-atlas/")
WGE_TEMPLE = S("Worst Guides Ever (Dec 2026)", "Temple / Citadel farming", "https://worstguidesever.com/poe2-temple-citadel-farming-guide/")
POEGURU = S("PoEGuru (Dec 27 2026)", "Faction castle counts", "https://poeguru.com/factions")
WIKI_WAY = S("poe2wiki", "Waystone tiers and revives", "https://www.poe2wiki.net/wiki/Waystone")

GUIDES = []

# ---------------------------------------------------------------- Atlas core
GUIDES.append({
 "id": "atlas-core-tree",
 "title": "Atlas Core Tree — 75 Points",
 "rank": "DO FIRST · parallel with everything",
 "intro": "The core Atlas tree makes maps pay more; it does not make your character stronger. 75 points fill the whole tree, so order matters only while climbing. Open it with Ctrl+U and use the search box for every name below.",
 "checklist": [
  "Points come from Fortress maps with icons and quest objectives. Plain maps give 0 core points. More points exist than the 75 needed, so most icon maps are optional.",
  "Treat every allocated point as permanent: most guides say core points cannot be refunded. The 30 multi-choice nodes are the real choices and can be switched free.",
  "Choice nodes: take Rarity first. Pack Size only if GPU temperature and FPS stay fine. Monster Effectiveness last — it is danger, not free loot.",
  "League trees (Expedition, Abyss, Ritual, Breach, Delirium, Fate of the Vaal) have separate points. They never fill these 75."
 ],
 "sections": [
  {"title": "Order — first 15 points", "intro": "Search each name in the Atlas tree and click the path. Totals are cumulative points when the node is reached in the common route.",
   "ordered": [
    "Eons of Contamination (about 3 total): 110% increased magic monsters, +10% Waystones from map bosses, Irradiated Tablets can drop.",
    "Eons of Domination (about 6 total): +10% Waystones, boss rarity, Overseer Tablets from Powerful Map Bosses. Overseer forces a Powerful Boss, the best climbing tablet.",
    "Adaptive Biology (about 8 total, Gateway area level 70+): +10% Tablets, +10% Waystones, rare monsters gain modifiers and better loot. First real danger jump — test one map after taking it.",
    "Eons of Escalation (about 10 total): 75% increased rare monsters, 1 rare monster duplicated, +10% Waystones. Take after Domination, not before, while cold/chaos resistance is still being fixed.",
    "Mutating Monsters (about 16 total): another rare-modifier and Waystone step. Only when Tier 6-10 rares die while walking.",
    "Environment of the Exceptional (about 15-20 total, Burning Monolith area level 75+): Rare Tablets gain an extra modifier, Exceptional items can drop, +15% Waystones. This is the Tier 11+ farming unlock."
   ]},
  {"title": "Early helpers and late nodes",
   "list": [
    "Fellow Outcasts (Rogue Exiles) and Serle's Legacy (Summoning Circles) help the tier climb at low density; Scattered Relics and Seasonal Blessing (Shrines) are safe buffs with no dense packs.",
    "Energised Runes, Edict's Aftermath, Multi-Dimensional Lattice and Seasonal Blessing appear in the alternative first-10 route — same goal: Waystone sustain and low-density rewards before rare-monster scaling.",
    "Gateway maps at area level 70+ open Adaptive Biology and Mutating Monsters. Burning Monolith at area level 75+ opens Environment of the Exceptional, Spires of the Precursors and Healing the Land.",
    "Healing the Land: Cleansed monsters can drop Fracturing Orbs. Valuable, but later — do not detour for it while still climbing tiers.",
    "Fortress halls open Matriarch's Power, Patriarch's Power and Divine Power: boss-loot nodes for the late tree. Divine Power also feeds Exceptional/Rare tablet value.",
    "Leave Azmeri Spirits and extra Rogue Exile density for last if the GPU complains; they add bodies, not sustain."
   ]},
  {"title": "Choice nodes — what to pick",
   "table": {"head": ["Choice", "Pick now", "Switch later when"], "rows": [
    ["Rarity vs Pack Size vs Effectiveness", "Rarity — no downside", "Pack Size only if FPS/temperature fine; Effectiveness only when Tier 15 rares die in seconds"],
    ["Biome mastery choices", "Non-Effectiveness option", "Effectiveness after 5x Tier 11 deathless"],
    ["Tablet / Waystone choices", "Waystone sustain first", "Tablet quantity once sustain is banked 10+ stones"]
   ]}},
  {"title": "For Jack specifically",
   "list": [
    "Level 76 still climbing from Tier 1: Eons of Contamination, then Eons of Domination, then Adaptive Biology at Tier 6+, then Eons of Escalation. Do not take Effectiveness while cold and chaos resistance are unconfirmed.",
    "Waystone sustain nodes stack to about 65% increased Waystones from bosses: three Eons at 10% each + Adaptive Biology 10% + Mutating Monsters 10% + Environment of the Exceptional 15%.",
    "If a node name is not found by search, screenshot Ctrl+U — do not guess-click a path, points may not refund."
   ]}
 ],
 "gaps": [
  "Atlas refund rules conflict across guides; treat allocation as permanent and only multi-choice switches as free.",
  "Exact cumulative point totals vary by pathing route; node names and order are the reliable part.",
  "Arbiter repeat-point claims conflict; do not plan around repeat boss points for the core tree."
 ],
 "sources": [RAIDDEX, POEXILE, MAGIC, GAMER, MOB_END, POE2DB]
})

# ---------------------------------------------------------------- Masters
GUIDES.append({
 "id": "atlas-masters",
 "title": "Atlas Masters — Hilda, Doryani, Jado",
 "rank": "HILDA NOW · DORYANI for hard maps · JADO later",
 "intro": "One master is active at a time and you can switch free before a map. Each board has 12 options in 4 rows of 3, and 4 points total. Masters are a per-map tool, not a permanent build choice.",
 "checklist": [
  "Hilda while climbing tiers: Mighty Prey first — 25% chance a normal map boss becomes a Powerful Map Boss, which drops a Waystone one tier higher.",
  "Doryani for dangerous 5-6 modifier Waystones: Stitch the Flesh gives +1 revive. Also check his shop every level-up for a Waystone one tier below your highest completed, up to Tier 14.",
  "Jado for tablet setups later: In The Wrong Hands, Unforeseen Threats, Partial Translations.",
  "Switch master before opening the map, never after. One master active at a time."
 ],
 "sections": [
  {"title": "Hilda's Hunting — your board now",
   "intro": "Unlocked at her campsite south-west on the Atlas; more points from Great Beasts, later tiers reported around Tier 5/10/15. You have 1 point: Mighty Prey.",
   "table": {"head": ["Row", "Options (left to right)", "Jack pick"], "rows": [
    ["Row 1", "Breeding Season · Mighty Prey · Scarred Lands / Contagious Carrion (name conflict in guides)", "Mighty Prey first, Breeding Season second"],
    ["Row 2", "Soul Eaters · Dangerous Game · Will of the Draíocht", "Only if a later point is free; boss danger options are not relax"],
    ["Row 3", "Lethal Adaptation · Call of the Spirits · Ancient Inscriptions", "Ancient Inscriptions for general farming"],
    ["Row 4", "Gutting and Skinning · Claimed Territories · Patient Battue", "Gutting and Skinning relax; Patient Battue only when bossing easy"]
   ]},
   "list": [
    "General 4 points: Mighty Prey, Breeding Season, Ancient Inscriptions, Patient Battue.",
    "Boss-farm variant: Mighty Prey, Breeding Season, Gutting and Skinning, Patient Battue.",
    "Downside: Mighty Prey makes the boss harder one map in four. That is the price of the +1 tier Waystone."
   ]},
  {"title": "Doryani — safety and shop",
   "list": [
    "Unlock path reported: cleanse Corrupted Nexus maps three times, then Immured Fury. Verify the quest text in game before spending Waystones on it.",
    "Stitch the Flesh: +1 revive, maximum 6. This is the single best safety node for 5-6 modifier Waystones and first attempts at a new tier.",
    "Improved Calibration: tablet/map quality support for farming setups.",
    "Head of the Snake: pinnacle bosses can drop an extra unique, but no revives. Endgame only — never while learning a boss.",
    "Shop rule: every level-up, check Doryani. He sells one Waystone a tier below your highest completed tier, up to Tier 14, and stock refreshes on level."
   ]},
  {"title": "Jado — tablet setups",
   "table": {"head": ["Row", "Options (left to right)", "Jack pick"], "rows": [
    ["Row 1", "Unexpected Missions · In The Wrong Hands · Trove Seekers", "In The Wrong Hands"],
    ["Row 2", "Unforeseen Threats · Mysterious Gifts · Secrets of the Azmeri", "Unforeseen Threats"],
    ["Row 3", "Partial Translations · Long Days · Stolen Relics", "Partial Translations for tablet setups"],
    ["Row 4", "Ancient Activations · Keen Appraisal · Untold Histories", "Late, by tooltip"]
   ]},
   "list": [
    "Unlock areas reported: Sealed Vault, Jade Isles, Sacred Reservoir, Derelict Mansion at Tier 6+. Do these when the Atlas path reaches them; do not detour at Tier 1.",
    "Jado pays when running 2-3 tablets per map. While climbing with 1 tablet, Hilda and Doryani pay more."
   ]},
  {"title": "Which master before which map",
   "table": {"head": ["Map", "Master", "Why"], "rows": [
    ["Climbing, boss node", "Hilda — Mighty Prey", "25% Powerful Boss, +1 tier Waystone"],
    ["New highest tier, first try", "Doryani — Stitch the Flesh", "+1 revive while learning"],
    ["5-6 modifier Waystone", "Doryani — Stitch the Flesh", "Death does not end the map as fast"],
    ["Tier 11 farm, 2 tablets", "Hilda general or Jado tablet setup", "Loot per map, sustain already banked"],
    ["Pinnacle boss, deathless known", "Doryani — Head of the Snake", "Extra unique chance, no revives accepted"]
   ]}}
 ],
 "gaps": [
  "Whether the 4 points must be one per row or can mix opened rows conflicts: Mobalytics/PoExile-style guides say opened options can mix; others say one per row. Trust the in-game board highlighting.",
  "Hilda row 1 right option name conflicts: Scarred Lands vs Contagious Carrion. Read the tooltip in game.",
  "Master point unlock tiers (about Tier 5/10/15 for Hilda) are guide-reported, not confirmed from your board."
 ],
 "sources": [MOB_END, POEXILE, MAGIC, GAMER, POE2DB]
})

# ---------------------------------------------------------------- Expedition
GUIDES.append({
 "id": "expedition-tree",
 "title": "Expedition Tree — 24 Points",
 "rank": "1ST LEAGUE TREE · best relax / GPU-safe",
 "intro": "Expedition is the first league tree to fill: you choose the explosion chain, see rewards before detonating, there is no timer, and Radiance kills unearthed packs while you reposition. Smallest tree at 24 points.",
 "checklist": [
  "Start: Farrow quest, then Ruins of Kingsmarch south-east on the Atlas. Grand Expeditions open from Tier 6 Waystones upward.",
  "Points: marked maps around the hub give 1 each; Runic Book of Knowledge I-IV give 2 each; Expedition bosses give 6 each and are exempt from the 1.0 reduction to 3.",
  "Keep Double or Nothing on Nothing while gearing. Double is the main self-inflicted difficulty spike.",
  "Rewards: currency chests, runes, Verisium, Logbooks, Perfect Flux as the large ticket. Verisium Remnants craft Kalguuran gems such as Scouring Flame."
 ],
 "sections": [
  {"title": "Node order — relaxed",
   "ordered": [
    "Steady Development — extra Explosive early for easier routing; switch to extra Verisium Remnant later for Grand Expedition farming.",
    "Strategic Advantage — choose Impact while monsters feel tanky: Runic monsters spawn missing 20% Life. Choose Speed later when clear is comfortable.",
    "Sown Seeds — 50% increased Logbook chance per Runic modifier. Logbooks gate Grand Expeditions, so this is sustain.",
    "Expanding Territory — more Expedition encounters while learning; extra-Remnant chance later.",
    "Feeling Lucky? — access to Liquid Verisium for rerolling bad large Remnants.",
    "Calculated Investment — Power early; Quantity only on long, safe chains.",
    "The Quest Continues — Grand Expeditions can have up to 3 modifiers and +1 area level. Take when Grand Expeditions already feel safe.",
    "Double or Nothing — keep Nothing. Double adds inherited Runic modifiers to everything after it.",
    "Cultivate the Sea — late biome synergy only; skip unless following a specific biome farm."
   ]},
  {"title": "How to run it with Radiance",
   "list": [
    "Plan the chain to chests and Remnants first, detonate, then walk the chain. Do not greed for every chest if the Remnant modifiers are bad for you.",
    "Tablet stacking: 1 Expedition Tablet = one Expedition; 2 adds a Remnant and density; 3 adds a second Expedition; 4 adds another Remnant. Relax setup is 1-2 tablets.",
    "Rumours: Fallen stars (Moor of Fallen Skies) always — Perfect Flux source. Unknown ruins yes. Any Logbook with 3+ rumours yes.",
    "Bosses: Medved, Vorana, Uhtred, Olroth from Logbooks; the Aberration at the Verisium Crater via Shattered Triskelion. Each boss is a large point chunk, so do them when the map tier feels safe, not before.",
    "Skip: Remnant chains offering modifiers you cannot handle, and Double chains while cold/chaos resistance is unconfirmed."
   ]},
  {"title": "Sell or keep",
   "list": [
    "Expedition Tablets are relatively cheap — use them, do not hoard.",
    "Sell excess Logbooks only after the tree and quest chain are done.",
    "Optimized Tier 15 Grand Expedition estimates around 5 Divine/hour exist in guides; that is not a level 76 expectation. Your value now is safe points, runes and Verisium."
   ]}
 ],
 "gaps": [
  "Boss point count conflicts: four leaders at 6 each, or four plus the Aberration at 6 each; one guide says four Aberration kills complete the tree. Usable rule: 6 per Expedition boss, repeatable — verify first-kill sequence in game.",
  "Some Maxroll-derived pages describe Expedition as quest-only; named-node lists and planner data support the 24-node tree used here."
 ],
 "sources": [CONQUEST_EXP, WGE_MECH, NINTH, POE2DB]
})

# ---------------------------------------------------------------- Ritual
GUIDES.append({
 "id": "ritual-tree",
 "title": "Ritual Tree — 36 Points",
 "rank": "RELAX ALTERNATIVE · run when it appears",
 "intro": "Ritual is a small circle that suits a walking damage aura: kill inside, spend Tribute at the altar, defer or reroll valuable Favours. No whole-map timer. The danger is concentrated rares around you.",
 "checklist": [
  "Hub: Caer Tarth west on the Atlas, Aoife questline. Marked maps give 1 point each; Ritualistic Book of Knowledge I-IV give 2 each; the Bodach pinnacle gives 3 per kill, area owner only.",
  "King in the Mists is reached with An Audience with the King. Head of the King starts Rite of the Nameless across 5 maps, 6 with Ongoing Chants, ending at the Bodach.",
  "Run altars in maps that are already safe. Skip an altar if the first kill ate most flask charges or it holds several dangerous rares.",
  "Rewards: Tribute for Omens and uniques. Sell valuable Omens instead of holding for speculation."
 ],
 "sections": [
  {"title": "Node order",
   "ordered": [
    "Patient Devotion and Tempting Offers first in the farming route: more and better altar choices before monster scaling.",
    "Reborn in Shadow, then Bring Forth the Unseen — early core of the Maxroll-derived route.",
    "Royal Tithe — Tribute economy. Farming guides put Royal Tithe, Ongoing Chants and Invigorated Sacrifices early for more Favours.",
    "Hour of the Nameless, then Ongoing Chants — take Ongoing Chants before buying your first Head of the King, so the Rite runs 6 maps.",
    "Umbral Gathering, then Tempting Offers if not already taken.",
    "Magnanimous Offerings and Mysterious Rites after the Bodach — post-pinnacle value.",
    "Traveller's Woe keystone: Tainted rewards for belts, charms and flasks. Invigorated Sacrifices keystone for Favour volume.",
    "Spreading Darkness after the pinnacle. Royal Tithe / Prayer and Pledge finishing nodes last."
   ]},
  {"title": "Radiance fit and downside",
   "list": [
    "Good: packs revive inside one circle and walk into Radiance; no chasing, few buttons.",
    "Downside: repeated killing in a confined area, dangerous rares concentrated on you, and a shopping decision at every altar.",
    "Do not buy Ritual Tablets while Abyss or Expedition is the active farm. Ritual Tablets sell well; snapshot value up to about 88 Exalted for good ones on Dec 24-25.",
    "Large-ticket snapshot Dec 24-25: Omen of Chance about 10.9 Divine, Omen of Sinistral Annulment 5.6, Omen of Whittling 3.9. Prices move; recheck trade before selling."
   ]}
 ],
 "gaps": [
  "Node order differs between Maxroll-derived and farming guides; both agree favour/Tribute quality beats monster-strength nodes for a relaxed build.",
  "Omen prices are Dec 24-25 snapshots, not live prices."
 ],
 "sources": [WGE_MECH, NINTH, MAGIC, POE2DB]
})

# ---------------------------------------------------------------- Abyss
GUIDES.append({
 "id": "abyss-tree",
 "title": "Abyss Tree — 35 Points",
 "rank": "2ND LEAGUE TREE · after Expedition",
 "intro": "Abyss monsters emerge and come to Radiance, which fits a walking aura, and the drops are steady crafting currency: bones for Desecration, Omens, Essence of the Abyss. Delay effectiveness scaling and the boss.",
 "checklist": [
  "Hub: Well of Souls east on the Atlas; marked Abyssal Ravines/Fissures give 1 point each; Lightless Book of Knowledge I-IV give 2 each; Vessel of Kulemak gives 3 per kill, area owner only.",
  "Tasgul and Vandroth drop Kulemak's Invitation. The invitation is reported to need area level 79 — sell it until Tier 15 content is comfortable.",
  "Bones desecrate armour, weapons, jewellery, jewels and Waystones; reveal at the Well of Souls and choose 1 of 3 modifiers.",
  "First major choices are reachable in roughly the first 8-20 points, so Abyss pays before the tree is finished."
 ],
 "sections": [
  {"title": "Node order — relaxed",
   "ordered": [
    "Vile Treasures, choose Omens — 50% increased chance to find Omens.",
    "Balance of Power, choose Ulaman — currency chests and copied rares in Depths. Amanamu is the Omen-focused alternative in some setups.",
    "Strange Aversions — aligns faction chest types so Ulaman can provide Currency chests.",
    "From Below and Dark Depths — more pits per Abyss.",
    "Sprawling Rupture, Unholy Influence, Dark Bloodlines — more monsters and Abyssal/Lichborn modifiers. Take when pits die while walking.",
    "Lord of the Pit — start with Proliferation/scattered pits or extra-Abyss chance. Avoid the Agitation option early: Abyssal monsters gain 10% increased Effectiveness per closed pit, up to 100%. Profitable, anti-relaxed.",
    "Ghastly Relics / Shadow of Undeath for Desecration value, then Abyssal Ire last — Depths boss chance in area level 78+."
   ]},
  {"title": "Run, skip, sell",
   "list": [
    "Run marked Ravines for points; run ordinary Abysses with Abyss Tablets once Vile Treasures and Balance of Power are online.",
    "Skip/delay Vessel of Kulemak and high-effectiveness Lord of the Pit until comfortable in Tier 15 / area level 79.",
    "Sell high-value bones and Omens promptly. Dec 24-25 snapshot: Tecrod's Gaze about 23.2 Divine, Omen of Light 14.1, Ancient Jawbone 6.5, Ancient Rib/Collarbone about 2.2-2.5.",
    "GPU caution: repeated waves and Depths are fine alone; stacked extra pits plus copied rares is where temperature and danger rise."
   ]}
 ],
 "gaps": [
  "One patch-note-focused source found no non-boss Abyss point source in GGG notes; current guides and in-game-derived data report marked Ravines and Lightless Books — that is the practical route.",
  "Bone and Omen prices are Dec 24-25 snapshots."
 ],
 "sources": [WGE_ABYSS, WGE_MECH, NINTH, POE2DB]
})

# ---------------------------------------------------------------- Fate of Vaal
GUIDES.append({
 "id": "fate-of-vaal-tree",
 "title": "Fate of the Vaal — Temple Tree",
 "rank": "LATER · puzzle / building time sink",
 "intro": "Vaal Beacons in maps give Energised Crystals; 6 crystals open a Temple where you place and connect rooms, fight Architect Xipocado, and reach Atziri. Combat is manageable for Radiance, but the loop is building management, not relaxed mapping.",
 "checklist": [
  "Hub: Vaal Ruins / Lira Vaal north-east; maps inside or near the city feed the tree. Atziri gives 3 points per defeat. No separate Temple book was found.",
  "Collect crystals passively from beacons you meet. Build Temples in a planned session, not every map.",
  "Temple level follows the maps used for crystals. Current guidance: wait until about Tier 11 so the Temple can reach area level 75+.",
  "Quick Atziri route: about every 12 crystals from Tier 10+ maps. The full snake layout is a 20-30 hour building project — not relax, skip it."
 ],
 "sections": [
  {"title": "Node order",
   "ordered": [
    "Reduced Destabilization small nodes first, until at least about 10% total. Rooms surviving is the whole game.",
    "Stolen Authority — more Medallions for vault and room control.",
    "Offerings to the Queen and the remaining destabilisation smalls.",
    "Training and Preparation — +1 Temple area level.",
    "Military Reinforcements, Protected Treasures, Expanded Designs — room quality and survival.",
    "Secrets of the Ancients — check the tooltip first: 1.0.1 changed it and Hotfix 5 temporarily disabled its extra Restricted Room effect.",
    "Royal Prerogative, then Riches of the Empire — 15% chance to duplicate Temple currency; reported to require an Atziri defeat.",
    "Atziri's Assets — choose Temple Currency/Wealth for steady value; the unique option only for a deliberate jackpot hunt.",
    "Bloodrite Vestments for specialised builds. Lost Architect and difficulty nodes last, only for snake-layout builders."
   ]},
  {"title": "Temple loop in plain steps",
   "ordered": [
    "Run maps with Vaal Beacons, collect Energised Crystals until you hold at least 6.",
    "Open the Temple, place rooms so paths connect toward the Royal Access Chamber; keep valuable rooms away from destabilisation edges.",
    "Kill Architect Xipocado when he appears; use Medallions on the vault and on protecting key rooms.",
    "Reach Atziri, the Red Queen / Fell Serpent, when the layout allows. Her uniques and the Medallion vault are the payoff.",
    "Sell Temple Tablets if you are not building Temples; they sat in the under-30-Exalted group in the Dec 24-25 snapshot."
   ]},
  {"title": "Warnings",
   "list": [
    "One current guide flags a biome-room node as a trap: it can replace valuable Architect rewards with biome rooms, and spent points cannot be undone. Read every tooltip in this branch before allocating.",
    "Atziri's Communion was reported around 162 Divine on Dec 25. That is a jackpot, not steady income — do not budget around it.",
    "GPU load is mostly normal-map density. The cost is session time and decisions, not effects."
   ]}
 ],
 "gaps": [
  "Tree size conflicts: 36 nodes, 24 Atlas passives, or 18 notable/choice nodes depending how small nodes are counted. Do not quote 36 as certain without checking the in-game tree.",
  "Secrets of the Ancients extra Restricted Room was disabled by Hotfix 5 on Dec 25; recheck its tooltip after hotfixes."
 ],
 "sources": [WGE_TEMPLE, WGE_MECH, NINTH, POE2DB, OFFICIAL]
})

# ---------------------------------------------------------------- Breach
GUIDES.append({
 "id": "breach-tree",
 "title": "Breach Tree — 32 Points",
 "rank": "SHORT DOSES ONLY · GPU / chaos risk",
 "intro": "Radiance clear mechanically fits Breach — expanding packs walk into the aura — but density, timers and Hive escorts are the worst GPU and visual-clutter profile after Delirium. One tablet in a comfortable map, never triple-stacked.",
 "checklist": [
  "Hub: Monastery of the Keepers south; Breach Strongholds and marked maps give points; Otherworldly Book of Knowledge gives 2 each; Xesht gives 3 per kill, area owner only.",
  "Xesht access is reported via Breachlord Sac from Tul/Esh Hive Colonies, with Breachstone routes conflicting by version. Chaos resistance 50-75% before attempting him.",
  "Rewards: Hiveblood, Wombgifts for the Genesis Tree, Catalysts, Breach Splinters, Breachstones, Breachlord Sac.",
  "Sell surplus Wombgifts if you do not want Genesis Tree management. Breach Tablets are comparatively cheap, so burning one is fine."
 ],
 "sections": [
  {"title": "Node order — anti-rush first",
   "ordered": [
    "Moment of Risk — two additional rares when an Unstable Breach stabilises; Wombgifts can drop a level higher.",
    "Reality Wound — Breach takes 10 seconds longer to collapse. This is the anti-rush node; take it early.",
    "Breeding Program — choose Lavish Wombgifts for currency. Ornate only if deliberately growing amulets.",
    "Shape the Chains — start with Grow Quantity (+15% pack size) or an easier option. Switch to Empower Rares (+30% Rare effectiveness) only when rares die quickly.",
    "Essence Transference — chance for nearby Essences to become Essence of the Breach.",
    "Sole Purpose and the Hive branch — only if you enjoy Hive escort content.",
    "Growing Wealth, Exquisite Design, Diverse Control — Genesis Tree production scaling.",
    "Tear Open the Rift last — matters when spending Breachstones on Strongholds; some options need Xesht defeated first."
   ]},
  {"title": "Run, skip, sell",
   "list": [
    "Run: one Breach Tablet in an otherwise comfortable map, Reality Wound taken, no rare-effectiveness stacking.",
    "Skip: triple-Breach juicing, Hive-heavy sessions if FPS or temperature rises, and Xesht ticket farming — estimated about 1.8 Divine per point from ticket prices, marked maps are better.",
    "Dec 24-25 snapshot: Breachlord Sac about 5.4 Divine, Breachstone 1.1, Refined Reaver Catalyst about 0.2. Recheck before selling.",
    "Keystones on this tree: Breeding Program, Sole Purpose, Shape the Chains, Tear Open the Rift."
   ]}
 ],
 "gaps": [
  "Xesht entry item conflicts across versions (Breachlord Sac vs Breachstone routes); verify the current tooltip before buying a key.",
  "Prices are Dec 24-25 snapshots."
 ],
 "sources": [EXILE_BREACH, WGE_MECH, NINTH, POE2DB]
})

# ---------------------------------------------------------------- Delirium
GUIDES.append({
 "id": "delirium-tree",
 "title": "Delirium Tree — 31 Points",
 "rank": "SELL TABLETS FOR NOW · worst relax / GPU",
 "intro": "Delirium fog covers the whole map, every monster gets harder, and the timer pressures you to rush. Radiance can clear it when overgeared, but that is not relaxed or GPU-safe. Sell Delirium Tablets and fund Expedition/Abyss gear instead.",
 "checklist": [
  "Hub: Withered Willow south-west; delirious maps around the hub give points; Deranging Book of Knowledge I-IV give 2 each; Raven Trickster gives 3 per kill in 1.0 notes.",
  "Mirror of Delirium starts the fog; Grand Mirror is the stronger version. Simulacrum Splinters combine at 300 into a Simulacrum, seven waves.",
  "Raven's Reflection from Simulacrum bosses Kosis/Omniphobia leads to the Raven Trickster at the Withered Willow.",
  "Liquid Emotions instill amulets and modify jewels/Waystones — buy the ones you need, do not farm fog for them."
 ],
 "sections": [
  {"title": "Node order — if you do it later",
   "ordered": [
    "\"You can't scare me anymore!\" — first defensive step.",
    "\"Is this about me... or you?\" — enables/improves Simulacrum Splinter farming.",
    "\"I see your true nature now!\" — third named step.",
    "Recurring Nightmares — the sole keystone; changes how Grand Mirror fog spreads. Last, when fog maps are already comfortable."
   ]},
  {"title": "Run, skip, sell",
   "list": [
    "Run only enough quest steps to unlock instilling, then buy Liquid Emotions on trade.",
    "Skip Delirium Tablets and Simulacrum until resistances, damage and FPS are proven in Tier 15.",
    "Sell Delirium Tablets: most valuable surplus tablets in the Dec 24-25 snapshot, roughly 52-177 Exalted depending on quality/roll. Consistent ranking across sources: Delirium > Ritual/Abyss > Irradiated > Breach/Expedition/Temple.",
    "Snapshot: Simulacrum about 9.9 Divine, Concentrated Liquid Isolation 6.7, Concentrated Liquid Suffering 2.1, Potent Liquid Ferocity 1.8."
   ]}
 ],
 "gaps": [
  "Raven Trickster points conflict: Maxroll-derived material says 2 extra points, 1.0 summaries say 3 like other league pinnacles. This guide uses 3.",
  "Tablet prices conflict by currency and quality assumptions; ranking is consistent, exact values are not."
 ],
 "sources": [WGE_MECH, WGE_TAB, NINTH, POE2DB]
})

# ---------------------------------------------------------------- Faction
GUIDES.append({
 "id": "faction-castles",
 "title": "Conquerors Faction — Castles and Stronghold",
 "rank": "STAY MARAKETH · free rarity",
 "intro": "Your faction holds castles on the Atlas; every castle your faction holds gives all members +1% item rarity in maps. Maraketh held 37/100 on Dec 27, so +37% rarity free, no siege needed. Counts flip daily — do not switch chasing the leader.",
 "checklist": [
  "Maraketh Desert Rampart chosen. Dec 27 snapshot: Maraketh 37, Ezomyte 34, Karui 29 of 100 castles.",
  "Personal castle holder gets an extra +25% rarity, but defending against the server is not relax. Skip personal holding.",
  "Switching faction loses every stronghold building, with about an 8-hour cooldown reported. Switch only for friends or a sustained Maraketh collapse below about 20 castles.",
  "Commanders clear spare low Waystone maps in real time, including offline — the true relax farm of this system."
 ],
 "sections": [
  {"title": "Stronghold build order — Maraketh",
   "ordered": [
    "Javelin Range I — free first building.",
    "Spearfighter Garrison I — about 1,600 Supplies. Cheap troops first, always.",
    "Crimson Blade Hall I — about 2,400 Supplies.",
    "Trading Posts later — up to +70% all troop production in total. Production compounds; buy after troop buildings exist.",
    "Supplies build buildings, Gold recruits troops, battles cost Supplies. Keep a Supplies buffer before starting a building."
   ]},
  {"title": "Commanders and Hunting Grounds",
   "list": [
    "Commanders Althea, Vandros and Castrian can be sent to clear maps with spare Waystones and tablets. Send low-tier surplus stones you would never run yourself.",
    "Hunting Grounds appear near held castles, once per castle control; recapture resets them. Prefer Bloodbound Rogues, Feeder and Shrines modifiers.",
    "Avoid Bloodbound Invasion (+25 packs), Scouts (+15 packs) and Crimson Wildwood — density and GPU heat for little gain.",
    "Battles are a placement puzzle, not relax mapping. Do storyline and treasury battles only. Retry restores the army; losing does not delete troops in current guides."
   ]},
  {"title": "Story castles and rewards",
   "list": [
    "Story castle pairs reported: Rathmire/Eldra, Lazarin/Rithva, Morukoa/Laukoto, and Sevira with her signets. These feed Bloodvial and Forgemark crafting — see the Crafting guide.",
    "Maraketh flavour is disciplined skirmishers and lightning, fast-paced combat; rewards across factions are broadly equal, castle count is the real difference.",
    "Bloodvials and Forgemarks: save for item level 75+ gear you will wear 10-20 levels. Sell early ones and buy resistances first."
   ]}
 ],
 "gaps": [
  "Castle counts change hourly; the Dec 27 37/34/29 snapshot will move.",
  "Building costs are guide-reported; verify in the stronghold screen before spending Supplies.",
  "Battle troop-loss rules changed across versions; current guides say retry restores the army."
 ],
 "sources": [POEGURU, MOB_END, POE2DB]
})

# ---------------------------------------------------------------- Pinnacle
GUIDES.append({
 "id": "pinnacle-bosses",
 "title": "Pinnacle Bosses and Keys — Order",
 "rank": "TRIALS + EXPEDITION FIRST · sell keys you cannot win",
 "intro": "Every league tree ends at a pinnacle boss that gives 3 points to its own tree (Expedition bosses give 6). A key you cannot win is currency: sell it and buy resistances. Order below is by relax and GPU load for Radiance, not by reward size.",
 "checklist": [
  "Before any pinnacle: fire/cold/lightning capped at 75% in maps, chaos 40%+ and rising, deathless Tier 11, Doryani Stitch the Flesh for +1 revive where it applies.",
  "Boss points go to the player who opened the area. Do not pay for a carry expecting tree points unless you open it.",
  "Head of the Snake (Doryani) extra-unique with no revives is only for bosses you already kill deathless.",
  "If a key sells for more than your next gear upgrade, sell the key. Resistances first, trophies later."
 ],
 "sections": [
  {"title": "Boss order for Jack",
   "table": {"head": ["Order", "Boss", "Key / entry", "Why here"], "rows": [
    ["1", "Expedition leaders + Aberration", "Logbooks; Shattered Triskelion for Aberration", "Self-paced, 6 points each, no fog or timer"],
    ["2", "King in the Mists, then the Bodach", "An Audience with the King; Head of the King Rite of the Nameless", "Ritual circle suits Radiance; Bodach gives 3 Ritual points"],
    ["3", "Arbiter of Ash", "Quest fragments first; repeats need 3 Crisis Fragments", "Main Atlas quest boss at the Burning Monolith"],
    ["4", "Trialmaster / Zarokh", "10-round Chaos fates; Djinn Barya 75+ 4 floors", "Ascendancy points 7-8; see Trials guide"],
    ["5", "Atziri, Red Queen", "Temple path, about every 12 crystals from Tier 10+", "Puzzle time, not combat difficulty"],
    ["6", "Vessel of Kulemak", "Kulemak's Invitation, area level 79", "Wait for Tier 15 comfort; sell invitation until then"],
    ["7", "Olroth / Aberration repeats", "Logbook / Shattered Triskelion", "Expedition endgame farming"],
    ["8", "Xesht", "Breachlord Sac / Breachstone route (conflicts)", "Density plus chaos damage; chaos resistance 50-75% first"],
    ["9", "Raven Trickster", "Raven's Reflection from Simulacrum", "Delirium fog gate; last for GPU and relax"]
   ]}},
  {"title": "Arbiter keys in detail",
   "list": [
    "Arbiter of Ash: first kill is the Burning Monolith quest, fragments from Enigma Chambers. Repeats need 3 Crisis Fragments: Iron/Geonor Ancient, Copper/Jamanra Faded, Stone/Doryani Weathered.",
    "Arbiter of Divinity: Origin Tower, with Origin Core/Cradle/Spark naming conflicts across guides. Verify the exact key names on your Atlas before buying anything.",
    "Trialmaster: Cowardly, Deadly and Victorious Fates from 10-round Trial of Chaos runs.",
    "Zarokh: Djinn Barya level 75+ with 4 floors, Test of Time. Honour Resistance relics matter more than damage here."
   ]},
  {"title": "Boss method for Radiance",
   "list": [
    "Frost Bomb, then Living Bomb, then Incinerate while standing in Radiance range. Few buttons, same every boss.",
    "Trial bosses feel tanky because Honour and movement matter, not because Radiance level 21 base damage is small.",
    "Die twice to the same boss mechanic: stop, sell or bank the key, gain a tier of gear, retry. Keys do not expire; experience loss does hurt."
   ]}
 ],
 "gaps": [
  "Xesht entry item and Arbiter of Divinity key names conflict across guides and versions; verify tooltips in game before buying keys.",
  "Boss point values follow 1.0 summaries: 3 per league pinnacle, 6 for Expedition."
 ],
 "sources": [MOB_END, WGE_MECH, NINTH, POE2DB, OFFICIAL]
})

# ---------------------------------------------------------------- Trials
GUIDES.append({
 "id": "trials-ascendancy",
 "title": "Trials and Ascendancy — 8 Points",
 "rank": "AVATAR OF EVOLUTION NEXT · refund Turning of the Seasons",
 "intro": "Ascendancy points come in pairs from two trials: Trial of the Sekhemas (Djinn Barya) and Trial of Chaos (Ultimatum). For your Shaman the order is Reactive Growth, Wisdom of the Maji, Sacred Flow, Avatar of Evolution. Turning of the Seasons was earlier wrong advice — refund it.",
 "checklist": [
  "Refund: Hooded One in town, Refund Passives, click the Turning of the Seasons nodes, Apply Refunds, pay Gold. Ascendancy refunds cost about 5x a normal point.",
  "Sacred Flow: +40 Spirit per empty charm slot. Keep only the Ruby Charm equipped; every other slot empty also stacks Magnum Opus charm effect.",
  "Withering Presence on: 30 Spirit, Withered stacks give up to 50% increased Damage over Time taken, which boosts Radiance ignite. Blasphemy 60 + Mana Remnants 30 + Withering Presence 30 = 120 Spirit.",
  "Endgame trial keys are consumed on failure. Never spend a level 75+ 4-floor Barya to learn; learn on cheap keys."
 ],
 "sections": [
  {"title": "Where each pair comes from",
   "table": {"head": ["Points", "Sekhemas (Barya)", "Chaos (Ultimatum)"], "rows": [
    ["1-2", "Act 2, 1 floor, Balbala", "—"],
    ["3-4", "2 floors, area 45+", "Act 3, 4 rounds, Xyclucian"],
    ["5-6", "Barya 60-74, 3 floors, Ashar", "10 rounds Chaos (key level conflicts — read tooltip)"],
    ["7-8", "Barya 75+, 4 floors, Zarokh", "Ultimatum 75+, 10 rounds, 3 Fates, Trialmaster"]
   ]},
   "list": [
    "Sekhemas floors: 1 Test of Strength / Rattlecage, 2 Test of Will / Hadi + Rafiq (kill them close together, the survivor heals), 3 Test of Cunning / Ashar, 4 Test of Time / Zarokh.",
    "Entry: Ardura Caravan in Act 2, Zarka, Desert Map, Trial of the Sekhemas, Relic Altar. Check the Barya tooltip: Number of Trials and the Ascendancy points line decide what it grants.",
    "Chaos level requirements conflict across guides (some say 10 rounds at 65+). Trust the key tooltip reward line, not a guide."
   ]},
  {"title": "Relics, boons, afflictions",
   "list": [
    "Honour Resistance first: cap 75% by default, 90% with Maximum Honour Resistance. At 75%, Honour damage is cut to one quarter.",
    "Altar target: 2 medium Honour Resistance relics (good rolls 35-40% each) plus maximum Honour, 1 small Honour Resistance to reach the cap, a large Maximum Honour Resistance / restore relic, and restore Honour on boss kill.",
    "Normal relics are permanent and reusable; only the Barya key is consumed. Unique relics with special text are the exception — read them.",
    "Best boons: Honour Resistance, maximum Honour, restore Honour, movement speed. Worst afflictions: cuts to Energy Shield, movement speed, Honour Resistance, or hidden room types.",
    "Walk, do not sprint through trap rooms. A sprint hit can knock you down."
   ]},
  {"title": "Your next trial steps",
   "ordered": [
    "Refund Turning of the Seasons at the Hooded One and allocate Avatar of Evolution if points 7-8 are open; if only points 5-6 are open, Sacred Flow is the pick.",
    "Confirm Sacred Flow allocated, only Ruby Charm equipped, other charm slots empty, Withering Presence on. Screenshot Spirit total.",
    "For the 4-floor Barya: Honour Resistance capped, cold/lightning capped, chaos 40%+, level 75+. Farm Barya from maps or buy only Number of Trials 4, level 75-80.",
    "Boss method: Frost Bomb, Living Bomb, Incinerate in Radiance range. Protect Honour over speed."
   ]}
 ],
 "gaps": [
  "Trial of Chaos round/level requirements conflict across current guides; the key tooltip is the authority.",
  "Exact current ascendancy allocation after the Dec 27 trial success is unconfirmed — screenshot before refunding."
 ],
 "sources": [MOB_END, POE2DB, OFFICIAL]
})

# ---------------------------------------------------------------- Crafting
GUIDES.append({
 "id": "crafting-reforging-verisium",
 "title": "Crafting, Reforging and Verisium",
 "rank": "SAVE FOR ITEM LEVEL 75+ KEEPERS",
 "intro": "Three endgame crafting systems matter for you: the Reforging Bench (3 same items into 1, Waystone +1 tier), Forgemarks and Bloodvials from the Conquerors league (fracture a modifier forever), and Verisium Remnants from Expedition (Kalguuran gems like Scouring Flame). All three punish waste: spend them only on gear you will wear 10-20 levels.",
 "checklist": [
  "One reforge per item ever. Marked modifiers become Fractured and locked. Mark everything before the bench; do not craft between marking and reforging.",
  "Waystone reforge: 3 Waystones same tier and same rarity, uncorrupted, become 1 Waystone next tier. Reforge surplus only — climbing by boss drops is far cheaper than reforging from Tier 1.",
  "Scouring Flame recipe: Volcanic + Ward + Fire runeshapes chosen inside a Verisium Remnant. They are choices in the Remnant, not items you insert.",
  "Corruption locks crafting, quality, socketing and Jeweller's Orbs. Existing rune sockets still work; replacing a rune destroys the old one."
 ],
 "sections": [
  {"title": "Forgemarks and Bloodvials",
   "list": [
    "Bench naming conflicts in guides: Varric's Reforging Bench reveals Forgemarks/Bloodmarks; the Act 3 Forgemaster's Bench turns 3 same items into 1 and reforges Waystones. Use the bench whose tooltip matches the job.",
    "Forgemark material by job and item level: upgrading uses Sanguar Resin/Thread/Oil at item level 35 or lower; replacing uses Crimson Iron/Scarlet Hide/Vermilion Gold at item level 64 or lower; higher grades are Sanguine/Incurable/Auric, then Sovereign/Undying/Eternal.",
    "Bloodvials by slot: Komaki for weapons, Eldra for armour/shield/focus/buckler, Rithva for rings/amulets, Sevira for belt/amulet. Suffix only, minimum modifier level 65, Bloodforged fractured pool.",
    "Save Bloodvials for item level 75+ keeper gear. Sell early ones; resistances and a shield pay more than a fractured modifier on temporary gear.",
    "Armour-socket runes are cheap resistance: Perfect Desert/Glacial/Storm runes give +22% of one element at required level 50. Greater gives +18% at level 30 — enough if it caps you."
   ]},
  {"title": "Verisium Remnants and Kalguuran gems",
   "ordered": [
    "Run a map with Expedition, or an Expedition Tablet in the Map Device. Two Expedition Tablets add a Remnant.",
    "Kill the Remnant guards, click the Remnant, choose the recipe in slot 3 or higher.",
    "Scouring Flame: Volcanic + Ward + Fire runeshapes. Activate the waves, then Shatter.",
    "Farrow in Kingsmarch, Act 4, unlocks the related quest and anvil. The Remnant itself is a map or Expedition stone, not an inventory item.",
    "Scouring Flame in Radiance: 50% more Ignite Magnitude, same family as Searing Flame — never socket both in one skill. Radiance has no mana cost, so its Ward cost is 0 there."
   ]},
  {"title": "Sockets, quality, corruption — do not waste",
   "list": [
    "Artificer's Orb adds rune sockets: body armour and two-handed weapons can hold 2; helmet, gloves, boots and one-handed weapons normally 1. Exceptional bases or corruption can add 1 more.",
    "Perfect Jeweller's Orb opens the fifth support socket around area level 65. Use it only on the keeper Radiant Grief, never on a temporary item.",
    "Item-granted skills take support gems; Jeweller's Orbs are used on the item and affect all granted skills on it.",
    "Quality: 20% on flasks with Glassblower's Bauble, each 1% quality is 1% more recovery. Instant Recovery life flask heals half amount instantly — the 50% reduced line is normal."
   ]}
 ],
 "gaps": [
  "Reforging Bench vs Forgemaster's Bench naming conflicts across guides; match the in-game tooltip to the job.",
  "Forgemark grade thresholds are guide-reported by item level; verify material tooltip before marking a keeper."
 ],
 "sources": [CONQUEST_EXP, POE2DB, OFFICIAL, MOB_END]
})

# ---------------------------------------------------------------- Farming
GUIDES.append({
 "id": "farming-loot",
 "title": "Farming and Loot — Relax Order",
 "rank": "EXPEDITION > ABYSS > RITUAL · sell Delirium",
 "intro": "One league tree at a time, filled, beats six half-filled trees. For Radiance on a GTX 1660 SUPER the relax and GPU order is Expedition, Abyss, Ritual, short Breach, Temple later, Delirium sold. Waystone tiers and tablet slots live in the Mapping Guide.",
 "checklist": [
  "Tier 11 (area level 75) is the farm home: item level 75 gear, near-max rolls. Bank 10+ Tier 11 Waystones before pushing Tier 12-15.",
  "Relax tablet setup: 3-5 modifier Waystone, 2 tablets, 2 revives. The third tablet costs all revives at 6 modifiers — only when deathless.",
  "Gear rarity sweet spot 100-150%. Never sacrifice capped resistances for rarity above that. Castle, Waystone and tablet rarity multiply on top.",
  "Death costs 10% experience from area level 65+, a revive, and the boss resets. Die twice to the same tier or modifier: drop one tier and reroll that modifier type."
 ],
 "sections": [
  {"title": "Mechanic ranking for Jack",
   "table": {"head": ["Rank", "Mechanic", "Why", "Downside"], "rows": [
    ["1", "Expedition", "Self-paced, choose difficulty, no timer, smallest tree", "Planning chains and reading Remnants"],
    ["2", "Abyss", "Monsters come to Radiance, steady bone/Omen currency", "Waves and Depths; effectiveness scaling late"],
    ["3", "Ritual", "Small circle suits walking aura, Omen Tribute", "Concentrated dangerous rares, altar decisions"],
    ["4", "Breach (short)", "Packs walk into Radiance, Genesis Tree materials", "Density, timer, Hive escorts — GPU heat"],
    ["5", "Fate of the Vaal", "Normal-map density, Atziri uniques", "Building puzzle, 20-30 hour snake layout"],
    ["Sell", "Delirium", "Tablets are the most valuable surplus", "Whole-map fog, rush pressure, worst GPU"]
   ]}},
  {"title": "Tablet rules that save currency",
   "list": [
    "A non-unique Precursor Tablet has 10 charges; each map consumes one charge from every tablet used.",
    "Slots by Waystone modifiers: 1-2 modifiers = 1 tablet, 3-5 = 2 tablets, 6+ = 3 tablets but normally 0 revives.",
    "Three tablets of the same mechanic suppress drops of that same tablet type. Use two of the target mechanic plus one different or Irradiated tablet when sustain matters.",
    "Irradiated Tablet: +1 area level, no encounter, does not raise Waystone drop tier. Overseer Tablet: boss becomes Powerful and drops +1 tier Waystone — best climbing tablet.",
    "Roll cheap tablets instead of buying average ones. Valuable modifiers: additional random map modifier, Monster Effectiveness, more Rare monsters, monster rarity, item rarity, plus mechanic-specific rerolls, pits or Remnant chance.",
    "Sell jackpot tablets if you cannot yet clear 6-modifier Tier 15 deathless. Their price assumes a stronger character."
   ]},
  {"title": "GPU and session rules",
   "list": [
    "Lowest to highest visual load, inferred from density: Expedition, Ritual, Temple, Abyss, Breach, Delirium. No controlled GTX 1660 SUPER benchmark exists — watch your own temperature and FPS.",
    "Loot priority: Monster Rarity and Monster Effectiveness pay most, Item Rarity next, Pack Size last for GPU — more bodies, more heat, Radiance already clears packs.",
    "Kill the boss first on climb maps, mechanic after or skip. Boss drops are the tier ladder.",
    "Reassess Breach and Delirium juicing only after Tier 15 maps are deathless with acceptable temperature."
   ]}
 ],
 "gaps": [
  "GPU ranking is inferred from encounter density and reported Breach/Delirium performance problems; no per-mechanic benchmark on a GTX 1660 SUPER was found.",
  "Tablet and Omen prices are Dec 24-25 snapshots and conflict by currency/quality; ranking is consistent, values move."
 ],
 "sources": [WGE_MECH, WGE_TAB, MOB_TAB, MOB_END, POEGURU]
})


# ------------------------------------------------- Track A/C cross-check fixes
# Applied 2026-12-27 after independent research tracks returned: corrects
# master boards, pinnacle order, trial rounds, commander/faction rules.
def _fix(obj, old, new):
    if isinstance(obj, str):
        return obj.replace(old, new)
    if isinstance(obj, list):
        return [_fix(x, old, new) for x in obj]
    if isinstance(obj, dict):
        return {k: _fix(v, old, new) for k, v in obj.items()}
    return obj

GUIDES = _fix(GUIDES,
  "Fellow Outcasts (Rogue Exiles) and Serle's Legacy (Summoning Circles) help the tier climb at low density; Scattered Relics and Seasonal Blessing (Shrines) are safe buffs with no dense packs.",
  "Shrines first for relax power: Scattered Relics (300% Shrines) and Seasonal Blessing. Leave Azmeri Spirits (Delwyn's Tracking), Rogue Exiles (Fellow Outcasts) and Summoning Circles (Serle's Legacy) until later — chasing, single-target fights and extra bosses for poor early value.")
GUIDES = _fix(GUIDES,
  "Scarred Lands / Contagious Carrion (name conflict in guides)",
  "Contagious Carrion")
GUIDES = _fix(GUIDES,
  "Hilda row 1 right option name conflicts: Scarred Lands vs Contagious Carrion. Read the tooltip in game.",
  "Older guides name Hilda row 1 right option Scarred Lands; 1.0.1 game-file board says Contagious Carrion (Essences transfer to a Unique). Trust the in-game tooltip.")
GUIDES = _fix(GUIDES,
  "Whether the 4 points must be one per row or can mix opened rows conflicts: Mobalytics/PoExile-style guides say opened options can mix; others say one per row. Trust the in-game board highlighting.",
  "You may take more than one option from the same opened row; one-per-row is not forced. Each quest step gives 1 point and opens the next row.")
GUIDES = _fix(GUIDES,
  "General 4 points: Mighty Prey, Breeding Season, Ancient Inscriptions, Patient Battue.",
  "Relax farming 4 points: Mighty Prey, Breeding Season, Ancient Inscriptions, Gutting and Skinning. Patient Battue replaces Gutting only when bossing is easy — extra bosses are danger and GPU load.")
GUIDES = _fix(GUIDES,
  "Boss-farm variant: Mighty Prey, Breeding Season, Gutting and Skinning, Patient Battue.",
  "Ancient Inscriptions: 8% increased Tablet modifier effect per different Tablet type, up to 24% with 3 types. Three same-type tablets belong to Jado Partial Translations instead.")
GUIDES = _fix(GUIDES,
  "Eastern Knowledge",
  "Secrets of the Azmeri (replaced Eastern Knowledge in 1.0 — skip for relax/GPU)")
GUIDES = _fix(GUIDES,
  '"10 rounds Chaos (key level conflicts — read tooltip)"',
  '"10 rounds Chaos"')
GUIDES = _fix(GUIDES,
  "Chaos level requirements conflict across guides (some say 10 rounds at 65+). Trust the key tooltip reward line, not a guide.",
  "Chaos points 5-6 key level conflicts (65+ in one Maxroll section vs 75+ updated Dec 15). Use the orange tooltip line on the key: it confirms the ascendancy award before you enter.")

BY = {g["id"]: g for g in GUIDES}

BY["atlas-core-tree"]["sections"].append({
 "title": "Unlock gates — when nodes actually open",
 "table": {"head": ["Gate", "Nodes", "Requirement"], "rows": [
  ["Open from start", "27", "No Fortress gate"],
  ["Gateway", "15", "Eastern or Western Gateway, generally area level 70+"],
  ["Enigma Chamber", "3", "Eastern/Western Enigma Chamber, area level 70+"],
  ["Burning Monolith", "27", "Burning Monolith, generally area level 75+"],
  ["Matriarch/Patriarch Halls", "2", "Respective Hall, area level 75+"],
  ["Fortress pinnacle", "1", "Defeat the Precursor Fortress pinnacle boss"],
  ["Free unique-map nodes", "5 free", "Verdant Growth, Mysteries of Silence, Shattered Questions, Distant Origins, Greater Gifts — 0 points"]
 ]},
 "list": [
  "Point sources: icon/Ancient Modifier maps 1 each, quest objectives, Crystalline Core of Knowledge reported 5 points each — right-click it in inventory. Arbiter of Ash and Arbiter of Divinity give 3 points per kill, area owner only; repeat payment was bugged at launch and fixed Dec 15.",
  "Expect roughly 25-30 points by the end of the Fortress/Arbiter storyline; the rest are icon maps. Well over 100 maps including travel to fill all 75 is normal.",
  "Precursor Influence and Spires of the Precursors are first priority AFTER the Burning Monolith gate, not opening points, despite some guides listing them early."
 ]})
BY["atlas-core-tree"]["sections"].append({
 "title": "Named choice nodes — exact picks",
 "list": [
  "The Journey Ahead: 10% Pack Size / 25% Monster Effectiveness / 15% global item Rarity. Pick Rarity.",
  "Nemesis Rising: 25% Rare Effectiveness / 50% increased Rare modifier chance / 75% additional Rare in Rare packs / 15% rarity from Rares. Pick Rarity; extra Rare is the strong-build option.",
  "Evolving Throngs: Magic packs 25% additional modifier or 30% increased Magic Pack Size. Pack Size if GPU/FPS fine — Radiance deletes Magic packs — otherwise extra modifier for fewer entities.",
  "Fabled Showdown: Favour the Hero (Shrine buffs reapplied entering boss arena) while progressing, not buffs on the boss.",
  "On the Wind: choose brambles (new in 1.0.1) — Spirits trapped until released, maximum control, least surprise possession.",
  "Overlord's Influence: Shrine early, Strongbox later. Overlord's Domain: Essence. The Chosen Path: Shrines early, Strongboxes or Essences for farm.",
  "Biome Masteries: avoid every Effectiveness option (Grass, Desert). Mountain Mastery Rarity general or Tablets when tablet-starved; Water Mastery Currency; Swamp Mastery Chaos-to-Exalted conversion.",
  "History of the Precursors value is unsettled: extra Tablet at reduced effect vs Citadel options have opposing guide recommendations. Do not treat either as settled best."
 ]})
BY["atlas-core-tree"]["gaps"] += [
  "Precursor Towers point conflict: RaidDex says Towers reveal maps but grant no Atlas points; other guides say Fortress-wall Towers give 2. Hover the specific Tower in game; do not plan the 75 around Tower points.",
  "Choice-node values in RaidDex are stale versus poe2db/game-file values used here; its order and pathing are still useful.",
  "On the Wind / Sacred Sap gates and Overlord Eastern vs Western Enigma requirements are swapped between game-data listings."
]

BY["atlas-masters"]["sections"].append({
 "title": "Doryani and Jado — full boards",
 "table": {"head": ["Board row", "Options", "Jack pick"], "rows": [
  ["Doryani 1", "Stitch the Flesh · Archaic Corruption · Evolutionary Pressure", "Stitch the Flesh first; Evolutionary Pressure is farming juice with Effectiveness danger"],
  ["Doryani 2", "Improved Calibration · Disengaged Safeties · Careful Procurement", "Hidden Patterns is row 3; here only on comfortable Waystones"],
  ["Doryani 3", "Volatile Connection · Mechanical Guardians · Hidden Patterns", "Hidden Patterns — relax exploration, no combat downside"],
  ["Doryani 4", "Head of the Snake · Dam the River · Remnants of Greatness", "Remnants of Greatness relax; Head of the Snake only deathless pinnacle"],
  ["Jado 1", "Trove Seekers · In The Wrong Hands · Unexpected Missions", "In The Wrong Hands — Powerful Boss drops additional Unique, no added danger"],
  ["Jado 2", "Unforeseen Threats · Mysterious Gifts · Secrets of the Azmeri", "Unforeseen Threats for Anomaly/Lineage hunting"],
  ["Jado 3", "Partial Translations · Stolen Relics · Long Days", "Partial Translations for same-type expensive tablets, random 0-40%"],
  ["Jado 4", "Keen Appraisal · Untold Histories · Ancient Activations", "Keen Appraisal or Ancient Activations; Untold Histories makes pinnacles take 35% less damage"]
 ]},
 "list": [
  "Unlock order: Hilda point 1, then Doryani point 1, finish Hilda/Doryani while progressing, Jado last. Default relax master is Doryani; general farming master once comfortable is Hilda.",
  "Doryani unlock: cleanse 3 Corrupted Nexuses entered with a Waystone of at least 4 explicit modifiers, then kill Immured Fury in the marked Cleansed area.",
  "Evolutionary Pressure math at 6 explicit modifiers: +6% rarity but +12% Monster Effectiveness and +18% Rare modifier chance. Loot efficiency, not relax.",
  "Jado unlock: Sealed Vault, Jade Isles, Sacred Reservoir, Derelict Mansion, each Tier 6+ Waystone. Failure rule conflicts — one death ends it vs fails when revivals run out. Plan for the harsher rule: do not enter until a deathless clear is plausible.",
  "Tablet rule: 3 different tablet types use Hilda Ancient Inscriptions for flat 24%; 3 same-type tablets use Jado Partial Translations random 0-40%."
 ]})

BY["faction-castles"]["sections"].append({
 "title": "Rules that decide value — verify in game",
 "list": [
  "Castle-war rarity starts after finishing the league storyline: Last Bastion, Besieged Village, Rathmire, Lazarin, Morukoa, then Sevira. Finishing Sevira unlocks the shared castle war and Hunting Grounds.",
  "Personal castle bonus conflicts: +25% rarity per castle you personally hold, up to +100%, is reported but not confirmed by every source. Check the Faction Influence panel before valuing a siege. Faction +37% is solid.",
  "Siege gate: attacking needs at least 50% of enemy Army Power; endgame enemy floor is 1,800, so about 900 Army Power minimum. Battles cap around 1,000 troops per side — deliberate content, not relax farming on a GTX 1660 SUPER.",
  "Stronghold: 23 buildings, 257,400 Supplies total. Trading Post I-V gives +70% production of all troops for 97,600 Supplies total — early Trading Posts plus cheap troop lines, Chained Chimera from Chimera Rookery last.",
  "Commanders lose troops every map and keep the Gold. Safe rule: 1 tablet per map, cheap Tier 11-15 Waystones with 2-4 modifiers first, record Army Power before and after one map before any overnight queue. Queue cap conflicts: 10 vs 50 Waystones.",
  "1.0.1 added Bat Idol and Enriched Crimson/Bloodstone Amulet Hunting Ground rewards, Sanguar essences and Vampiric Shrines."
 ]})

BY["pinnacle-bosses"]["sections"].append({
 "title": "Corrected order and key prices — Dec 25 snapshot",
 "list": [
  "Arbiter of Ash first when Tier 11 is calm (area 74), but fire is bad against him — expect a longer fight. Arbiter of Divinity is the opposite: fire is good, but Matriarch/Patriarch Halls need a Tier 15 Waystone and fail on one death.",
  "Sevira, Sovereign of Silas (area 80): First, Second and Third Signet. Unlocks castle war; since 1.0.1 she has +50% Life, pinnacle loot, unlimited revives, no pause, Corrupted Blood skills.",
  "Bodach repeat key is 5x Call of the Shadows. He has the most Life of the nine pinnacles — bad for damage-over-time patience, do him late.",
  "The Aberration key is cheap but he resists fire and cold — poor Radiance matchup despite easy access. Do not farm him for points expecting a fast kill.",
  "Key price snapshot Dec 25, recheck Exchange: Bodach about 31 Exalted total, Aberration 37 Exalted, Divinity about 1.4 Divine as halves, Kulemak 3.1 Divine, Raven 3.6, Xesht 5.4, Ash fragments 7.8, Sevira Signets about 8 Divine. Sell Ash/Sevira/Xesht keys until ready.",
  "Quest versions are generally free-key with unlimited revives and no experience gain or loss in pinnacle arenas — free practice. Never buy a key before the quest kill."
 ]})

BY["trials-ascendancy"]["sections"].append({
 "title": "Key levels set the length",
 "list": [
  "Djinn Barya: below 45 = 1 floor, 45-59 = 2 floors, 60-74 = 3 floors, 75+ = 4 floors. Inscribed Ultimatum: below 60 = 4 rounds, 60-74 = 7 rounds, 75+ = 10 rounds.",
  "Points 5-6: Barya 60-74 with 3 floors, or 10-round Chaos. Points 7-8: Barya 75+ with 4 floors and Zarokh, or Ultimatum 75+ with 10 rounds plus Cowardly, Deadly and Victorious Fates, then Trialmaster.",
  "1.0 change: damage to Ward now costs Honour in Sekhemas. Radiance must stand close to ignite, so Honour pressure is real — stack Honour Resistance relics toward 75% before floors 3-4.",
  "If you already hold 8 ascendancy points after the Dec 27 trial success, trials become loot-only, not progression."
 ]})

BY["crafting-reforging-verisium"]["sections"].append({
 "title": "Grades, Bloodvial rules, Alloys, no Scouring Orb",
 "list": [
  "Forgemark grades: Regular works only on item level 64 or lower — useless on endgame bases. Greater forces new modifier level 35+, Perfect modifier level 50+. Neither guarantees the desired stat or top tier. Greater is usually safer value than Perfect unless the item is endgame-final.",
  "Do all other crafting first, Forgemark the last bad modifier only, only on a keeper. Reforging resets Desecrated status, so a preserved bone can be used again afterwards.",
  "Bloodvial: one Bloodmark per item, suffix only, and the marked suffix stops working immediately — check resistances survive without it before marking.",
  "Sevira belt pool can grant +1 Charm Slot and Purity of Fire/Ice/Lightning; Blood Nova on Life Flask reportedly eats 25% current Life — dangerous for relax play. Rithva first if chasing Unleash/Impurity on an amulet; Sevira overlaps at much higher price.",
  "Verisium Runeforging: armour below level 55 gains Runic Ward free; above 55 it trades regular defence for Ward. At level 76 do not runeforge keeper armour blindly.",
  "Alloys: 13 types, remove a random modifier and add a guaranteed crafted modifier by item class; limit 1 crafted plus 1 Desecrated modifier. Fluxes convert resistance modifiers to one element — useful for cold/lightning fixing, random removal risk remains.",
  "There is no Orb of Scouring and no Orb of Alteration in PoE2 1.0. Bad Regal/Chaos results are fixed only by Chaos, Annulment, omens, Forgemark/Bloodvial replacement, or abandoning the base. White high-item-level bases keep value for this reason."
 ]})

BY["farming-loot"]["sections"].append({
 "title": "Rarity stack and honest rates",
 "list": [
  "Gear rarity sweet spot is about 75-150%; cap near 100% if more cuts clear speed or resistances. Your POSA target around 106% rarity aligns — do not sacrifice cold/lightning/chaos cap or movement speed for rarity suffixes.",
  "Stack in order: Maraketh faction rarity, personal castle bonus if confirmed in the Faction Influence panel, gear rarity to about 100%, then Waystone/tablet rarity and pack size only while Tier 15 stays calm.",
  "Commanders overnight are the most relax/GPU-safe income, but troop loss is a Gold sink if over-tiered. Start cheap and measure Army Power before and after.",
  "No verified 1.0 Divine-per-hour farm rates were found; old rankings were removed by their authors for lack of tested data. Any 1 Divine per map castle or Commander claim is a creator estimate, not a measured rate.",
  "Sell keys and materials you will not use: Crisis Fragments, Sevira Signets, Breachlord Sac and Perfect Forgemark materials are income, not trophies."
 ]})

# ---------------------------------------------------------------- hub
E = {
 "title": "Endgame Guides — All Trees and Content",
 "intro": "Every endgame tree and system for level 76 Radiance Shaman, Maraketh faction, relax and GPU-safe, few buttons. Waystone tiers, revives and tablet slots are in the Mapping Guide. Order: Atlas core and Hilda now, Expedition first league tree, Abyss second, Ritual when it appears, Breach in short doses, Temple later, Delirium tablets sold.",
 "guides": GUIDES,
 "gaps": [
  "Prices are Dec 24-25 2026 snapshots, not live prices. Recheck trade before buying or selling keys, tablets, bones and Omens.",
  "GPU ranking is inferred from encounter density; no controlled per-mechanic benchmark on a GTX 1660 SUPER exists.",
  "Several node names, point sources and key items conflict across 1.0/1.0.1 guides; each guide lists its conflicts. In-game tooltips win.",
  "Current resistances after the Dec 24 check (cold 59, chaos 0) are unconfirmed — recheck the character sheet before Tier 6+ and before any pinnacle."
 ],
 "sources": [OFFICIAL, POE2DB, MOB_END, RAIDDEX, WGE_MECH, NINTH, POEGURU]
}

d.setdefault("guideDetail", {})["endgame"] = E
P.write_text(json.dumps(d, indent=1, ensure_ascii=False))

# draft markdown
out = ["# Endgame Guides — All Trees and Content", "", E["intro"], ""]
for g in GUIDES:
    out += [f"## {g['title']}", "", f"**{g['rank']}**", "", g["intro"], "", "### Checklist first"]
    out += [f"- {x}" for x in g["checklist"]]
    for sec in g["sections"]:
        out += ["", f"### {sec['title']}"]
        if sec.get("intro"):
            out += ["", sec["intro"]]
        if sec.get("ordered"):
            out += [f"{i}. {x}" for i, x in enumerate(sec["ordered"], 1)]
        if sec.get("list"):
            out += [f"- {x}" for x in sec["list"]]
        if sec.get("table"):
            t = sec["table"]
            out += ["", "| " + " | ".join(t["head"]) + " |",
                    "|" + "---|" * len(t["head"])]
            out += ["| " + " | ".join(r) + " |" for r in t["rows"]]
        if sec.get("cards"):
            out += [f"- **{c['name']}** ({c.get('rank','')}): {c.get('why','')} Downside: {c.get('downside','')}" for c in sec["cards"]]
    out += ["", "### Conflicts / gaps"] + [f"- {x}" for x in g["gaps"]]
    out += ["", "### Sources"] + [f"- {s['creator']}: [{s['title']}]({s['url']})" for s in g["sources"]]
    out += [""]
(ROOT / "endgame-guides-draft.md").write_text("\n".join(out) + "\n")
print(f"endgame guides written: {len(GUIDES)} guides")
for g in GUIDES:
    print(" -", g["id"], g["title"])
