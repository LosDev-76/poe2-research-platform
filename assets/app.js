"use strict";
const D = window.POE2_DATA;
const $ = (s, el=document) => el.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const score = n => `<span class="score" title="${n}/5">${"●".repeat(n)}<span class="off">${"●".repeat(5-n)}</span></span>`;
const tierBadge = t => `<span class="tier tier-${esc(t)}">${esc(t)}</span>`;
const kindTag = e => `<span class="tag">${esc(e.kind||"")}</span><span class="tag">confidence: ${esc(e.confidence||"?")}</span>`;

const SECTIONS = [
 ["dashboard","Dashboard"],["beginner","Beginner Path"],["tiers","Class Tier List"],["builds","Build Database"],["compare","Build Comparison"],
 ["skills","Skill Gems"],["passive","Passive Skill Tree"],["items","Items & Equipment"],["crafting","Crafting"],
 ["bosses","Boss Guides"],["farming","Farming Guides"],["mechanics","Game Mechanics"],["patches","Patch History"],
 ["sources","Research Sources"],["control","Research Control Panel"]
];
$("#nav").innerHTML = SECTIONS.map(([id,label])=>`<a href="#/${id}" data-nav="${id}">${label}</a>`).join("");
$("#version-badge").textContent = `PoE 2 ${D.meta.gameVersion} · ${D.meta.league}`;
$("#brand-sub").textContent = `${D.meta.gameVersion} · ${D.meta.league}`;
$("#researched-at").textContent = D.meta.researchedAt;
$("#menu-btn").addEventListener("click",()=>$(".sidebar").classList.toggle("open"));
document.addEventListener("click",e=>{ if(e.target.closest("#nav a")) $(".sidebar").classList.remove("open"); });

function buildCard(b){
 return `<article class="card"><h3>${tierBadge(b.tier)} <a href="#/build/${esc(b.id)}">${esc(b.name)}</a></h3>
 <p class="muted small">${esc(b.class)} · ${esc(b.ascendancy)} · ${esc(b.mainSkill)}</p>
 <p>${esc(b.summary)}</p>
 <p class="small">Budget <b>${esc(b.budget)}</b> · Difficulty <b>${esc(b.difficulty)}</b><br>Mapping ${score(b.mapping)} Bossing ${score(b.bossing)}</p>
 <p>${(b.tags||[]).map(t=>`<span class="tag">${esc(t)}</span>`).join("")}</p>
 <p class="small muted">Confidence ${esc(b.confidence)} · ${esc(b.verification)}</p></article>`;
}
function simpleCards(list, titleKey="name", bodyKey="detail"){
 return `<div class="grid">${list.map(e=>`<article class="card"><h3>${esc(e[titleKey])}</h3><p>${esc(e[bodyKey]||e.effect||e.note||"")}</p>${e.where?`<p class="small muted">${esc(e.where)}</p>`:""}${e.test?`<p class="small">Test: ${esc(e.test)}</p>`:""}<p>${kindTag(e)}</p></article>`).join("")}</div>`;
}

const views = {
 dashboard(){
  const s = D.builds.filter(b=>b.tier==="S");
  return `<div class="notice"><b>PoE 2 ${esc(D.meta.patch)}</b> — ${esc(D.meta.league)} league. ${esc(D.meta.disclaimer)}</div>
  <div class="stats">
   <div class="stat"><b>${D.classes.length}</b>Classes</div>
   <div class="stat"><b>${D.classes.reduce((a,c)=>a+c.ascendancies.length,0)}</b>Ascendancies</div>
   <div class="stat"><b>${D.builds.length}</b>Builds</div>
   <div class="stat"><b>${D.skills.length}</b>Skills tracked</div>
   <div class="stat"><b>${D.sources.length}</b>Sources</div>
  </div>
  <h2>S-tier consensus starters</h2><p class="muted">AI synthesis of community lists, Dec 12–15 2026. Sources disagree — see each build's confidence.</p>
  <div class="grid">${s.map(buildCard).join("")}</div>
  <h2>New player? Start here</h2><p><a class="btn" href="#/beginner">Beginner Path: character creation → endgame</a></p>
  <h2>Beginner picks</h2><p>Easy + low budget: ${D.builds.filter(b=>b.difficulty==="Easy"&&b.budget==="Low").map(b=>`<a href="#/build/${esc(b.id)}">${esc(b.name)}</a>`).join(" · ")}</p>
  <h2>Latest patch</h2>${simpleCards(D.patches.slice(0,2),"version","detail")}`;
 },
 beginner(){
  const bp=D.beginnerPath||{stages:[]};
  const picks=D.builds.filter(b=>b.difficulty==="Easy"&&b.budget==="Low");
  const stages=bp.stages.map((st,i)=>`<article class="card stage"><div class="stage-num">${i}</div><div>
   <h3>${esc(st.title)}</h3><p>${kindTag(st)}</p>
   <ul>${st.bullets.map(x=>`<li>${esc(x)}</li>`).join("")}</ul>
   ${i===0?`<p><b>Beginner-safe starters (Easy + Low budget):</b></p><div class="grid">${picks.map(buildCard).join("")}</div>`:""}
   </div></article>`).join("");
  return `<div class="notice"><b>Beginner Path</b> — ${esc(bp.intro||"")}</div>
  <p class="muted">Every build page also has its own 3-stage progression (leveling → early maps → endgame). General rules here, build specifics there.</p>
  <div class="timeline">${stages}</div>
  <p><a class="btn secondary" href="#/builds">Browse all builds</a> <a class="btn secondary" href="#/mechanics">Mechanics</a> <a class="btn secondary" href="#/crafting">Crafting</a></p>`;
 },
 tiers(){
  const rows = ["S","A","B"].map(t=>`<div class="tier-row"><div class="tier-label tier-${t}">${t}</div><div class="tier-items">${
    D.builds.filter(b=>b.tier===t).map(b=>`<a href="#/build/${esc(b.id)}">${esc(b.name)}<br><small class="muted">${esc(b.ascendancy)}</small></a>`).join("")||'<span class="muted">—</span>'}</div></div>`).join("");
  const classes = D.classes.map(c=>`<tr><td>${tierBadge(c.tier)} <b>${esc(c.name)}</b>${c.note?`<br><small class="muted">${esc(c.note)}</small>`:""}</td><td>${esc(c.attributes)}</td><td>${esc(c.weapons)}</td><td>${c.ascendancies.map(esc).join(", ")}</td><td>${score(c.beginner)}</td><td>${esc(c.playstyle)}</td></tr>`).join("");
  return `<p class="muted">Class facts are official; tiers are community-opinion synthesis (launch week). Templar and Marauder are not released yet.</p>${rows}
  <h2>All classes &amp; ascendancies</h2><div class="table-wrap"><table><tr><th>Class</th><th>Attributes</th><th>Weapons</th><th>Ascendancies</th><th>Beginner</th><th>Playstyle</th></tr>${classes}</table></div>`;
 },
 builds(){
  const uniq = k => [...new Set(D.builds.map(b=>b[k]))].sort();
  const sel = (id,label,vals)=>`<label>${label} <select id="f-${id}"><option value="">All</option>${vals.map(v=>`<option>${esc(v)}</option>`).join("")}</select></label>`;
  return `<div class="filters">
   <input id="f-q" type="search" placeholder="Search builds…">
   <label class="toggle"><input type="checkbox" id="f-beginner"> Beginner friendly (Easy + Low budget)</label>
   ${sel("class","Class",uniq("class"))}${sel("ascendancy","Ascendancy",uniq("ascendancy"))}${sel("mainSkill","Main skill",uniq("mainSkill"))}
   ${sel("budget","Budget",uniq("budget"))}${sel("difficulty","Difficulty",uniq("difficulty"))}${sel("version","Version",uniq("version"))}
   <label>Min mapping <select id="f-mapping"><option value="0">Any</option><option>3</option><option>4</option><option>5</option></select></label>
   <label>Min bossing <select id="f-bossing"><option value="0">Any</option><option>3</option><option>4</option><option>5</option></select></label>
  </div><p id="build-count" class="muted"></p><div id="build-grid" class="grid"></div>`;
 },
 build(id){
  const b = D.builds.find(x=>x.id===id);
  if(!b) return `<div class="notice error">Build not found. <a href="#/builds">Back to database</a></div>`;
  const list = arr => `<ul>${(arr||[]).map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`;
  return `<p><a href="#/builds">← Build Database</a></p>
  <h2>${tierBadge(b.tier)} ${esc(b.name)}</h2>
  <p class="muted">${esc(b.class)} · ${esc(b.ascendancy)} · Main skill: ${esc(b.mainSkill)} · Version ${esc(b.version)}</p>
  <div class="stats"><div class="stat"><b>${esc(b.budget)}</b>Budget</div><div class="stat"><b>${esc(b.difficulty)}</b>Difficulty</div>
  <div class="stat"><b>${b.mapping}/5</b>Mapping</div><div class="stat"><b>${b.bossing}/5</b>Bossing</div></div>
  <p>${esc(b.summary)}</p>
  <h2>Skill setup</h2>${list(b.skills)}<p class="small muted">Supports: ${esc(b.supports)}</p>
  <h2>Equipment priorities</h2>${list(b.gear)}
  <h2>Passive tree plan (directional)</h2><p>${esc(b.passive)}</p>
  <div class="grid"><article class="card"><h3>Strengths</h3>${list(b.strengths)}</article>
  <article class="card"><h3>Weaknesses</h3>${list(b.weaknesses)}</article></div>
  <h2>Progression: leveling → early maps → endgame</h2>
  ${b.progression?`<div class="timeline">
   ${[["1 · Leveling (Acts 1–6)",b.progression.leveling],["2 · Early maps",b.progression.earlyMaps],["3 · Endgame",b.progression.endgame]].map(([t,arr])=>`<article class="card stage"><div><h3>${t}</h3><ul>${(arr||[]).map(x=>`<li>${esc(x)}</li>`).join("")}</ul></div></article>`).join("")}
   </div><p class="small muted">${esc(b.progression.kind)} — ${esc(b.progression.note)} General journey: <a href="#/beginner">Beginner Path</a>.</p>`:'<p class="muted">No progression recorded yet.</p>'}
  <h2>Provenance</h2><p>Creator/source: ${esc(b.creator)}<br>Kind: ${esc(b.kind)} · Confidence: ${esc(b.confidence)} · Verification: ${esc(b.verification)}</p>
  <ul>${b.sources.map(u=>`<li><a href="${esc(u)}" target="_blank" rel="noopener">${esc(u)}</a></li>`).join("")}</ul>
  <p><a class="btn secondary" href="#/compare">Compare with other builds</a></p>`;
 },
 compare(){
  const opts = D.builds.map(b=>`<option value="${esc(b.id)}">${esc(b.name)}</option>`).join("");
  return `<p class="muted">Pick 2–3 builds. Scores are synthesis ratings, not measured DPS.</p>
  <div class="filters">${[0,1,2].map(i=>`<select id="cmp-${i}"><option value="">— none —</option>${opts}</select>`).join("")}</div>
  <div id="cmp-out"></div>`;
 },
 skills(){
  return `<div class="filters"><input id="skill-q" type="search" placeholder="Search skills…"></div><div id="skill-out"></div>`;
 },
 passive(){ return `<p class="muted">Directional guide — use a 1.0 planner for node-by-node trees. Do not copy 0.5 trees (crit nodes removed).</p>${simpleCards(D.passiveTree)}`; },
 items(){
  return `<p class="muted">Unique notes are community opinion; verify rolls in game / PoE2DB before buying. Upgrade order: weapon → life/resists → movement speed → uniques that enable the build.</p>
  <div class="table-wrap"><table><tr><th>Item</th><th>Slot</th><th>Why it matters</th><th>Kind / confidence</th></tr>
  ${D.items.map(i=>`<tr><td><b>${esc(i.name)}</b>${i.source?`<br><small><a href="${esc(i.source)}" target="_blank" rel="noopener">source</a></small>`:""}</td><td>${esc(i.slot)}</td><td>${esc(i.note)}</td><td>${kindTag(i)}</td></tr>`).join("")}</table></div>`;
 },
 crafting(){ return simpleCards(D.crafting,"name","effect"); },
 bosses(){ return simpleCards(D.bosses); },
 farming(){ return simpleCards(D.farming); },
 mechanics(){ return simpleCards(D.mechanics); },
 patches(){
  return D.patches.map(p=>`<article class="card" style="margin-bottom:12px"><h3>${esc(p.version)} — ${esc(p.title)}</h3>
  <p class="muted small">${esc(p.date)}</p><p>${esc(p.detail)}</p><p>${kindTag(p)} <a href="${esc(p.source)}" target="_blank" rel="noopener">source</a></p></article>`).join("");
 },
 sources(){
  return `<p class="muted">${esc(D.meta.factPolicy)}</p><div class="table-wrap"><table><tr><th>Source</th><th>Type</th><th>Used for</th></tr>
  ${D.sources.map(s=>`<tr><td><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.name)}</a><br><small class="muted">${esc(s.url)}</small></td><td>${esc(s.type)}</td><td>${esc(s.use)}</td></tr>`).join("")}</table></div>`;
 },
 control(){
  return `<div id="control-status" class="notice">Checking for local research server…</div>
  <h2>Research a topic / URLs</h2>
  <label>Topic <input type="text" id="topic" placeholder="e.g. trap infiltrator 1.0"></label>
  <label>URLs (one per line, optional — blank = seed sources) <textarea id="urls" rows="4" placeholder="https://…"></textarea></label>
  <button class="btn" id="run-research">Start research</button>
  <button class="btn secondary" id="refresh-stats">Refresh stats / logs</button>
  <h2>Database statistics</h2><pre id="stats-out">—</pre>
  <h2>Outdated entries</h2><pre id="outdated-out">—</pre>
  <h2>Research log</h2><pre id="logs-out">—</pre>`;
 }
};

function wireBuilds(){
 const grid=$("#build-grid"); if(!grid) return;
 const apply=()=>{
  const q=$("#f-q").value.toLowerCase();
  const get=id=>$("#f-"+id).value;
  const out=D.builds.filter(b=>
   (!q||JSON.stringify(b).toLowerCase().includes(q)) &&
   ["class","ascendancy","mainSkill","budget","difficulty","version"].every(k=>!get(k)||b[k]===get(k)) &&
   b.mapping>=+get("mapping") && b.bossing>=+get("bossing") &&
   (!$("#f-beginner").checked || (b.difficulty==="Easy"&&b.budget==="Low")));
  $("#build-count").textContent=`${out.length} of ${D.builds.length} builds`;
  grid.innerHTML=out.map(buildCard).join("")||'<p class="muted">No builds match those filters.</p>';
 };
 document.querySelectorAll(".filters input,.filters select").forEach(el=>el.addEventListener("input",apply)); apply();
}
function wireCompare(){
 const out=$("#cmp-out"); if(!out) return;
 $("#cmp-0").value=D.builds[0].id; $("#cmp-1").value=D.builds[1].id;
 const apply=()=>{
  const picked=[0,1,2].map(i=>D.builds.find(b=>b.id===$("#cmp-"+i).value)).filter(Boolean);
  if(picked.length<2){out.innerHTML='<p class="muted">Pick at least two builds.</p>';return;}
  const row=(label,f)=>`<tr><th>${label}</th>${picked.map(b=>`<td>${f(b)}</td>`).join("")}</tr>`;
  out.innerHTML=`<div class="table-wrap"><table>${row("",b=>`<b>${tierBadge(b.tier)} ${esc(b.name)}</b>`)}
  ${row("Class / Ascendancy",b=>esc(b.class+" / "+b.ascendancy))}${row("Main skill",b=>esc(b.mainSkill))}
  ${row("Budget",b=>esc(b.budget))}${row("Difficulty",b=>esc(b.difficulty))}
  ${row("Mapping",b=>score(b.mapping))}${row("Bossing",b=>score(b.bossing))}
  ${row("Strengths",b=>esc(b.strengths.join("; ")))}${row("Weaknesses",b=>esc(b.weaknesses.join("; ")))}
  ${row("Confidence",b=>esc(b.confidence+" · "+b.verification))}</table></div>`;
 };
 [0,1,2].forEach(i=>$("#cmp-"+i).addEventListener("change",apply)); apply();
}
function wireSkills(){
 const out=$("#skill-out"); if(!out) return;
 const apply=()=>{
  const q=$("#skill-q").value.toLowerCase();
  const list=D.skills.filter(s=>!q||JSON.stringify(s).toLowerCase().includes(q));
  out.innerHTML=`<div class="table-wrap"><table><tr><th>Skill</th><th>Type</th><th>Weapon</th><th>Tags</th><th>Note</th></tr>
  ${list.map(s=>`<tr><td><b>${esc(s.name)}</b></td><td>${esc(s.type)}</td><td>${esc(s.weapon)}</td><td>${esc(s.tags)}</td><td>${esc(s.note)}<br>${kindTag(s)}</td></tr>`).join("")}</table></div>`;
 };
 $("#skill-q").addEventListener("input",apply); apply();
}
async function api(path, opts){
 const r=await fetch(path,opts); if(!r.ok) throw new Error("HTTP "+r.status); return r.json();
}
function wireControl(){
 const status=$("#control-status"); if(!status) return;
 const offline=()=>{status.className="notice error";status.innerHTML="<b>Offline / static mode.</b> Live research needs the local server: run <code>START_POE2_PLATFORM.bat</code> on Windows (or <code>python server.py</code>), then open this page from <code>http://127.0.0.1:8765</code>. Browsing, search, filters and comparison all work offline and on GitHub Pages.";};
 const refresh=async()=>{
  try{
   const [stats,logs,outdated]=await Promise.all([api("api/stats"),api("api/logs"),api("api/outdated")]);
   status.className="notice";status.innerHTML="<b>Local research server connected.</b> Crawling respects robots.txt, rate limits, and never bypasses logins/paywalls.";
   $("#stats-out").textContent=JSON.stringify(stats,null,2);
   $("#outdated-out").textContent=JSON.stringify(outdated,null,2);
   $("#logs-out").textContent=(logs.logs||[]).map(l=>`${l.ts} [${l.level}] ${l.message}`).join("\n")||"No logs yet.";
  }catch(e){ offline(); }
 };
 $("#refresh-stats").addEventListener("click",refresh);
 $("#run-research").addEventListener("click",async()=>{
  const topic=$("#topic").value.trim();
  const urls=$("#urls").value.split("\n").map(s=>s.trim()).filter(Boolean);
  status.textContent="Research running… (crawl is rate-limited, this can take a while)";
  try{
   const res=await api("api/research",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({topic,urls})});
   status.className="notice";status.textContent="Research finished: "+JSON.stringify(res);
  }catch(e){ offline(); }
  refresh();
 });
 refresh();
}

function render(){
 const hash=(location.hash||"#/dashboard").replace(/^#\//,"");
 const [page,arg]=hash.split("/");
 const title = page==="build" ? "Build Detail" : (SECTIONS.find(s=>s[0]===page)||["","Dashboard"])[1];
 $("#page-title").textContent=title; document.title=title+" · PoE 2 Research Platform";
 document.querySelectorAll("#nav a").forEach(a=>a.classList.toggle("active",a.dataset.nav===page||(page==="build"&&a.dataset.nav==="builds")));
 $("#app").innerHTML = page==="build" ? views.build(arg) : (views[page]||views.dashboard)();
 wireBuilds(); wireCompare(); wireSkills(); wireControl();
 window.scrollTo(0,0);
}
window.addEventListener("hashchange",render);

$("#global-search").addEventListener("input",e=>{
 const q=e.target.value.trim().toLowerCase(); const box=$("#search-results");
 if(q.length<2){box.innerHTML="";return;}
 const hits=[];
 D.builds.filter(b=>JSON.stringify(b).toLowerCase().includes(q)).slice(0,6).forEach(b=>hits.push(`<li>Build: <a href="#/build/${esc(b.id)}">${esc(b.name)}</a></li>`));
 D.skills.filter(s=>JSON.stringify(s).toLowerCase().includes(q)).slice(0,4).forEach(s=>hits.push(`<li>Skill: <a href="#/skills">${esc(s.name)}</a></li>`));
 D.items.filter(i=>JSON.stringify(i).toLowerCase().includes(q)).slice(0,4).forEach(i=>hits.push(`<li>Item: <a href="#/items">${esc(i.name)}</a></li>`));
 box.innerHTML=`<div class="notice"><b>Search results</b><ul>${hits.join("")||"<li>No matches.</li>"}</ul></div>`;
});
render();
