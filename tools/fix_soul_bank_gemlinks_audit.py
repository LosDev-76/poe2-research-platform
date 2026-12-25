#!/usr/bin/env python3
"""Soul Bank gem-links audit 2026-12-26 (Jack level 52, Spirit 101).
Sources: Mobalytics DEADRABB1T Dec 21 2026 Act 4 + Low-Life variants,
arpgdb ED Lich (1.0.1-checked), poe2db support tiers, poe.ninja Dec 23
aggregate (1,050 ED Liches via insanebuild summary). Idempotent;
then research_engine.py export. NO push."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text())
gi = k.setdefault('gemIcons', {})
# representative icons where exact file not in lookup (labelled, precedent:
# Convalescence/Decay entries already use representative icons)
for name, src in [('Arcane Surge', 'Rapid Casting II'),
                  ('Second Wind II', 'Cooldown Recovery II')]:
    if name not in gi and src in gi:
        gi[name] = {'iconUrl': gi[src]['iconUrl'],
                    'iconSource': f"PoE2 Wiki representative ({src} icon; exact {name} file pending)"}
b = next(x for x in k['builds'] if x['id'] == 'soul-bank-lich')
d = b['detail']
links = {g['skill']: g for g in d['gemLinks']}

# --- Essence Drain: Act4 guide 4 sockets; 5th = Deliberation (Perfect),
# Chain III/Chaos Mastery are Tier 5 (ilvl55), Acrimony is Infernalist/
# mana-low swap, NOT Lich endgame default (site note was wrong).
links['Essence Drain']['supports'] = ['Swift Affliction II', 'Zenith II',
    'Chain II', 'Considered Casting', 'Deliberation']
links['Essence Drain']['notes'] = (
 'Level 52 (4 sockets, Mobalytics Act 4): Swift Affliction II + Zenith II '
 '+ Chain II + Considered Casting. 5th socket (Perfect Jeweller) = '
 'Deliberation. Zenith II only while mana above 90% when casting; mana '
 'often low -> swap Zenith II to Acrimony. Tier 5 (ilvl55+) later: '
 'Chain III replaces Chain II for maps, Chaos Mastery poe.ninja-common '
 'swap. Boss: Deliberation in, Chain out if sockets short.')

# --- Contagion: poe.ninja top-5 / guide endgame = Unleash, Magnified II,
# Rapid II, Arcane Surge, Chaotic Freeze. Decay = bank swap, not default.
links['Contagion']['supports'] = ['Unleash', 'Magnified Area II',
    'Chaotic Freeze', 'Rapid Casting II', 'Arcane Surge']
links['Contagion']['notes'] = (
 'Act 3-4: Unleash + Magnified Area II + Chaotic Freeze. 4th/5th sockets '
 'Rapid Casting II + Arcane Surge (guide endgame + poe.ninja Dec 23 top-5). '
 'Decay support = optional boss-bank swap (more Decay, less Contagion '
 'damage); Efficiency II if mana tight. Cast first, ED same enemy.')

# --- Soulrend: exact guide order, stage-gate Chaos Mastery Tier 5.
links['Soulrend']['notes'] = (
 'Rending Staff only. Deliberation -> Swift Affliction II -> Acrimony -> '
 'Chaos Mastery (Tier 5, ilvl55+) -> Derange last, ES safe only. '
 'Acute Affliction (Tier 5) replaces Swift II only if duration under 1s; '
 'do NOT quality staff, quality extends duration past 1s. Rare/boss only. '
 'Ghoul Song wand (61) has no Soulrend: use Soul Extraction instead.')

# --- Dark Effigy: guide Act4 = Overabundance I + Urgent I + Controlled
# (two totems). Site x1 was GPU custom; boss-slow fix = test x2.
links['Dark Effigy']['supports'] = ['Withering Touch', 'Urgent Totems II',
    'Controlled Destruction', 'Overabundance II', 'Concentrated Area']
links['Dark Effigy']['notes'] = (
 'BOSS ONLY. Guide Act 4: Overabundance I + Urgent Totems I + Controlled '
 'Destruction (two totems); poe.ninja endgame Urgent II + Overabundance II '
 '+ Withering Touch + Concentrated Area. Soul Bank x1 = GPU/mana custom, '
 'boss damage cost: if boss slow, socket Overabundance II (Tier 4, '
 'ilvl45) and test x2 mana/GPU. Efficiency II swap if mana drains. '
 'Withering Touch covers Withered on staff (no Chaos Bolt).')

# --- Despair: Decaying first; Heightened Tier 5 ilvl55 (not at 52
# self-found); Focused = custom delay fix; Doedre 65 GPU skip.
links['Despair']['supports'] = ['Decaying Hex', 'Efficiency II',
    'Heightened Curse', 'Focused Curse']
links['Despair']['notes'] = (
 'Decaying Hex first (Decay on curse). Efficiency II Act 4+. Heightened '
 'Curse Tier 5 ilvl55+ (guide lists it Act 4; at level 52 trade or wait). '
 'Focused Curse = Soul Bank custom, halves Whispers activation delay, '
 'swap in if curse feels slow. Doedre Undoing (65) + Impending Doom = '
 'meta endgame, GPU skip. Weapon Set 2 curse points optional.')

# --- Blasphemy: exact; Spirit 101 fits.
links['Blasphemy']['notes'] = (
 'Temporal Chains + Magnified Area II + Ritualistic Curse (guide Act 4); '
 'Slow Potency 4th socket endgame (poe.ninja 86%). Reserves 60 Spirit. '
 'Spirit 101: Blasphemy 60 + Withering Presence 30 + Clarity I 10 = 100, '
 'both auras ON, 1 spare. Convalescence needs 130 total.')

# --- Withering Presence: Chaos Mastery Tier 5 gate.
links['Withering Presence']['notes'] = (
 'Magnified Area CANNOT support Withering Presence. Prolonged Duration II '
 '(Tier 3) + Clarity I (+10 reservation); Chaos Mastery Tier 5 ilvl55+ '
 '3rd socket later, never Prolonged I+II together. Spirit 101 = ON with '
 'Blasphemy (100 total).')

# --- Soul Extraction: exact Act4; wand-61 main boss skill.
links['Soul Extraction']['supports'] = ['Swift Affliction II', 'Acrimony',
    'Considered Casting', 'Burgeon II', 'Deliberation']
links['Soul Extraction']['notes'] = (
 'Guide Act 4: Swift Affliction II + Acrimony + Considered Casting + '
 'Burgeon II; 5th Deliberation (Derange/Chaos Mastery variants endgame). '
 'Rending Staff: fallback channel. Ghoul Song wand 61: MAIN boss Decay '
 'cash-out (no Soulrend), close-range channel downside.')

# --- Convalescence: Spirit gate at 101.
links['Convalescence']['supports'] = ['Cooldown Recovery II',
    'Prolonged Duration II', 'Second Wind II']
links['Convalescence']['notes'] = (
 'Emergency ES button, 30 Spirit, 30s cooldown. NOT at Spirit 101 with '
 'both auras (needs 130 with Clarity I). Ghoul Song + Chronal Sceptre '
 '(Spirit 196, level 58) or Spirit gear unlocks it. Second Wind II later.')

# --- Sigil of Power: guide weapon-set-2 boss skill, was missing.
if 'Sigil of Power' not in links:
    entry = {'skill': 'Sigil of Power',
             'supports': ['Prolonged Duration II', 'Magnified Area II',
                          'Rapid Casting II'],
             'notes': ('Optional boss, Weapon Set 2 Chiming Staff grants it; '
                       'stand in sigil, spend mana. Guide pairs Sigil + '
                       'Despair on Set 2. Skip relax/GPU default; add if '
                       'boss slow. Ghoul Song set has no Sigil unless '
                       'Chiming Staff on Set 2.'),
             'iconUrl': gi.get('Sigil of Power', {}).get(
                 'iconUrl', 'https://www.poe2wiki.net/images/0/03/Sigil_of_Power_skill_icon.png'),
             'iconSource': 'PoE2 Wiki file: Sigil of Power skill icon.png'}
    d['gemLinks'].append(entry)
    links['Sigil of Power'] = entry
if not any(x['skill'] == 'Sigil of Power' for x in d['gemLevelGuide']):
    d['gemLevelGuide'].append({'skill': 'Sigil of Power', 'priority': 'Optional boss',
        'action': 'Chiming Staff Set 2 only', 'target': 'Granted',
        'requirement': 'Weapon Set 2 swap', 'quality': 'Low',
        'why': 'Boss damage zone; skip relax default'})

# --- stale summary line (overview) ---
b['supports'] = (
 'Level 52: ED Swift Affliction II + Zenith II + Chain II + Considered '
 'Casting (5th Deliberation; Chain III/Chaos Mastery Tier 5 ilvl55+). '
 'Contagion Unleash + Magnified Area II + Chaotic Freeze + Rapid Casting '
 'II + Arcane Surge. Soulrend Deliberation + Swift II + Acrimony + Chaos '
 'Mastery (Tier 5) + Derange last. Dark Effigy Withering Touch + Urgent '
 'Totems II + Controlled Destruction (+ Overabundance II x2 boss test). '
 'Despair Decaying Hex + Efficiency II + Heightened Curse (Tier 5). '
 'Blasphemy Temporal Chains + Magnified Area II + Ritualistic Curse + '
 'Slow Potency (60 Spirit). Withering Presence Prolonged Duration II + '
 'Clarity I (40 Spirit; 100 total, fits Spirit 101). Soul Extraction '
 'Swift II + Acrimony + Considered Casting + Burgeon II (wand-61 boss).')

# --- pick order corrections ---
for e in d['gemPickOrder']:
    if e['pick'] == 'Essence Drain sockets first':
        e['why'] = 'Lesser 3rd Zenith II, Greater 4th Considered, Perfect 5th Deliberation'
    if e['order'] == 25:
        e.update(when='Tier 5 ilvl55+', pick='Chaos Mastery / Chain III',
                 why='Tier 5 supports: Chain III maps, Chaos Mastery Soulrend/Withering/ED swap')
    if e['order'] == 23:
        e['why'] = 'Lesser 3rd Zenith II, Greater 4th Considered, Perfect 5th Deliberation'

# --- gameplay band 34-40 + maps stale 5th-socket line ---
for band in d['gameplaySteps']['early']:
    band['check'] = [c.replace(
        'Level 39 ED (3 sockets): Swift Affliction II + Zenith II + Chain II. 4 sockets add Considered Casting; 5 endgame Chaos Mastery.',
        'ED sockets: 3 = Swift Affliction II + Zenith II + Chain II; 4 add Considered Casting; 5 (Perfect) Deliberation. Chain III/Chaos Mastery Tier 5 ilvl55+.')
        for c in band['check']]

d['verification'] = ('Custom GPU-light variant proven ED/Contagion Decay/Soulrend. '
 'Gem-links audit 2026-12-26 (Jack L52 Spirit101) vs Mobalytics DEADRABB1T '
 'Dec 21 Act4/Low-Life, arpgdb 1.0.1, poe2db tiers, poe.ninja Dec 23 '
 'aggregate. Untested full character; GPU scores effect-density analysis.')

P.write_text(json.dumps(k, ensure_ascii=False, indent=1) + '\n')
print('gemlinks audit fixed')
