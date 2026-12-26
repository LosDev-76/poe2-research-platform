#!/usr/bin/env python3
"""Gems menu = uncut gemstone ITEM level requirements (Jack correction
2026-12-26: 'lvl req untuk pakai item Gem stone.. bukan nama tiap
skill'). Replaces per-skill/support name rows with tables keyed by the
uncut item itself: Uncut Skill Gem (Level 1-20), Uncut Spirit Gem
(Level 4-20), Uncut Support Gem (Level 1-5) — resulting gem level,
character level required to use the cut gem, single-attribute
requirement, tier unlocked, drop area level / first area.

Sources checked 2026-12-26: RaidDex skill-gems guide (1.0, tier/drop/
char table), GoffMeta gem tiers updated 2026-12-25 (drop area + first
area per uncut level), poe2db-derived level tables via gamertagmythras
Dec 13 1.0 data (char level per gem level), existing verified Int
curve in knowledge.json (gem13=char52/92Int, gem20=char90/157Int).
Idempotent; run research_engine.py export after. NO push."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

CHAR = [1,3,6,10,14,18,22,26,31,36,41,46,52,58,64,66,72,78,84,90]
ATTR = [4,9,14,21,28,35,41,48,57,65,74,82,92,103,113,116,126,137,147,157]
DROP = [1,4,7,11,15,19,23,27,32,37,42,47,53,59,62,62,62,62,62,62]
AREA = ["The Riverbank (Act 1)","The Grelwood (Act 1)",
 "Cemetery of the Eternals (Act 1)","Freythorn (Act 1)",
 "Ogham Manor (Act 1)","Traitor's Passage (Act 2)",
 "Buried Shrines (Act 2)","Deshar (Act 2)","Sandswept Marsh (Act 3)",
 "Jiquani's Machinarium (Act 3)","Temple of Kopec (Act 3)",
 "Volcanic Warrens (Act 4)","Isle of Decay (Act 4)",
 "Den of Pleasure (Act 5)","Oriana's Dream (Act 6)"] + \
 ["Oriana's Dream (Act 6) / maps"]*5
SKILL_TIER = {1:"Tier I skills",3:"Tier III skills",5:"Tier V skills",
 7:"Tier VII skills",9:"Tier IX skills",11:"Tier XI skills",
 13:"Tier XIII skills (last new skills)"}
SPIRIT_TIER = {4:"Tier IV Spirit gems (lowest uncut Spirit)",
 8:"Tier VIII Spirit gems",14:"Tier XIV Spirit gems (last new)"}

def rows(kind, lo):
    out=[]
    for lvl in range(lo,21):
        i=lvl-1
        unlock=(SKILL_TIER if kind=="skill" else SPIRIT_TIER).get(lvl,
          "— (level-up only)")
        out.append({"item":f"Uncut {'Skill' if kind=='skill' else 'Spirit'} Gem (Level {lvl})",
          "uncutLevel":lvl,"resultLevel":lvl,"charLevel":CHAR[i],
          "attr":ATTR[i],"unlocks":unlock,"dropArea":DROP[i],
          "firstArea":AREA[i]})
    return out

SUPPORT=[{"item":f"Uncut Support Gem (Level {n})","uncutLevel":n,
  "resultTier":n,"charLevel":"— (no char level; 5 attr per support colour)",
  "dropArea":d,"firstArea":a} for n,d,a in [
  (1,1,"The Riverbank (Act 1)"),(2,16,"Vastiri Outskirts (Act 2)"),
  (3,33,"Sandswept Marsh (Act 3)"),(4,45,"The Black Chambers (Act 3)"),
  (5,55,"The Cisterns (Act 5)")]]

WIKI={
 "title":"Uncut Gemstones — item level requirements",
 "note":("The level on the uncut gemstone item is the requirement: "
  "right-click it to engrave a new gem AT that level, or raise an "
  "existing gem to that level. You can only use the cut gem when your "
  "character level and attribute meet the row. Gems do not gain XP."),
 "types":[
  {"name":"Uncut Skill Gem","levels":"Level 1–20",
   "makes":"Active skill gem at the uncut level (new skill tier ≤ uncut level, or level-up existing)"},
  {"name":"Uncut Spirit Gem","levels":"Level 4–20",
   "makes":"Persistent buff / aura / meta gem at the uncut level; reserves Spirit while ON"},
  {"name":"Uncut Support Gem","levels":"Level 1–5",
   "makes":"Support gem of tier ≤ uncut level; supports do not level up"}],
 "skill":rows("skill",1),"spirit":rows("spirit",4),"support":SUPPORT,
 "attrNote":("Attribute column = single-attribute requirement at that "
  "gem level (e.g. Intelligence for Int gems; same curve for Str/Dex "
  "gems). Split-attribute gems need less of each — check the tooltip. "
  "Each socketed support also needs 5 of its colour attribute "
  "(Support Gem Capacity)."),
 "dropNote":("Drop area level = minimum area level where that uncut "
  "item starts dropping. From area 62, uncut skill/spirit levels "
  "15–20 drop on a weighting (higher area = better odds); level 20 "
  "still needs character level 90 to use."),
 "highlight":13,
 "sources":["RaidDex skill-gems guide (1.0) — tier / char level / drop table",
  "GoffMeta gem tiers, updated 2026-12-25 — drop area + first area per uncut level",
  "poe2db 1.0 level tables — character level per gem level"]}

P=ROOT/'data/knowledge.json'; k=json.loads(P.read_text())
k['gemWiki']=WIKI
P.write_text(json.dumps(k,ensure_ascii=False,indent=1))

APP=ROOT/'assets/app.js'; app=APP.read_text()
start=app.index('/* Gemstones wiki'); end=app.index('function gemPanel(')
panel='''/* Gemstones wiki (top-level D.gemWiki; Jack 2026-12-26 correction:
   level requirement to USE the uncut gemstone item itself, NOT a
   per-skill name list). Rows = Uncut Skill/Spirit/Support Gem item
   levels with resulting gem level, character level, attribute,
   tier unlocked and drop area gate. */
function gemWikiPanel(){
 const r=D.gemWiki;
 if(!r) return '<div class="notice error"><b>Gemstone data missing.</b></div>';
 const typeRows=(r.types||[]).map(t=>`<tr><td><b>${esc(t.name)}</b></td>
   <td>${esc(t.levels)}</td><td class="small">${esc(t.makes)}</td></tr>`).join("");
 const lvlRows=(rows,type)=>rows.map(s=>`<tr class="${s.uncutLevel===r.highlight?"req-now-row":""}"
   data-gem-type="${type}" data-gem-search="${esc((s.item+" uncut level "+s.uncutLevel+" char "+s.charLevel+" drop "+s.dropArea+" "+s.firstArea+" "+(s.unlocks||"")).toLowerCase())}">
   <td><b>${esc(s.item)}</b></td><td>Gem level ${s.resultLevel}</td>
   <td><b>Char level ${s.charLevel}</b></td><td>${s.attr}</td>
   <td class="small">${esc(s.unlocks)}</td><td>Area ${s.dropArea}+</td>
   <td class="small">${esc(s.firstArea)}</td></tr>`).join("");
 const supRows=(r.support||[]).map(s=>`<tr class="${s.uncutLevel===5?"req-t5":""}"
   data-gem-type="support" data-gem-search="${esc((s.item+" uncut support level "+s.uncutLevel+" tier "+s.resultTier+" drop "+s.dropArea+" "+s.firstArea).toLowerCase())}">
   <td><b>${esc(s.item)}</b></td><td>Support tier ≤ ${s.resultTier}</td>
   <td class="small">${esc(s.charLevel)}</td><td>Area ${s.dropArea}+</td>
   <td class="small">${esc(s.firstArea)}</td></tr>`).join("");
 return `<div class="gem-level-wrap">
  <div class="skill-bar-head"><h4>${esc(r.title)}</h4></div>
  <p class="small muted">${esc(r.note)}</p>
  <div class="table-wrap"><table class="gem-level-table req-table">
   <thead><tr><th>Uncut gemstone item</th><th>Item levels</th><th>What it makes</th></tr></thead>
   <tbody>${typeRows}</tbody></table></div>
  <div data-gem-section="skill"><h4 class="req-group">Uncut Skill Gem (Level 1–20) — level required to use</h4>
  <div class="table-wrap"><table class="gem-level-table req-table">
   <thead><tr><th>Uncut item</th><th>Resulting gem</th><th>Character level required</th><th>Attribute required</th><th>New skills unlocked</th><th>Drops from</th><th>First area</th></tr></thead>
   <tbody>${lvlRows(r.skill||[],"skill")}</tbody></table></div></div>
  <div data-gem-section="spirit"><h4 class="req-group">Uncut Spirit Gem (Level 4–20) — level required to use</h4>
  <div class="table-wrap"><table class="gem-level-table req-table">
   <thead><tr><th>Uncut item</th><th>Resulting gem</th><th>Character level required</th><th>Attribute required</th><th>New Spirit gems unlocked</th><th>Drops from</th><th>First area</th></tr></thead>
   <tbody>${lvlRows(r.spirit||[],"spirit")}</tbody></table></div></div>
  <div data-gem-section="support"><h4 class="req-group">Uncut Support Gem (Level 1–5) — level required to use</h4>
  <div class="table-wrap"><table class="gem-level-table req-table">
   <thead><tr><th>Uncut item</th><th>Resulting support</th><th>Character level required</th><th>Drops from</th><th>First area</th></tr></thead>
   <tbody>${supRows}</tbody></table></div></div>
  <p class="small"><b>Attribute:</b> ${esc(r.attrNote)}</p>
  <p class="small"><b>Drops:</b> ${esc(r.dropNote)}</p>
  <p class="small muted">Sources: ${esc((r.sources||[]).join(" · "))}</p>
 </div>`;
}
'''
app=app[:start]+panel+app[end:]
app=app.replace('placeholder="Gem name, uncut level, skill"',
                'placeholder="Uncut level, char level, area"')
app=app.replace('[["all","All"],["skill","Skill gems"],["spirit","Spirit gems"],["support","Support gems"]]',
 '[["all","All uncut"],["skill","Uncut Skill"],["spirit","Uncut Spirit"],["support","Uncut Support"]]')
app=app.replace('Gemstones menu — uncut gem level requirements table',
                'Gemstones menu — uncut gemstone item level requirements')
APP.write_text(app)
print('gemWiki item-level rows:',len(WIKI['skill']),'skill,',
      len(WIKI['spirit']),'spirit,',len(WIKI['support']),'support')
