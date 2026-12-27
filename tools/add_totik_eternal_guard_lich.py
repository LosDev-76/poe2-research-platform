#!/usr/bin/env python3
"""Add Totik Eternal Guard Lich build #30 (idempotent; no push).

Researched 2026-12-27, patch 1.0.1. Primary: Totik Mobalytics guide
(updated Dec 23 2026), Totik PoB budget/uber notes (gear/prices Dec 22),
poe.ninja Totikthewinion lvl98 snapshot (fetched ~Dec 27; differs from PoB:
Despair added, Faridun/Storm Mage absent in latest fetch — labelled),
poe2db Bind Spectre (lvl7 gem = char22/41 Int). Own summary, source links,
no copied prose/art/code. Tree DERIVED auto-pathed Witch 123/123 on GGG
1.0.0 export from minion/ES/curse/CI priorities (author exact node list not
extracted; PoB says budget 113 pts lvl90, uber 122 pts lvl98).
Icons: existing verified PoE2 Wiki hotlinks; missing 1.0 names use labelled
representative-base art from same verified set. Then export + tests.
"""
import json
from collections import deque
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
P=ROOT/'data/knowledge.json'
k=json.loads(P.read_text(encoding='utf-8'))
GI=k['gemIcons']
# representative icons for names with no verified wiki file in current set
REP={
 'Skeletal Arsonist':'Skeletal Warrior','Demon Magus':'Bind Spectre',
 'Summon Infernal Hound':'Raging Spirits','Detonate Dead':'Unearth',
 'Skeletal Frost Mage':'Skeletal Warrior','Gelid Zealot':'Bind Spectre',
 'Eternal Guard':'Bind Spectre','Faridun Impaler':'Bind Spectre',
 'Skeletal Storm Mage':'Skeletal Warrior','Open Wound II':'Heft',
 'Relentless Stun':'Heft','Brink II':'Heft','Compound Fracture':'Heft',
 'Shock':'Controlled Destruction','Overamplification':'Magnified Area II',
 'Sacrificial Lamb I':'Pain Offering','Rattling Sceptre':'Solar Amulet',
 'Sacred Focus':'Solar Amulet','Ancestral Tiara':'Solar Amulet',
 'Conjurer Mantle':'Enfolding Dawn','Sirenscale Gloves':'Bones of Ullr',
 'Sapphire Ring':'Prismatic Ring','Utility Belt':'Prismatic Ring',
 'Heavy Belt':'Prismatic Ring','Bonemeld':'Solar Amulet',
 'Nascent Hope':'Sapphire',"Lavianga's Spirits":'Sapphire',
 'Skycrown Tiara':'Solar Amulet','Tasalian Focus':'Solar Amulet',
}
for name,rep in REP.items():
    if name not in GI and rep in GI:
        GI[name]={'iconUrl':GI[rep]['iconUrl'],
                  'iconSource':GI[rep]['iconSource']+f' (representative art; {name} icon not in verified set yet)'}
DIRECT={
 'Rattling Sceptre':'https://www.poe2wiki.net/images/5/59/Lapis_Amulet_inventory_icon.png',
 'Sacred Focus':'https://www.poe2wiki.net/images/3/3d/Sapphire_inventory_icon.png',
 'Ancestral Tiara':'https://www.poe2wiki.net/images/9/91/Hooded_Mask_inventory_icon.png',
 'Sirenscale Gloves':'https://www.poe2wiki.net/images/4/44/Embroidered_Gloves_inventory_icon.png',
 'Utility Belt':'https://www.poe2wiki.net/images/0/09/Stalking_Belt_inventory_icon.png',
 'Sapphire Ring':'https://www.poe2wiki.net/images/9/99/Topaz_Ring_inventory_icon.png',
 "Lavianga's Spirits":'https://www.poe2wiki.net/images/c/c4/Ultimate_Life_Flask_inventory_icon.png',
 'Nascent Hope':'https://www.poe2wiki.net/images/3/3c/Sapphire_Charm_inventory_icon.png',
}
for _n,_u in DIRECT.items():
    GI[_n]={'iconUrl':_u,'iconSource':f'PoE2 Wiki inventory icon (representative art; {_n} icon not in verified set yet)'}
def icon(name):
    e=GI[name]; return {'iconUrl':e['iconUrl'],'iconSource':e['iconSource']}
def gl(skill,supports,notes,icon_name=None):
    return {'skill':skill,'supports':supports,'notes':notes,**icon(icon_name or skill.split(' (')[0].split(' — ')[0])}
def gear(slot,priorities,budget,endgame,icon_name):
    return {'slot':slot,'priorities':priorities,'budgetOption':budget,'endgameOption':endgame,**icon(icon_name)}

# ---------- derived tree ----------
def load_tree():
    payload=''
    for i in range(1,40):
        f=ROOT/'assets'/f'tree-{i}.js'
        if not f.exists(): break
        payload+=json.loads(f.read_text(encoding='utf-8').split('.push(',1)[1].rstrip(');\n'))
    return json.loads(payload)
def build_tree():
    tree=load_tree(); N=tree['nodes']
    adj=[[] for _ in N]
    for a,b in tree['edges']: adj[a].append(b); adj[b].append(a)
    by_id={n[0]:i for i,n in enumerate(N)}
    ci={c['name']:c['index'] for c in tree['classes']}['Witch']
    root=next(i for i,n in enumerate(N) if n[3]==4 and ci in n[7])
    def allowed(j): return N[j][6]<0 and N[j][3] not in (4,5,6)
    def path(alloc,target):
        prev={root:-1}; q=deque([root]+list(alloc))
        for s in alloc: prev.setdefault(s,-1)
        while q:
            cur=q.popleft()
            if cur==target:
                out=[]
                while cur!=-1 and cur not in alloc and cur!=root:
                    out.append(cur); cur=prev[cur]
                return out[::-1]
            for nb in adj[cur]:
                if nb not in prev and allowed(nb): prev[nb]=cur; q.append(nb)
        return None
    # (id,name,why) minion core + ES/curse/CI from sibling allocations + Totik named nodes
    core=[
     (3823,'Power of the Dead','Minion damage + attack/cast speed (Totik level 1-10 rush)'),
     (51184,'Raw Destruction','Spell + minion damage, +10 Intelligence (Witch variant name)'),
     (34553,'Emboldening Lead','Minion damage core'),
     (41905,'Gravedigger','Minion core'),
     (59541,'Necrotised Flesh','Minion core'),
     (55180,'Relentless Fallen','Minion core'),
     (49088,'Armed Force','Minion core'),
     (38972,'Restless Dead','Minion revive/core'),
     (61026,'Crystalline Flesh','Minion elemental resistances'),
     (14945,'Growing Swarm','Minion area (Melee Splash clear support)'),
     (54814,'Profane Commander','Minion core'),
     (33240,'Lord of Horrors','Reduced Spirit reservation for minions'),
     (2254,'Pure Energy','Energy Shield + Intelligence'),
     (9642,'Dampening Shield','Energy Shield + stun/ailment threshold'),
     (3215,'Melding','Energy Shield core'),
     (27491,'Heavy Buffer','Energy Shield core'),
     (1823,'Illuminated Crown','70% increased Energy Shield from helmet (Totik named)'),
     (11838,'Dreamcatcher','75% increased Energy Shield from Focus (Totik named)'),
     (50485,'Zone of Control','Curse area/magnitude, cursed enemies Hindered (Totik named)'),
     (56349,'Chaos Inoculation','Life 1, immune Chaos + Bleeding (final Lich form only)'),
     (116,'Insightfulness','Energy Shield / mana core'),
     (34531,'Hallowed','Energy Shield core'),
    ]
    extra=[
     (47759,'Whispers of Doom','Optional second curse (poe.ninja latest adds Despair; budget PoB uses Temporal Chains only)'),
     (50864,'Jewel Socket (curse cluster)','Tree jewel socket'),
     (47055,'Jewel Socket (chaos cluster)','Tree jewel socket'),
     (36507,'Vile Mending','Minion sustain extra'),
     (47420,'Expendable Army','Minion extra'),
     (17229,'Silent Guardian','Minion defence extra'),
     (48565,'Bringer of Order','Minion extra'),
     (62230,'Patient Barrier','Energy Shield recharge extra'),
     (32951,'Preservation','Energy Shield extra'),
     (36623,'Convalescence','Energy Shield recharge extra (node, not the skill)'),
    ]
    alloc=[]; taken=[]
    for nid,name,why in core:
        p=path(set(alloc),by_id[nid])
        if p is None: continue
        for x in p:
            if x not in alloc: alloc.append(x)
        taken.append({'name':name,'id':nid,'why':why,'role':'core','note':''})
    core_ids=[N[i][0] for i in alloc]
    for nid,name,why in extra:
        if len(alloc)>=123: break
        p=path(set(alloc),by_id[nid])
        if p is None or len(alloc)+len(p)>123: continue
        for x in p:
            if x not in alloc: alloc.append(x)
        taken.append({'name':name,'id':nid,'why':why,'role':'extra','note':'After core; drop first if refunding to author 113-point budget tree.'})
    # scored fill: minion / ES / curse / mana / spirit nodes adjacent frontier
    aset=set(alloc)
    def score(i):
        t=(N[i][4]+' '+N[i][5]).lower(); s=0
        for w,pts in [('minion',5),('energy shield',4),('curse',3),('mana regeneration',3),('spirit',3),('intelligence',1),('resistance',1)]:
            if w in t: s+=pts
        if N[i][3]==1: s+=2
        return s
    while len(alloc)<123:
        frontier=[]
        for x in [root]+alloc:
            for nb in adj[x]:
                if nb not in aset and allowed(nb): frontier.append(nb)
        if not frontier: break
        best=max(set(frontier),key=score)
        alloc.append(best); aset.add(best)
    ids=[N[i][0] for i in alloc]
    # Lich ascendancy auto-path: Necromantic Conduit, Rupture, Crystalline, Blackened Heart
    ai=tree['ascIds'].index('Witch3')
    aroot=next(i for i,n in enumerate(N) if n[3]==5 and n[6]==ai)
    def apath(alloc,target):
        prev={aroot:-1}; q=deque([aroot]+list(alloc))
        for s in alloc: prev.setdefault(s,-1)
        while q:
            cur=q.popleft()
            if cur==target:
                out=[]
                while cur!=-1 and cur not in alloc and cur!=aroot:
                    out.append(cur); cur=prev[cur]
                return out[::-1]
            for nb in adj[cur]:
                if nb not in prev and N[nb][6]==ai and N[nb][3]!=6:
                    prev[nb]=cur; q.append(nb)
        return None
    a_alloc=[]; a_taken=[]
    for nid,name,why in [
        (26085,'Necromantic Conduit','1st Lich pick: Unholy Might 30% damage as extra Chaos; lose 5% maximum Mana per second'),
        (23352,'Rupture the Soul','2nd: cursed enemies 33% chance explode for 25% maximum Life as Chaos'),
        (17788,'Crystalline Phylactery','3rd: socketed basic jewel effect doubled; Sapphire Energy Shield + Energy Shield from Focus'),
        (2877,'Blackened Heart','4th: Unholy Might magnitude +4% per 100 maximum Mana')]:
        p=apath(set(a_alloc),by_id[nid])
        for x in p or []:
            if x not in a_alloc: a_alloc.append(x)
        a_taken.append({'name':name,'id':nid,'why':why})
    return {'class':'Witch','ascendancy':'Witch3','ascendancyName':'Lich (final; Infernalist while leveling)',
      'nodeIds':ids,'coreNodeIds':core_ids,'corePoints':len(core_ids),
      'ascendancyNodeIds':[N[i][0] for i in a_alloc],'targets':taken,'ascendancyTargets':a_taken,
      'basis':'derived-from-priorities','confidence':'medium',
      'source':'DERIVED tree: minion/Energy Shield/curse/Chaos Inoculation priorities auto-pathed from Witch start on GGG tree export 1.0.0, core -> full 123/123. NOT Totik exact tree: PoB budget uses 113 points at level 90 and uber 122 at level 98; author exact node list not extracted. Refund fill/extra nodes first to match 113-point budget form.',
      'points':len(ids),'ascendancyPoints':len(a_alloc),
      'stages':{'leveling':ids[:45],'earlyMaps':ids[:90],'core':core_ids,'endgame':ids},
      'gaps':['Author exact passive node list not extracted; derived allocation labelled',
              'Tree data GGG export 1.0.0, game 1.0.1',
              'Chaos Inoculation only in final Lich form; do not allocate while leveling Infernalist with Life gear',
              'Infernalist leveling ascendancy shown in text; planner allocation is final Lich 8/8'],
      'attributeNote':'Intelligence main. Strength 25 by level 30 for red supports (guide); Dexterity only for green support capacity (Chain III needs Dexterity support capacity). Final poe.ninja attributes 74/47/166 snapshot, not a leveling target.'}

sources=[
 {'creator':'Totik Channel','title':'Totik Minion Infernalist full guide 1-90 + lategame (Mobalytics, updated Dec 23 2026)','url':'https://mobalytics.gg/poe-2/profile/rich-shield-pvgt1r/builds/88c637cd-73ed-4163-9d82-a25f73c66484'},
 {'creator':'Totik Channel','title':'Eternal Guard Lich PoB budget level 90 + uber level 98 (gear/prices Dec 22 2026)','url':'https://pobb.in/572DqCXCUfE1'},
 {'creator':'poe.ninja','title':'Totikthewinion level 98 Lich snapshot (fetched Dec 27 2026)','url':'https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/Totik-9855/Totikthewinion'},
 {'creator':'PoE2DB','title':'Bind Spectre level table (gem level 7 = character 22, 41 Intelligence)','url':'http://Poe2db.tw/Bind_Spectre'},
 {'creator':'PoE2DB','title':'Gelid Zealot monster / spectre variants','url':'http://Poe2db.tw/us/Gelid_Zealot'},
 {'creator':'PoE2DB','title':'Bones of Ullr required level 16, 23 Intelligence','url':'http://Poe2db.tw/Bones_of_Ullr'},
]
gem_links=[
 gl('Contagion',['Magnified Area I'],'Level 1-10 pack clear with Unearth. Retire at level 10 stage.'),
 gl('Unearth',[],'Level 1-10 corpses into bone minions. No support needed early.'),
 gl('Skeletal Sniper',['Multishot I','Rapid Attacks I'],'Level 1-10 ranged damage; Gas Arrow command on bosses. Retire level 10.'),
 gl('Skeletal Warrior',['Last Gasp','Meat Shield I'],'Granted by Rattling Sceptre, no Spirit. Final form: Sacrificial Lamb I + Feeding Frenzy II + Muster so Pain Offering targets warriors.','Skeletal Warrior'),
 gl('Skeletal Arsonist',['Multishot I','Rapid Attacks I'],'Level 10-20 fire bombs (campaign support shape cross-checked WGE Dec 25; Totik stage text names skill, exact supports derived). Reservation about 42 Spirit each in Act 1 guide math.'),
 gl('Flame Wall',[],'Level 10-20 cast yourself to summon Raging Spirits; Demon Magus casts it from level 20 stage.'),
 gl('Raging Spirits',['Feeding Frenzy II'],'Fire spells summon flaming skulls. Leveling damage; retired in final Eternal Guard form.'),
 gl('Demon Magus',['Flame Wall','Detonate Dead'],'Infernalist Vassal of K\'Tash from first trial. Casts socketed spells, you pay mana at half price. Level 40-70 guide stage: Comet variant. Gone after Lich switch.','Bind Spectre'),
 gl('Summon Infernal Hound',[],'Infernalist second ascendancy stage. Free frontline/explode command. Gone after Lich switch.','Raging Spirits'),
 gl('Bind Spectre — Gelid Zealot',[],'Level 40-70: 6 spear Gelid Zealots, Act 3 Utzaal/Aggorat. Bind spear version only, not dagger/quarterstaff melee. Base reservation 55 Spirit for Eye of Winter variant; check corpse label. Supports not extracted from author stage — use Feeding Frenzy II first, then minion damage supports you own (derived).','Bind Spectre'),
 gl('Bind Spectre — Eternal Guard',['Heft','Rage III','Chain III','Brutality II','Feeding Frenzy II'],'FINAL main damage. Budget 8 guards, 26 Spirit each after efficiency, gem level 20. Chain III tier 5 support (area 55+), +5 Dexterity capacity. Uber swaps Heft/Rage III for Uul-Netol\'s Embrace/Dialla\'s Desire — skip list.','Bind Spectre'),
 gl('Bind Spectre — Faridun Impaler',['Open Wound II','Rapid Attacks II','Relentless Stun','Brink II','Compound Fracture'],'Boss spectre x1, 38 Spirit budget. Act 2 Spires of Deshar, may need new instance. Stun + bleed; maps-only can replace with another Eternal Guard.','Bind Spectre'),
 gl('Blasphemy — Temporal Chains',['Slow Potency','Magnified Area II','Ritualistic Curse'],'Final aura 54 Spirit budget. Enemies near you slow; Rupture explosions need cursed enemies. Uber adds Heightened Curse, 62 Spirit. Latest poe.ninja also adds Despair — conflict labelled.','Blasphemy'),
 gl('Ravenous Swarm',['Corrosion','Rapid Attacks II','Rage III','Feeding Frenzy II',"Uruk's Smelting"],'Final 25 Spirit budget. Job: break Armour on bosses.'),
 gl('Skeletal Storm Mage',['Shock','Overamplification','Feeding Frenzy II','Controlled Destruction'],'Final x1, 24 Spirit budget. Job: Shock, shocked enemies take 20% increased damage. If another Eternal Guard fits, guard wins.'),
 gl('Pain Offering',['Danse Macabre','Prolonged Duration II','Meat Shield II'],'ONLY boss button. Press once at boss start, recast only if fight long and buff down.'),
 gl('Convalescence',['Second Wind II','Prolonged Duration II','Cooldown Recovery II'],'Emergency Energy Shield recharge, 30 Spirit budget. Press only when Energy Shield low.'),
]
gear_by_slot=[
 gear('Weapon — Rattling Sceptre','Required base. Level of all Minion Skills first, increased Spirit, allies in Presence damage, Mana Regeneration Rate. Wear 10-20 levels per upgrade.','Any Rattling Sceptre; +1 minion level about 1 Exalted, required level 9 copy (guide Dec 22). Skeletal Warriors free.','Budget: +3 minion levels, 27% increased Spirit, allies 78% increased damage and 16% attack speed, 40% Mana Regeneration, Rabbit Idol rune (5.6 Divine Dec 22). Uber +5 levels / 146 Spirit.','Rattling Sceptre'),
 gear('Offhand — Sacred Focus','Energy Shield first (Dreamcatcher), +1 Level of all Minion Skills, missing resistance.','Energy Shield focus with resistances; no unique required campaign.','Budget Sacred Focus: +1 minion level, 42% fire resistance, 329 Energy Shield with 2 Greater Iron Runes (4.0 Divine Dec 22). Uber Tasalian Focus 457 Energy Shield.','Sacred Focus'),
 gear('Helmet — Ancestral Tiara','Energy Shield base, +2 Level of all Minion Skills, Spirit Reservation Efficiency, Mana, resistance. Illuminated Crown scales helmet Energy Shield.','Rare tiara +1 minion levels, Life/Energy Shield, resistances.','Budget Ancestral Tiara: +2 minion levels, 293 Energy Shield, +154 Mana, 36% lightning resistance, Idol of Ralakesh (0.8 Divine Dec 22). Uber Skycrown Tiara 355 Energy Shield + 8% reservation efficiency.','Ancestral Tiara'),
 gear('Body armour — Conjurer Mantle','Required final base: Spirit implicit + Spirit modifier, resistances, Armour/Energy Shield. Campaign Enfolding Dawn gives 100 Spirit.','Enfolding Dawn Pilgrim Vestments campaign; otherwise Energy Shield armour Life/resistances.','Budget Conjurer Mantle: 82 Spirit, 35% fire and 34% lightning resistance (0.2 Divine Dec 22). Uber 75 Spirit + 12% reservation efficiency.','Conjurer Mantle'),
 gear('Gloves — Sirenscale Gloves','Energy Shield, Intelligence, resistances. No minion levels needed here.','Energy Shield gloves Life/resistances, Strength if red supports short.','Budget Sirenscale Gloves: 178 Energy Shield, +28 Intelligence, 36% fire and 24% cold resistance (1.0 Divine Dec 22). Uber 367 Energy Shield.','Sirenscale Gloves'),
 gear('Boots — Bones of Ullr','Unique Lattice Sandals, required level 16 / 23 Intelligence. 30% Reservation Efficiency for undead minion skills is core. Buy first final piece.','Movement speed boots Life/resistances until Bones of Ullr cheap.','Bones of Ullr 30% roll enough; 37% very expensive skip. Amanamu\'s Gaze rune later about 5.5 Divine Dec 22, optional.','Bones of Ullr'),
 gear('Amulet — Solar Amulet','Required final base. + Level of all Minion Skills, Spirit, Mana Regeneration, resistance. Anoint Warlord Leader final.','Bonemeld Gold Amulet +minion levels campaign option, or rare +levels/Spirit.','Budget Solar Amulet: +2 minion levels, 56 Spirit, Warlord Leader anoint (3.4 Divine Dec 22). Uber +4 levels, 61 Spirit, 42% Mana Regeneration.','Solar Amulet'),
 gear('Ring 1 — Sapphire Ring','Minion damage, minion attack/cast speed, cold resistance, Mana. Necrotic Catalysts quality raises minion lines.','Resistance ring Life/Mana; minion damage if cheap.','Budget Sapphire Ring: 24% minion damage, 6% speed, 60% cold resistance, +63 Mana (0.8 Divine Dec 22).','Sapphire Ring'),
 gear('Ring 2 — Sapphire Ring','Minion damage, speed, missing cold/lightning resistance. Rebalance resistances after every upgrade to 75/75/75.','Resistance ring Life/Mana.','Budget Sapphire Ring: 24% minion damage, 6% speed, 23% cold and 22% lightning resistance (0.7 Divine Dec 22). Uber Prismatic Rings fire resistance.','Sapphire Ring'),
 gear('Belt — Utility Belt','Minions\' Strikes have Melee Splash is mandatory final mod, missing resistance, minion area of effect. Do NOT buy +2 minion levels belt (108-110 Divine trap).','Life/resistance belt; Melee Splash belt when cheap.','Budget Utility Belt: Melee Splash, 39% lightning resistance, 19% minion area (0.5 Divine Dec 22). Uber Heavy Belt Melee Splash + immobilisation.','Utility Belt'),
 gear('Jewels — Sapphire + minion jewels','Crystalline Phylactery Sapphire: increased Energy Shield + Energy Shield from Focus, doubled. Other sockets minion damage + speed.','Life/Energy Shield/resistance filler jewels only.','Budget jewels 0.4 Divine Dec 22: Sapphire 14% Energy Shield + 43% Energy Shield from Focus; 3 sockets 12% minion damage + 2% speed. Uber Pale Sovereign/Prism/Megalomaniac skip until rich.','Sapphire'),
 gear('Flask + Charm — Lavianga\'s Spirits / Nascent Hope','Final Chaos Inoculation: no Life flask. Mana flask Lavianga\'s Spirits helps Necromantic Conduit mana. Charm defensive.','Life flask while leveling, Mana flask, resistance charm for act boss.','Budget charm + flask 0.8 Divine Dec 22: Nascent Hope + Lavianga\'s Spirits.','Nascent Hope'),
]
pick_order=[]
def pick(when,typ,name,why,for_skill=None):
    e={'order':len(pick_order)+1,'when':when,'gemType':typ,'pick':name,'why':why}
    if for_skill: e['forSkill']=for_skill
    pick_order.append(e)
pick('Level 1','skill','Contagion','Pack clear level 1-10')
pick('Level 1','skill','Unearth','Corpse bone minions level 1-10')
pick('Level 1','skill','Skeletal Sniper','Ranged damage, Gas Arrow boss command')
pick('Level 1','support','Last Gasp','Skeletal Warrior keeps fighting 4 seconds after Life runs out','Skeletal Warrior')
pick('Level 1','support','Meat Shield I','Frontline warriors take 35% less damage','Skeletal Warrior')
pick('Level 6','skill','Skeletal Arsonist','Fire bomb minions; reservation about 42 Spirit each')
pick('Level 10','skill','Flame Wall','Cast to summon Raging Spirits')
pick('Level 10','spirit','Raging Spirits','30 Spirit, flaming skulls from fire spells')
pick('Level 10','skill','Frost Bomb','Boss exposure while leveling')
pick('Act 2 first trial','skill','Demon Magus','Vassal of K\'Tash: casts Flame Wall/Detonate Dead for you, no Spirit')
pick('Level 22','skill','Detonate Dead','Socket inside Demon Magus; requires level 22 / 41 Intelligence at gem level 7')
pick('Level 22','skill','Bind Spectre','Tier 7 gem, character 22 / 41 Intelligence; cut two copies for Eternal Guard + Faridun Impaler later')
pick('Act 3 Utzaal','skill','Bind Spectre — Gelid Zealot','Bind spear Gelid Zealot for level 40-70 stage')
pick('Level 40','skill','Pain Offering','Boss button; final supports Danse Macabre line')
pick('Level 41','skill','Skeletal Storm Mage','Shock minion final; requires level 41 at gem level 11')
pick('Area 55+','support','Chain III','Tier 5 support: Eternal Guard teleports and hits 3 times','Bind Spectre — Eternal Guard')
pick('Maps','support','Feeding Frenzy II','Tier 4 support: minions 35% more damage, take 30% more','Bind Spectre — Eternal Guard')
pick('Maps','jeweller','Lesser Jeweller\'s Orb','Third support socket on Eternal Guard first','Bind Spectre — Eternal Guard')
pick('Maps','jeweller','Greater Jeweller\'s Orb','Fourth support socket on Eternal Guard','Bind Spectre — Eternal Guard')
pick('Endgame','jeweller','Perfect Jeweller\'s Orb','Fifth support socket; budget PoB uses 3 Perfect orbs total','Bind Spectre — Eternal Guard')
pick('Level 70','skill','Bind Spectre — Eternal Guard','Act 4 Abandoned Prison spectre becomes main damage 70-90')
pick('Level 90 Lich','spirit','Blasphemy — Temporal Chains','54 Spirit budget aura; cursed enemies slow + Rupture explosions')
pick('Level 90 Lich','spirit','Convalescence','30 Spirit emergency Energy Shield recharge')
pick('Level 90 Lich','spirit','Ravenous Swarm','25 Spirit armour-break boss minion')

build={
 'id':'totik-eternal-guard-lich','name':'Totik Eternal Guard Lich Minion',
 'class':'Witch','ascendancy':'Lich','tier':'A','difficulty':'Medium','budget':'Medium',
 'mainSkill':'Bind Spectre','mapping':4,'bossing':4,'confidence':'medium-high',
 'creator':'Totik Channel (Totikthewinion lvl98)','kind':'community-opinion','version':'1.0.1',
 'summary':'Witch minion army: level Infernalist (Demon Magus, Gelid Zealots), Eternal Guard teleport spectres 70-90, switch Lich at 90. Final map 0 buttons walk, boss Pain Offering once. Budget about 25 Divine Dec 22 prices; uber lineage jewels/gems skip.',
 'strengths':['0-button mapping final form: guards teleport kill, you walk','Boss 1 button Pain Offering, army hits while you dodge','Cleaner screen/GPU than Vaal Guard fire Infernalist (analysis; leveling fire stage still heavy)','High Energy Shield Lich final: about 6,400 budget, 9,700 uber calculated'],
 'weaknesses':['Long path: final form only at level 90 ascendancy switch','Budget 25 Divine, uber hundreds Divine lineage skip list','Mana math: Necromantic Conduit burns 5% Mana/second, needs regeneration gear','Chaos Inoculation Life 1 final: Energy Shield breaks = death, no Life flask'],
 'skills':['Bind Spectre — Eternal Guard','Bind Spectre — Faridun Impaler','Blasphemy — Temporal Chains','Pain Offering','Ravenous Swarm','Skeletal Storm Mage','Skeletal Warrior','Convalescence','Demon Magus (leveling)','Gelid Zealot (leveling)'],
 'supports':'Eternal Guard: Heft + Rage III + Chain III + Brutality II + Feeding Frenzy II. Pain Offering: Danse Macabre + Prolonged Duration II + Meat Shield II.',
 'gear':['Rattling Sceptre +minion levels/Spirit/Mana Regeneration','Bones of Ullr req16 reservation efficiency','Conjurer Mantle Spirit + Solar Amulet +minion levels/Spirit','Utility Belt Minions\' Strikes have Melee Splash'],
 'passive':'Derived Witch minion/Energy Shield/curse/Chaos Inoculation tree 123/123 labelled; author budget 113 points lvl90, uber 122 lvl98. Lich: Necromantic Conduit -> Rupture the Soul -> Crystalline Phylactery -> Blackened Heart.',
 'tags':['minion','spectre','zero-button','lich','infernalist-leveling','boss-safe'],
 'verification':'Researched 2026-12-27 patch 1.0.1: Totik Mobalytics updated Dec 23 2026, PoB budget/uber Dec 22-23, poe.ninja Totikthewinion fetched Dec 27 (conflict: Despair added, Faridun/Storm Mage absent), poe2db Bind Spectre/Bones of Ullr. Prices dated Dec 22, no current claim. Tree/gem order derived labelled.',
 'sources':[s['url'] for s in sources],
 'progression':{'kind':'ai-analysis','note':'Stage synthesis from Totik guide + PoB; prices Dec 22 2026, verify live trade. GPU ranking effect-density analysis, unmeasured on GTX 1660 SUPER.',
   'leveling':['1-10 Contagion/Unearth/Sniper, Rattling Sceptre warriors','10-40 Arsonist/Raging Spirits, Demon Magus first trial, Infernal Hound second','40-70 six spear Gelid Zealots, 70-90 Eternal Guards'],
   'earlyMaps':['Eternal Guards teleport clear, Pain Offering rares/bosses','Buy Bones of Ullr, Melee Splash belt, +minion levels sceptre/helmet/amulet','Checkpoint GPU/FPS/temp and pack time before Divine spends'],
   'endgame':['Level 90 switch Infernalist -> Lich, Chaos Inoculation, Temporal Chains aura','Budget 8 guards 379/395 Spirit, about 25 Divine Dec 22','Uber 12 guards optional skip: Dialla/Prism/Uul-Netol hundreds Divine']},
 'detail':{
  'basis':'sourced','confidence':'medium-high',
  'verification':'Totik Mobalytics Dec 23 2026 + PoB Dec 22-23 + poe.ninja Dec 27 + poe2db. Conflicts/gaps labelled; tree and pick order derived.',
  'sources':sources,
  'leveling':['Level 1-10: Skeletal Warrior (Rattling Sceptre) + Skeletal Sniper front/back, Contagion packs, Unearth corpses. Tree Raw Destruction -> Power of the Dead.',
   'Level 10-20: Skeletal Arsonist + Flame Wall + Raging Spirits. Cast Flame Wall again when it ends or spirits stop. Boss Frost Bomb + Pain Offering.',
   'Level 20-30: first trial Infernalist Vassal of K\'Tash Demon Magus casts Flame Wall/Detonate Dead. Spirit skull King in the Mists +30 do not skip.',
   'Level 30-40: second ascendancy Infernal Hound stage, supports stronger, Strength 25 by level 30 for red supports.',
   'Level 40-70: 6 spear Gelid Zealots (Act 3 Utzaal/Aggorat), Skeletal Frost Mage freeze, Demon Magus Comet stage. Bind spear version only.',
   'Level 70-90: 9 Eternal Guards replace Zealots. Pain Offering bosses. Checkpoint: pack clear, boss time, GPU temp/FPS before Lich switch spend.',
   'Level 90: switch Lich budget 8 Eternal Guards. Level 98 uber 12 guards optional, skip lineage prices.'],
  'gameplaySteps':{'note':'Simple memorable final form: MAP = walk. BOSS = Pain Offering once, dodge. EMERGENCY = Convalescence. Leveling fire stage is NOT GPU-light; final Lich cleaner (analysis, test GTX 1660 SUPER).',
   'play':[
    {'id':'pack','title':'Normal pack — walk, guards teleport','tag':'Every pack (final)','skills':['Bind Spectre — Eternal Guard','Blasphemy — Temporal Chains'],'steps':['Temporal Chains aura ON once. Never press per pack.','Walk toward pack, stay behind guards.','Eternal Guards teleport and hit 3 times with Chain III; Melee Splash belt spreads hits.','Cursed enemies die and Rupture explosion can chain pack.','Keep walking. Do not press Pain Offering on normal packs.'],'rule':'Walk only. If guards lag behind, stop 1 second, let teleport catch up.'},
    {'id':'rare','title':'Rare enemy — walk close, Pain Offering if tanky','tag':'Rares','skills':['Pain Offering'],'steps':['Walk so rare is inside Temporal Chains aura.','Guards teleport hit rare.','Rare tanky: Pain Offering once.','Dodge ground effects, screen cleaner than fire Infernalist but explosions still hide floor.'],'rule':'Pain Offering only tanky rare, save attention for boss.'},
    {'id':'boss','title':'Boss — Pain Offering once, dodge','tag':'Boss','skills':['Pain Offering','Convalescence'],'steps':['Enter boss, Pain Offering once at start.','Faridun Impaler stuns/bleeds, Ravenous Swarm breaks Armour, Storm Mage shocks, guards hit.','You only dodge and stay in curse aura range.','Energy Shield low: Convalescence once, move away recharge.','Long boss and Pain Offering buff down: press again.'],'rule':'One button boss. No curse button, no minion command sequence to forget.'},
    {'id':'spectre','title':'Bind spectres — exact walkthrough','tag':'Setup','skills':['Bind Spectre'],'steps':['Cut two Bind Spectre gems, level 7 enough: character level 22, 41 Intelligence.','Eternal Guard: Act 4 Abandoned Prison. Kill Eternal Guard, clear nearby enemies, Bind Spectre on corpse (3 second cast), set count + / - in Skills panel.','Faridun Impaler: Act 2 Spires of Deshar. Not every instance: Ctrl+click area new instance. Kill, bind corpse.','Gelid Zealot leveling: Act 3 Utzaal/Aggorat, spear version only.','Wrong monster bound: disenchant gem to unbind, cut/use again.'],'rule':'Check corpse name + Spirit label before binding. Spectre level comes from gem, not monster.'}],
   'rules':['Checkpoint level 40 Gelid: pack dies without you casting every pack? GPU temp/FPS ok? If no, stop Divine spend.',
    'Checkpoint level 70 Eternal Guard: guards teleport clear pack in about 1-2 guard volleys? Boss Pain Offering once enough? If slow, check Chain III + Melee Splash belt + minion levels before buying.',
    'Checkpoint level 90 before Lich switch: resistances 75/75/75 ready, Energy Shield gear ready, Mana Regeneration at least 25% increased total plan, Spirit 379 budget math fits. If not, stay Infernalist farm.',
    'Stop condition: GPU hot/FPS collapse in leveling fire stage or final explosions, or boss kill feels slow ramp like Lich ED. Do not buy 25 Divine set.',
    'Chaos Inoculation final: Life 1, no Life flask. Energy Shield empty = run, Convalescence, recharge.'],
   'earlyNote':'Leveling buttons more than final: Contagion/Unearth early, Flame Wall 10-20, then Demon Magus casts for you.',
   'early':[{'id':'early','title':'Leveling — minions front, you behind','tag':'1-70','skills':['Contagion','Flame Wall','Pain Offering'],'steps':['1-10 Contagion pack, Unearth corpses, Sniper command boss.','10-20 Flame Wall recast, Raging Spirits skulls kill.','20+ Demon Magus casts, you walk behind army.','40-70 Gelid Zealots freeze/shoot, Pain Offering boss.'],'rule':'Stay behind minions. Your job position, not damage.'}]},
  'ascendancyOrder':['Leveling Infernalist 1: Vassal of K\'Tash (Demon Magus casts socketed spells)','Leveling Infernalist 2: Loyal Hellhound stage (Totik guide second step; other guides Altered Flesh/Beidat order differs — labelled conflict)','Leveling Infernalist 3-4: Beidat Spirit/Energy Shield only when Life/Energy Shield ready, reserve 33% Life each — do not rush','Final Lich 1: Necromantic Conduit (Unholy Might, mana burn)','Final Lich 2: Rupture the Soul (cursed explosions)','Final Lich 3: Crystalline Phylactery (jewel doubled)','Final Lich 4: Blackened Heart (Unholy Might per Mana)'],
  'passivePriorities':['Power of the Dead + Raw Destruction first (Totik 1-10)','Minion damage/speed/resistance core: Emboldening Lead, Gravedigger, Relentless Fallen, Lord of Horrors','Energy Shield: Pure Energy, Dampening Shield, Melding, Heavy Buffer, Illuminated Crown, Dreamcatcher','Curse: Zone of Control, curse area nodes; Whispers of Doom only if Despair second curse','Chaos Inoculation final Lich only','Mana Regeneration at least 25% increased total for Necromantic Conduit break-even'],
  'keyUniques':['Bones of Ullr — required level 16, reservation efficiency core','Enfolding Dawn — campaign 100 Spirit body armour','Bonemeld — campaign +minion levels amulet option','Nascent Hope + Lavianga\'s Spirits — final charm/flask budget'],
  'rotation':['Map final: walk, Temporal Chains aura on, guards teleport kill','Boss final: Pain Offering once, dodge, Convalescence emergency','Leveling: Contagion/Unearth -> Flame Wall/Raging Spirits -> Demon Magus casts -> Gelid Zealots','Never toggle auras per pack'],
  'defenses':['Final Chaos Inoculation: Life 1, immune Chaos/Bleeding, live on Energy Shield about 6,400 budget / 9,700 uber calculated','Temporal Chains aura slows enemy move/attack/cast near you','Resistances fire/cold/lightning 75% final; rebalance rings/belt/runes after upgrades','Mana: Necromantic Conduit lose 5% maximum Mana/second, base regen 4%, need at least 25% increased Mana Regeneration; sceptre 40% budget or Venom Draught mana regen choice','Minions body-block; when minions die damage drops until revive, heavy boss hits need care'],
  'budgetUpgrades':['1 Bones of Ullr 30% roll first','2 Melee Splash belt cheap resistance version, never +2 minion levels belt trap','3 Rattling Sceptre +3 minion levels/Spirit/Mana Regeneration','4 Solar Amulet +2 minion levels/Spirit Warlord Leader','5 Ancestral Tiara +2 minion levels/Energy Shield','6 Sacred Focus +1 minion level/Energy Shield','7 Conjurer Mantle Spirit/resistances cheap','8 Rings minion damage/resistances, jewels, gems quality/Jeweller orbs'],
  'endgameScaling':['Budget 8 guards 24.7k DPS each calculated, 37.1k Pain Offering, skill level 28','Upgrade order PoB: amulet +3, helmet reservation, Pale Sovereign, Megalomaniac, sceptre +4, body reservation, Dialla, Prism, Uul-Netol','Uber 12 guards 74.7k each calculated, 114.3k Pain Offering, skill level 36','Skip uber lineage until rich: Dialla 84, Prism 168, Uul-Netol 204 Divine Dec 22'],
  'mappingTips':['Walk center, curse aura covers pack, guards teleport','Low budget do not stack map Effectiveness: monsters tougher, damage halved at 100% guide warning','Rupture explosions + Melee Splash clear; if pack survives, check minion levels/Chain III/belt'],
  'bossingTips':['Pain Offering once start, dodge only','Faridun Impaler stun/bleed, Ravenous Armour break, Storm Mage Shock','Boss damage steady army, not Radiance instant delete; honest expectation'],
  'gaps':['Author exact passive tree not extracted; derived 123/123, budget author 113 points level 90',
   'Infernalist leveling ascendancy order conflict: Totik stage text Demon Magus -> Hound; WGE/RaidDex orders differ',
   'Gelid Zealot exact supports/Spirit per stage not extracted; spear variant + base reservation labelled, check corpse label',
   'Latest poe.ninja Dec 27 differs PoB: Despair added, Faridun/Storm Mage absent, Eternal Guard supports include Rage III + lineage; page follows budget PoB',
   'Prices Dec 22 2026 listings, volatile, no current claim',
   'DPS calculated by author, not measured; GPU/FPS/temp unmeasured GTX 1660 SUPER',
   'Gear required levels for rare bases vary by copy; Bones of Ullr 16 verified, check tooltip before buying',
   'Missing 1.0 icons use labelled representative art until wiki files verified'],
  'gemLinks':gem_links,'gearBySlot':gear_by_slot,'gemPickOrder':pick_order,
  'gemPickOrderBasis':'derived','gemPickOrderConfidence':'medium',
  'gemPickOrderGaps':['Derived from Totik stages + PoB final links; exact uncut drop timing varies','Tier 5 Chain III/Heft/Rage III need level 5 uncut support gems area 55+'],
  'gearProgression':{'basis':'Totik stages + PoB budget items Dec 22, minimums derived shopping floors','note':'Wear each buy 10-20 levels. Prices Dec 22 2026, check live trade. Resistances total 75/75/75 final, chaos immune Chaos Inoculation final only.',
   'stages':[
    {'stage':'Stage 1 · Campaign','levels':'Level 1-40','note':'Spend almost nothing. Rattling Sceptre warriors free.','rows':[
      {'slot':'Weapon','name':'Rattling Sceptre','req':'Check copy; +1 copy level 9 guide','minStats':'+1 Level of all Minion Skills, Spirit, allies damage',**icon('Rattling Sceptre')},
      {'slot':'Body armour','name':'Enfolding Dawn Pilgrim Vestments','req':'Check copy','minStats':'100 Spirit campaign engine, resistances',**icon('Enfolding Dawn')},
      {'slot':'Boots','name':'Bones of Ullr Lattice Sandals','req':'16 · 23 Intelligence','minStats':'30% Reservation Efficiency undead minions',**icon('Bones of Ullr')}]},
    {'stage':'Stage 2 · Gelid to Eternal','levels':'Level 40-90','note':'Minion levels + Spirit + resistances. Checkpoint GPU before Divine.','rows':[
      {'slot':'Helmet','name':'Ancestral Tiara','req':'Check copy, high Energy Shield base','minStats':'+2 Level of all Minion Skills, 250+ Energy Shield, resistance',**icon('Ancestral Tiara')},
      {'slot':'Amulet','name':'Solar Amulet','req':'30 base, check copy','minStats':'+2 Level of all Minion Skills, 50+ Spirit',**icon('Solar Amulet')},
      {'slot':'Belt','name':'Utility Belt','req':'Check copy','minStats':'Minions\' Strikes have Melee Splash, 30%+ missing resistance',**icon('Utility Belt')}]},
    {'stage':'Stage 3 · Lich budget','levels':'Level 90','note':'About 25 Divine Dec 22 total. Spirit 379/395.','rows':[
      {'slot':'Weapon','name':'Rattling Sceptre','req':'Check copy','minStats':'+3 minion levels, 27% increased Spirit, 40% Mana Regeneration',**icon('Rattling Sceptre')},
      {'slot':'Body armour','name':'Conjurer Mantle','req':'Check copy','minStats':'80+ Spirit, fire/lightning resistances',**icon('Conjurer Mantle')},
      {'slot':'Offhand','name':'Sacred Focus','req':'Check copy','minStats':'+1 minion level, 300+ Energy Shield, missing resistance',**icon('Sacred Focus')}]}],
   'warnings':['Do not buy +2 minion levels belt 108-110 Divine trap','Do not buy Dialla/Prism/Uul-Netol uber lineage on budget','Check required level/attributes on exact listing screenshot before buying']},
  'treeAllocation':build_tree(),
  'stepByStepGuide':[
   {'stage':'Stage 1 · Levels 1-10','levels':'1-10','goal':'Warriors front, Sniper back, Contagion/Unearth clear.','gear':['Rattling Sceptre first equip','Resistance/Life drops, movement boots'],'gems':['Contagion, Unearth, Skeletal Sniper','Skeletal Warrior Last Gasp + Meat Shield I'],'tree':['Raw Destruction -> Power of the Dead'],'ascendancy':'None yet','campaign':'Beira cold resistance, Crowbell passive points','rotation':'Contagion pack, Unearth corpses, Sniper command boss','extras':'Do not sell uncut gems','buyOrder':'Sceptre +1 minion level cheap only'},
   {'stage':'Stage 2 · Levels 10-40','levels':'10-40','goal':'Arsonist/Raging Spirits, Demon Magus casts, Hound joins.','gear':['Enfolding Dawn Spirit, Bones of Ullr level 16','+minion levels helmet/amulet, resistances'],'gems':['Flame Wall/Raging Spirits, Demon Magus Flame Wall + Detonate Dead','Bind Spectre cut level 22'],'tree':['Minion core + Energy Shield start','Strength 25 by 30'],'ascendancy':'Infernalist Vassal of K\'Tash, then Hound stage','campaign':'King in the Mists +30 Spirit, Ignagduk +30 Spirit do not skip','rotation':'Walk behind army, Pain Offering boss','extras':'Red supports need Strength capacity','buyOrder':'Bones of Ullr -> Enfolding Dawn -> +levels'},
   {'stage':'Stage 3 · Levels 40-70 Gelid Zealots','levels':'40-70','goal':'6 spear Gelid Zealots freeze/shoot.','gear':['Spirit/minion levels/resistances','Melee Splash belt when cheap'],'gems':['Bind spear Gelid Zealot Act 3','Pain Offering boss, Storm Mage shock later'],'tree':['Minion + Energy Shield + curse prep'],'ascendancy':'Infernalist Beidat only when Life/Energy Shield ready','campaign':'Blighted Crypt +40 Spirit','rotation':'Walk, Pain Offering boss','extras':'Checkpoint GPU/FPS/temp','buyOrder':'Helmet/amulet/sceptre +levels'},
   {'stage':'Stage 4 · Levels 70-90 Eternal Guards','levels':'70-90','goal':'9 Eternal Guards teleport clear.','gear':['Chain III, Melee Splash belt, reservation efficiency','Prepare Lich Energy Shield set, do not equip Chaos Inoculation early'],'gems':['Eternal Guard Heft/Rage III/Chain III/Brutality II/Feeding Frenzy II','Faridun Impaler boss spectre'],'tree':['Derived core, refund fill later to 113 budget'],'ascendancy':'Infernalist until 90','campaign':'Maps checkpoint pack/boss/GPU','rotation':'Walk map, Pain Offering boss','extras':'Stop Divine spend if checkpoint fails','buyOrder':'Belt -> sceptre -> amulet -> helmet -> focus'},
   {'stage':'Stage 5 · Level 90 Lich budget','levels':'90','goal':'Switch Lich, 8 guards, 379/395 Spirit, Energy Shield 6,400 calculated.','gear':['Full budget set about 25 Divine Dec 22','Resistances 75/75/75, Mana Regeneration solved'],'gems':['Temporal Chains aura, Ravenous Swarm, Storm Mage, Convalescence'],'tree':['Chaos Inoculation, Dreamcatcher, Illuminated Crown, Zone of Control'],'ascendancy':'Refund ascendancy gold, redo trial, pick Lich: Necromantic Conduit -> Rupture -> Crystalline -> Blackened Heart','campaign':'Trial points 5-6 Barya 60+, 7-8 Barya 75+ if needed','rotation':'Walk map, Pain Offering boss once','extras':'No Life flask Chaos Inoculation','buyOrder':'PoB order in Gear tab'},
   {'stage':'Stage 6 · Level 98 uber optional','levels':'98','goal':'12 guards, Energy Shield 9,700 calculated. Skip unless rich.','gear':['Lineage gems/jewels hundreds Divine'],'gems':['Dialla/Uul-Netol replace Rage III/Heft'],'tree':['Author 122 points'],'ascendancy':'Lich 8/8 same','campaign':'Pinnacle optional','rotation':'Same 0/1 button','extras':'Not required for Jack','buyOrder':'Skip list first'}],
  'stepByStepNote':'Totik Eternal Guard step guide patch 1.0.1 researched 2026-12-27. Final simple: walk map, Pain Offering boss. Prices Dec 22, tree derived.',
  'skillBar':{'basis':'suggested','note':'SUGGESTED keybinds, not official. Final only Pain Offering + Convalescence active; auras/minions toggled on once.',
   'slots':[{'key':'LMB','skill':'Move','use':'Walk behind guards','stage':'Always'},
    {'key':'RMB','skill':'Pain Offering','use':'Boss once','stage':'Boss'},
    {'key':'Q','skill':'Convalescence','use':'Emergency Energy Shield','stage':'Emergency'},
    {'key':'E','skill':'Flame Wall','use':'Leveling 10-20 only','stage':'Leveling'},
    {'key':'R','skill':'Contagion','use':'Leveling 1-10 only','stage':'Leveling'},
    {'key':'Ctrl+Q','skill':'Blasphemy — Temporal Chains','use':'Aura ON once final','stage':'Buff ON'},
    {'key':'Ctrl+E','skill':'Bind Spectre — Eternal Guard','use':'Summon/toggle guards ON','stage':'Buff ON'}],
   'rotation':['Map: walk only','Boss: Pain Offering once, dodge, Convalescence emergency']},
  'gemLevelGuide':[
   {'skill':'Bind Spectre — Eternal Guard','priority':'1','action':'Level first to 20','target':'Gem 20 budget, minion level 28 with gear','requirement':'Gem level 7 character 22 / 41 Intelligence; higher gem check tooltip','quality':'20% quality budget','why':'Main damage + reservation efficiency'},
   {'skill':'Pain Offering','priority':'2','action':'Level to 19 budget','target':'19 budget, 20% quality','requirement':'Check Intelligence tooltip','quality':'20%','why':'Boss buff'},
   {'skill':'Blasphemy — Temporal Chains','priority':'3','action':'Level to 19 budget','target':'54 Spirit reservation budget','requirement':'Spirit gear first','quality':'20%','why':'Slow + Rupture curse'},
   {'skill':'Ravenous Swarm','priority':'4','action':'Level to 19 budget','target':'25 Spirit','requirement':'Check tooltip','quality':'20%','why':'Armour break'},
   {'skill':'Skeletal Storm Mage','priority':'5','action':'Level to 19 budget','target':'24 Spirit','requirement':'Gem level 11 character 41','quality':'20%','why':'Shock'},
   {'skill':'Contagion','priority':'6','action':'Leveling only, retire level 10','target':'Low level enough','requirement':'Intelligence check tooltip','quality':'No quality spend','why':'Early pack clear'},
   {'skill':'Unearth','priority':'7','action':'Leveling only, retire level 10','target':'Low level enough','requirement':'Intelligence check tooltip','quality':'No quality spend','why':'Early corpses'},
   {'skill':'Skeletal Sniper','priority':'8','action':'Leveling only, retire level 10','target':'Low level enough','requirement':'Intelligence check tooltip','quality':'No quality spend','why':'Early ranged'},
   {'skill':'Skeletal Warrior','priority':'9','action':'Level from sceptre','target':'Granted by Rattling Sceptre','requirement':'Equip sceptre','quality':'Sceptre quality','why':'Pain Offering target final'},
   {'skill':'Skeletal Arsonist','priority':'10','action':'Level while leveling','target':'Retire Gelid stage','requirement':'Level 6 start','quality':'No quality spend','why':'Fire bombs leveling'},
   {'skill':'Flame Wall','priority':'11','action':'Keep low','target':'Trigger only','requirement':'Intelligence check tooltip','quality':'No quality spend','why':'Summon Raging Spirits'},
   {'skill':'Raging Spirits','priority':'12','action':'Level while leveling','target':'Retire final','requirement':'30 Spirit','quality':'Later if staying fire','why':'Leveling skulls'},
   {'skill':'Demon Magus','priority':'13','action':'Ascendancy granted','target':'Leveling only','requirement':'Vassal of K\'Tash','quality':'n/a','why':'Casts for you'},
   {'skill':'Summon Infernal Hound','priority':'14','action':'Ascendancy granted','target':'Leveling only','requirement':'Loyal Hellhound stage','quality':'n/a','why':'Free frontline'},
   {'skill':'Bind Spectre — Gelid Zealot','priority':'15','action':'Level 40-70','target':'6 spear zealots','requirement':'Bind Spectre level 7 character 22 / 41 Intelligence','quality':'Quality if cheap','why':'Mid leveling main'},
   {'skill':'Bind Spectre — Faridun Impaler','priority':'16','action':'Level to 19 budget','target':'38 Spirit x1','requirement':'Bind Spectre level 7 character 22 / 41 Intelligence','quality':'20% budget','why':'Boss stun/bleed'},
   {'skill':'Convalescence','priority':'17','action':'Level to 19 budget','target':'30 Spirit','requirement':'Check tooltip','quality':'20% budget','why':'Emergency Energy Shield'}],
  'gemLevelNote':'Gem levels max 20 from uncut gems. Budget PoB gems level 19, Eternal Guard 20, all 20% quality. Attribute capacity: every support needs 5 Strength/Dexterity/Intelligence by colour; Strength 25 by level 30 guide, Chain III Dexterity capacity.',
  'endgameGearGuide':{'title':'Totik Eternal Guard Lich gear — buy order one per slot','note':'PoB budget prices Dec 22 2026 total 24.8 Divine. Minimums from budget items, derived shopping floors. Check live trade + exact required level before buying.',
   'current':'New Witch later. Level Infernalist, checkpoint 40/70 GPU and clear, Lich switch 90 only if resistances/Energy Shield/Mana/Spirit ready.',
   'targets':['Spirit budget 379/395: guards 208 + Faridun 38 + Storm Mage 24 + Ravenous 25 + Convalescence 30 + Blasphemy 54','Energy Shield about 6,400, Mana 1,018, resistances 75/75/75, Chaos Inoculation','Mana Regeneration at least 25% increased total','Minion skill level 28 budget guards'],
   'rows':[{'order':i+1,'slot':g['slot'],'name':g['slot'].split(' — ')[-1],'req':'Check exact copy tooltip','status':'Budget final','minStats':g['endgameOption'],'iconUrl':g['iconUrl'],'iconSource':g['iconSource']} for i,g in enumerate(gear_by_slot)],
   'buyOrder':['Bones of Ullr','Melee Splash belt','Rattling Sceptre','Solar Amulet','Ancestral Tiara','Sacred Focus','Conjurer Mantle','Rings/jewels/gems'],
   'skip':['Dialla\'s Desire 84 Divine Dec 22','Prism of Belief 168 Divine','Uul-Netol\'s Embrace 204 Divine','+2 minion levels belt 108-110 Divine','37% Bones of Ullr expensive roll']},
  'jewelGuide':{'title':'Jewels — budget Sapphire first, uber skip','summary':'Budget jewels cheap (0.4 Divine Dec 22); Crystalline Phylactery doubles socketed basic jewel. Uber jewels skip unless rich.','iconUrl':GI['Sapphire']['iconUrl'],'iconSource':GI['Sapphire']['iconSource'],'stats':['Crystalline Sapphire: increased Energy Shield + increased Energy Shield from equipped Focus (doubled by Crystalline Phylactery)','Other sockets: increased Minion Damage + Minion Movement/Attack Speed','Uber only: Pale Sovereign\'s Demand / Prism of Belief / Megalomaniac — skip list'],'timing':['Campaign: any Energy Shield / minion damage jewel','Lich switch 90: Crystalline Sapphire in doubled socket','Uber 98: lineage jewels only if rich']},
 }
}
# sibling sweep minion-infernalist: cross-reference + stale Demon Magus note fix
for b in k['builds']:
    if b['id']=='minion-infernalist':
        gaps=[g for g in b['detail'].get('gaps',[]) if 'Totik Eternal Guard' not in g]
        gaps.append('Totik Eternal Guard Lich is separate build #30 (Infernalist leveling -> Lich 90, teleport spectres, cleaner GPU analysis); this page stays Vaal Guard/Plague Harvester Infernalist.')
        b['detail']['gaps']=gaps
        for gl_ in b['detail'].get('gemLinks',[]):
            if gl_['skill'].startswith('Demon Magus'):
                gl_['notes']='Demon Magus casts socketed spells, you pay mana half price. Totik leveling: Flame Wall + Detonate Dead, Gelid stage Comet. Cross-check current guide before socketing curse (mana cost).'
                if not gl_.get('iconUrl'):
                    gl_.update(icon('Bind Spectre'))
k['builds']=[b for b in k['builds'] if b['id']!='totik-eternal-guard-lich']+[build]
k['meta']['researchedAt']='2026-12-27'
if 'Totik Eternal Guard Lich #30' not in k['meta'].get('detailResearch',''):
    k['meta']['detailResearch']=k['meta'].get('detailResearch','')+' Totik Eternal Guard Lich #30 added 2026-12-27 (30 builds; Infernalist leveling -> Lich 90, budget 25 Divine Dec 22, derived tree).'
    k['meta']['detailResearch']=k['meta']['detailResearch'].replace('29 builds','30 builds',1)
have={s.get('url') for s in k['sources']}
for s in sources:
    if s['url'] not in have:
        k['sources'].append({'name':s['title'],'type':'guide','url':s['url'],'use':'Totik Eternal Guard Lich #30'})
P.write_text(json.dumps(k,indent=1,ensure_ascii=False)+'\n',encoding='utf-8')
t=build['detail']['treeAllocation']
print('builds',len(k['builds']),'sources',len(k['sources']),'gemIcons',len(k['gemIcons']),'tree',t['points'],t['corePoints'],'asc',len(t['ascendancyNodeIds']),[x['name'] for x in t['ascendancyTargets']])
print('gemLinks',len(gem_links),'gear',len(gear_by_slot),'pick',len(pick_order))
