#!/usr/bin/env python3
"""Soul Bank supports audit fix (Jack 2026-12-25: site ED differed).

Mobalytics DEADRABB1T Lich updated Dec 21: Act 3 ED = Swift Affliction II,
Zenith II, Chain II; Act 4 adds Considered Casting. poe.ninja Lich endgame
adds Chaos Mastery (Chain III upgrade). Infernalist Acrimony/Deliberation ED
is a different ascendancy setup, not Lich default. Other links audited same
pass vs guide Act3/Act4 + poe.ninja. Idempotent, run after withering fix,
then python3 research_engine.py export
"""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
P=ROOT/"data"/"knowledge.json"
LINKS={
 "Essence Drain":(["Swift Affliction II","Zenith II","Chain II","Considered Casting","Chaos Mastery"],
  "MAIN SKILL level 6. Act 3 / level 39 (3 sockets): Swift Affliction II + Zenith II + Chain II (Mobalytics DEADRABB1T Dec 21). 4th socket Act 4: Considered Casting. 5th endgame: Chaos Mastery; upgrade Chain II to Chain III late. Zenith needs mana above 90% — if mana often empty, Chaos Mastery temporary instead. Boss swap option: Deliberation replaces Chain (nothing to chain). NOT Intense Agony/Controlled Destruction/Prolonged Duration default."),
 "Contagion":(["Unleash","Magnified Area II","Chaotic Freeze","Decay","Rapid Casting II"],
  "Cast FIRST pack, ED same enemy; death spreads ED/curses. Act 3: Unleash + Magnified Area II + Chaotic Freeze (guide Dec 21). Endgame Decay + Rapid Casting II. Magnified Area I early."),
 "Dark Effigy":(["Withering Touch","Urgent Totems II","Controlled Destruction","Concentrated Area"],
  "BOSS ONLY GPU rule, level 31. ONE totem default (mana/GPU). Guide Act3: Overabundance I + Urgent Totems I + Controlled Destruction; Soul Bank keeps x1, Withering Touch first. Overabundance optional second totem only after mana/GPU test."),
 "Despair":(["Heightened Curse","Decaying Hex","Efficiency II"],
  "Boss/tanky rares level 31. Heightened Curse + Decaying Hex guide order; Efficiency II endgame mana. Whispers delay warning."),
 "Blasphemy":(["Temporal Chains","Magnified Area II","Ritualistic Curse","Slow Potency"],
  "Act 3 60 Spirit aura. Temporal Chains inside; Magnified Area II + Ritualistic Curse guide, Slow Potency endgame extra socket. Withering returns 90+ Spirit."),
 "Soul Extraction":(["Swift Affliction II","Acrimony","Considered Casting","Burgeon II"],
  "Fallback boss channel only. Guide Act4 supports; Soulrend preferred relax/GPU."),
}
def main():
 k=json.loads(P.read_text()); k.setdefault("gemIcons",{})["Chain II"]=k["gemIcons"].get("Chain III",{"iconUrl":"https://www.poe2wiki.net/images/a/a5/Chain_I_inventory_icon.png","iconSource":"PoE2 Wiki file: Chain I inventory icon.png"}); b=next(x for x in k["builds"] if x["id"]=="soul-bank-lich"); d=b["detail"]
 for g in d["gemLinks"]:
  if g["skill"] in LINKS: g["supports"],g["notes"]=LINKS[g["skill"]]
 b["supports"]=("ED Act3: Swift Affliction II, Zenith II, Chain II (4th Considered Casting, 5th Chaos Mastery). "
  "Contagion: Unleash, Magnified Area II, Chaotic Freeze. Soulrend: Deliberation, Swift Affliction II, Acrimony, Chaos Mastery, Derange last. "
  "Dark Effigy x1: Withering Touch, Urgent Totems II, Controlled Destruction. Despair: Heightened Curse, Decaying Hex. "
  "Blasphemy: Temporal Chains, Magnified Area II, Ritualistic Curse, Slow Potency. Withering Presence: Prolonged Duration I, Clarity I.")
 # pick order rebuilt, no duplicates
 raw=[
  ("Level 1-4","skill","Contagion","Cast first pack; spreads ED death.",None),
  ("Level 6","skill","Essence Drain","Main DoT + Decay generator.",None),
  ("First supports","support","Swift Affliction I","ED support 1; upgrade II Act 3.","Essence Drain"),
  ("First supports","support","Chain I","ED chains pack; upgrade II Act 2-3.","Essence Drain"),
  ("Early support","support","Unleash","Contagion repeats.","Contagion"),
  ("Early support","support","Magnified Area I","Contagion spread; upgrade II.","Contagion"),
  ("Act 1 King in the Mists","spirit","Withering Presence","30 Spirit aura ON.","Withering Presence"),
  ("Support","support","Prolonged Duration I","Withering support; Clarity I next.","Withering Presence"),
  ("Act 2-3 tier 2/3","support","Zenith II","ED 3rd socket Act3; mana above 90%.","Essence Drain"),
  ("Act 2-3","support","Chain II","Replace Chain I.","Essence Drain"),
  ("Act 3","support","Chaotic Freeze","Contagion 3rd support guide.","Contagion"),
  ("Level 22","skill","Temporal Chains","Self-cast, later Blasphemy.",None),
  ("Level 31","skill","Dark Effigy","Boss totem x1.",None),
  ("Level 31","skill","Despair","Boss curse.",None),
  ("Support","support","Heightened Curse","Despair support 1.","Despair"),
  ("Support","support","Decaying Hex","Despair inflicts Decay.","Despair"),
  ("Act 3 Ignagduk","spirit","Blasphemy","Temporal Chains aura 60 Spirit.","Blasphemy"),
  ("Support","support","Magnified Area II","Blasphemy aura radius.","Blasphemy"),
  ("Support","support","Ritualistic Curse","Blasphemy curse area.","Blasphemy"),
  ("Level 33 staff","skill","Soulrend","Decay cash-out.",None),
  ("Support","support","Deliberation","Soulrend 1; also ED boss swap for Chain.","Soulrend"),
  ("Support","support","Acrimony","Soulrend 3.","Soulrend"),
  ("Jeweller priority","jeweller","Essence Drain sockets first","Lesser 3rd Zenith II, Greater 4th Considered, Perfect 5th Chaos Mastery.","Essence Drain"),
  ("Act 4 4th socket","support","Considered Casting","ED 4th socket.","Essence Drain"),
  ("Endgame 5th socket","support","Chaos Mastery","ED 5th + Soulrend 4th.","Essence Drain"),
  ("Late","support","Derange","Soulrend last, ES cost safe only.","Soulrend"),
 ]
 d["gemPickOrder"]=[{"order":i,"when":w,"gemType":t,"pick":p,"why":why,**({"forSkill":f} if f else {})} for i,(w,t,p,why,f) in enumerate(raw,1)]
 # gameplay/leveling check lines
 for e in d["gameplaySteps"]["early"]:
  e["check"]=[s.replace("Essence Drain supports: Swift Affliction I + Chain I. ED gem level is priority #1 forever.",
   "Essence Drain supports: Swift Affliction I + Chain I early; Act 3 Swift Affliction II + Zenith II + Chain II. ED gem level priority #1.")
   .replace("First Lesser Jeweller's Orb goes to Essence Drain only (3rd socket).",
   "First Lesser Jeweller's Orb Essence Drain 3rd socket = Zenith II (Swift Affliction II + Chain II already). Chaos Mastery is 5th endgame, not Act 3 default.")
   for s in e["check"]]
  if e["band"]=="Levels 34-40":
   chk="Level 39 ED (3 sockets): Swift Affliction II + Zenith II + Chain II. 4 sockets add Considered Casting; 5 endgame Chaos Mastery."
   if chk not in e["check"]: e["check"].insert(0,chk)
 P.write_text(json.dumps(k,ensure_ascii=False,indent=1)+"\n")
 print("supports fixed",[(g["skill"],g["supports"]) for g in d["gemLinks"]])
if __name__=="__main__": main()
