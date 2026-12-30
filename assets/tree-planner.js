"use strict";
/* Full passive tree planner — original canvas rendering.
   Tree data + node art: GGG official poe2-skilltree-export 1.0.0
   (github.com/grindinggear/poe2-skilltree-export); atlas images hotlinked
   from cdn.jsdelivr.net mirror of that repo, styled-circle fallback offline.
   No Maxroll code/art/data. Unofficial fan site. */
(function () {
  const TYPE = { small:0, notable:1, keystone:2, jewel:3, start:4, ascStart:5, mastery:6, attribute:7, choice:8 };
  const TYPE_NAME = ["Passive","Notable","Keystone","Jewel Socket","Class Start","Ascendancy Start","Mastery","Attribute","Choice"];
  const CLASS_COLORS = { Warrior:"#e0653a", Ranger:"#7fae4c", Huntress:"#c9a13b", Witch:"#9a6fd6",
    Sorceress:"#4f9fd8", Mercenary:"#c25b4e", Monk:"#d8c26a", Druid:"#5da866", Duelist:"#b8b0a0", Shadow:"#6a7f9e" };

  /* ---------- pure logic (unit-tested in node) ---------- */
  function buildGraph(data) {
    const adj = data.nodes.map(() => []);
    for (const [a, b] of data.edges) { adj[a].push(b); adj[b].push(a); }
    const byId = new Map(data.nodes.map((n, i) => [n[0], i]));
    return { adj, byId };
  }
  function shortestPath(adj, fromSet, target, allowed) {
    if (fromSet.has(target)) return [];
    const prev = new Map(), q = [];
    for (const s of fromSet) { prev.set(s, -1); q.push(s); }
    for (let h = 0; h < q.length; h++) {
      const cur = q[h];
      for (const nb of adj[cur]) {
        if (prev.has(nb) || !allowed(nb)) continue;
        prev.set(nb, cur);
        if (nb === target) {
          const path = []; let c = nb;
          while (c !== -1 && !fromSet.has(c)) { path.push(c); c = prev.get(c); }
          return path.reverse();
        }
        q.push(nb);
      }
    }
    return null;
  }
  function reachable(adj, allocated, root) {
    const seen = new Set([root]), q = [root];
    for (let h = 0; h < q.length; h++)
      for (const nb of adj[q[h]])
        if (allocated.has(nb) && !seen.has(nb)) { seen.add(nb); q.push(nb); }
    return seen;
  }
  /* Toggle a node. Returns {allocated:Set, added:[], removed:[]} or null if impossible/over budget. */
  function toggleNode(data, graph, allocated, root, target, budget, allowed) {
    const next = new Set(allocated);
    if (target === root) return null;
    if (next.has(target)) {
      next.delete(target);
      const keep = reachable(graph.adj, next, root);
      const removed = [...next].filter(i => !keep.has(i));
      for (const i of removed) next.delete(i);
      return { allocated: next, added: [], removed: [target, ...removed] };
    }
    const from = new Set([root, ...next]);
    const path = shortestPath(graph.adj, from, target, allowed);
    if (!path) return null;
    const added = path.filter(i => !next.has(i));
    if (next.size + added.length > budget) return null;
    for (const i of added) next.add(i);
    return { allocated: next, added, removed: [] };
  }
  /* Attribute travel nodes (type 7): every one is "+5 to any Attribute"
     in the official tree data (305 nodes, verified 2026-12-24). Player
     picks Strength/Dexterity/Intelligence per allocated node, like in
     game. Choices: {nodeId: "s"|"d"|"i"}; unallocated choices are kept
     but never counted. */
  const ATTR_NAME = { s: "Strength", d: "Dexterity", i: "Intelligence" };
  const ATTR_DEFAULT = { Warrior: "s", Duelist: "s", Ranger: "d", Huntress: "d",
    Mercenary: "d", Shadow: "d", Monk: "d", Witch: "i", Sorceress: "i", Druid: "i" };
  const attrDefault = cls => ATTR_DEFAULT[cls] || "i";
  function attrTotals(nodes, allocatedIdx, choices, cls) {
    const t = { s: 0, d: 0, i: 0 };
    for (const i of allocatedIdx) {
      const n = nodes[i];
      if (!n || n[3] !== TYPE.attribute) continue;
      const c = (choices && choices[n[0]]) || attrDefault(cls);
      t[ATTR_NAME[c] ? c : attrDefault(cls)] += 5;
    }
    return t;
  }
  function encodeState(cls, asc, mainIds, ascIds, attrs) {
    const p = new URLSearchParams();
    p.set("c", cls); if (asc) p.set("a", asc);
    if (mainIds.length) p.set("n", mainIds.join("."));
    if (ascIds.length) p.set("m", ascIds.join("."));
    const at = Object.entries(attrs || {})
      .filter(([id, c]) => ATTR_NAME[c] && Number.isFinite(Number(id)))
      .map(([id, c]) => id + c);
    if (at.length) p.set("at", at.join("."));
    return p.toString();
  }
  function decodeState(str) {
    const p = new URLSearchParams(str || "");
    const ids = k => (p.get(k) || "").split(".").filter(Boolean).map(Number).filter(Number.isFinite);
    const attrs = {};
    for (const part of (p.get("at") || "").split(".").filter(Boolean)) {
      const m = /^(\d+)([sdi])$/.exec(part);
      if (m) attrs[Number(m[1])] = m[2];
    }
    return { cls: p.get("c") || "", asc: p.get("a") || "", main: ids("n"), ascNodes: ids("m"),
             build: p.get("b") || "", stage: p.get("s") || "endgame", attrs };
  }
  /* Grey-out decision: dim only when a recommended tree is loaded and the
     toggle is on; recommended / next-target / user-allocated / root /
     search-hit nodes always stay full colour. */
  function nodeDimmed(o) {
    if (!o.dimEnabled || !o.recActive) return false;
    return !(o.isRecommended || o.isNextTarget || o.isAllocated || o.isRoot || o.isSearchHit ||
             o.isNeighbor);
  }
  /* GGG export "connections" carry an orbit centre (orbitX/orbitY): in game
     those edges are arcs around that centre (the Sisters wheel ring), not
     straight chords. data.arcs = [[aIdx,bIdx,orbitX,orbitY],...] when the
     converter preserved them; absent arcs fall back to straight lines. */
  function edgeArc(a, b, center) {
    if (!center) return null;
    const r = Math.hypot(a[1] - center[0], a[2] - center[1]);
    const r2 = Math.hypot(b[1] - center[0], b[2] - center[1]);
    if (!r || Math.abs(r - r2) > Math.max(2, r * 0.02)) return null;
    const start = Math.atan2(a[2] - center[1], a[1] - center[0]);
    let end = Math.atan2(b[2] - center[1], b[1] - center[0]);
    let sweep = end - start;
    while (sweep > Math.PI) sweep -= 2 * Math.PI;
    while (sweep < -Math.PI) sweep += 2 * Math.PI;
    return { cx: center[0], cy: center[1], r, start, end: start + sweep,
             anticlockwise: sweep < 0 };
  }
  function arcMap(data) {
    if (data._arcMap) return data._arcMap;
    const m = new Map();
    for (const [a, b, ox, oy] of data.arcs || []) m.set(a < b ? a + ":" + b : b + ":" + a, [ox, oy]);
    data._arcMap = m;
    return m;
  }
  /* Shared class starts (Duelist/Mercenary, Witch/Sorceress, Ranger/Huntress,
     Shadow/Monk, Warrior/Marauder, Druid/Templar): presentation follows the
     SELECTED class, never the shared start node. */
  const UNRELEASED = ["Marauder", "Templar"];
  function startLabel(selectedCls, nodeClassNames) {
    const names = (nodeClassNames || []).filter(x => x && !UNRELEASED.includes(x));
    if (selectedCls && names.includes(selectedCls)) return selectedCls;
    return names.join(" / ");
  }
  /* Ascendancy art lives in the class background atlas: rect 0 = base class,
     rect N = ascendancy N (Duelist1 Master at Arms = rect 1, verified against
     in-game screenshot; Witch3b Abyssal Lich = rect 4). Falls back to the
     base-class rect, labelled, when an ascendancy rect is missing. */
  function ascendancyArt(art, cls, ascId) {
    const bg = classBackground(art, cls);
    if (!bg || !bg.rects || !bg.rects.length) return null;
    const m = /^([A-Za-z]+)(\d+)(b?)$/.exec(ascId || "");
    let idx = m ? parseInt(m[2], 10) + (m[3] ? 1 : 0) : 0;
    const isAscArt = idx > 0 && idx < bg.rects.length;
    if (!isAscArt) idx = 0;
    return { file: bg.file, rect: bg.rects[idx], index: idx, isAscArt };
  }
  function classBackground(art, cls) {
    if (!art || !cls || !art.backgrounds) return null;
    const bg = art.backgrounds[cls.toLowerCase()];
    // Guard: never show another class's art for a shared start.
    return bg && bg.file === `background-${cls.toLowerCase()}.webp` ? bg : null;
  }
  /* Class-variant passives: same graph node, different in-game name/effects
     per class (Witch 64046 = Entropy, Sorceress = Principal Infusion).
     data.variants[class][nodeId] = [name, stats, typeCode] from GGG export
     overridePairs; data.ascVariants[ascId] likewise (Abyssal Lich). */
  function displayNode(data, node, cls, ascId) {
    if (!node) return null;
    const byClass = data && data.variants && cls && data.variants[cls];
    const byAsc = data && data.ascVariants && ascId && data.ascVariants[ascId];
    const v = (byAsc && byAsc[node[0]]) || (byClass && byClass[node[0]]);
    if (!v) return { id: node[0], name: node[4], stats: node[5], type: node[3], variant: false };
    return { id: node[0], name: v[0], stats: v[1], type: v[2], variant: true };
  }
  function searchNodes(data, cls, q) {
    q = String(q || "").trim().toLowerCase();
    if (q.length < 2) return [];
    const hits = [];
    for (let i = 0; i < data.nodes.length; i++) {
      const n = data.nodes[i];
      if (n[6] >= 0) continue;
      const d = displayNode(data, n, cls, "");
      if (d.name.toLowerCase().includes(q) || d.stats.toLowerCase().includes(q)) hits.push(i);
    }
    return hits;
  }
  const logic = { TYPE, displayNode, searchNodes, buildGraph, shortestPath, reachable, toggleNode, encodeState, decodeState, nodeDimmed, edgeArc, arcMap, startLabel, classBackground, ascendancyArt, ATTR_NAME, attrDefault, attrTotals };
  if (typeof module !== "undefined" && module.exports) { module.exports = logic; return; }

  /* ---------- browser UI ---------- */
  const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;" }[c]));
  const cleanStats = s => s.replace(/\[([^|\]]+)\|([^\]]+)\]/g, "$2").replace(/\[([^\]]+)\]/g, "$1");
  /* Trace one edge as the in-game arc when GGG orbit-centre data exists. */
  function traceEdge(c2, data, a, b, k, vx, vy) {
    const N = data.nodes;
    const center = arcMap(data).get(a < b ? a + ":" + b : b + ":" + a);
    const arc = center && edgeArc(N[a], N[b], center);
    if (arc) {
      c2.moveTo(N[a][1] * k + vx, N[a][2] * k + vy);
      c2.arc(arc.cx * k + vx, arc.cy * k + vy, arc.r * k, arc.start, arc.end, arc.anticlockwise);
    } else {
      c2.moveTo(N[a][1] * k + vx, N[a][2] * k + vy);
      c2.lineTo(N[b][1] * k + vx, N[b][2] * k + vy);
    }
  }

  function mount(el, data, initialHash, art, recommended) {
    const graph = buildGraph(data);
    const N = data.nodes;
    const released = data.classes.filter(c => c.ascendancies.length);
    const startFor = cls => {
      const c = data.classes.find(x => x.name === cls);
      return N.findIndex(n => n[3] === TYPE.start && n[7].includes(c.index));
    };
    const state = { cls: "Witch", asc: "", main: new Set(), ascAlloc: new Set(), attrs: {},
                    view: { x: 0, y: 0, k: 0.02 }, hover: -1, searchHits: new Set(),
                    recBuild: "", recStage: "endgame",
                    dimOthers: (() => { try { return localStorage.getItem("tp-dim-others") !== "0"; }
                                         catch (e) { return true; } })() };
    const init = decodeState(initialHash);
    if (released.some(c => c.name === init.cls)) state.cls = init.cls;
    const clsObj = () => released.find(c => c.name === state.cls);
    state.asc = (clsObj().ascendancies.find(a => a.id === init.asc) || clsObj().ascendancies[0]).id;
    for (const id of init.main) { const i = graph.byId.get(id); if (i !== undefined && N[i][6] < 0) state.main.add(i); }
    for (const id of init.ascNodes) { const i = graph.byId.get(id); if (i !== undefined && data.ascIds[N[i][6]] === state.asc) state.ascAlloc.add(i); }
    state.attrs = { ...(init.attrs || {}) };
    pruneMain(); pruneAsc();
    /* real GGG atlas art (hotlinked, optional — circles are the fallback) */
    const artImgs = {};
    function loadArtImg(key, file) {
      if (!art || artImgs[key]) return;
      const img = new Image();
      img.referrerPolicy = "no-referrer";
      img.onload = () => { artImgs[key] = img; draw(); };
      img.onerror = () => { artImgs[key] = null; };
      artImgs[key] = "loading";
      img.src = art.meta.cdn + file;
    }
    function ensureArt() {
      if (!art) return;
      loadArtImg("skills", "skills.webp");
      loadArtImg("disabled", "skills-disabled.webp");
      loadArtImg("frame", "frame.webp");
      const bg = classBackground(art, state.cls);
      if (bg) loadArtImg("bg:" + state.cls, bg.file);
    }

    el.innerHTML = `
    <div class="tp-controls">
      <div class="tp-group" role="group" aria-label="Character">
        <span class="tp-group-label" aria-hidden="true">Character</span>
        <label>Class <select id="tp-class">${released.map(c => `<option ${c.name===state.cls?"selected":""}>${c.name}</option>`).join("")}</select></label>
        <label>Ascendancy <select id="tp-asc"></select></label>
        <span class="tp-points" id="tp-points" aria-live="polite"></span>
        <span class="tp-attrs" id="tp-attrs" aria-live="polite" title="Totals from allocated attribute nodes (+5 each). Click an allocated attribute node to change it."></span>
      </div>
      ${recommended ? `<div class="tp-group" role="group" aria-label="Recommended build">
        <span class="tp-group-label" aria-hidden="true">Recommended build</span>
        <label>Build <select id="tp-rec">
          <option value="">Pick a build</option>
          ${Object.entries(recommended).map(([id, r]) =>
            `<option value="${id}">${esc(r.name)} (${r.points} pts)</option>`).join("")}
        </select></label>
        <button type="button" id="tp-core-toggle" hidden>Hide extra — Core only</button>
        <label id="tp-stage-wrap" hidden>Stage <select id="tp-stage">
          <option value="core" id="tp-stage-core" hidden>Core (hide extra)</option>
          <option value="leveling">Leveling (~40 pts)</option>
          <option value="earlyMaps">Early maps (~80 pts)</option>
          <option value="level86">Level 86 (109 pts)</option>
          <option value="level90">Level 90 (113 pts)</option>
          <option value="endgame">Endgame (full)</option>
        </select></label>
        <button type="button" id="tp-reload-rec" hidden>Reload tree</button>
        <label class="tp-check" id="tp-dim-wrap" hidden><input type="checkbox" id="tp-dim" ${state.dimOthers ? "checked" : ""}> Dim other nodes</label>
      </div>` : ""}
      <div class="tp-group" role="group" aria-label="View">
        <span class="tp-group-label" aria-hidden="true">View</span>
        <label class="tp-search">Find node <input id="tp-q" type="search" placeholder="Name or stat"></label>
        <span id="tp-hits" class="small muted" aria-live="polite"></span>
        <button type="button" id="tp-zoomout" aria-label="Zoom out">−</button>
        <button type="button" id="tp-zoomin" aria-label="Zoom in">+</button>
        <button type="button" id="tp-fit">Fit tree</button>
      </div>
      <div class="tp-group" role="group" aria-label="Allocation">
        <span class="tp-group-label" aria-hidden="true">Allocation</span>
        <button type="button" id="tp-reset">Reset</button>
        <button type="button" id="tp-export">Export</button>
        <button type="button" id="tp-import">Import</button>
      </div>
    </div>
    <div class="tp-banner" id="tp-banner" hidden></div>
    <div class="tp-stage">
      <div class="tp-mainwrap"><canvas id="tp-canvas" aria-label="Passive skill tree planner canvas"></canvas></div>
      <aside class="tp-ascbox" aria-label="Ascendancy tree panel">
        <div class="tp-asc-title" id="tp-asc-title"></div>
        <div class="tp-asc-sub" id="tp-asc-sub"></div>
        <canvas id="tp-asc-canvas" aria-label="Ascendancy tree — click a node to allocate"></canvas>
        <p class="tp-asc-hint">Ascendancy tree — click nodes to allocate (8 points). Gold = allocated.</p>
      </aside>
      <div class="tp-tip" id="tp-tip" hidden></div>
      <div class="tp-attr-menu" id="tp-attr-menu" hidden role="menu" aria-label="Choose attribute"></div>
    </div>
    <p class="small muted" id="tp-status">Drag to pan · scroll or pinch to zoom · click a node to allocate or remove it. Paths fill in automatically. Click an allocated attribute node to choose Strength / Dexterity / Intelligence (+5).</p>
    <textarea id="tp-io" rows="3" hidden aria-label="Import/export allocation JSON" placeholder='{"class":"Witch","ascendancy":"Witch1","nodes":[],"ascendancyNodes":[]}'></textarea>`;
    const canvas = el.querySelector("#tp-canvas"), ctx = canvas.getContext("2d");
    const ascCanvas = el.querySelector("#tp-asc-canvas"), actx = ascCanvas.getContext("2d");
    const tip = el.querySelector("#tp-tip"), status = el.querySelector("#tp-status");

    function pruneMain() {
      const keep = reachable(graph.adj, state.main, startFor(state.cls));
      state.main = new Set([...state.main].filter(i => keep.has(i)));
    }
    function ascRoot() {
      const ai = data.ascIds.indexOf(state.asc);
      return N.findIndex(n => n[3] === TYPE.ascStart && n[6] === ai);
    }
    function pruneAsc() {
      const r = ascRoot(); if (r < 0) { state.ascAlloc.clear(); return; }
      const keep = reachable(graph.adj, state.ascAlloc, r);
      state.ascAlloc = new Set([...state.ascAlloc].filter(i => keep.has(i) && i !== r));
    }
    function syncAscOptions() {
      el.querySelector("#tp-asc").innerHTML = clsObj().ascendancies
        .map(a => `<option value="${a.id}" ${a.id===state.asc?"selected":""}>${esc(a.name)}</option>`).join("");
      const ascName = (clsObj().ascendancies.find(a => a.id === state.asc) || {}).name || "";
      el.querySelector("#tp-asc-title").textContent = ascName + " — Ascendancy Tree";
      el.querySelector("#tp-asc-sub").textContent =
        state.cls + " · " + state.ascAlloc.size + "/8 points" +
        (art && ascendancyArt(art, state.cls, state.asc) && !ascendancyArt(art, state.cls, state.asc).isAscArt
          ? " · class art (no ascendancy art in export)" : "");
    }
    function syncHash() {
      const q = encodeState(state.cls, state.asc,
        [...state.main].map(i => N[i][0]), [...state.ascAlloc].map(i => N[i][0]), state.attrs);
      history.replaceState(null, "", "#/passive?" + q +
        (state.recBuild ? `&b=${state.recBuild}&s=${state.recStage}` : ""));
      el.querySelector("#tp-points").textContent =
        `Passive ${state.main.size}/123 · Ascendancy ${state.ascAlloc.size}/8`;
      const t = attrTotals(N, state.main, state.attrs, state.cls);
      el.querySelector("#tp-attrs").textContent =
        `Attribute nodes: Str +${t.s} · Dex +${t.d} · Int +${t.i}`;
      syncAscOptions();
    }
    /* Attribute choice menu: click/tap an allocated attribute node. */
    const attrMenu = el.querySelector("#tp-attr-menu");
    let attrMenuNode = -1;
    function closeAttrMenu() { attrMenu.hidden = true; attrMenuNode = -1; }
    function openAttrMenu(i, px, py) {
      const n = N[i], cur = state.attrs[n[0]] || attrDefault(state.cls);
      attrMenuNode = i;
      attrMenu.innerHTML = `<div class="tp-attr-title">Attribute node · +5</div>` +
        ["s", "d", "i"].map(c =>
          `<button type="button" role="menuitemradio" aria-checked="${c === cur}" data-attr="${c}" class="tp-attr-opt attr-${c}${c === cur ? " current" : ""}">${c === cur ? "✓ " : ""}${ATTR_NAME[c]} <span>+5</span></button>`).join("") +
        `<button type="button" data-attr="remove" class="tp-attr-opt tp-attr-remove">Remove node</button>`;
      attrMenu.hidden = false;
      const stage = el.querySelector(".tp-stage").getBoundingClientRect();
      const mw = attrMenu.offsetWidth || 190, mh = attrMenu.offsetHeight || 190;
      attrMenu.style.left = Math.max(4, Math.min(px + 14, stage.width - mw - 4)) + "px";
      attrMenu.style.top = Math.max(4, Math.min(py + 14, stage.height - mh - 4)) + "px";
      tip.hidden = true;
    }
    attrMenu.addEventListener("click", e => {
      const btn = e.target.closest("[data-attr]"); if (!btn || attrMenuNode < 0) return;
      const i = attrMenuNode, choice = btn.dataset.attr;
      closeAttrMenu();
      if (choice === "remove") { toggleMain(i); return; }
      state.attrs[N[i][0]] = choice;
      status.textContent = `Attribute node set to +5 ${ATTR_NAME[choice]}.`;
      syncHash(); draw();
    });
    document.addEventListener("pointerdown", e => {
      if (!attrMenu.hidden && !attrMenu.contains(e.target) && e.target !== canvas) closeAttrMenu();
    });
    document.addEventListener("keydown", e => { if (e.key === "Escape") closeAttrMenu(); });
    function fit() {
      const r = canvas.getBoundingClientRect();
      const main = N.filter(n => n[6] < 0);
      const xs = main.map(n => n[1]), ys = main.map(n => n[2]);
      const w = Math.max(...xs) - Math.min(...xs), h = Math.max(...ys) - Math.min(...ys);
      state.view.k = Math.min(r.width / w, r.height / h) * 0.96;
      state.view.x = r.width / 2 - ((Math.max(...xs) + Math.min(...xs)) / 2) * state.view.k;
      state.view.y = r.height / 2 - ((Math.max(...ys) + Math.min(...ys)) / 2) * state.view.k;
    }
    /* Recommended builds open zoomed to their allocated path (like the
       in-game view Jack compares against), not fit-to-whole-tree where
       clusters such as the Sisters wheel shrink to an unreadable blob.
       "Fit tree" still shows everything. */
    function fitAllocated() {
      const r = canvas.getBoundingClientRect();
      if (r.width < 10 || !state.main.size) { fit(); return; }
      const pts = [...state.main].map(i => N[i]);
      const root = startFor(state.cls); if (root >= 0) pts.push(N[root]);
      const xs = pts.map(n => n[1]), ys = pts.map(n => n[2]);
      const pad = 900;
      const w = Math.max(...xs) - Math.min(...xs) + pad * 2;
      const h = Math.max(...ys) - Math.min(...ys) + pad * 2;
      state.view.k = Math.min(0.09, Math.min(r.width / w, r.height / h));
      state.view.x = r.width / 2 - ((Math.max(...xs) + Math.min(...xs)) / 2) * state.view.k;
      state.view.y = r.height / 2 - ((Math.max(...ys) + Math.min(...ys)) / 2) * state.view.k;
    }
    function sizeCanvas(c) {
      const r = c.getBoundingClientRect(), dpr = window.devicePixelRatio || 1;
      c.width = Math.round(r.width * dpr); c.height = Math.round(r.height * dpr);
      return { w: r.width, h: r.height, dpr };
    }
    const RADIUS = { 0:26, 1:52, 2:88, 3:58, 4:120, 5:80, 6:30, 7:30, 8:64 };
    const FRAME_FOR = { // [unallocated, canAllocate, allocated] frame-atlas names
      0:["PSSkillFrame","PSSkillFrameHighlighted","PSSkillFrameActive"],
      1:["NotableFrameUnallocated","NotableFrameCanAllocate","NotableFrameAllocated"],
      2:["KeystoneFrameUnallocated","KeystoneFrameCanAllocate","KeystoneFrameAllocated"],
      3:["JewelFrameUnallocated","JewelFrameCanAllocate","JewelFrameAllocated"],
      7:["PSSkillFrame","PSSkillFrameHighlighted","PSSkillFrameActive"],
      8:["AscendancyFrameMultichoiceUnallocated","AscendancyFrameMultichoiceCanAllocate","AscendancyFrameMultichoiceAllocated"] };
    const ASC_FRAME_FOR = {
      0:["AscendancyFrameNormalUnallocated","AscendancyFrameNormalCanAllocate","AscendancyFrameNormalAllocated"],
      1:["AscendancyFrameNotableUnallocated","AscendancyFrameNotableCanAllocate","AscendancyFrameNotableAllocated"],
      7:["AscendancyFrameNormalUnallocated","AscendancyFrameNormalCanAllocate","AscendancyFrameNormalAllocated"] };
    /* Draw real atlas icon+frame if loaded and big enough on screen; else circle. */
    function drawArtNode(c2, i, n, sx, sy, k, allocated, canAlloc, inAsc, dimmed) {
      if (!art || !artImgs.frame || artImgs.frame === "loading") return false;
      const vIcons = inAsc ? (art.ascVariantIcons || {})[state.asc] : (art.variantIcons || {})[state.cls];
      const idx = (vIcons && vIcons[n[0]] !== undefined) ? vIcons[n[0]] : art.nodeIcon[i];
      const img = allocated && !dimmed ? artImgs.skills : artImgs.disabled;
      if (idx < 0 || !img || img === "loading") return false;
      const rect = art.icons[idx];
      const dia = rect[2] * 2 * k * (allocated && !dimmed ? 1.14 : 1); // atlas scale 0.5; allocated pops larger
      if (dia < (inAsc ? 7 : 9)) return false;
      if (dimmed) c2.save(), c2.globalAlpha = 0.32;
      c2.drawImage(img, rect[0], rect[1], rect[2], rect[3],
                   sx - dia / 2, sy - dia / 2, dia, dia * rect[3] / rect[2]);
      const table = (inAsc && ASC_FRAME_FOR[n[3]]) || FRAME_FOR[n[3]];
      const fname = table && table[allocated && !dimmed ? 2 : canAlloc && !dimmed ? 1 : 0];
      const fr = fname && art.frames[fname];
      if (fr) {
        const fd = fr[2] * 2 * k * (allocated && !dimmed ? 1.14 : 1);
        c2.drawImage(artImgs.frame, fr[0], fr[1], fr[2], fr[3],
                     sx - fd / 2, sy - fd * fr[3] / fr[2] / 2, fd, fd * fr[3] / fr[2]);
      }
      if (dimmed) { // cheap grey wash clipped to the node disc (no filters)
        c2.globalAlpha = 1;
        c2.beginPath(); c2.arc(sx, sy, dia * 0.52, 0, 7);
        c2.fillStyle = "rgba(64,64,64,.55)"; c2.fill();
        c2.restore();
      }
      return true;
    }
    function canAllocSet(allocated, root) {
      const s = new Set();
      for (const i of [root, ...allocated])
        for (const nb of graph.adj[i]) if (!allocated.has(nb) && nb !== root) s.add(nb);
      return s;
    }
    function drawNode(c2, n, sx, sy, k, allocated, isRoot, i, canAlloc, inAsc, dimmed) {
      const t = n[3], r = Math.max(1.6, RADIUS[t] * k) * (allocated && !dimmed ? 1.18 : 1);
      const drewArt = i !== undefined && !isRoot && t !== TYPE.mastery && t !== TYPE.start &&
        drawArtNode(c2, i, n, sx, sy, k, allocated, canAlloc, inAsc, dimmed);
      if (!drewArt) {
        c2.beginPath(); c2.arc(sx, sy, r, 0, 7);
        if (t === TYPE.mastery) { c2.fillStyle = dimmed ? "rgba(90,90,90,.10)" : "rgba(160,140,90,.18)"; c2.fill(); return; }
        c2.fillStyle = dimmed ? "#333333" : allocated || isRoot ? "#e8c15a" :
          t === TYPE.keystone ? "#7a4a8c" : t === TYPE.notable ? "#8c6a2f" :
          t === TYPE.jewel ? "#3f7a6a" : t === TYPE.start ? (CLASS_COLORS[state.cls] || "#c9a13b") : "#4a4234";
        if (dimmed) c2.globalAlpha = 0.45;
        c2.fill();
        c2.lineWidth = Math.max(1, (t === TYPE.keystone || t === TYPE.start ? 3.4 : 1.6) * Math.min(1, k * 6));
        c2.strokeStyle = dimmed ? "#5a5a5a" : allocated || isRoot ? "#ffe9a8" : "#c9a13b";
        c2.stroke();
        if (dimmed) c2.globalAlpha = 1;
      }
      if (allocated && !dimmed && t !== TYPE.mastery) { // gold halo so allocated pops
        c2.beginPath(); c2.arc(sx, sy, r + Math.max(2.5, 26 * k), 0, 7);
        c2.strokeStyle = "rgba(255,214,106,.95)";
        c2.lineWidth = Math.max(1.6, 20 * k); c2.stroke();
        c2.beginPath(); c2.arc(sx, sy, r + Math.max(5, 44 * k), 0, 7);
        c2.strokeStyle = "rgba(232,193,90,.35)";
        c2.lineWidth = Math.max(2.5, 34 * k); c2.stroke();
      }
      if (allocated && !dimmed && t === TYPE.attribute && i !== undefined) {
        const c = state.attrs[n[0]] || attrDefault(state.cls);
        const col = c === "s" ? "#e0653a" : c === "d" ? "#7fae4c" : "#6ab0e8";
        c2.beginPath(); c2.arc(sx, sy, Math.max(7, r + 9 * k + 3), 0, 7);
        c2.strokeStyle = col; c2.lineWidth = 2.2; c2.stroke();
        if (k > 0.012) {
          c2.fillStyle = col; c2.font = `bold ${Math.max(10, 170 * k)}px Georgia,serif`;
          c2.textAlign = "center"; c2.textBaseline = "middle";
          c2.fillText(c.toUpperCase(), sx, sy);
          c2.textBaseline = "alphabetic";
        }
      }
      if ((t === TYPE.start && k > 0.008) || (t === TYPE.keystone && k > 0.03)) {
        c2.fillStyle = dimmed ? "rgba(150,150,150,.55)" : "#e8dcc0"; c2.font = `${Math.max(10, 150 * k)}px Georgia,serif`;
        c2.textAlign = "center";
        const label = t === TYPE.start
          ? startLabel(state.cls, n[7].map(ci => (data.classes[ci] || {}).name))
          : displayNode(data, n, state.cls, "").name;
        if (label) c2.fillText(label, sx, sy - r - 6);
      }
    }
    function draw() {
      const { w, h, dpr } = sizeCanvas(canvas);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.fillStyle = "#100d0a"; ctx.fillRect(0, 0, w, h);
      const { x: vx, y: vy, k } = state.view;
      const root = startFor(state.cls);
      const bgImg = art && artImgs["bg:" + state.cls];
      const bg = classBackground(art, state.cls);
      if (bg && bgImg && bgImg !== "loading" && root >= 0) {
        const rect = bg.rects[0], size = rect[2] * 2 * k; // 1500px @0.5 = 3000 units
        ctx.save(); ctx.globalAlpha = 0.55;
        ctx.drawImage(bgImg, rect[0], rect[1], rect[2], rect[3],
          N[root][1] * k + vx - size / 2, N[root][2] * k + vy - size / 2, size, size);
        ctx.restore();
        ctx.fillStyle = (recData() && state.dimOthers) ? "rgba(10,10,10,.58)" : "rgba(16,13,10,.38)";
        ctx.fillRect(0, 0, w, h);
      }
      const canAlloc = canAllocSet(state.main, root);
      const rec = recData();
      const dimOn = !!(rec && state.dimOthers);
      const recIds = rec ? (rec._idSet || (rec._idSet = new Set(rec.nodeIds))) : null;
      const nextIds = rec ? new Set(rec.targets.filter(tg =>
        ![...state.main].some(i => N[i][0] === tg.id)).map(tg => tg.id)) : null;
      /* Neighbours of allocated/recommended nodes stay full colour so
         cluster wheels (e.g. Sisters) keep their in-game ring shape
         instead of vanishing into the dimmed background. */
      const neighbor = new Set();
      if (dimOn) for (let i = 0; i < N.length; i++) {
        if (N[i][6] >= 0) continue;
        if (state.main.has(i) || (recIds && recIds.has(N[i][0])))
          for (const nb of graph.adj[i]) if (N[nb][6] < 0) neighbor.add(nb);
      }
      const kept = i => i === root || state.main.has(i) || state.searchHits.has(i) ||
        neighbor.has(i) ||
        (recIds && recIds.has(N[i][0])) || (nextIds && nextIds.has(N[i][0]));
      // edges: 0 = dimmed grey, 1 = normal, 2 = allocated gold (double-stroke glow)
      for (const pass of [0, 1, 2, 3]) {
        ctx.lineWidth = pass === 3 ? Math.max(1.4, 26 * k)
                      : pass === 2 ? Math.max(3, 52 * k)
                      : Math.max(0.6, 14 * k);
        ctx.strokeStyle = pass === 3 ? "#ffd76a"
                        : pass === 2 ? "rgba(232,193,90,.38)"
                        : pass === 1 ? "rgba(140,115,70,.45)" : "rgba(95,95,95,.20)";
        ctx.beginPath();
        for (const [a, b] of data.edges) {
          if (N[a][6] >= 0 || N[b][6] >= 0) continue;
          const hot = (state.main.has(a) || a === root) && (state.main.has(b) || b === root);
          const cls = hot ? 2 : (dimOn && !(kept(a) && kept(b))) ? 0 : 1;
          if (pass < 2 ? cls !== pass : cls !== 2) continue;
          traceEdge(ctx, data, a, b, k, vx, vy);
        }
        ctx.stroke();
      }
      for (let i = 0; i < N.length; i++) {
        const n = N[i]; if (n[6] >= 0) continue;
        const sx = n[1] * k + vx, sy = n[2] * k + vy;
        if (sx < -30 || sy < -30 || sx > w + 30 || sy > h + 30) continue;
        const dimmed = nodeDimmed({ dimEnabled: state.dimOthers, recActive: !!rec,
          isRecommended: !!(recIds && recIds.has(n[0])),
          isNextTarget: !!(nextIds && nextIds.has(n[0])),
          isAllocated: state.main.has(i), isRoot: i === root,
          isNeighbor: neighbor.has(i),
          isSearchHit: state.searchHits.has(i) });
        drawNode(ctx, n, sx, sy, k, state.main.has(i), i === root, i, canAlloc.has(i), false, dimmed);
        if (rec) {
          if (state.main.has(i) && !recIds.has(n[0])) {
            ctx.beginPath(); ctx.arc(sx, sy, Math.max(6, RADIUS[n[3]] * k * 1.18 + 6), 0, 7);
            ctx.strokeStyle = "#7fd4ff"; ctx.lineWidth = 1.8; ctx.stroke();
          }
          if (nextIds.has(n[0]) && !state.main.has(i)) {
            ctx.beginPath(); ctx.arc(sx, sy, Math.max(7, RADIUS[n[3]] * k + 8), 0, 7);
            ctx.strokeStyle = "#ffd76a"; ctx.lineWidth = 2; ctx.stroke();
          }
        }
        if (state.searchHits.has(i)) {
          ctx.beginPath(); ctx.arc(sx, sy, Math.max(6, RADIUS[n[3]] * k + 7), 0, 7);
          ctx.strokeStyle = "#7fd4ff"; ctx.lineWidth = 2; ctx.stroke();
        }
      }
      drawAsc();
    }
    function ascTransform() {
      const ai = data.ascIds.indexOf(state.asc);
      const pts = N.filter(n => n[6] === ai);
      const r = ascCanvas.getBoundingClientRect();
      return { ...ascLayout(pts, r.width, r.height), ai };
    }
    function drawAsc() {
      const { w, h, dpr } = sizeCanvas(ascCanvas);
      actx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const t = ascTransform(), root = ascRoot();
      const rec = recData();
      const recAscIds = rec ? (rec._ascIdSet || (rec._ascIdSet = new Set(rec.ascendancyNodeIds))) : null;
      drawAscPanel(actx, w, h, { data, graph, art, artImgs, cls: state.cls, ascId: state.asc,
        alloc: state.ascAlloc, root, recIds: recAscIds,
        dimOn: !!(rec && state.dimOthers), layout: t });
    }
    function pickMain(px, py) {
      const { x: vx, y: vy, k } = state.view;
      let best = -1, bd = 1e18;
      for (let i = 0; i < N.length; i++) {
        if (N[i][6] >= 0 || N[i][3] === TYPE.mastery) continue;
        const dx = N[i][1] * k + vx - px, dy = N[i][2] * k + vy - py, d = dx * dx + dy * dy;
        if (d < bd) { bd = d; best = i; }
      }
      const tol = Math.max(12, RADIUS[N[best][3]] * k + 6);
      return bd <= tol * tol ? best : -1;
    }
    function pickAsc(px, py) {
      const t = ascTransform(); let best = -1, bd = 1e18;
      for (let i = 0; i < N.length; i++) {
        if (N[i][6] !== t.ai || N[i][3] === TYPE.mastery) continue;
        const dx = N[i][1] * t.k + t.x - px, dy = N[i][2] * t.k + t.y - py, d = dx * dx + dy * dy;
        if (d < bd) { bd = d; best = i; }
      }
      const tol = Math.max(22, ascCanvas.getBoundingClientRect().width * 0.055);
      return bd <= tol * tol ? best : -1;
    }
    function showTip(i, px, py, inAsc) {
      if (i < 0) { tip.hidden = true; return; }
      const n = N[i], alloc = inAsc ? state.ascAlloc.has(i) : state.main.has(i);
      const dn = displayNode(data, n, state.cls, inAsc ? state.asc : "");
      const tipName = n[3] === TYPE.start
        ? startLabel(state.cls, n[7].map(ci => (data.classes[ci] || {}).name))
        : dn.name;
      const rec = recData();
      const tg = rec && rec.targets.find(x => x.id === n[0]);
      tip.innerHTML = `<b>${esc(tipName || TYPE_NAME[dn.type])}</b> <span class="tp-type">${TYPE_NAME[dn.type]}${alloc ? " · allocated" : ""}${tg && tg.role && tg.role !== "core" ? " · " + esc(tg.role) : ""}</span>` +
        (n[3] === TYPE.attribute
          ? `<div>+5 ${ATTR_NAME[state.attrs[n[0]] || attrDefault(state.cls)]}${alloc ? " — click node to change" : ""}</div>` : "") +
        (dn.stats ? `<div>${esc(cleanStats(dn.stats)).replace(/\n/g, "<br>")}</div>` : "") +
        (tg && tg.note ? `<div class="tp-note">${esc(tg.note)}</div>` : "");
      tip.hidden = false;
      const stage = el.querySelector(".tp-stage").getBoundingClientRect();
      tip.style.left = Math.min(px + 14, stage.width - 270) + "px";
      tip.style.top = Math.max(4, py + 14) + "px";
    }
    function toggleMain(i) {
      const res = toggleNode(data, graph, state.main, startFor(state.cls), i, 123,
        j => N[j][6] < 0 && N[j][3] !== TYPE.mastery);
      if (!res) { status.textContent = "Cannot allocate — no path or over the 123-point budget."; return; }
      state.main = res.allocated;
      for (const j of res.added)
        if (N[j][3] === TYPE.attribute && !state.attrs[N[j][0]])
          state.attrs[N[j][0]] = attrDefault(state.cls);
      status.textContent = res.added.length ? `Allocated ${res.added.length} node(s).` :
        `Deallocated ${res.removed.length} node(s).`;
      syncHash(); updateBanner(); draw();
    }
    function toggleAsc(i) {
      const res = toggleNode(data, graph, state.ascAlloc, ascRoot(), i, 8,
        j => data.ascIds[N[j][6]] === state.asc && N[j][3] !== TYPE.mastery);
      if (!res) { status.textContent = "Cannot allocate — no path or over the 8-point ascendancy budget."; return; }
      state.ascAlloc = res.allocated;
      status.textContent = res.added.length ? `Allocated ${res.added.length} ascendancy node(s).` :
        `Deallocated ${res.removed.length} ascendancy node(s).`;
      syncHash(); draw();
    }
    function recData() { return recommended && recommended[state.recBuild]; }
    function applyRecommended(stage, resetAttrs) {
      const r = recData(); if (!r) return;
      state.recStage = stage || state.recStage || "endgame";
      state.cls = r.class; state.asc = r.ascendancy;
      if (resetAttrs) state.attrs = {};
      const stageIds = r.stages[state.recStage] || r.nodeIds;
      state.main = new Set(stageIds.map(id => graph.byId.get(id)).filter(i => i !== undefined));
      const ascCount = state.recStage === "leveling" ? 4 : state.recStage === "earlyMaps" ? 6 : 8;
      state.ascAlloc = new Set(r.ascendancyNodeIds.slice(0, ascCount)
        .map(id => graph.byId.get(id)).filter(i => i !== undefined));
      pruneMain(); pruneAsc(); ensureArt();
      for (const j of state.main)
        if (N[j][3] === TYPE.attribute && !state.attrs[N[j][0]])
          state.attrs[N[j][0]] = attrDefault(state.cls);
      el.querySelector("#tp-class").value = state.cls;
      const recSel = el.querySelector("#tp-rec"); if (recSel) recSel.value = state.recBuild;
      const stSel = el.querySelector("#tp-stage"); if (stSel) stSel.value = state.recStage;
      el.querySelector("#tp-stage-wrap").hidden = false;
      el.querySelector("#tp-reload-rec").hidden = false;
      const coreOpt = el.querySelector("#tp-stage-core");
      if (coreOpt) { coreOpt.hidden = !r.coreNodeIds;
        coreOpt.textContent = r.coreNodeIds ? `Core (${r.corePoints} pts, hide extra)` : "Core (hide extra)"; }
      const ct = el.querySelector("#tp-core-toggle");
      if (ct) { ct.hidden = !r.coreNodeIds;
        ct.textContent = state.recStage === "core"
          ? `Show full (${r.points} pts)` : `Hide extra — Core only (${r.corePoints} pts)`; }
      const dimWrap = el.querySelector("#tp-dim-wrap"); if (dimWrap) dimWrap.hidden = false;
      syncAscOptions(); syncHash(); updateBanner(); fitAllocated(); draw();
    }
    function nextTargets() {
      const r = recData(); if (!r) return [];
      const have = new Set([...state.main].map(i => N[i][0]));
      return r.targets.filter(tg => !have.has(tg.id));
    }
    function updateBanner() {
      const r = recData(), banner = el.querySelector("#tp-banner");
      if (!r) { banner.hidden = true; return; }
      const next = nextTargets();
      r._nextSet = new Set(next.map(tg => tg.id));
      banner.hidden = false;
      const ATTR = { Warrior: "Strength", Duelist: "Strength (Dexterity only for gem/gear requirements)",
        Ranger: "Dexterity", Huntress: "Dexterity", Witch: "Intelligence", Sorceress: "Intelligence",
        Mercenary: "Dexterity (Strength/Intelligence only for requirements)", Monk: "Dexterity / Intelligence for requirements",
        Druid: "Strength / Intelligence for requirements", Shadow: "Dexterity / Intelligence for requirements" };
      const have = new Set([...state.main].map(i => N[i][0]));
      const steps = (r.targets || []).map((tg, ix) =>
        `<span class="tp-step${have.has(tg.id) ? " done" : ""}">${have.has(tg.id) ? "✓" : ix + 1}. ${esc(tg.name)}${tg.role && tg.role !== "core" ? ` (${esc(tg.role)})` : ""}</span>`).join("");
      banner.innerHTML = `<b>${esc(r.name)}</b> — ${state.main.size}/${r.points} points shown. Derived from guide priorities (confidence: ${esc(r.confidence)}), not the author's exact tree. Change it freely.` +
        `<br><b>Attribute:</b> take ${esc(r.attributeNote || ATTR[r.class] || "your main attribute")} on attribute nodes.` +
        (r.coreNodeIds ? `<br><b>Core/Full:</b> ${state.recStage === "core" ? `showing Core ${r.corePoints} pts — extra ${r.points - r.corePoints} hidden. Clear core first, then Show full.` : `showing Full ${r.points} pts (Core ${r.corePoints} + extra ${r.points - r.corePoints}). Hide extra to clear core first.`}` : "") +
        (steps ? `<br><b>Path order — take notables in this order:</b><span class="tp-steps">${steps}</span>` : "") +
        (next.length ? `<br><b>Next:</b> ${esc(next[0].name)}${next[1] ? ", then " + esc(next[1].name) : ""}. Use the Stage selector above to see Leveling → Early maps → Endgame.` : "") +
        (r.points < 123 ? `<br>${123 - r.points} points left — spend them on life, jewels or attributes.` : "");
    }
    /* interactions */
    let drag = null, pinch = null, moved = false;
    canvas.addEventListener("pointerdown", e => {
      canvas.setPointerCapture(e.pointerId);
      drag = { x: e.clientX, y: e.clientY, vx: state.view.x, vy: state.view.y }; moved = false;
    });
    canvas.addEventListener("pointermove", e => {
      const r = canvas.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
      if (drag && !pinch) {
        const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
        if (Math.abs(dx) + Math.abs(dy) > 4) moved = true;
        state.view.x = drag.vx + dx; state.view.y = drag.vy + dy; draw();
      } else if (e.pointerType === "mouse") showTip(pickMain(px, py), px, py, false);
    });
    canvas.addEventListener("pointerup", e => {
      const r = canvas.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
      if (!moved && !pinch) {
        const i = pickMain(px, py);
        if (i >= 0 && N[i][3] === TYPE.attribute && state.main.has(i)) openAttrMenu(i, px, py);
        else if (i >= 0) { closeAttrMenu(); toggleMain(i); showTip(i, px, py, false); }
        else closeAttrMenu();
      }
      drag = null;
    });
    canvas.addEventListener("wheel", e => {
      e.preventDefault();
      const r = canvas.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
      zoomAt(px, py, e.deltaY < 0 ? 1.18 : 1 / 1.18);
    }, { passive: false });
    const pointers = new Map();
    canvas.addEventListener("pointerdown", e => pointers.set(e.pointerId, [e.clientX, e.clientY]));
    canvas.addEventListener("pointermove", e => {
      if (!pointers.has(e.pointerId)) return;
      pointers.set(e.pointerId, [e.clientX, e.clientY]);
      if (pointers.size === 2) {
        const [p1, p2] = [...pointers.values()];
        const dist = Math.hypot(p1[0] - p2[0], p1[1] - p2[1]);
        const r = canvas.getBoundingClientRect();
        if (pinch) zoomAt((p1[0] + p2[0]) / 2 - r.left, (p1[1] + p2[1]) / 2 - r.top, dist / pinch);
        pinch = dist; moved = true;
      }
    });
    const endPointer = e => { pointers.delete(e.pointerId); if (pointers.size < 2) pinch = null; };
    canvas.addEventListener("pointerup", endPointer);
    canvas.addEventListener("pointercancel", endPointer);
    function zoomAt(px, py, f) {
      const v = state.view, k2 = Math.min(0.6, Math.max(0.004, v.k * f));
      v.x = px - (px - v.x) * (k2 / v.k); v.y = py - (py - v.y) * (k2 / v.k); v.k = k2; draw();
    }
    ascCanvas.addEventListener("click", e => {
      const r = ascCanvas.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
      const i = pickAsc(px, py); if (i >= 0) { const st = el.querySelector(".tp-stage").getBoundingClientRect(); toggleAsc(i); showTip(i, px + r.left - st.left, py + r.top - st.top, true); }
    });
    ascCanvas.addEventListener("mousemove", e => {
      const r = ascCanvas.getBoundingClientRect(), s = el.querySelector(".tp-stage").getBoundingClientRect();
      showTip(pickAsc(e.clientX - r.left, e.clientY - r.top), e.clientX - s.left, e.clientY - s.top, true);
    });
    el.querySelector("#tp-class").addEventListener("change", e => {
      state.cls = e.target.value; state.asc = clsObj().ascendancies[0].id;
      state.main.clear(); state.ascAlloc.clear(); state.attrs = {}; closeAttrMenu();
      const q = el.querySelector("#tp-q").value;
      state.searchHits.clear();
      for (const i of searchNodes(data, state.cls, q)) state.searchHits.add(i);
      el.querySelector("#tp-hits").textContent = q.trim().length >= 2 ? `${state.searchHits.size} match(es) — click search again to jump` : "";
      tip.hidden = true;
      ensureArt(); syncAscOptions(); syncHash(); draw();
    });
    el.querySelector("#tp-asc").addEventListener("change", e => {
      state.asc = e.target.value; state.ascAlloc.clear(); ensureArt(); syncAscOptions(); syncHash(); draw();
    });
    el.querySelector("#tp-zoomin").addEventListener("click", () => { const r = canvas.getBoundingClientRect(); zoomAt(r.width/2, r.height/2, 1.35); });
    el.querySelector("#tp-zoomout").addEventListener("click", () => { const r = canvas.getBoundingClientRect(); zoomAt(r.width/2, r.height/2, 1/1.35); });
    el.querySelector("#tp-fit").addEventListener("click", () => { fit(); draw(); });
    el.querySelector("#tp-reset").addEventListener("click", () => {
      state.main.clear(); state.ascAlloc.clear(); state.attrs = {}; closeAttrMenu();
      syncHash(); updateBanner(); draw(); status.textContent = "Tree cleared. Reload tree restores the recommended build.";
    });
    const io = el.querySelector("#tp-io");
    el.querySelector("#tp-export").addEventListener("click", () => {
      io.hidden = false;
      io.value = JSON.stringify({ class: state.cls, ascendancy: state.asc,
        nodes: [...state.main].map(i => N[i][0]), ascendancyNodes: [...state.ascAlloc].map(i => N[i][0]),
        attributes: state.attrs });
      io.select(); status.textContent = "Copied-ready JSON below. The address-bar link also shares this tree.";
    });
    el.querySelector("#tp-import").addEventListener("click", () => {
      if (io.hidden || !io.value.trim()) { io.hidden = false; io.focus(); status.textContent = "Paste the JSON, then tap Import again."; return; }
      try {
        const j = JSON.parse(io.value);
        if (released.some(c => c.name === j.class)) state.cls = j.class;
        state.asc = (clsObj().ascendancies.find(a => a.id === j.ascendancy) || clsObj().ascendancies[0]).id;
        state.main = new Set((j.nodes || []).map(id => graph.byId.get(id)).filter(i => i !== undefined && N[i][6] < 0));
        state.ascAlloc = new Set((j.ascendancyNodes || []).map(id => graph.byId.get(id))
          .filter(i => i !== undefined && data.ascIds[N[i][6]] === state.asc));
        state.attrs = {};
        for (const [id, c] of Object.entries(j.attributes || {}))
          if (ATTR_NAME[c] && Number.isFinite(Number(id))) state.attrs[Number(id)] = c;
        pruneMain(); pruneAsc(); ensureArt();
        el.querySelector("#tp-class").value = state.cls;
        syncAscOptions(); syncHash(); draw(); status.textContent = "Imported allocation.";
      } catch (err) { status.textContent = "Import failed: invalid JSON."; }
    });
    el.querySelector("#tp-q").addEventListener("input", e => {
      const q = e.target.value.trim().toLowerCase();
      state.searchHits.clear();
      for (const i of searchNodes(data, state.cls, q)) state.searchHits.add(i);
      el.querySelector("#tp-hits").textContent = q.length >= 2 ? `${state.searchHits.size} match(es) — click search again to jump` : "";
      draw();
    });
    el.querySelector("#tp-q").addEventListener("change", () => {
      const first = [...state.searchHits][0];
      if (first === undefined) return;
      const r = canvas.getBoundingClientRect();
      state.view.k = Math.max(state.view.k, 0.09);
      state.view.x = r.width / 2 - N[first][1] * state.view.k;
      state.view.y = r.height / 2 - N[first][2] * state.view.k;
      draw();
    });
    const recSel = el.querySelector("#tp-rec");
    if (recSel) recSel.addEventListener("change", e => {
      state.recBuild = e.target.value;
      if (state.recBuild) applyRecommended("endgame", true);
      else { el.querySelector("#tp-stage-wrap").hidden = true;
             el.querySelector("#tp-reload-rec").hidden = true;
             const ct2 = el.querySelector("#tp-core-toggle"); if (ct2) ct2.hidden = true;
             const dw = el.querySelector("#tp-dim-wrap"); if (dw) dw.hidden = true;
             updateBanner(); syncHash(); draw(); }
    });
    const stSel = el.querySelector("#tp-stage");
    if (stSel) stSel.addEventListener("change", e => applyRecommended(e.target.value));
    const coreToggle = el.querySelector("#tp-core-toggle");
    if (coreToggle) coreToggle.addEventListener("click", () =>
      applyRecommended(state.recStage === "core" ? "endgame" : "core"));
    const dimBox = el.querySelector("#tp-dim");
    if (dimBox) dimBox.addEventListener("change", e => {
      state.dimOthers = e.target.checked;
      try { localStorage.setItem("tp-dim-others", state.dimOthers ? "1" : "0"); } catch (err) {}
      draw();
    });
    const reloadBtn = el.querySelector("#tp-reload-rec");
    if (reloadBtn) reloadBtn.addEventListener("click", () => applyRecommended(state.recStage));
    window.addEventListener("resize", draw);
    ensureArt();
    if (recommended && init.build && recommended[init.build]) {
      state.recBuild = init.build;
      requestAnimationFrame(() => applyRecommended(init.stage));
    }
    syncAscOptions(); syncHash();
    requestAnimationFrame(() => { if (!state.recBuild) fit(); draw(); });
    return state;
  }
  /* ---- shared ascendancy panel: circular in-game-style tree ---- */
  function ascLayout(pts, w, h) {
    const xs = pts.map(n => n[1]), ys = pts.map(n => n[2]);
    const bw = Math.max(...xs) - Math.min(...xs) || 1, bh = Math.max(...ys) - Math.min(...ys) || 1;
    const D = Math.min(w, h), cx = w / 2, cy = h / 2;
    const k = Math.min((D * 0.80) / bw, (D * 0.80) / bh);
    return { k, cx, cy, R: D / 2 - 4,
             x: cx - ((Math.max(...xs) + Math.min(...xs)) / 2) * k,
             y: cy - ((Math.max(...ys) + Math.min(...ys)) / 2) * k };
  }
  function drawAscPanel(c2, w, h, o) {
    const N = o.data.nodes, ai = o.data.ascIds.indexOf(o.ascId);
    const pts = N.filter(n => n[6] === ai);
    const t = o.layout || ascLayout(pts, w, h);
    const root = o.root !== undefined ? o.root : N.findIndex(n => n[3] === TYPE.ascStart && n[6] === ai);
    c2.clearRect(0, 0, w, h);
    // character art backdrop, clipped to the in-game circle
    c2.save();
    c2.beginPath(); c2.arc(t.cx, t.cy, t.R, 0, 7); c2.clip();
    c2.fillStyle = "#14100c"; c2.fillRect(t.cx - t.R, t.cy - t.R, t.R * 2, t.R * 2);
    const aa = o.art && ascendancyArt(o.art, o.cls, o.ascId);
    const img = aa && o.artImgs["bg:" + o.cls];
    if (aa && img && img !== "loading") {
      c2.globalAlpha = 0.92;
      c2.drawImage(img, aa.rect[0], aa.rect[1], aa.rect[2], aa.rect[3],
                   t.cx - t.R, t.cy - t.R, t.R * 2, t.R * 2);
      c2.globalAlpha = 1;
      c2.fillStyle = "rgba(8,8,12,.34)"; c2.fillRect(t.cx - t.R, t.cy - t.R, t.R * 2, t.R * 2);
    }
    const canAlloc = new Set();
    for (const i of [root, ...o.alloc])
      for (const nb of o.graph.adj[i]) if (!o.alloc.has(nb) && nb !== root) canAlloc.add(nb);
    const neighborA = new Set();
    if (o.dimOn) for (const i of o.alloc)
      for (const nb of o.graph.adj[i]) if (N[nb][6] === ai) neighborA.add(nb);
    const keptA = i => i === root || o.alloc.has(i) || neighborA.has(i) ||
      (o.recIds && o.recIds.has(N[i][0]));
    for (const pass of [0, 1, 2, 3]) {
      c2.lineWidth = pass === 3 ? 3 : pass === 2 ? 6 : 1.8;
      c2.strokeStyle = pass === 3 ? "#ffd76a" : pass === 2 ? "rgba(232,193,90,.45)"
                     : pass === 1 ? "rgba(220,190,120,.75)" : "rgba(120,120,120,.30)";
      c2.beginPath();
      for (const [a, b] of o.data.edges) {
        if (N[a][6] !== ai || N[b][6] !== ai) continue;
        const hot = (o.alloc.has(a) || a === root) && (o.alloc.has(b) || b === root);
        const clsE = hot ? 2 : (o.dimOn && !(keptA(a) && keptA(b))) ? 0 : 1;
        if (pass < 2 ? clsE !== pass : clsE !== 2) continue;
        traceEdge(c2, o.data, a, b, t.k, t.x, t.y);
      }
      c2.stroke();
    }
    const nodeK = Math.max(t.k, (t.R * 2) / 5200);
    for (let i = 0; i < N.length; i++) {
      if (N[i][6] !== ai) continue;
      const sx = N[i][1] * t.k + t.x, sy = N[i][2] * t.k + t.y;
      const dimmed = nodeDimmed({ dimEnabled: o.dimOn, recActive: !!o.recIds,
        isRecommended: !!(o.recIds && o.recIds.has(N[i][0])), isNextTarget: false,
        isAllocated: o.alloc.has(i), isRoot: i === root, isNeighbor: neighborA.has(i),
        isSearchHit: false });
      drawAscNode(c2, o, i, sx, sy, nodeK, canAlloc.has(i), dimmed, i === root);
      if (o.recIds && o.recIds.has(N[i][0]) && !o.alloc.has(i) && i !== root) {
        c2.beginPath(); c2.arc(sx, sy, Math.max(13, 95 * nodeK), 0, 7);
        c2.strokeStyle = "#ffd76a"; c2.lineWidth = 2.2; c2.stroke();
      }
    }
    c2.restore();
    // ornate double ring like the in-game panel frame
    c2.beginPath(); c2.arc(t.cx, t.cy, t.R, 0, 7);
    c2.strokeStyle = "#c9a13b"; c2.lineWidth = 3; c2.stroke();
    c2.beginPath(); c2.arc(t.cx, t.cy, t.R - 6, 0, 7);
    c2.strokeStyle = "rgba(201,161,59,.45)"; c2.lineWidth = 1.4; c2.stroke();
    return t;
  }
  const ASC_R = { 0:52, 1:88, 5:80, 7:52, 8:96 };
  function drawAscNode(c2, o, i, sx, sy, k, canAlloc, dimmed, isRoot) {
    const n = o.data.nodes[i], alloc = o.alloc.has(i);
    const r = Math.max(7, (ASC_R[n[3]] || 52) * k) * (alloc && !dimmed ? 1.15 : 1);
    let drew = false;
    if (o.art && o.artImgs.frame && o.artImgs.frame !== "loading" && !isRoot) {
      const idx = o.art.nodeIcon[i];
      const img = alloc && !dimmed ? o.artImgs.skills : o.artImgs.disabled;
      if (idx >= 0 && img && img !== "loading") {
        const rect = o.art.icons[idx], dia = Math.max(16, rect[2] * 2 * k * 1.5);
        if (dimmed) c2.save(), c2.globalAlpha = 0.35;
        c2.drawImage(img, rect[0], rect[1], rect[2], rect[3], sx - dia / 2, sy - dia / 2, dia, dia);
        const table = { 0:["AscendancyFrameNormalUnallocated","AscendancyFrameNormalCanAllocate","AscendancyFrameNormalAllocated"],
                        1:["AscendancyFrameNotableUnallocated","AscendancyFrameNotableCanAllocate","AscendancyFrameNotableAllocated"],
                        7:["AscendancyFrameNormalUnallocated","AscendancyFrameNormalCanAllocate","AscendancyFrameNormalAllocated"],
                        8:["AscendancyFrameMultichoiceUnallocated","AscendancyFrameMultichoiceCanAllocate","AscendancyFrameMultichoiceAllocated"] }[n[3]];
        const fr = table && o.art.frames[table[alloc && !dimmed ? 2 : canAlloc && !dimmed ? 1 : 0]];
        if (fr) { const fd = dia * 1.55;
          c2.drawImage(o.artImgs.frame, fr[0], fr[1], fr[2], fr[3], sx - fd / 2, sy - fd / 2, fd, fd * fr[3] / fr[2]); }
        if (dimmed) c2.restore();
        drew = true;
      }
    }
    if (!drew) {
      c2.beginPath(); c2.arc(sx, sy, r, 0, 7);
      c2.fillStyle = dimmed ? "#333333" : alloc || isRoot ? "#e8c15a" : n[3] === 1 ? "#8c6a2f" : "#4a4234";
      if (dimmed) c2.globalAlpha = 0.5;
      c2.fill(); c2.globalAlpha = 1;
      c2.lineWidth = 2; c2.strokeStyle = dimmed ? "#5a5a5a" : "#ffe9a8"; c2.stroke();
    }
    if (alloc && !dimmed) {
      c2.beginPath(); c2.arc(sx, sy, r + 5, 0, 7);
      c2.strokeStyle = "rgba(255,214,106,.95)"; c2.lineWidth = 2.4; c2.stroke();
      c2.beginPath(); c2.arc(sx, sy, r + 10, 0, 7);
      c2.strokeStyle = "rgba(232,193,90,.35)"; c2.lineWidth = 4; c2.stroke();
    }
  }
  /* Standalone read-only ascendancy tree (build Passives tab). */
  function mountAscendancy(el, data, art, opts) {
    const graph = buildGraph(data), N = data.nodes;
    const ai = data.ascIds.indexOf(opts.ascId);
    const alloc = new Set((opts.allocatedIds || []).map(id => graph.byId.get(id)).filter(i => i !== undefined));
    const recIds = new Set(opts.recommendedIds || opts.allocatedIds || []);
    el.innerHTML = `<canvas class="asc-tree-canvas" aria-label="${esc(opts.ascName || opts.ascId)} ascendancy tree"></canvas>
      <div class="tp-tip asc-tree-tip" hidden></div>`;
    const canvas = el.querySelector("canvas"), c2 = canvas.getContext("2d");
    const tip = el.querySelector(".asc-tree-tip");
    const artImgs = {};
    function load(key, file) {
      if (!art || artImgs[key]) return;
      const img = new Image(); img.referrerPolicy = "no-referrer";
      img.onload = () => { artImgs[key] = img; redraw(); };
      img.onerror = () => { artImgs[key] = null; };
      artImgs[key] = "loading"; img.src = art.meta.cdn + file;
    }
    let layout = null;
    function redraw() {
      const r = canvas.getBoundingClientRect(); if (r.width < 10) return;
      const dpr = window.devicePixelRatio || 1;
      canvas.width = Math.round(r.width * dpr); canvas.height = Math.round(r.height * dpr);
      c2.setTransform(dpr, 0, 0, dpr, 0, 0);
      layout = drawAscPanel(c2, r.width, r.height, { data, graph, art, artImgs,
        cls: opts.cls, ascId: opts.ascId, alloc, recIds, dimOn: true });
    }
    if (art) { load("skills", "skills.webp"); load("disabled", "skills-disabled.webp");
      load("frame", "frame.webp");
      const bg = classBackground(art, opts.cls); if (bg) load("bg:" + opts.cls, bg.file); }
    canvas.addEventListener("mousemove", e => {
      if (!layout) return;
      const r = canvas.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
      let best = -1, bd = 1e18;
      for (let i = 0; i < N.length; i++) {
        if (N[i][6] !== ai || N[i][3] === TYPE.mastery) continue;
        const dx = N[i][1] * layout.k + layout.x - px, dy = N[i][2] * layout.k + layout.y - py;
        const d = dx * dx + dy * dy; if (d < bd) { bd = d; best = i; }
      }
      if (best < 0 || bd > 26 * 26) { tip.hidden = true; return; }
      const n = N[best];
      const dn = displayNode(data, n, opts.cls, opts.ascId);
      tip.innerHTML = `<b>${esc(dn.name || TYPE_NAME[dn.type])}</b> <span class="tp-type">${TYPE_NAME[dn.type]}${alloc.has(best) ? " · recommended" : ""}</span>` +
        (dn.stats ? `<div>${esc(cleanStats(dn.stats)).replace(/\n/g, "<br>")}</div>` : "");
      tip.hidden = false;
      tip.style.left = Math.min(px + 14, r.width - 270) + "px";
      tip.style.top = Math.max(4, py + 14) + "px";
    });
    canvas.addEventListener("mouseleave", () => { tip.hidden = true; });
    window.addEventListener("resize", redraw);
    requestAnimationFrame(redraw);
    return { redraw };
  }
  window.TreePlanner = { mount, mountAscendancy, logic };
})();
