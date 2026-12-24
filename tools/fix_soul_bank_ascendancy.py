#!/usr/bin/env python3
"""Fix Soul Bank Lich ascendancy order to checked-guide order (idempotent).

Jack approved 2026-12-25. Checked guides (Mobalytics ED Contagion Lich
Dec 15-18 2026, ConquestCapped Lich Dec 15 2026) order:
Soulless Form -> Eternal Life -> Eldritch Empowerment -> Crystalline
Phylactery. Page previously listed Crystalline 3rd / Eldritch 4th.
Build stays labelled custom/untested.
Then: python3 research_engine.py export
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
b = next(x for x in k['builds'] if x['id'] == 'soul-bank-lich')
d = b['detail']

ELDRITCH = ('3. Eldritch Empowerment (trial 3: sacrifice 5% of max Energy Shield per spell '
            'for 30% more damage, does not interrupt recharge; take only when ES pool/recharge '
            'ready, otherwise swap 3/4 with Crystalline Phylactery)')
CRYSTALLINE = ('4. Crystalline Phylactery (trial 4: socket a basic jewel with 100% increased '
               'effect; best jewel Energy Shield + chaos damage + cast speed; 50% more mana '
               'cost if you have no Energy Shield; Rupture the Soul temporary alternative if '
               'no good jewel)')

d['ascendancyOrder'] = [
    'Soulless Form (mana regen + defence)',
    "Eternal Life (core Lich defence; stronger with Atziri's Disdain + Heavy Buffer)",
    ELDRITCH[3:],  # chips add the number; entries stay unnumbered
    CRYSTALLINE[3:],
]

b['passive'] = b['passive'].replace(
    'Ascendancy Soulless Form -> Eternal Life -> Crystalline Phylactery -> Eldritch Empowerment.',
    'Ascendancy Soulless Form -> Eternal Life -> Eldritch Empowerment -> Crystalline Phylactery '
    '(Eldritch: 5% max ES sacrifice per spell for 30% more damage, recharge uninterrupted, '
    'trial 3 only when ES pool/recharge ready else swap 3/4; Crystalline: basic jewel 100% '
    'increased effect, best ES+chaos+cast speed, 50% more mana cost if no ES, Rupture the Soul '
    'temporary if no good jewel).')

tree = d['treeAllocation']
for t in tree['ascendancyTargets']:
    if t['name'] == 'Eldritch Empowerment':
        t['why'] = ELDRITCH
    if t['name'] == 'Crystalline Phylactery':
        t['why'] = CRYSTALLINE
# keep target list in ascendancy order 1-4
order = {'Soulless Form': 1, 'Life': 2, 'Eldritch Empowerment': 3, 'Crystalline Phylactery': 4}
tree['ascendancyTargets'].sort(key=lambda t: order.get(t['name'], 99))
tree['gaps'] = [g for g in tree['gaps']
                if 'defence-first order' not in g and 'matches checked ED Lich guides' not in g]
tree['gaps'].append('Ascendancy order matches checked ED Lich guides (Eldritch 3rd, '
                    'Crystalline 4th); swap 3/4 if ES pool/recharge not ready at trial 3')

steps = d['stepByStepGuide']
steps[2]['ascendancy'] = ('3rd trial: Eldritch Empowerment (sacrifice 5% max ES per spell for '
                          '30% more damage, does not interrupt recharge) if ES pool/recharge '
                          'ready; otherwise Crystalline Phylactery 3rd and Eldritch 4th.')
steps[3]['ascendancy'] = ('4th ascendancy when ready: Crystalline Phylactery (basic jewel 100% '
                          'increased effect; best jewel ES + chaos damage + cast speed; 50% more '
                          'mana cost if no ES; Rupture the Soul temporary if no good jewel).')
steps[4]['ascendancy'] = ('Eldritch Empowerment + Crystalline Phylactery online once ES '
                          'pool/recharge and jewel are ready.')

for g in d['gearBySlot']:
    if g['slot'] == 'Jewels':
        g['endgameOption'] = ('ES + chaos damage + cast speed jewel (feeds Crystalline '
                              'Phylactery at 100% increased effect)')

assert 'UNTESTED' in json.dumps(b), 'custom/untested label must stay'
P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('soul-bank ascendancy order fixed:', ' -> '.join(
    t['name'] for t in tree['ascendancyTargets']))
