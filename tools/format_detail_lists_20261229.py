#!/usr/bin/env python3
"""Readable list format for long detail text (Jack 2026-12-29 screenshot).

Renderer-only: detailList() splits existing wording on sentence/clause
punctuation into bullet lines. No words removed or softened; qualifiers
(if cheap, minimum/good, stale, screenshot before pay, downside) preserved.
Data (knowledge.json / chunks) untouched, other builds only gain list layout.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "assets" / "app.js"
CSS = ROOT / "assets" / "styles.css"

HELPER = r'''
/* Long detail -> readable bullet list. Splits existing wording only on
   sentence/clause punctuation; every word/qualifier is preserved. */
function detailList(text){
 const parts=String(text||"").replace(/\s+/g," ").trim()
  .split(/(?<=[.;])\s+/)
  .flatMap(s=>s.split(/,\s+(?=\+?\d|increased |maximum |elemental |Chaos |Stun |attributes |flat |Engage |Eviscerate |screenshot |stale\b)/i))
  .map(s=>s.replace(/[.;]\s*$/,"").trim()).filter(Boolean);
 if(parts.length<2) return `<p class="small">${esc(text||"")}</p>`;
 return `<ul class="detail-list">${parts.map(p=>`<li>${esc(p)}</li>`).join("")}</ul>`;
}
'''

def sub(path, old, new, count=1):
    s = path.read_text()
    if new in s:
        return False
    assert old in s, f"pattern missing in {path.name}: {old[:80]}"
    path.write_text(s.replace(old, new, count))
    return True

changed = []
# 1. helper before stepCards
if sub(APP, "function stepCards(arr", HELPER + "function stepCards(arr"):
    changed.append("helper")
# 2. stepCards Full detail (Upgrades, Passives priorities, Rotation, Leveling)
if sub(APP, 'more("Full detail",`<p class="small">${esc(full)}</p>`)',
       'more("Full detail",detailList(full))'):
    changed.append("stepCards")
# 3. Gear doll Full gear detail: Budget / Endgame labelled lists
if sub(APP, 'more("Full gear detail",`<p class="small"><b>Budget:</b> ${esc(g.budgetOption)}</p><p class="small"><b>Endgame:</b> ${esc(g.endgameOption)}</p>`)',
       'more("Full gear detail",`<p class="small"><b>Budget:</b></p>${detailList(g.budgetOption)}<p class="small"><b>Endgame:</b></p>${detailList(g.endgameOption)}`)'):
    changed.append("gearDoll")
# 4. Gear tables minimum-stats cells (endgame / socket / progression / res-max)
s = APP.read_text()
n = s.count("<td>${esc(r.minStats)}</td>")
if n:
    APP.write_text(s.replace("<td>${esc(r.minStats)}</td>",
                             "<td>${detailList(r.minStats)}</td>"))
    changed.append(f"gearTables x{n}")
# 5. Gem level note paragraph
if sub(APP, '<p class="small muted">${esc(b.detail.gemLevelNote||"")}</p>',
       '${detailList(b.detail.gemLevelNote||"")}'):
    changed.append("gemLevelNote")
# 6. CSS
css = """
.detail-list{list-style:none;padding:0;margin:.35em 0 .6em;display:grid;gap:5px}
.detail-list li{position:relative;padding-left:16px;margin:0;max-width:none;line-height:1.45}
.detail-list li::before{content:"•";position:absolute;left:2px;color:var(--gold);font-weight:800}
td .detail-list{margin:0;font-size:.92em}
"""
if "detail-list" not in CSS.read_text():
    CSS.write_text(CSS.read_text().rstrip() + "\n" + css)
    changed.append("css")
print("changed:", changed or "already applied")
