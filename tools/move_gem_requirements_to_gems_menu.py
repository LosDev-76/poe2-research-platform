#!/usr/bin/env python3
"""Move gem requirements table to its own top-level Gems menu (Jack
2026-12-26 correction: 'menu sendiri dengan table lvl req pakai gem
stones', not a Soul Bank Gem Links subtab).

Data moves detail.gemRequirements (soul-bank-lich) -> top-level
gemWiki. Scope stays the Soul Bank Lich gemstone set + general tier/
curve rules, labelled as such; expanding to every gem in game is a
separate research pass. Idempotent; then research_engine.py export.
NO push."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text())
b = next(x for x in k['builds'] if x['id'] == 'soul-bank-lich')
req = b['detail'].pop('gemRequirements', None) or k.get('gemWiki')
assert req, 'gemRequirements data missing'
req['title'] = 'Gemstones — level requirements wiki table'
req['scope'] = ('Scope: Soul Bank Lich gemstone set (8 skill, 3 Spirit, '
                '43 support rows) + general Int curve and support tier '
                'gates that apply to every gem. Full all-gems database '
                'is a later research pass.')
k['gemWiki'] = req
P.write_text(json.dumps(k, ensure_ascii=False, indent=1))
print('gemWiki top-level:', len(req['skills']), 'skills,',
      len(req['spirit']), 'spirit,',
      sum(len(g['rows']) for g in req['supports']), 'support rows;',
      'soul-bank subtab data removed:',
      'gemRequirements' not in b['detail'])
