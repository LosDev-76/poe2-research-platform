#!/usr/bin/env python3
"""Targeted treeAllocation for oil-grenade-gemling only.
Reuses build_recommended_trees logic without regenerating other builds."""
import json, re
from collections import deque
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
def load_tree():
    payload=""
    for i in range(1,40):
        f=ROOT/"assets"/f"tree-{i}.js"
        if not f.exists(): break
        payload+=json.loads(f.read_text(encoding="utf-8").split(".push(",1)[1].rstrip(");\n"))
    return json.loads(payload)
def main():
    tree=load_tree(); N=tree["nodes"]
    adj=[[] for _ in N]
    for a,b in tree["edges"]: adj[a].append(b); adj[b].append(a)
    by_name={}
    for i,n in enumerate(N):
        if n[3] in (1,2) and n[6]<0 and n[4]: by_name.setdefault(n[4],[]).append(i)
    names=sorted(by_name,key=len,reverse=True)
    cls_by_name={c["name"]:c for c in tree["classes"]}
    def start_for(cls):
        ci=cls_by_name[cls]["index"]; return next(i for i,n in enumerate(N) if n[3]==4 and ci in n[7])
    def path(allocated,root,target,allowed):
        prev={root:-1}; q=deque([root]+list(allocated))
        for s in allocated: prev.setdefault(s,-1)
        while q:
            cur=q.popleft()
            if cur==target:
                out=[]
                while cur!=-1 and cur not in allocated and cur!=root:
                    out.append(cur); cur=prev[cur]
                return out[::-1]
            for nb in adj[cur]:
                if nb not in prev and allowed(nb): prev[nb]=cur; q.append(nb)
        return None
    knowledge=json.loads((ROOT/"data/knowledge.json").read_text(encoding="utf-8"))
    b=next(x for x in knowledge["builds"] if x["id"]=="oil-grenade-gemling")
    det=b["detail"]; bullets=det.get("passivePriorities") or []
    text=" | ".join(bullets); claimed=[]; found=[]
    for nm in names:
        for m in re.finditer(r"(?<![A-Za-z])"+re.escape(nm)+r"(?![A-Za-z])",text):
            if any(m.start()<e and s<m.end() for s,e in claimed): continue
            claimed.append((m.start(),m.end()))
            why=next((x for x in bullets if nm in x),"")
            found.append((m.start(),nm,why)); break
    targets=[{"name":nm,"why":why[:160]} for _,nm,why in sorted(found)]
    root=start_for(b["class"]); allocated=set(); order=[]; taken=[]; remaining=list(targets); gaps=[]
    while remaining:
        best=None
        for t in remaining:
            for cand in by_name.get(t["name"],[]):
                p=[] if cand in allocated else path(allocated,root,cand,lambda j:N[j][6]<0 and N[j][3]!=6)
                if p is None: continue
                cost=len([x for x in p if x not in allocated])
                if best is None or cost<best[0]: best=(cost,t,cand,p)
        if best is None: break
        cost,t,cand,p=best; remaining.remove(t)
        if len(allocated)+cost>123:
            gaps.append(f"Target '{t['name']}' skipped: path would exceed 123 points."); continue
        for x in p:
            if x not in allocated: allocated.add(x); order.append(x)
        taken.append({**t,"id":N[cand][0],"role":"core"})
    # --- Full 123 expansion (Jack 2026-12-22): core stays first 69, extra
    # nodes appended so UI can hide/unhide them. Researched 2026-12-22:
    # poe.ninja Gemling Oil characters take Iron Reflexes; josiahyeet guide
    # (updated Dec 20) = life every slot, armour/evasion hybrid, armour
    # applies to elemental. Extra targets = that defence + grenade/fire
    # notables nearest the core path + jewel sockets. Still derived.
    core_ids=[N[i][0] for i in order]; core_targets=list(taken)
    EXTRA=[("Iron Reflexes","Keystone: evasion converts to armour (poe.ninja Gemlings)"),
      ("Incendiary","Flammability magnitude + damage vs burning"),
      ("Demolitionist","Extra fire per different grenade fired"),
      ("Volatile Grenades","Faster grenade detonation"),
      ("Repeating Explosives","Grenades can activate twice"),
      ("Stopping Power","Ignites deal damage faster"),
      ("Hard to Kill","Life regen + flask recovery (Belly sustain)"),
      ("Feel no Pain","Armour/evasion + stun threshold"),
      ("Backup Plan","Armour/evasion"),
      ("Relentless","Armour, life regen, Strength"),
      ("Knight of Tarcus","Armour also applies to elemental damage"),
      ("Heatproof","Armour also applies to fire damage"),
      ("Redblade Discipline","Armour also applies to fire, fire resistance"),
      ("Desperate Times","Life regen on low life + flask recovery"),
      ("In the Thick of It","Life regen while surrounded"),
      ("Exploit","Damage vs ailmented enemies"),
      ("Momentum","Ignore armour movement penalties"),
      ("Authority","Cooldown recovery + attack area"),
      ("Tempered Defences","Armour also applies to elemental damage"),
      ("Crystal Elixir","Elemental attack damage after flask")]
    for _ in range(2):  # nearest jewel sockets first (1-4 pts from core)
        best=None
        for cand in [i for i,n in enumerate(N) if n[3]==3 and n[6]<0 and i not in allocated]:
            p=path(allocated,root,cand,lambda j:N[j][6]<0 and N[j][3]!=6)
            if p is not None and (best is None or len(p)<best[0]): best=(len(p),cand,p)
        if best is None: break
        for x in best[2]:
            if x not in allocated: allocated.add(x); order.append(x)
        taken.append({"name":"Jewel Socket","why":"Life/fire/ignite jewel","id":N[best[1]][0],"role":"extra","note":"Extra beyond core: life/fire/ignite jewel"})
    for nm,why in EXTRA:
        if len(allocated)>=123: break
        best=None
        for cand in by_name.get(nm,[]):
            if cand in allocated: best=(0,cand,[]); break
            p=path(allocated,root,cand,lambda j:N[j][6]<0 and N[j][3]!=6)
            if p is not None and (best is None or len(p)<best[0]): best=(len(p),cand,p)
        if best is None or len(allocated)+best[0]>123: continue
        for x in best[2]:
            if x not in allocated: allocated.add(x); order.append(x)
        taken.append({"name":nm,"why":why,"id":N[best[1]][0],"role":"extra","note":why})
    # jewel sockets nearest the tree (guide: 1 socket, seeking more)
    while False:  # jewel sockets already taken above
        js=[i for i,n in enumerate(N) if n[3]==3 and n[6]<0 and i not in allocated]
        best=None
        for cand in js:
            p=path(allocated,root,cand,lambda j:N[j][6]<0 and N[j][3]!=6)
            if p is not None and (best is None or len(p)<best[0]): best=(len(p),cand,p)
        if best is None or len(allocated)+best[0]>123: break
        for x in best[2]:
            if x not in allocated: allocated.add(x); order.append(x)
        taken.append({"name":"Jewel Socket","why":"Life/fire/ignite jewel","id":N[best[1]][0],"role":"extra","note":"Extra beyond core: life/fire/ignite jewel"})
    # fill to exactly 123 with best adjacent smalls (life/armour/evasion/fire/attributes)
    def fill_score(i):
        s=(N[i][4]+" "+N[i][5]).lower(); v=0
        for pat,w in [(r"maximum life|life regeneration",5),(r"armour|evasion",4),
                      (r"fire|ignite|burning|elemental",4),(r"grenade|projectile|attack damage",3),
                      (r"strength|dexterity|intelligence",2),(r"critical|cold|lightning|poison|minion|energy shield",-9)]:
            if re.search(pat,s): v+=w
        return v
    while len(allocated)<123:
        frontier={nb for i in list(allocated)+[root] for nb in adj[i]
                  if nb not in allocated and nb!=root and N[nb][6]<0 and N[nb][3] not in (6,2)}
        if not frontier: break
        pick=max(frontier,key=lambda i:(fill_score(i),-i))
        allocated.add(pick); order.append(pick)
    asc=next(a for a in cls_by_name[b["class"]]["ascendancies"] if a["name"]==b["ascendancy"])
    ai=tree["ascIds"].index(asc["id"])
    aroot=next(i for i,n in enumerate(N) if n[3]==5 and n[6]==ai)
    a_alloc=set(); a_order=[]; a_taken=[]
    for entry in det.get("ascendancyOrder") or []:
        nm=re.split(r"\s*\(|\s+—\s+|\s+-\s+",entry)[0].strip()
        nm=re.sub(r"^\d+\.\s*","",nm)
        # Formative Years -> Blood of the Arena etc: try both sides
        parts=[x.strip() for x in nm.split("->")]
        cands=[]
        for part in parts:
            cands=[i for i,n in enumerate(N) if n[6]==ai and n[4] and (n[4]==part or part.startswith(n[4])) and N[i][3]!=5]
            if cands: nm=part; break
        if not cands:
            gaps.append(f"Ascendancy node '{nm}' not matched by name in official tree."); continue
        cands=[i for i in cands if N[i][0] not in {x["id"] for x in a_taken}]
        if not cands: continue
        cand=min(cands,key=lambda i:len(path(a_alloc,aroot,i,lambda j:N[j][6]==ai and N[j][3]!=6) or [9]*99))
        p=path(a_alloc,aroot,cand,lambda j:N[j][6]==ai and N[j][3]!=6)
        if p is None or len(a_alloc)+len([x for x in p if x not in a_alloc])>8:
            gaps.append(f"Ascendancy node '{nm}' skipped: over 8-point budget or unreachable."); continue
        for x in p:
            if x not in a_alloc: a_alloc.add(x); a_order.append(x)
        a_taken.append({"name":N[cand][4],"id":N[cand][0],"why":entry[:160]})
    ids=[N[i][0] for i in order]
    det["treeAllocation"]={"class":b["class"],"ascendancy":asc["id"],"ascendancyName":b["ascendancy"],
      "nodeIds":ids,"ascendancyNodeIds":[N[i][0] for i in a_order],"targets":taken,"ascendancyTargets":a_taken,
      "basis":"derived-from-priorities","confidence":"medium" if len(found)>=6 else "low",
      "source":"Core 69: Metaroad passive list notables. Full 123: core + derived extra (Iron Reflexes, life/armour-evasion, grenade/fire notables, jewel sockets) from poe.ninja Gemling Oil + josiahyeet guide Dec 20 2026; auto-pathed on GGG official tree 1.0.0. Not any author's exact tree. Use Core/Full toggle: clear core first, then unhide extra.",
      "points":len(ids),"corePoints":len(core_ids),"coreNodeIds":core_ids,
      "attributeNote":"Strength and Dexterity equal (Oil/Incendiary need both); Intelligence only for Tornado/curse requirements",
      "ascendancyPoints":len(a_order),
      "stages":{"core":core_ids,"leveling":ids[:40],"earlyMaps":ids[:80],"endgame":ids},"gaps":gaps}
    (ROOT/"data/knowledge.json").write_text(json.dumps(knowledge,indent=1,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"oil-grenade: {len(ids)}/123 pts, {len(taken)} targets {[t['name'] for t in taken]}, asc {len(a_order)}/8 {[t['name'] for t in a_taken]}, gaps {gaps}")
if __name__=="__main__": main()
