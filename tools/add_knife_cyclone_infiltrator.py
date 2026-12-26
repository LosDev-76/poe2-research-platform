#!/usr/bin/env python3
"""Add Knife Cyclone Infiltrator (build #29) ORIGINAL, idempotent.
Jack 2026-12-27: Thunder Meteor jelek, Shadow instead. Rules exact:
fast map, fast boss, relax, GPU-safe. MAX 3 actives SPIN-STAB-SHROUD:
Whirling Blades (map+movement, impales), Viper Strike (boss/rare extract
+poison), Shroud (dodge/move/stealth). No Blade Vortex/Eclipse/curse/
toggle/sequence/flask skill/Herald. Auras Jagged+Wind+Ghost=90 Spirit.
Meta Infiltrator adds Blade Vortex/Eclipse/Despair/weapon sets; ours cuts
them, defensive ascendancy Stolen Sight+Perfect Crime. UNTESTED.
Then: python3 research_engine.py export
"""
import json
from collections import deque
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
P=ROOT/'data/knowledge.json'
k=json.loads(P.read_text(encoding='utf-8'))
REP={'Whirling Blades':'Ethereal Knives','Retreat II':'Retreat I','Excision':'Jagged Edge','Mana Leech':'Viper Strike'}
for name,rep in REP.items():
    if name not in k['gemIcons'] and rep in k['gemIcons']:
        e=k['gemIcons'][rep]
        k['gemIcons'][name]={'iconUrl':e['iconUrl'],'iconSource':e['iconSource']+f' (representative; {name} icon not in site set yet)'}
GI=k['gemIcons']
def icon(name):
    e=GI[name]; return {'iconUrl':e['iconUrl'],'iconSource':e['iconSource']}
def load_tree():
    payload=""
    for i in range(1,40):
        f=ROOT/"assets"/f"tree-{i}.js"
        if not f.exists(): break
        payload+=json.loads(f.read_text(encoding="utf-8").split(".push(",1)[1].rstrip(");\n"))
    return json.loads(payload)
def build_tree():
    tree=load_tree(); N=tree["nodes"]; var=tree.get("variants",{}).get("Shadow",{})
    adj=[[] for _ in N]
    for a,b in tree["edges"]: adj[a].append(b); adj[b].append(a)
    by_id={n[0]:i for i,n in enumerate(N)}
    root=next(i for i,n in enumerate(N) if n[3]==4 and 4 in n[7])
    def allowed(j): return N[j][6]<0 and N[j][3] not in (4,5,6,8)
    def path(alloc,target):
        if target in alloc: return []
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
    def vname(i):
        v=var.get(str(N[i][0])); return v[0] if v else N[i][4]
    def vstats(i):
        v=var.get(str(N[i][0])); return v[1] if v else N[i][5]
    core=[
     (37742,"Shuriken: +2 max Impales, 25% surpassing chance extract additional Impale (Viper boss)"),
     (63365,"Lasting Anguish: 25% surpassing extract additional Impale, regen reduction per extracted"),
     (31755,"Vivisection: +5 maximum Impales on targets (Whirling stack ceiling)"),
     (36479,"Weak Points: damage after extracting/inflicting Impale"),
     (41601,"Festering Wounds: poison duration + magnitude per Impale on target"),
     (42959,"Low Tolerance: 60% poison magnitude vs not-poisoned (first Viper stab)"),
     (6088,"First Sting: poison chance/magnitude vs not-poisoned"),
     (63431,"Leeching Toxins: poison magnitude + life on killing poisoned enemy"),
     (34168,"Assassinate (Shadow variant): crit vs Low Life, mana on crit kill"),
     (49220,"Nimble Hands (Shadow variant): skill speed + Dex/Int"),
     (62001,"Sharpened Storm: dagger skills chance double projectiles (Whirling clear; GPU test)"),
     (41210,"Ricochet: projectile damage + terrain chain chance (Whirling knives)"),
     (38479,"Close Confines: pierce chance enemies within 3m (spin-through packs)"),
     (32721,"Distracted Target: damage vs Blinded + Ambushing damage (Shroud/Viper)"),
     (38459,"Disorientation: blind effect + damage vs Blinded"),
     (62984,"Mindful Awareness (Shadow variant): evasion + ES"),
     (34324,"Spectral Ward: ES from body-armour evasion"),
     (55193,"Subterfuge Mask: evasion from helmet ES"),
     (13457,"Shadow Dancing: ES recharge + evasion when hit"),
     (51707,"Enhanced Reflexes: evasion/deflection/Dexterity"),
    ]
    alloc,aset,targets=[],set(),[]
    def add_path(tid):
        p=path(aset,by_id[tid]); assert p is not None,f"no path {tid}"
        for x in p:
            if x not in aset: alloc.append(x); aset.add(x)
    for tid,why in core:
        before=len(alloc)
        p=path(aset,by_id[tid])
        if p is None or before+len(p)>108:
            continue
        add_path(tid)
        targets.append({"name":vname(by_id[tid]),"id":tid,"role":"core","why":why})
    core_points=len(alloc)
    bad=["minion","bow","crossbow","sword","trap","totem","companion","slam","mace","axe","staff","wand","sceptre","shield","grenade","banner","war cry","warcry","herald","curse","spell damage","quarterstaff","spear","talisman","brand"]
    def score(i):
        s=(vname(i)+" "+vstats(i)).lower()
        if any(b in s for b in bad): return -99
        sc=0
        for kw,w in [("impale",5),("poison",4),("projectile",3),("dagger",3),("evasion",3),("energy shield",3),("blind",3),("critical",2),("attack damage",2),("attack speed",2),("movement speed",2),("maximum life",2),("dexterity",1),("intelligence",1),("resistance",1),("mana",1),("deflection",2),("accuracy",1),("physical damage",2),("chaos damage",2),("ambush",2),("shade",2),("darkness",1)]:
            if kw in s: sc+=w
        if N[i][3]==1: sc+=2
        if N[i][3]==2: sc-=50
        if N[i][3]==7: sc+=1
        return sc
    while len(alloc)<123:
        frontier=set()
        for x in [root]+alloc:
            for nb in adj[x]:
                if nb not in aset and allowed(nb): frontier.add(nb)
        cand=sorted(frontier,key=lambda i:-score(i))
        assert cand and score(cand[0])>-50,"tree fill stuck"
        pick=cand[0]; alloc.append(pick); aset.add(pick)
    node_ids=[N[i][0] for i in alloc]
    variant_allocated=[nid for nid in node_ids if str(nid) in var]
    return {"class":"Shadow","ascendancy":"Shadow2","ascendancyName":"Infiltrator",
      "nodeIds":node_ids,"coreNodeIds":node_ids[:core_points],"corePoints":core_points,
      "ascendancyNodeIds":[4991,29322,36668,58418,1894,27091,60377,1226],
      "ascendancyTargets":[
        {"name":"Target: Maligaro's Workshop","id":29322,"why":"Maligaro's Workshop: Spectral Impales, chaos extraction inflicts Neurotoxin (Act 2 trial)"},
        {"name":"Expert Planning","id":58418,"why":"Expert Planning: +1 cooldown use, 30% cooldown recovery (Shroud escape twice)"},
        {"name":"Stolen Sight","id":27091,"why":"Stolen Sight: Blinded enemies reduced crit; accuracy/evasion/crit while blinded enemy in Presence"},
        {"name":"Perfect Crime","id":1226,"why":"Perfect Crime: Scapegoat Shade takes 20% hit damage before you (defence, automatic)"}],
      "targets":targets,
      "stages":{"leveling":node_ids[:40],"earlyMaps":node_ids[:85],"core":node_ids[:core_points],"endgame":node_ids},
      "basis":"derived-from-priorities","confidence":"medium",
      "source":"Derived 2026-12-27: BFS Shadow start on GGG tree 1.0.0 (game 1.0.1), impale/poison/projectile/evasion-ES/blind core, Shadow-variant names/stats used for targets+fill. Variant nodes allocated: %d (rendered names checked in audit). Untested."%len(variant_allocated),
      "points":123,"ascendancyPoints":8,
      "gaps":["Tree derived for untested original design; verify Shadow-variant notable names/tooltips in game before respec.",
              "No Eclipse/Shade-limit/Darkness stacking targets by design: relax cut, boss is impale-extract poison not Eclipse burst."]}
TREE=build_tree()
print("tree",TREE["points"],"core",TREE["corePoints"],[t["name"] for t in TREE["targets"]])
SOURCES=[
 {"creator":"WGE Dagger Infiltrator 1.0.1 (updated Dec 26 2026)","title":"Whirling Blades/Viper Strike links, Maligaro first, no uniques to T16 claim","url":"https://worstguidesever.com/poe2-shadow-dagger-infiltrator-build/"},
 {"creator":"9SKY Viper Strike Whirling Blades Infiltrator (Dec 2026)","title":"Impale store/extract math, Viper supports, boss rounds","url":"https://ninthskygames.com/en/poe2/guides/viper-strike-whirling-blades-infiltrator"},
 {"creator":"WGE Shadow Class Guide 1.0.1 (Dec 2026)","title":"Assassin vs Infiltrator, trap vs dagger costs, 1.0.1 trap limit","url":"https://worstguidesever.com/poe2-shadow-class-guide/"},
 {"creator":"Mobalytics Ultimate 1-Button Trapper (updated Dec 13 2026)","title":"Weaver trap candidate rejected: boss extras, curse aura, cost","url":"https://mobalytics.gg/poe-2/profile/worthy-dagger-63bfww/builds/be9526a5-828d-485b-832c-4bc74d3d8983"},
 {"creator":"PoExile Sihan four-trap Infiltrator (Dec 24 2026)","title":"80 Divine fire trap version GPU/cost rejection evidence","url":"https://poexile.com/news/2026-12-24-sihan-four-traps-one-button/"},
 {"creator":"GGG 1.0.1 patch notes via PoECaddy (Dec 23 2026)","title":"Cobra Lash rework, trap changes, Shadow Extraction buff","url":"https://poecaddy.com/patch-notes/1-0-1"},
 {"creator":"Mobalytics database daggers (crawled Dec 26 2026)","title":"Unique daggers Seske/Viper's Pledge/Belmund reqs and stats","url":"https://mobalytics.gg/poe-2/database/daggers"},
]
def gl(skill,supports,notes): return {"skill":skill,"supports":supports,"notes":notes,**icon(skill)}
BUILD={
 "id":"knife-cyclone-infiltrator","name":"Knife Cyclone Infiltrator (Original)",
 "class":"Shadow","ascendancy":"Infiltrator","tier":"A","difficulty":"Easy","budget":"Low",
 "mapping":5,"bossing":4,"mainSkill":"Whirling Blades",
 "creator":"ORIGINAL custom design by Muse for Jack (2026-12-27) — untested, like Soul Bank Lich / Plague Bank",
 "kind":"ai-analysis","confidence":"medium","version":"1.0.1",
 "summary":"ORIGINAL Shadow for Jack, UNTESTED, fresh Shadow -> Infiltrator. MAX 3 actives SPIN-STAB-SHROUD: 1 Whirling Blades level 22 spin through pack (20 knives, 27 dual wield, every hit Impales 200% more magnitude, movement IS clear), 2 Viper Strike boss/tanky rare only (extracts Impales into one huge poison, 120% more poison magnitude), 3 Shroud dodge/move/stealth. NO Blade Vortex, NO Eclipse, NO Despair/curse, NO Herald, no weapon-set sequence, no flask skill. Auras always ON Jagged Edge + Wind Dancer + Ghost Dance = 90 Spirit (campaign 100). Maligaro's Workshop spectral impale chaos explosions automatic. Derived scores Jack four rules: fast map 9/10, fast boss 8/10, relax 9/10, GPU-safe 6/10 GTX 1660 SUPER (knife projectiles + fork are effect load — weakest score, explicit tradeoff, drop Fork checkpoint if hot). Boss: spin 2-3x stack impales, stab extract, repeat — short setup seconds, not Lich ramp, not Radiance instant-delete.",
 "strengths":[
  "3 buttons: SPIN packs, STAB boss, SHROUD escape. Nothing to remember, no sequence",
  "Fast map: Whirling Blades is movement + area kill in one press, knives ricochet/fork pack coverage",
  "Fast boss: impales store damage, Viper extracts into giant poison; guides report boss rounds, no long ramp",
  "No required uniques (WGE: beach to T16 rare-only claim); dual dagger rare ladder cheap start",
  "Defensive ascendancy: Stolen Sight blind + Perfect Crime Shade absorbs 20% hits, automatic"],
 "weaknesses":[
  "UNTESTED original cut: meta adds Blade Vortex/Eclipse/Despair for boss; ours trades ceiling for relax, boss score derived",
  "GPU weakest score 6/10: 27 knives + Fork + ricochet + chaos explosions every spin; measure temp/FPS, Fork-drop checkpoint",
  "Melee spin range: you travel through packs, evasion/ES defence, boss slams must Shroud/dodge",
  "Levels 1-21 pre-Whirling: Viper + Ethereal Knives leveling, identity starts 22",
  "Dual daggers upgraded every 5-10 levels; physical damage + crit + attack speed all matter",
  "Mana: Whirling cost scales, mana leech/regen checkpoint"],
 "skills":["Whirling Blades","Viper Strike","Shroud","Jagged Edge","Wind Dancer","Ghost Dance","Ethereal Knives"],
 "supports":"Whirling Blades: Ricochet II, Fork, Brutality II, Rapid Attacks II, Retreat II. Viper Strike: Deadly Poison II, Excision, Swift Affliction II, Close Combat II, Heavy Swing. Shroud: Conceal, Cooldown Recovery II, Efficiency II. Auras Jagged Edge 30 + Wind Dancer 30 + Ghost Dance 30 = 90 Spirit. NO Herald/curse/Eclipse/Blade Vortex.",
 "gear":[
  "Two rare daggers physical damage + crit + attack speed; base ladder Glass Shank 1 -> Phantom Kris 49 -> Honed 72/Spectral 76/Ornate 77; Cinquedea 61 extract +1 option",
  "Seske's Spoon req 5 leveling option; Belmund's Bane req 61 endgame option (hits impale 5x)",
  "Evasion/ES hybrid rares life/resistances, 30-35% MS boots, +melee gloves/amulet endgame",
  "Plaguefinger req 4 poison leveling option, Snakebite req 33 +1 poison option; mana leech ring/gloves"],
 "passive":"Derived tree 123/123 Shadow start: impale extract/max, poison magnitude, projectile, blind, evasion/ES. Ascendancy Maligaro's Workshop -> Expert Planning -> Stolen Sight -> Perfect Crime. No Eclipse/Darkness stacking by design.",
 "sources":[s["url"] for s in SOURCES],
 "verification":"ORIGINAL design 2026-12-27. Mechanics verified 1.0.1 sources: Whirling tier7 level22 dagger 20 knives/27 dual, impale 200% more magnitude; Viper tier1 poison 120% more magnitude dual-wield +1 poison; Maligaro spectral impale chaos extraction; ascendancy node text from GGG tree data; support links from WGE/9SKY guides. Combination cut UNTESTED, scores derived, no DPS/temp claimed.",
 "progression":{"kind":"ai-analysis","note":"ORIGINAL untested. Fresh Shadow. Identity Whirling 22, Maligaro Act2 trial, complete relax loop maps.",
  "leveling":["1-21 Viper Strike + Ethereal Knives impale, Shroud move, dual daggers, Seske's Spoon option req5.",
              "22 Whirling Blades main button. Act2 trial Maligaro's Workshop. Jagged/Wind/Ghost auras as Spirit allows to 90.",
              "Act3 Expert Planning, 3rd Stolen Sight, 4th Perfect Crime. Dagger bases 27/33/45/49."],
  "earlyMaps":["Cap resistances, evasion/ES hybrid, mana sustain test, GPU temp/FPS dense maps.",
               "Boss test spin-stab rounds + deaths; Fork drop if GPU hot."],
  "endgame":["Honed/Spectral/Ornate or Belmund/Cinquedea daggers, +melee gloves/amulet, 5-links, jewels.",
             "Fail checkpoints: fallback meta Infiltrator add Blade Vortex/Eclipse, or Shadow Solo Leveling Assassin respec ascendancy."]},
 "detail":{"basis":"original-derived","confidence":"medium",
  "verification":"ORIGINAL Muse design for Jack 2026-12-27, UNTESTED. Mechanics sourced; cut combination, ascendancy defence order, tree, scores derived. Four-rule scores map 9 boss 8 relax 9 GPU 6 derived estimates.",
  "sources":SOURCES,
  "leveling":[
   "Levels 1-5: Viper Strike (tier1) + Shroud, dual Glass Shank daggers from start/vendor. Seske's Spoon Crone Knife req5 option if cheap. Plaguefinger gloves req4 poison option.",
   "Levels 6-21: Ethereal Knives impale helper + Viper extract boss/rare, Shroud pack to pack. Dagger bases Crone 5, Simple 10, Skinning 16. Wind Dancer 30 Spirit after Act1 skull. This stage is leveling only, extra button retires at 22.",
   "Level 22: Whirling Blades (tier7, 24 Dex/24 Int at gem7) becomes ONLY pack button. Ethereal Knives retire. Act2 trial: Target Maligaro's Workshop first — spectral impale chaos explosions automatic.",
   "Levels 23-40: Jagged Edge 30 Spirit + Ghost Dance 30 as skulls allow (90 total with Wind). Engraved Knife 27, Obsidian 33, Snakebite gloves req33 option. Act3 trial Expert Planning (Shroud +1 use).",
   "Levels 41-65: Mail Breaker 45, Phantom Kris 49 bases. Greater Jeweller's Whirling first, Viper second. 3rd trial Stolen Sight. NO Blade Vortex 41, NO Eclipse 52 by design — relax cut.",
   "Maps: Perfect Jeweller's area65+ Whirling/Viper 5-links. 4th trial Perfect Crime. Cap elemental 75%, chaos 30-40%+. GPU/boss/mana checkpoints before Divine spends."],
  "ascendancyOrder":[
   "Target: Maligaro's Workshop (Act2 trial: Impales Spectral, chaos extraction inflicts Neurotoxin)",
   "Expert Planning (Act3 trial: +1 cooldown use + 30% recovery — Shroud escape twice)",
   "Stolen Sight (3rd trial: Blinded enemies 30% reduced crit; accuracy/evasion/crit with blinded enemy in Presence)",
   "Perfect Crime (4th trial: Scapegoat Shade, 20% hit damage taken from nearest Shade life)"],
  "passivePriorities":[
   "Impale: Shuriken + Lasting Anguish extract extra, Vivisection +5 max, Weak Points",
   "Poison: Low Tolerance first-stab, First Sting, Leeching Toxins, Festering Wounds",
   "Projectile: Ricochet, Close Confines pierce, Sharpened Storm double-projectile chance (GPU test)",
   "Blind nodes on fill path feeding Stolen Sight (verify allocated names in planner)",
   "Defence evasion/ES scored fill + Assassinate/Nimble Hands Shadow variants (core list in Passives tab is allocated truth)",
   "NOT Eclipse/Darkness/Shade-limit, NOT trap, NOT curse/mark nodes by design"],
  "keyUniques":[
   "NO required uniques: rare dual daggers carry build (WGE beach-to-T16 claim, guide assertion)",
   "Seske's Spoon — Crone Knife req5: crit/ambush crit, mana on crit kill. Leveling only, replace rare by 33-49",
   "Plaguefinger — gloves req4: 20-30% poison on hit, all hit damage contributes poison, cannot elemental ailment. Leveling poison enabler, no life/res",
   "Snakebite — gloves req33: poison chance, targets +1 poison. Boss option if resistances allow",
   "Belmund's Bane — Winged Dagger req61: 200-300% phys, hits impale 5 times, chain implicit. Endgame option, slow APS, price check live",
   "Cinquedea base req61 rare: extract +1 impale implicit option for Viper set logic without weapon swap (derived)",
   "REJECTED: Coward's Legacy (Despair curse management), Weaver trap uniques/cost, Eclipse gear (Glory), Herald setups (GPU)"],
  "rotation":[
   "Packs: Whirling Blades spin through centre to next pack. One button. Shroud only if surrounded/stuck.",
   "Tanky rare: spin through it, Viper Strike stab, spin again if alive.",
   "Boss: spin across boss 2-3 times stack impales, Viper Strike extract giant poison, Shroud dodge telegraph, repeat spin-stab."],
  "defenses":[
   "Wind Dancer 30 Spirit evasion stages + knockback; Ghost Dance 30 ES shrouds from evasion; Jagged Edge 30 impale payoff aura. Total 90/100 campaign Spirit",
   "Stolen Sight blind defence + Perfect Crime Shade absorbs 20% hits automatic",
   "Evasion/ES hybrid + life, elemental cap 75%, chaos 30-40%+; evasion/ES hybrid gear",
   "Warning melee spin: boss slams/ground effects Shroud out, do not spin in place on telegraph"],
  "budgetUpgrades":[
   "1. Dual rare daggers every 5-10 levels physical/crit/attack speed (damage is impale store)",
   "2. MS boots + life/resistance hybrid rares cap resistances",
   "3. Mana leech/regen ring or gloves if spin starves",
   "4. +melee gloves/amulet, jewels impale/poison/life",
   "5. Belmund's Bane / endgame dagger pair only after checkpoints pass"],
  "endgameScaling":[
   "Derived four scores: fast map 9/10, fast boss 8/10, relax 9/10, GPU-safe 6/10. No DPS claimed",
   "Whirling scaling: dagger physical hit x impale magnitude (200% more gem) x knives hitting; Fork/Ricochet coverage",
   "Viper scaling: extracted impale stored damage inside hit x poison magnitude (120% more gem, Deadly Poison II, Low Tolerance first stab)",
   "Ceiling honest below meta Blade Vortex/Eclipse/Despair version; relax trade explicit. Guide boss one-shot claims are meta version, not this cut"],
  "mappingTips":[
   "Spin THROUGH pack centre toward next pack, never stop inside pack; knives spiral behind you",
   "Fork/Ricochet clear stragglers; pack needing second spin = dagger upgrade checkpoint",
   "Shroud is escape, not rotation: save for surround/telegraph, Expert Planning gives second use",
   "GPU: knives+fork+chaos explosions load; if hot drop Fork first (test clear loss), 60 FPS cap"],
  "bossingTips":[
   "Spin across boss 2-3 times first (impale stack), then ONE Viper stab extracts — do not stab empty",
   "First Viper on unpoisoned boss gets Low Tolerance +60% magnitude; repeat spin-stab after poison ticks",
   "Shroud dodge telegraphs between rounds; Perfect Crime Shade absorbs chip hits",
   "Boss kill shape: seconds setup per round, poison melt between — fast, not instant-delete"],
  "gaps":[
   "UNTESTED original cut: meta Infiltrator uses Blade Vortex 41 + Eclipse 52 + Despair + weapon sets; removing them is Muse relax design, boss ceiling unmeasured. Scores derived estimates.",
   "GPU weakest 6/10 explicit: 27 knives dual wield + Fork split + Ricochet terrain chains + Maligaro chaos explosions. Expected heavier than Radiance/Lich, lighter than trap fire version/minion army — MEASURE temp/FPS GTX 1660 SUPER dense maps. Fork-drop fallback in guide.",
   "Candidate scoring four rules: Knife Cyclone map9 boss8 relax9 GPU6 chosen; Weaver Trap map9 boss8 relax7 GPU4 (80 Divine fire version, boss extras) rejected; Blade of Night Assassin map8 boss9 relax5 GPU7 rejected sequence (existing guide); Cobra Lash poison map8 boss6 relax7 GPU7 rejected ramp; Ice Shot-style bow Shadow map8 boss7 relax6 GPU6 rejected tree/ascendancy mismatch; EK/Blade Vortex map9 boss9 relax5 GPU4 rejected channel/projectiles.",
   "Support links sourced WGE/9SKY meta; Excision on Viper from 9SKY/Skycoach, distinct supports. Verify support compatibility/tooltips in game, esp Retreat II on Whirling and Heavy Swing mana.",
   "Ascendancy order defensive original: meta may take Grand Heist/Maligaro perfection; ours Stolen Sight+Perfect Crime relax defence, untested trade.",
   "Tree derived GGG 1.0.0 planner (game 1.0.1), Shadow-variant names used. Prices not claimed; check live trade. Whirling/Retreat/Excision icons representative labelled.",
   "FALLBACK: add Blade Vortex/Eclipse meta buttons if boss weak (same Shadow), or ascendancy respec Shadow Solo Leveling Assassin, or trap Infiltrator. Daggers/gear reusable."],
 }}
D=BUILD["detail"]
D["gemLinks"]=[
 gl("Whirling Blades",["Ricochet II","Fork","Brutality II","Rapid Attacks II","Retreat II"],
    "BUTTON 1 SPIN — map + movement. Tier7 level22 dagger, 20 knives (27 dual wield), impale on hit 200% more magnitude. Ricochet/Fork pack coverage (GPU load, drop Fork if hot), Brutality physical, Rapid trigger rate. Spin through pack to next pack."),
 gl("Viper Strike",["Deadly Poison II","Excision","Swift Affliction II","Close Combat II","Heavy Swing"],
    "BUTTON 2 STAB — boss/tanky rare only. Tier1 dagger poison 120% more magnitude, dual wield both hit +1 poison target. Excision extract +1 impale, Deadly Poison II magnitude. Stab only after Whirling stacked impales."),
 gl("Shroud",["Conceal","Cooldown Recovery II","Efficiency II"],
    "BUTTON 3 ESCAPE — dash stealth/shade, dodge telegraph/surround. Expert Planning +1 use. Not rotation button."),
 gl("Jagged Edge",[],"AURA ON 30 Spirit level10: impale extraction payoff physical damage. Never toggle."),
 gl("Wind Dancer",[],"AURA ON 30 Spirit: evasion stages/knockback, martial weapon dagger qualifies."),
 gl("Ghost Dance",[],"AURA ON 30 Spirit: ES shrouds from evasion, hybrid gear. Total Spirit 90."),
 gl("Ethereal Knives",["Brutality I","Retreat I"],"LEVELING 1-21 only impale helper, retire Whirling 22. Not endgame button."),
]
D["skillBar"]={"basis":"suggested","note":"SUGGESTED keybinds, not official. MAX 3 actives SPIN-STAB-SHROUD. Auras ON once. ORIGINAL untested.",
 "slots":[
  {"key":"RMB","skill":"Whirling Blades","use":"BUTTON 1 SPIN: packs+movement+boss impale stack.","stage":"Always"},
  {"key":"Q","skill":"Viper Strike","use":"BUTTON 2 STAB: boss/rare extract impales poison.","stage":"Boss"},
  {"key":"Space","skill":"Shroud","use":"BUTTON 3 ESCAPE: dodge/stealth/surround.","stage":"Movement"},
  {"key":"Ctrl+Q","skill":"Jagged Edge","use":"30 Spirit ON once.","stage":"Buff ON"},
  {"key":"Ctrl+E","skill":"Wind Dancer","use":"30 Spirit ON once.","stage":"Buff ON"},
  {"key":"Ctrl+R","skill":"Ghost Dance","use":"30 Spirit ON once. Total 90.","stage":"Buff ON"}],
 "rotation":["Packs: SPIN through pack to next pack.","Boss: SPIN 2-3x stack, STAB extract, SHROUD dodge, repeat."]}
def pick(o,when,t,gem,why,fs=None):
    r={"order":o,"when":when,"gemType":t,"pick":gem,"why":why}
    if fs: r["forSkill"]=fs
    return r
D["gemPickOrder"]=[
 pick(1,"Level 1","skill","Viper Strike","Tier1 main leveling stab poison."),
 pick(2,"Level 1","skill","Shroud","Escape/stealth from start."),
 pick(3,"Level 1","skill","Ethereal Knives","Leveling impale helper retire 22."),
 pick(4,"Level 10","spirit","Wind Dancer","30 Spirit Act1 skull evasion."),
 pick(5,"Level 10","spirit","Jagged Edge","30 Spirit impale payoff."),
 pick(6,"Level 10+","spirit","Ghost Dance","30 Spirit when 90 total skulls, ES shrouds."),
 pick(7,"Level 22","skill","Whirling Blades","Tier7 SPIN main button identity."),
 pick(8,"Area 25+","jeweller","Lesser Jeweller's Orb (3rd support)","Whirling first, Viper second.","Whirling Blades"),
 pick(9,"Area 33+","support","Ricochet II","Knife terrain chain clear.","Whirling Blades"),
 pick(10,"Area 33+","support","Fork","Pack coverage; GPU drop checkpoint.","Whirling Blades"),
 pick(11,"Area 33+","support","Brutality II","Physical impale store.","Whirling Blades"),
 pick(12,"Area 45+","support","Deadly Poison II","Viper poison magnitude boss.","Viper Strike"),
 pick(13,"Area 45+","support","Excision","Extract +1 impale stab.","Viper Strike"),
 pick(14,"Area 45+","jeweller","Greater Jeweller's Orb (4th support)","Whirling then Viper.","Whirling Blades"),
 pick(15,"Area 45+","support","Rapid Attacks II","Spin rate impale stack speed.","Whirling Blades"),
 pick(16,"Area 45+","support","Swift Affliction II","Poison faster boss melt.","Viper Strike"),
 pick(17,"Area 65+","jeweller","Perfect Jeweller's Orb (5th support)","Whirling/Viper 5-links.","Viper Strike"),
 pick(18,"Area 65+","support","Retreat II","Whirling projectile speed/position.","Whirling Blades"),
]
D["gemPickOrderBasis"]="derived"; D["gemPickOrderConfidence"]="medium"
D["gemPickOrderGaps"]=["Original cut pick order derived from WGE/9SKY links; untested."]
D["gemLevelGuide"]=[
 {"skill":"Whirling Blades","priority":"1 main","action":"Level first","target":"20","requirement":"Tier7 level22 dagger Dex/Int","quality":"Later","why":"Spin clear impale store."},
 {"skill":"Viper Strike","priority":"1 boss","action":"Level second","target":"20","requirement":"Tier1 dagger","quality":"20% poison magnitude later","why":"Extract stab poison."},
 {"skill":"Shroud","priority":"escape","action":"Low level ok mana","target":"As attributes allow","requirement":"Level1","quality":"Later","why":"Dodge only."},
 {"skill":"Jagged Edge","priority":"spirit","action":"Level as allow","target":"20","requirement":"30 Spirit level10","quality":"Later","why":"Impale payoff."},
 {"skill":"Wind Dancer","priority":"spirit","action":"Level Dex allow","target":"20","requirement":"30 Spirit","quality":"Later","why":"Evasion."},
 {"skill":"Ghost Dance","priority":"spirit","action":"Level Dex/Int allow","target":"As allow","requirement":"30 Spirit","quality":"Later","why":"ES shrouds."},
 {"skill":"Ethereal Knives","priority":"leveling","action":"Retire 22","target":"Retire","requirement":"Level1","quality":"None","why":"Early impale."},
]
D["gemLevelNote"]="Whirling/Viper levels first. Auras attribute-gated. Shroud low if mana tight. Gems max 20 before +levels."
def gear(slot,pri,bud,end,icn): return {"slot":slot,"priorities":pri,"budgetOption":bud,"endgameOption":end,**icon(icn)}
D["gearBySlot"]=[
 gear("Weapon 1 — Dagger","physical damage, crit chance/damage, attack speed, +melee levels",
  "Base ladder Glass1 Crone5 Simple10 Skinning16 Engraved27 Obsidian33 Mail45 Phantom49; upgrade 5-10 levels, phys+crit min derived",
  "Honed72/Spectral76/Ornate77 rare phys/crit/AS/+melee, or Belmund's Bane req61 impale5x option","Phantom Kris"),
 gear("Weapon 2 — Dagger","physical, crit, attack speed, extract impale implicit option",
  "Second dagger same ladder never lag 10+ levels; Seske req5 leveling option",
  "Cinquedea61 extract+1 rare or second Honed/Spectral/Ornate; dual wield 27 knives","Glass Shank"),
 gear("Helmet — Tiara/Greathelm","evasion/ES, life, resistances, crit",
  "Goldrim req10 resistance stopgap or life/res rare derived floors",
  "High ES tiara Subterfuge Mask evasion trick, life/res/crit","Imperial Greathelm"),
 gear("Body Armour — Assassin Garb","evasion/ES, life, resistances, Spirit spare",
  "Hybrid rare life 60%+ total res derived",
  "Assassin Garb req73/Falconer75 high eva/ES life/res","Assassin Garb"),
 gear("Gloves — Commander Gauntlets","+melee levels, flat phys, life/res, attack speed, mana leech",
  "Plaguefinger req4 poison leveling or flat phys rare; Snakebite33 option",
  "Commander +2 melee, AS, life/res, mana leech if needed","Commander Gauntlets"),
 gear("Boots — Daggerfoot Shoes","30-35% MS, life, resistances, eva/ES",
  "15-25% MS rare life/res never drop MS",
  "30-35% MS Daggerfoot style life/res60% total chaos","Daggerfoot Shoes"),
 gear("Amulet — Lapis/Solar Amulet","+melee levels, crit damage, life/res, Dex/Int",
  "Attribute/res rare fix gems/daggers",
  "+3 melee crit damage life/res; +2 mapping floor derived","Topaz Ring"),
 gear("Ring 1 — Ruby Ring","flat phys, life, fire/chaos res, mana leech",
  "Flat phys+res rare derived, mana leech one ring",
  "Double flat phys life/res40% total chaos","Ruby Ring"),
 gear("Ring 2 — Prismatic Ring","flat phys, life, cold/lightning/chaos res, attributes",
  "Res/attribute rare derived floors",
  "Flat phys life/res/chaos optimised","Prismatic Ring"),
 gear("Belt — Plate Belt","life, resistances, charm slots",
  "Life/res rare; Ryslatha req31 damage option no res",
  "Life/res/chaos charm belt; no Coward curse by design","Plate Belt"),
 gear("Jewels","impale/poison magnitude, life, crit damage, movement",
  "Cheap life/damage jewels sockets behind core notables",
  "Emerald poison magnitude / Sapphire dagger damage jewels compare price","Topaz Ring"),
 gear("Flask / Charms","life/mana flask, ailment charms, no flask skill",
  "Mana flask until leech test passes",
  "Life flask + freeze/stun/chaos charms by mods","Studded Vest"),
]
D["gearProgression"]={"basis":"derived stages + verified reqs","note":"ORIGINAL untested. Daggers damage, no required uniques, minimums derived floors, check live prices.",
 "stages":[
  {"stage":"Stage 1 · Levels 1-21","levels":"1-21","note":"Viper/EK leveling, dual daggers.","rows":[
    {"slot":"Weapons","name":"Glass Shank -> Skinning Knife rares x2","req":"1-16","minStats":"Phys+crit, upgrade 5-10 levels",**icon("Glass Shank")},
    {"slot":"Gloves","name":"Plaguefinger option","req":"4","minStats":"Poison chance enabler, no life/res downside",**icon("Commander Gauntlets")},
    {"slot":"Boots","name":"MS rare boots","req":"Drop","minStats":"15%+ MS life/res derived",**icon("Daggerfoot Shoes")}]},
  {"stage":"Stage 2 · Levels 22-49","levels":"22-49","note":"Whirling identity, Maligaro, auras 90.","rows":[
    {"slot":"Weapons","name":"Engraved27 Obsidian33 Mail45 Phantom49 rares","req":"27-49","minStats":"Phys/crit/AS both daggers",**icon("Phantom Kris")},
    {"slot":"Body/Helmet","name":"Eva/ES hybrid rares","req":"Drop","minStats":"Life cap elemental derived",**icon("Assassin Garb")},
    {"slot":"Rings","name":"Flat phys + res + mana leech rares","req":"Drop","minStats":"Mana sustain test",**icon("Ruby Ring")}]},
  {"stage":"Stage 3 · Maps/endgame","levels":"50+","note":"Checkpoints before Divine.","rows":[
    {"slot":"Weapons","name":"Honed72 Spectral76 Ornate77 / Belmund61","req":"61-77","minStats":"Phys/crit/AS/+melee max",**icon("Phantom Kris")},
    {"slot":"Gloves/Amulet","name":"+melee levels rares","req":"ilvl41+ gloves +2","minStats":"+2 gloves, +2-3 amulet derived",**icon("Commander Gauntlets")},
    {"slot":"Boots","name":"Daggerfoot 30-35% MS rare","req":"Drop","minStats":"Life/res/chaos",**icon("Daggerfoot Shoes")}]}],
 "warnings":["Both daggers matter dual wield knives/poison","GPU Fork drop checkpoint","No Coward curse/Eclipse gear by design","Mana leech test before maps"]}
def row(o,slot,name,req,status,mins,why,down,icn,price="Check live trade"):
    return {"order":o,"slot":slot,"name":name,"req":req,"status":status,"minStats":mins,"why":why,"downside":down,**icon(icn),"price":price}
D["endgameGearGuide"]={"title":"Knife Cyclone gear — buy order (one recommended per slot)",
 "note":"ORIGINAL untested, no required uniques, minimums derived floors, check live prices.",
 "current":"Jack checkpoint: fresh Shadow level1. Identity Whirling22 + Maligaro Act2. Test pack/boss/GPU/mana/deaths before Divine.",
 "targets":["Pack 1 spin","Boss spin-stab rounds fast","GPU temp/FPS measured","Elemental 75% chaos30-40%","Spirit90 auras on"],
 "rows":[
  row(1,"Weapon 1","Rare dagger ladder -> Honed/Spectral/Ornate","1-77 bases","CORE","Phys/crit/AS upgrade 5-10 levels","Impale store damage","Both daggers cost","Phantom Kris"),
  row(2,"Weapon 2","Rare dagger #2 / Cinquedea61 extract","1-77","CORE","Phys/crit/AS, extract implicit option","27 knives dual wield","No shield","Glass Shank"),
  row(3,"Boots","Daggerfoot Shoes MS rare","Drop","Speed","30-35% MS endgame life/res","Map speed relax","MS premium","Daggerfoot Shoes"),
  row(4,"Body Armour","Assassin Garb eva/ES rare","73 base","Defence","Life/res hybrid","Ghost/Wind defence","Pure ES weak","Assassin Garb"),
  row(5,"Helmet","ES Tiara rare","61-80 bases","Defence","ES/life/res/crit","Evasion/ES defence","Int req","Imperial Greathelm"),
  row(6,"Gloves","Commander Gauntlets +2 melee","ilvl41+ +2","Damage","+2 melee AS life/res","All dagger skills up","Price check","Commander Gauntlets"),
  row(7,"Amulet","+melee crit amulet rare","Drop","Damage","+2 floor +3 endgame derived","Whirling/Viper levels","Attribute fix","Topaz Ring"),
  row(8,"Ring 1","Ruby Ring flat phys mana leech","Drop","Sustain","Flat phys life/res leech","Spin mana","Leech mod hunt","Ruby Ring"),
  row(9,"Ring 2","Prismatic Ring flat phys res","Drop","Defence","Flat phys life/res chaos","Caps","No unique needed","Prismatic Ring"),
  row(10,"Belt","Plate Belt life/res charms","Base25","Defence","Life/res/charm","No curse belt","Damage belt skip","Plate Belt"),
  row(11,"Jewels","Emerald/Sapphire impale poison life","Sockets","Scaling","Poison/dagger/life","Boss poison","Socket path cost","Topaz Ring"),
  row(12,"Flask / Charms","Life flask ailment charms","Tier","Defence","Life recovery charms","No flask skill","Mana flask early","Studded Vest")],
 "buyOrder":["1 Dual daggers ladder","2 MS boots + resistance rares","3 Mana leech sustain","4 +melee gloves/amulet jewels","5 Endgame dagger pair/Belmund after checkpoints"],
 "skip":["Blade Vortex/Eclipse gear relax cut","Coward's Legacy curse","Herald setups GPU","Trap weapon swap sequence"]}
def stage(name,levels,goal,gear_l,gems,tree,asc,campaign,rotation,extras,buy):
    return {"stage":name,"levels":levels,"goal":goal,"gear":gear_l,"gems":gems,"tree":tree,"ascendancy":asc,"campaign":campaign,"rotation":rotation,"extras":extras,"buyOrder":buy}
D["stepByStepGuide"]=[
 stage("Stage 1 · Levels 1-21","1-21","Viper/EK leveling to Whirling unlock.",
  ["Dual daggers ladder, MS boots, life/res rares."],["Viper+Shroud+EK, Wind30 Act1."],["Impale/poison/evasion core start."],"Act2 trial end stage Maligaro.",
  "Act1 skull Spirit.","Viper stab, EK impale rare/boss, Shroud move.","TEST dagger upgrade pace.","Daggers -> MS boots -> res rares."),
 stage("Stage 2 · Levels 22-49","22-49","SPIN identity, Maligaro explosions, auras 90.",
  ["Engraved/Obsidian/Mail/Phantom daggers, hybrid rares."],["Whirling main, Viper boss, Jagged+Ghost on."],["Shuriken/Lasting/Vivisection impale core."],"Maligaro -> Expert Planning.",
  "Skulls to 90 Spirit.","SPIN packs, SPIN-STAB boss, SHROUD dodge.","TEST 22/40 pack spin, boss rounds, GPU, mana.","Daggers -> caps -> mana leech."),
 stage("Stage 3 · Levels 50-65","50-65","Stolen Sight defence, 4-links, no Eclipse/Vortex.",
  ["Phantom+ daggers, +melee gloves option."],["Greater Jeweller Whirling/Viper."],["Blind/evasion-ES core complete."],"3rd trial Stolen Sight.",
  "Campaign finish resistances.","Same 3 buttons forever.","TEST maps entry deaths/GPU.","+melee -> jewels -> caps."),
 stage("Stage 4 · Maps/endgame","66+","Perfect Crime, 5-links, endgame daggers.",
  ["Honed/Spectral/Ornate or Belmund, +melee amulet."],["Perfect Jeweller Whirling/Viper."],["123/123 derived fill."],"4th Perfect Crime.",
  "Maps cap75 chaos30-40.","SPIN-STAB-SHROUD only.","TEST dense map GPU/boss/deaths vs Radiance feel. Fail fallback gaps.","Endgame daggers -> jewels/quality."),
]
D["stepByStepNote"]="ORIGINAL untested. Fresh Shadow, identity 22, checkpoints pass/fail."
D["gameplaySteps"]={
 "note":"SIMPLE HERO 3 BUTTONS SPIN-STAB-SHROUD. Four scores derived: fast map 9, fast boss 8, relax 9, GPU-safe 6/10 (weakest, knives/fork load, Fork-drop checkpoint). No Blade Vortex/Eclipse/curse/Herald/sequence. Boss spin stack seconds then stab extract poison, not instant-delete.",
 "play":[
  {"id":"pack","title":"Normal pack — SPIN only","tag":"Every pack Button1","skills":["Whirling Blades"],
   "steps":["Whirling Blades (RMB) spin through pack centre toward next pack.","27 knives impale, Maligaro chaos explosions automatic, Fork/Ricochet stragglers.","Keep spinning pack to pack, movement is damage.","Second spin needed often = dagger upgrade checkpoint."],"rule":"One button spin through, never stop inside pack."},
  {"id":"rare","title":"Tanky rare — SPIN, STAB","tag":"Rares Buttons1-2","skills":["Whirling Blades","Viper Strike"],
   "steps":["Spin through rare stack impales.","Viper Strike (Q) stab extract poison.","Spin again if alive."],"rule":"Stab only after spin stack."},
  {"id":"boss","title":"Boss — SPIN SPIN STAB","tag":"Boss Buttons1-2-3","skills":["Whirling Blades","Viper Strike","Shroud"],
   "steps":["Spin across boss 2-3 times stack impales.","Viper Strike stab extract all into giant poison.","Shroud (Space) dodge telegraph/surround.","Repeat spin-stab while poison ticks."],"rule":"Stack first, stab second, dodge telegraph."}],
 "rules":[
  {"mark":"✓","title":"TEST checkpoints pass/fail untested","items":["Level22 pack 1 spin? Level40 boss rounds/time?","Maps dense GPU temp/FPS GTX1660SUPER, Fork on vs off","Mana spin sustain, deaths 3 maps, resistance caps","FAIL two: add Blade Vortex/Eclipse meta or respec ascendancy fallback"]},
  {"mark":"!","title":"Danger","items":["Melee spin through packs evasion defence","Boss telegraph Shroud out","Daggers lag = impale store weak","Mana starve = leech/regen fix"]},
  {"mark":"GPU","title":"GPU-safe 6/10 weakest explicit","items":["27 knives+Fork+Ricochet+chaos explosions every spin","Drop Fork first if hot, measure clear loss","60FPS cap FSR shadows/bloom low","Retest endgame attack speed/projectiles"]}],
 "early":[
  {"band":"Levels 1-21","title":"Viper/EK leveling","tag":"Pre-identity","skills":["Viper Strike","Ethereal Knives","Shroud"],"press":["Stab packs.","EK rare/boss.","Shroud move."],"check":["Dual daggers","Wind30"]},
  {"band":"Level 22+","title":"SPIN identity","tag":"Unlock","skills":["Whirling Blades","Viper Strike"],"press":["Spin packs.","Spin-stab boss."],"check":["Maligaro trial","Auras90"]},
  {"band":"Maps","title":"SPIN-STAB-SHROUD","tag":"Complete","skills":["Whirling Blades","Viper Strike","Shroud"],"press":["Spin.","Stab boss.","Shroud dodge."],"check":["GPU test","Caps75"]}],
 "earlyNote":"ORIGINAL untested fresh Shadow identity22."}
D["treeAllocation"]=TREE
existing=[i for i,b in enumerate(k["builds"]) if b["id"]==BUILD["id"]]
if existing: k["builds"][existing[0]]=BUILD
else: k["builds"].append(BUILD)
for bid,cross in [
 ("shadow-solo-leveling-assassin"," Simpler ORIGINAL Shadow variant: Knife Cyclone Infiltrator (#/build/knife-cyclone-infiltrator) — SPIN-STAB-SHROUD 3 buttons, no Eclipse sequence, untested."),
 ("trap-infiltrator"," ORIGINAL dagger Infiltrator variant: Knife Cyclone Infiltrator (#/build/knife-cyclone-infiltrator) — Whirling/Viper 3 buttons, untested.")]:
    b=next((x for x in k["builds"] if x["id"]==bid),None)
    if b and "knife-cyclone-infiltrator" not in b["summary"]: b["summary"]+=cross
have={s["url"] for s in k["sources"]}
for s,use in [(SOURCES[0],"Whirling/Viper Infiltrator links for original Knife Cyclone design"),
              (SOURCES[1],"Impale extract math and Viper supports"),
              (SOURCES[4],"Trap candidate GPU/cost rejection evidence")]:
    if s["url"] not in have:
        k["sources"].append({"name":s["creator"]+" — "+s["title"],"type":"guide","url":s["url"],"use":use})
k["meta"]["detailResearch"]=(
 "29 builds with detailed guides (20 sourced, 5 partial, 4 original-derived), "
 "per-class gear guides for all 10 classes, plus detailed beginner, crafting, boss, farming, mechanics, item and skill guides. "
 "Shadow Solo Leveling Assassin #27, Plague Bank Pathfinder #28 added 2026-12-26. "
 "Knife Cyclone Infiltrator #29 added 2026-12-27 (ORIGINAL untested Shadow: Whirling Blades + Viper Strike + Shroud, max 3 actives, no Blade Vortex/Eclipse/curse/Herald; four scores map9 boss8 relax9 GPU6 derived).")
k["meta"]["researchedAt"]="2026-12-27"
P.write_text(json.dumps(k,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
print("builds",len(k["builds"]),"sources",len(k["sources"]),"gemIcons",len(k["gemIcons"]))
