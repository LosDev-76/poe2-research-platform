import json, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'knowledge.json'
k = json.loads(P.read_text(encoding='utf-8'))
b = next(x for x in k['builds'] if x['id'] == 'benevolence-chaos-executioner')
d = b['detail']
d['gemLevelGuide'] = [
 {'skill':'Eviscerate','priority':'1 — level first, highest','action':'Level base gem to max 20, quality 20% first big upgrade. +levels: Greatsword +4/+5, amulet +2/+3, Entropy Grip +2, corruption base 21. Effective target 29-31 (20+4+2+2=28 min, 21+5+3+2=31 best)','target':'Base 20 (21 corrupted), effective 29-31','requirement':'Base gem 20: character 90, Strength 86, Dexterity 86. Weapons 171/93 binding','quality':'20% = 4 strikes per Frenzy Charge (12 strikes at 3 charges vs 9)','why':'Damage scales hard with gem level, especially after 20. Level order: Eviscerate first, Engage to 16, aura last'},
 {'skill':'Engage','priority':'2 — STOP at 16','action':'Level to 16 then STOP forever. Higher level only raises cost, no extra charges','target':'16 STOP','requirement':'Gem 16: character 66, Strength 64, Dexterity 64','quality':'Low priority','why':'Level 16 + Greentusk = 3 Frenzy Charges one hit'},
 {'skill':'Heightened Charges (support)','priority':'Support tier 2','action':'Cut from Uncut Support Gem level 2 (area level 16+)','target':'Tier 2 max version','requirement':'Support capacity Dexterity, check menu','quality':'n/a','why':'25% chance charge benefits doubled'},
 {'skill':'Close Combat II (support)','priority':'Support tier 5','action':'Cut from Uncut Support Gem level 5 (area level 55+). Close Combat I tier 3 until then','target':'Tier 5 max version','requirement':'Support capacity check menu','quality':'n/a','why':'30% more Attack Damage within 1 metre'},
 {'skill':'Momentum (support)','priority':'Support tier 2, TEST','action':'Cut Uncut Support Gem level 2. A/B test vs Rapid Attacks II, teleport may not count as movement','target':'Tier 2 max version','requirement':'Support capacity check menu','quality':'n/a','why':'40% more damage after moving 2 metres if it works on teleport strikes'},
 {'skill':'Chaos Attunement (support)','priority':'Support tier 3','action':'Cut Uncut Support Gem level 3 (area level 33+)','target':'Tier 3 max version','requirement':'Support capacity Intelligence +5','quality':'n/a','why':'Gain 20% damage as extra Chaos'},
 {'skill':'Brutality II (support)','priority':'Support tier 2','action':'Cut Uncut Support Gem level 2. NEVER pure Brutality (deal no Chaos kills build)','target':'Tier 2 max version','requirement':'Support capacity Strength +5','quality':'n/a','why':'Gain 30% damage as extra Physical, converts to Chaos; 50% less Elemental irrelevant'},
 {'skill':'Withering Touch (support, boss sixth)','priority':'Support tier 1','action':'Cut Uncut Support Gem level 1, one tier only','target':'Tier 1 only version','requirement':'Support capacity Intelligence +5','quality':'n/a','why':'Withered boosts ignite Damage over Time taken, boss swap'},
 {'skill':'Magnified Area II (support, map sixth)','priority':'Support tier 3','action':'Cut Uncut Support Gem level 3 (area level 33+). Magnified Area I tier 1 until then','target':'Tier 3 max version','requirement':'Support capacity check menu','quality':'n/a','why':'Map clear area swap vs Withering Touch boss'},
 {'skill':'Wind Dancer (aura)','priority':'Aura, level late','action':'Max gem 20, Spirit 30 every level. Practical: level only as Dexterity allows, keep lower if Dexterity short (gem 18 needs 137 Dexterity, gem 20 needs 157)','target':'20 max, practical by Dexterity','requirement':'Gem 20: character 90, Dexterity 157, Spirit 30','quality':'Later','why':'Evasion stages + knockback survival. Stage interval 1.12s at 20'},
 {'skill':'War Banner (aura)','priority':'Aura, level late','action':'Max gem 20, Spirit 30 every level. Attributes easy for this build (171/93), level with character level','target':'20 max','requirement':'Gem 20: character 90, Strength 86, Dexterity 86, Spirit 30, 100 Glory to place','quality':'Later','why':'25% more Attack Damage + 25% increased Attack Speed, duration 9.8s at 20, rares/boss only'},
 {'skill':'Withering Presence (aura)','priority':'Aura, keep LOW if Intelligence short','action':'Max gem 20, Spirit 30 every level. Practical: keep low level, effect almost same (Wither every 1.56s at gem 13 vs 1.42s at 20). Do not buy Intelligence gear for this','target':'20 max, practical low (gem 7-13)','requirement':'Gem 13: character 52, Intelligence 92. Gem 20: character 90, Intelligence 157, Spirit 30','quality':'Later, duration +1s','why':'Wither nearby, ignite Damage over Time up to +50%. Total aura 90/100 Spirit'},
 {'skill':'Tear Through Reality (granted)','priority':'Granted by Benevolence','action':'No gem to level. Buy Benevolence copy with granted level 16+ preferred. Sources conflict: fixed 13 vs roll 1-20, screenshot copy settles','target':'Granted 16+ preferred','requirement':'Benevolence equipped Set 1 main hand','quality':'n/a','why':'Optional dash before Engage, cooldown 4 seconds'},
 {'skill':'Whispers of the Damned (boss optional)','priority':'Last, boss only','action':'Max gem 20, level late only if Intelligence allows. Practical gem 15-17 (Intelligence 62-70). Must save one boss cycle to keep button','target':'20 max, practical 15-17','requirement':'Gem 20: character 90, Dexterity 86, Intelligence 86, cooldown 6 seconds, empowered attacks gain 49% extra Chaos at 20','quality':'Later','why':'Best damage per press boss extra button'},
 {'skill':'Blood of the Arena','priority':'Granted ascendancy','action':'No gem, no button','target':'Granted','requirement':'Pit Fighter ascendancy','quality':'n/a','why':'Engage Blood Loss seed, Eviscerate kill leech'},
]
d['gemLevelGuide']=[r for r in d['gemLevelGuide'] if '(support' not in r['skill']]
# support tiers embedded in Eviscerate row
d['gemLevelGuide'][0]['why'] += ' Supports: Heightened Charges tier2, Close Combat II tier5 (I tier3 until area55), Momentum tier2 TEST, Chaos Attunement tier3, Brutality II tier2 never pure, Withering Touch tier1 boss / Magnified Area II tier3 map.'
d['gemLevelNote'] = ('GEM MAX LEVEL DETAIL (verified 2026-12-29): Skill gems base max 20 from uncut gems, above 20 only +level modifiers/corruption. '
 'Level order: 1 Eviscerate to 20 + quality 20% first, 2 Engage to 16 STOP, 3 supports by tier, 4 aura late by attributes. '
 'Eviscerate effective 29-31 with Greatsword/amulet/Entropy Grip/corruption. Engage above 16 wasted cost. '
 'Aura Spirit 30 each every level, total 90/100: Wind Dancer Dexterity 157 at 20 keep lower, War Banner 86/86 at 20 easy, '
 'Withering Presence Intelligence 157 at 20 keep LOW. Tear granted roll 16+ preferred, conflict 13 vs 1-20 screenshot copy. '
 'Whispers max 20 Dexterity/Intelligence 86, practical 15-17.')
for gl in d['gemLinks']:
    if gl['skill']=='Eviscerate': gl['notes'] += ' Gem max base 20 (char 90, Str/Dex 86), quality 20% 4 strikes/charge, effective 29-31 with +levels.'
    if gl['skill']=='Engage': gl['notes'] += ' STOP 16, higher cost only.'
    if gl['skill']=='Withering Presence': gl['notes'] += ' Max 20 Int 157, keep LOW level practical.'
k['meta']['researchedAt']='2026-12-29'
P.write_text(json.dumps(k,indent=1,ensure_ascii=False)+'\n',encoding='utf-8')
print('gemLevelGuide rows',len(d['gemLevelGuide']))
