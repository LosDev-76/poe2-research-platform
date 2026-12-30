"""Replace Sisters elemental path with pure-physical Rage/Life tree.

Checked 2026-12-30: poe2db Aspect of the Sisters + Lunaris' Despair;
Mobalytics Definitiv Eviscerate (Sisters/Infernal Cry elemental variant);
poe.ninja Master at Arms ladder trees (Rage, Armour, Life, Blood Price).
Node IDs come only from local GGG 1.0.0 planner export. No GitHub push.
"""
import hashlib, json, pathlib, re, sys
from collections import deque
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
def h(x): return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
before = {b['id']: h(b) for b in k['builds'] if b['id'] != 'eviscerate-master-at-arms'}
b = next(x for x in k['builds'] if x['id'] == 'eviscerate-master-at-arms')
d = b['detail']; old = d['treeAllocation']; old_ids = list(old['nodeIds'])

REMOVALS = [23162,29530,48549,53835,24344,  # Flammability + Sisters trio + Aspect
            61976,2200,35689,34543,        # Frenzied Bear leaf
            60620,25482,                   # Beef leaf
            27240,                         # Reduced Movement Penalty leaf
            4442,59886,55931,62313]        # armour-applies fire/lightning leaves
ADDITIONS = [47363,9085,13708,11753,       # Colossal, Crimson, Curved, jewel beside Cruel
             17118,27078,30323,9005,10201, # Short Temper Rage source
             21716,9583,47316,             # Goring Life/leech
             11916,50609,                  # Hard to Kill flask/regen
             29558,20827]                  # Full Counter Engage utility
assert len(REMOVALS) == len(ADDITIONS) == 16
if set(ADDITIONS) <= set(old_ids):  # idempotent rerun
    old_ids = [i for i in old_ids if i not in ADDITIONS] + REMOVALS
base = [i for i in old_ids if i not in REMOVALS]
assert len(base) == 107 and not set(ADDITIONS) & set(base)
# Priority order: old core (80 after Sisters removal), physical additions,
# then level-86 essentials. Goring follows its 28175 connector.
core_source = old['coreNodeIds']
if set(ADDITIONS) & set(core_source):
    core_source = [i for i in core_source if i not in ADDITIONS][:80]
core_old = [i for i in core_source if i not in REMOVALS]
assert len(core_old) == 80
level86 = core_old + [47363,9085,13708,11753,17118,27078,30323,9005,10201,
                      11916,50609,29558,20827,
                      6872,33939,62034,          # Prism Guard
                      3446,32349,                 # Giant's Blood
                      28175,21716,9583,47316,     # Goring
                      26532,41657,45992,17029,    # Blade Catcher
                      46023,26324,27950]          # Polished Iron
assert len(level86) == 109, len(level86)
level90 = level86 + [64471,8493,45824,9762]       # Heavy Blade path start
assert len(level90) == 113
rest = [i for i in base if i not in level90]
assert rest == [10783,38564,27290,54099,2847,364,49285,34202,32976,2491], rest
full = level90 + rest
assert len(full) == 123 and len(set(full)) == 123
assert set(full) == (set(old_ids) - set(REMOVALS)) | set(ADDITIONS)
leveling = [i for i in old['stages']['leveling'] if i not in REMOVALS]

# Validate every stage is connected to Duelist start in local planner graph.
parts = []
for f in sorted((ROOT/'assets').glob('tree-*.js'), key=lambda x: int(re.search(r'tree-(\d+)', x.name).group(1)) if re.search(r'tree-\d+\.js$', x.name) else 999):
    if not re.search(r'tree-\d+\.js$', f.name): continue
    parts.append(json.loads(re.search(r'push\(("(?:\\.|[^"\\])*")\)', f.read_text(), re.S).group(1)))
tree = json.loads(''.join(parts)); nodes = tree['nodes']; by = {n[0]: i for i,n in enumerate(nodes)}
adj = [[] for _ in nodes]
for a, bb in tree['edges']: adj[a].append(bb); adj[bb].append(a)
root = by[50986]
def connected(ids):
    alloc = {by[i] for i in ids}; seen = {root}; q = deque([root])
    while q:
        c = q.popleft()
        for nb in adj[c]:
            if nb in alloc and nb not in seen: seen.add(nb); q.append(nb)
    return alloc <= seen, [nodes[i][0] for i in alloc-seen]
for name, ids in [('leveling',leveling),('level86',level86),('level90',level90),('full',full)]:
    ok, missing = connected(ids); assert ok, (name, missing)
    assert all(nodes[by[i]][6] < 0 and nodes[by[i]][3] != 6 for i in ids)

def target(name, nid, role, why, note=None):
    x = {'name': name, 'id': nid, 'role': role, 'why': why}
    if note: x['note'] = note
    return x
targets = [
 target('Guts and Glory',44605,'core','Attack Damage, damage after kill, +5 Strength and Dexterity'),
 target('Armed to the Teeth',41210,'core','Melee Damage and Area of Effect with two-handed weapon'),
 target('Colossal Weapon',47363,'core','12% increased Attack Area of Effect and +10 Strength; physical clear replacement for Sisters travel'),
 target('Curved Weapon',13708,'core','15% Accuracy and +10 Dexterity; helps Dexterity 71 and Wind Dancer level 10'),
 target('Full Counter',20827,'core','Parried Debuff duration and Parry area; Engage reliability on Greentusk set'),
 target('Hard to Kill',50609,'core','40% increased Flask Life Recovery rate and 0.75% Life regeneration per second'),
 target('Unwavering Stance',14540,'core','Cannot be Light Stunned; Engage/Eviscerate not interrupted, leech keeps flowing','Sprint Movement Speed bonus halved; Heavy Stun and boss knockback still possible, keep Stone Charm and Life.'),
 target('Overwhelm',25513,'core','25% increased Damage with Two Handed Weapons and Stun Buildup'),
 target('Singular Purpose',52392,'core','40% increased Damage with Two Handed Weapons; downside 5% reduced Attack Speed'),
 target('Combat Prowess',24753,'core','12% Skill Speed after consuming a Frenzy Charge'),
 target('Blood Rush',39083,'core','Skill Speed and Life-cost synergy with Blood Price'),
 target('For Battle',44424,'core','Onslaught on killing blow with Boosted Skills'),
 target('Cruel Methods',42981,'core','15% Physical Damage and 40% increased Armour Break'),
 target('[Jewel] Socket',11753,'core','First jewel socket beside Cruel Methods: Ruby Jewel Global Physical Damage 8% minimum, Melee Damage 8% minimum, Life Regeneration 6% minimum, Rage line if cheap'),
 target('Tempered Defences',18157,'core','25% Armour and Armour also applies to Elemental Damage'),
 target('Heavy Weaponry',41512,'core','15% Melee Damage, Stun Buildup and +15 Strength'),
 target('Short Temper',10201,'core','Gain 5 Rage on Melee Hit after spending a Frenzy Charge; tree Rage source with Rage III on Engage'),
 target('Crimson Assault',9085,'core','Aggravated Bleeding and 50% more Bleeding Magnitude; pure physical/Blood Loss direction, test boss sustain'),
 target('Prism Guard',62034,'core','30% of Armour also applies to Elemental Damage; protects exact-cap Cold Resistance setup'),
 target("Giant's Blood",32349,'core','Two two-handed swords; keep only while Vaal Artefacts + Manifold Master attribute requirements pass','Triples martial-weapon attribute requirements and halves inherent Life from Strength.'),
 target('Heavy Blade',27290,'extra','Sword Area of Effect per recent kill, up to 30%; map clear','Extra: after level 90, first refund candidate if points short.'),
 target('[Jewel] Socket',2491,'extra','Second jewel socket after level 90 in this allocation; Ruby Jewel physical/melee/Life Regeneration/Rage, minimum three useful modifiers','Extra: after level 90, first refund candidate if points short.'),
 target('Goring',47316,'core','3% maximum Life and 20% increased Life Leeched; Blood Price sustain'),
 target('Blade Catcher',17029,'core','Defend with 200% Armour against Critical Hits and +15 Strength'),
 target('Polished Iron',27950,'core','25% Armour and Stun Threshold from equipped Armour'),
 target('Gem Enthusiast',32976,'extra','5% maximum Life at 10 Red supports and 5% Movement Speed at 10 Green; only count colours after allocation confirmed','Extra: do not recolour best supports before checking allocated node and support colours.'),
]
asc_targets = [
 {'name':'Formative Years','id':30726,'why':'Pit Fighter / Blood of the Arena: Blood Loss and Life leech pay Blood Price costs'},
 {'name':'Manifold Master','id':50042,'why':'Third weapon set, free Weapon Mastery per set, 20% reduced martial-weapon requirements, 6 points become Weapon Set points'},
 {'name':'Traditions of Combat','id':34566,'why':'Vaal Artefacts NOW for Dexterity 71 and Giant Blood requirements; Karui Artefacts later only when attributes pass without Vaal and Life/resistances stay capped'},
 {'name':'Defensive Styles','id':57008,'why':'Abundance: Life Leech overflows maximum Life'},
]
d['treeAllocation'] = {
 'class':'Duelist','ascendancy':'Duelist1','ascendancyName':'Master at Arms',
 'nodeIds':full,'coreNodeIds':level86,'corePoints':109,
 'ascendancyNodeIds':[45394,30726,34463,50042,27144,34566,1276,57008],'targets':targets,'ascendancyTargets':asc_targets,
 'basis':'derived-from-priorities','confidence':'medium-high',
 'source':'poe2db Aspect of the Sisters/Lunaris Despair; Mobalytics Definitiv Eviscerate elemental Sisters variant; poe.ninja Master at Arms Rage/Armour/Life trees; local GGG 1.0.0 planner graph for every node ID/path.',
 'points':123,'ascendancyPoints':8,
 'stages':{'leveling':leveling,'core':level86,'level86':level86,'earlyMaps':level90,'level90':level90,'endgame':full},
 'stagePoints':{'leveling':len(leveling),'core':109,'level86':109,'earlyMaps':113,'level90':113,'endgame':123},
 'weaponSetPoints':{
   'note':'Planner stores one global allocation. Convert only after in-game test: quest Weapon Set points are included in 109/113/123 total, Manifold Master converts 6 more. Keep Rage, Life, Armour, Unwavering, Giant Blood and jewel sockets global.',
   'setI_Eviscerate':[25513,52392,47363,24753,44424,27290],
   'setII_Engage_Greentusk':[20827,13708,39083,44605,41210],
   'setIII_Sandblast_utility':[42981,18157,62034,50609,47316,9085]},
 'refundPath':{
   'removeNodeIds':REMOVALS,
   'removeNames':['Flammability Magnitude',"Solaris' Wrath",'Aspect of the Sisters',"Lunaris' Despair","Viridi's Will",'Frenzied Bear cluster','Beef cluster','Reduced Movement Penalty','Armour-applies Fire/Lightning leaves'],
   'addNodeIds':ADDITIONS,
   'order':'Refund Sisters leaves first (Viridi/Lunaris/Aspect/Solaris/Flammability), then Frenzied Bear, Beef, Reduced Movement and armour-applies leaves. Allocate Colossal/Curved/Full Counter/Hard to Kill, jewel beside Cruel Methods, Short Temper path, Crimson Assault, then Goring path.'},
 'gaps':['Planner tree data is GGG 1.0.0 while game/page patch is 1.0.1; verify node names/tooltips in game before refunding.',
         'Exact current in-game allocation, ascendancy points, weapon-set split and support colours need screenshot confirmation.',
         'Crimson Assault and Short Temper are physical-direction picks from local tree data; test Rage uptime, Bleeding/Blood Loss sustain and boss time before expensive gear changes.'],
 'attributeNote':'Dexterity 71: keep Vaal Artefacts, Wind Dancer gem level 10, Curved Weapon +10 Dexterity, attribute travel nodes to Dexterity only until weapon/gem requirements pass, then Strength. Cold Resistance exact cap: do not refund Prism Guard/Tempered Defences or swap boots/rings without Cold Resistance replacement.',
 'note':'NEW pure-physical tree 2026-12-30: level 86 = 109 points, level 90 = 113, full = 123. Aspect of the Sisters trio removed. Blood Price + Morior Invictus + Entropy Grip + Blood Torc kept; no Kaom. Rage source Short Temper + Rage III Engage. Herald of Blood, Wind Dancer level 10, Herald of Ash map / Attrition boss, Sandblast Zerphi. Rarity gear plan unchanged.'
}
d['passivePriorities'] = [
 'Level 86, 109 points: Guts and Glory, Armed to the Teeth, Colossal Weapon, Curved Weapon, Full Counter, Hard to Kill, Unwavering Stance, Overwhelm, Singular Purpose, Combat Prowess, Blood Rush, For Battle, Cruel Methods + jewel socket 11753, Tempered Defences, Heavy Weaponry, Short Temper, Crimson Assault, Prism Guard, Giant Blood, Goring, Blade Catcher, Polished Iron.',
 'Refund Aspect of the Sisters, Solaris Wrath, Lunaris Despair, Viridi Will and Flammability travel. Pure physical: no Infernal Cry/Rakiata elemental setup as core.',
 'Level 90, 113 points: add Heavy Blade path start. After 90: Heavy Blade, second jewel socket 2491, attribute travel, Gem Enthusiast only if support colours already qualify.',
 'Weapon sets: Set I Eviscerate damage/area, Set II Engage Greentusk Parry/accuracy/speed, Set III Sandblast Armour Break/defence. Keep Rage, Life, Armour, Unwavering, Giant Blood and jewels global.',
 'Dexterity 71 and Cold Resistance exact cap are gates: Vaal Artefacts, Wind Dancer level 10, Curved Weapon, Cold Resistance on rarity boots/rings before swaps.'
]
b['passive'] = 'Pure physical: Unwavering Stance, Giant Blood, Short Temper Rage, Crimson Assault, Cruel Methods jewel, Prism Guard, Goring Life/leech. No Aspect of the Sisters elemental path.'
k['meta']['researchedAt'] = '2026-12-30'
P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
after = {x['id']: h(x) for x in k['builds'] if x['id'] != 'eviscerate-master-at-arms'}
print('other builds unchanged:', before == after, len(after))
print('stages:', {x: len(y) for x,y in d['treeAllocation']['stages'].items()})
print('removed:', REMOVALS); print('added:', ADDITIONS)
sys.path.insert(0, str(ROOT)); import research_engine as engine; engine.export_data_js()
html = (ROOT/'index.html').read_text(encoding='utf-8')
nums = [int(n) for n in re.findall(r'src="assets/data-(\d+)\.js"', html)]
print('chunks derived from index.html:', len(nums), nums[0], '-', nums[-1])
