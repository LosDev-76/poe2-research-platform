"use strict";
/* PoE 2 Research Platform — dark-fantasy atlas UI.
   Hybrid art (Jack's decision 2026-12-15): banners/emblems are original
   hand-authored SVG generated below; real game icons ONLY for skill gems,
   items/uniques and currency/crafting orbs, hotlinked from PoE2 Wiki /
   ExileData (iconUrl/iconSource in data) with SVG medallion fallback.
   Unofficial fan site, not affiliated with or endorsed by Grinding Gear
   Games. Path of Exile 2 and game icons are trademarks/property of
   Grinding Gear Games, used for non-commercial guide/commentary purposes. */
const D = window.POE2_DATA;
const $ = (s, el=document) => el.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

/* ================= icon tooltips (Jack 2026-12-25) =================
   One reusable system for every icon surface: hover (desktop), tap
   (touch), keyboard focus. Content comes only from existing site data
   plus the context each renderer passes in — nothing invented.
   Renderers stamp data-tip JSON via tipAttrs(); a single fixed tooltip
   element + event delegation serves dynamically rendered content. */
const tipClean = name => String(name||"").replace(/\s*\(.*\)\s*$/,"").trim()
  .split(" / ")[0].split(" + ")[0].split(" -> ")[0].split(" — ")[0].trim()
  .replace(/\s*\(.*\)\s*$/,"").trim();
const tipBase = name => tipClean(name).replace(/\s+(I|II|III|IV|V)$/,"").trim();
const tipShort = (t,n=26) => { const w=String(t||"").split(/\s+/).filter(Boolean);
  return w.length>n ? w.slice(0,n).join(" ")+"…" : w.join(" "); };
let TIP_INDEX = null;
function tipIndex(){
 if(TIP_INDEX) return TIP_INDEX;
 const byName = list => { const m=new Map();
  (list||[]).forEach(e=>{ if(e&&e.name&&!m.has(e.name)) m.set(e.name,e); }); return m; };
 const supportUse = new Map(), skillUse = new Map();
 (D.builds||[]).forEach(b=>((b.detail||{}).gemLinks||[]).forEach(gl=>{
  const sk=tipClean(gl.skill);
  if(!skillUse.has(sk)) skillUse.set(sk,[]);
  skillUse.get(sk).push({build:b.name,note:gl.notes||gl.note||"",
    supports:(gl.supports||[]).join(", ")});
  (gl.supports||[]).forEach(s=>{ const key=tipBase(s);
   if(!supportUse.has(key)) supportUse.set(key,new Set());
   supportUse.get(key).add(sk); });
 }));
 const gdItems=(D.guideDetail||{}).items||{};
 const gdRes=(D.guideDetail||{}).resistances||{};
 const gdCharms=(D.guideDetail||{}).charms||{};
 TIP_INDEX = {
  skills: byName(D.skills), items: byName([...(D.items||[]),...(gdItems.extraEntries||[])]),
  crafting: byName(D.crafting), bosses: byName(D.bosses),
  mechanics: byName(D.mechanics), farming: byName(D.farming),
  passive: byName(D.passiveTree),
  resist: byName([...(gdRes.essences||[]),...(gdRes.runes||[]),...(gdRes.maxResist||[])]),
  charms: byName([...(gdCharms.bases||[]),...(gdCharms.alternatives||[])]),
  builds: byName(D.builds), supportUse, skillUse,
 };
 return TIP_INDEX;
}
function tipLookup(name){
 const idx=tipIndex(), clean=tipClean(name), base=tipBase(name);
 const find=map=>map.get(clean)||map.get(base)||
  [...map.values()].find(e=>e.name&&e.name.length>3&&
   (clean.startsWith(e.name)||tipClean(e.name)===clean||tipClean(e.name)===base));
 const sk=find(idx.skills);
 if(sk) return {kind:`${sk.type||"Active"} skill gem`,
   lines:[sk.role||sk.note, sk.weapon||sk.tags?`${sk.weapon||""}${sk.weapon&&sk.tags?" · ":""}${sk.tags||""}`:"",
     sk.scaling?`Scaling: ${sk.scaling}`:"",
     (sk.synergies||[])[0]?`Synergy: ${sk.synergies[0]}`:""]};
 const it=find(idx.items);
 if(it){ const d=it.detail||{};
  return {kind:`Item${it.slot?` · ${it.slot}`:""}${d.baseType?` · ${d.baseType}`:""}`,
   lines:[d.requirements?`Requires ${d.requirements}`:"",
     d.grantedSkill?`Grants skill: ${d.grantedSkill}`:"",
     d.implicit||"", ...(d.mods||[]).slice(0,3),
     it.whyItMatters||it.note||"", it.whoUses?`Who uses it: ${it.whoUses}`:""]}; }
 const cr=find(idx.crafting);
 if(cr) return {kind:"Crafting currency", lines:[cr.effect]};
 const ch=find(idx.charms);
 if(ch) return {kind:"Charm", lines:[
   ch.level?`Level ${ch.level}${ch.stage?` · ${ch.stage}`:""}`:"",
   ch.trigger?`Trigger: ${ch.trigger}`:"", ch.effect||ch.gives||"",
   ch.charges?`Charges ${ch.charges} · ${ch.uses} use(s)`:""]};
 const rs=find(idx.resist);
 if(rs) return {kind:"Resistance source", lines:[rs.gives]};
 const bo=find(idx.bosses);
 if(bo) return {kind:"Boss", lines:[bo.where, bo.test?`Tests: ${bo.test}`:"",
   bo.rewards?`Rewards: ${bo.rewards}`:"", (bo.tips||[])[0]||""]};
 const me=find(idx.mechanics);
 if(me) return {kind:"Mechanic", lines:[me.detail,
   me.numbers?`Numbers: ${me.numbers}`:"", (me.playerTips||[])[0]||""]};
 const fa=find(idx.farming);
 if(fa) return {kind:"Farming", lines:[fa.detail]};
 const pa=find(idx.passive);
 if(pa) return {kind:"Passive tree", lines:[pa.detail]};
 const bu=find(idx.builds);
 if(bu) return {kind:`${bu.tier} tier build · ${bu.class} · ${bu.ascendancy}`,
   lines:[`Main skill: ${bu.mainSkill}`,
     `Budget ${bu.budget} · Difficulty ${bu.difficulty} · Mapping ${bu.mapping}/5 · Bossing ${bu.bossing}/5`,
     bu.summary]};
 if(idx.supportUse.has(clean)||idx.supportUse.has(base)){
  const used=[...(idx.supportUse.get(clean)||idx.supportUse.get(base)||[])].slice(0,4);
  return {kind:"Support gem",
   lines:[used.length?`Supports: ${used.join(", ")}`:""]}; }
 if(idx.skillUse.has(clean)){
  const use=idx.skillUse.get(clean)[0];
  return {kind:"Skill gem", lines:[use.note,
    use.supports?`Supports: ${use.supports}`:"",
    `Used in: ${use.build}`]}; }
 if((D.gemIcons||{})[clean]||(D.gemIcons||{})[base])
  return {kind:"Gem / item icon", lines:[]};
 return {kind:"", lines:[]};
}
/* opts: {name, kind, lines[], source, hoverOnly, entry} — explicit
   context lines come first, data lookup fills the rest. */
function makeTip(name, opts={}){
 const display=String(opts.name||name||"Icon").trim();
 const e=opts.entry||{};
 const entryLines=[
  e.role||e.effect||e.gives||e.targetMods||"",
  e.req?`Requires ${e.req}`:"",
  e.minStats?`Minimum stats: ${e.minStats}`:"",
  e.why?`Why: ${e.why}`:"", e.downside?`Downside: ${e.downside}`:"",
  e.price?`Price: ${e.price}`:"",
  e.slot&&e.name&&e.slot!==e.name?`Slot: ${e.slot}`:"",
  e.status?`Status: ${e.status}`:"",
  e.detail&&typeof e.detail==="string"?e.detail:"",
  e.note||"", e.where||"", e.test?`Tests: ${e.test}`:"",
  e.rewards?`Rewards: ${e.rewards}`:"",
  e.numbers?`Numbers: ${e.numbers}`:"",
  e.bases?`Bases: ${e.bases}`:"",
  (e.mustHave||[]).length?`Must have: ${e.mustHave.join(" · ")}`:"",
  e.budget?`Budget: ${e.budget}`:"", e.endgame?`Endgame: ${e.endgame}`:"",
  (e.lines||[]).length?e.lines.join(" · "):"", e.tip||"",
  e.trigger?`Trigger: ${e.trigger}`:"",
  e.charges?`Charges ${e.charges} · ${e.uses} use(s)`:"",
  e.level&&e.trigger?`Level ${e.level}${e.stage?` · ${e.stage}`:""}`:"",
  e.priorities?`Priorities: ${e.priorities}`:"",
  e.budgetOption?`Budget: ${e.budgetOption}`:"",
  e.endgameOption?`Endgame: ${e.endgameOption}`:"",
 ];
 const look=tipLookup(display);
 const seen=new Set(), lines=[];
 [...(opts.lines||[]),...entryLines,...(look.lines||[])].forEach(l=>{
  const text=tipShort(String(l||"").trim());
  if(!text) return;
  const key=text.toLowerCase().slice(0,60);
  if(seen.has(key)) return; seen.add(key); lines.push(text);
 });
 return {name:display, kind:opts.kind||look.kind||"Icon",
   lines:lines.slice(0,5), source:opts.source||e.iconSource||""};
}
function tipAttrs(name, opts={}){
 const tip=makeTip(name,opts);
 const aria=[tip.name,tip.kind,...tip.lines].filter(Boolean).join(". ");
 return ` data-tip="${esc(JSON.stringify(tip))}"${opts.hoverOnly?' data-tip-mode="hover"':""}`+
  `${opts.noTab?"":' tabindex="0"'} aria-label="${esc(aria)}"`;
}
const tipHost = (inner,name,opts={},cls="") =>
 `<span class="tip-host${cls?" "+cls:""}"${tipAttrs(name,opts)}>${inner}</span>`;
let iconTipEl=null, iconTipHost=null, iconTipTimer=null, iconTipPinned=false;
function iconTipShow(host){
 const raw=host&&host.dataset&&host.dataset.tip; if(!raw) return;
 let tip; try{ tip=JSON.parse(raw); }catch(e){ return; }
 if(!iconTipEl){
  iconTipEl=document.createElement("div");
  iconTipEl.id="icon-tooltip"; iconTipEl.className="icon-tooltip";
  iconTipEl.setAttribute("role","tooltip"); iconTipEl.hidden=true;
  document.body.appendChild(iconTipEl);
 }
 iconTipHost=host;
 if(tip.item){
  const it=tip.item;
  iconTipEl.classList.add("item-tooltip");
  iconTipEl.innerHTML=
   `<div class="item-tip-name rarity-${esc(it.rarity)}">${esc(it.name)}</div>`+
   (it.base&&it.base!==it.name?`<div class="item-tip-base rarity-${esc(it.rarity)}">${esc(it.base)}</div>`:"")+
   `<div class="item-tip-kind">${esc(it.slot)} · ${esc(it.stage)}${it.rarity==="unique"?" · Unique":" · Rare target"}</div>`+
   (it.req?`<div class="item-tip-req">Requires ${esc(it.req)}</div>`:"")+
   (it.granted?`<div class="item-tip-mod">Grants Skill: ${esc(it.granted)}</div>`:"")+
   (it.implicit?`<div class="item-tip-implicit">${esc(it.implicit)}</div>`:"")+
   (it.mods&&it.mods.length?`<div class="item-tip-sep"></div>`+
     it.mods.map(m=>`<div class="item-tip-mod">${esc(m)}</div>`).join(""):"")+
   `<div class="item-tip-sep"></div><div class="item-tip-needed-head">Stat needed</div>`+
   (it.needed&&it.needed.length?`<ul class="icon-tip-lines">${it.needed.map(l=>`<li>${esc(l)}</li>`).join("")}</ul>`:"")+
   (it.why?`<div class="item-tip-why"><b>Why:</b> ${esc(it.why)}</div>`:"")+
   (it.avoid&&it.avoid.length?it.avoid.map(a=>`<div class="item-tip-avoid"><b>Avoid / downside:</b> ${esc(a)}</div>`).join(""):"")+
   (it.price?`<div class="item-tip-why"><b>Price / buy:</b> ${esc(it.price)}</div>`:"")+
   `<div class="icon-tip-source">${esc(it.iconNote)} · Icon: ${esc(it.source||tip.source||"")}</div>`;
 } else {
  iconTipEl.classList.remove("item-tooltip");
  iconTipEl.innerHTML=`<div class="icon-tip-name">${esc(tip.name)}</div>`+
   (tip.kind?`<div class="icon-tip-kind">${esc(tip.kind)}</div>`:"")+
   (tip.lines&&tip.lines.length
     ?`<ul class="icon-tip-lines">${tip.lines.map(l=>`<li>${esc(l)}</li>`).join("")}</ul>`:"")+
   (tip.source?`<div class="icon-tip-source">Icon: ${esc(tip.source)}</div>`:"");
 }
 iconTipEl.hidden=false;
 host.setAttribute("aria-describedby","icon-tooltip");
 const r=host.getBoundingClientRect(), gap=10, pad=8;
 const w=Math.min(tip.item?400:330,window.innerWidth-pad*2);
 iconTipEl.style.width=w+"px";
 const h=iconTipEl.offsetHeight;
 let x=r.left+r.width/2-w/2;
 x=Math.max(pad,Math.min(x,window.innerWidth-w-pad));
 let y=r.top-h-gap, below=false;
 if(y<pad){ y=r.bottom+gap; below=true; }
 y=Math.max(pad,Math.min(y,window.innerHeight-h-pad));
 iconTipEl.style.left=x+"px"; iconTipEl.style.top=y+"px";
 iconTipEl.classList.toggle("below",below);
}
function iconTipHide(){
 clearTimeout(iconTipTimer); iconTipTimer=null; iconTipPinned=false;
 if(iconTipHost){ iconTipHost.removeAttribute("aria-describedby");
  iconTipHost.classList.remove("tip-pinned");
  iconTipHost.removeAttribute("aria-pressed"); }
 iconTipHost=null;
 if(iconTipEl){ iconTipEl.hidden=true; iconTipEl.classList.remove("pinned"); }
}
function iconTipPin(host){
 if(iconTipPinned && host===iconTipHost){ iconTipHide(); return; }
 if(iconTipHost && iconTipHost!==host){
  iconTipHost.classList.remove("tip-pinned");
  iconTipHost.removeAttribute("aria-pressed"); }
 iconTipShow(host); iconTipPinned=true;
 host.classList.add("tip-pinned"); host.setAttribute("aria-pressed","true");
 if(iconTipEl){ iconTipEl.classList.add("pinned");
  const close=document.createElement("button");
  close.type="button"; close.className="icon-tip-close";
  close.dataset.tipClose="1"; close.textContent="Pinned ×";
  close.setAttribute("aria-label","Close pinned tooltip");
  iconTipEl.prepend(close); }
}
function iconTipQueue(host,delay=180){
 clearTimeout(iconTipTimer);
 iconTipTimer=setTimeout(()=>iconTipShow(host),delay);
}
function wireIconTooltips(){
 if(wireIconTooltips.done) return; wireIconTooltips.done=true;
 let lastPointer="mouse";
 document.addEventListener("pointerdown",e=>{ lastPointer=e.pointerType||"mouse"; },true);
 document.addEventListener("mouseover",e=>{
  const host=e.target.closest&&e.target.closest("[data-tip]");
  if(!host||host===iconTipHost||iconTipPinned) return;
  if(window.matchMedia("(hover: none)").matches) return;
  iconTipQueue(host);
 });
 document.addEventListener("mouseout",e=>{
  const host=e.target.closest&&e.target.closest("[data-tip]");
  if(!host||iconTipPinned) return;
  if(host.contains(e.relatedTarget)) return;
  clearTimeout(iconTipTimer);
  if(host===iconTipHost) iconTipHide();
 });
 document.addEventListener("focusin",e=>{
  const host=e.target.closest&&e.target.closest("[data-tip]");
  if(host&&!iconTipPinned) iconTipQueue(host,60);
 });
 document.addEventListener("focusout",e=>{
  const host=e.target.closest&&e.target.closest("[data-tip]");
  if(host&&host===iconTipHost&&!iconTipPinned) iconTipHide();
 });
 document.addEventListener("click",e=>{
  if(e.target.closest&&e.target.closest("[data-tip-close]")){
   e.preventDefault(); e.stopPropagation(); iconTipHide(); return; }
  const host=e.target.closest&&e.target.closest("[data-tip]");
  /* Gear/item doll: click pins tooltip open, click same closes,
     click another moves pin, click outside closes (Jack 2026-12-29). */
  if(host&&host.classList.contains("eq-cell")){
   e.preventDefault(); e.stopPropagation(); iconTipPin(host); return; }
  const touch=lastPointer==="touch"||lastPointer==="pen"||
    window.matchMedia("(hover: none)").matches;
  if(!touch){ if(!host) iconTipHide(); return; }
  if(!host||host.dataset.tipMode==="hover"){ iconTipHide(); return; }
  e.preventDefault(); e.stopPropagation();
  if(host===iconTipHost&&iconTipPinned) iconTipHide();
  else iconTipPin(host);
 },true);
 document.addEventListener("keydown",e=>{
  if(e.key==="Escape"){ iconTipHide(); return; }
  const host=e.target.closest&&e.target.closest(".eq-cell[data-tip]");
  if(host&&(e.key==="Enter"||e.key===" ")){
   e.preventDefault(); iconTipPin(host); }
 });
 window.addEventListener("scroll",()=>{ if(!iconTipPinned) iconTipHide(); },
   {passive:true,capture:true});
 window.addEventListener("resize",iconTipHide);
}


const GEAR_ICONS = window.GEAR_ICONS || {};

/* ===== equipment doll + item tooltip (Jack 2026-12-29) =====
   poe.ninja-style paper doll on every build Gear tab. Real gear icons:
   exact unique/base icon from GEAR_ICONS (PoE2 Wiki / poe2db CDN,
   HEAD-verified by tools/build_gear_icon_dict.py); generic rare targets
   keep the row's real representative base icon, labelled in tooltip.
   Hover/tap/focus shows in-game-style item tooltip + "Stat needed". */
const GEAR_ICON_ALIAS = {"Engraved Crossbow":"Varnished Crossbow",
  "Ancestral Tiara":"Jade Tiara","Soldier Helm":"Closed Helm"};
const GEAR_UNIQUE = new Set(["Agnar","Greentusk","Blood Price","Morior Invictus",
 "Belly of the Beast","Entropy Grip","Benevolence","Atziri's Disdain",
 "Enfolding Dawn","Threaded Light","Ingenuity","Snakepit","Doedre's Tenure",
 "Chiming Staff","Ryslatha's Coil","Coward's Legacy","Radiant Grief",
 "Candlemaker","The Searing Touch","Solerai's Radiance","Fireflower",
 "Cracklecreep","Runeseeker's Call","Cloak of Flame","Ashcaller","Svalinn",
 "Hiltless","Painter's Servant","Tangletongue","Levinstone","Lycosidae",
 "Beacon of Azis","Headhunter","Mageblood","Hyrri's Ire","Cadiro's Gambit",
 "Pandemonius","The Pandemonius","Wake of Destruction","Berek's Grip",
 "Berek's Pass","Birth of Fury","Yoke of Suffering","Beira's Anguish",
 "Thrillsteel","Kitoko's Current","Essentia Sanguis","Windripper","Riptide",
 "Elysium","Abyssus","Kaom's Roots","Rending Staff","Plaguefinger",
 "Slivertongue","Prospero's Coin","Bones of Ullr","Defiance of Destiny",
 "Chernobog's Pillar","Belmund's Bane","Kaom's Heart","Obliterator Bow"]);
const gearIconEntries = () => Object.entries(GEAR_ICONS)
  .sort((a,c)=>c[0].length-a[0].length);
let GEAR_ICON_ENTRIES = null;
function gearNameIn(text){
 const t = String(text||"");
 if(!GEAR_ICON_ENTRIES) GEAR_ICON_ENTRIES = gearIconEntries();
 let best = null;
 for(const [name,url] of GEAR_ICON_ENTRIES){
  const i = t.toLowerCase().indexOf(name.toLowerCase());
  if(i<0) continue;
  if(!best || i<best.i || (i===best.i && name.length>best.name.length))
   best = {name,url,i,exact:true};
 }
 if(best) return best;
 for(const [name,alias] of Object.entries(GEAR_ICON_ALIAS)){
  const i = t.toLowerCase().indexOf(name.toLowerCase());
  if(i>=0 && GEAR_ICONS[alias])
   return {name,url:GEAR_ICONS[alias],i,exact:false,alias};
 }
 return null;
}
const gearExpand = s => String(s||"")
 .replace(/\bES\b/g,"Energy Shield").replace(/\bphys\b/gi,"Physical")
 .replace(/\bres\b/gi,"Resistance").replace(/\bStr\b/g,"Strength")
 .replace(/\bDex\b/g,"Dexterity").replace(/\bInt\b/g,"Intelligence")
 .replace(/\blvl\b/gi,"level").replace(/\breq\b/gi,"required")
 .replace(/\bDPS\b/g,"Damage per Second")
 .replace(/\bAoE\b/g,"Area of Effect");
function gearCanons(slot){
 const s=String(slot||"").toLowerCase();
 const out=[];
 const add=c=>{if(!out.includes(c))out.push(c);};
 if(/charm|flask/.test(s)) add("charms");
 if(/jewel|idol/.test(s)) add("jewels");
 if(/ring\s*1/.test(s)) add("ring1");
 if(/ring\s*2/.test(s)) add("ring2");
 if(/rings?\b/.test(s)&&!/ring\s*[12]/.test(s)){add("ring1");add("ring2");}
 if(/amulet/.test(s)) add("amulet");
 if(/helmet|helm/.test(s)) add("helmet");
 if(/body/.test(s)) add("body");
 if(/gloves/.test(s)) add("gloves");
 if(/boots/.test(s)) add("boots");
 if(/belt/.test(s)) add("belt");
 if(/second sword|offhand|off-hand|off hand|quiver|focus|shield|buckler/.test(s)) add("offhand");
 if(!out.length||/weapon|crossbow|bow|spear|wand|staff|sword|mace|dagger|trap|talisman|quarterstaff|claw|axe/.test(s)){
   if(/weapon|crossbow|bow|spear|wand|staff|sword|mace|dagger|trap|talisman|quarterstaff|claw|axe/.test(s)) add("mainhand");
 }
 return out.length?out:["other"];
}
function gearCanon(slot){
 const s = String(slot||"").toLowerCase();
 const set2 = /set\s*(2|3|ii|iii)|swap|engage set/.test(s);
 if(/charm|flask/.test(s)) return {slot:"charms",set:1};
 if(/jewel/.test(s)) return {slot:"jewels",set:1};
 if(/ring\s*1/.test(s)) return {slot:"ring1",set:1};
 if(/ring\s*2/.test(s)) return {slot:"ring2",set:1};
 if(/^rings/.test(s)) return {slot:"rings",set:1};
 if(/amulet/.test(s)) return {slot:"amulet",set:1};
 if(/helmet|helm/.test(s) && !/body/.test(s)) return {slot:"helmet",set:1};
 if(/body/.test(s)) return {slot:"body",set:1};
 if(/gloves/.test(s)) return {slot:"gloves",set:1};
 if(/boots/.test(s)) return {slot:"boots",set:1};
 if(/belt/.test(s)) return {slot:"belt",set:1};
 if(/second sword|offhand|off-hand|off hand|quiver|focus|shield|buckler/.test(s))
  return {slot:"offhand",set:set2?2:1};
 if(/weapon|crossbow|bow|spear|wand|staff|sword|mace|dagger|trap|talisman|quarterstaff|claw|axe/.test(s))
  return {slot:"mainhand",set:set2?2:1};
 return {slot:"other",set:1};
}
function gearStages(b){
 const d = b.detail||{};
 const gp = d.gearProgression;
 const maxRows = gp ? Math.max(0,...(gp.stages||[]).map(s=>s.rows.length)) : 0;
 const egRows = ((d.endgameGearGuide||{}).rows)||[];
 const egBySlot = {};
 egRows.forEach(r=>{ const c=gearCanon(r.slot);
  if(!egBySlot[c.slot+c.set]) egBySlot[c.slot+c.set]=r; });
 const mkRow = (slotLabel,nameText,statText,extra={}) => {
  const c = gearCanon(slotLabel);
  const eg = egBySlot[c.slot+c.set]||{};
  return {canon:c.slot,canons:gearCanons(slotLabel),set:c.set,slotLabel,nameText,statText,
   req:extra.req||eg.req||"",why:extra.why||eg.why||"",
   downside:extra.downside||eg.downside||"",price:extra.price||eg.price||"",
   status:extra.status||eg.status||"",iconUrl:extra.iconUrl||"",
   iconSource:extra.iconSource||"",priorities:extra.priorities||""};
 };
 if(gp && maxRows>=8){
  return gp.stages.map((st,si)=>{
   const rows=st.rows.map(r=>mkRow(r.slot,r.name,r.minStats,
     {req:r.req,iconUrl:r.iconUrl,iconSource:r.iconSource}));
   const have=new Set(rows.flatMap(r=>(r.canons||[r.canon]).map(c=>c+"-"+r.set)));
   const key=si<gp.stages.length/2?"budgetOption":"endgameOption";
   (d.gearBySlot||[]).forEach(g=>{
    const r=mkRow(g.slot,g[key],[g.priorities,g[key]].filter(Boolean).join("; "),
     {iconUrl:g.iconUrl,iconSource:g.iconSource,priorities:g.priorities});
    if((r.canons||[r.canon]).some(c=>!have.has(c+"-"+r.set))) rows.push(r);
   });
   return {label:st.stage,levels:st.levels,rows};
  });
 }
 return [["Budget","budgetOption"],["Endgame","endgameOption"]].map(([label,key])=>({
  label,levels:"",
  rows:(d.gearBySlot||[]).map(g=>mkRow(g.slot,g[key],
    [g.priorities,g[key]].filter(Boolean).join("; "),
    {iconUrl:g.iconUrl,iconSource:g.iconSource,priorities:g.priorities,
     req:g.req||"",why:g.why||"",downside:g.downside||"",price:g.price||""}))}));
}
function gearItemTip(b,row,stageLabel){
 const found = gearNameIn(row.nameText) || gearNameIn(row.slotLabel) || gearNameIn(row.statText);
 const name = found ? found.name : row.slotLabel+" target";
 const db = (D.items||[]).find(i=>i.name===name);
 const det = (db||{}).detail||{};
 const unique = GEAR_UNIQUE.has(name) || /\bunique\b/i.test(row.nameText);
 const reqMatch = String(row.req||"").trim() ||
  (String(row.nameText).match(/required level\s*\d+[^),]*/i)||[])[0] ||
  (String(row.nameText).match(/\(lvl?\s*\d+\)/i)||[])[0] || "";
 const needed = [];
 const seen = new Set();
 const addNeeded = t => String(t||"").split(/;\s*/)
  .flatMap(s=>s.split(/,\s+(?=maximum |increased |elemental |Chaos |Stun |\+?\d|Movement |Level of |Adds |flat )/i))
  .map(s=>gearExpand(s.replace(/[.;]\s*$/,"").trim()))
  .filter(s=>s.length>3).forEach(s=>{
   const k=s.toLowerCase().replace(/^priority:\s*/,"").slice(0,50);
   if(!seen.has(k)){seen.add(k);needed.push(s);} });
 if(row.priorities) addNeeded("Priority: "+row.priorities);
 addNeeded(row.statText);
 const avoid = [];
 if(row.downside) avoid.push(gearExpand(row.downside));
 (((b.detail||{}).endgameGearGuide||{}).skip||[]).forEach(s=>{
  if(s.toLowerCase().includes(name.toLowerCase()) ||
     s.toLowerCase().includes(row.slotLabel.toLowerCase().split(" ")[0]))
   avoid.push(gearExpand(s)); });
 return {name,rarity:unique?"unique":"rare",
  base:det.baseType||(found&&!unique?found.name:row.slotLabel),
  req:gearExpand(det.requirements||String(reqMatch).split(";")[0]),
  implicit:det.implicit||"",mods:det.mods||[],
  granted:det.grantedSkill||"",
  needed:needed.slice(0,7),why:gearExpand(row.why),
  avoid:avoid.slice(0,3),price:gearExpand(row.price),
  stage:stageLabel,slot:row.slotLabel,
  iconNote:found?(found.exact?"Exact real gear icon"
    :`Same-art real icon (${found.alias} art)`):
    "Real representative base icon — generic rare target",
  source:found?"PoE2 Wiki / poe2db CDN":(row.iconSource||"")};
}
function gearCell(b,row,stageLabel,cls){
 const tip = gearItemTip(b,row,stageLabel);
 const found = gearNameIn(row.nameText) || gearNameIn(row.slotLabel) || gearNameIn(row.statText);
 const url = (found&&found.url) || row.iconUrl || "";
 const tipJson = esc(JSON.stringify({name:tip.name,kind:"Gear · "+row.slotLabel,
  lines:[],item:tip,source:tip.source}));
 return `<div class="eq-cell rarity-${tip.rarity} ${cls||""}" data-tip="${tipJson}"
   tabindex="0" role="button" aria-label="${esc(tip.name+", "+row.slotLabel+", stat needed in tooltip")}">
   ${url?`<img src="${esc(url)}" alt="${esc(tip.name)} real gear icon" loading="lazy"
     referrerpolicy="no-referrer" onerror="this.remove()">`:""}
   <span class="eq-slot-label">${esc(row.slotLabel)}</span></div>`;
}
const EQ_LAYOUT = [["mainhand","helmet","offhand"],["ring1","body","ring2"],
 ["gloves","amulet","boots"],["belt","belt","belt"]];
const EQ_LABEL = {mainhand:"Main hand",offhand:"Off hand",helmet:"Helmet",
 body:"Body armour",gloves:"Gloves",boots:"Boots",belt:"Belt",
 amulet:"Amulet",ring1:"Ring 1",ring2:"Ring 2"};
function gearDoll(b){
 const stages = gearStages(b);
 if(!stages.length || !stages.some(s=>s.rows.length)) return "";
 const hasSet2 = stages.some(s=>s.rows.some(r=>r.set===2));
 const stageHtml = stages.map((st,si)=>{
  const bySlot = {};
  st.rows.forEach(r=>{
   const keys = r.canons||[r.canon];
   keys.forEach(k=>{
    const key = k+"-"+r.set;
    if(!bySlot[key]) bySlot[key]=r;
    else bySlot[key]={...bySlot[key],
      statText:bySlot[key].statText+"; "+r.statText};
   });
  });
  const cellFor = (canon,set) => {
   const row = bySlot[canon+"-"+set];
   if(row) return gearCell(b,row,st.label,"eq-"+canon+(set===2?" eq-set2":""));
   if(set===2) return "";
   return `<div class="eq-cell eq-empty eq-${canon}" data-tip="${esc(JSON.stringify(
     {name:EQ_LABEL[canon]||canon,kind:"Equipment slot",
      lines:["No gear recorded for this slot in this stage. See gear detail list below."]}))}"
     tabindex="0" aria-label="${esc((EQ_LABEL[canon]||canon)+" empty slot")}">
     <span class="eq-slot-label">${esc(EQ_LABEL[canon]||canon)}</span></div>`;
  };
  const grid = EQ_LAYOUT.flatMap(row=>row.map((canon,i)=>{
   if(canon==="belt" && i>0) return "";
   return cellFor(canon,1);
  })).join("");
  const set2Cells = ["mainhand","offhand"].map(c=>cellFor(c,2)).join("");
  const charmRow = bySlot["charms-1"];
  const charmNames = charmRow ? [...String(charmRow.nameText+" "+charmRow.statText)
    .matchAll(/\b([A-Z][A-Za-z']+(?:\s+[A-Z][A-Za-z']+)?\s+(?:Charm|Flask))\b/g)]
    .map(m=>m[1]) : [];
  const charmCells = (charmNames.length?[...new Set(charmNames)].slice(0,4)
    :["Life Flask","Charm","Charm","Charm"]).map(n=>{
     const row = charmRow ? {...charmRow,nameText:n,slotLabel:n}
       : {canon:"charms",set:1,slotLabel:n,nameText:n,statText:"",
          req:"",why:"",downside:"",price:"",iconUrl:"",iconSource:"",priorities:""};
     return charmRow ? gearCell(b,row,st.label,"eq-charm")
       : `<div class="eq-cell eq-empty eq-charm"><span class="eq-slot-label">${esc(n)}</span></div>`;
    }).join("");
  const jewelRow = bySlot["jewels-1"];
  const jewelGuide = (b.detail||{}).jewelGuide;
  const jewelCells = jewelRow ? [0,1,2,3].map(i=>
    gearCell(b,{...jewelRow,slotLabel:"Jewel "+(i+1)},st.label,"eq-jewel")).join("")
   : jewelGuide ? [0,1].map(i=>gearCell(b,{canon:"jewels",set:1,
      slotLabel:"Jewel "+(i+1),nameText:jewelGuide.title,
      statText:(jewelGuide.stats||[]).join("; "),req:"",why:jewelGuide.summary,
      downside:"",price:"",iconUrl:jewelGuide.iconUrl||"",
      iconSource:jewelGuide.iconSource||"",priorities:""},st.label,"eq-jewel")).join("")
   : "";
  return `<div class="eq-stage" data-eq-stage="${si}"${si?" hidden":""}>
   <div class="eq-grid">${grid}</div>
   ${hasSet2?`<div class="eq-set2" hidden><p class="eq-row-label">Weapon Set II</p>
     <div class="eq-row">${set2Cells}</div></div>`:""}
   <p class="eq-row-label">Flask / Charms</p><div class="eq-row">${charmCells}</div>
   ${jewelCells?`<p class="eq-row-label">Base Jewels</p><div class="eq-row">${jewelCells}</div>`:""}
  </div>`;
 }).join("");
 return `<article class="card eq-doll-card"><div class="eq-head">
   <h3>Equipment</h3>
   <div class="eq-controls">
    ${stages.length>1?`<div class="eq-tabs" role="tablist" aria-label="Gear stage">
      ${stages.map((st,i)=>`<button type="button" class="eq-tab${i?"":" active"}"
        data-eq-tab="${i}" aria-selected="${!i}">${esc(st.label)}${st.levels?` <small>${esc(st.levels)}</small>`:""}</button>`).join("")}
     </div>`:""}
    ${hasSet2?`<div class="eq-set-toggle" aria-label="Weapon set">
      <button type="button" class="eq-set-btn active" data-eq-set="1" aria-pressed="true">I</button>
      <button type="button" class="eq-set-btn" data-eq-set="2" aria-pressed="false">II</button>
     </div>`:""}
   </div></div>
   <p class="small muted">Hover to preview, click or tap item to pin tooltip open, click again or outside or Esc to close. Real gear icons; gold frame unique, yellow frame rare target.</p>
   ${stageHtml}</article>`;
}
function wireGearDoll(){
 if(wireGearDoll.done) return; wireGearDoll.done = true;
 document.addEventListener("click",e=>{
  const tab = e.target.closest && e.target.closest("[data-eq-tab]");
  if(tab){
   const card = tab.closest(".eq-doll-card");
   card.querySelectorAll("[data-eq-tab]").forEach(t=>{
    t.classList.toggle("active",t===tab);
    t.setAttribute("aria-selected",t===tab); });
   card.querySelectorAll("[data-eq-stage]").forEach(s=>{
    s.hidden = s.dataset.eqStage!==tab.dataset.eqTab; });
   return;
  }
  const setBtn = e.target.closest && e.target.closest("[data-eq-set]");
  if(setBtn){
   const card = setBtn.closest(".eq-doll-card");
   const set2 = setBtn.dataset.eqSet==="2";
   card.querySelectorAll("[data-eq-set]").forEach(t=>{
    t.classList.toggle("active",t===setBtn);
    t.setAttribute("aria-pressed",t===setBtn); });
   card.querySelectorAll(".eq-set2").forEach(s=>{ s.hidden=!set2; });
   card.querySelectorAll(".eq-grid .eq-mainhand,.eq-grid .eq-offhand")
    .forEach(c=>{ c.classList.toggle("eq-dim",set2); });
  }
 });
}

/* ================= original glyph set (64x64, stroke icons) ================= */
const G = {
 crossbow:'<path d="M10 22 Q32 8 54 22"/><path d="M10 22 L54 22"/><path d="M32 14 L32 50"/><path d="M24 50 L40 50"/><path d="M32 22 L32 38"/><path d="M26 34 L32 40 L38 34"/>',
 trap:'<circle cx="32" cy="38" r="15"/><path d="M32 23 L32 12"/><path d="M22 16 L32 10 L42 16"/><path d="M20 32 L14 26 M44 32 L50 26 M32 53 L32 58"/>',
 bow:'<path d="M20 6 Q46 32 20 58"/><path d="M20 6 L20 58"/><path d="M20 32 L50 32"/><path d="M42 25 L51 32 L42 39"/>',
 spear:'<path d="M14 50 L42 22"/><path d="M42 22 L52 8 L50 26 L38 30 Z"/><path d="M18 42 L24 48"/>',
 staff:'<path d="M32 24 L32 58"/><circle cx="32" cy="15" r="8"/><path d="M32 7 L32 3 M22 10 L19 6 M42 10 L45 6"/>',
 sword:'<path d="M16 48 L44 20"/><path d="M44 20 L52 10 L50 26 L40 28"/><path d="M14 40 L24 50"/><path d="M12 52 L16 48"/>',
 dagger:'<path d="M20 44 L42 22"/><path d="M42 22 L50 14 L48 28 L38 30"/><path d="M16 38 L26 48"/><circle cx="15" cy="51" r="3"/>',
 mace:'<path d="M18 50 L38 30"/><circle cx="44" cy="20" r="11"/><path d="M44 6 L44 12 M56 14 L51 18 M32 14 L37 18 M58 26 L52 24"/>',
 claw:'<path d="M14 8 Q24 30 34 50"/><path d="M30 6 Q38 28 46 46"/><path d="M46 8 Q52 26 56 40"/><path d="M12 52 Q26 44 40 52"/>',
 skull:'<path d="M18 34 Q18 16 32 16 Q46 16 46 34 Q46 44 40 46 L40 54 L24 54 L24 46 Q18 44 18 34Z"/><circle cx="26" cy="34" r="3.4"/><circle cx="38" cy="34" r="3.4"/><path d="M29 54 L29 48 M35 54 L35 48"/>',
 orb:'<circle cx="32" cy="32" r="17"/><path d="M20 26 Q32 18 44 26 M20 40 Q32 48 44 40"/>',
 shield:'<path d="M32 8 L50 14 L50 32 Q50 48 32 56 Q14 48 14 32 L14 14 Z"/><path d="M32 16 L32 48 M20 24 L44 24"/>',
 flask:'<path d="M27 8 L37 8 L37 20 L46 38 Q50 54 32 54 Q14 54 18 38 L27 20 Z"/><path d="M21 40 Q32 34 43 40"/>',
 gem:'<path d="M20 14 L44 14 L54 28 L32 54 L10 28 Z"/><path d="M10 28 L54 28 M20 14 L26 28 L32 54 M44 14 L38 28 L32 54"/>',
 flame:'<path d="M32 6 Q44 22 44 36 Q44 52 32 52 Q20 52 20 36 Q20 26 27 18 Q27 26 32 28 Q30 16 32 6Z"/>',
 frost:'<path d="M32 8 L32 56 M14 18 L50 46 M50 18 L14 46"/><path d="M32 8 L26 16 M32 8 L38 16 M32 56 L26 48 M32 56 L38 48"/>',
 lightning:'<path d="M38 6 L18 38 L30 38 L24 58 L48 26 L35 26 Z"/>',
 poison:'<path d="M32 8 Q46 28 46 40 Q46 54 32 54 Q18 54 18 40 Q18 28 32 8Z"/><circle cx="27" cy="40" r="2.6"/><circle cx="37" cy="46" r="2"/>',
 spiral:'<path d="M32 32 m0-4 a4 4 0 1 1-4 4 a9 9 0 1 1 9-9 a15 15 0 1 1-15 15 a22 22 0 1 1 22-22"/>',
 totem:'<path d="M22 56 L22 20 L32 10 L42 20 L42 56"/><path d="M22 32 L42 32 M22 44 L42 44"/><circle cx="32" cy="25" r="3"/>',
 vine:'<path d="M32 56 Q20 40 30 28 Q42 16 34 6"/><path d="M28 36 Q16 34 14 22 Q26 24 28 36Z"/><path d="M34 20 Q46 20 50 10 Q38 10 34 20Z"/>',
 cyclone:'<path d="M14 26 Q32 14 50 26"/><path d="M10 38 Q32 24 54 38"/><path d="M20 50 Q32 42 44 50"/>',
 bell:'<path d="M32 10 Q46 18 46 36 L50 46 L14 46 L18 36 Q18 18 32 10Z"/><circle cx="32" cy="53" r="4"/>',
 hammer:'<path d="M14 50 L36 28"/><path d="M30 12 L50 12 L50 24 L36 24 L30 18 Z"/>',
 eye:'<path d="M6 32 Q32 12 58 32 Q32 52 6 32Z"/><circle cx="32" cy="32" r="8"/>',
 bone:'<path d="M20 20 L44 44"/><circle cx="17" cy="17" r="6"/><circle cx="25" cy="13" r="6"/><circle cx="39" cy="51" r="6"/><circle cx="47" cy="47" r="6"/>',
 rune:'<path d="M32 8 L32 56 M32 18 L46 10 M32 30 L46 22"/>',
 star:'<path d="M32 8 L38 26 L57 26 L42 38 L47 56 L32 45 L17 56 L22 38 L7 26 L26 26 Z"/>',
 merge:'<path d="M14 12 L28 30 M50 12 L36 30 M32 30 L32 52"/><path d="M24 44 L32 53 L40 44"/>',
 steps:'<path d="M10 54 L24 54 L24 40 L38 40 L38 26 L54 26"/><circle cx="54" cy="16" r="5"/>',
 portal:'<path d="M32 6 L52 32 L32 58 L12 32 Z"/><path d="M32 18 L42 32 L32 46 L22 32 Z"/>',
 atlas:'<circle cx="18" cy="20" r="4"/><circle cx="46" cy="14" r="4"/><circle cx="32" cy="38" r="5"/><circle cx="52" cy="48" r="4"/><circle cx="14" cy="50" r="4"/><path d="M21 23 L28 34 M43 17 L36 33 M36 41 L48 45 M28 41 L18 47 M22 19 L42 15"/>',
 tablet:'<rect x="16" y="10" width="32" height="44" rx="4"/><path d="M24 22 L40 22 M24 32 L40 32 M24 42 L34 42"/>',
 castle:'<path d="M14 56 L14 24 L22 24 L22 16 L30 16 L30 24 L38 24 L38 16 L46 16 L46 24 L50 24 L50 56 Z"/><path d="M27 56 L27 42 Q32 37 37 42 L37 56"/>',
 coins:'<circle cx="24" cy="40" r="13"/><path d="M38 24 a13 13 0 1 1-8 22"/><path d="M24 33 L24 47 M19 37 Q24 34 29 37 M19 43 Q24 46 29 43"/>',
 crown:'<path d="M10 46 L14 20 L26 34 L32 14 L38 34 L50 20 L54 46 Z"/><path d="M12 54 L52 54"/>',
 wave:'<path d="M6 26 Q16 16 26 26 T46 26 T62 26"/><path d="M6 40 Q16 30 26 40 T46 40 T62 40"/>',
 map:'<path d="M12 14 L26 10 L40 15 L54 11 L54 50 L40 54 L26 49 L12 53 Z"/><path d="M26 10 L26 49 M40 15 L40 54"/>',
 wind:'<path d="M8 24 L40 24 Q50 24 48 16 Q46 9 38 12"/><path d="M6 38 L46 38 Q56 38 54 47 Q52 54 44 51"/>',
 hexshield:'<path d="M32 8 L52 20 L52 44 L32 56 L12 44 L12 20 Z"/><path d="M32 20 L42 26 L42 38 L32 44 L22 38 L22 26 Z"/>',
 burst:'<path d="M32 10 L32 24 M14 20 L24 29 M50 20 L40 29 M10 40 L24 38 M54 40 L40 38"/><circle cx="32" cy="42" r="7"/>',
 wisp:'<path d="M32 8 Q46 24 42 40 Q38 54 32 46 Q26 54 22 40 Q18 24 32 8Z"/><circle cx="32" cy="32" r="3.4"/>',
 triangle:'<path d="M32 10 L54 50 L10 50 Z"/><circle cx="32" cy="16" r="3"/><circle cx="15" cy="46" r="3"/><circle cx="49" cy="46" r="3"/>',
 tree:'<path d="M32 56 L32 30"/><path d="M32 38 L18 26 M32 32 L46 20 M32 44 L20 38 M32 42 L44 34"/><circle cx="18" cy="22" r="5"/><circle cx="47" cy="16" r="5"/><circle cx="32" cy="24" r="5"/>',
 wings:'<path d="M30 34 Q14 30 8 14 Q22 16 30 26"/><path d="M34 34 Q50 30 56 14 Q42 16 34 26"/><path d="M32 30 L32 52"/>',
 refund:'<path d="M18 24 A17 17 0 1 1 14 40"/><path d="M12 14 L18 25 L28 20"/>',
 scroll:'<path d="M20 10 L46 10 L46 48 Q46 56 38 54 L20 50"/><path d="M20 10 Q12 10 14 18 Q16 25 24 24 L46 24"/><path d="M27 34 L39 34 M27 42 L36 42"/>',
 book:'<path d="M32 16 Q22 10 12 12 L12 50 Q22 48 32 54 Q42 48 52 50 L52 12 Q42 10 32 16Z"/><path d="M32 16 L32 54"/>',
 home:'<path d="M12 30 L32 12 L52 30"/><path d="M18 26 L18 52 L46 52 L46 26"/><path d="M27 52 L27 38 L37 38 L37 52"/>',
 compass:'<circle cx="32" cy="32" r="22"/><path d="M42 22 L36 36 L22 42 L28 28 Z"/>',
 chart:'<path d="M12 54 L12 12 M12 54 L54 54"/><path d="M20 44 L20 32 M32 44 L32 22 M44 44 L44 16"/>',
 compare:'<path d="M32 10 L32 50 M14 50 L50 50"/><path d="M32 16 L14 22 M32 16 L50 22"/><path d="M8 22 L20 22 L14 34 Z M44 22 L56 22 L50 34 Z"/>',
 anvil:'<path d="M10 24 L54 24 Q46 36 34 36 L34 46 L44 46 L44 54 L20 54 L20 46 L30 46 L30 36 Q16 34 10 24Z"/>',
 gear:'<circle cx="32" cy="32" r="9"/><path d="M32 10 L32 18 M32 46 L32 54 M10 32 L18 32 M46 32 L54 32 M16 16 L22 22 M42 42 L48 48 M48 16 L42 22 M22 42 L16 48"/>',
 calendar:'<rect x="12" y="14" width="40" height="38" rx="4"/><path d="M12 26 L52 26 M22 8 L22 18 M42 8 L42 18"/>',
 star:'<path d="M32 8 L39 25 L57 26 L43 37 L48 55 L32 45 L16 55 L21 37 L7 26 L25 25 Z"/>',
 hourglass:'<path d="M20 8 L44 8 L36 30 L44 54 L20 54 L28 30 Z"/><path d="M24 46 L40 46"/>',
};
const glyph = (name, color="currentColor", w=3.2) =>
 `<g fill="none" stroke="${color}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round">${G[name]||G.gem}</g>`;

/* class heraldry: [deep, bright, accent, glyph] */
const CLASS_ART = {
 Warrior:["#3a1712","#e07a4a","#f0d48a","mace"],
 Ranger:["#12301c","#7cc98a","#d9f2c0","bow"],
 Huntress:["#0f2e2a","#4fc9b0","#f0d48a","spear"],
 Witch:["#241239","#b79ae0","#7ee0c3","skull"],
 Sorceress:["#12263f","#84b3e8","#f0a35e","staff"],
 Mercenary:["#33270f","#d9b45c","#e07a4a","crossbow"],
 Monk:["#0f2b33","#5ec8d8","#f0d48a","bell"],
 Druid:["#1c2f12","#a8c95e","#e0a35e","claw"],
 Duelist:["#33141f","#e06a8a","#f0d48a","sword"],
 Shadow:["#16162b","#8a8fe0","#7ee0c3","dagger"],
};
const artForClass = c => CLASS_ART[c] || ["#22283a","#d9b45c","#f0d48a","gem"];

/* keyword -> [glyph, deep, bright] for skills/items/crafting/etc. */
const KEY_ART = [
 [/permafrost|ice|frost|cold|freeze/i,"frost","#10283f","#84c8e8"],
 [/galvanic|lightning|storm|shock/i,"lightning","#2b2a10","#e8d84a"],
 [/trap/i,"trap","#241a33","#b79ae0"],
 [/cyclone|whirling|vortex/i,"cyclone","#12303a","#5ec8d8"],
 [/poison|gas arrow|contagion|essence drain|chaos|soul|decay/i,"poison","#17301a","#7cc98a"],
 [/spear|blood rage/i,"spear","#0f2e2a","#4fc9b0"],
 [/shield|armour|block|ward/i,"shield","#2b2110","#d9b45c"],
 [/bone|earthshatter|slam|molten|forge/i,"mace","#3a1c10","#e07a4a"],
 [/minion|skull|infernal|spirit/i,"skull","#241239","#b79ae0"],
 [/entangle|vine|plant|oracle|totem/i,"vine","#1c2f12","#a8c95e"],
 [/shroud|shadow|dagger|blade/i,"dagger","#16162b","#8a8fe0"],
 [/snipe|shot|arrow|bow|windripper/i,"bow","#12301c","#7cc98a"],
 [/sword|benevolence|elysium|agnar/i,"sword","#33141f","#e06a8a"],
 [/staff|sceptre|wand|ako|quarterstaff/i,"staff","#12263f","#84b3e8"],
 [/boots|kaom/i,"wind","#2b2110","#d9b45c"],
 [/helmet|abyssus/i,"crown","#33141f","#e06a8a"],
 [/charm/i,"gem","#2b2110","#d9b45c"],
 [/rune|soul core/i,"rune","#12303a","#5ec8d8"],
 [/orb|transmut|augment|regal|exalted|chaos orb|divine|fractur/i,"orb","#22283a","#d9b45c"],
 [/essence/i,"flask","#241239","#b79ae0"],
 [/omen|eye/i,"eye","#2b2110","#e8d84a"],
 [/desecrat|bone/i,"bone","#1e2431","#bcc3d1"],
 [/quality/i,"star","#2b2a10","#f0d48a"],
 [/bench|reforg/i,"anvil","#2b1c10","#e07a4a"],
 [/recombin/i,"merge","#12303a","#5ec8d8"],
 [/workflow|beginner/i,"steps","#12301c","#7cc98a"],
 [/arbiter|ash|divinity/i,"flame","#3a1712","#e07a4a"],
 [/xesht|breach/i,"portal","#241239","#b79ae0"],
 [/king|mists/i,"crown","#12263f","#84b3e8"],
 [/olroth|expedition/i,"compass","#2b2110","#d9b45c"],
 [/simulacrum|delirium|wave/i,"wave","#12303a","#5ec8d8"],
 [/campaign|act/i,"map","#1c2f12","#a8c95e"],
 [/fail|death/i,"skull","#33141f","#e06a8a"],
 [/waystone/i,"portal","#12303a","#5ec8d8"],
 [/atlas/i,"atlas","#22283a","#d9b45c"],
 [/tablet/i,"tablet","#2b2110","#d9b45c"],
 [/conqueror|castle|league/i,"castle","#33141f","#e06a8a"],
 [/currency|coin/i,"coins","#2b2a10","#f0d48a"],
 [/week|plan|calendar/i,"calendar","#12301c","#7cc98a"],
 [/resist/i,"hexshield","#2b2110","#d9b45c"],
 [/evasion|deflect/i,"wind","#12301c","#7cc98a"],
 [/energy shield/i,"hexshield","#12263f","#84b3e8"],
 [/ailment/i,"flame","#3a1712","#e07a4a"],
 [/crit/i,"burst","#33141f","#e06a8a"],
 [/attribute/i,"triangle","#22283a","#d9b45c"],
 [/tree|passive/i,"tree","#1c2f12","#a8c95e"],
 [/jewel|socket/i,"gem","#241239","#b79ae0"],
 [/ascend/i,"wings","#2b2a10","#f0d48a"],
 [/refund/i,"refund","#12303a","#5ec8d8"],
 [/support/i,"gem","#12303a","#5ec8d8"],
];
function keyArt(name){
 for(const [re,g,deep,bright] of KEY_ART) if(re.test(name||"")) return [g,deep,bright];
 return ["gem","#22283a","#d9b45c"];
}

let uid = 0;
/* layered banner: gradient field, atlas contour rings, constellation, big emblem */
function banner(glyphName, deep, bright, accent, cls="art-banner", label=""){
 const id = "g"+(++uid);
 const stars = [[8,18],[18,66],[30,26],[88,20],[94,58],[70,12],[55,78],[40,84]]
   .map(([x,y],i)=>`<circle cx="${x*4}" cy="${y}" r="${i%3?1.6:2.4}" fill="${bright}" opacity=".55"/>`).join("");
 return `<svg class="${cls}" viewBox="0 0 400 118" preserveAspectRatio="xMidYMid slice" role="img" aria-label="${esc(label)}">
  <defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1">
   <stop offset="0" stop-color="${deep}"/><stop offset=".62" stop-color="#141824"/><stop offset="1" stop-color="${deep}"/>
  </linearGradient></defs>
  <rect width="400" height="118" fill="url(#${id})"/>
  <g fill="none" stroke="${bright}" opacity=".22">
   <circle cx="256" cy="59" r="86"/><circle cx="256" cy="59" r="62"/><circle cx="256" cy="59" r="40"/>
   <path d="M-10 96 Q90 62 190 88 T410 74" opacity=".7"/><path d="M-10 108 Q110 78 220 100 T410 92" opacity=".5"/>
  </g>${stars}
  <g transform="translate(212,15) scale(1.38)">${glyph(glyphName,bright,2.6)}</g>
  <g transform="translate(92,34) scale(.78)" opacity=".5">${glyph(glyphName,accent||bright,2.6)}</g>
 </svg>`;
}
function medallion(glyphName, deep, bright, cls="medallion", tipOpts=null){
 const id = "m"+(++uid);
 const svg = `<svg class="${cls}" viewBox="0 0 64 64" aria-hidden="true">
  <defs><radialGradient id="${id}" cx=".38" cy=".32" r=".95">
   <stop offset="0" stop-color="${deep}"/><stop offset="1" stop-color="#10131b"/></radialGradient></defs>
  <circle cx="32" cy="32" r="30" fill="url(#${id})" stroke="${bright}" stroke-width="2"/>
  <circle cx="32" cy="32" r="25.5" fill="none" stroke="${bright}" stroke-width="1" opacity=".45"/>
  <g transform="translate(13,13) scale(.6)">${glyph(glyphName,bright,3.6)}</g></svg>`;
 return tipOpts ? tipHost(svg, tipOpts.name||"Icon", tipOpts) : svg;
}
const buildArt = b => { const [deep,bright,accent] = artForClass(b.class);
  return banner(keyArt(b.mainSkill+" "+b.name)[0], deep, bright, accent, "art-banner", b.name+" artwork"); };
const buildMedallion = (b,hoverOnly=false) => { const [deep,bright] = artForClass(b.class);
  return medallion(keyArt(b.mainSkill+" "+b.name)[0], deep, bright, "medallion sm",
   {name:b.name, hoverOnly}); };
/* ================= hybrid art: real game icons + SVG fallback =================
   Jack's decision 2026-12-15 (informed of the GGG Terms grey area): real icons
   ONLY for skill gems, items/uniques, currency/crafting orbs, hotlinked from
   PoE2 Wiki / ExileData (per-entry iconSource in data). Banners/emblems stay
   original SVG. Offline or dead link: img removes itself, medallion remains. */
function entryIcon(e, cls="", tipOpts={}){
 const [g,deep,bright] = keyArt(e.name);
 const med = medallion(g,deep,bright,"medallion"+(cls?" "+cls:""));
 const attrs = tipAttrs(e.name, {...tipOpts, entry:{...e, ...(tipOpts.entry||{})}});
 if(!e.iconUrl) return `<span class="icon-wrap${cls?" "+cls:""}"${attrs}>${med}</span>`;
 return `<span class="icon-wrap${cls?" "+cls:""}"${attrs}>${med}<img class="game-icon" src="${esc(e.iconUrl)}" alt="${esc(e.name)} game icon" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()"></span>`;
}
const skillByName = name => {
 const clean = String(name||"").replace(/\s*\(.*\)\s*$/,"").trim();
 return D.skills.find(s=>s.name===clean) || D.skills.find(s=>clean.startsWith(s.name));
};
const ulist = arr => `<ul>${(arr||[]).map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`;
const olist = arr => `<ol>${(arr||[]).map(x=>`<li>${esc(String(x).replace(/^\d+\.\s*/,""))}</li>`).join("")}</ol>`;
const basisBadge = d => d ? `<span class="basis basis-${esc(d.basis)}">${d.basis==="partial"?"Partial guide":"Full guide"}</span>` : "";
/* readability pass: summary first, detail on expand */
const shortLine = (t,n=16) => { const w=String(t||"").split(/\s+/).filter(Boolean);
 return w.length>n ? w.slice(0,n).join(" ")+"…" : w.join(" "); };
const statChips = (list,max=4) => `<div class="stat-chips">${(list||[]).slice(0,max)
 .map((x,i)=>`<span class="stat-chip"><b>${i+1}</b>${esc(x)}</span>`).join("")}</div>`;
const more = (label,inner) => inner ?
 `<details class="more"><summary>${label}</summary><div class="more-body">${inner}</div></details>` : "";
const tabHidden = (key,openTab) => key===(openTab||"overview") ? "" : " hidden";
const classGear = name => (D.classes.find(c=>c.name===name)||{}).gearGuide;
function slotIconEntry(className, slotName){
 const g = classGear(className); if(!g) return {name:slotName};
 const low = String(slotName||"").toLowerCase();
 const rules = [["body armour","Body armour"],["helmet","Helmet"],["gloves","Gloves"],
  ["boots","Boots"],["amulet","Amulet"],["rings","Rings"],["ring","Rings"],["belt","Belt"],
  ["charm","Charm"],["quiver","Offhand"],["focus","Offhand"],["shield","Offhand"],
  ["buckler","Offhand"],["offhand","Offhand"],["weapon","Weapon"],["bow","Weapon"],
  ["crossbow","Weapon"],["spear","Weapon"],["wand","Weapon"],["staff","Weapon"],
  ["quarterstaff","Weapon"],["sword","Weapon"],["mace","Weapon"],["sceptre","Weapon"],
  ["dagger","Weapon"],["talisman","Weapon"],["trap","Weapon"]];
 let best=null, bestAt=1e9;
 for(const [kw,slot] of rules){ const at=low.indexOf(kw);
  if(at>=0 && at<bestAt){ bestAt=at; best=slot; } }
 if(!best) return {name:slotName};
 const found = g.slots.find(x=>x.slot.toLowerCase().startsWith(best.toLowerCase()));
 return found ? {name:slotName, iconUrl:found.iconUrl, iconSource:found.iconSource}
              : {name:slotName};
}
const KIND_LABEL={"official-fact":"Official","verified-community":"Verified","community-opinion":"Community opinion","ai-analysis":"AI analysis"};
const cap = s => { s=String(s||""); return s.charAt(0).toUpperCase()+s.slice(1); };
function gapsBlock(gaps, sources, label="Gaps & sources"){
 if(!(gaps||[]).length && !(sources||[]).length) return "";
 return `<details class="gaps"><summary>${label} (${(gaps||[]).length} gaps · ${(sources||[]).length} sources)</summary>
  ${(gaps||[]).length?`<h4>Not verified yet</h4>${ulist(gaps)}`:""}
  ${(sources||[]).length?`<h4>Sources</h4><ul>${sources.map(s=>`<li><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>${s.creator?` — ${esc(s.creator)}`:""}</li>`).join("")}</ul>`:""}
 </details>`;
}
const gd = sec => (D.guideDetail||{})[sec]||{};

/* ================= visual endgame trees (exact game shape) ================= */
const ET_R = {root:74, choice:64, notable:54, free:46, small:36};
function endgameTreeHtml(guideId){
 const et = gd("endgameTrees"); const t = (et.trees||[]).find(x=>x.guideId===guideId);
 if(guideId==="atlas-masters") return mastersBoardsHtml(et);
 if(!t) return "";
 const byHash = {}; t.nodes.forEach(n=>byHash[n.h]=n);
 const routeByHash = {}; t.route.forEach((r,i)=>routeByHash[r.hash]={...r,step:i+1});
 const pad = 190, [x0,y0,x1,y1] = t.bounds;
 const vb = `${x0-pad} ${y0-pad} ${x1-x0+pad*2} ${y1-y0+pad*2}`;
 const edges = t.edges.map(([u,w])=>{
  const a=byHash[u], b=byHash[w]; if(!a||!b) return "";
  const rec = a.rec && b.rec;
  return `<line x1="${a.x}" y1="${a.y}" x2="${b.x}" y2="${b.y}" class="et-edge${rec?" rec":""}"/>`;
 }).join("");
 const nodes = t.nodes.map(n=>{
  const r = ET_R[n.t]||36, route = routeByHash[n.h];
  const label = (n.t!=="small" || route)
   ? `<text class="et-label${route?" route":n.t==="root"?"":" extra"}" x="${n.x}" y="${n.y+r+52}" text-anchor="middle">${esc(n.t==="root"?"Start":n.n)}</text>` : "";
  const badge = route
   ? `<g class="et-badge"><circle cx="${n.x+r*0.78}" cy="${n.y-r*0.78}" r="40"/><text x="${n.x+r*0.78}" y="${n.y-r*0.78+15}" text-anchor="middle">${route.points}</text></g>` : "";
  return `<g class="et-node ${n.t}${n.rec?" rec":""}" data-hash="${n.h}" tabindex="0" role="button" aria-label="${esc(n.n)}">
   <circle class="et-ring" cx="${n.x}" cy="${n.y}" r="${r}"/>
   <image href="${esc(n.icon)}" x="${n.x-r}" y="${n.y-r}" width="${r*2}" height="${r*2}" preserveAspectRatio="xMidYMid slice" clip-path="url(#et-clip-${esc(t.id)})" onerror="this.remove()"/>
   <circle class="et-frame" cx="${n.x}" cy="${n.y}" r="${r}"/>${badge}${label}</g>`;
 }).join("");
 const chips = t.route.map((r,i)=>
  `<button type="button" class="et-chip" data-hash="${r.hash}"><b>${r.points} pts</b> ${i+1}. ${esc(r.name)}</button>`).join("");
 return `<h2>Visual tree — same shape as game</h2>
 <article class="card et-card" data-tree="${esc(t.id)}">
  <p class="small"><b>${t.points} points</b> · ${t.nodeCount} nodes · gold path = recommended order, badge = total points when reached. Drag to pan, scroll or pinch to zoom, tap a node for detail.</p>
  <div class="et-controls">
   <input type="search" class="et-search" placeholder="Search node name" aria-label="Search node name">
   <button type="button" data-et="fit">Fit tree</button>
   <button type="button" data-et="zoomin" aria-label="Zoom in">+</button>
   <button type="button" data-et="zoomout" aria-label="Zoom out">−</button>
   <button type="button" data-et="labels" aria-pressed="false">All labels</button>
  </div>
  <div class="et-stage" style="--et-colour:${esc(t.colour)}">
   <svg class="et-svg" viewBox="${vb}" data-fit="${vb}" role="img" aria-label="${esc(t.title)} visual tree"><defs><clipPath id="et-clip-${esc(t.id)}" clipPathUnits="objectBoundingBox"><circle cx="0.5" cy="0.5" r="0.49"/></clipPath></defs>${edges}${nodes}</svg>
  </div>
  <div class="et-route">${chips}</div>
  <div class="et-detail" aria-live="polite"><b>Recommended order:</b> ${t.route.map(r=>`${esc(r.name)} (${r.points} pts)`).join(" → ")}</div>
  <p class="small faint">Exact node positions and connections from game data ${esc(et.version||"")} (ExileData/RePoE-fork client export; GGG publishes no PoE2 Atlas export). Icons hotlinked from poe2db, property of Grinding Gear Games. Connector curves are drawn straight.</p>
 </article>`;
}
function mastersBoardsHtml(et){
 if(!(et.masters||[]).length) return "";
 const boards = et.masters.map(m=>`<article class="card et-master" style="--et-colour:${esc(m.colour)}">
  <h3>${esc(m.name)} <span class="pill">4 points</span></h3>
  ${m.rows.map((row,i)=>`<div class="et-master-row"><span class="et-master-rowlabel">Row ${i+1}</span>${row.map(name=>
   `<span class="et-master-node${m.picks.includes(name)?" pick":""}">${m.icons&&m.icons[name]?`<img class="et-master-icon" src="${esc(m.icons[name])}" alt="" loading="lazy" onerror="this.remove()">`:""}<span>${m.picks.includes(name)?"★ ":""}${esc(name)}</span></span>`).join("")}</div>`).join("")}
  <p class="small">${esc(m.note)}</p></article>`).join("");
 return `<h2>Visual boards — Hilda, Doryani, Jado</h2>
 <p class="muted">4 rows × 3 options, 4 points each. ★ = Jack pick. Rows unlock by quest step; points are not forced one per row. Real game icons hotlinked from poe2db, property of Grinding Gear Games.</p>
 <div class="grid wide">${boards}</div>`;
}
function wireEndgameTrees(){
 document.querySelectorAll(".et-card[data-tree]").forEach(card=>{
  if(card.dataset.wired) return; card.dataset.wired = "1";
  const et = gd("endgameTrees");
  const t = (et.trees||[]).find(x=>x.id===card.dataset.tree); if(!t) return;
  const byHash = {}; t.nodes.forEach(n=>byHash[n.h]=n);
  const routeByHash = {}; t.route.forEach((r,i)=>routeByHash[r.hash]={...r,step:i+1});
  const svg = card.querySelector(".et-svg"), detail = card.querySelector(".et-detail");
  const fit = svg.dataset.fit.split(" ").map(Number);
  let vb = [...fit];
  const apply = ()=>svg.setAttribute("viewBox", vb.join(" "));
  const zoom = (f,cx,cy)=>{
   const w = Math.min(fit[2]*1.6, Math.max(fit[2]/14, vb[2]*f)), s = w/vb[2];
   const px = cx==null ? vb[0]+vb[2]/2 : cx, py = cy==null ? vb[1]+vb[3]/2 : cy;
   vb = [px-(px-vb[0])*s, py-(py-vb[1])*s, w, vb[3]*s]; apply();
  };
  const toData = e=>{
   const r = svg.getBoundingClientRect();
   return [vb[0]+(e.clientX-r.left)/r.width*vb[2], vb[1]+(e.clientY-r.top)/r.height*vb[3]];
  };
  const showNode = h=>{
   const n = byHash[h]; if(!n) return;
   card.querySelectorAll(".et-node.sel").forEach(x=>x.classList.remove("sel"));
   const el = card.querySelector(`.et-node[data-hash="${h}"]`);
   if(el) el.classList.add("sel");
   const route = routeByHash[h];
   const typeName = {root:"Start",choice:"Choice keystone",notable:"Notable",free:"Free node",small:"Small node"}[n.t]||n.t;
   detail.innerHTML = `<img class="et-detail-icon" src="${esc(n.icon)}" alt="" onerror="this.remove()"><b>${esc(n.t==="root"?"Start":n.n)}</b> <span class="tag">${typeName}</span>` +
    (route?` <span class="tag">Step ${route.step} · ${route.points} total points</span>`:"") +
    (n.stats.length?`<ul>${n.stats.map(s=>`<li>${esc(s)}</li>`).join("")}</ul>`:"") +
    (route&&route.note?`<p class="small"><b>Pick:</b> ${esc(route.note)}</p>`:"");
  };
  card.querySelectorAll(".et-node").forEach(el=>{
   el.addEventListener("click",()=>showNode(Number(el.dataset.hash)));
   el.addEventListener("keydown",e=>{ if(e.key==="Enter"||e.key===" "){ e.preventDefault(); showNode(Number(el.dataset.hash)); }});
  });
  card.querySelectorAll(".et-chip").forEach(chip=>chip.addEventListener("click",()=>{
   const h = Number(chip.dataset.hash), n = byHash[h]; showNode(h);
   if(n){ const w = fit[2]/3.2; vb = [n.x-w/2, n.y-w*(fit[3]/fit[2])/2, w, w*(fit[3]/fit[2])]; apply(); }
  }));
  card.querySelectorAll("[data-et]").forEach(btn=>btn.addEventListener("click",()=>{
   const a = btn.dataset.et;
   if(a==="fit"){ vb=[...fit]; apply(); }
   if(a==="zoomin") zoom(1/1.35);
   if(a==="zoomout") zoom(1.35);
   if(a==="labels"){ const on = svg.classList.toggle("labels-all"); btn.setAttribute("aria-pressed", String(on)); }
  }));
  const search = card.querySelector(".et-search");
  search.addEventListener("input",()=>{
   const q = search.value.trim().toLowerCase();
   card.querySelectorAll(".et-node").forEach(el=>{
    const n = byHash[Number(el.dataset.hash)];
    el.classList.toggle("hit", !!q && n && n.n.toLowerCase().includes(q));
   });
   if(q.length>2){
    const hit = t.nodes.find(n=>n.n.toLowerCase().includes(q));
    if(hit) showNode(hit.h);
   }
  });
  let drag = null; const pointers = new Map();
  svg.addEventListener("pointerdown",e=>{ pointers.set(e.pointerId,[e.clientX,e.clientY]); drag={x:e.clientX,y:e.clientY,vb:[...vb]}; svg.setPointerCapture(e.pointerId); });
  svg.addEventListener("pointermove",e=>{
   if(!pointers.has(e.pointerId)) return;
   const prev = pointers.get(e.pointerId); pointers.set(e.pointerId,[e.clientX,e.clientY]);
   const r = svg.getBoundingClientRect();
   if(pointers.size===2){
    const pts=[...pointers.values()];
    const dNow=Math.hypot(pts[0][0]-pts[1][0],pts[0][1]-pts[1][1]);
    if(svg._pinch) zoom(svg._pinch/dNow);
    svg._pinch=dNow; return;
   }
   if(drag){ vb[0]=drag.vb[0]-(e.clientX-drag.x)/r.width*vb[2]; vb[1]=drag.vb[1]-(e.clientY-drag.y)/r.height*vb[3]; apply(); }
  });
  const endPointer=e=>{ pointers.delete(e.pointerId); if(pointers.size<2) svg._pinch=null; if(!pointers.size) drag=null; };
  svg.addEventListener("pointerup",endPointer);
  svg.addEventListener("pointercancel",endPointer);
  svg.addEventListener("wheel",e=>{ e.preventDefault(); const [cx,cy]=toData(e); zoom(e.deltaY<0?1/1.18:1.18,cx,cy); },{passive:false});
 });
}



/* ================= local profile + favorites (Jack 2026-12-29) =================
   Static-site only: profiles and favorites live in this browser's
   localStorage. No account, no server, no sync. PIN is salted and
   SHA-256 hashed when WebCrypto is available (never stored plain). */
/* local-store:start */
const LOCAL_STORE_KEY="poe2ResearchLocalProfilesV1";
function localStoreDefault(){return {profiles:{},session:null,guestFavorites:[]};}
function localStoreParse(raw){
 try{const s=JSON.parse(raw||"null"); if(!s||typeof s!=="object") return localStoreDefault();
  if(!s.profiles||typeof s.profiles!=="object") s.profiles={};
  if(!Array.isArray(s.guestFavorites)) s.guestFavorites=[];
  Object.values(s.profiles).forEach(p=>{if(!Array.isArray(p.favorites))p.favorites=[];});
  if(s.session&&!s.profiles[s.session]) s.session=null;
  return s;}catch(e){return localStoreDefault();}
}
function localProfileKey(name){return String(name||"").trim().toLowerCase().replace(/\s+/g," ");}
function localFavoritesOf(store){
 if(store.session&&store.profiles[store.session]) return store.profiles[store.session].favorites;
 return store.guestFavorites;
}
function localToggleFavorite(store,buildId){
 const favs=localFavoritesOf(store), i=favs.indexOf(buildId);
 if(i>=0) favs.splice(i,1); else favs.push(buildId);
 return i<0;
}
function localIsFavorite(store,buildId){return localFavoritesOf(store).includes(buildId);}
/* local-store:end */
function localStoreLoad(){
 try{return localStoreParse(localStorage.getItem(LOCAL_STORE_KEY));}
 catch(e){return localStoreDefault();}
}
function localStoreSave(store){
 try{localStorage.setItem(LOCAL_STORE_KEY,JSON.stringify(store));return true;}
 catch(e){return false;}
}
let LOCAL_STORE=localStoreLoad();
function localActiveName(){
 return LOCAL_STORE.session&&LOCAL_STORE.profiles[LOCAL_STORE.session]
  ? LOCAL_STORE.profiles[LOCAL_STORE.session].name : "Guest";
}
async function localPinHash(name,pin,salt){
 const text=salt+"|"+localProfileKey(name)+"|"+String(pin);
 if(window.crypto&&crypto.subtle&&window.TextEncoder){
  const buf=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(text));
  return "sha256:"+[...new Uint8Array(buf)].map(x=>x.toString(16).padStart(2,"0")).join("");
 }
 let h1=0x811c9dc5,h2=0x01000193;
 for(let i=0;i<text.length;i++){h1=Math.imul(h1^text.charCodeAt(i),0x01000193)>>>0;
  h2=Math.imul(h2+text.charCodeAt(i)*(i+7),0x85ebca6b)>>>0;}
 return "fnv:"+h1.toString(16)+h2.toString(16);
}
function favButton(b,extra=""){
 const on=localIsFavorite(LOCAL_STORE,b.id);
 return `<button type="button" class="fav-btn${on?" on":""} ${extra}" data-fav="${esc(b.id)}"
  aria-pressed="${on}" aria-label="${on?"Remove":"Add"} ${esc(b.name)} ${on?"from":"to"} favorites">${on?"★":"☆"}<span>${on?"Favorite":"Favorite"}</span></button>`;
}
function refreshProfileChip(){
 const chip=$("#profile-chip"); if(!chip) return;
 const n=localFavoritesOf(LOCAL_STORE).length;
 chip.innerHTML=`<span aria-hidden="true">★</span> ${esc(localActiveName())} · ${n}`;
 chip.setAttribute("aria-label",`Local profile ${localActiveName()}, ${n} favorite builds. Open favorites`);
 const navFav=document.querySelector('[data-nav="favorites"] span');
 if(navFav) navFav.textContent=n?`Favorites (${n})`:"Favorites";
}
function refreshFavButtons(){
 document.querySelectorAll("[data-fav]").forEach(btn=>{
  const b=D.builds.find(x=>x.id===btn.dataset.fav); if(!b) return;
  const on=localIsFavorite(LOCAL_STORE,b.id);
  btn.classList.toggle("on",on); btn.setAttribute("aria-pressed",String(on));
  btn.setAttribute("aria-label",`${on?"Remove":"Add"} ${b.name} ${on?"from":"to"} favorites`);
  btn.innerHTML=`${on?"★":"☆"}<span>Favorite</span>`;
 });
 refreshProfileChip();
}
document.addEventListener("click",e=>{
 const btn=e.target.closest("[data-fav]"); if(!btn) return;
 e.preventDefault(); e.stopPropagation();
 localToggleFavorite(LOCAL_STORE,btn.dataset.fav);
 localStoreSave(LOCAL_STORE); refreshFavButtons();
 if((location.hash||"").startsWith("#/favorites")){const y=window.scrollY;render();window.scrollTo(0,y);}
});
window.__poe2Local={get store(){return LOCAL_STORE;},toggle:localToggleFavorite,isFavorite:localIsFavorite};

/* ================= shared bits ================= */
const tierBadge = t => `<span class="tier tier-${esc(t)}"${tipAttrs(t+" tier",{kind:"Build tier",
 lines:[{S:"Top tier — strongest starters in current research.",A:"Strong tier — proven, slightly below top.",
  B:"Solid tier — viable, more investment or narrower use.",C:"Weak tier — niche or underperforming in current research."}[t]||"Tier from current research; hotfixes move tiers."]})}>${esc(t)}</span>`;
const kindTag = e => `<span class="tag">${esc(KIND_LABEL[e.kind]||e.kind||"")}</span><span class="tag">Confidence: ${esc(cap(e.confidence||"?"))}</span>`;
const score = n => `<span class="score"${tipAttrs(n+" of 5",{kind:"Build score",lines:["5 is strongest in current research."]})}>${"●".repeat(n)}<span class="off">${"●".repeat(5-n)}</span></span>`;
const bar = (label,n) => `<div class="bar-row"><span class="bar-label">${label}</span>
  <span class="bar" role="img" aria-label="${label} ${n} of 5"><i style="width:${n*20}%"></i></span><span class="bar-val">${n}/5</span></div>`;
const pills = b => `<span class="pill ${b.budget==="Low"?"good":""}">Budget <b>${esc(b.budget)}</b></span>
  <span class="pill ${b.difficulty==="Easy"?"good":b.difficulty==="Hard"?"warn":""}">Difficulty <b>${esc(b.difficulty)}</b></span>`;

/* [id, page title, glyph, short nav label, group] */
const SECTIONS = [
 ["dashboard","Dashboard","home","Dashboard","Start"],["beginner","Beginner Path","compass","Beginner","Start"],
 ["tiers","Class Tier List","chart","Tier List","Builds"],["builds","Build Database","atlas","Builds","Builds"],
 ["favorites","Favorite Builds","star","Favorites","Builds"],["compare","Build Comparison","compare","Compare","Builds"],
 ["gear","Gear by Class","shield","Gear","Builds"],
 ["skills","Skill Gems","gem","Skills","Database"],["gems","Gemstones — Level Requirements","gem","Gems","Database"],["passive","Passive Skill Tree","tree","Passive Tree","Database"],
 ["items","Items & Equipment","shield","Items","Database"],["crafting","Crafting","anvil","Crafting","Database"],
 ["bosses","Boss Guides","crown","Bosses","Guides"],["mapping","Mapping Guide","map","Mapping","Guides"],["endgame","Endgame Guides","atlas","Endgame","Guides"],["farming","Farming Guides","coins","Farming","Guides"],
 ["resistances","Resistance Guide","hexshield","Resistances","Guides"],
 ["charms","Charms Guide","flask","Charms","Guides"],
 ["mechanics","Game Mechanics","gear","Mechanics","Guides"],
 ["patches","Patch History","scroll","Patches","System"],["sources","Research Sources","book","Sources","System"],
 ["control","Research Control Panel","eye","Control","System"]
];
$("#nav").innerHTML = SECTIONS.map(([id,label,g,short,group],i)=>
 `${i===0||SECTIONS[i-1][4]!==group?`<div class="nav-group" aria-hidden="true">${group}</div>`:""}<a href="#/${id}" data-nav="${id}"${tipAttrs(label,{kind:"Section",hoverOnly:true,noTab:true,lines:["Open the "+label+" section."]})}><svg viewBox="0 0 64 64" aria-hidden="true">${glyph(g,"currentColor",4)}</svg><span>${short}</span></a>`).join("");
$("#version-badge").textContent = `PoE 2 ${D.meta.gameVersion} · ${D.meta.league}`;
$("#brand-sub").textContent = `${D.meta.gameVersion} · ${D.meta.league}`;
$("#researched-at").textContent = D.meta.researchedAt;

function buildCard(b){
 const tags=(b.tags||[]).slice(0,3);
 return `<article class="card build-card">${buildArt(b)}
  <div class="build-card-head"><h3>${tierBadge(b.tier)} <a href="#/build/${esc(b.id)}">${esc(b.name)}</a></h3>${favButton(b)}</div>
  <p class="muted card-sub">${esc(b.class)} · ${esc(b.ascendancy)} · ${esc(b.mainSkill)}</p>
  <p class="card-line">${esc(shortLine(b.summary,15))}</p>
  <div class="bars">${bar("Mapping",b.mapping)}${bar("Bossing",b.bossing)}</div>
  <p>${pills(b)}${b.detail&&b.detail.basis==="partial"?basisBadge(b.detail):""}</p>
  <div class="spacer"></div>
  <p>${tags.map(t=>`<span class="tag">${esc(t)}</span>`).join("")}${(b.tags||[]).length>3?`<span class="tag">+${b.tags.length-3}</span>`:""}</p></article>`;
}
/* card grid with medallion art for any named entry list */
function artCards(list, bodyKey="detail", subFn=null){
 return `<div class="grid">${list.map(e=>{
  const [g,deep,bright] = keyArt(e.name);
  return `<article class="card">
   <div class="card-head">${entryIcon(e)}<div><h3>${esc(e.name)}</h3>
   ${subFn?`<div class="sub">${subFn(e)}</div>`:""}</div></div>
   <p class="card-line">${esc(shortLine(e[bodyKey]||e.effect||e.note||"",20))}</p>
   ${String(e[bodyKey]||e.effect||e.note||"").split(/\s+/).length>20?more("Details",`<p>${esc(e[bodyKey]||e.effect||e.note||"")}</p>`):""}
   ${e.where?`<p class="small muted"><b>Where:</b> ${esc(e.where)}</p>`:""}
   ${e.test?`<p class="small"><b>What it tests:</b> ${esc(e.test)}</p>`:""}
   <p>${kindTag(e)}</p></article>`;}).join("")}</div>`;
}
function heroArt(){
 const id="hero"+(++uid);
 const emblems = Object.entries(CLASS_ART).map(([name,[deep,bright,accent,g]],i)=>{
   const x = 70 + i*86;
   return `<g transform="translate(${x},118)"><circle r="34" fill="${deep}" stroke="${bright}" stroke-width="2"/>
     <g transform="translate(-19,-19) scale(.6)">${glyph(g,bright,3.4)}</g></g>`;}).join("");
 return `<svg viewBox="0 0 900 210" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Atlas of the ten classes">
  <defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">
   <stop offset="0" stop-color="#1b1730"/><stop offset=".55" stop-color="#12151f"/><stop offset="1" stop-color="#0c0e13"/>
  </linearGradient></defs>
  <rect width="900" height="210" fill="url(#${id})"/>
  <g fill="none" stroke="#d9b45c" opacity=".18">
   <circle cx="450" cy="105" r="150"/><circle cx="450" cy="105" r="108"/><circle cx="450" cy="105" r="68"/>
   <path d="M0 168 Q180 128 360 156 T900 140"/><path d="M0 188 Q240 150 480 176 T900 164"/>
   <path d="M70 118 L156 118 L242 118 L328 118 L414 118 L500 118 L586 118 L672 118 L758 118 L844 118" stroke-dasharray="3 7" opacity=".8"/>
  </g>
  ${[[60,36],[180,22],[330,44],[560,26],[720,40],[840,24],[450,18]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="2.2" fill="#f0d48a" opacity=".8"/>`).join("")}
  <g transform="translate(418,8) scale(1)">${glyph("portal","#f0d48a",2.6)}</g>
  ${emblems}
 </svg>`;
}


/* ===== item detail tooltip + passive tree atlas (2026-12-15) ===== */
function bigItemArt(i){
 const [g,deep,bright]=keyArt(i.name);
 const med=medallion(g,deep,bright,"medallion item-med");
 const url=i.bigIconUrl||i.iconUrl;
 const attrs=tipAttrs(i.name,{entry:i});
 if(!url) return `<div class="item-art"${attrs}>${med}</div>`;
 return `<div class="item-art"${attrs}>${med}<img class="item-img" src="${esc(url)}" alt="${esc(i.name)} game item image" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()"></div>`;
}
function itemTooltip(i){
 const d=i.detail||{};
 const builds=D.builds.filter(b=>JSON.stringify(b.detail&&b.detail.keyUniques||[]).toLowerCase().includes(i.name.toLowerCase().split(" (")[0]));
 return `<div class="tooltip" role="group" aria-label="${esc(i.name)} item detail">
  <div class="tt-head"><div class="tt-name">${esc(i.name)}</div>
  <div class="tt-base">${esc(d.baseType||i.slot||"")}${d.itemClass?` · ${esc(d.itemClass)}`:""}</div></div>
  ${d.requirements?`<div class="tt-req">Requires ${esc(d.requirements)}</div>`:""}
  ${d.grantedSkill?`<div class="tt-skill">Grants skill: ${esc(d.grantedSkill)}</div>`:""}
  ${d.implicit?`<div class="tt-implicit">${esc(d.implicit)}</div><div class="tt-sep"></div>`:""}
  <ul class="tt-mods">${(d.mods||[]).map(m=>`<li>${esc(m)}</li>`).join("")}</ul>
  ${d.flavour?`<div class="tt-flavour">${esc(d.flavour)}</div>`:""}
  <div class="tt-meta">
   ${d.dropSource?`<p><b>Drop / source:</b> ${esc(d.dropSource)}</p>`:""}
   ${d.priceTier?`<p><b>Price tier:</b> ${esc(d.priceTier)}</p>`:""}
   ${i.whoUses?`<p><b>Who uses it:</b> ${esc(i.whoUses)}</p>`:""}
   ${builds.length?`<p><b>In build guides:</b> ${builds.map(b=>`<a href="#/build/${esc(b.id)}">${esc(b.name)}</a>`).join(" · ")}</p>`:""}
   ${i.alternatives?`<p><b>Alternatives:</b> ${esc(i.alternatives)}</p>`:""}
   <p class="small faint">Mods/requirements: ${esc(d.detailConfidence||"")} · <a href="${esc(d.detailSource||i.source||"#")}" target="_blank" rel="noopener">PoE2 Wiki source</a>${i.iconSource?` · Icon: ${esc(i.iconSource)}`:""}</p>
  </div></div>`;
}
function itemCard(i){
 return `<article class="card item-card">${bigItemArt(i)}
  <h3>${esc(i.name)}</h3>
  <div class="sub">${esc(i.slot||"")}${i.detail&&i.detail.baseType?` · base: ${esc(i.detail.baseType)}`:""}</div>
  <p class="card-line">${esc(shortLine(i.note||i.whyItMatters||"",18))}</p>
  <details class="item-detail"><summary>Full mods &amp; detail</summary>
  ${i.whyItMatters?`<p class="small">${esc(i.whyItMatters)}</p>`:""}${itemTooltip(i)}</details>
 </article>`;
}
function treeAtlas(){
 const a=D.passiveTreeAtlas; if(!a) return "";
 return `<h2>Passive Tree Planner</h2>
 <p><span class="pill warn">Tree data <b>1.0.0</b> · game <b>${esc(D.meta.gameVersion)}</b></span> <span class="pill">Points <b>123 base / 125 Conquerors</b></span></p>
 <p class="muted">Exact 1.0 tree from GGG's official export, with real node icons. Click to allocate — paths fill in automatically. Click an allocated attribute node to choose Strength / Dexterity / Intelligence (+5). Share via the address-bar link. Known gap: planner data is the 1.0.0 export, so the 1.0.1 Witch/Sorceress and trap clusters (Infinite Incantation, Harmony of Elements, Explosives Expert) are not in it yet; 1.0.1 did not change the Duelist or Sisters areas.</p>
 <p class="planner-links"><a class="planner-btn" href="${esc(a.plannerUrl)}" target="_blank" rel="noopener">Maxroll planner \u2197</a>
 <a class="planner-btn alt" href="${esc(a.officialUrl)}" target="_blank" rel="noopener">Official tree page \u2197</a></p>
 <div id="tree-planner"><p class="muted">Loading tree data…</p></div>
 <p class="small faint">Tree data and node art: GGG official poe2-skilltree-export 1.0.0. Unofficial fan site, not affiliated with or endorsed by Grinding Gear Games.</p>
 <div class="grid">${a.regions.map(r=>`<article class="card"><h3>${esc(r.name)}</h3><p>${esc(r.focus)}</p></article>`).join("")}</div>`;
}
let treeLoadPromise=null;
function loadTreePlanner(){
 const el=document.querySelector("#tree-planner");
 const ascPanels=document.querySelectorAll(".asc-tree-panel[data-build]");
 if(!el&&!ascPanels.length) return;
 if(!treeLoadPromise){
  const load=src=>new Promise((res,rej)=>{const s=document.createElement("script");s.src=src;s.onload=res;s.onerror=rej;document.head.appendChild(s);});
  treeLoadPromise=(async()=>{
   for(let i=1;i<=40;i++){ try{ await load("assets/tree-"+i+".js"); }catch(e){ break; } }
   if(!window.__TREE_PARTS||!window.__TREE_PARTS.length) throw new Error("no tree parts");
   for(let i=1;i<=10;i++){ try{ await load("assets/tree-art-"+i+".js"); }catch(e){ break; } }
   await load("assets/tree-planner.js");
  })();
 }
 treeLoadPromise.then(()=>{
  const data=JSON.parse(window.__TREE_PARTS.join(""));
  let art=null; try{ art=JSON.parse((window.__TREE_ART_PARTS||[]).join("")); }catch(e){}
  const el2=document.querySelector("#tree-planner");
  if(el2&&!el2.dataset.mounted){
   const rec={}; D.builds.forEach(b=>{ if(b.detail&&b.detail.treeAllocation) rec[b.id]={name:b.name,...b.detail.treeAllocation}; });
   window.TreePlanner.mount(el2,data,window.__passiveQuery||"",art,rec);
   el2.dataset.mounted="1";
  }
  document.querySelectorAll(".asc-tree-panel[data-build]").forEach(panel=>{
   if(panel.dataset.mounted) return;
   const b=D.builds.find(x=>x.id===panel.dataset.build);
   const ta=b&&b.detail&&b.detail.treeAllocation; if(!ta) return;
   window.TreePlanner.mountAscendancy(panel,data,art,{cls:ta.class,ascId:ta.ascendancy,
     ascName:ta.ascendancyName||b.ascendancy,allocatedIds:ta.ascendancyNodeIds,
     recommendedIds:ta.ascendancyNodeIds});
   panel.dataset.mounted="1";
  });
 }).catch(()=>{ const el2=document.querySelector("#tree-planner");
  if(el2) el2.innerHTML='<p class="notice error"><b>Tree data failed to load.</b> Use the Maxroll planner link above.</p>';
  document.querySelectorAll(".asc-tree-panel[data-build]").forEach(panel=>{
   panel.innerHTML='<p class="notice error"><b>Ascendancy tree failed to load.</b> Use the planner link above.</p>'; }); });
}
function ascendancyPanels(){
 return `<h2>Ascendancies by class</h2><p class="muted">Unlocked by Ascension Trials: 2 points per difficulty, 8 total. Node order is from the build guides.</p>
 <div class="grid">${D.classes.map(c=>{
   const orders=D.builds.filter(b=>b.class===c.name&&b.detail&&b.detail.ascendancyOrder&&b.detail.ascendancyOrder.length)
     .map(b=>`<p class="small"><b>${esc(b.ascendancy)} order</b> (<a href="#/build/${esc(b.id)}">${esc(b.name)}</a>): ${b.detail.ascendancyOrder.map(esc).join(" → ")}</p>`).join("");
   return `<article class="card"><h3>${esc(c.name)}</h3><div class="sub">${esc(c.attributes)} · ${esc(c.weapons)}</div>
   <p>${c.ascendancies.map(x=>`<span class="tag">${esc(x)}</span>`).join(" ")}</p>${orders||'<p class="small muted">No node order researched yet.</p>'}</article>`;}).join("")}</div>`;
}
/* ================= build detail rework: icons + sockets + roadmap ================= */
const cleanGem = name => String(name||"").replace(/\s*\(.*\)\s*$/,"").trim()
  .split(" / ")[0].split(" + ")[0].split(" -> ")[0].split(" — ")[0].trim()
  .replace(/\s*\(.*\)\s*$/,"").trim();
const supportBase = name => cleanGem(name).replace(/\s+(I|II|III|IV|V)$/,"").trim();
/* Main link = the gemLinks entry matching b.mainSkill, NOT gemLinks[0]:
   leveling-first builds (Cyclone Master at Arms) list the campaign skill
   first, and the tile/overview/roadmap must still show the real main. */
function mainLinkOf(b){
 const links=(b.detail&&b.detail.gemLinks)||[];
 const want=cleanGem(b.mainSkill).toLowerCase();
 return links.find(gl=>cleanGem(gl.skill).toLowerCase()===want)
  || links.find(gl=>{ const got=cleanGem(gl.skill).toLowerCase();
       return got && (want.includes(got) || got.includes(want)); })
  || links[0] || {skill:b.mainSkill,supports:[]};
}
function gemIconEntry(name){
 const clean = cleanGem(name);
 /* Display labels are not always gem names: "Level Charged Slash first",
    "Candlemaker's Incinerate", "Companion: Zekoa…", "Greentusk x2…".
    Try the label, then normalised variants, against the shared lookup. */
 const head = clean.split("(")[0].split(" or ")[0].split(" → ")[0]
  .split(",")[0].trim()
  .replace(/^(Optional later|Cheap optional|Variant-locked|Unique \w+[^:]*):\s*/i,"")
  .replace(/^\d+x\s+/i,"").trim();
 const variants = [clean, supportBase(name), head,
  head.replace(/^Level\s+/i,"").replace(/\s+and\s+.*$/i,"")
   .replace(/\s+first$/i,"").trim(),
  clean.replace(/^Candlemaker's\s+/i,""),
  clean.replace(/^Companion:.*$/i,"Tame Beast"),
  clean.replace(/\s+x\d+.*$/i,"").trim(),
  head.split(":")[0].trim(),
  clean.split(" — ")[0].trim(),
  clean.replace(/s$/,"")];
 for(const v of variants){
  const hit = (D.gemIcons||{})[v] || (D.gemIcons||{})[supportBase(v)];
  if(hit) return {name:clean, iconUrl:hit.iconUrl, iconSource:hit.iconSource};
 }
 const sk = skillByName(clean);
 if(sk && sk.iconUrl) return {name:clean, iconUrl:sk.iconUrl, iconSource:sk.iconSource};
 return {name:clean};
}
const gemIcon = (name,cls="",tipOpts={}) => entryIcon(gemIconEntry(name),cls,tipOpts);
const SUPPORT_COLORS = [
 [/fire|ignite|rage|brutal|melee|close combat|heft|overpower|armour|stun|slam|ancestral|war|blood|life|strength/i,"#e06a5e"],
 [/cold|ice|frost|freeze|lightning|chaos|spell|cast|curse|arcane|mana|clarity|elemental|penetration|exposure|efficiency|duration|area|concentrated|magnified|intelligence/i,"#84b3e8"],
 [/poison|trap|projectile|attack speed|rapid|fork|chain|ricochet|dexterity|evasion|movement|mobility|precision|critical|ambush|stealth|shade/i,"#7cc98a"],
];
function supportColor(name){
 for(const [re,c] of SUPPORT_COLORS) if(re.test(name)) return c;
 return "#d9b45c";
}
/* in-game style socket row: filled = support icon, empty = ring + orb hint */
function socketRow(supports, opts={}){
 const list = supports||[];
 const total = opts.total ?? Math.max(2, Math.min(5, list.length || 2));
 const shown = list.slice(0,total);
 const orbFor = n => n===3 ? "Lesser Jeweller's Orb" : n===4 ? "Greater Jeweller's Orb" : "Perfect Jeweller's Orb";
 let html = `<div class="socket-row${opts.mini?" mini":""}" role="list" aria-label="Support sockets">`;
 shown.forEach((s,i)=>{
  const e = gemIconEntry(s);
  const pickWhy=opts.build?((opts.build.detail||{}).gemPickOrder||[])
   .find(p=>p.gemType==="support"&&tipBase(p.pick.split(",")[0])===tipBase(s)&&
     cleanGem(p.forSkill||"")===cleanGem(opts.skill||"")):null;
  const attrs=tipAttrs(s,{kind:"Support gem",
   lines:[opts.skill?`Socketed in ${cleanGem(opts.skill)}`:"",`Socket ${i+1} of ${total}`,
     pickWhy?pickWhy.why:""]});
  const inner = e.iconUrl
   ? `<span class="socket filled"${attrs}><img src="${esc(e.iconUrl)}" alt="${esc(s)} support icon" loading="lazy" referrerpolicy="no-referrer" onerror="this.parentNode.classList.add('noimg');this.remove()"><i class="socket-init" style="color:${supportColor(s)}">${esc(s.trim()[0]||"?")}</i></span>`
   : `<span class="socket filled noimg"${attrs}><i class="socket-init" style="color:${supportColor(s)}">${esc(s.trim()[0]||"?")}</i></span>`;
  html += `${i?'<span class="socket-link" aria-hidden="true"></span>':""}<span class="socket-cell" role="listitem">${inner}<span class="socket-name">${esc(s)}</span></span>`;
 });
 for(let n=shown.length+1;n<=total;n++){
  const ord=n===1?"1st":n===2?"2nd":n===3?"3rd":n+"th";
  const hint=n<=2?"empty socket":`${ord} slot · ${orbFor(n).split(" ")[0]} orb`;
  html += `${n>1?'<span class="socket-link dim" aria-hidden="true"></span>':""}<span class="socket-cell empty"><span class="socket empty-ring"${tipAttrs("Empty support socket",{kind:"Support socket",lines:[n<=2?"Free socket — add a support gem.":ord+" socket needs a "+orbFor(n)+".",opts.skill?`For ${cleanGem(opts.skill)}`:""]})}></span><span class="socket-name faint">${hint}</span></span>`;
 }
 return html + "</div>";
}
function roleTag(gl,b){
 const n = gl.skill.toLowerCase();
 if(/optional|variant/.test(n)) return "Optional";
 if(cleanGem(gl.skill)===cleanGem(b.mainSkill) || b.mainSkill.toLowerCase().includes(cleanGem(gl.skill).toLowerCase())) return "Main skill";
 if(/herald|blasphemy|arctic armour|purity|wind dancer|ghost dance|shard scavenger|grim bargain|trinity|presence|sigil|banner|convalescence/.test(n)) return "Spirit / buff";
 if(/shroud|mark|bomb|offering|curse|despair|cull|intimidate|fortifying|infernal cry|escape/.test(n)) return "Utility";
 return "Damage";
}
/* ---- in-game Skills panel (G) style gem rows ----
   Reference layout: one row per skill, big skill socket on the left,
   smaller connected support sockets to its right, Spirit skills toggled
   on, weapon-set assignment shown per skill. Metadata is parsed only
   from the guide's own notes — nothing invented. */
const SPIRIT_KNOWN = [["Mana Remnants",30],["Blasphemy",60],["Eternal Rage",100],
 ["Herald of Ash",30],["War Banner",30],["Herald of Blood",30],["Herald of Ice",30],["Herald of Plague",30],
 ["Trinity",100],["Arctic Armour",30],["Wind Dancer",30],["Ghost Dance",30],
 ["Shard Scavenger",30],["Grim Bargain",60],["Withering Presence",30],["Attrition",30],["Berserk",30],
 ["Jagged Edge",30],["Cloak of Darkness",60],["Plague Bearer",30]];
function gemMeta(gl,b){
 const text=`${gl.skill} ${gl.notes||""} ${gl.note||""}`;
 const role=roleTag(gl,b);
 let spirit=null;
 for(const [name,val] of SPIRIT_KNOWN) if(gl.skill.includes(name)){ spirit=val; break; }
 if(spirit===null && role==="Spirit / buff"){
  const m=text.match(/(?:^|[(,]\s*|—\s*|:\s*)(\d+)\s*Spirit\b/);
  if(m) spirit=+m[1];
 }
 const ws=text.match(/weapon set\s*(\d)/i) || text.match(/\bset\s*(\d)\b/i);
 const tier=text.match(/\btier\s*([0-9]+|[IVX]+)\b/i);
 const lvl=gl.skill.match(/\((\d+)[^)]*\)/) || text.match(/\blevel\s*(\d+)\b/i);
 const granted=/granted by|grants skill/i.test(text);
 const socketed=/socket .*inside|inside Blasphemy/i.test(text);
 return {role,spirit,weaponSet:ws?ws[1]:null,
  tier:tier?tier[1]:null,level:lvl?lvl[1]:null,granted,socketed};
}
function gemPanelRow(gl,b){
 const meta=gemMeta(gl,b);
 const supports=gl.supports||[];
 const total=Math.max(2,Math.min(5,supports.length+(supports.length<5?1:0)));
 const chips=[`<span class="gem-chip role">${esc(meta.role)}</span>`];
 if(meta.level) chips.push(`<span class="gem-chip">Level ${esc(meta.level)}</span>`);
 if(meta.tier) chips.push(`<span class="gem-chip">Tier ${esc(meta.tier)}</span>`);
 if(meta.granted) chips.push(`<span class="gem-chip granted">Granted skill</span>`);
 if(meta.socketed) chips.push(`<span class="gem-chip granted">Socketed curse inside</span>`);
 if(meta.weaponSet) chips.push(`<span class="gem-chip weapon">Weapon Set ${esc(meta.weaponSet)}</span>`);
 else chips.push(`<span class="gem-chip weapon dim">Weapon Set: not specified</span>`);
 const spiritHtml=meta.spirit!==null
  ? `<span class="spirit-reserve"${tipAttrs("Spirit",{kind:"Reserved resource",lines:[meta.spirit+" Spirit reserved while this skill is active.","Right-click the skill in game to toggle it ON/OFF."]})}><i class="spirit-orb" aria-hidden="true"></i>${meta.spirit} Spirit</span>
     <span class="gem-toggle on">ON</span>`:"";
 const note=[gl.notes,gl.note].filter(Boolean).join(" ");
 return `<article class="gem-row${meta.spirit!==null?" is-spirit":""}">
  <div class="gem-row-main">
   <span class="skill-socket${meta.spirit!==null?" spirit":""}">${gemIcon(gl.skill,"lg",
     {kind:meta.role+" skill gem",lines:[note,
       supports.length?`Supports: ${supports.join(", ")}`:"",
       meta.spirit!==null?meta.spirit+" Spirit reserved while ON":"",
       meta.level?`Level ${meta.level}`:"",meta.tier?`Tier ${meta.tier}`:""]})}</span>
   <div class="gem-row-title"><h3>${esc(gl.skill)}</h3>
    <div class="gem-chips">${chips.join("")}</div>
    ${spiritHtml?`<div class="gem-spirit-line">${spiritHtml}</div>`:""}
   </div>
  </div>
  <div class="gem-row-supports">
   <div class="gem-supports-label">Support sockets <span>${supports.length}/${total}</span></div>
   ${socketRow(supports,{total,skill:gl.skill,build:b})}
   ${note?`<p class="gem-note">${esc(shortLine(note,18))}</p>
   ${note.split(/\s+/).length>18?more("Full note",`<p class="small">${esc(note)}</p>`):""}`:""}
  </div>
 </article>`;
}
/* ---- suggested in-game skill slot bar + gem level-up priority ---- */
function skillBarPanel(b){
 const bar=b.detail&&b.detail.skillBar;
 if(!bar||!(bar.slots||[]).length) return "";
 const byKey={}; bar.slots.forEach(s=>{byKey[s.key]=s;});
 const cell=key=>{
  const s=byKey[key];
  if(!s) return `<div class="skill-slot empty" role="listitem"${tipAttrs(key+" — empty slot",{kind:"Skill slot",lines:["No skill assigned to this key in the suggested layout."]})}>
    <span class="skill-slot-icon empty-icon" aria-hidden="true"></span>
    <span class="skill-slot-key">${esc(key)}</span></div>`;
  return `<div class="skill-slot" role="listitem">
    <span class="skill-slot-icon">${gemIcon(s.skill,"",{kind:"Skill slot · "+key,
      lines:[s.use,s.stage?`Stage: ${s.stage}`:"",`Press ${key}`]})}</span>
    <span class="skill-slot-key">${esc(key)}</span></div>`;
 };
 const extras=bar.slots.filter(s=>/^(Ctrl\+|Auto)/.test(s.key));
 const spiral=`<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 24c0-3 5-3 5 1 0 5-7 6-10 2-4-5 1-12 8-12 8 0 13 8 10 15-3 8-14 10-20 4" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><circle cx="24" cy="24" r="2.2" fill="currentColor"/></svg>`;
 return `<div class="skill-bar-wrap">
  <div class="skill-bar-head"><h4>Skill slots — which key to press</h4>
   <span class="gem-chip weapon">Suggested keybinds, not official</span></div>
  <div class="skill-bar hud-frame" role="list" aria-label="Suggested skill slot bar, in-game bottom bar layout">
   <div class="hud-ornament" aria-hidden="true">${spiral}</div>
   <div class="hud-rows">
    <div class="hud-row hud-top">${["LMB","MMB","RMB"].map(cell).join("")}</div>
    <div class="hud-row hud-bottom">${["Q","E","R","T","F"].map(cell).join("")}</div>
   </div>
   <div class="hud-orb" aria-hidden="true"></div>
  </div>
  ${extras.length?`<div class="hud-extras" aria-label="Second skill set and automatic skills">
   <span class="hud-extras-label">Ctrl set / auto</span>
   ${extras.map(s=>`<span class="hud-extra${s.key==="Auto"?" auto":""}">
     ${gemIcon(s.skill,"",{kind:"Skill slot · "+s.key,lines:[s.use,s.stage?`Stage: ${s.stage}`:""]})}<span class="skill-slot-key">${esc(s.key)}</span>
     <b>${esc(cleanGem(s.skill))}</b><small>${esc(s.stage)}</small></span>`).join("")}
  </div>`:""}
  <ul class="hud-legend">
   ${bar.slots.map(s=>`<li><span class="skill-slot-key">${esc(s.key)}</span>
    <b>${esc(cleanGem(s.skill))}</b><small>${esc(s.stage)}</small></li>`).join("")}
  </ul>
  <p class="small muted">${esc(bar.note)}</p>
  ${(bar.rotation||[]).length?`<div class="skill-rotation"><b>Rotation</b>
   <ol>${bar.rotation.map(r=>`<li>${esc(r)}</li>`).join("")}</ol></div>`:""}
 </div>`;
}
function gemLevelPanel(b){
 const rows=(b.detail&&b.detail.gemLevelGuide)||[];
 if(!rows.length) return "";
 const badge=p=>/highest/.test(p)?"lvl-high":/never|do not/i.test(p)?"lvl-never":/low|optional/i.test(p)?"lvl-low":"lvl-mid";
 return `<div class="gem-level-wrap">
  <div class="skill-bar-head"><h4>Gem level-up priority — level up / keep low / do not level</h4></div>
  ${detailList(b.detail.gemLevelNote||"")}
  <div class="table-wrap"><table class="gem-level-table">
   <thead><tr><th>Skill</th><th>Priority</th><th>Action</th><th>Target level</th><th>Requirement</th><th>Quality (Prism)</th><th>Why</th></tr></thead>
   <tbody>${rows.map(r=>`<tr>
    <td><span class="gem-level-skill">${gemIcon(r.skill,"",{kind:"Gem level-up",lines:[
      `Priority: ${r.priority}`,`Action: ${r.action}`,`Target level: ${r.target}`,
      `Requirement: ${r.requirement}`,`Quality: ${r.quality}`,r.why]})}<b>${esc(r.skill)}</b></span></td>
    <td><span class="lvl-badge ${badge(r.priority+" "+r.action)}">${esc(r.priority)}</span></td>
    <td>${esc(r.action)}</td><td>${esc(r.target)}</td>
    <td>${esc(r.requirement)}</td><td>${esc(r.quality)}</td>
    <td class="small">${esc(shortLine(r.why,24))}</td></tr>`).join("")}</tbody>
  </table></div>
 </div>`;
}
/* Gemstones wiki (top-level D.gemWiki; Jack 2026-12-26 correction:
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
function gemPanel(b,pickOrderHtml=""){
 const links=(b.detail&&b.detail.gemLinks)||[];
 if(!links.length) return '<p class="muted">No gem links recorded yet.</p>';
 const SUPPORT_SPIRIT={"Cannibalism II":30,"Cannibalism I":15,"Deadly Herald":20};
 const spiritTotal=links.reduce((sum,gl)=>sum+(gemMeta(gl,b).spirit||0)+
  (gl.supports||[]).reduce((s,x)=>s+(SUPPORT_SPIRIT[x]||0),0),0);
 const supportCount=links.reduce((sum,gl)=>sum+(gl.supports||[]).length,0);
 const subtabs=[["skill-bar","Skill Bar"],["gem-menu","Gem Menu"],
  ["level-up","Level Up"],
  ["pick-order","Pick Order"]];
 return `<div class="gem-panel" aria-label="Skills panel">
  <div class="gem-panel-head">
   <div><span class="gem-panel-key" aria-hidden="true">G</span>
    <div><h3>Skills</h3><small>Skill bar + gem menu — same layout as in game</small></div></div>
   <div class="gem-panel-stats">
    <span><b>${links.length}</b> skills</span>
    <span><b>${supportCount}</b> supports</span>
    ${spiritTotal?`<span class="spirit-total"><i class="spirit-orb" aria-hidden="true"></i><b>${spiritTotal}</b> Spirit listed</span>`:""}
   </div>
  </div>
  <div class="subtabs" role="tablist" aria-label="Gem Links sections">
   ${subtabs.map(([key,label],i)=>`<button class="subtab${i===0?" active":""}" role="tab"
     aria-selected="${i===0}" data-subtab="${key}">${label}</button>`).join("")}
  </div>
  <section class="subtab-panel" data-subpanel="skill-bar">
   ${skillBarPanel(b)}
  </section>
  <section class="subtab-panel" data-subpanel="gem-menu" hidden>
   <div class="gem-panel-legend">
    <span><i class="legend-skill"></i> Skill gem</span>
    <span><i class="legend-support"></i> Support gem</span>
    <span><i class="legend-empty"></i> Empty / next Jeweller's slot</span>
    <span>Right-click a Spirit skill in game to turn it ON</span>
   </div>
   <div class="gem-rows">${links.map(gl=>gemPanelRow(gl,b)).join("")}</div>
  </section>
  <section class="subtab-panel" data-subpanel="level-up" hidden>
   ${gemLevelPanel(b)}
  </section>
  <p class="small"><a class="planner-btn alt" href="#/gems">Gemstones menu — uncut gemstone item level requirements</a></p>
  <section class="subtab-panel" data-subpanel="pick-order" hidden>
   ${pickOrderHtml||'<p class="muted">No gem pick order recorded yet.</p>'}
  </section>
 </div>`;
}
const checkList = (arr,mark="✓") => `<ul class="check-list">${(arr||[]).map(x=>
 `<li><span class="check-mark" aria-hidden="true">${mark}</span><span>${esc(cap(shortLine(x,22)))}</span></li>`).join("")}</ul>`;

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
function stepCards(arr,glyphName="steps"){
 return `<ol class="step-cards">${(arr||[]).map((x,i)=>{
  const full=String(x).replace(/^\d+\.\s*/,"");
  const head=full.split(/[:—–-]\s/)[0];
  const hasHead=head.length<42 && head.length<full.length;
  return `<li class="step-card"><span class="step-num">${i+1}</span>
   <div><b>${esc(hasHead?head:shortLine(full,10))}</b>
   ${hasHead?`<div class="small muted">${esc(shortLine(full.slice(head.length).replace(/^[:—–-]\s*/,""),20))}</div>`:""}
   ${full.split(/\s+/).length>26?more("Full detail",detailList(full)):""}</div></li>`;}).join("")}</ol>`;
}
function ascendancyChips(order){
 if(!(order||[]).length) return '<p class="muted">No ascendancy order researched yet.</p>';
 return `<div class="asc-steps">${order.map((a,i)=>{
  const name=a.split(" (")[0].split(" — ")[0];
  const note=(a.match(/\(([^)]*)\)/)||[])[1]||a.split(" — ")[1]||"";
  const optional=/^optional/i.test(a);
  return `${i&&!optional?'<span class="asc-arrow" aria-hidden="true">→</span>':""}
  <span class="asc-step"${tipAttrs(name,{kind:optional?"Optional alternative, replaces a pick, not an extra notable":"Ascendancy node · pick "+(i+1),lines:[note,a!==name?a:""]})}><span class="asc-num">${optional?"alt":i+1}</span><span><b>${esc(name)}</b>
  ${note?`<small>${esc(shortLine(note,9))}</small>`:""}</span></span>`;}).join("")}</div>`;
}
/* ---- Gameplay Steps tab (detail.gameplaySteps; Soul Bank Lich, Oro Fire Eviscerate) ----
   Exact buttons in order: pack/rare/boss cards with skill icons and full
   numbered steps (never truncated), timing/defence/practice rules, then
   early-level gameplay per band — what to press first, checklist second.
   Only builds carrying gameplaySteps data get the tab. */
function gameplayPanel(b){
 const g=b.detail&&b.detail.gameplaySteps;
 if(!g) return "";
 const skillRow=(skills,ctx="")=>`<div class="game-skills">${(skills||[]).map((s,i)=>
  `${i?'<span class="asc-arrow" aria-hidden="true">→</span>':""}
   <span class="game-skill">${gemIcon(s,"sm",{lines:[ctx?`Gameplay: ${ctx}`:""]})}<b>${esc(s)}</b></span>`).join("")}</div>`;
 const steps=arr=>`<ol class="game-steps">${(arr||[]).map((s,i)=>
  `<li><span class="step-num">${i+1}</span><span>${esc(s)}</span></li>`).join("")}</ol>`;
 const play=(g.play||[]).map(p=>`<article class="card game-card">
   <div class="game-head"><h3>${esc(p.title)}</h3><span class="tag">${esc(p.tag||"")}</span></div>
   ${skillRow(p.skills,p.title)}${steps(p.steps)}
   ${p.rule?`<p class="game-rule"><b>Rule:</b> ${esc(p.rule)}</p>`:""}</article>`).join("");
 const rules=(g.rules||[]).map(r=>`<article class="card">
   <h3>${esc(r.mark||"✓")} ${esc(r.title)}</h3>${checkList(r.items,r.mark||"✓")}</article>`).join("");
 const early=(g.early||[]).map(e=>`<article class="card game-card">
   <div class="game-head"><h3><span class="tag game-band">${esc(e.band)}</span> ${esc(e.title)}</h3>
   <span class="tag">${esc(e.tag||"")}</span></div>
   ${skillRow(e.skills,e.band+" "+e.title)}
   <h4>Press this</h4>${steps(e.press)}
   ${(e.check||[]).length?`<h4>Checklist</h4>${checkList(e.check)}</article>`:"</article>"}`).join("");
 return `<h2>Gameplay steps — exact buttons</h2>
  <p class="small muted">${esc(g.note||"")}</p>${play}
  <div class="grid">${rules}</div>
  <h2>Early levels — gameplay step by step</h2>
  <p class="small muted">${esc(g.earlyNote||"")}</p>${early}`;
}
/* ---- Start -> Endgame roadmap, derived from existing detail only ---- */
const ROAD_STAGES = [
 ["Act 1","Levels ~1–15","sword"],["Act 2","Levels ~16–27 · 1st ascendancy","wings"],
 ["Act 3","Levels ~28–40 · 2nd ascendancy","shield"],["Acts 4–6","Levels ~41–65","portal"],
 ["First maps","Waystone T1–T5","map"],["Early endgame","Waystone T6–T10","atlas"],
 ["Late maps","Waystone T11–T15","castle"],["Pinnacle","Boss endgame","crown"],
];
function stageOfText(t){
 const s=String(t||"").toLowerCase();
 if(/pinnacle|arbiter|simulacrum/.test(s)) return 7;
 if(/late maps|t11|t12|t13|t14|t15|t16/.test(s)) return 6;
 if(/early endgame|t6|t7|t8|t9|t10/.test(s)) return 5;
 if(/early maps|first maps|mapping|waystone|maps:/.test(s)) return 4;
 if(/acts 4|act 4|act 5|act 6|acts 4-6|acts 4–6|late campaign/.test(s)) return 3;
 if(/act 3/.test(s)) return 2;
 if(/act 2|first trial|1st ascendancy|first ascendancy/.test(s)) return 1;
 if(/act 1|level 1|starting/.test(s)) return 0;
 const lvl=(s.match(/(?:levels?|char|area)\s*~?(\d+)/)||[])[1];
 if(lvl){ const n=+lvl;
  return n<=15?0:n<=27?1:n<=40?2:n<=65?3:n<=75?4:5; }
 if(/endgame/.test(s)) return 5;
 return -1;
}
function roadmap(b){
 const d=b.detail||{};
 const main={...mainLinkOf(b)};
 const extraSupports=(d.gemPickOrder||[]).filter(p=>p.gemType==="support"&&cleanGem(p.forSkill||"")===cleanGem(main.skill))
  .flatMap(p=>p.pick.split(",").map(x=>x.replace(/\s*\(3rd support\)/,"").trim()))
  .filter(x=>x&&!/upgrade|then/i.test(x)&&!(main.supports||[]).includes(x));
 main.supports=[...(main.supports||[]),...extraSupports].slice(0,5);
 const secondaryAll=(d.gemLinks||[]).filter(gl=>gl.skill!==main.skill);
 const secondaryFor=i=>{
  if(i===0){
   const levelling=secondaryAll.filter(gl=>/levelling|level 1-21|level 1-40/i.test(gl.notes||gl.note||""));
   if(levelling.length) return levelling.slice(0,3);
  }
  return secondaryAll.slice(0,3);
 };
 const ta=d.treeAllocation||{};
 const totalPts=ta.points||0;
 const frac=[.16,.32,.48,.7,.84,.93,1,1];
 const socketsAt=[2,2,3,3,4,4,5,5];
 const ascAt={1:0,2:1,3:2,5:3};
 const generic=[
  ["Cut main skill first","Movement-speed boots","Spirit skull: Act 1 (+30)"],
  ["1st Ascension Trial","Upgrade weapon base","Keep resistances climbing"],
  ["Spirit skull: Act 3 (+30)","3rd socket: Lesser Jeweller's Orb (area 25+)","Life + resistances on rares"],
  ["Spirit skull: Act 5 (+40)","4th socket: Greater Jeweller's Orb (area 45+)","Cap resistances before maps"],
  ["Cap elemental resistances 75%","Run Waystones boss-first","Reforge 3 same-tier Waystones up"],
  ["Atlas points + one mechanic deep","5th socket: Perfect Jeweller's Orb (area 65+)","Upgrade weakest slot first"],
  ["Chase endgame weapon / uniques","Jewels + quality upgrades","Deathless sustain check"],
  ["Caps checked, single-target plan ready","Six fail-on-death maps — no deaths","Pinnacle order by boss test"],
 ];
 const levelingByStage=ROAD_STAGES.map(()=>[]);
 (d.leveling||[]).forEach(line=>{ const s=stageOfText(line); if(s>=0) levelingByStage[s].push(line); });
 const picksByStage=ROAD_STAGES.map(()=>[]);
 (d.gemPickOrder||[]).forEach(p=>{ const s=stageOfText(p.when+" "+p.pick); if(s>=0) picksByStage[s].push(p); });
 const gear=d.gearBySlot||[];
 const gearForStage=i=>{
  if(i===7) return (d.keyUniques||[]).filter(u=>!/^(none|optional|cheap|variant|unique charms|unique jewels|from nothing diamond)/i.test(u)).slice(0,3).map(u=>({slot:cleanGem(u.split(" — ")[0]),icon:gemIconEntry(u.split(" — ")[0]),chips:[]}));
  const picks=[0,1,2,3,0,1,0,0][i];
  return gear.slice(picks,picks+2).map(g=>({slot:g.slot,icon:{name:g.slot,iconUrl:g.iconUrl,iconSource:g.iconSource},
   chips:String(g.priorities||"").split(/[,;]/).map(x=>x.trim()).filter(Boolean).slice(0,2)}));
 };
 const cards=ROAD_STAGES.map(([title,range,g],i)=>{
  const stageSkill=(d.roadmapStageSkills||[])[i];
  const stageMain=stageSkill?((d.gemLinks||[]).find(gl=>cleanGem(gl.skill)===cleanGem(stageSkill))||main):main;
  /* Early roadmap stages show early support tiers, not endgame tiers:
     Act 1-2 tier I, Act 3 up to tier II (audit 2027-01-02). */
  const stageSupports=(stageMain.supports||[]).map(x=>{
   if(i<=1) return x.replace(/\s+(II|III)$/," I");
   if(i===2) return x.replace(/\s+III$/," II");
   return x;
  });
  const ascIdx=ascAt[i];
  const asc=ascIdx!==undefined?(d.ascendancyOrder||[])[ascIdx]:null;
  const checks=[...levelingByStage[i].slice(0,2).map(x=>shortLine(x.replace(/^[^:]{0,28}:\s*/,""),16)),
                ...generic[i]].slice(0,4);
  const picks=picksByStage[i].filter(p=>p.gemType!=="jeweller").slice(0,3);
  const pts=totalPts?Math.round(totalPts*frac[i]):0;
  return `<article class="card road-card">
   <div class="road-head"><span class="road-node">${medallion(g,"#22283a","#d9b45c","medallion sm",
     {name:title,kind:"Roadmap stage "+(i+1),lines:[range]})}</span>
    <div><h3>${i+1}. ${title}</h3><div class="sub">${range}</div></div>
    ${pts?`<span class="pill road-pts">~${pts} passive pts</span>`:""}</div>
   <div class="road-skill">${gemIcon(stageMain.skill,"lg",{kind:"Main skill",lines:[
      `Stage: ${title} (${range})`,
      (stageMain.supports||[]).length?`Supports: ${(stageMain.supports||[]).join(", ")}`:""]})}
    <div class="road-skill-body"><b>${esc(cleanGem(stageMain.skill))}</b>
    ${socketRow(stageSupports.slice(0,socketsAt[i]),{total:socketsAt[i],mini:true,skill:stageMain.skill})}</div>
    ${secondaryFor(i).length?`<div class="road-secondary">${secondaryFor(i).map(gl=>gemIcon(gl.skill,"sm",
      {kind:"Also running",lines:[gl.notes||gl.note||"",(gl.supports||[]).length?`Supports: ${gl.supports.join(", ")}`:""]})).join("")}</div>`:""}
   </div>
   ${picks.length?`<div class="road-picks">${picks.map(p=>`${gemIcon(p.pick.split(",")[0].split(" then ")[0],"sm",
     {kind:"Gem pick · "+p.when,lines:[p.pick,p.forSkill?`For ${p.forSkill}`:"",p.why]})}<span><b>${esc(shortLine(p.pick,7))}</b> <span class="faint">${esc(p.when)}</span></span>`).join("")}</div>`:""}
   ${asc?`<p class="road-asc"><span class="tag">Ascendancy</span> <b>${esc(asc.split(" (")[0].split(" — ")[0])}</b></p>`:""}
   <div class="road-gear">${gearForStage(i).map(g=>`<span class="road-gear-slot">${entryIcon(g.icon,"sm",
     {kind:"Gear · "+title,lines:g.chips})}<span><b>${esc(shortLine(g.slot,5))}</b>${g.chips.length?`<small>${esc(g.chips.join(" · "))}</small>`:""}</span></span>`).join("")}</div>
   ${checkList(checks)}
   ${!levelingByStage[i].length&&i<4?'<p class="small faint">Stage detail thin in guide — milestones above are general.</p>':""}
  </article>`;}).join("");
 return `<div class="notice"><b>Start → Endgame.</b> One path: creation to pinnacle. Derived from this guide's leveling, gem order, gear and tree stages.</div>
  <div class="roadmap">${cards}</div>
  <p class="small">Resistance checkpoints above: <a href="#/resistances">Resistance Guide</a> — penalty by act, cap targets, where to get it.</p>
  <div class="btn-row"><a class="planner-btn" href="#/passive?b=${esc(b.id)}&s=leveling">Tree: leveling stage</a>
  <a class="planner-btn alt" href="#/passive?b=${esc(b.id)}&s=endgame">Tree: endgame</a></div>`;
}

const views = {
 dashboard(){
  const s = D.builds.filter(b=>b.tier==="S");
  const picks = D.builds.filter(b=>b.difficulty==="Easy"&&b.budget==="Low");
  return `<div class="hero">${heroArt()}<div class="hero-body">
   <h2>PoE 2 1.0 — Conquerors of Wraeclast</h2>
   <p class="card-line">${esc(shortLine(D.meta.disclaimer,14))}</p>
   <div class="btn-row"><a class="btn" href="#/beginner">Start: Beginner Path</a>
   <a class="btn secondary" href="#/builds">Browse ${D.builds.length} builds</a></div></div></div>
  <div class="stats">
   <div class="stat"><b>${D.classes.length}</b>Classes</div>
   <div class="stat"><b>${D.classes.reduce((a,c)=>a+c.ascendancies.length,0)}</b>Ascendancies</div>
   <div class="stat"><b>${D.builds.length}</b>Builds</div>
   <div class="stat"><b>${D.skills.length}</b>Skills</div>
   <div class="stat"><b>${D.sources.length}</b>Sources</div>
  </div>
  <h2>S-tier starters</h2>
  <div class="grid">${s.map(buildCard).join("")}</div>
  <h2>Beginner picks</h2>
  <div class="grid">${picks.slice(0,3).map(buildCard).join("")}</div>
  <h2>Latest patch</h2>${artCards(D.patches.slice(0,2).map(p=>({...p,name:p.version+" — "+p.title})),"detail",p=>esc(p.date))}`;
 },
 beginner(){
  const bp=D.beginnerPath||{stages:[],steps:[]};
  const picks=D.builds.filter(b=>b.difficulty==="Easy"&&b.budget==="Low");
  const stageGlyphs=["compass","sword","shield","portal","map","atlas","crown"];
  const steps=(bp.steps||[]).map((st,i)=>`
   <article class="card stage">
   <div class="stage-top"><div class="stage-num">${i}</div><h3>${esc(st.title)}</h3></div>
   ${ulist(st.detail)}</article>`).join("");
  const stages=bp.stages.map((st,i)=>{
   const g=stageGlyphs[i]||"gem";
   return `<article class="card stage">${banner(g,"#22283a","#d9b45c","#e07a4a","art-banner",st.title+" artwork")}
   <div class="stage-top"><div class="stage-num">${i}</div><h3>${esc(st.title)}</h3></div>
   <p>${kindTag(st)}</p>${olist(st.bullets)}</article>`;}).join("");
  return `<div class="notice"><b>New character → pinnacle bosses.</b> ${esc(shortLine(bp.intro||"",28))}</div>
  <h2>10 steps</h2>
  <div class="timeline">${steps}</div>
  <h2>Beginner-safe starters</h2>
  <div class="grid">${picks.map(buildCard).join("")}</div>
  ${gapsBlock(bp.gaps,bp.sources)}
  <details class="gaps"><summary>Stage summary (7 stages)</summary>
  <div class="timeline">${stages}</div></details>
  <div class="btn-row"><a class="btn secondary" href="#/builds">Browse all builds</a>
  <a class="btn secondary" href="#/mechanics">Mechanics</a><a class="btn secondary" href="#/resistances">Resistance Guide</a><a class="btn secondary" href="#/charms">Charms Guide</a><a class="btn secondary" href="#/crafting">Crafting</a></div>`;
 },
 favorites(){
  const ids=localFavoritesOf(LOCAL_STORE);
  const favs=ids.map(id=>D.builds.find(b=>b.id===id)).filter(Boolean);
  return `<div class="notice"><b>${esc(localActiveName())} favorites.</b>
   <ul class="detail-list">
    <li>Local profile only, saved in this browser</li>
    <li>No account, no server, no sync to phone or other PC</li>
    <li>Click a build card title to open the build</li>
    <li>Click ★ Favorite again to remove it</li>
   </ul>
   <div class="btn-row"><a class="btn secondary" href="#/tiers">Tier List</a>
   <a class="btn secondary" href="#/login">${LOCAL_STORE.session?"Profile / Logout":"Local Login"}</a></div></div>
  ${favs.length?`<p class="result-count">${favs.length} favorite build${favs.length===1?"":"s"}</p>
   <div class="grid">${favs.map(buildCard).join("")}</div>`
   :`<article class="card empty-state"><h2>No favorite builds yet</h2>
     <ul class="detail-list">
      <li>Open Tier List or Builds</li>
      <li>Click ☆ Favorite on a build</li>
      <li>Come back here, click the build to open it</li>
     </ul>
     <div class="btn-row"><a class="btn" href="#/tiers">Open Tier List</a>
     <a class="btn secondary" href="#/builds">Browse Builds</a></div></article>`}`;
 },
 login(){
  const logged=LOCAL_STORE.session&&LOCAL_STORE.profiles[LOCAL_STORE.session];
  const names=Object.values(LOCAL_STORE.profiles).map(p=>p.name);
  return `<div class="notice"><b>Local login only.</b>
   <ul class="detail-list">
    <li>Profile and favorites saved in this browser only</li>
    <li>No account, no email, no server, no sync</li>
    <li>PIN is hashed, not stored as plain text</li>
    <li>Forgot PIN: create a new profile name, old favorites stay locked in old profile</li>
   </ul></div>
  <article class="card profile-card">
   <h2>${logged?`Logged in: ${esc(logged.name)}`:"Guest mode"}</h2>
   <p class="muted">${localFavoritesOf(LOCAL_STORE).length} favorite build(s) for ${esc(localActiveName())}.</p>
   ${names.length?`<p><b>Profiles on this browser:</b> ${names.map(esc).join(", ")}</p>`:""}
   <form id="local-login-form">
    <label>Profile name<input id="local-name" type="text" autocomplete="username" maxlength="40" required placeholder="Jack"></label>
    <label>PIN<input id="local-pin" type="password" autocomplete="current-password" inputmode="numeric" minlength="4" maxlength="32" required placeholder="4+ digits"></label>
    <p id="local-login-msg" class="small" aria-live="polite"></p>
    <div class="btn-row">
     <button class="btn" type="submit">Login / Create profile</button>
     <button class="btn secondary" type="button" id="local-guest">Use Guest</button>
     ${logged?`<button class="btn secondary" type="button" id="local-logout">Logout</button>`:""}
     <a class="btn secondary" href="#/favorites">Open Favorites</a>
    </div>
   </form>
  </article>`;
 },

 tiers(){
  const rows = ["S","A","B"].map(t=>`<div class="tier-row"><div class="tier-label tier-${t}">${t}</div><div class="tier-items">${
    D.builds.filter(b=>b.tier===t).map(b=>`<span class="tier-item"><a href="#/build/${esc(b.id)}">${buildMedallion(b,true)}<span>${esc(b.name)}<small>${esc(b.class)} · ${esc(b.ascendancy)}</small></span></a>${favButton(b,"fav-btn-sm")}</span>`).join("")||'<span class="muted">—</span>'}</div></div>`).join("");
  const classes = D.classes.map(c=>{
   const [deep,bright,accent,g] = artForClass(c.name);
   return `<article class="card">${banner(g,deep,bright,accent,"art-banner",c.name+" heraldry")}
   <h3>${tierBadge(c.tier)} ${esc(c.name)}</h3>
   <p class="muted" style="margin-top:0">${esc(c.attributes)} · ${esc(c.weapons)}</p>
   <p class="card-line">${esc(shortLine(c.playstyle,14))}</p>
   <p><a class="planner-btn alt" href="#/gear/${esc(c.name)}">Gear: ${esc(c.name)}</a></p>
   <div class="bars">${bar("Beginner",c.beginner)}</div>
   <div class="asc-chips">${c.ascendancies.map(a=>`<span class="asc-chip"${tipAttrs(a,{kind:c.name+" ascendancy",
     lines:[c.playstyle,"Unlocked with Ascension Trial points (2 per trial, 8 total)."]})}>${medallion(g,deep,bright,"medallion sm")}${esc(a)}</span>`).join("")}</div>
   </article>`;}).join("");
  return `<div class="notice"><b>S</b> top · <b>A</b> strong · <b>B</b> solid — launch-week opinion, hotfixes move tiers. <a href="#/sources">Sources</a></div>
  ${rows}
  <h2>Classes &amp; ascendancies</h2><div class="grid wide">${classes}</div>`;
 },
 builds(){
  const uniq = k => [...new Set(D.builds.map(b=>b[k]))].sort();
  const sel = (id,label,vals)=>`<label>${label}<select id="f-${id}"><option value="">All</option>${vals.map(v=>`<option>${esc(v)}</option>`).join("")}</select></label>`;
  return `
  <div class="filters">
   <label class="f-search">Search<input id="f-q" type="search" placeholder="Build, skill, ascendancy"></label>
   <label class="toggle"><input type="checkbox" id="f-beginner"> Beginner-friendly</label>
   ${sel("class","Class",uniq("class"))}
   <label>Sort by<select id="f-sort">
     <option value="tier">Tier (S first)</option><option value="mapping">Mapping</option>
     <option value="bossing">Bossing</option><option value="budget">Budget (low first)</option>
     <option value="name">Name</option></select></label>
  </div>
  <div class="btn-row" style="margin-top:0">
    <button class="btn secondary" id="f-more" aria-expanded="false">More filters</button>
    <button class="btn secondary" id="f-reset">Reset filters</button>
  </div>
  <div class="filters" id="f-advanced" hidden>
   ${sel("ascendancy","Ascendancy",uniq("ascendancy"))}${sel("mainSkill","Main skill",uniq("mainSkill"))}
   ${sel("budget","Budget",uniq("budget"))}${sel("difficulty","Difficulty",uniq("difficulty"))}
   ${sel("tier","Tier",uniq("tier"))}${sel("version","Version",uniq("version"))}
   <label>Min mapping<select id="f-mapping"><option value="0">Any</option><option>3</option><option>4</option><option>5</option></select></label>
   <label>Min bossing<select id="f-bossing"><option value="0">Any</option><option>3</option><option>4</option><option>5</option></select></label>
  </div>
  <div id="active-chips" aria-live="polite"></div>
  <p id="build-count" class="result-count"></p><div id="build-grid" class="grid"></div>`;
 },
 build(id, openTab){
  const b = D.builds.find(x=>x.id===id);
  if(!b) return `<div class="notice error"><b>Build not found.</b> <a href="#/builds">Back to all builds</a></div>`;
  const d = b.detail||{};
  const tab = openTab||"roadmap";
  const [deep,bright,accent] = artForClass(b.class);
  const mainLink=mainLinkOf(b);
  const prog = b.progression ? `<div class="timeline">
   ${[["Stage 1 · Leveling (Acts 1–6)",b.progression.leveling,"sword"],
      ["Stage 2 · Early maps",b.progression.earlyMaps,"map"],
      ["Stage 3 · Endgame",b.progression.endgame,"crown"]].map(([t,arr,g],i)=>`
    <article class="card stage">
     <div class="stage-top"><span class="stage-num">${i+1}</span>${medallion(g,deep,bright,"medallion sm",
       {name:t,kind:"Progression stage",lines:(arr||[]).slice(0,3)})}<h3>${t}</h3></div>
     ${checkList(arr)}</article>`).join("")}
   </div><p class="small muted">${esc(b.progression.kind)} — ${esc(shortLine(b.progression.note,18))}
   General journey: <a href="#/beginner">Beginner Path</a></p>`
   : '<p class="muted">No progression recorded yet.</p>';
  const gemPickOrder = (()=>{ const steps=d.gemPickOrder||[]; if(!steps.length) return "";
   const groups=[["skill","Skill gems"],["spirit","Spirit gems"],["support","Support gems"],["jeweller","Sockets (Jeweller's Orbs)"]];
   const basis=d.gemPickOrderBasis||"derived";
   const groupHtml=groups.map(([type,label])=>{
    const rows=steps.filter(s=>s.gemType===type); if(!rows.length) return "";
    return `<h3>${label}</h3><ol class="pick-list">${rows.map(s=>{
     const pickName=s.pick.split(",")[0].split(" then ")[0];
     return `<li><span class="pick-num">${s.order}</span>${gemIcon(type==="jeweller"?"Uncut Support Gem":pickName,"sm",
      {kind:"Gem pick "+s.order+" · "+s.when,lines:[s.pick,s.forSkill?`For ${s.forSkill}`:"",s.why]})}
      <div><b>${esc(s.pick)}</b>${s.forSkill?` <span class="muted">→ ${esc(s.forSkill)}</span>`:""}
      <span class="tag">${esc(s.when)}</span><div class="small muted">${esc(shortLine(s.why,16))}</div></div></li>`;}).join("")}</ol>`;}).join("");
   return `<article class="card pick-order"><h2>Gem pick order</h2>
    <p><span class="basis basis-${basis==="sourced"?"sourced":"partial"}">${basis==="sourced"?"Guide order":"Derived order"}</span>
    <span class="pill">Confidence <b>${esc(cap(d.gemPickOrderConfidence||"—"))}</b></span></p>
    <p class="small muted">What to cut from each uncut gem, in order. Wrong pick? The Hooded One reshapes a cut gem back to uncut for gold.</p>
    ${groupHtml}
    ${(d.gemPickOrderGaps||[]).length?more("Pick-order gaps",ulist(d.gemPickOrderGaps)):""}</article>`; })();
  const SLOT_ORDER=["weapon","crossbow","bow","spear","wand","staff","quarterstaff","sword","mace","sceptre","dagger","trap","talisman","offhand","off hand","quiver","focus","shield","buckler","helmet","body","gloves","boots","amulet","ring","belt","flask","charm","jewel"];
  const slotRank=s=>{const low=s.toLowerCase();const i=SLOT_ORDER.findIndex(k=>low.includes(k));return i<0?99:i;};
  const gearCards = [...(d.gearBySlot||[])].sort((a,c)=>slotRank(a.slot)-slotRank(c.slot)).map(g=>`
    <article class="card gear-slot doll-slot">
     <div class="doll-head">${entryIcon({name:g.slot,iconUrl:g.iconUrl,iconSource:g.iconSource},"lg",{entry:g,kind:"Gear slot"})}
      <h3>${esc(g.slot)}</h3></div>
     ${statChips(String(g.priorities||"").split(/[,;]/).map(x=>x.trim()).filter(Boolean),4)}
     <div class="doll-rows">
      <p><span class="doll-label budget">Budget</span>${esc(shortLine(g.budgetOption,13))}</p>
      <p><span class="doll-label endgame">Endgame</span>${esc(shortLine(g.endgameOption,13))}</p>
     </div>
     ${(String(g.budgetOption).split(/\s+/).length>13||String(g.endgameOption).split(/\s+/).length>13)
       ?more("Full gear detail",`<p class="small"><b>Budget:</b></p>${detailList(g.budgetOption)}<p class="small"><b>Endgame:</b></p>${detailList(g.endgameOption)}`):""}
    </article>`).join("");
  const endgameGear = (()=>{ const eg=d.endgameGearGuide; if(!eg||!(eg.rows||[]).length) return "";
   return `<h2>${esc(eg.title)}</h2><p class="small muted">${esc(eg.note)}</p>
   <article class="card"><h3>Current / targets</h3><p>${esc(eg.current)}</p>${checkList(eg.targets,"✓")}</article>
   <div class="table-wrap gear-prog-table"><table><thead><tr><th># / Slot / status</th><th>Gear name</th><th>Req</th><th>Minimum stats</th><th>Why / downside / price skip</th></tr></thead>
   <tbody>${eg.rows.map(r=>`<tr><td><b>${r.order}. ${esc(r.slot)}</b><br><span class="small muted">${esc(r.status)}</span></td>
   <td><span class="charm-cell">${entryIcon({name:r.name,iconUrl:r.iconUrl,iconSource:r.iconSource},"sm",{entry:r,kind:"Gear · "+r.slot})}<b>${esc(r.name)}</b></span></td><td>${esc(r.req)}</td><td>${detailList(r.minStats)}</td>
   <td><b>Why:</b> ${esc(r.why)}<br><b>Downside:</b> ${esc(r.downside)}<br><b>Price:</b> ${esc(r.price)}</td></tr>`).join("")}</tbody></table></div>
   <div class="grid"><article class="card"><h3>Buy order</h3>${checkList(eg.buyOrder,"✓")}</article>
   <article class="card"><h3>⚠ Skip / price tier</h3>${checkList(eg.skip,"✕")}</article></div>`; })();
  const socketGear = (()=>{ const sg=d.socketGearGuide; if(!sg||!(sg.rows||[]).length) return "";
   return `<h2>${esc(sg.title)}</h2><p class="small muted">${esc(sg.note)}</p>
   <article class="card"><h3>Verdict for Jack / socket rules</h3><p>${esc(sg.current)}</p>${checkList(sg.targets,"✓")}</article>
   <div class="table-wrap gear-prog-table"><table><thead><tr><th># / Slot / status</th><th>Gear name</th><th>Req / sockets</th><th>Stats to look for</th><th>Why / downside / price skip</th></tr></thead>
   <tbody>${sg.rows.map(r=>`<tr><td><b>${r.order}. ${esc(r.slot)}</b><br><span class="small muted">${esc(r.status)}</span></td>
   <td><span class="charm-cell">${entryIcon({name:r.name,iconUrl:r.iconUrl,iconSource:r.iconSource},"sm",{entry:r,kind:"Gear · "+r.slot})}<b>${esc(r.name)}</b></span></td><td>${esc(r.req)}<br><b>${esc(r.sockets)}</b></td><td>${detailList(r.minStats)}</td>
   <td><b>Why:</b> ${esc(r.why)}<br><b>Downside:</b> ${esc(r.downside)}<br><b>Price:</b> ${esc(r.price)}</td></tr>`).join("")}</tbody></table></div>
   <div class="grid"><article class="card"><h3>Buy order</h3>${checkList(sg.buyOrder,"✓")}</article>
   <article class="card"><h3>⚠ Skip / price tier</h3>${checkList(sg.skip,"✕")}</article></div>`; })();
  const gearProg = (()=>{ const gp=d.gearProgression; if(!gp||!(gp.stages||[]).length) return "";
   const stageHtml=gp.stages.map(st=>`<h3>${esc(st.stage)} <span class="tag">${esc(st.levels)}</span></h3>
    <p class="small muted">${esc(st.note)}</p>
    <div class="table-wrap gear-prog-table"><table><thead><tr><th>Slot</th><th>Gear name</th><th>Req</th><th>Minimum stats</th></tr></thead>
    <tbody>${st.rows.map(r=>`<tr><td>${esc(r.slot)}</td>
     <td><span class="charm-cell">${entryIcon({name:r.name,iconUrl:r.iconUrl,iconSource:r.iconSource},"sm",{entry:r,kind:"Gear · "+r.slot})}<b>${esc(r.name)}</b></span></td>
     <td>${esc(r.req)}</td><td>${detailList(r.minStats)}</td></tr>`).join("")}</tbody></table></div>`).join("");
   const rm=gp.resMax; const resMaxHtml=(!rm||!(rm.rows||[]).length)?"":`<h3>${esc(rm.title)}</h3>
    <p class="small muted">${esc(rm.note)}</p>
    <div class="table-wrap gear-prog-table"><table><thead><tr><th>Priority / slot</th><th>Best gear name</th><th>Req</th><th>Minimum stats (wear 10–20 levels)</th></tr></thead>
    <tbody>${rm.rows.map(r=>`<tr><td>${esc(r.slot)}</td>
     <td><span class="charm-cell">${entryIcon({name:r.name,iconUrl:r.iconUrl,iconSource:r.iconSource},"sm",{entry:r,kind:"Gear · "+r.slot})}<b>${esc(r.name)}</b></span></td>
     <td>${esc(r.req)}</td><td>${detailList(r.minStats)}</td></tr>`).join("")}</tbody></table></div>
    ${(rm.priorities||[]).length?`<article class="card"><h3>✓ Spend order when capped</h3>${checkList(rm.priorities,"✓")}</article>`:""}`;
   return `<h2>Gear progression with exact market search numbers</h2>
    <p class="small muted">${esc(gp.basis)} — ${esc(gp.note)}</p>${stageHtml}${resMaxHtml}
    ${(gp.warnings||[]).length?`<article class="card"><h3>⚠ Don't buy wrong</h3>${checkList(gp.warnings,"✕")}</article>`:""}`; })();
  const tabs = ["Roadmap","Overview","Leveling",...(d.gameplaySteps?["Gameplay"]:[]),
   "Gem Links","Gear","Passives","Playstyle","Upgrades","Tips","Progression"];
  const tiles = `<div class="build-tiles">
   <div class="tile main-tile">${gemIcon(mainLink.skill,"lg",{kind:"Main skill",lines:[
     mainLink.notes||mainLink.note||"",
     (mainLink.supports||[]).length?`Supports: ${mainLink.supports.join(", ")}`:""]})}<div><small>Main skill</small><b>${esc(cleanGem(mainLink.skill))}</b></div></div>
   <div class="tile"><small>Tier</small><b>${tierBadge(b.tier)}</b></div>
   <div class="tile"><small>Budget</small><b>${esc(b.budget)}</b></div>
   <div class="tile"><small>Difficulty</small><b>${esc(b.difficulty)}</b></div>
   <div class="tile"><small>Mapping</small><b>${b.mapping}/5</b>${bar("",b.mapping)}</div>
   <div class="tile"><small>Bossing</small><b>${b.bossing}/5</b>${bar("",b.bossing)}</div>
  </div>`;
  return `<p class="crumbs"><a href="#/builds">Builds</a> <span aria-hidden="true">/</span> <span aria-current="page">${esc(b.name)}</span></p>
  ${banner(keyArt(b.mainSkill+" "+b.name)[0],deep,bright,accent,"art-banner tall",b.name+" hero artwork")}
  <div class="build-title-row"><h2 style="margin-top:.2em">${tierBadge(b.tier)} ${esc(b.name)}</h2>${favButton(b,"fav-btn-lg")}</div>
  <p class="muted">${esc(b.class)} · ${esc(b.ascendancy)} · Version ${esc(b.version)}</p>
  ${tiles}
  <p>${basisBadge(d)} <span class="pill">Confidence <b>${esc(cap(d.confidence||b.confidence))}</b></span>
  ${classGear(b.class)?`<span class="pill">Defence <b>${esc(shortLine(classGear(b.class).defence.split(/[;(]/)[0],7))}</b></span>`:""}</p>
  ${d.basis==="partial"?`<div class="notice"><b>Partial guide.</b> Fewer primary sources than other builds — treat exact links and order as provisional. Gaps are listed under Overview.</div>`:""}
  <div class="tabs" role="tablist" aria-label="Build sections">
   ${tabs.map(t=>{const key=t.toLowerCase().replace(/ /g,"-");const on=key===tab;
    return `<button class="tab${on?" active":""}" role="tab" aria-selected="${on}" data-tab="${key}">${t}</button>`;}).join("")}
  </div>
  <section class="tab-panel" data-panel="roadmap"${tabHidden("roadmap",tab)}>
   ${roadmap(b)}
  </section>
  <section class="tab-panel" data-panel="overview"${tabHidden("overview",tab)}>
   <h2>Why this build</h2><p class="lead-line">${esc(shortLine(b.summary,30))}</p>
   ${b.summary.split(/\s+/).length>30?more("Full summary",`<p>${esc(b.summary)}</p>`):""}
   <div class="grid">
    <article class="card"><h3>✓ Strengths</h3>${checkList(b.strengths,"✓")}</article>
    <article class="card"><h3>✕ Weaknesses</h3>${checkList(b.weaknesses,"✕")}</article>
   </div>
   <h2>Ascendancy order</h2>${ascendancyChips(d.ascendancyOrder)}
   <h2>Main link</h2>
   <div class="gem-panel compact"><div class="gem-rows">${gemPanelRow(mainLink,b)}</div></div>
   ${more("Key uniques",`<div class="unique-row">${(d.keyUniques||[]).map(u=>`<span class="unique-chip">${gemIcon(u.split(" — ")[0].split(" - ")[0],"sm",{kind:"Key unique",lines:[u]})}<span>${esc(shortLine(u,12))}</span></span>`).join("")}</div>`)}
   ${more("Sources &amp; confidence",`
   <p>Creator: ${esc(b.creator)} · ${esc(KIND_LABEL[b.kind]||b.kind)} · Confidence: ${esc(cap(b.confidence))} · ${esc(cap(b.verification))}<br>
   Guide: <b>${d.basis==="partial"?"Partial":"Full"}</b> · Confidence: ${esc(cap(d.confidence||"—"))} · ${esc(cap(d.verification||"—"))}</p>
   <h3>Guide sources</h3>
   <ul>${(d.sources||[]).map(s=>`<li><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>${s.creator?` — ${esc(s.creator)}`:""}</li>`).join("")}</ul>
   <h3>All sources</h3>
   <ul>${b.sources.map(u=>`<li><a class="source-url" href="${esc(u)}" target="_blank" rel="noopener">${esc(u)}</a></li>`).join("")}</ul>`)}
   ${gapsBlock(d.gaps,[])}
  </section>
  <section class="tab-panel" data-panel="leveling"${tabHidden("leveling",tab)}>
   <h2>Leveling, step by step</h2>
   ${(d.stepByStepGuide||[]).length?`<p class="small muted">${esc(d.stepByStepNote||"")}</p>
   ${d.stepByStepGuide.map(s=>`<article class="card">
    <h3>${esc(s.stage)}</h3><p><b>Goal:</b> ${esc(s.goal)}</p>
    <h4>Gear — name / req / minimum stats / downside</h4>${ulist(s.gear)}
    <h4>Gems, skills, supports, Spirit</h4>${ulist(s.gems)}
    <h4>Passive tree — keep / refund / order</h4>${ulist(s.tree)}
    <p><b>Ascendancy / attributes:</b> ${esc(s.ascendancy)}</p>
    <p><b>Campaign rewards:</b> ${esc(s.campaign)}</p>
    <p><b>Rotation:</b> ${esc(s.rotation)}</p>
    <p><b>Charm / jewel / rune / anoint:</b> ${esc(s.extras)}</p>
    <p><b>Buy order:</b> ${esc(s.buyOrder)}</p>
   </article>`).join("")}`:stepCards(d.leveling)}
  </section>
  ${d.gameplaySteps?`<section class="tab-panel" data-panel="gameplay"${tabHidden("gameplay",tab)}>
   ${gameplayPanel(b)}
  </section>`:""}
  <section class="tab-panel" data-panel="gem-links"${tabHidden("gem-links",tab)}>
   <h2>Gem links — Skills panel (G)</h2>
   ${gemPanel(b,gemPickOrder)}
  </section>
  <section class="tab-panel" data-panel="gear"${tabHidden("gear",tab)}>
   <h2>Gear by slot</h2>
   ${gearDoll(b)}
   <p><a class="planner-btn" href="#/gear/${esc(b.class)}">${esc(b.class)} gear guide</a></p>
   ${endgameGear}
   ${socketGear}
   ${gearProg}
   <div class="doll-grid">${gearCards}</div>
   ${more("Key uniques",`<div class="unique-row">${(d.keyUniques||[]).map(u=>`<span class="unique-chip">${gemIcon(u.split(" — ")[0].split(" - ")[0],"sm",{kind:"Key unique",lines:[u]})}<span>${esc(shortLine(u,12))}</span></span>`).join("")}</div>`)}
  </section>
  <section class="tab-panel" data-panel="passives"${tabHidden("passives",tab)}>
   ${d.treeAllocation?`<article class="card tree-cta"><h2>Recommended passive tree</h2>
   <div class="build-tiles">
    <div class="tile"><small>Passive</small><b>${d.treeAllocation.points}/123</b></div>
    ${d.treeAllocation.corePoints?`<div class="tile"><small>Core</small><b>${d.treeAllocation.corePoints} pts</b></div>`:""}
    <div class="tile"><small>Ascendancy</small><b>${d.treeAllocation.ascendancyPoints}/8</b></div>
    <div class="tile"><small>Targets</small><b>${d.treeAllocation.targets.length}</b></div>
    <div class="tile"><small>Confidence</small><b>${esc(cap(d.treeAllocation.confidence))}</b></div>
   </div>
   <p class="muted">${esc(shortLine(d.treeAllocation.source,18))}</p>
   <p>${d.treeAllocation.corePoints?`<a class="btn" href="#/passive?b=${esc(b.id)}&s=core">Core ${d.treeAllocation.corePoints} (hide extra)</a> <a class="btn" href="#/passive?b=${esc(b.id)}&s=endgame">Full ${d.treeAllocation.points} (show extra)</a>`:`<a class="btn" href="#/passive?b=${esc(b.id)}&s=endgame">Load recommended tree</a>`}</p></article>`:""}
   ${d.treeAllocation?`<article class="card"><h2>${esc(d.treeAllocation.ascendancyName||b.ascendancy)} — Ascendancy Tree</h2>
   <div class="asc-tree-panel" data-build="${esc(b.id)}"><p class="muted">Loading ascendancy tree…</p></div>
   <p class="muted small">Gold path = recommended ${d.treeAllocation.ascendancyPoints}/8 allocation. Hover a node for its stats; open the planner to change it.</p></article>`:""}
   <h2>Ascendancy order</h2>${ascendancyChips(d.ascendancyOrder)}
   <h2>Target notables</h2>
   <div class="target-chips">${((d.treeAllocation||{}).targets||[]).map(t=>`<span class="tag target-chip"${tipAttrs(t.name,{kind:"Passive notable"+(t.role?` · ${t.role}`:""),lines:[t.note||"",t.why||""]})}>${esc(t.name)}${t.role&&t.role!=="core"?` <small class="target-role">${esc(t.role)}</small>`:""}</span>`).join("")||'<span class="muted">No targets recorded.</span>'}</div>
   ${((d.treeAllocation||{}).targets||[]).filter(t=>t.note).map(t=>`<p class="small muted target-note"><b>${esc(t.name)}</b> (${esc(t.role)}): ${esc(t.note)}</p>`).join("")}
   <h2>Passive priorities</h2>${stepCards(d.passivePriorities)}
   ${d.jewelGuide?`<article class="card jewel-guide"><h2>${entryIcon({name:"Sapphire",iconUrl:d.jewelGuide.iconUrl,iconSource:d.jewelGuide.iconSource},"sm",{kind:"Jewel",lines:[d.jewelGuide.summary]})} ${esc(d.jewelGuide.title)}</h2>
   <p>${esc(d.jewelGuide.summary)}</p>
   <h3>Stat priority (rare Sapphire)</h3>${ulist(d.jewelGuide.stats)}
   <h3>Timing / buy order</h3>${ulist(d.jewelGuide.timing)}</article>`:""}
   <p class="muted">${esc(shortLine(b.passive,18))}</p>
  </section>
  <section class="tab-panel" data-panel="playstyle"${tabHidden("playstyle",tab)}>
   <h2>Rotation</h2>${stepCards(d.rotation)}
   <h2>Defenses</h2><article class="card">${checkList(d.defenses,"🛡")}</article>
  </section>
  <section class="tab-panel" data-panel="upgrades"${tabHidden("upgrades",tab)}>
   <h2>Upgrade order</h2>${stepCards(d.budgetUpgrades)}
   <h2>Endgame scaling</h2><article class="card">${checkList(d.endgameScaling,"↑")}</article>
  </section>
  <section class="tab-panel" data-panel="tips"${tabHidden("tips",tab)}>
   <div class="grid">
    <article class="card"><h3>🗺 Mapping tips</h3>${checkList(d.mappingTips)}</article>
    <article class="card"><h3>👑 Bossing tips</h3>${checkList(d.bossingTips)}</article>
   </div>
  </section>
  <section class="tab-panel" data-panel="progression"${tabHidden("progression",tab)}>
   <h2>Progression</h2>${prog}
  </section>
  <div class="btn-row"><a class="btn secondary" href="#/compare">Compare builds</a>
  <a class="btn secondary" href="#/beginner">Beginner Path</a></div>`;
 },
 gear(arg){
  const c = D.classes.find(x=>x.name===arg) || D.classes[0];
  const g = c.gearGuide || {slots:[],archetypes:[],upgradeOrder:[],gaps:[],sources:[]};
  const [deep,bright,accent,glyphName] = artForClass(c.name);
  const picker = D.classes.map(x=>`<a class="class-chip${x.name===c.name?" active":""}"
   href="#/gear/${esc(x.name)}" aria-current="${x.name===c.name}">${esc(x.name)}</a>`).join("");
  const slots = g.slots.map(s=>`<article class="card gear-slot">
   <div class="card-head">${entryIcon({name:s.slot,iconUrl:s.iconUrl,iconSource:s.iconSource},"",{entry:s,kind:c.name+" gear slot"})}
   <div><h3>${esc(s.slot)}</h3><div class="sub">${esc(shortLine(s.bases,9))}</div></div></div>
   ${statChips(s.mustHave,4)}
   ${more("Budget · Endgame · Avoid",`
    <p class="small"><b>Bases:</b> ${esc(s.bases)}</p>
    <p class="small"><b>Budget:</b> ${esc(s.budget)}</p>
    <p class="small"><b>Endgame:</b> ${esc(s.endgame)}</p>
    ${(s.niceToHave||[]).length?`<p class="small"><b>Nice:</b> ${esc(s.niceToHave.join(" · "))}</p>`:""}
    ${(s.avoid||[]).length?`<p class="small avoid"><b>Avoid:</b> ${esc(s.avoid.join(" · "))}</p>`:""}`)}
   </article>`).join("");
  const arch = (g.archetypes||[]).map(a=>`<article class="card arch-card">
   <h3>${esc(a.name)}</h3><p class="card-line">${esc(shortLine(a.note,22))}</p></article>`).join("");
  return `<div class="class-picker" role="navigation" aria-label="Class">${picker}</div>
  ${banner(glyphName,deep,bright,accent,"art-banner",c.name+" heraldry")}
  <h2 class="gear-title">${tierBadge(c.tier)} ${esc(c.name)} gear</h2>
  <p><span class="pill"><b>${esc(c.attributes)}</b></span><span class="pill"><b>${esc(c.weapons)}</b></span>
  ${basisBadge(g)}<span class="pill">Confidence <b>${esc(cap(g.confidence||"—"))}</b></span></p>
  <div class="grid gear-meta">
   <article class="card"><h3>Defence</h3><p class="card-line">${esc(g.defence||"")}</p></article>
   <article class="card"><h3>Needs</h3><p class="card-line">${esc(g.needs||"")}</p></article>
   <article class="card"><h3>Upgrade order</h3>${olist(g.upgradeOrder)}</article>
  </div>
  <h2>Archetypes</h2><div class="grid">${arch}</div>
  <h2>Slots — what to wear</h2><div class="grid wide">${slots}</div>
  <div class="btn-row"><a class="btn secondary" href="#/resistances">Resistance Guide — cap 75% before maps</a><a class="btn secondary" href="#/charms">Charms Guide — 6 slots, belt + quest first</a></div>
  ${gapsBlock(g.gaps,g.sources)}`;
 },
 compare(){
  const opts = D.builds.map(b=>`<option value="${esc(b.id)}">${esc(b.name)}</option>`).join("");
  return `
  <div class="filters">${[0,1,2].map(i=>`<label>Build ${i+1}<select id="cmp-${i}"><option value="">— none —</option>${opts}</select></label>`).join("")}</div>
  <div id="cmp-out"></div>`;
 },
 skills(){
  const extra=(gd("skills").extraEntries||[]).map(e=>`<article class="card">
   <div class="card-head">${medallion(keyArt(e.name)[0],keyArt(e.name)[1],keyArt(e.name)[2],"medallion",
     {name:e.name,kind:"Skill gem",lines:[e.role||"",e.scaling?`Scaling: ${e.scaling}`:"",(e.synergies||[])[0]?`Synergy: ${e.synergies[0]}`:""]})}<div><h3>${esc(e.name)}</h3>
   <div class="sub">Skill gem</div></div></div>
   <p>${esc(e.role||"")}</p>
   ${e.scaling?`<p class="small"><b>Scaling:</b> ${esc(e.scaling)}</p>`:""}
   ${(e.synergies||[]).length?`<p class="small"><b>Synergies</b></p>${ulist(e.synergies)}`:""}</article>`).join("");
  return `
  <div class="filters"><label class="f-search">Search skills<input id="skill-q" type="search" placeholder="Skill, weapon, tag"></label></div>
  <p id="skill-count" class="result-count"></p><div id="skill-out"></div>
  <h2>More skills</h2><div class="grid">${extra}</div>
  ${gapsBlock(gd("skills").gaps,gd("skills").sources)}`;
 },
 gems(){
  return `<div class="filters"><label class="f-search">Search gemstones<input id="gem-q" type="search" placeholder="Uncut level, char level, area"></label>
   <div class="subtabs" role="tablist" aria-label="Gemstone type">
    ${[["all","All uncut"],["skill","Uncut Skill"],["spirit","Uncut Spirit"],["support","Uncut Support"]].map(([k,l],i)=>
     `<button class="subtab${i===0?" active":""}" data-gem-filter="${k}">${l}</button>`).join("")}
   </div></div>
  <p id="gem-count" class="result-count"></p>
  ${gemWikiPanel()}`;
 },
 passive(){
  const p=gd("passiveTree"); const a=D.passiveTreeAtlas||{};
  return `<p class="muted">Do not copy 0.5 trees — crit nodes were removed in 1.0.</p>
  ${treeAtlas()}
  ${ascendancyPanels()}
  <h2>Principles</h2><article class="card">${olist(p.principles)}</article>
  <h2>Priorities by build type</h2>
  <div class="grid">${(p.byArchetype||[]).map(x=>`<article class="card"><h3>${esc(x.archetype)}</h3>${olist(x.priorities)}</article>`).join("")}</div>
  <h2>Tree facts</h2>${artCards(D.passiveTree)}
  ${gapsBlock([...(p.gaps||[]),...(a.gaps||[])],[...(p.sources||[]),...(a.sources||[])])}`;
 },
 items(){
  const cards=D.items.map(itemCard).join("");
  const extra=(gd("items").extraEntries||[]).map(itemCard).join("");
  const slots=(gd("items").slotGuide||[]).map(s=>`<article class="card slot-card">
   <div class="card-head">${entryIcon({name:s.slot,iconUrl:s.iconUrl,iconSource:s.iconSource},"",{entry:s,kind:"Gear slot"})}<div><h3>${esc(s.slot)}</h3>
   <div class="sub">${esc(s.iconSource)}</div></div></div><p>${esc(s.targetMods)}</p></article>`).join("");
  return `<p><span class="pill">Upgrade <b>weapon → life/resists → movement speed → uniques</b></span></p>
  <div class="grid item-grid">${cards}</div>
  ${extra?`<h2>Chase uniques</h2><div class="grid item-grid">${extra}</div>`:""}
  <h2>Affix priorities by slot</h2><div class="grid">${slots}</div>
  ${gapsBlock(gd("items").gaps,gd("items").sources)}`;
 },
 crafting(){
  const c=gd("crafting");
  const recipes=(c.recipes||[]).map(r=>`<article class="card">
   <h3>${esc(r.title)}</h3>
   <p class="small"><b>When to use:</b> ${esc(r.whenToUse)}</p>
   <h4>Steps</h4>${olist(r.steps)}
   <h4>Common mistakes</h4>${ulist(r.mistakes)}</article>`).join("");
  return `
  <h2>Currency priority</h2><article class="card">${olist(c.currencyPriority)}</article>
  <h2>Recipes</h2><div class="grid wide">${recipes}</div>
  <h2>Currency reference</h2>
  ${artCards(D.crafting,"effect")}
  ${gapsBlock(c.gaps,c.sources)}`;
 },
 bosses(){
  const cards=D.bosses.map(b=>{const [g,deep,bright]=keyArt(b.name);
   return `<article class="card">
   <div class="card-head">${medallion(g,deep,bright,"medallion",{name:b.name,entry:b})}<div><h3>${esc(b.name)}</h3>
   <div class="sub">${esc(b.where||"")}</div></div></div>
   ${b.test?`<p><b>What it tests:</b> ${esc(b.test)}</p>`:""}
   ${more("Unlock · Mechanics · Tips",`${b.howToUnlock?`<h4>How to unlock</h4><p>${esc(b.howToUnlock)}</p>`:""}
   ${(b.mechanics||[]).length?`<h4>Mechanics</h4>${ulist(b.mechanics)}`:""}
   ${(b.tips||[]).length?`<h4>Tips</h4>${ulist(b.tips)}`:""}`)}
   ${b.rewards?`<p class="small"><b>Rewards:</b> ${esc(b.rewards)}</p>`:""}
   <p>${kindTag(b)}</p></article>`;}).join("");
  return `<p class="muted">Each boss tests something different. Read the test first, then decide if your build is ready.</p>
  <div class="grid wide">${cards}</div>
  ${gapsBlock(gd("bosses").gaps,gd("bosses").sources)}`;
 },
 farming(){
  const f=gd("farming");
  const strategies=(f.strategies||[]).map(s=>`<article class="card">
   <h3>${esc(s.title)}</h3>
   <p class="small"><b>Investment:</b> ${esc(s.investment)}</p>
   <p class="small"><b>Returns:</b> ${esc(s.returns)}</p>
   <h4>Steps</h4>${olist(s.steps)}</article>`).join("");
  return `<h2>Strategies</h2><div class="grid wide">${strategies}</div>
  <h2>Atlas progression</h2><article class="card">${olist(f.atlasProgression)}</article>
  <h2>Reference</h2>${artCards(D.farming)}
  ${gapsBlock(f.gaps,f.sources)}`;
 },
 mapping(){
  const m=gd("mapping");
  if(!m.tiers) return `<div class="notice error"><b>Mapping guide data missing.</b></div>`;
  const tiers=m.tiers.map(t=>`<tr><td><b>${esc(t.tier)}</b></td><td>${esc(t.area)}</td><td>${esc(t.roll)}</td><td>${esc(t.goal)}</td></tr>`).join("");
  const revives=m.revives.map(r=>`<tr><td><b>${esc(r.mods)} modifiers</b></td><td>${esc(r.revives)}</td><td>${esc(r.tablets)}</td></tr>`).join("");
  const danger=m.danger.map(r=>`<article class="card"><h3>${esc(r.mod)}</h3><p><span class="pill ${/REROLL/.test(r.verdict)?"warn":/FREE/.test(r.verdict)?"good":""}"><b>${esc(r.verdict)}</b></span></p><p class="card-line">${esc(r.why)}</p></article>`).join("");
  const tablets=m.tablets.map(r=>`<article class="card"><h3>${esc(r.name)}</h3><p class="small"><b>${esc(r.rank)}</b></p><p class="card-line">${esc(r.why)}</p><p class="small"><b>Downside:</b> ${esc(r.downside)}</p></article>`).join("");
  return `<p class="muted">${esc(m.intro)}</p>
  <h2>Checklist first</h2><article class="card">${ulist(m.checklist)}</article>
  <h2>Tier climb Tier 1 to Tier 15</h2><div class="table-wrap"><table><thead><tr><th>Tier</th><th>Area level</th><th>Waystone roll</th><th>Goal</th></tr></thead><tbody>${tiers}</tbody></table></div>
  <h2>Waystone sustain</h2><article class="card">${ulist(m.sustain)}</article>
  <h2>Revives and tablet slots</h2><div class="table-wrap"><table><thead><tr><th>Modifiers</th><th>Revives</th><th>Tablets</th></tr></thead><tbody>${revives}</tbody></table></div>
  <h2>Dangerous modifiers for Radiance</h2><div class="grid wide">${danger}</div>
  <h2>Tablets — relax ranking</h2><div class="grid wide">${tablets}</div>
  <h2>Atlas tree order</h2><article class="card">${olist(m.atlasOrder)}</article>
  <h2>Maraketh faction castles</h2><article class="card">${ulist(m.faction)}</article>
  <h2>When to juice, deaths, GPU</h2><article class="card">${ulist(m.juice)}</article>
  ${gapsBlock(m.gaps,m.sources)}`;
 },
 endgame(arg){
  const e=gd("endgame"); const guides=e.guides||[];
  if(!guides.length) return `<div class="notice error"><b>Endgame guide data missing.</b></div>`;
  const secHtml=sec=>{
   let h=`<h2>${esc(sec.title)}</h2>`;
   if(sec.intro) h+=`<p class="muted">${esc(sec.intro)}</p>`;
   if(sec.list) h+=`<article class="card">${ulist(sec.list)}</article>`;
   if(sec.ordered) h+=`<article class="card">${olist(sec.ordered)}</article>`;
   if(sec.table) h+=`<div class="table-wrap"><table><thead><tr>${sec.table.head.map(x=>`<th>${esc(x)}</th>`).join("")}</tr></thead><tbody>${sec.table.rows.map(r=>`<tr>${r.map((c,i)=>i===0?`<td><b>${esc(c)}</b></td>`:`<td>${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
   if(sec.cards) h+=`<div class="grid wide">${sec.cards.map(c=>`<article class="card"><h3>${esc(c.name)}</h3>${c.rank?`<p class="small"><b>${esc(c.rank)}</b></p>`:""}<p class="card-line">${esc(c.why||"")}</p>${c.downside?`<p class="small"><b>Downside:</b> ${esc(c.downside)}</p>`:""}</article>`).join("")}</div>`;
   return h;
  };
  if(!arg){
   const cards=guides.map(g=>`<article class="card"><h3><a href="#/endgame/${esc(g.id)}">${esc(g.title)}</a></h3><p class="small"><b>${esc(g.rank||"")}</b></p><p class="card-line">${esc(g.intro)}</p></article>`).join("");
   return `<p class="muted">${esc(e.intro||"")}</p>
   <div class="btn-row"><a class="btn secondary" href="#/mapping">Mapping Guide — Waystones and Tablets</a>
   <a class="btn secondary" href="#/bosses">Boss Guides</a><a class="btn secondary" href="#/farming">Farming Guides</a>
   <a class="btn secondary" href="#/crafting">Crafting</a></div>
   <h2>Visual trees — same shape as game</h2>
   <p class="muted">Atlas Core, Expedition, Ritual, Abyss, Fate of the Vaal, Breach and Delirium trees plus Hilda/Doryani/Jado boards: exact node positions, gold recommended path, point badges, pan and zoom. Open a tree guide below.</p>
   <div class="btn-row">${(gd("endgameTrees").trees||[]).map(t=>`<a class="btn secondary" href="#/endgame/${esc(t.guideId)}">${esc(t.title)} · ${t.points} pts</a>`).join("")}<a class="btn secondary" href="#/endgame/atlas-masters">Masters boards · 4 pts each</a></div>
   <h2>All endgame trees and content</h2><div class="grid wide">${cards}</div>
   ${gapsBlock(e.gaps,e.sources)}`;
  }
  const g=guides.find(x=>x.id===arg);
  if(!g) return `<div class="notice error"><b>Endgame guide not found.</b> <a href="#/endgame">All endgame guides</a></div>`;
  return `<p class="muted">${esc(g.intro)}</p>
  <div class="btn-row"><a class="btn secondary" href="#/endgame">All Endgame Guides</a><a class="btn secondary" href="#/mapping">Mapping Guide</a></div>
  ${endgameTreeHtml(g.id)}
  ${g.checklist?`<h2>Checklist first</h2><article class="card">${ulist(g.checklist)}</article>`:""}
  ${(g.sections||[]).map(secHtml).join("")}
  ${gapsBlock(g.gaps,g.sources)}`;
 },
 resistances(){
  const r=gd("resistances");
  if(!r.caps) return `<div class="notice error"><b>Resistance guide data missing.</b></div>`;
  const tiles=r.caps.map(c=>`<div class="stat resist-tile"><b>${esc(c.value)}</b>${esc(c.label)}<small>${esc(c.note)}</small></div>`).join("");
  const penalty=r.penalty.map(p=>`<tr><td><b>${esc(p.stage)}</b></td><td>${esc(p.areaLevel)}</td>
   <td class="resist-pen">${p.penalty}%</td><td><b>${p.needed}%</b></td>
   <td><span class="tag">${esc(p.status)}</span></td></tr>`).join("");
  const dmg=r.damageTable.map(d=>`<tr><td><b>${esc(d.resistance)}</b></td><td>${d.taken}</td><td>${esc(d.note)}</td></tr>`).join("");
  const checks=r.checkpoints.map((c,i)=>`<article class="card road-card">
   <div class="road-head"><span class="road-node">${medallion(["sword","wings","shield","portal","castle","map","atlas","crown"][i]||"gem","#22283a","#d9b45c","medallion sm",
     {name:c.stage,kind:"Resistance checkpoint",lines:[c.boss,`Target: ${c.target}`,c.action]})}</span>
    <div><h3>${esc(c.stage)}</h3><div class="sub">${esc(c.boss)}</div></div>
    <span class="pill road-pts">${esc(c.target)}</span></div>
   <p class="small"><b>Floor:</b> ${esc(c.floor)}</p>
   <p class="card-line">${esc(c.action)}</p></article>`).join("");
  const rewards=r.campaignRewards.map(x=>`<article class="card">
   <h3>${esc(x.act)} <span class="pill good"><b>${esc(x.reward)}</b></span></h3>
   <p class="card-line">${esc(x.source)}</p></article>`).join("");
  const slots=r.slots.map(s=>`<article class="card gear-slot">
   <div class="card-head">${entryIcon(s)}
   <div><h3>${esc(s.slot)}</h3><div class="sub">Priority ${s.rank} · ${esc(s.name)}</div></div></div>
   ${ulist(s.lines)}<p class="small"><b>Tip:</b> ${esc(s.tip)}</p></article>`).join("");
  const ranked=r.sourcesRanked.map(s=>`<article class="card">
   <h3><span class="tier tier-S">${s.rank}</span> ${esc(s.title)}</h3>
   <p class="card-line">${esc(s.detail)}</p></article>`).join("");
  const iconRows=list=>`<div class="grid">${list.map(x=>`<article class="card">
   <div class="card-head">${entryIcon(x)}<div><h3>${esc(x.name)}</h3></div></div>
   <p class="card-line">${esc(x.gives)}</p></article>`).join("")}</div>`;
  const listCard=(title,items)=>`<article class="card"><h3>${esc(title)}</h3>${ulist(items)}</article>`;
  return `<div class="notice"><b>Cap 75% fire / cold / lightning before maps.</b> ${esc(r.summary)}
   <span class="tag">Verified</span><span class="tag">Confidence: High</span>
   <span class="tag">Researched ${esc(r.researchedAt)}</span></div>
  <div class="stats resist-stats">${tiles}</div>
  <h2>Penalty by act — total needed for 75%</h2>
  <div class="table-wrap resist-table"><table><thead><tr><th>Stage</th><th>Area level</th><th>Penalty</th><th>Total needed</th><th>Status</th></tr></thead>
  <tbody>${penalty}</tbody></table></div>
  <p class="small muted">${esc(r.penaltyNote)}</p>
  <h2>Why the last points matter — 1,000 damage hit</h2>
  <div class="table-wrap resist-table"><table><thead><tr><th>Your resistance</th><th>Damage taken</th><th>Note</th></tr></thead>
  <tbody>${dmg}</tbody></table></div>
  <h2>Checkpoints: Act 1 → maps</h2>
  <p class="small muted">${esc(r.checkpointBasis)}</p>
  <div class="roadmap">${checks}</div>
  <h2>Permanent campaign rewards — never skip</h2>
  <div class="grid">${rewards}</div>
  <h2>Where resistance comes from — slots</h2>
  <div class="grid wide">${slots}</div>
  <h2>Sources ranked</h2>
  <div class="grid wide">${ranked}</div>
  <h2>Essences — guaranteed resistance</h2>${iconRows(r.essences)}
  <h2>Runes &amp; Soul Cores — armour sockets</h2>${iconRows(r.runes)}
  <h2>Raising the cap past 75% (max 90%)</h2>${iconRows(r.maxResist)}
  <div class="grid wide">
   ${listCard("Chaos resistance",r.chaos)}
   ${listCard("Overcap: Exposure & curses",r.overcap)}
   ${listCard("Resistance vs armour / evasion / ES",r.defenceInteraction)}
   ${listCard("Trade search",r.trade)}
   ${listCard("Vendor",r.vendor)}
  </div>
  <div class="btn-row"><a class="btn secondary" href="#/charms">Charms Guide — resistance charms + slots</a>
  <a class="btn secondary" href="#/beginner">Beginner Path</a>
  <a class="btn secondary" href="#/gear">Gear by Class</a>
  <a class="btn secondary" href="#/mechanics">Mechanics</a>
  <a class="btn secondary" href="#/crafting">Crafting</a></div>
  ${gapsBlock(r.gaps,r.sources)}`;
 },
 charms(){
  const c=gd("charms");
  if(!c.caps) return `<div class="notice error"><b>Charms guide data missing.</b></div>`;
  const tiles=c.caps.map(x=>`<div class="stat resist-tile"><b>${esc(x.value)}</b>${esc(x.label)}<small>${esc(x.note)}</small></div>`).join("");
  const prog=c.progression.map((x,i)=>`<article class="card road-card">
   <div class="road-head"><span class="road-node">${medallion(["sword","wings","shield","portal","crown"][i]||"flask","#22283a","#d9b45c","medallion sm",
     {name:x.stage,kind:"Charm slots · "+x.slots,lines:[x.how,`Run: ${x.pick}`]})}</span>
    <div><h3>${esc(x.stage)}</h3><div class="sub">${esc(x.how)}</div></div>
    <span class="pill road-pts">${esc(x.slots)} slots</span></div>
   <p class="card-line"><b>Run:</b> ${esc(x.pick)}</p></article>`).join("");
  const sources=c.slotSources.map(x=>`<article class="card gear-slot">
   <h3><span class="tier tier-S">${x.rank}</span> ${esc(x.title)} <span class="pill good"><b>${esc(x.slots)}</b></span></h3>
   <div class="sub">${esc(x.when)}</div>${ulist(x.lines)}
   <p class="small"><b>Tip:</b> ${esc(x.tip)}</p></article>`).join("");
  const av=c.ancientVows;
  const choices=av.choices.map((x,i)=>`<article class="card${i===0?" charm-pick":""}">
   <h3>${esc(x.clan)} ${i===0?'<span class="pill good"><b>Take first</b></span>':""}</h3>
   <p class="card-line">${esc(x.bonus)}</p><p class="small muted">${esc(x.verdict)}</p></article>`).join("");
  const bases=c.bases.map(b=>`<tr><td><span class="charm-cell">${entryIcon(b,"sm",{entry:b})}<b>${esc(b.name)}</b></span></td>
   <td>${b.level}</td><td>${esc(b.trigger)}</td><td>${esc(b.effect)}</td>
   <td><b>${esc(b.charges)}</b></td><td>${b.uses}</td>
   <td><span class="tag">${esc(b.stage)}</span></td></tr>`).join("");
  const byName=n=>c.bases.find(b=>b.name===n)||{name:n};
  const stages=c.stages.map(x=>`<article class="card">
   <h3>${esc(x.stage)}</h3>
   <div class="charm-chips">${x.picks.map(n=>`<span class="charm-chip">${entryIcon(byName(n),"sm",{entry:byName(n),lines:[x.stage]})}${esc(n.replace(" Charm",""))}</span>`).join("")}</div>
   <p class="card-line">${esc(x.note)}</p></article>`).join("");
  const alts=c.alternatives.map(x=>`<article class="card">
   <div class="card-head">${entryIcon(x)}<div><h3>${esc(x.name)}</h3>
   <div class="sub">Confidence: ${esc(x.confidence||"")}</div></div></div>
   <p class="card-line">${esc(x.gives)}</p></article>`).join("");
  const listCard=(title,items)=>`<article class="card"><h3>${esc(title)}</h3>${ulist(items)}</article>`;
  return `<div class="notice"><b>3 slots while leveling: 2-slot belt + Ancient Vows.</b> ${esc(c.summary)}
   <span class="tag">Verified</span><span class="tag">Confidence: High</span>
   <span class="tag">Researched ${esc(c.researchedAt)}</span></div>
  <div class="stats resist-stats">${tiles}</div>
  <h2>Slot progression: 1 → 3 → 6</h2>
  <div class="roadmap">${prog}</div>
  <h2>Where slots come from — in order</h2>
  <div class="grid wide">${sources}</div>
  <h2>Ancient Vows (Act 2) — free +1 slot</h2>
  <article class="card">${olist(av.steps)}</article>
  <div class="grid">${choices}</div>
  <p class="small muted"><b>Why Kabala first:</b> ${esc(av.why)}</p>
  <div class="notice error"><b>⚠ ${esc(c.weaponSetWarning.title)}</b>${ulist(c.weaponSetWarning.lines)}</div>
  <h2>All charm bases</h2>
  <div class="table-wrap resist-table charm-table"><table><thead><tr><th>Charm</th><th>Lvl</th><th>Trigger</th><th>Effect</th><th>Charges</th><th>Uses</th><th>Stage</th></tr></thead>
  <tbody>${bases}</tbody></table></div>
  <p class="small muted">${esc(c.chargesNote)}</p>
  <h2>Which charms, which stage</h2>
  <div class="grid wide">${stages}</div>
  <h2>Alternative slot sources</h2>
  <div class="grid wide">${alts}</div>
  <div class="grid wide">
   ${listCard("Belt buying",c.belt)}
   ${listCard("Rules that bite",c.rules)}
  </div>
  <div class="btn-row"><a class="btn secondary" href="#/resistances">Resistance Guide</a>
  <a class="btn secondary" href="#/beginner">Beginner Path</a>
  <a class="btn secondary" href="#/gear">Gear by Class</a>
  <a class="btn secondary" href="#/mechanics">Mechanics</a></div>
  ${gapsBlock(c.gaps,c.sources)}`;
 },
 mechanics(){
  const cards=D.mechanics.map(m=>{const [g,deep,bright]=keyArt(m.name);
   return `<article class="card">
   <div class="card-head">${medallion(g,deep,bright,"medallion",{name:m.name,entry:m})}<div><h3>${esc(m.name)}</h3></div></div>
   <p class="card-line">${esc(shortLine(m.detail||"",20))}</p>
   ${m.numbers?`<p class="small"><b>Numbers:</b> ${esc(shortLine(m.numbers,16))}</p>`:""}
   ${m.name==="Resistances"?`<p><a class="planner-btn" href="#/resistances">Full Resistance Guide</a></p>`:""}${m.name==="Charms"?`<p><a class="planner-btn" href="#/charms">Full Charms Guide</a></p>`:""}
   ${more("How it works · Tips",`${(m.howItWorks||[]).length?`<h4>How it works</h4>${ulist(m.howItWorks)}`:""}
   ${m.table?`<h4>${esc(m.table.title)}</h4><div class="table-wrap resist-table"><table><thead><tr>${m.table.headers.map(h=>`<th>${esc(h)}</th>`).join("")}</tr></thead><tbody>${m.table.rows.map(r=>`<tr>${r.map(c=>`<td>${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`:""}
   ${(m.playerTips||[]).length?`<h4>Player tips</h4>${ulist(m.playerTips)}`:""}`)}
   </article>`;}).join("");
  return `
  <div class="grid wide">${cards}</div>
  ${gapsBlock(gd("mechanics").gaps,gd("mechanics").sources)}`;
 },
 patches(){
  return D.patches.map(p=>{const [g,deep,bright]=keyArt("scroll patch");
   return `<article class="card" style="margin-bottom:18px">
   <div class="card-head">${medallion(g,deep,bright,"medallion",
     {name:p.version+" — "+p.title,kind:"Patch · "+p.date,lines:[p.detail]})}<div><h3>${esc(p.version)} — ${esc(p.title)}</h3>
   <div class="sub">${esc(p.date)}</div></div></div>
   <p>${esc(p.detail)}</p><p>${kindTag(p)} <a href="${esc(p.source)}" target="_blank" rel="noopener">source</a></p></article>`;}).join("");
 },
 sources(){
  return `<p class="muted">${esc(D.meta.factPolicy)}</p><div class="notice">${esc(D.meta.attribution||"")}<p class="small">${esc(D.meta.iconPolicy||"")}</p><p class="small">${esc(D.meta.detailResearch||"")}</p></div>
  <div class="grid">${D.sources.map(s=>{const [g,deep,bright]=keyArt("book source");
   return `<article class="card"><div class="card-head">${medallion(g,deep,bright,"medallion",
     {name:s.name||s.title||"Source",kind:"Source · "+(s.type||s.kind||"guide"),
      lines:[s.use||s.useFor||"",s.creator?`Creator: ${s.creator}`:"",s.url]})}
   <div><h3><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.name)}</a></h3>
   <div class="sub">${esc(s.type)}</div></div></div>
   <p class="card-line">${esc(shortLine(s.use,14))}</p></article>`;}).join("")}</div>`;
 },
 control(){
  return `<div id="control-status" class="notice">Checking for the local server…</div>
  <h2>Run research</h2>
  <label>Topic <input type="text" id="topic" placeholder="e.g. trap infiltrator 1.0"></label>
  <label>URLs (one per line; blank = seed sources) <textarea id="urls" rows="4" placeholder="https://…"></textarea></label>
  <div class="btn-row"><button class="btn" id="run-research">Run research</button>
  <button class="btn secondary" id="refresh-stats">Refresh</button></div>
  <h2>Statistics</h2><pre id="stats-out">—</pre>
  <h2>Outdated entries</h2><pre id="outdated-out">—</pre>
  <h2>Research log</h2><pre id="logs-out">—</pre>`;
 }
};

/* ================= wiring ================= */
function wireBuilds(){
 const grid=$("#build-grid"); if(!grid) return;
 const FILTERS=[["class","Class"],["ascendancy","Ascendancy"],["mainSkill","Main skill"],
   ["budget","Budget"],["difficulty","Difficulty"],["tier","Tier"],["version","Version"]];
 const get=id=>$("#f-"+id).value;
 const reset=()=>{
   $("#f-q").value=""; $("#f-beginner").checked=false; $("#f-sort").value="tier";
   FILTERS.forEach(([k])=>$("#f-"+k).value="");
   $("#f-mapping").value="0"; $("#f-bossing").value="0"; apply();
 };
 const apply=()=>{
  const q=$("#f-q").value.toLowerCase();
  let out=D.builds.filter(b=>
   (!q||JSON.stringify(b).toLowerCase().includes(q)) &&
   FILTERS.every(([k])=>!get(k)||b[k]===get(k)) &&
   b.mapping>=+get("mapping") && b.bossing>=+get("bossing") &&
   (!$("#f-beginner").checked || (b.difficulty==="Easy"&&b.budget==="Low")));
  const sort=get("sort"), tierRank={S:0,A:1,B:2,C:3}, budgetRank={Low:0,Medium:1,High:2};
  out.sort((a,b)=> sort==="mapping" ? b.mapping-a.mapping || b.bossing-a.bossing
    : sort==="bossing" ? b.bossing-a.bossing || b.mapping-a.mapping
    : sort==="budget" ? (budgetRank[a.budget]??9)-(budgetRank[b.budget]??9)
    : sort==="name" ? a.name.localeCompare(b.name)
    : tierRank[a.tier]-tierRank[b.tier] || (b.mapping+b.bossing)-(a.mapping+a.bossing));
  $("#build-count").innerHTML=`${out.length} <span class="muted">of ${D.builds.length} builds</span>`;
  grid.innerHTML=out.map(buildCard).join("")||'<div class="notice"><b>No builds match.</b> Loosen a filter, or tap Reset filters.</div>';
  const chips=[];
  if(q) chips.push(["q","Search: "+$("#f-q").value]);
  if($("#f-beginner").checked) chips.push(["beginner","Beginner friendly"]);
  FILTERS.forEach(([k,label])=>{ if(get(k)) chips.push([k,label+": "+get(k)]); });
  if(+get("mapping")) chips.push(["mapping","Mapping ≥ "+get("mapping")]);
  if(+get("bossing")) chips.push(["bossing","Bossing ≥ "+get("bossing")]);
  $("#active-chips").innerHTML = chips.length
    ? `<p class="small muted" style="margin-bottom:4px">Active filters — tap to remove:</p>` +
      chips.map(([k,label])=>`<button class="chip" data-clear="${k}" aria-label="Remove filter ${esc(label)}">${esc(label)} <b aria-hidden="true">×</b></button>`).join("")
    : "";
  document.querySelectorAll("[data-clear]").forEach(btn=>btn.addEventListener("click",()=>{
    const k=btn.dataset.clear;
    if(k==="q") $("#f-q").value="";
    else if(k==="beginner") $("#f-beginner").checked=false;
    else if(k==="mapping"||k==="bossing") $("#f-"+k).value="0";
    else $("#f-"+k).value="";
    apply();
  }));
 };
 document.querySelectorAll(".filters input,.filters select").forEach(el=>el.addEventListener("input",apply));
 $("#f-reset").addEventListener("click",reset);
 $("#f-more").addEventListener("click",e=>{
   const adv=$("#f-advanced"), open=adv.hidden;
   adv.hidden=!open; e.currentTarget.setAttribute("aria-expanded",String(open));
   e.currentTarget.textContent=open?"Fewer filters":"More filters";
 });
 apply();
}
function wireTabs(){
 const tabs=document.querySelectorAll(".tab");
 tabs.forEach(tab=>tab.addEventListener("click",()=>{
   tabs.forEach(t=>{t.classList.toggle("active",t===tab);t.setAttribute("aria-selected",String(t===tab));});
   document.querySelectorAll(".tab-panel").forEach(p=>p.hidden = p.dataset.panel!==tab.dataset.tab);
   window.dispatchEvent(new Event("resize"));
 }));
 document.querySelectorAll(".gem-panel").forEach(panel=>{
  const subs=panel.querySelectorAll(".subtab");
  subs.forEach(tab=>tab.addEventListener("click",()=>{
   subs.forEach(t=>{t.classList.toggle("active",t===tab);t.setAttribute("aria-selected",String(t===tab));});
   panel.querySelectorAll(".subtab-panel").forEach(p=>p.hidden = p.dataset.subpanel!==tab.dataset.subtab);
   window.dispatchEvent(new Event("resize"));
  }));
 });
}
function wireCompare(){
 const out=$("#cmp-out"); if(!out) return;
 $("#cmp-0").value=D.builds[0].id; $("#cmp-1").value=D.builds[1].id;
 const apply=()=>{
  const picked=[0,1,2].map(i=>D.builds.find(b=>b.id===$("#cmp-"+i).value)).filter(Boolean);
  if(picked.length<2){out.innerHTML='<div class="notice">Pick at least two builds to compare.</div>';return;}
  const row=(label,f)=>`<tr><th>${label}</th>${picked.map(b=>`<td>${f(b)}</td>`).join("")}</tr>`;
  out.innerHTML=`<div class="table-wrap"><table>${row("",b=>`${buildMedallion(b)} <b>${tierBadge(b.tier)} <a href="#/build/${esc(b.id)}">${esc(b.name)}</a></b>`)}
  ${row("Class / Ascendancy",b=>esc(b.class+" / "+b.ascendancy))}${row("Main skill",b=>esc(b.mainSkill))}
  ${row("Budget",b=>esc(b.budget))}${row("Difficulty",b=>esc(b.difficulty))}
  ${row("Mapping",b=>score(b.mapping))}${row("Bossing",b=>score(b.bossing))}
  ${row("Strengths",b=>esc(b.strengths.join("; ")))}${row("Weaknesses",b=>esc(b.weaknesses.join("; ")))}
  ${row("Confidence",b=>esc(cap(b.confidence)+" · "+cap(b.verification)))}</table></div>`;
 };
 [0,1,2].forEach(i=>$("#cmp-"+i).addEventListener("change",apply)); apply();
}
function wireSkills(){
 const out=$("#skill-out"); if(!out) return;
 const apply=()=>{
  const q=$("#skill-q").value.toLowerCase();
  const list=D.skills.filter(s=>!q||JSON.stringify(s).toLowerCase().includes(q));
  $("#skill-count").innerHTML=`${list.length} <span class="muted">of ${D.skills.length} skills</span>`;
  out.innerHTML=`<div class="grid">${list.map(s=>`<article class="card">
   <div class="card-head">${entryIcon(s)}<div><h3>${esc(s.name)}</h3>
   <div class="sub">${esc(s.type)} · ${esc(s.weapon)} · ${esc(s.tags)}</div></div></div>
   <p class="card-line">${esc(shortLine(s.note||"",18))}</p>
   ${more("Role · Scaling · Synergies",`${s.role?`<p class="small"><b>Role:</b> ${esc(s.role)}</p>`:""}
   ${s.scaling?`<p class="small"><b>Scaling:</b> ${esc(s.scaling)}</p>`:""}
   ${(s.synergies||[]).length?`<p class="small"><b>Synergies</b></p>${ulist(s.synergies)}`:""}`)}
   </article>`).join("")}</div>`;
 };
 $("#skill-q").addEventListener("input",apply); apply();
}
function wireGems(){
 const q=$("#gem-q"); if(!q) return;
 let type="all";
 const apply=()=>{
  const needle=q.value.trim().toLowerCase(); let shown=0;
  document.querySelectorAll("[data-gem-search]").forEach(row=>{
   const ok=(type==="all"||row.dataset.gemType===type)&&(!needle||row.dataset.gemSearch.includes(needle));
   row.hidden=!ok; if(ok) shown++; });
  document.querySelectorAll("[data-gem-section]").forEach(sec=>{
   sec.hidden=![...sec.querySelectorAll("[data-gem-search]")].some(r=>!r.hidden); });
  $("#gem-count").innerHTML=`${shown} <span class="muted">gemstones shown</span>`; };
 q.addEventListener("input",apply);
 document.querySelectorAll("[data-gem-filter]").forEach(btn=>btn.addEventListener("click",()=>{
  type=btn.dataset.gemFilter;
  document.querySelectorAll("[data-gem-filter]").forEach(x=>x.classList.toggle("active",x===btn));
  apply(); }));
 apply();
}
async function api(path, opts){
 const r=await fetch(path,opts); if(!r.ok) throw new Error("HTTP "+r.status); return r.json();
}
function wireControl(){
 const status=$("#control-status"); if(!status) return;
 const offline=()=>{status.className="notice error";status.innerHTML="<b>Local server not running.</b> Research needs it: run <code>START_POE2_PLATFORM.bat</code> (Windows) or <code>python server.py</code>, then open <code>http://127.0.0.1:8765</code>. Everything else works offline.";};
 const refresh=async()=>{
  try{
   const [stats,logs,outdated]=await Promise.all([api("api/stats"),api("api/logs"),api("api/outdated")]);
   status.className="notice";status.innerHTML="<b>Local server connected.</b> Crawling respects robots.txt and rate limits. No login or paywall bypass.";
   $("#stats-out").textContent=JSON.stringify(stats,null,2);
   $("#outdated-out").textContent=JSON.stringify(outdated,null,2);
   $("#logs-out").textContent=(logs.logs||[]).map(l=>`${l.ts} [${l.level}] ${l.message}`).join("\n")||"No logs yet.";
  }catch(e){ offline(); }
 };
 $("#refresh-stats").addEventListener("click",refresh);
 $("#run-research").addEventListener("click",async()=>{
  const topic=$("#topic").value.trim();
  const urls=$("#urls").value.split("\n").map(s=>s.trim()).filter(Boolean);
  status.textContent="Research running… Crawling is rate-limited, so this can take a while.";
  try{
   const res=await api("api/research",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({topic,urls})});
   status.className="notice";status.textContent="Research finished: "+JSON.stringify(res);
  }catch(e){ offline(); }
  refresh();
 });
 refresh();
}

function wireLocalProfile(){
 refreshProfileChip();
 const form=$("#local-login-form"); if(!form) return;
 const msg=$("#local-login-msg");
 form.addEventListener("submit",async e=>{
  e.preventDefault();
  const name=$("#local-name").value.trim(), pin=$("#local-pin").value;
  if(name.length<2){msg.textContent="Profile name minimum 2 characters.";return;}
  if(pin.length<4){msg.textContent="PIN minimum 4 characters.";return;}
  const key=localProfileKey(name); let p=LOCAL_STORE.profiles[key];
  if(!p){
   const salt=(window.crypto&&crypto.getRandomValues)
    ? [...crypto.getRandomValues(new Uint8Array(12))].map(x=>x.toString(16).padStart(2,"0")).join("")
    : String(Date.now())+Math.random().toString(16).slice(2);
   p={name,salt,hash:await localPinHash(name,pin,salt),favorites:[]};
   LOCAL_STORE.profiles[key]=p;
  }else if(p.hash!==await localPinHash(name,pin,p.salt)){
   msg.textContent="Wrong PIN for this profile."; return;
  }
  LOCAL_STORE.session=key; localStoreSave(LOCAL_STORE);
  location.hash="#/favorites"; render();
 });
 const guest=$("#local-guest");
 if(guest) guest.addEventListener("click",()=>{LOCAL_STORE.session=null;localStoreSave(LOCAL_STORE);location.hash="#/favorites";render();});
 const out=$("#local-logout");
 if(out) out.addEventListener("click",()=>{LOCAL_STORE.session=null;localStoreSave(LOCAL_STORE);render();});
}

function render(){
 const hash=(location.hash||"#/dashboard").replace(/^#\//,"");
 const [pageRaw,arg,sub]=hash.split("/");
 const [page,query]=pageRaw.split("?");
 window.__passiveQuery=query||"";
 const title = page==="build" ? ((D.builds.find(b=>b.id===arg)||{}).name||"Build") : page==="endgame"&&arg ? (((gd("endgame").guides||[]).find(g=>g.id===arg)||{}).title||"Endgame Guides") : (page==="login"?"Local Login":(SECTIONS.find(s=>s[0]===page)||["","Dashboard"])[1]);
 $("#page-title").textContent=title; document.title=title+" · PoE 2 Research Platform";
 document.querySelectorAll("#nav a").forEach(a=>a.classList.toggle("active",a.dataset.nav===page||(page==="build"&&a.dataset.nav==="builds")));
 $("#app").innerHTML = page==="build" ? views.build(arg,sub)
  : page==="gear" ? views.gear(decodeURIComponent(arg||""))
  : page==="endgame" ? views.endgame(decodeURIComponent(arg||""))
  : (views[page]||views.dashboard)();
 wireIconTooltips(); wireGearDoll(); iconTipHide();
 wireLocalProfile(); wireBuilds(); wireTabs(); wireCompare(); wireSkills(); wireGems(); wireControl(); loadTreePlanner(); wireEndgameTrees();
 window.scrollTo(0,0);
}
window.addEventListener("hashchange",render);

$("#global-search").addEventListener("input",e=>{
 const q=e.target.value.trim().toLowerCase(); const box=$("#search-results");
 if(q.length<2){box.innerHTML="";return;}
 const hits=[];
 D.builds.filter(b=>JSON.stringify(b).toLowerCase().includes(q)).slice(0,6).forEach(b=>hits.push(`<li><span class="tag">Build</span> <a href="#/build/${esc(b.id)}">${esc(b.name)}</a></li>`));
 D.skills.filter(s=>JSON.stringify(s).toLowerCase().includes(q)).slice(0,4).forEach(s=>hits.push(`<li><span class="tag">Skill</span> <a href="#/skills">${esc(s.name)}</a></li>`));
 if(/resist|cap|chaos/.test(q)) hits.push(`<li><span class="tag">Guide</span> <a href="#/resistances">Resistance Guide</a></li>`);
 if(/gem|uncut|support|spirit gem|level req/.test(q)) hits.push(`<li><span class="tag">Guide</span> <a href="#/gems">Gemstones — uncut level requirements</a></li>`);
 if(/map|waystone|atlas|tablet|faction|castle|maraketh/.test(q)) hits.push(`<li><span class="tag">Guide</span> <a href="#/mapping">Mapping Guide — Tier 1 to Tier 15</a></li>`);
 if(/endgame|atlas|hilda|doryani|jado|breach|delirium|ritual|abyss|expedition|vaal|pinnacle|trial|faction|castle|craft|verisium|farm/.test(q)) hits.push(`<li><span class="tag">Guide</span> <a href="#/endgame">Endgame Guides — all trees and content</a></li>`);
 if(/charm|thawing|ancient vows|belt slot/.test(q)) hits.push(`<li><span class="tag">Guide</span> <a href="#/charms">Charms Guide</a></li>`);
 D.items.filter(i=>JSON.stringify(i).toLowerCase().includes(q)).slice(0,4).forEach(i=>hits.push(`<li><span class="tag">Item</span> <a href="#/items">${esc(i.name)}</a></li>`));
 box.innerHTML=`<div class="notice search-results"><b>Results</b><ul>${hits.join("")||"<li>No matches. Try a build, skill or item name.</li>"}</ul></div>`;
});
render();
