#!/usr/bin/env python3
"""Soul Bank Lich gem requirements wiki table (Jack level 52, Spirit 101).
Source: workspace/your_files/soul-bank-lich/gem-level-requirements.md,
checked 2026-12-26 poe2db + Mobalytics Dec 20-21 + 1.0.0 game data.
Idempotent; then research_engine.py export. NO push."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text())
b = next(x for x in k['builds'] if x['id'] == 'soul-bank-lich')

def sup(name, tier, gate, note): return {'name': name, 'tier': tier, 'gate': gate, 'note': note}
b['detail']['gemRequirements'] = {
 'title': 'Gem requirements — wiki table (level 52, Spirit 101)',
 'note': ('Tier = uncut gem level to cut it. Support gates: T1 start, T2 item level 16, '
          'T3 ilvl 33, T4 ilvl 45, T5 ilvl 55. At level 52 cut T1-T4 yourself; '
          'Tier 5 (Chaos Mastery, Heightened Curse, Chain III) trade or wait ~3 levels. '
          'Every support adds +5 attribute requirement (Prolonged Duration II +5 Str, '
          'Slow Potency +5 Dex). Checked 2026-12-26: poe2db, Mobalytics Dec 20-21, '
          '1.0.0 game-data tables. Patch 1.0.1.'),
 'curve': {'gem': list(range(1, 21)),
           'char': [1,3,6,10,14,18,22,26,31,36,41,46,52,58,64,66,72,78,84,90],
           'int': [4,9,14,21,28,35,41,48,57,65,74,82,92,103,113,116,126,137,147,157],
           'highlight': 13,
           'note': 'All Int skill gems share this curve. Level 52 = gem 13 (92 Int); next gem 14 at char 58 (103 Int); gem 20 char 90 (157 Int). +Chaos/Spell levels on staff/amulet push effective level past this, no extra Int.'},
 'skills': [
  {'name':'Contagion','tier':'1','first':'Char 1, ~4 Int','at52':'Gem 13 (92 Int)','max':'Char 90, 157 Int','note':'Cast first on pack. Level second after ED.'},
  {'name':'Essence Drain','tier':'3','first':'Char 6, 14 Int','at52':'Gem 13 (92 Int)','max':'Char 90, 157 Int','note':'Main DoT + Decay. Level up first, always.'},
  {'name':'Temporal Chains','tier':'7','first':'Char 22, 41 Int','at52':'Gem 13 (92 Int)','max':'Char 90, 157 Int','note':'Skill gem inside Blasphemy. Keep levelling: underlevelled curse stops applying.'},
  {'name':'Dark Effigy','tier':'9','first':'Char 31, 57 Int','at52':'Gem 13 (92 Int)','max':'Char 90, 157 Int','note':'Boss totem. Level after ED/Contagion.'},
  {'name':'Despair','tier':'9','first':'Char 31, 57 Int','at52':'Gem 13 (92 Int)','max':'Char 90, 157 Int','note':'Boss curse. Old level 9 copy capped enemy 47 — upgrade now.'},
  {'name':'Soul Extraction','tier':'11','first':'Char 41, 74 Int','at52':'Gem 13 (92 Int)','max':'Char 90, 157 Int','note':'Decay cash-out channel. Staff fallback; main boss with Ghoul Song wand 61.'},
  {'name':'Soulrend','tier':'Granted','first':'Rending Staff char 33, 60 Int','at52':'Staff roll (Dire Post lvl 10 +2 = eff. 12)','max':'Granted up to 20 by staff ilvl','note':'Not a gem — level from staff. Higher ilvl staff = higher Soulrend.'},
  {'name':'Sigil of Power','tier':'Granted','first':'Chiming Staff Weapon Set 2','at52':'Staff roll','max':'Granted','note':'Optional boss zone. Skip relax/GPU default.'}],
 'spirit': [
  {'name':'Withering Presence','tier':'4','first':'Char 10, 21 Int','reserve':'30 (+10 Clarity I = 40)','at52':'Gem 13 (92 Int)','status':'ON'},
  {'name':'Blasphemy','tier':'8','first':'Char 26, 48 Int','reserve':'60 per curse','at52':'Gem 13 (92 Int)','status':'ON — level Blasphemy + Temporal Chains together'},
  {'name':'Convalescence','tier':'4','first':'Char 10, 21 Int','reserve':'30','at52':'Gem 13 (92 Int)','status':'OFF — needs 130 total; Chronal Sceptre Spirit 196 level 58 unlocks'}],
 'spiritNote': 'Now: Blasphemy 60 + Withering Presence 30 + Clarity I 10 = 100, fits Spirit 101 (1 spare). Endgame + Convalescence 30 = 130 (125 with 20% quality Blasphemy).',
 'supports': [
  {'skill':'Essence Drain','note':'4 sockets now, 5th = Perfect Jeweller','rows':[
    sup('Swift Affliction II',3,'ilvl 33','Core'), sup('Zenith II',3,'ilvl 33','Mana above 90% only; low mana swap Acrimony T2'),
    sup('Chain II',2,'ilvl 16','Clear; boss swap Deliberation in'), sup('Considered Casting',2,'ilvl 16','4th socket'),
    sup('Deliberation',3,'ilvl 33','5th socket'), sup('Chain III / Chaos Mastery',5,'ilvl 55','Later maps / poe.ninja swap')]},
  {'skill':'Contagion','note':'','rows':[
    sup('Unleash',1,'start','Core'), sup('Magnified Area II',3,'ilvl 33','Core'),
    sup('Chaotic Freeze',3,'ilvl 33','Core'), sup('Rapid Casting II',4,'ilvl 45','4th socket'),
    sup('Arcane Surge',1,'start','5th; Decay optional boss-bank swap')]},
  {'skill':'Soulrend','note':'Rending Staff only','rows':[
    sup('Deliberation',3,'ilvl 33','1st'), sup('Swift Affliction II',3,'ilvl 33','2nd'),
    sup('Acrimony',2,'ilvl 16','3rd'), sup('Chaos Mastery',5,'ilvl 55','4th — trade or wait'),
    sup('Derange',4,'ilvl 45','Last, ES safe only (ES cost per cast)')]},
  {'skill':'Dark Effigy','note':'Boss only','rows':[
    sup('Withering Touch',1,'start','Wither on staff'), sup('Urgent Totems II',3,'ilvl 33','Core; check uncut menu (one list says T2)'),
    sup('Controlled Destruction',1,'start','Core'), sup('Overabundance II',4,'ilvl 45','x2 totems — test mana/GPU'),
    sup('Concentrated Area',1,'start','5th socket')]},
  {'skill':'Despair','note':'Boss curse','rows':[
    sup('Decaying Hex',3,'ilvl 33','First — Decay on curse'), sup('Efficiency II',4,'ilvl 45','Mana cost'),
    sup('Heightened Curse',5,'ilvl 55','Trade or wait'), sup('Focused Curse',2,'ilvl 16','Swap if activation slow')]},
  {'skill':'Blasphemy','note':'60 Spirit','rows':[
    sup('Temporal Chains (skill gem)',7,'char 22','The curse itself'), sup('Magnified Area II',3,'ilvl 33','Aura radius'),
    sup('Ritualistic Curse',3,'ilvl 33','Curse area'), sup('Slow Potency',1,'start','4th, +5 Dex')]},
  {'skill':'Withering Presence','note':'30 Spirit','rows':[
    sup('Prolonged Duration II',3,'ilvl 33','+5 Str. Magnified Area CANNOT support this aura'),
    sup('Clarity I',1,'start','+10 Spirit reservation'), sup('Chaos Mastery',5,'ilvl 55','3rd later; never Prolonged I+II')]},
  {'skill':'Soul Extraction','note':'Wand-61 boss / staff fallback','rows':[
    sup('Swift Affliction II',3,'ilvl 33','Core'), sup('Acrimony',2,'ilvl 16','Core'),
    sup('Considered Casting',2,'ilvl 16','Core'), sup('Burgeon II',4,'ilvl 45','Channel ramp'),
    sup('Deliberation',3,'ilvl 33','5th socket')]},
  {'skill':'Convalescence','note':'30 Spirit — OFF until sceptre 58 / Spirit 130','rows':[
    sup('Cooldown Recovery II',4,'ilvl 45','Core'), sup('Prolonged Duration II',3,'ilvl 33','Core'),
    sup('Second Wind II',4,'ilvl 45','Later')]},
  {'skill':'Sigil of Power','note':'Optional Chiming Staff Set 2','rows':[
    sup('Prolonged Duration II',3,'ilvl 33','Optional'), sup('Magnified Area II',3,'ilvl 33','Optional'),
    sup('Rapid Casting II',4,'ilvl 45','Optional')]}],
 'next': [
  'Level every skill/spirit gem to 13 (92 Int) — ED first, Despair urgent (level 9 caps enemy 47).',
  'Cut Tier 4 now: Rapid Casting II, Overabundance II (test x2 mana/GPU), Efficiency II, Burgeon II. Derange only ES safe.',
  'Tier 5 wait/trade: Chaos Mastery, Heightened Curse, Chain III — ilvl 55+, ~3 levels.',
  'Spirit both auras ON 100/101. Convalescence off until sceptre 58. Endgame 130 (125 Blasphemy quality).',
  'Char 58 = gem 14 (103 Int) + sceptre. Ghoul Song wand 61 = Soul Extraction main boss.']}
P.write_text(json.dumps(k, indent=1, ensure_ascii=False))
print('gemRequirements set:', len(b['detail']['gemRequirements']['skills']), 'skills,',
      len(b['detail']['gemRequirements']['spirit']), 'spirit,',
      sum(len(g['rows']) for g in b['detail']['gemRequirements']['supports']), 'supports')
