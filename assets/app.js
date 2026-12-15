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
function medallion(glyphName, deep, bright, cls="medallion"){
 const id = "m"+(++uid);
 return `<svg class="${cls}" viewBox="0 0 64 64" aria-hidden="true">
  <defs><radialGradient id="${id}" cx=".38" cy=".32" r=".95">
   <stop offset="0" stop-color="${deep}"/><stop offset="1" stop-color="#10131b"/></radialGradient></defs>
  <circle cx="32" cy="32" r="30" fill="url(#${id})" stroke="${bright}" stroke-width="2"/>
  <circle cx="32" cy="32" r="25.5" fill="none" stroke="${bright}" stroke-width="1" opacity=".45"/>
  <g transform="translate(13,13) scale(.6)">${glyph(glyphName,bright,3.6)}</g></svg>`;
}
const buildArt = b => { const [deep,bright,accent] = artForClass(b.class);
  return banner(keyArt(b.mainSkill+" "+b.name)[0], deep, bright, accent, "art-banner", b.name+" artwork"); };
const buildMedallion = b => { const [deep,bright] = artForClass(b.class);
  return medallion(keyArt(b.mainSkill+" "+b.name)[0], deep, bright, "medallion sm"); };
/* ================= hybrid art: real game icons + SVG fallback =================
   Jack's decision 2026-12-15 (informed of the GGG Terms grey area): real icons
   ONLY for skill gems, items/uniques, currency/crafting orbs, hotlinked from
   PoE2 Wiki / ExileData (per-entry iconSource in data). Banners/emblems stay
   original SVG. Offline or dead link: img removes itself, medallion remains. */
function entryIcon(e, cls=""){
 const [g,deep,bright] = keyArt(e.name);
 const med = medallion(g,deep,bright,"medallion"+(cls?" "+cls:""));
 if(!e.iconUrl) return med;
 return `<span class="icon-wrap${cls?" "+cls:""}" title="${esc(e.iconSource||"Game icon")}">${med}<img class="game-icon" src="${esc(e.iconUrl)}" alt="${esc(e.name)} game icon" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()"></span>`;
}
const skillByName = name => {
 const clean = String(name||"").replace(/\s*\(.*\)\s*$/,"").trim();
 return D.skills.find(s=>s.name===clean) || D.skills.find(s=>clean.startsWith(s.name));
};
const ulist = arr => `<ul>${(arr||[]).map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`;
const olist = arr => `<ol>${(arr||[]).map(x=>`<li>${esc(String(x).replace(/^\d+\.\s*/,""))}</li>`).join("")}</ol>`;
const basisBadge = d => d ? `<span class="basis basis-${esc(d.basis)}" title="Detail research basis">${esc(d.basis)} detail</span>` : "";
function gapsBlock(gaps, sources, label="Known gaps & detail sources"){
 if(!(gaps||[]).length && !(sources||[]).length) return "";
 return `<details class="gaps"><summary>${label} (${(gaps||[]).length} gaps · ${(sources||[]).length} sources)</summary>
  ${(gaps||[]).length?`<h4>Known gaps — not verified, not invented</h4>${ulist(gaps)}`:""}
  ${(sources||[]).length?`<h4>Sources</h4><ul>${sources.map(s=>`<li><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>${s.creator?` — ${esc(s.creator)}`:""}</li>`).join("")}</ul>`:""}
 </details>`;
}
const gd = sec => (D.guideDetail||{})[sec]||{};


/* ================= shared bits ================= */
const tierBadge = t => `<span class="tier tier-${esc(t)}" title="${esc(t)} tier">${esc(t)}</span>`;
const kindTag = e => `<span class="tag">${esc(e.kind||"")}</span><span class="tag">confidence: ${esc(e.confidence||"?")}</span>`;
const score = n => `<span class="score" title="${n}/5" aria-label="${n} of 5">${"●".repeat(n)}<span class="off">${"●".repeat(5-n)}</span></span>`;
const bar = (label,n) => `<div class="bar-row"><span class="bar-label">${label}</span>
  <span class="bar" role="img" aria-label="${label} ${n} of 5"><i style="width:${n*20}%"></i></span><span class="bar-val">${n}/5</span></div>`;
const pills = b => `<span class="pill ${b.budget==="Low"?"good":""}">Budget <b>${esc(b.budget)}</b></span>
  <span class="pill ${b.difficulty==="Easy"?"good":b.difficulty==="Hard"?"warn":""}">Difficulty <b>${esc(b.difficulty)}</b></span>`;

const SECTIONS = [
 ["dashboard","Dashboard","home"],["beginner","Beginner Path","compass"],["tiers","Class Tier List","chart"],
 ["builds","Build Database","atlas"],["compare","Build Comparison","compare"],["skills","Skill Gems","gem"],
 ["passive","Passive Skill Tree","tree"],["items","Items & Equipment","shield"],["crafting","Crafting","anvil"],
 ["bosses","Boss Guides","crown"],["farming","Farming Guides","coins"],["mechanics","Game Mechanics","gear"],
 ["patches","Patch History","scroll"],["sources","Research Sources","book"],["control","Research Control Panel","eye"]
];
$("#nav").innerHTML = SECTIONS.map(([id,label,g])=>
 `<a href="#/${id}" data-nav="${id}"><svg viewBox="0 0 64 64" aria-hidden="true">${glyph(g,"currentColor",4)}</svg><span>${label}</span></a>`).join("");
$("#version-badge").textContent = `PoE 2 ${D.meta.gameVersion} · ${D.meta.league}`;
$("#brand-sub").textContent = `${D.meta.gameVersion} · ${D.meta.league}`;
$("#researched-at").textContent = D.meta.researchedAt;

function buildCard(b){
 return `<article class="card build-card">${buildArt(b)}
  <h3>${tierBadge(b.tier)} <a href="#/build/${esc(b.id)}">${esc(b.name)}</a></h3>
  <p class="muted" style="margin-top:0">${esc(b.class)} · ${esc(b.ascendancy)} · ${esc(b.mainSkill)}</p>
  <p>${esc(b.summary)}</p>
  <div class="bars">${bar("Mapping",b.mapping)}${bar("Bossing",b.bossing)}</div>
  <p>${pills(b)}</p><div class="spacer"></div>
  <p>${(b.tags||[]).map(t=>`<span class="tag">${esc(t)}</span>`).join("")}</p>
  <p class="small muted">Confidence ${esc(b.confidence)} · ${esc(b.verification)}${b.detail?` · detail: ${esc(b.detail.basis)}`:""}</p></article>`;
}
/* card grid with medallion art for any named entry list */
function artCards(list, bodyKey="detail", subFn=null){
 return `<div class="grid">${list.map(e=>{
  const [g,deep,bright] = keyArt(e.name);
  return `<article class="card">
   <div class="card-head">${entryIcon(e)}<div><h3>${esc(e.name)}</h3>
   ${subFn?`<div class="sub">${subFn(e)}</div>`:""}</div></div>
   <p>${esc(e[bodyKey]||e.effect||e.note||"")}</p>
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
 if(!url) return `<div class="item-art">${med}</div>`;
 return `<div class="item-art" title="${esc(i.iconSource||"Game icon")}">${med}<img class="item-img" src="${esc(url)}" alt="${esc(i.name)} game item image" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()"></div>`;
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
  <p>${esc(i.note||i.whyItMatters||"")}</p>
  ${i.whyItMatters&&i.note?`<p class="small"><b>Why it matters:</b> ${esc(i.whyItMatters)}</p>`:""}
  <p>${kindTag(i)}</p>
  <details class="item-detail"><summary>Item detail — full mods</summary>${itemTooltip(i)}</details>
 </article>`;
}
function treeAtlas(){
 const a=D.passiveTreeAtlas; if(!a) return "";
 const starts=a.nodes.filter(n=>n.type==="class-start");
 const lines=a.nodes.filter(n=>n.type!=="jewel").map(n=>{
   const s=starts.reduce((best,c)=>{const d=(c.x-n.x)**2+(c.y-n.y)**2;return d<best.d?{c,d}:best;},{c:starts[0],d:1e18}).c;
   return `<line x1="${s.x}" y1="${s.y}" x2="${n.x}" y2="${n.y}" class="tree-path"/>`;}).join("");
 const rings=[150,245,330].map(r=>`<circle cx="500" cy="430" r="${r}" class="tree-ring"/>`).join("");
 const nodeSvg=a.nodes.map(n=>{
   const cls=n.type==="keystone"?"tn-key":n.type==="class-start"?"tn-start":"tn-jewel";
   const r=n.type==="keystone"?17:n.type==="class-start"?26:10;
   const label=n.type==="jewel"?"":`<text x="${n.x}" y="${n.y+r+17}" class="tree-label">${esc(n.name.replace(" start",""))}</text>`;
   return `<g class="tree-node ${cls}" data-node="${esc(n.id)}" tabindex="0" role="button" aria-label="${esc(n.name)}">
     <circle cx="${n.x}" cy="${n.y}" r="${r+9}" class="tn-hit"/><circle cx="${n.x}" cy="${n.y}" r="${r}" class="tn-dot"/>${label}</g>`;}).join("");
 return `<h2>Skill tree atlas (schematic)</h2>
 <p class="muted">${esc(a.label)}</p>
 <p class="planner-links"><a class="planner-btn" href="${esc(a.plannerUrl)}" target="_blank" rel="noopener">Open Maxroll Passive Tree planner ↗</a>
 <a class="planner-btn alt" href="${esc(a.officialUrl)}" target="_blank" rel="noopener">Official tree page ↗</a></p>
 <div class="tree-wrap"><svg id="tree-svg" viewBox="0 0 1000 860" role="group" aria-label="Schematic passive skill tree: class starts, keystones and jewel sockets">
  ${rings}${lines}
  <circle cx="500" cy="430" r="58" class="tree-centre"/>
  <text x="500" y="422" class="tree-centre-label">Ascendancy</text>
  <text x="500" y="446" class="tree-centre-label">centre ring</text>
  ${nodeSvg}</svg></div>
 <div id="tree-detail" class="card tree-detail" aria-live="polite"><h3>Tap a node</h3>
 <p class="muted">${starts.length} class starts · ${a.nodes.filter(n=>n.type==="keystone").length} keystones · jewel-socket ring (63 sockets reported in 1.0). Gold = keystone, large = class start, small = jewel socket.</p></div>
 <div class="grid">${a.regions.map(r=>`<article class="card"><h3>${esc(r.name)}</h3><p>${esc(r.focus)}</p></article>`).join("")}</div>`;
}
function ascendancyPanels(){
 return `<h2>Ascendancies by class</h2><p class="muted">Ascendancy trees sit in the centre ring, unlocked by Ascension Trials — 2 points per trial difficulty, 8 total. Node order below is from this site's build guides where researched.</p>
 <div class="grid">${D.classes.map(c=>{
   const orders=D.builds.filter(b=>b.class===c.name&&b.detail&&b.detail.ascendancyOrder&&b.detail.ascendancyOrder.length)
     .map(b=>`<p class="small"><b>${esc(b.ascendancy)} order</b> (<a href="#/build/${esc(b.id)}">${esc(b.name)}</a>): ${b.detail.ascendancyOrder.map(esc).join(" → ")}</p>`).join("");
   return `<article class="card"><h3>${esc(c.name)}</h3><div class="sub">${esc(c.attributes)} · ${esc(c.weapons)}</div>
   <p>${c.ascendancies.map(x=>`<span class="tag">${esc(x)}</span>`).join(" ")}</p>${orders||'<p class="small muted">No researched node order yet — see build pages.</p>'}</article>`;}).join("")}</div>`;
}
function wireTree(){
 const svg=document.querySelector("#tree-svg"); if(!svg) return;
 const show=id=>{const n=(D.passiveTreeAtlas.nodes||[]).find(x=>x.id===id); if(!n) return;
   document.querySelectorAll(".tree-node").forEach(g=>g.classList.toggle("sel",g.dataset.node===id));
   $("#tree-detail").innerHTML=`<h3>${esc(n.name)}</h3><div class="sub">${esc(n.type)}</div><p>${esc(n.effect)}</p>${n.usedBy?`<p class="small"><b>Used by:</b> ${esc(n.usedBy)}</p>`:""}`;};
 svg.querySelectorAll(".tree-node").forEach(g=>{
   g.addEventListener("click",()=>show(g.dataset.node));
   g.addEventListener("mouseenter",()=>show(g.dataset.node));
   g.addEventListener("focus",()=>show(g.dataset.node));
   g.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();show(g.dataset.node);}});
 });
}

const views = {
 dashboard(){
  const s = D.builds.filter(b=>b.tier==="S");
  const picks = D.builds.filter(b=>b.difficulty==="Easy"&&b.budget==="Low");
  return `<div class="hero">${heroArt()}<div class="hero-body">
   <h2>The Atlas of Wraeclast — PoE 2 ${esc(D.meta.patch)}</h2>
   <p>${esc(D.meta.league)} league. ${esc(D.meta.disclaimer)}</p>
   <div class="btn-row"><a class="btn" href="#/beginner">Beginner Path: creation → endgame</a>
   <a class="btn secondary" href="#/builds">Browse all ${D.builds.length} builds</a></div></div></div>
  <div class="stats">
   <div class="stat"><b>${D.classes.length}</b>Classes</div>
   <div class="stat"><b>${D.classes.reduce((a,c)=>a+c.ascendancies.length,0)}</b>Ascendancies</div>
   <div class="stat"><b>${D.builds.length}</b>Builds</div>
   <div class="stat"><b>${D.skills.length}</b>Skills tracked</div>
   <div class="stat"><b>${D.sources.length}</b>Sources</div>
  </div>
  <h2>S-tier consensus starters</h2>
  <p class="muted">Why these? They topped multiple independent community lists in launch week. Sources disagree on some — each build shows its confidence and provenance. Tiers will move with hotfixes.</p>
  <div class="grid">${s.map(buildCard).join("")}</div>
  <h2>Beginner picks (easy + low budget)</h2>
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
  return `<div class="notice"><b>Beginner Path</b> — ${esc(bp.intro||"")}</div>
  <p class="muted">Ten researched steps, creation → pinnacles. Follow in order; each build page has its own leveling / gem-link detail. Where no sourced number exists, the step says so instead of inventing one.</p>
  <h2>The 10 steps</h2>
  <div class="timeline">${steps}</div>
  <h2>Beginner-safe starters (Easy + Low budget)</h2>
  <div class="grid">${picks.map(buildCard).join("")}</div>
  ${gapsBlock(bp.gaps,bp.sources,"Beginner Path gaps & sources")}
  <details class="gaps"><summary>Stage summary (earlier synthesis, 7 stages)</summary>
  <div class="timeline">${stages}</div></details>
  <div class="btn-row"><a class="btn secondary" href="#/builds">Browse all builds</a>
  <a class="btn secondary" href="#/mechanics">Mechanics</a><a class="btn secondary" href="#/crafting">Crafting</a></div>`;
 },
 tiers(){
  const rows = ["S","A","B"].map(t=>`<div class="tier-row"><div class="tier-label tier-${t}">${t}</div><div class="tier-items">${
    D.builds.filter(b=>b.tier===t).map(b=>`<a href="#/build/${esc(b.id)}">${buildMedallion(b)}<span>${esc(b.name)}<small>${esc(b.class)} · ${esc(b.ascendancy)}</small></span></a>`).join("")||'<span class="muted">—</span>'}</div></div>`).join("");
  const classes = D.classes.map(c=>{
   const [deep,bright,accent,g] = artForClass(c.name);
   return `<article class="card">${banner(g,deep,bright,accent,"art-banner",c.name+" heraldry")}
   <h3>${tierBadge(c.tier)} ${esc(c.name)}</h3>
   <p class="muted" style="margin-top:0">${esc(c.attributes)} · ${esc(c.weapons)}</p>
   <p>${esc(c.playstyle)}</p>
   ${c.note?`<p class="small muted">${esc(c.note)}</p>`:""}
   <div class="bars">${bar("Beginner",c.beginner)}</div>
   <div class="asc-chips">${c.ascendancies.map(a=>`<span class="asc-chip">${medallion(g,deep,bright,"medallion sm")}${esc(a)}</span>`).join("")}</div>
   </article>`;}).join("");
  return `<div class="notice"><b>How to read this list.</b> Class facts are official; tiers are an AI synthesis of community
   opinion from launch week (Dec 12–15, 2026), cross-checked across the sources in
   <a href="#/sources">Research Sources</a>. S = topped most lists, A = strong with one caveat, B = solid but slower or
   less proven. Hotfixes move tiers — check each build's confidence before committing currency.
   Templar and Marauder are not released yet.</div>
  ${rows}
  <h2>All classes &amp; ascendancies</h2><div class="grid wide">${classes}</div>`;
 },
 builds(){
  const uniq = k => [...new Set(D.builds.map(b=>b[k]))].sort();
  const sel = (id,label,vals)=>`<label>${label}<select id="f-${id}"><option value="">All</option>${vals.map(v=>`<option>${esc(v)}</option>`).join("")}</select></label>`;
  return `<p class="muted">Filter instantly. Start with class or the beginner toggle; open <b>More filters</b> for the rest.</p>
  <div class="filters">
   <label class="f-search">Search<input id="f-q" type="search" placeholder="Build, skill, ascendancy…"></label>
   <label class="toggle"><input type="checkbox" id="f-beginner"> Beginner friendly</label>
   ${sel("class","Class",uniq("class"))}
   <label>Sort by<select id="f-sort">
     <option value="tier">Tier (S first)</option><option value="mapping">Mapping</option>
     <option value="bossing">Bossing</option><option value="budget">Budget (low first)</option>
     <option value="name">Name</option></select></label>
  </div>
  <div class="btn-row" style="margin-top:0">
    <button class="btn secondary" id="f-more" aria-expanded="false">More filters</button>
    <button class="btn secondary" id="f-reset">Reset all</button>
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
 build(id){
  const b = D.builds.find(x=>x.id===id);
  if(!b) return `<div class="notice error">Build not found. <a href="#/builds">Back to database</a></div>`;
  const d = b.detail||{};
  const [deep,bright,accent] = artForClass(b.class);
  const prog = b.progression ? `<div class="timeline">
   ${[["Stage 1 · Leveling (Acts 1–6)",b.progression.leveling,"sword"],
      ["Stage 2 · Early maps",b.progression.earlyMaps,"map"],
      ["Stage 3 · Endgame",b.progression.endgame,"crown"]].map(([t,arr,g],i)=>`
    <article class="card stage">${banner(g,deep,bright,accent,"art-banner",t+" artwork")}
     <div class="stage-top"><div class="stage-num">${i+1}</div><h3>${t}</h3></div>
     ${olist(arr)}</article>`).join("")}
   </div><p class="small muted">${esc(b.progression.kind)} — ${esc(b.progression.note)}
   General journey: <a href="#/beginner">Beginner Path</a>. Researched step-by-step leveling is in the Leveling tab.</p>`
   : '<p class="muted">No progression recorded yet.</p>';
  const gemLinks = (d.gemLinks||[]).map(gl=>{
    const sk = skillByName(gl.skill);
    return `<article class="card">
     <div class="card-head">${sk?entryIcon(sk):medallion(keyArt(gl.skill)[0],keyArt(gl.skill)[1],keyArt(gl.skill)[2])}
     <div><h3>${esc(gl.skill)}</h3></div></div>
     <p>${(gl.supports||[]).length?gl.supports.map(s=>`<span class="tag support-chip">${esc(s)}</span>`).join(""):'<span class="muted small">No supports listed (persistent / unsupported early)</span>'}</p>
     ${gl.notes?`<p class="small">${esc(gl.notes)}</p>`:""}</article>`;}).join("");
  const gearCards = (d.gearBySlot||[]).map(g=>`<article class="card">
     <h3>${esc(g.slot)}</h3>
     <p><b>Priorities:</b> ${esc(g.priorities)}</p>
     <p class="small"><b>Budget:</b> ${esc(g.budgetOption)}</p>
     <p class="small"><b>Endgame:</b> ${esc(g.endgameOption)}</p></article>`).join("");
  const tabs = ["Overview","Leveling","Gem Links","Gear","Passives","Playstyle","Upgrades","Tips","Progression"];
  return `<p><a href="#/builds">← Build Database</a></p>
  ${banner(keyArt(b.mainSkill+" "+b.name)[0],deep,bright,accent,"art-banner tall",b.name+" hero artwork")}
  <h2 style="margin-top:.2em">${tierBadge(b.tier)} ${esc(b.name)}</h2>
  <p class="muted">${esc(b.class)} · ${esc(b.ascendancy)} · Main skill: ${esc(b.mainSkill)} · Version ${esc(b.version)}</p>
  <p>${pills(b)} ${basisBadge(d)} <span class="pill">Detail confidence <b>${esc(d.confidence||b.confidence)}</b></span></p>
  ${d.basis==="partial"?`<div class="notice"><b>Partial detail:</b> primary-guide coverage for this build was thinner than the sourced builds. Treat exact links/order as provisional — gaps are listed in Overview, never filled by invention.</div>`:""}
  <div class="bars" style="max-width:520px">${bar("Mapping",b.mapping)}${bar("Bossing",b.bossing)}</div>
  <div class="tabs" role="tablist" aria-label="Build sections">
   ${tabs.map((t,i)=>`<button class="tab${i===0?" active":""}" role="tab" aria-selected="${i===0}" data-tab="${t.toLowerCase().replace(/ /g,"-")}">${t}</button>`).join("")}
  </div>
  <section class="tab-panel" data-panel="overview">
   <h2>Why this build</h2><p>${esc(b.summary)}</p>
   <div class="grid">
    <article class="card"><h3>Strengths</h3>${ulist(b.strengths)}</article>
    <article class="card"><h3>Weaknesses</h3>${ulist(b.weaknesses)}</article>
   </div>
   <h2>Ascendancy order</h2>${olist(d.ascendancyOrder)}
   <h2>Key uniques</h2>${ulist(d.keyUniques)}
   <h2>Provenance</h2>
   <p>Creator/source: ${esc(b.creator)}<br>Kind: ${esc(b.kind)} · Confidence: ${esc(b.confidence)} · Verification: ${esc(b.verification)}<br>
   Detail basis: <b>${esc(d.basis||"none")}</b> · Detail confidence: ${esc(d.confidence||"—")} · Detail verification: ${esc(d.verification||"—")}</p>
   <h3>Detail sources</h3>
   <ul>${(d.sources||[]).map(s=>`<li><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>${s.creator?` — ${esc(s.creator)}`:""}</li>`).join("")}</ul>
   <h3>All build sources</h3>
   <ul>${b.sources.map(u=>`<li><a class="source-url" href="${esc(u)}" target="_blank" rel="noopener">${esc(u)}</a></li>`).join("")}</ul>
   ${gapsBlock(d.gaps,[],"Known gaps for this build")}
  </section>
  <section class="tab-panel" data-panel="leveling" hidden>
   <h2>Leveling, step by step</h2>
   <p class="muted">Researched act/level milestones for this build (${esc(d.basis||"")} detail, confidence ${esc(d.confidence||"—")}).</p>
   <article class="card">${olist(d.leveling)}</article>
  </section>
  <section class="tab-panel" data-panel="gem-links" hidden>
   <h2>Gem links</h2>
   <p class="muted">Skill → supports as researched. Verify after hotfixes — 1.0 changed several supports. Earlier summary: ${esc(b.supports)}</p>
   <div class="grid">${gemLinks}</div>
  </section>
  <section class="tab-panel" data-panel="gear" hidden>
   <h2>Gear by slot</h2>
   <p class="muted">Priorities per slot, with budget and endgame options. Summary order: ${(b.gear||[]).map(esc).join(" → ")}</p>
   <div class="grid">${gearCards}</div>
   <h2>Key uniques</h2>${ulist(d.keyUniques)}
  </section>
  <section class="tab-panel" data-panel="passives" hidden>
   <h2>Ascendancy order</h2>${olist(d.ascendancyOrder)}
   <h2>Passive priorities</h2>${olist(d.passivePriorities)}
   <p class="muted">Direction: ${esc(b.passive)}</p>
   <p>Why defence first: resistances and life pool decide whether maps feel playable; damage nodes come after caps.
   Use a 1.0 planner for node-by-node — do not copy 0.5 trees (crit nodes were removed).</p>
  </section>
  <section class="tab-panel" data-panel="playstyle" hidden>
   <h2>Rotation</h2><article class="card">${olist(d.rotation)}</article>
   <h2>Defenses</h2><article class="card">${ulist(d.defenses)}</article>
  </section>
  <section class="tab-panel" data-panel="upgrades" hidden>
   <h2>Upgrade path (in order)</h2><article class="card">${olist(d.budgetUpgrades)}</article>
   <h2>Endgame scaling</h2><article class="card">${ulist(d.endgameScaling)}</article>
  </section>
  <section class="tab-panel" data-panel="tips" hidden>
   <div class="grid">
    <article class="card"><h3>Mapping tips</h3>${ulist(d.mappingTips)}</article>
    <article class="card"><h3>Bossing tips</h3>${ulist(d.bossingTips)}</article>
   </div>
  </section>
  <section class="tab-panel" data-panel="progression" hidden>
   <h2>Progression: leveling → early maps → endgame</h2>${prog}
  </section>
  <div class="btn-row"><a class="btn secondary" href="#/compare">Compare with other builds</a>
  <a class="btn secondary" href="#/beginner">Beginner Path</a></div>`;
 },
 compare(){
  const opts = D.builds.map(b=>`<option value="${esc(b.id)}">${esc(b.name)}</option>`).join("");
  return `<p class="muted">Pick 2–3 builds. Scores are synthesis ratings, not measured DPS.</p>
  <div class="filters">${[0,1,2].map(i=>`<label>Build ${i+1}<select id="cmp-${i}"><option value="">— none —</option>${opts}</select></label>`).join("")}</div>
  <div id="cmp-out"></div>`;
 },
 skills(){
  const extra=(gd("skills").extraEntries||[]).map(e=>`<article class="card">
   <div class="card-head">${medallion(keyArt(e.name)[0],keyArt(e.name)[1],keyArt(e.name)[2])}<div><h3>${esc(e.name)}</h3>
   <div class="sub">From detail research</div></div></div>
   <p>${esc(e.role||"")}</p>
   ${e.scaling?`<p class="small"><b>Scaling:</b> ${esc(e.scaling)}</p>`:""}
   ${(e.synergies||[]).length?`<p class="small"><b>Synergies</b></p>${ulist(e.synergies)}`:""}</article>`).join("");
  return `<p class="muted">Real skill-gem icons where sourced (PoE2 Wiki / ExileData); original SVG medallion where no clean icon exists or offline. Role, scaling and synergies from detail research.</p>
  <div class="filters"><label class="f-search">Search skills<input id="skill-q" type="search" placeholder="Skill, weapon, tag…"></label></div>
  <p id="skill-count" class="result-count"></p><div id="skill-out"></div>
  <h2>Also tracked from detail research</h2><div class="grid">${extra}</div>
  ${gapsBlock(gd("skills").gaps,gd("skills").sources,"Skill detail gaps & sources")}`;
 },
 passive(){
  const p=gd("passiveTree"); const a=D.passiveTreeAtlas||{};
  return `<p class="muted">Directional guide — use a 1.0 planner for node-by-node trees. Do not copy 0.5 trees (crit nodes removed).</p>
  ${treeAtlas()}
  ${ascendancyPanels()}
  <h2>Principles</h2><article class="card">${olist(p.principles)}</article>
  <h2>Priorities by archetype</h2>
  <div class="grid">${(p.byArchetype||[]).map(x=>`<article class="card"><h3>${esc(x.archetype)}</h3>${olist(x.priorities)}</article>`).join("")}</div>
  <h2>Tree facts</h2>${artCards(D.passiveTree)}
  ${gapsBlock([...(p.gaps||[]),...(a.gaps||[])],[...(p.sources||[]),...(a.sources||[])],"Passive-tree detail gaps & sources")}`;
 },
 items(){
  const cards=D.items.map(itemCard).join("");
  const extra=(gd("items").extraEntries||[]).map(itemCard).join("");
  const slots=(gd("items").slotGuide||[]).map(s=>`<article class="card slot-card">
   <div class="card-head">${entryIcon({name:s.slot,iconUrl:s.iconUrl,iconSource:s.iconSource})}<div><h3>${esc(s.slot)}</h3>
   <div class="sub">${esc(s.iconSource)}</div></div></div><p>${esc(s.targetMods)}</p></article>`).join("");
  return `<p class="muted">Real item images at full inventory-icon size (PoE2 Wiki) — tap <b>Item detail</b> on any card for the full mod list, requirements, drop source and who uses it.
  Upgrade order: weapon → life/resists → movement speed → uniques that enable the build. Verify rolls in game before buying; prices are launch-week volatile and not invented here.</p>
  <div class="grid item-grid">${cards}</div>
  ${extra?`<h2>Chase uniques from detail research</h2><div class="grid item-grid">${extra}</div>`:""}
  <h2>Affix priorities by slot</h2><div class="grid">${slots}</div>
  ${gapsBlock(gd("items").gaps,gd("items").sources,"Item detail gaps & sources")}`;
 },
 crafting(){
  const c=gd("crafting");
  const recipes=(c.recipes||[]).map(r=>`<article class="card">
   <h3>${esc(r.title)}</h3>
   <p class="small"><b>When to use:</b> ${esc(r.whenToUse)}</p>
   <h4>Steps</h4>${olist(r.steps)}
   <h4>Common mistakes</h4>${ulist(r.mistakes)}</article>`).join("");
  return `<p class="muted">Start with the beginner workflow, then learn one system at a time. Currency is also your money — spend it on purpose.</p>
  <h2>Currency priority</h2><article class="card">${olist(c.currencyPriority)}</article>
  <h2>Recipes</h2><div class="grid wide">${recipes}</div>
  <h2>Currency &amp; crafting reference</h2>
  <p class="muted">Real orb/currency icons where sourced; benches and workflows keep original SVG art.</p>
  ${artCards(D.crafting,"effect")}
  ${gapsBlock(c.gaps,c.sources,"Crafting detail gaps & sources")}`;
 },
 bosses(){
  const cards=D.bosses.map(b=>{const [g,deep,bright]=keyArt(b.name);
   return `<article class="card">
   <div class="card-head">${medallion(g,deep,bright)}<div><h3>${esc(b.name)}</h3>
   <div class="sub">${esc(b.where||"")}</div></div></div>
   ${b.test?`<p><b>What it tests:</b> ${esc(b.test)}</p>`:""}
   ${b.howToUnlock?`<h4>How to unlock</h4><p>${esc(b.howToUnlock)}</p>`:""}
   ${(b.mechanics||[]).length?`<h4>Mechanics</h4>${ulist(b.mechanics)}`:""}
   ${(b.tips||[]).length?`<h4>Tips</h4>${ulist(b.tips)}`:""}
   ${b.rewards?`<p class="small"><b>Rewards:</b> ${esc(b.rewards)}</p>`:""}
   <p>${kindTag(b)}</p></article>`;}).join("");
  return `<p class="muted">Each boss tests something different. Read the test first, then decide if your build is ready. Boss art stays original SVG (hybrid-art rule: real icons only for gems/items/currency).</p>
  <div class="grid wide">${cards}</div>
  ${gapsBlock(gd("bosses").gaps,gd("bosses").sources,"Boss detail gaps & sources")}`;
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
  ${gapsBlock(f.gaps,f.sources,"Farming detail gaps & sources")}`;
 },
 mechanics(){
  const cards=D.mechanics.map(m=>{const [g,deep,bright]=keyArt(m.name);
   return `<article class="card">
   <div class="card-head">${medallion(g,deep,bright)}<div><h3>${esc(m.name)}</h3></div></div>
   <p>${esc(m.detail||"")}</p>
   ${m.numbers?`<p class="small"><b>Numbers:</b> ${esc(m.numbers)}</p>`:""}
   ${(m.howItWorks||[]).length?`<h4>How it works</h4>${ulist(m.howItWorks)}`:""}
   ${(m.playerTips||[]).length?`<h4>Player tips</h4>${ulist(m.playerTips)}`:""}
   <p>${kindTag(m)}</p></article>`;}).join("");
  return `<p class="muted">The rules under every build. Resistances first — they are the difference between playable and miserable. Conflicting or unpublished numbers are shown as conflicts, not settled fact.</p>
  <div class="grid wide">${cards}</div>
  ${gapsBlock(gd("mechanics").gaps,gd("mechanics").sources,"Mechanics detail gaps & sources")}`;
 },
 patches(){
  return D.patches.map(p=>{const [g,deep,bright]=keyArt("scroll patch");
   return `<article class="card" style="margin-bottom:18px">
   <div class="card-head">${medallion(g,deep,bright)}<div><h3>${esc(p.version)} — ${esc(p.title)}</h3>
   <div class="sub">${esc(p.date)}</div></div></div>
   <p>${esc(p.detail)}</p><p>${kindTag(p)} <a href="${esc(p.source)}" target="_blank" rel="noopener">source</a></p></article>`;}).join("");
 },
 sources(){
  return `<p class="muted">${esc(D.meta.factPolicy)}</p><div class="notice">${esc(D.meta.attribution||"")}<p class="small">${esc(D.meta.iconPolicy||"")}</p><p class="small">${esc(D.meta.detailResearch||"")}</p></div>
  <div class="grid">${D.sources.map(s=>{const [g,deep,bright]=keyArt("book source");
   return `<article class="card"><div class="card-head">${medallion(g,deep,bright)}
   <div><h3><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.name)}</a></h3>
   <div class="sub">${esc(s.type)}</div></div></div>
   <p>${esc(s.use)}</p><p class="source-url muted">${esc(s.url)}</p></article>`;}).join("")}</div>`;
 },
 control(){
  return `<div id="control-status" class="notice">Checking for local research server…</div>
  <h2>Research a topic / URLs</h2>
  <label>Topic <input type="text" id="topic" placeholder="e.g. trap infiltrator 1.0"></label>
  <label>URLs (one per line, optional — blank = seed sources) <textarea id="urls" rows="4" placeholder="https://…"></textarea></label>
  <div class="btn-row"><button class="btn" id="run-research">Start research</button>
  <button class="btn secondary" id="refresh-stats">Refresh stats / logs</button></div>
  <h2>Database statistics</h2><pre id="stats-out">—</pre>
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
  grid.innerHTML=out.map(buildCard).join("")||'<p class="muted">No builds match those filters. Try Reset all.</p>';
  const chips=[];
  if(q) chips.push(["q","Search: "+$("#f-q").value]);
  if($("#f-beginner").checked) chips.push(["beginner","Beginner friendly"]);
  FILTERS.forEach(([k,label])=>{ if(get(k)) chips.push([k,label+": "+get(k)]); });
  if(+get("mapping")) chips.push(["mapping","Mapping ≥ "+get("mapping")]);
  if(+get("bossing")) chips.push(["bossing","Bossing ≥ "+get("bossing")]);
  $("#active-chips").innerHTML = chips.length
    ? `<p class="small muted" style="margin-bottom:4px">Active filters (tap × to remove):</p>` +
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
 const tabs=document.querySelectorAll(".tab"); if(!tabs.length) return;
 tabs.forEach(tab=>tab.addEventListener("click",()=>{
   tabs.forEach(t=>{t.classList.toggle("active",t===tab);t.setAttribute("aria-selected",String(t===tab));});
   document.querySelectorAll(".tab-panel").forEach(p=>p.hidden = p.dataset.panel!==tab.dataset.tab);
 }));
}
function wireCompare(){
 const out=$("#cmp-out"); if(!out) return;
 $("#cmp-0").value=D.builds[0].id; $("#cmp-1").value=D.builds[1].id;
 const apply=()=>{
  const picked=[0,1,2].map(i=>D.builds.find(b=>b.id===$("#cmp-"+i).value)).filter(Boolean);
  if(picked.length<2){out.innerHTML='<p class="muted">Pick at least two builds.</p>';return;}
  const row=(label,f)=>`<tr><th>${label}</th>${picked.map(b=>`<td>${f(b)}</td>`).join("")}</tr>`;
  out.innerHTML=`<div class="table-wrap"><table>${row("",b=>`${buildMedallion(b)} <b>${tierBadge(b.tier)} <a href="#/build/${esc(b.id)}">${esc(b.name)}</a></b>`)}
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
  $("#skill-count").innerHTML=`${list.length} <span class="muted">of ${D.skills.length} skills</span>`;
  out.innerHTML=`<div class="grid">${list.map(s=>`<article class="card">
   <div class="card-head">${entryIcon(s)}<div><h3>${esc(s.name)}</h3>
   <div class="sub">${esc(s.type)} · ${esc(s.weapon)} · ${esc(s.tags)}</div></div></div>
   <p>${esc(s.note||"")}</p>
   ${s.role?`<p class="small"><b>Role:</b> ${esc(s.role)}</p>`:""}
   ${s.scaling?`<p class="small"><b>Scaling:</b> ${esc(s.scaling)}</p>`:""}
   ${(s.synergies||[]).length?`<p class="small"><b>Synergies</b></p>${ulist(s.synergies)}`:""}
   <p>${kindTag(s)}</p>
   ${s.iconSource?`<p class="small faint">Icon: ${esc(s.iconSource)}</p>`:'<p class="small faint">Icon: original SVG (no clean game icon sourced)</p>'}
   </article>`).join("")}</div>`;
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
 wireBuilds(); wireTabs(); wireCompare(); wireSkills(); wireControl(); wireTree();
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
