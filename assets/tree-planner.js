"use strict";
/* Full passive tree planner — original canvas rendering.
   Tree DATA: GGG official poe2-skilltree-export (see meta in tree parts);
   no Maxroll code/art/data, no GGG sprite art. Unofficial fan site. */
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
  function encodeState(cls, asc, mainIds, ascIds) {
    const p = new URLSearchParams();
    p.set("c", cls); if (asc) p.set("a", asc);
    if (mainIds.length) p.set("n", mainIds.join("."));
    if (ascIds.length) p.set("m", ascIds.join("."));
    return p.toString();
  }
  function decodeState(str) {
    const p = new URLSearchParams(str || "");
    const ids = k => (p.get(k) || "").split(".").filter(Boolean).map(Number).filter(Number.isFinite);
    return { cls: p.get("c") || "", asc: p.get("a") || "", main: ids("n"), ascNodes: ids("m") };
  }
  const logic = { TYPE, buildGraph, shortestPath, reachable, toggleNode, encodeState, decodeState };
  if (typeof module !== "undefined" && module.exports) { module.exports = logic; return; }

  /* ---------- browser UI ---------- */
  const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;" }[c]));
  const cleanStats = s => s.replace(/\[([^|\]]+)\|([^\]]+)\]/g, "$2").replace(/\[([^\]]+)\]/g, "$1");

  function mount(el, data, initialHash) {
    const graph = buildGraph(data);
    const N = data.nodes;
    const released = data.classes.filter(c => c.ascendancies.length);
    const startFor = cls => {
      const c = data.classes.find(x => x.name === cls);
      return N.findIndex(n => n[3] === TYPE.start && n[7].includes(c.index));
    };
    const state = { cls: "Witch", asc: "", main: new Set(), ascAlloc: new Set(),
                    view: { x: 0, y: 0, k: 0.02 }, hover: -1, searchHits: new Set() };
    const init = decodeState(initialHash);
    if (released.some(c => c.name === init.cls)) state.cls = init.cls;
    const clsObj = () => released.find(c => c.name === state.cls);
    state.asc = (clsObj().ascendancies.find(a => a.id === init.asc) || clsObj().ascendancies[0]).id;
    for (const id of init.main) { const i = graph.byId.get(id); if (i !== undefined && N[i][6] < 0) state.main.add(i); }
    for (const id of init.ascNodes) { const i = graph.byId.get(id); if (i !== undefined && data.ascIds[N[i][6]] === state.asc) state.ascAlloc.add(i); }
    pruneMain(); pruneAsc();

    el.innerHTML = `
    <div class="tp-controls">
      <label>Class <select id="tp-class">${released.map(c => `<option ${c.name===state.cls?"selected":""}>${c.name}</option>`).join("")}</select></label>
      <label>Ascendancy <select id="tp-asc"></select></label>
      <span class="tp-points" id="tp-points"></span>
      <label class="tp-search">Search <input id="tp-q" type="search" placeholder="Node name or stat…"></label>
      <span id="tp-hits" class="small muted"></span>
      <button type="button" id="tp-zoomout" aria-label="Zoom out">−</button>
      <button type="button" id="tp-zoomin" aria-label="Zoom in">+</button>
      <button type="button" id="tp-fit">Fit</button>
      <button type="button" id="tp-reset">Reset</button>
      <button type="button" id="tp-export">Export</button>
      <button type="button" id="tp-import">Import</button>
    </div>
    <div class="tp-stage">
      <canvas id="tp-canvas" aria-label="Passive skill tree planner canvas"></canvas>
      <div class="tp-ascbox"><div class="tp-asc-title" id="tp-asc-title"></div>
        <canvas id="tp-asc-canvas" aria-label="Ascendancy tree"></canvas></div>
      <div class="tp-tip" id="tp-tip" hidden></div>
    </div>
    <p class="small muted" id="tp-status">Drag to pan · scroll/pinch to zoom · click a node to allocate (auto-paths) or deallocate. 123 passive + 8 ascendancy points.</p>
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
      el.querySelector("#tp-asc-title").textContent =
        (clsObj().ascendancies.find(a => a.id === state.asc) || {}).name + " — ascendancy";
    }
    function syncHash() {
      const q = encodeState(state.cls, state.asc,
        [...state.main].map(i => N[i][0]), [...state.ascAlloc].map(i => N[i][0]));
      history.replaceState(null, "", "#/passive?" + q);
      el.querySelector("#tp-points").textContent =
        `Passive ${state.main.size}/123 · Ascendancy ${state.ascAlloc.size}/8`;
    }
    function fit() {
      const r = canvas.getBoundingClientRect();
      const main = N.filter(n => n[6] < 0);
      const xs = main.map(n => n[1]), ys = main.map(n => n[2]);
      const w = Math.max(...xs) - Math.min(...xs), h = Math.max(...ys) - Math.min(...ys);
      state.view.k = Math.min(r.width / w, r.height / h) * 0.96;
      state.view.x = r.width / 2 - ((Math.max(...xs) + Math.min(...xs)) / 2) * state.view.k;
      state.view.y = r.height / 2 - ((Math.max(...ys) + Math.min(...ys)) / 2) * state.view.k;
    }
    function sizeCanvas(c) {
      const r = c.getBoundingClientRect(), dpr = window.devicePixelRatio || 1;
      c.width = Math.round(r.width * dpr); c.height = Math.round(r.height * dpr);
      return { w: r.width, h: r.height, dpr };
    }
    const RADIUS = { 0:26, 1:52, 2:88, 3:58, 4:120, 5:80, 6:30, 7:30, 8:64 };
    function drawNode(c2, n, sx, sy, k, allocated, isRoot) {
      const t = n[3], r = Math.max(1.6, RADIUS[t] * k);
      c2.beginPath(); c2.arc(sx, sy, r, 0, 7);
      if (t === TYPE.mastery) { c2.fillStyle = "rgba(160,140,90,.18)"; c2.fill(); return; }
      c2.fillStyle = allocated || isRoot ? "#e8c15a" :
        t === TYPE.keystone ? "#7a4a8c" : t === TYPE.notable ? "#8c6a2f" :
        t === TYPE.jewel ? "#3f7a6a" : t === TYPE.start ? (CLASS_COLORS[state.cls] || "#c9a13b") : "#4a4234";
      c2.fill();
      c2.lineWidth = Math.max(1, (t === TYPE.keystone || t === TYPE.start ? 3.4 : 1.6) * Math.min(1, k * 6));
      c2.strokeStyle = allocated || isRoot ? "#ffe9a8" : "#c9a13b";
      c2.stroke();
      if ((t === TYPE.start && k > 0.008) || (t === TYPE.keystone && k > 0.03)) {
        c2.fillStyle = "#e8dcc0"; c2.font = `${Math.max(10, 150 * k)}px Georgia,serif`;
        c2.textAlign = "center";
        const label = t === TYPE.start
          ? n[7].map(ci => (data.classes[ci] || {}).name).filter(x => x && x !== "Marauder" && x !== "Templar").join(" / ")
          : n[4];
        if (label) c2.fillText(label, sx, sy - r - 6);
      }
    }
    function draw() {
      const { w, h, dpr } = sizeCanvas(canvas);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.fillStyle = "#100d0a"; ctx.fillRect(0, 0, w, h);
      const { x: vx, y: vy, k } = state.view;
      const root = startFor(state.cls);
      ctx.lineWidth = Math.max(0.6, 14 * k);
      for (const pass of [0, 1]) {
        ctx.strokeStyle = pass ? "#e8c15a" : "rgba(140,115,70,.45)";
        ctx.beginPath();
        for (const [a, b] of data.edges) {
          if (N[a][6] >= 0 || N[b][6] >= 0) continue;
          const hot = (state.main.has(a) || a === root) && (state.main.has(b) || b === root);
          if (!!hot !== !!pass) continue;
          ctx.moveTo(N[a][1] * k + vx, N[a][2] * k + vy);
          ctx.lineTo(N[b][1] * k + vx, N[b][2] * k + vy);
        }
        ctx.stroke();
      }
      for (let i = 0; i < N.length; i++) {
        const n = N[i]; if (n[6] >= 0) continue;
        const sx = n[1] * k + vx, sy = n[2] * k + vy;
        if (sx < -30 || sy < -30 || sx > w + 30 || sy > h + 30) continue;
        drawNode(ctx, n, sx, sy, k, state.main.has(i), i === root);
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
      const xs = pts.map(n => n[1]), ys = pts.map(n => n[2]);
      const w = Math.max(...xs) - Math.min(...xs) || 1, h = Math.max(...ys) - Math.min(...ys) || 1;
      const k = Math.min((r.width - 36) / w, (r.height - 36) / h);
      return { k, x: r.width / 2 - ((Math.max(...xs) + Math.min(...xs)) / 2) * k,
               y: r.height / 2 - ((Math.max(...ys) + Math.min(...ys)) / 2) * k, ai };
    }
    function drawAsc() {
      const { w, h, dpr } = sizeCanvas(ascCanvas);
      actx.setTransform(dpr, 0, 0, dpr, 0, 0);
      actx.fillStyle = "rgba(16,13,10,.92)"; actx.fillRect(0, 0, w, h);
      const t = ascTransform(), root = ascRoot();
      actx.lineWidth = 1.4;
      for (const pass of [0, 1]) {
        actx.strokeStyle = pass ? "#e8c15a" : "rgba(140,115,70,.55)";
        actx.beginPath();
        for (const [a, b] of data.edges) {
          if (N[a][6] !== t.ai || N[b][6] !== t.ai) continue;
          const hot = (state.ascAlloc.has(a) || a === root) && (state.ascAlloc.has(b) || b === root);
          if (!!hot !== !!pass) continue;
          actx.moveTo(N[a][1] * t.k + t.x, N[a][2] * t.k + t.y);
          actx.lineTo(N[b][1] * t.k + t.x, N[b][2] * t.k + t.y);
        }
        actx.stroke();
      }
      for (let i = 0; i < N.length; i++) {
        if (N[i][6] !== t.ai) continue;
        drawNode(actx, N[i], N[i][1] * t.k + t.x, N[i][2] * t.k + t.y,
                 Math.max(t.k, 0.045), state.ascAlloc.has(i), i === root);
      }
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
      return bd <= 20 * 20 ? best : -1;
    }
    function showTip(i, px, py, inAsc) {
      if (i < 0) { tip.hidden = true; return; }
      const n = N[i], alloc = inAsc ? state.ascAlloc.has(i) : state.main.has(i);
      tip.innerHTML = `<b>${esc(n[4] || TYPE_NAME[n[3]])}</b> <span class="tp-type">${TYPE_NAME[n[3]]}${alloc ? " · allocated" : ""}</span>` +
        (n[5] ? `<div>${esc(cleanStats(n[5])).replace(/\n/g, "<br>")}</div>` : "");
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
      status.textContent = res.added.length ? `Allocated ${res.added.length} node(s).` :
        `Deallocated ${res.removed.length} node(s).`;
      syncHash(); draw();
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
      if (!moved && !pinch) { const i = pickMain(px, py); if (i >= 0) { toggleMain(i); showTip(i, px, py, false); } }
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
      const i = pickAsc(px, py); if (i >= 0) { toggleAsc(i); showTip(i, px + r.left - el.querySelector(".tp-stage").getBoundingClientRect().left, py, true); }
    });
    ascCanvas.addEventListener("mousemove", e => {
      const r = ascCanvas.getBoundingClientRect(), s = el.querySelector(".tp-stage").getBoundingClientRect();
      showTip(pickAsc(e.clientX - r.left, e.clientY - r.top), e.clientX - s.left, e.clientY - s.top, true);
    });
    el.querySelector("#tp-class").addEventListener("change", e => {
      state.cls = e.target.value; state.asc = clsObj().ascendancies[0].id;
      state.main.clear(); state.ascAlloc.clear(); syncAscOptions(); syncHash(); draw();
    });
    el.querySelector("#tp-asc").addEventListener("change", e => {
      state.asc = e.target.value; state.ascAlloc.clear(); syncAscOptions(); syncHash(); draw();
    });
    el.querySelector("#tp-zoomin").addEventListener("click", () => { const r = canvas.getBoundingClientRect(); zoomAt(r.width/2, r.height/2, 1.35); });
    el.querySelector("#tp-zoomout").addEventListener("click", () => { const r = canvas.getBoundingClientRect(); zoomAt(r.width/2, r.height/2, 1/1.35); });
    el.querySelector("#tp-fit").addEventListener("click", () => { fit(); draw(); });
    el.querySelector("#tp-reset").addEventListener("click", () => {
      state.main.clear(); state.ascAlloc.clear(); syncHash(); draw(); status.textContent = "Tree reset.";
    });
    const io = el.querySelector("#tp-io");
    el.querySelector("#tp-export").addEventListener("click", () => {
      io.hidden = false;
      io.value = JSON.stringify({ class: state.cls, ascendancy: state.asc,
        nodes: [...state.main].map(i => N[i][0]), ascendancyNodes: [...state.ascAlloc].map(i => N[i][0]) });
      io.select(); status.textContent = "Allocation JSON ready to copy. Shareable link is in the address bar.";
    });
    el.querySelector("#tp-import").addEventListener("click", () => {
      if (io.hidden || !io.value.trim()) { io.hidden = false; io.focus(); status.textContent = "Paste allocation JSON, then press Import again."; return; }
      try {
        const j = JSON.parse(io.value);
        if (released.some(c => c.name === j.class)) state.cls = j.class;
        state.asc = (clsObj().ascendancies.find(a => a.id === j.ascendancy) || clsObj().ascendancies[0]).id;
        state.main = new Set((j.nodes || []).map(id => graph.byId.get(id)).filter(i => i !== undefined && N[i][6] < 0));
        state.ascAlloc = new Set((j.ascendancyNodes || []).map(id => graph.byId.get(id))
          .filter(i => i !== undefined && data.ascIds[N[i][6]] === state.asc));
        pruneMain(); pruneAsc();
        el.querySelector("#tp-class").value = state.cls;
        syncAscOptions(); syncHash(); draw(); status.textContent = "Imported allocation.";
      } catch (err) { status.textContent = "Import failed: invalid JSON."; }
    });
    el.querySelector("#tp-q").addEventListener("input", e => {
      const q = e.target.value.trim().toLowerCase();
      state.searchHits.clear();
      if (q.length >= 2) {
        for (let i = 0; i < N.length; i++)
          if (N[i][6] < 0 && (N[i][4].toLowerCase().includes(q) || N[i][5].toLowerCase().includes(q)))
            state.searchHits.add(i);
      }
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
    window.addEventListener("resize", draw);
    syncAscOptions(); syncHash();
    requestAnimationFrame(() => { fit(); draw(); });
    return state;
  }
  window.TreePlanner = { mount, logic };
})();
