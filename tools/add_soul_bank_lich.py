#!/usr/bin/env python3
"""Add Soul Bank Lich build (custom GPU-light theorycraft for Jack, idempotent).

Researched 2026-12-24, patch 1.0.1. Names/reqs verified on poe2db.tw:
Soulrend, Intense Agony, Hinder, Decaying Hex exist; Rending Staff req
33/60 Int grants Soulrend; Atziri's Disdain req 40/58 Int. CORRECTION:
'Persistence' does not exist in PoE2 1.0.1 (poe2db 404) — duration support
is Prolonged Duration I/II, used here instead.
Icons: real PoE2 Wiki inventory icons, HEAD-verified before shipping.
Then: python3 research_engine.py export
"""
import copy, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))

W = 'https://www.poe2wiki.net/images/'
ICONS = {
 'Soulrend': (W+'9/96/Soulrend_inventory_icon.png', 'Soulrend inventory icon.png'),
 'Intense Agony': (W+'2/27/Intense_Agony_inventory_icon.png', 'Intense Agony inventory icon.png'),
 'Hinder': (W+'6/6c/Hinder_%28support_gem%29_inventory_icon.png', 'Hinder (support gem) inventory icon.png'),
 'Decaying Hex': (W+'8/81/Decaying_Hex_inventory_icon.png', 'Decaying Hex inventory icon.png'),
 'Rending Staff': (W+'b/b8/Rending_Staff_inventory_icon.png', 'Rending Staff inventory icon.png'),
 "Atziri's Disdain": (W+'b/b5/Atziri%27s_Disdain_inventory_icon.png', "Atziri's Disdain inventory icon.png"),
 'Sapphire': (W+'3/3d/Sapphire_inventory_icon.png', 'Sapphire inventory icon.png'),
 # representative rare bases (same art as ED Lich gear guide)
 'Solar Amulet': (W+'a/a9/Solar_Amulet_inventory_icon.png', 'Solar Amulet inventory icon.png (representative base)'),
 'Havoc Raiment': (W+'7/7b/Havoc_Raiment_inventory_icon.png', 'Havoc Raiment inventory icon.png (representative base)'),
 'Lattice Sandals': (W+'0/05/Lattice_Sandals_inventory_icon.png', 'Lattice Sandals inventory icon.png (representative base)'),
 'Amethyst Ring': (W+'6/6d/Amethyst_Ring_inventory_icon.png', 'Amethyst Ring inventory icon.png (representative base)'),
 'Embroidered Gloves': (W+'4/44/Embroidered_Gloves_inventory_icon.png', 'Embroidered Gloves inventory icon.png (representative base)'),
 'Double Belt': (W+'2/2c/Double_Belt_inventory_icon.png', 'Double Belt inventory icon.png (representative base)'),
}
for name, (url, src) in ICONS.items():
    k['gemIcons'][name] = {'iconUrl': url, 'iconSource': f'PoE2 Wiki file: {src}'}
GI = k['gemIcons']
def icon(name):
    e = GI[name]
    return {'iconUrl': e['iconUrl'], 'iconSource': e['iconSource']}

ed = next(b for b in k['builds'] if b['id'] == 'ed-contagion-lich')
tree = copy.deepcopy(ed['detail']['treeAllocation'])
tree['source'] = ('Derived tree reused from ED Contagion Lich allocation (same Witch/Lich '
                  'chaos-DoT priorities, auto-pathed on GGG tree 1.0.0). Soul Bank exact '
                  'tree untested — attribute nodes default Intelligence.')
tree['attributeNote'] = 'Intelligence (Dexterity/Strength only for support/gear requirements)'
tree['gaps'] = ['Exact Soul Bank tree untested; reused ED Lich derived allocation',
                'Ascendancy order matches checked ED Lich guides (Eldritch 3rd, Crystalline 4th); swap 3/4 if ES pool/recharge not ready at trial 3']
for t in tree['ascendancyTargets']:
    if t['name'] == 'Crystalline Phylactery':
        t['why'] = ('Crystalline Phylactery (trial 4: socket a basic jewel with 100% increased '
                    'effect; best jewel Energy Shield + chaos damage + cast speed; 50% more mana '
                    'cost if you have no Energy Shield; Rupture the Soul temporary alternative if '
                    'no good jewel)')
    if t['name'] == 'Eldritch Empowerment':
        t['why'] = ('Eldritch Empowerment (trial 3: sacrifice 5% of max Energy Shield per spell '
                    'for 30% more damage, does not interrupt recharge; take only when ES pool/recharge '
                    'ready, otherwise swap 3/4 with Crystalline Phylactery)')

def gl(skill, supports, notes):
    return {'skill': skill, 'supports': supports, 'notes': notes, **icon(skill)}
gem_links = [
 gl('Essence Drain', ['Swift Affliction', 'Chaos Mastery', 'Intense Agony',
                      'Controlled Destruction', 'Prolonged Duration I'],
    'MAIN SKILL from level 6. Chaos DoT + Decay generator. Cast on the Contagion target, then walk. NOTE: Persistence does not exist in 1.0.1 — Prolonged Duration is the duration support (poe2db checked).'),
 gl('Contagion', ['Magnified Area', 'Prolonged Duration I', 'Hinder'],
    'Level 1. Cast FIRST on pack, Essence Drain second; on death it spreads ED/curses/chaos DoTs. 1.0.1: also spreads Poison to 3-5 enemies.'),
 gl('Soulrend', ['Deliberation', 'Swift Affliction II', 'Acrimony', 'Chaos Mastery', 'Derange'],
    'BOSS/RARE CASH-OUT, granted by Rending Staff (req 33/60 Int). Piercing projectile that removes Decay for massively increased damage. Support order checked vs Mobalytics ED Lich guide. Derange adds ES cost — socket only when ES pool feels safe.'),
 gl('Dark Effigy', ['Overabundance II', 'Withering Touch'],
    'BOSS ONLY (GPU rule — never on normal packs). Level 31. Two totems bombard enemies under your chaos DoTs while you dodge.'),
 gl('Despair', ['Decaying Hex', 'Heightened Curse'],
    'Boss/tanky rares, level 31. Lowers chaos resistance; Decaying Hex makes it inflict Decay too.'),
 gl('Blasphemy', ['Temporal Chains', 'Slow Potency'],
    'Toggle ON once (60 Spirit, ~level 26). Temporal Chains aura slows nearby enemies and extends your DoTs. Whispers of Doom notable lets Despair run at the same time.'),
 gl('Soul Extraction', ['Swift Affliction II', 'Considered Casting', 'Acrimony', 'Derange', 'Deliberation'],
    'FALLBACK boss button only if Soulrend boss speed tests too slow. Higher Decay cash-out but close-range channel — less relax, more danger.'),
]

def gear(slot, priorities, budget, endgame, icon_name):
    return {'slot': slot, 'priorities': priorities, 'budgetOption': budget,
            'endgameOption': endgame, **icon(icon_name)}
gear_by_slot = [
 gear('Weapon — Rending Staff', 'Req 33/60 Int, grants Soulrend; +Level of Chaos Spell Skills > spell damage > cast speed > Wither magnitude',
      'Any Rending Staff at 33 (Soulrend unlock); min target +3 chaos levels, spell damage, cast speed',
      '+4/+5 chaos levels, spell damage, cast speed, Wither magnitude. Downside: two-handed, no focus ES', 'Rending Staff'),
 gear('Helmet', "Atziri's Disdain req 40/58 Int; ES-from-life roll, corrupted 2 sockets preferred",
      'Rare ES helmet with resistances until ~40',
      "Atziri's Disdain core Lich defence — check exact roll/price, do not overpay bad roll", "Atziri's Disdain"),
 gear('Amulet', '+Level of Chaos Spell Skills > max ES > Spirit/resistances > spell damage/cast speed',
      'Rare +1 chaos levels, ES, resistances',
      '+2 chaos levels min, ES, Spirit or resistances — second-biggest damage slot', 'Solar Amulet'),
 gear('Body armour', 'High ES > life > resistances; +Spirit helps Blasphemy',
      'Rare high-ES body, life, two resistances',
      'High-ES rare, life, resistances capped incl. chaos progress', 'Havoc Raiment'),
 gear('Boots', 'Movement speed 25-30% > ES > resistances',
      '25%+ movement speed, ES, resistance gap',
      '30% movement speed, high ES, resistances — map speed is defence', 'Lattice Sandals'),
 gear('Rings', 'Chaos damage/cast speed > life > resistances > mana regeneration',
      'Rare chaos/cast-speed rings fixing resistances + mana',
      'Optimised rares: chaos damage, cast speed, life, resistances, mana regen', 'Amethyst Ring'),
 gear('Gloves', 'High ES > resistances > cast speed > life',
      'Rare ES gloves, resistances',
      'High-ES rare, cast speed, resistances', 'Embroidered Gloves'),
 gear('Belt', 'ES/life > resistances > flask/charm utility',
      'Rare life/ES belt, resistances',
      'High ES/life rare, resistances, charm slots if useful', 'Double Belt'),
 gear('Jewels', 'ES, chaos damage, Decay inflicted, curse magnitude, resistances',
      'Cheap ES/chaos-damage jewel',
      'ES + chaos damage + cast speed jewel (feeds Crystalline Phylactery at 100% increased effect)', 'Sapphire'),
]

def row(order, slot, name, req, status, min_stats, why, downside, price, icon_name):
    return {'order': order, 'slot': slot, 'name': name, 'req': req, 'status': status,
            'minStats': min_stats, 'why': why, 'downside': downside, 'price': price,
            **icon(icon_name)}
endgame_gear = {
 'title': 'Soul Bank gear — buy order (custom build, untested)',
 'note': 'Checked 2026-12-24 vs poe2db.tw (reqs/names) + Mobalytics ED Contagion Lich guide (updated Dec 20 2026). Minimums are derived shopping floors; prices volatile — screenshot before paying. Damage scaling: chaos levels > spell damage > Withered magnitude > Decay inflicted > curse magnitude > cast speed.',
 'current': 'New character plan: Rending Staff at 33 unlocks Soulrend cash-out; Atziri\'s Disdain ~40. Scores are analysis for Jack\'s GTX 1660 SUPER (relax 9, map 8, boss 8, DPS 8, GPU safety 9), not measured temps/DPS.',
 'targets': ['Chaos spell levels on staff + amulet first', 'ES pool + resistances 75/75/75 in maps, chaos resistance rising',
             'Movement speed 25-30% boots', 'GPU rules: Dark Effigy boss-only, Soulrend rare/boss only, 2 casts per pack'],
 'rows': [
  row(1, 'Weapon (buy first)', 'Rending Staff', '33 · 60 Int', 'CORE — grants Soulrend',
      'Min +3 to Level of Chaos Spell Skills, spell damage, cast speed; best +4/+5 + Wither magnitude',
      'Chaos levels scale ED, Contagion, Dark Effigy and Soulrend together; Soulrend is the Decay cash-out',
      'Two-handed: no focus, less ES than wand+focus', 'Screenshot price; skip Divine premium for +5 before resistances capped', 'Rending Staff'),
  row(2, 'Helmet', "Atziri's Disdain (Gold Circlet)", '40 · 58 Int', 'CORE — Lich defence',
      'High ES-from-life roll (10-15%), corrupted 2 sockets preferred; +(60-100) mana, rarity',
      'Core Eternal Life defence layer with Soulless Form + Heavy Buffer',
      'Bad rolls overpriced in launch market; 10% damage bypasses ES is part of the design',
      'Check exact copy/price; skip bad-roll premium', "Atziri's Disdain"),
  row(3, 'Amulet', 'Rare amulet (+chaos levels)', 'Check listing', 'BUY — damage',
      'Min +2 to Level of Chaos Spell Skills, ES, Spirit or resistances',
      'Second-biggest damage slot after staff', 'Spirit vs resistance trade-off; fix resistances elsewhere if Spirit wins',
      'Chaos–low Divine by rolls; screenshot', 'Solar Amulet'),
  row(4, 'Body armour', 'Rare high-ES body armour', 'Check listing', 'BUY — defence pool',
      'High ES, life, at least two resistances', 'Main ES defence pool; +Spirit helps Blasphemy',
      'No unique effect; ES bases pricey when resistances also needed', 'Pay for ES+res together, skip ES-only premium', 'Havoc Raiment'),
  row(5, 'Boots', 'Rare movement-speed boots', 'Check listing', 'BUY — map speed',
      'Movement speed 25-30%, ES, resistances', 'Map speed and dodging are part of the build',
      '30% + ES + res together is the expensive combo', '25% good-res copy beats 30% no-res copy', 'Lattice Sandals'),
  row(6, 'Rings x2', 'Rare chaos/cast-speed rings', 'Check listing', 'BUY — fix gaps',
      'Chaos damage or cast speed, life, resistances, mana regeneration',
      'Fix resistances and early mana first, damage second', 'Perfect chaos+cast+res rings are luxury',
      'Buy gap-fixing copies cheap; skip perfect-roll premium', 'Amethyst Ring'),
  row(7, 'Gloves / Belt / Jewels', 'Rare ES gloves, belt, jewels', 'Check listing', 'BUY LAST — fill slots',
      'ES, resistances, cast speed, chaos damage, Decay inflicted, curse magnitude',
      'Completes ES pool and Decay/curse scaling', 'Jewel value hard to judge — compare ES+damage per price',
      'Cheap fillers first; luxury jewel only after staff/amulet/helmet', 'Sapphire'),
 ],
 'buyOrder': ['1 Rending Staff at 33 (+3 chaos levels min)', "2 Atziri's Disdain ~40 (good roll only)",
              '3 Amulet +2 chaos levels', '4 Body armour ES+life+res', '5 Boots 25-30% MS',
              '6 Rings fix resistances/mana', '7 Gloves/belt/jewels fill ES + Decay/curse'],
 'skip': ['Herald/minion/Bonestorm clear add-ons — breaks GPU-light design',
          'Derange socket before ES pool feels safe (ES cost)',
          'Divine premium for +5 staff / perfect rings before resistances capped',
          'Wand+focus swap that loses Soulrend (build engine)'],
}

def prog_row(slot, name, req, min_stats, icon_name):
    return {'slot': slot, 'name': name, 'req': req, 'minStats': min_stats, **icon(icon_name)}
gear_progression = {
 'basis': 'derived stages + poe2db-verified reqs (labelled)',
 'note': 'Custom Soul Bank plan 2026-12-24. Minimums are shopping floors (wear 10-20 levels), not guide rolls. Screenshot before buying; recheck resistances after every swap.',
 'stages': [
  {'stage': 'Stage 1 · Campaign start', 'levels': 'Level 1-32', 'note': 'Contagion + Essence Drain carry; spend almost nothing, movement boots only real buy.',
   'rows': [prog_row('Weapon', 'Rare wand/staff (any spell damage)', 'Drop', 'Spell/chaos damage, Intelligence; upgrade from drops', 'Rending Staff'),
            prog_row('Boots', 'Rare movement-speed boots', 'Drop', 'Movement speed 15-25%+, life/ES', 'Lattice Sandals'),
            prog_row('Helmet', 'Rare ES helmet', 'Drop', 'ES, resistances, life', "Atziri's Disdain")]},
  {'stage': 'Stage 2 · Soul Bank online', 'levels': 'Level 33-50', 'note': 'Rending Staff unlocks Soulrend; Dark Effigy + Despair from 31; Atziri\'s Disdain ~40.',
   'rows': [prog_row('Weapon', 'Rending Staff', '33 · 60 Int', '+3 chaos levels min, spell damage, cast speed', 'Rending Staff'),
            prog_row('Helmet', "Atziri's Disdain", '40 · 58 Int', 'High ES-from-life roll; check price', "Atziri's Disdain"),
            prog_row('Amulet', 'Rare +chaos amulet', 'Check listing', '+1/+2 chaos levels, ES, resistances', 'Solar Amulet')]},
  {'stage': 'Stage 3 · Maps to endgame', 'levels': 'Level 50+', 'note': 'Drop Bonestorm/Unearth for GPU. Cap resistances, grow ES, then chaos levels.',
   'rows': [prog_row('Body armour', 'Rare high-ES body', 'Check listing', 'High ES, life, two+ resistances', 'Havoc Raiment'),
            prog_row('Rings', 'Rare chaos/cast-speed rings', 'Check listing', 'Chaos damage/cast speed, life, resistances, mana regen', 'Amethyst Ring'),
            prog_row('Jewels', 'ES/chaos jewels', 'Check listing', 'ES, chaos damage, Decay inflicted, curse magnitude', 'Sapphire')]},
 ],
 'warnings': ['Persistence support does not exist in 1.0.1 — use Prolonged Duration (poe2db checked)',
              'Dark Effigy on normal packs breaks the GPU-light design — boss only',
              'Soulrend drains Decay faster than ED/Contagion generate it — time the cash-out'],
}

def step(stage, levels, goal, gear_l, gems, tree_l, asc, campaign, rotation, extras, buy):
    return {'stage': stage, 'levels': levels, 'goal': goal, 'gear': gear_l, 'gems': gems,
            'tree': tree_l, 'ascendancy': asc, 'campaign': campaign, 'rotation': rotation,
            'extras': extras, 'buyOrder': buy}
step_guide = [
 step('Stage 1 · Levels 1-21 · Two-button start', '1-21', 'Contagion + Essence Drain online; save currency.',
      ['Boots movement speed first buy; other slots drops with life/ES/resistances.'],
      ['Level 1 Contagion; level 6 Essence Drain becomes main skill.', 'Supports in order: Swift Affliction, Magnified Area, Controlled Destruction as they drop.'],
      ['Witch chaos/ES core: Raw Power, Potent Incantation, Pure Energy, Heavy Buffer. Attribute nodes: Intelligence.'],
      'None yet. Intelligence main; Dex/Str only for support requirements.',
      'Campaign resistance rewards as they come; keep elemental resistances climbing.',
      'Packs: Contagion -> Essence Drain -> walk. Bosses: keep both DoTs up, dodge.',
      'No Herald, no minion army (GPU rule from day one).', 'Boots only; save for Rending Staff.'),
 step('Stage 2 · Levels 22-32 · Curses + boss kit', '22-32', 'Temporal Chains aura, then Dark Effigy + Despair boss kit at 31.',
      ['ES/resistance rares; prepare 60 Int for Rending Staff at 33.'],
      ['Level 22 Temporal Chains; ~26 Blasphemy + Temporal Chains if 60 Spirit (Slow Potency).',
       'Level 31 Dark Effigy (Overabundance II, Withering Touch) + Despair (Decaying Hex, Heightened Curse). Whispers of Doom for two curses.'],
      ['Chaos core: Lingering Horror, Void, Dark Entries; Whispers of Doom by Act 3.'],
      '1st trial: Soulless Form. 2nd trial: Eternal Life.',
      'Keep resistances capped for the act; chaos resistance starts mattering.',
      'Packs unchanged 2 casts. Boss: Despair -> Contagion -> ED -> Dark Effigy x2.',
      'Dark Effigy boss-only (GPU).', 'Save currency; Rending Staff next stage.'),
 step('Stage 3 · Levels 33-50 · Soul Bank online', '33-50', 'Soulrend cash-out unlocked; Atziri\'s Disdain ~40.',
      ['Rending Staff req 33/60 Int: +3 chaos levels min, spell damage, cast speed.',
       "Atziri's Disdain req 40/58 Int: good ES-from-life roll only, screenshot price."],
      ['Soulrend supports: Deliberation -> Swift Affliction II -> Acrimony -> Chaos Mastery -> Derange (Derange last, ES cost).'],
      ['ES/recharge + Decay notables: Apostle of Decay, Necrolyte; Wither Away, Pure Chaos.'],
      '3rd trial: Eldritch Empowerment (sacrifice 5% max ES per spell for 30% more damage, does not interrupt recharge) if ES pool/recharge ready; otherwise Crystalline Phylactery 3rd and Eldritch 4th.',
      'Finish campaign resistances; start chaos resistance.',
      'Boss: Despair -> Contagion -> ED -> Dark Effigy x2 -> wait 2-3s Decay -> Soulrend cash-out -> refresh ED.',
      'Test checkpoint L33 + L50: map time, boss time, GPU temp 10 min, FPS dense pack.',
      'Staff -> helmet -> amulet +chaos.'),
 step('Stage 4 · Early maps', '50-70', 'Cap resistances, grow ES, keep GPU rules.',
      ['Body high ES+life+res; boots 25-30% MS; rings fix resistances/mana.'],
      ['Drop Bonestorm/Unearth completely (GPU). Soul Extraction only as fallback test.'],
      ['ES stack: Melding, Dampening Shield, Patient/Enhanced Barrier, Preservation.'],
      '4th ascendancy when ready: Crystalline Phylactery (basic jewel 100% increased effect; best jewel ES + chaos damage + cast speed; 50% more mana cost if no ES; Rupture the Soul temporary if no good jewel).',
      'Maps penalty: elemental resistances 75/75/75 shown in maps; chaos rising.',
      'Packs 2 casts; rares + Soulrend; bosses full Decay bank rotation.',
      'If GPU hot: one Dark Effigy instead of two. FPS cap 60 test, Dynamic Culling on.',
      'Body -> boots -> rings.'),
 step('Stage 5 · Endgame scaling', '70+', 'Chaos levels + ES ceiling; verify before luxury spends.',
      ['Staff +4/+5 chaos, amulet +2 chaos, ES jewels, Decay/curse magnitude.'],
      ['Quality/support tiers per tooltip; Derange only with safe ES pool.'],
      ['Finish chaos/ES/recharge targets; jewel sockets for ES+damage.'],
      'Eldritch Empowerment + Crystalline Phylactery online once ES pool/recharge and jewel are ready.',
      'Chaos resistance toward cap for red maps/pinnacle.',
      'Same rotation; boss speed from Decay timing + gear levels.',
      'Untested exact DPS/temp — measure boss time + GPU temp before calling it best.',
      'Luxury only after resistances/ES capped.'),
]

def pick(order, when, gem_type, pick_name, why, for_skill=None):
    d = {'order': order, 'when': when, 'gemType': gem_type, 'pick': pick_name, 'why': why}
    if for_skill: d['forSkill'] = for_skill
    return d
pick_order = [
 pick(1, 'Level 1 · first gem', 'skill', 'Contagion', 'Cast first on every pack; spreads ED on death.'),
 pick(2, 'Level 6', 'skill', 'Essence Drain', 'Main skill: chaos DoT + Decay generator.'),
 pick(3, 'First supports', 'support', 'Swift Affliction', 'First ED support in our order.', 'Essence Drain'),
 pick(4, 'Early support', 'support', 'Magnified Area', 'Contagion spread radius.', 'Contagion'),
 pick(5, 'Early support', 'support', 'Controlled Destruction', 'ED damage; no crit reliance.', 'Essence Drain'),
 pick(6, 'Level 22', 'skill', 'Temporal Chains', 'Slow + DoT duration; later inside Blasphemy.'),
 pick(7, 'Level ~26 · 60 Spirit', 'spirit', 'Blasphemy', 'Temporal Chains aura, toggle ON once.', 'Blasphemy'),
 pick(8, 'Support', 'support', 'Slow Potency', 'Stronger Temporal Chains slow.', 'Blasphemy'),
 pick(9, 'Level 31', 'skill', 'Dark Effigy', 'Boss-only totems (GPU rule).'),
 pick(10, 'Level 31', 'skill', 'Despair', 'Boss curse; Decaying Hex adds Decay.'),
 pick(11, 'Support', 'support', 'Decaying Hex', 'Despair inflicts Decay.', 'Despair'),
 pick(12, 'Support', 'support', 'Overabundance II', 'Two Dark Effigy totems.', 'Dark Effigy'),
 pick(13, 'Level 33 · Rending Staff', 'skill', 'Soulrend', 'Granted by staff; Decay cash-out on rares/bosses.'),
 pick(14, 'Support order', 'support', 'Deliberation', 'Soulrend support 1 (Mobalytics order).', 'Soulrend'),
 pick(15, 'Support order', 'support', 'Swift Affliction II', 'Soulrend support 2.', 'Soulrend'),
 pick(16, 'Support order', 'support', 'Acrimony', 'Soulrend support 3; stops boss regen.', 'Soulrend'),
 pick(17, 'Jeweller priority', 'jeweller', 'Essence Drain sockets first', 'Main skill sockets before utility.', 'Essence Drain'),
 pick(18, 'Late support', 'support', 'Derange', 'Soulrend last support; ES cost — only when ES safe.', 'Soulrend'),
]

def lvl(skill, priority, action, target, req, quality, why):
    return {'skill': skill, 'priority': priority, 'action': action, 'target': target,
            'requirement': req, 'quality': quality, 'why': why}
gem_levels = [
 lvl('Essence Drain', '1 — highest', 'Level up first', '20', 'Int rises each level — check tooltip', 'Medium — after supports', 'Main DoT + Decay generation scales with level.'),
 lvl('Contagion', '2', 'Level up second', '20 late', 'Int rises; low-level copy can cut mana cost in maps', 'Medium', 'Spread vehicle; damage secondary.'),
 lvl('Soulrend', '1 — gear', 'Level via Rending Staff implicit', 'Staff roll (up to 20)', 'Staff req 33/60 Int', 'Granted — no Prism', 'Cash-out damage from staff chaos levels.'),
 lvl('Dark Effigy', '3', 'Level after ED/Contagion', '20 late', 'Level 31 unlock', 'Medium', 'Boss totem damage.'),
 lvl('Despair', '3', 'Level with boss kit', '20 late', 'Level 31 unlock', 'Medium', 'Chaos resistance shred + Decay.'),
 lvl('Blasphemy', '4', 'Level when Spirit allows', 'As Spirit allows', '60 Spirit with Temporal Chains', 'Low', 'Aura carrier; Temporal Chains level matters more.'),
 lvl('Soul Extraction', 'Fallback', 'Only if boss test too slow', 'As needed', 'Level 11 uncut gem', 'Low', 'Higher cash-out, close-range channel downside.'),
]

sources = [
 'https://mobalytics.gg/poe-2/builds/chaos-dot-lich-starter-deadrabbit?ws-ngf5-f7d82102-7e77-4a44-ad24-33b67e8ae7bf=activeVariantId%2Cdefault-variant',
 'https://poe2db.tw/us/Decay',
 'https://poe2db.tw/us/Rending_Staff',
 'https://arpgdb.com/path-of-exile-2/guides/essence-drain-contagion-lich-build/',
 'https://pathofexile2.com/community/post/24252',
]
build = {
 'id': 'soul-bank-lich',
 'name': 'Soul Bank Lich (Original)',
 'class': 'Witch', 'ascendancy': 'Lich', 'tier': 'A', 'difficulty': 'Easy', 'budget': 'Low',
 'mainSkill': 'Essence Drain + Soulrend', 'mapping': 4, 'bossing': 4, 'confidence': 'low',
 'creator': 'Original by Muse for Jack — custom GPU-light theorycraft, untested',
 'kind': 'ai-analysis', 'version': '1.0.1',
 'summary': ('CUSTOM/UNTESTED theorycraft by Muse for Jack (GTX 1660 SUPER): Essence Drain + Contagion '
             'clear packs in 2 casts and store Decay; Soulrend from Rending Staff cashes out Decay on '
             'rares/bosses; Dark Effigy boss-only. Scores are analysis, not measured: relax 9/10, map 8/10, '
             'boss 8/10, DPS 8/10 sustained, GPU safety 9/10. Exact DPS/GPU temp untested — test at L33/50/maps.'),
 'strengths': ['Relax 2-cast pack clear: Contagion -> Essence Drain -> walk',
               'GPU-light by design: no Herald, no minions, no Bonestorm spam, Dark Effigy boss-only',
               'Decay bank + Soulrend cash-out fixes classic ED slow-boss weakness (theory, untested)',
               'Cheap core: Rending Staff at 33, Atziri\'s Disdain ~40, rare ES gear'],
 'weaknesses': ['UNTESTED custom mix — exact DPS, boss time and GPU temp not measured yet',
                'Boss needs 2-3s Decay build-up; Soulrend drains Decay faster than generated, timing matters',
                'Derange ES cost + early mana tightness; staff loses focus ES'],
 'skills': ['Essence Drain', 'Contagion', 'Soulrend', 'Dark Effigy', 'Despair', 'Blasphemy', 'Temporal Chains'],
 'supports': ('ED: Swift Affliction, Chaos Mastery, Intense Agony, Controlled Destruction, Prolonged Duration I. '
              'Contagion: Magnified Area, Prolonged Duration I, Hinder. Soulrend: Deliberation, Swift Affliction II, '
              'Acrimony, Chaos Mastery, Derange. Dark Effigy: Overabundance II, Withering Touch. '
              'Despair: Decaying Hex, Heightened Curse. Blasphemy: Temporal Chains, Slow Potency.'),
 'gear': ['Rending Staff req 33/60 Int (+3 chaos levels min, grants Soulrend)',
          "Atziri's Disdain req 40/58 Int (core Lich defence)",
          'Amulet +2 chaos levels, ES, Spirit/res; high-ES body; 25-30% MS boots'],
 'passive': ('Witch chaos-DoT/ES core (Raw Power, Potent Incantation, Lingering Horror, Void, Dark Entries, '
             'Whispers of Doom, Decay notables Apostle of Decay/Necrolyte, ES/recharge stack). '
             'Attribute nodes: Intelligence default, Dex/Str only for requirements. '
             'Ascendancy Soulless Form -> Eternal Life -> Eldritch Empowerment -> Crystalline Phylactery '
             '(Eldritch: 5% max ES sacrifice per spell for 30% more damage, recharge uninterrupted, '
             'trial 3 only when ES pool/recharge ready else swap 3/4; Crystalline: basic jewel 100% '
             'increased effect, best ES+chaos+cast speed, 50% more mana cost if no ES, Rupture the Soul '
             'temporary if no good jewel).'),
 'tags': ['chaos', 'original', 'untested', 'gpu-light', 'relax', 'decay', 'soulrend'],
 'verification': ('Custom synthesis researched 2026-12-24 (patch 1.0.1): poe2db.tw name/req checks '
                  '(Persistence does not exist — Prolonged Duration correction), Mobalytics ED Lich guide '
                  'updated Dec 20 2026, arpgdb ED Lich guide, GGG 1.0.1 notes. No author plays this exact '
                  'GPU-light mix; labelled untested theorycraft.'),
 'sources': sources,
 'progression': {'kind': 'ai-analysis',
   'note': 'Custom Soul Bank plan; stage order guidance, verify in game at L33/50/maps test checkpoints.',
   'leveling': ['L1 Contagion, L6 Essence Drain main; packs Contagion -> ED -> walk.',
                'L22 Temporal Chains, ~L26 Blasphemy aura (60 Spirit), L31 Dark Effigy + Despair boss kit.',
                'L33 Rending Staff unlocks Soulrend cash-out; ~L40 Atziri\'s Disdain.'],
   'earlyMaps': ['Drop Bonestorm/Unearth for GPU; Dark Effigy boss-only, Soulrend rare/boss only.',
                 'Cap elemental resistances, grow ES pool, chaos resistance rising.',
                 'Test: map time, boss time, GPU temp 10 min, FPS dense pack, deaths/mana.'],
   'endgame': ['Chaos levels staff+amulet, ES ceiling, Decay/curse magnitude scaling.',
               'Fallbacks: boss slow -> Soul Extraction; GPU hot -> one Dark Effigy.',
               'Exact DPS/temp untested — measure before luxury spends.']},
 'detail': {
  'basis': 'original-derived', 'confidence': 'low',
  'verification': ('Original GPU-light variant of proven ED/Contagion + Decay/Soulrend mechanics. '
                   'Researched 2026-12-24 vs poe2db.tw, Mobalytics (Dec 20 2026), arpgdb, GGG 1.0.1 notes. '
                   'Untested as a full character; scores are effect-density analysis for GTX 1660 SUPER.'),
  'sources': [
    {'creator': 'DEADRABB1T (Mobalytics, updated Dec 20 2026)', 'title': '[1.0] ED Contagion Lich League Starter', 'url': sources[0]},
    {'creator': 'PoE2DB', 'title': 'Decay — PoE2DB', 'url': sources[1]},
    {'creator': 'PoE2DB', 'title': 'Rending Staff — PoE2DB', 'url': sources[2]},
    {'creator': 'arpgdb', 'title': 'Essence Drain Contagion Lich Build (1.0)', 'url': sources[3]},
    {'creator': 'Grinding Gear Games', 'title': 'GGG 1.0.1 patch notes', 'url': sources[4]}],
  'leveling': ['L1 Contagion; L6 Essence Drain main — packs: Contagion -> ED -> walk.',
               'L22 Temporal Chains; ~L26 Blasphemy + Temporal Chains if 60 Spirit (Slow Potency).',
               'L31 Dark Effigy + Despair boss kit; Whispers of Doom for two curses.',
               'L33 Rending Staff (req 33/60 Int) unlocks Soulrend; ~L40 Atziri\'s Disdain (req 40/58 Int).',
               'Maps: drop Bonestorm/Unearth completely for GPU safety.'],
  'ascendancyOrder': ['Soulless Form (mana regen + defence)',
                      "Eternal Life (core Lich defence; stronger with Atziri's Disdain + Heavy Buffer)",
                      'Eldritch Empowerment (trial 3: sacrifice 5% of max Energy Shield per spell for 30% more damage, does not interrupt recharge; take only when ES pool/recharge ready, otherwise swap 3/4 with Crystalline Phylactery)',
                      'Crystalline Phylactery (trial 4: socket a basic jewel with 100% increased effect; best jewel Energy Shield + chaos damage + cast speed; 50% more mana cost if you have no Energy Shield; Rupture the Soul temporary alternative if no good jewel)'],
  'passivePriorities': ['Chaos core: Raw Power, Potent Incantation, Lingering Horror, Void, Dark Entries',
                        'Whispers of Doom for Despair + Temporal Chains together (by Act 3)',
                        'Decay notables Apostle of Decay + Necrolyte; Wither Away + Pure Chaos',
                        'ES/recharge: Pure Energy, Heavy Buffer, Melding, Dampening Shield, Patient/Enhanced Barrier, Preservation',
                        'Attribute nodes: Intelligence default; Dexterity/Strength only for support/gear requirements'],
  'keyUniques': ['Rending Staff — grants Soulrend (req 33/60 Int)',
                 "Atziri's Disdain — core Lich helmet (req 40/58 Int)"],
  'rotation': ['Packs (2 buttons): Contagion -> Essence Drain -> walk to next pack.',
               'Rare: Contagion -> Essence Drain -> one Soulrend if still alive -> keep walking.',
               'Boss: Despair -> Contagion -> Essence Drain -> Dark Effigy x2 -> wait 2-3s Decay build -> Soulrend cash-out -> refresh ED, repeat.',
               'GPU rules: no Herald, no minions, no Bonestorm after 31, Dark Effigy boss-only, Soulrend rare/boss only, FPS cap 60 test, Dynamic Culling on.'],
  'defenses': ['Large ES pool + recharge (Lich Eternal Life core)',
               "Soulless Form + Eternal Life + Heavy Buffer + Atziri's Disdain mitigation layer",
               'Temporal Chains slow aura via Blasphemy; ranged DoT playstyle, keep moving',
               'Elemental resistances 75/75/75 in maps; chaos resistance rising to cap late'],
  'budgetUpgrades': ['1. Rending Staff +3 chaos levels at 33', "2. Atziri's Disdain good roll ~40",
                     '3. Amulet +2 chaos levels', '4. High-ES body + 25-30% MS boots',
                     '5. Rings fix resistances/mana, then gloves/belt/jewels'],
  'endgameScaling': ['Chaos spell levels (staff + amulet) main axis',
                     'Spell damage > Withered magnitude > Decay inflicted > curse magnitude > cast speed',
                     'ES pool enables Derange + Eldritch Empowerment safely',
                     'Dense maps best content; boss speed from Decay timing (untested exact DPS)'],
  'mappingTips': ['Two casts per pack, keep walking; pull packs together for Contagion spread',
                  '1.0.1 Contagion spreads Poison to 3-5 enemies — poison layers spread with clear',
                  'Dark Effigy/Soulrend off normal packs = GPU stays cool'],
  'bossingTips': ['Pre-place Dark Effigy x2, Despair first, bank Decay 2-3s, Soulrend cash-out',
                  'Refresh ED before cash-out so Decay keeps generating',
                  'Fallback if boss slow in test: Soul Extraction channel cash-out'],
  'gaps': ['UNTESTED custom build: exact DPS, boss time, GPU temperature unmeasured — test L33/50/early maps',
           'Tree reused from ED Lich derived allocation; Soul Bank exact tree untested',
           'Persistence support does not exist in 1.0.1 (poe2db 404) — Prolonged Duration used instead',
           'Prices/trade availability volatile — screenshot before paying'],
  'gemLinks': gem_links,
  'gearBySlot': gear_by_slot,
  'gemPickOrder': pick_order,
  'gemPickOrderBasis': 'derived',
  'gemPickOrderConfidence': 'medium',
  'gemPickOrderGaps': ['Derived from Soul Bank leveling plan + Mobalytics Soulrend support order; exact uncut-gem drop timing varies'],
  'gearProgression': gear_progression,
  'treeAllocation': tree,
  'stepByStepGuide': step_guide,
  'stepByStepNote': 'Custom Soul Bank step guide (untested theorycraft, patch 1.0.1, researched 2026-12-24). Test checkpoints L33/50/early maps: map time, boss time, GPU temp, FPS, deaths/mana.',
  'skillBar': {'basis': 'suggested',
    'note': 'SUGGESTED keybinds (WASD defaults LMB/MMB/RMB/Q/E/R/T/F + Ctrl second set) — not official, rebind freely. Click-to-move: LMB stays Move, shift skills one key right.',
    'slots': [
      {'key': 'LMB', 'skill': 'Move', 'use': 'Walk packs — DoTs do the work.', 'stage': 'Always'},
      {'key': 'RMB', 'skill': 'Essence Drain', 'use': 'Main skill, cast second on Contagion target.', 'stage': 'Packs + boss'},
      {'key': 'Q', 'skill': 'Contagion', 'use': 'Cast FIRST on every pack.', 'stage': 'Packs + boss'},
      {'key': 'E', 'skill': 'Soulrend', 'use': 'Decay cash-out on rares/bosses only (GPU rule).', 'stage': 'Rare / boss'},
      {'key': 'R', 'skill': 'Dark Effigy', 'use': 'Boss-only totems x2 (GPU rule).', 'stage': 'Boss'},
      {'key': 'T', 'skill': 'Despair', 'use': 'Boss curse opener.', 'stage': 'Boss setup'},
      {'key': 'F', 'skill': 'Blasphemy', 'use': 'Temporal Chains aura — toggle ON once.', 'stage': 'Buff ON'},
      {'key': 'Ctrl+E', 'skill': 'Soul Extraction', 'use': 'Fallback boss cash-out if Soulrend tests slow.', 'stage': 'Fallback'}],
    'rotation': ['Packs: Contagion (Q) -> Essence Drain (RMB) -> walk.',
                 'Rare: + Soulrend (E) once if alive.',
                 'Boss: Despair (T) -> Contagion -> ED -> Dark Effigy x2 (R) -> wait 2-3s -> Soulrend (E) -> refresh ED.']},
  'gemLevelGuide': gem_levels,
  'gemLevelNote': 'Gem levels max 20 from uncut gems; +chaos levels on staff/amulet push past that. Level ED first, Contagion second; Soulrend level comes from Rending Staff roll.',
  'endgameGearGuide': endgame_gear,
 },
}

# Gameplay Steps + early-level gameplay (Jack approved 2026-12-25) live in
# add_soul_bank_gameplay.py so re-running this tool never reverts them.
from add_soul_bank_gameplay import GAMEPLAY, LEVELING
build['detail']['gameplaySteps'] = GAMEPLAY
build['detail']['leveling'] = LEVELING

k['builds'] = [b for b in k['builds'] if b['id'] != 'soul-bank-lich'] + [build]
k['meta']['detailResearch'] = ('26 builds with detailed guides (18 sourced, 6 partial, 2 original-derived), '
  'per-class gear guides for all 10 classes (slot stat priorities + real base icons), plus detailed beginner, '
  'crafting, boss, farming, mechanics, item and skill guides. Gaps are shown per section.')
k['meta']['researchedAt'] = '2026-12-24'
P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('builds', len(k['builds']), 'gemIcons', len(k['gemIcons']))
