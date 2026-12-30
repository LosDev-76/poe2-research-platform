"""Remove Infernal Cry elemental setup from pure-physical Eviscerate page.

Jack's build is physical Blood Price/Rage. Infernal Cry remains only in
explicit do-not-use warnings. No GitHub push.
"""
import hashlib, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
def h(x): return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
before = {b['id']: h(b) for b in k['builds'] if b['id'] != 'eviscerate-master-at-arms'}
b = next(x for x in k['builds'] if x['id'] == 'eviscerate-master-at-arms')
d = b['detail']

b['summary'] = ("Pure physical Eviscerate Master at Arms, no Kaom and no Aspect of the Sisters/Infernal Cry elemental setup: "
                "Blood Price + Morior Invictus, Engage fills Frenzy Charges on Greentusk set, Eviscerate spends them on physical swords. "
                "Short Temper + Rage III Rage source, Sandblast Armour Break, Herald of Blood, Wind Dancer level 10 at Dexterity 71, "
                "Herald of Ash map / Attrition boss. Rarity 80%+ gear plan, Cold Resistance exact cap protected.")
b['skills'] = [
 'Eviscerate — Weapon Set I, physical Greatsword set',
 'Engage — Weapon Set II, Greentusk x2, Rage III',
 'Sandblast — Zerphi Infamy Armour Break disk',
 'Herald of Blood — passive 30 Spirit',
 'Wind Dancer — gem level 10 at Dexterity 71, 30 Spirit',
 'Herald of Ash map / Attrition boss — 30 Spirit swap',
 'War Banner — Glory choice against Sandblast',
 'Rending Dash — panic movement',
 'Blood of the Arena — granted ascendancy',
]
b['weaknesses'] = [
 'Blood Price has no resistances or rarity; Cold Resistance exact cap must be protected on boots/rings',
 'Dexterity 71: Wind Dancer gem level 10 only until Dexterity gear/tree fixes requirement',
 'Rage empty without Short Temper, Rage III on Engage, or Ruby jewel Rage line',
 'Atalui Bloodletting and Silas Hunger expensive; Silas Corrupted Blood danger',
]

# Gem links: remove Infernal Cry; align Engage/Sandblast/Wind Dancer with physical plan.
d['gemLinks'] = [x for x in d['gemLinks'] if x.get('skill') != 'Infernal Cry']
for x in d['gemLinks']:
    if x.get('skill') == 'Engage':
        x['supports'] = ['Rapid Attacks II','Ancestral Call II','Ancestral Advantage','Charge Profusion II','Rage III']
        x['notes'] = 'BUTTON 1 Greentusk Weapon Set II only. Gem level 16 STOP. Rage III is the Rage source with Short Temper; Engage must land melee hits.'
    if x.get('skill') == 'Sandblast':
        x['supports'] = ['Zerphi\'s Infamy','Eroding Sands','Uruk\'s Smelting','Prolonged Duration II','Magnified Area II']
        x['notes'] = 'Physical Armour Break disk. Zerphi Infamy lowers Glory cost; Uruk Smelting buy first. Disk follows body and Eviscerate teleport.'
    if x.get('skill') == 'Wind Dancer':
        x['notes'] = 'AURA 30 Spirit. Gem level 10 at Dexterity 71, requires 65 Dexterity, same 30 Spirit. Do not use high gem level until Dexterity requirement passes. Surprise Attack, not Blinding Potency alone.'
    if x.get('skill') == 'Attrition':
        x['notes'] = 'BOSS 30 Spirit. Swap with Herald of Ash: Herald of Ash map packs, Attrition single boss. Keep Herald of Blood always.'
    if x.get('skill') == 'Blood of the Arena':
        x['supports'] = ['Physical Mastery']
        x['notes'] = 'Granted ascendancy. Physical Mastery only as best one support. Blood Loss leech pays Blood Price Life costs.'

rotation = [
 'Map pack: Engage once, Eviscerate once, repeat. Herald of Ash explosion chain if Overkill passes; watch GPU temperature.',
 'Rare: Engage, Eviscerate; Sandblast when Glory full and pack dense. War Banner only when Glory choice planned.',
 'Boss: Attrition instead of Herald of Ash. Engage, Eviscerate, repeat; Sandblast Armour Break before damage window, dodge telegraph.',
 'Spirit: Herald of Blood + Wind Dancer level 10 + Herald of Ash map or Attrition boss, each 30 Spirit. War Banner shares Glory with Sandblast.',
 'Pure physical only: no Aspect of the Sisters, no Infernal Cry/Rakiata elemental setup as core.',
]
d['rotation'] = rotation
if isinstance(d.get('skillBar'), dict):
    d['skillBar']['slots'] = [x for x in d['skillBar'].get('slots', []) if x.get('skill') != 'Infernal Cry']
    for x in d['skillBar']['slots']:
        if x.get('skill') == 'Sandblast': x['use'] = 'Armour Break disk, Glory full'
    d['skillBar']['rotation'] = rotation
    d['skillBar']['note'] = 'SUGGESTED keybinds, not official, rebind freely. Pure physical buttons: Engage, Eviscerate, Sandblast, Rending Dash. Herald of Blood and Wind Dancer level 10 passive; Herald of Ash map, Attrition boss.'

d['gemPickOrder'] = [x for x in d.get('gemPickOrder', []) if x.get('pick') != 'Infernal Cry' and x.get('forSkill') != 'Infernal Cry']
for i, x in enumerate(d['gemPickOrder'], 1): x['order'] = i
d['gemLevelGuide'] = [x for x in d.get('gemLevelGuide', []) if x.get('skill') != 'Infernal Cry']
for x in d['gemLevelGuide']:
    if x.get('skill') == 'Wind Dancer':
        x.update({'action':'Cut gem level 10 at Dexterity 71','target':'Level 10 now','requirement':'Level 10 requires 65 Dexterity, 30 Spirit','why':'Evasion stages; high gem level unusable at Dexterity 71'})
    if x.get('skill') == 'Sandblast':
        x.update({'priority':'Physical Armour Break','why':'Zerphi Infamy + Eroding Sands + Uruk Smelting Armour Break'})
d['gemLevelNote'] = ('Pure physical gem detail: Eviscerate quality 20% first, max 20 at character 90; Engage STOP 16 with Rage III; Sandblast Zerphi Infamy/Eroding Sands/Uruk Smelting; '
                     'Wind Dancer level 10 at Dexterity 71; Herald of Ash map, Attrition boss; Blood of the Arena Physical Mastery only. '
                     'No Infernal Cry/Rakiata elemental setup as core.')

# Gameplay steps text.
def clean(x):
    if isinstance(x, dict): return {k: clean(v) for k, v in x.items()}
    if isinstance(x, list): return [clean(v) for v in x]
    if isinstance(x, str):
        return (x.replace('Sandblast/Infernal Cry if rare survives', 'Sandblast if rare survives and Glory full')
                 .replace('Sandblast / Infernal Cry between cycles', 'Sandblast Armour Break between cycles')
                 .replace('Sandblast/Infernal Cry between cycles', 'Sandblast Armour Break between cycles'))
    return x
if 'gameplaySteps' in d: d['gameplaySteps'] = clean(d['gameplaySteps'])

k['meta']['researchedAt'] = '2026-12-30'
P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
after = {x['id']: h(x) for x in k['builds'] if x['id'] != 'eviscerate-master-at-arms'}
print('other builds unchanged:', before == after, len(after))
s = json.dumps(b, ensure_ascii=False)
print('Infernal Cry mentions:', s.count('Infernal Cry'))
print('Aspect mentions:', s.count('Aspect of the Sisters'))
sys.path.insert(0, str(ROOT)); import research_engine as engine; engine.export_data_js()
html = (ROOT/'index.html').read_text(encoding='utf-8')
nums = [int(n) for n in re.findall(r'src="assets/data-(\d+)\.js"', html)]
print('chunks derived from index.html:', len(nums), nums[0], '-', nums[-1])
