"""Fix Eviscerate Gem Links: correct best aura supports + level-81 base gem levels.
Idempotent. Aura corrections checked 2026-12-29 (Mobalytics/poe2db):
Herald of Blood +Execute II; War Banner no Efficiency II (cannot support Spirit
reservation); Wind Dancer Maim/Surprise Attack/Magnified Area II (Blinding
Potency alone dead, Pin optional cannot Stun). Base gem 18 now at char 81,
19 at char 84, 20 at char 90; Engage 16 STOP; Whispers 11 at Int 42.
"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
def h(x): return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
before = {b['id']: h(b) for b in k['builds'] if b['id'] != 'eviscerate-master-at-arms'}
b = next(x for x in k['builds'] if x['id'] == 'eviscerate-master-at-arms')
d = b['detail']
links = {gl['skill']: gl for gl in d['gemLinks']}

def set_link(skill, supports, notes):
    links[skill]['supports'] = supports
    links[skill]['notes'] = notes

set_link('Eviscerate', ['Heightened Charges','Close Combat II','Heavy Swing','Momentum','Vampirism'],
 'MAIN DAMAGE Weapon Set I only, two physical two-handed swords. Base gem 18 now at character 81, 19 at character 84, 20 at character 90; quality 20% first = 4 strikes per Frenzy Charge. Supports: Heightened Charges tier 2, Close Combat II tier 5, Heavy Swing tier 4, Momentum tier 2 TEST A/B, Vampirism tier 1 leech.')
set_link('Engage', ['Rapid Attacks II','Charge Profusion II','Ancestral Call II','Efficiency II','Magnified Area II'],
 'BUTTON 1 Greentusk Weapon Set II only. Gem level 16 STOP = 3 Frenzy Charges, higher cost only. Stun I optional swap for Efficiency II or Magnified Area II if cheap — Engage already 100% more Stun Buildup.')
set_link('Whispers of the Damned', [],
 'BOSS extra button before Engage. Gem level 11 now at Intelligence 42 (needs 41 Intelligence, 40% extra Chaos Damage); level 14 needs 57 Intelligence for only 43% — no Intelligence gear needed, skip if expensive. Cooldown 6 seconds. Supports: check in-game menu before cutting expensive tiers.')
set_link('Sandblast', ['Eroding Sands','Magnified Area II','Prolonged Duration II'],
 'Full version boss/map extra, base gem 18 now at character 81, 19 at character 84, 20 at character 90, level as attributes allow. Armour break value physical build.')
set_link('Infernal Cry', ['Raging Cry','Echoing Cry','Tireless'],
 'Full version boss extra before Engage, base gem 18 now at character 81, 19 at character 84, 20 at character 90, Rage + extra Fire.')
set_link('Slicing Winds', [],
 'Full version movement/damage extra, base gem 18 now at character 81, 19 at character 84, 20 at character 90, level as attributes allow. Supports: check in-game menu before cutting expensive tiers.')
set_link('Rending Dash', ['Cooldown Recovery II','Rapid Attacks II','Efficiency II','Magnified Area II','Momentum'],
 'Weapon Set I only, same set as Eviscerate. Panic/movement/cull, base gem 18 now at character 81, 19 at character 84, 20 at character 90, Frenzy on kill, Blood Loss consume leech. Not Engage replacement on boss. Momentum if five sockets.')
set_link('Herald of Blood', ['Magnified Area II','Brutality II','Heft','Execute II'],
 'AURA 30 Spirit ON once, all weapon sets. Explosion physical, Execute II finish low-Life enemies. Base gem 18 now at character 81, 19 at character 84, 20 at character 90. Skip Cannibalism II — additional 30 Spirit, free Spirit only 10.')
set_link('War Banner', ['Prolonged Duration II','Magnified Area II'],
 '30 Spirit reserve ON, press rares/boss at 100 Glory, no Mana or Life cost. Base gem 18 now at character 81, 19 at character 84, 20 at character 90. Efficiency II removed — cannot support skills that reserve Spirit.')
set_link('Wind Dancer', ['Maim','Surprise Attack','Magnified Area II'],
 'AURA 30 Spirit map tanky ON once, evasion stages/knockback. Base gem 18 now at character 81, 19 at character 84, 20 at character 90. Maim slows, Surprise Attack Blinds full-life enemies — Blinding Potency alone does nothing, Gale Force does not Blind by itself, do not socket both. Pin optional only: Gale Force cannot Stun with Pin. Total aura 90/100.')
set_link('Attrition', [],
 'BOSS SWAP for Wind Dancer, 30 Spirit, no supports. Long boss damage ramp/Culling. Do not run with Wind Dancer, Spirit would exceed.')
# Blood of the Arena unchanged

guide = {g['skill']: g for g in d['gemLevelGuide']}
def set_guide(skill, **kw): guide[skill].update(kw)
set_guide('Eviscerate', action='Quality 20% first, base gem 18 now, 19 at character 84, 20 at character 90',
 target='Base 18 now, quality 20%', requirement='Base 18: character 78; base 19: character 84; base 20: character 90, Strength 86, Dexterity 86')
set_guide('Whispers of the Damned', action='Gem level 11 now at Intelligence 42, no Intelligence gear',
 target='11 now', requirement='Gem 11: Intelligence 41, Dexterity 41; gem 14 needs Intelligence 57 for only 43% extra Chaos — skip if expensive',
 why='Boss damage per press before Engage, 40% extra Chaos Damage at level 11.')
for s in ('Sandblast','Infernal Cry','Slicing Winds','Rending Dash'):
    set_guide(s, action='Base gem 18 now at character 81, 19 at character 84, 20 at character 90, level as attributes allow',
     target='Base 18 now, 20 max')
set_guide('Herald of Blood', action='Base gem 18 now at character 81, 19 at character 84, 20 at character 90, Spirit 30 every level',
 target='Base 18 now, 20 max')
set_guide('War Banner', action='Base gem 18 now at character 81, 19 at character 84, 20 at character 90, Spirit 30, press rares/boss at 100 Glory',
 target='Base 18 now, 20 max', requirement='Base 18: character 78; base 20: character 90, Strength 86, Dexterity 86, Spirit 30')
set_guide('Wind Dancer', action='Base gem 18 now at character 81, 19 at character 84, 20 at character 90, keep lower if Dexterity short',
 target='Base 18 now, 20 max practical by Dexterity')

d['gemLevelNote'] = ('GEM LEVEL DETAIL level 81: Eviscerate/Herald of Blood/War Banner/Wind Dancer base gem 18 now, '
 '19 at character 84, 20 at character 90 — do not buy level 19/20 uncut yet if expensive. Eviscerate quality 20% first. '
 'Engage STOP 16. Whispers of the Damned level 11 at Intelligence 42, no Intelligence gear needed. '
 'Sandblast/Infernal Cry/Slicing Winds/Rending Dash base 18 now, max 20. Aura Herald/War/Wind 30 Spirit each total 90/100, '
 'Attrition boss swap for Wind Dancer. War Banner no Efficiency II (cannot support Spirit reservation); '
 'Wind Dancer Surprise Attack not Blinding Potency alone; Pin optional, Gale Force cannot Stun with Pin.')

# gem pick order: correct Whispers why, add aura supports after spirit picks if absent
for s in d['gemPickOrder']:
    if s['pick'] == 'Whispers of the Damned': s['why'] = 'Boss level 11 at Intelligence 42, no Intelligence gear'
    if s['pick'] == 'Eviscerate': s['why'] = 'Quality 20%, base 18 now, 20 at character 90'
existing = {(s['pick'], s.get('forSkill')) for s in d['gemPickOrder']}
adds = [('Magnified Area II','Herald of Blood'),('Brutality II','Herald of Blood'),('Heft','Herald of Blood'),
        ('Execute II','Herald of Blood'),('Prolonged Duration II','War Banner'),('Magnified Area II','War Banner'),
        ('Maim','Wind Dancer'),('Surprise Attack','Wind Dancer'),('Magnified Area II','Wind Dancer')]
# Magnified Area II is one gem copy per character in PoE2 support rules? Keep single pick entry per skill link need:
# site pick order is shopping order; duplicate name entries are intentional per link, renderer handles list.
for name, for_skill in adds:
    if (name, for_skill) not in existing:
        d['gemPickOrder'].append({'order': 0, 'when': 'Aura supports corrected 2026-12-29', 'gemType': 'support',
                                  'pick': name, 'why': f'Best support for {for_skill}', 'forSkill': for_skill})
for i, s in enumerate(d['gemPickOrder'], 1): s['order'] = i
d['gemPickOrderGaps'] = ['Momentum teleport interaction test A/B.',
 'Whispers/Slicing Winds exact support links check in-game menu before cutting expensive tiers.',
 'Support lists are per-skill best; Magnified Area II, Rapid Attacks II, Efficiency II, Momentum and Prolonged Duration II repeat across links — verify one-copy support limit in in-game menu and prioritise Eviscerate/aura links before buying extra copies.']
b['supports'] = ('Spirit 100: Herald of Blood 30 + War Banner 30 + Wind Dancer 30 = 90/100 map tanky; boss swap Wind Dancer to Attrition 30 damage. '
 'Eviscerate Heightened Charges, Close Combat II, Heavy Swing, Momentum test, Vampirism. Engage Rapid Attacks II, Charge Profusion II, Ancestral Call II, Efficiency II, Magnified Area II. '
 'Herald of Blood Magnified Area II, Brutality II, Heft, Execute II. War Banner Prolonged Duration II, Magnified Area II. Wind Dancer Maim, Surprise Attack, Magnified Area II.')
k['meta']['researchedAt'] = '2026-12-30'
P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
after = {x['id']: h(x) for x in k['builds'] if x['id'] != 'eviscerate-master-at-arms'}
print('other builds unchanged:', before == after, len(after))
sys.path.insert(0, str(ROOT))
import research_engine as engine
engine.export_data_js()
import re
html = (ROOT / 'index.html').read_text(encoding='utf-8')
nums = [int(n) for n in re.findall(r'src="assets/data-(\d+)\.js"', html)]
print('chunks derived from index.html:', len(nums), nums[0], '-', nums[-1])
print('gemLinks:', [(gl['skill'], gl['supports']) for gl in d['gemLinks']])
