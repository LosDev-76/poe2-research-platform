// Node unit tests for planner logic against real official tree data parts.
const fs = require("fs"), path = require("path"), assert = require("assert");
const root = path.join(__dirname, "..");
global.window = {};
for (let i = 1; ; i++) {
  const f = path.join(root, "assets", `tree-${i}.js`);
  if (!fs.existsSync(f)) break;
  eval(fs.readFileSync(f, "utf8"));
}
const data = JSON.parse(window.__TREE_PARTS.join(""));
const L = require(path.join(root, "assets", "tree-planner.js"));
assert.strictEqual(data.meta.tag, "1.0.0");
assert.strictEqual(data.meta.counts.keystones, 38);
assert.strictEqual(data.nodes.length, data.meta.counts.nodes);
const g = L.buildGraph(data);
const witch = data.classes.find(c => c.name === "Witch");
const rootIdx = data.nodes.findIndex(n => n[3] === L.TYPE.start && n[7].includes(witch.index));
assert(rootIdx >= 0, "witch start");
// allocate a keystone via auto-path
const ks = data.nodes.findIndex(n => n[3] === L.TYPE.keystone && n[4] === "Avatar of Fire");
let res = L.toggleNode(data, g, new Set(), rootIdx, ks, 123, j => data.nodes[j][6] < 0 && data.nodes[j][3] !== L.TYPE.mastery);
assert(res && res.added.includes(ks) && res.allocated.size <= 123, "auto-path to keystone");
const alloc = res.allocated;
// budget enforcement
assert.strictEqual(L.toggleNode(data, g, new Set(), rootIdx, ks, 2, j => data.nodes[j][6] < 0), null);
// deallocate a path node cascades
const mid = [...alloc][0];
res = L.toggleNode(data, g, alloc, rootIdx, mid, 123, j => data.nodes[j][6] < 0);
assert(res && !res.allocated.has(ks), "cascade removes disconnected keystone");
// ascendancy allocation
const ai = data.ascIds.indexOf("Witch1");
const aRoot = data.nodes.findIndex(n => n[3] === L.TYPE.ascStart && n[6] === ai);
const aTarget = data.nodes.findIndex(n => n[6] === ai && n[3] === L.TYPE.notable);
res = L.toggleNode(data, g, new Set(), aRoot, aTarget, 8, j => data.nodes[j][6] === ai);
assert(res && res.allocated.has(aTarget) && res.allocated.size <= 8, "ascendancy path");
// hash roundtrip
const enc = L.encodeState("Witch", "Witch1", [123, 456], [789]);
assert.deepStrictEqual(L.decodeState(enc), { cls: "Witch", asc: "Witch1", main: [123, 456], ascNodes: [789], build: "", stage: "endgame", attrs: {} });
console.log("tree planner logic OK:", data.nodes.length, "nodes,", data.edges.length, "edges");

const dec2 = L.decodeState("b=ed-contagion-lich&s=leveling");
assert.strictEqual(dec2.build, "ed-contagion-lich");
assert.strictEqual(dec2.stage, "leveling");

// dim-other-nodes logic
const dimBase = { dimEnabled: true, recActive: true, isRecommended: false,
  isNextTarget: false, isAllocated: false, isRoot: false, isSearchHit: false };
assert.strictEqual(L.nodeDimmed(dimBase), true, "non-recommended dims");
assert.strictEqual(L.nodeDimmed({ ...dimBase, isRecommended: true }), false);
assert.strictEqual(L.nodeDimmed({ ...dimBase, isNextTarget: true }), false);
assert.strictEqual(L.nodeDimmed({ ...dimBase, isAllocated: true }), false, "user-added stays");
assert.strictEqual(L.nodeDimmed({ ...dimBase, isRoot: true }), false);
assert.strictEqual(L.nodeDimmed({ ...dimBase, isSearchHit: true }), false);
assert.strictEqual(L.nodeDimmed({ ...dimBase, dimEnabled: false }), false, "toggle off");
assert.strictEqual(L.nodeDimmed({ ...dimBase, recActive: false }), false, "free planning never dims");
console.log("dim logic OK");

// shared class-start presentation: label + background follow SELECTED class
const shared = [["Duelist","Mercenary"],["Witch","Sorceress"],["Ranger","Huntress"],
                ["Shadow","Monk"],["Warrior","Marauder"],["Druid","Templar"]];
for (const [a, b] of shared) {
  assert.strictEqual(L.startLabel(a, [a, b]), a, `${a} start label`);
  if (!["Marauder","Templar"].includes(b))
    assert.strictEqual(L.startLabel(b, [a, b]), b, `${b} start label`);
}
// non-selected start keeps context names (unreleased filtered)
assert.strictEqual(L.startLabel("Witch", ["Duelist","Mercenary"]), "Duelist / Mercenary");
assert.strictEqual(L.startLabel("Witch", ["Warrior","Marauder"]), "Warrior");
// real start nodes in official data
for (const n of data.nodes.filter(n => n[3] === L.TYPE.start)) {
  const names = n[7].map(ci => data.classes[ci].name);
  for (const name of names.filter(x => !["Marauder","Templar"].includes(x)))
    assert.strictEqual(L.startLabel(name, names), name);
}
// background art: exact class file only, never the shared-start partner's
const artStub = { backgrounds: {
  duelist: { file: "background-duelist.webp", rects: [[0,0,1500,1500]] },
  mercenary: { file: "background-mercenary.webp", rects: [[0,0,1500,1500]] } } };
assert.strictEqual(L.classBackground(artStub, "Duelist").file, "background-duelist.webp");
assert.strictEqual(L.classBackground(artStub, "Mercenary").file, "background-mercenary.webp");
assert.strictEqual(L.classBackground(artStub, "Witch"), null);
assert.strictEqual(L.classBackground(null, "Duelist"), null);
assert.strictEqual(L.classBackground({ backgrounds: { duelist: { file: "background-mercenary.webp" } } }, "Duelist"), null,
  "mismatched art rejected");
console.log("shared-start label/background OK");

// ascendancy art: rect N of class background atlas = ascendancy N
const artAsc = { backgrounds: {
  duelist: { file: "background-duelist.webp", rects: [[0,0,1500,1500],[1500,0,1500,1500],[0,1500,1500,1500],[1500,1500,1500,1500]] },
  witch: { file: "background-witch.webp", rects: [[0,0,1500,1500],[1500,0,1500,1500],[3000,0,1500,1500],[0,1500,1500,1500],[1500,1500,1500,1500]] },
  ranger: { file: "background-ranger.webp", rects: [[0,0,1500,1500],[1500,0,1500,1500],[0,1500,1500,1500],[1500,1500,1500,1500]] } } };
assert.strictEqual(L.ascendancyArt(artAsc, "Duelist", "Duelist1").index, 1, "Master at Arms rect 1");
assert.strictEqual(L.ascendancyArt(artAsc, "Duelist", "Duelist1").isAscArt, true);
assert.strictEqual(L.ascendancyArt(artAsc, "Duelist", "Duelist2").index, 2, "Knight rect 2");
assert.strictEqual(L.ascendancyArt(artAsc, "Witch", "Witch3").index, 3, "Lich rect 3");
assert.strictEqual(L.ascendancyArt(artAsc, "Witch", "Witch3b").index, 4, "Abyssal Lich rect 4");
assert.strictEqual(L.ascendancyArt(artAsc, "Ranger", "Ranger3").index, 3, "Pathfinder rect 3 (Ranger2 unreleased)");
// every released ascendancy in official data maps to a real rect in shipped art data
global.window = {};
for (let i = 1; ; i++) {
  const f = path.join(root, "assets", `tree-art-${i}.js`);
  if (!fs.existsSync(f)) break;
  eval(fs.readFileSync(f, "utf8"));
}
const realArt = JSON.parse(window.__TREE_ART_PARTS.join(""));
let ascCovered = 0, ascTotal = 0;
for (const c of data.classes) for (const a of c.ascendancies) {
  ascTotal++;
  const aa = L.ascendancyArt(realArt, c.name, a.id);
  assert(aa && aa.isAscArt, `${c.name}/${a.id} has ascendancy art rect`);
  ascCovered++;
}
assert.strictEqual(ascCovered, ascTotal);
assert.strictEqual(L.ascendancyArt(null, "Duelist", "Duelist1"), null, "offline fallback");
assert.strictEqual(L.ascendancyArt({ backgrounds: { duelist: { file: "background-mercenary.webp", rects: [[0,0,1,1]] } } }, "Duelist", "Duelist1"), null,
  "mismatched class art rejected");
console.log(`ascendancy art OK: ${ascCovered}/${ascTotal} ascendancies`);

// attribute travel nodes: +5 to any Attribute, player picks Str/Dex/Int
const attrNodes = data.nodes.filter(n => n[3] === L.TYPE.attribute);
assert.strictEqual(attrNodes.length, 305);
assert(attrNodes.every(n => n[5] === "+5 to any [Attributes|Attribute]"), "all attribute nodes +5 any");
assert.strictEqual(L.attrDefault("Witch"), "i");
assert.strictEqual(L.attrDefault("Sorceress"), "i");
assert.strictEqual(L.attrDefault("Warrior"), "s");
assert.strictEqual(L.attrDefault("Duelist"), "s");
assert.strictEqual(L.attrDefault("Ranger"), "d");
assert.strictEqual(L.attrDefault("Huntress"), "d");
// totals: defaults by class, explicit choice wins, unallocated never counts
const aIdx = data.nodes.map((n, i) => n[3] === L.TYPE.attribute ? i : -1).filter(i => i >= 0);
const three = new Set(aIdx.slice(0, 3));
assert.deepStrictEqual(L.attrTotals(data.nodes, three, {}, "Witch"), { s: 0, d: 0, i: 15 });
const firstId = data.nodes[aIdx[0]][0];
assert.deepStrictEqual(L.attrTotals(data.nodes, three, { [firstId]: "d" }, "Witch"), { s: 0, d: 5, i: 10 });
assert.deepStrictEqual(L.attrTotals(data.nodes, new Set(), { [firstId]: "d" }, "Witch"), { s: 0, d: 0, i: 0 },
  "kept choice on unallocated node does not count");
assert.deepStrictEqual(L.attrTotals(data.nodes, three, { [firstId]: "x" }, "Warrior"), { s: 15, d: 0, i: 0 },
  "invalid choice falls back to class default");
// hash roundtrip with attributes; old links without at= still decode
const encAt = L.encodeState("Witch", "Witch3", [1, 2], [], { 20874: "d", 1200: "i", 999: "x" });
const decAt = L.decodeState(encAt);
assert.deepStrictEqual(decAt.attrs, { 20874: "d", 1200: "i" });
assert.deepStrictEqual(decAt.main, [1, 2]);
assert.deepStrictEqual(L.decodeState("c=Witch&n=1.2").attrs, {});
console.log("attribute node logic OK: 305 nodes, defaults/totals/hash");

// class-variant passives (GGG overridePairs): Witch Entropy, not Principal Infusion
const byId = id => data.nodes[g.byId.get(id)];
assert.strictEqual(data.meta.counts.classVariantNodes, 221, "221 class variants (223 pairs - 2 stale Druid)");
assert.strictEqual(data.meta.counts.ascVariantNodes, 13, "Abyssal Lich 13");
assert.strictEqual(data.meta.counts.skippedVariantPairs, 2, "stale Druid pairs skipped");
assert.strictEqual(Object.keys(data.variants.Witch).length, 23, "Witch 23 variants");
const ent = L.displayNode(data, byId(64046), "Witch", "");
assert.strictEqual(ent.name, "Entropy");
assert(ent.stats.includes("20% increased [Chaos] Damage") && ent.stats.includes("18% increased Skill Effect Duration"), ent.stats);
assert.strictEqual(ent.type, L.TYPE.notable);
assert.strictEqual(L.displayNode(data, byId(64046), "Sorceress", "").name, "Principal Infusion",
  "Sorceress keeps generic");
assert.strictEqual(L.displayNode(data, byId(51184), "Witch", "").name, "Raw Destruction");
assert.strictEqual(L.displayNode(data, byId(51184), "Witch", "").type, L.TYPE.small,
  "Raw Destruction is a small passive for Witch");
assert.strictEqual(L.displayNode(data, byId(17973), "Witch", "").name, "Living Death");
assert.strictEqual(L.displayNode(data, byId(56910), "Duelist", "").name, "Untouchable");
assert.strictEqual(L.displayNode(data, byId(34168), "Shadow", "").name, "Assassinate");
assert.strictEqual(L.displayNode(data, byId(28950), "Druid", "").name, "Bastion of the Forest");
assert.strictEqual(L.displayNode(data, byId(56651), "Huntress", "").name, "Attack Damage");
// search is class-aware: Entropy finds 64046 for Witch; Principal Infusion does not
assert(L.searchNodes(data, "Witch", "entropy").includes(g.byId.get(64046)), "search Entropy Witch");
assert(!L.searchNodes(data, "Witch", "principal infusion").includes(g.byId.get(64046)),
  "no Principal Infusion for Witch");
assert(L.searchNodes(data, "Sorceress", "principal infusion").includes(g.byId.get(64046)),
  "Sorceress search Principal Infusion");
// Abyssal Lich ascendancy variant sample
const aby = Object.entries(data.ascVariants.Witch3b)[0];
assert.strictEqual(L.displayNode(data, byId(Number(aby[0])), "Witch", "Witch3b").name, aby[1][0]);
console.log("class-variant passives OK: Witch 23, total 221 + 13 ascendancy");

// Sisters wheel shape (Jack 2026-12-28: site shape != in-game wheel).
// Positions must match GGG export: Aspect centre, Solaris above,
// Lunaris left-below, Viridi right-below (y grows downward).
const aspect = byId(48549), solaris = byId(29530), lunaris = byId(53835), viridi = byId(24344);
assert.strictEqual(aspect[4], "Aspect of the Sisters");
assert(solaris[2] < aspect[2], "Solaris above Aspect");
assert(lunaris[1] < aspect[1] && lunaris[2] > aspect[2], "Lunaris left-below Aspect");
assert(viridi[1] > aspect[1] && viridi[2] > aspect[2], "Viridi right-below Aspect");
for (const trio of [solaris, lunaris, viridi])
  assert(g.adj[g.byId.get(48549)].includes(g.byId.get(trio[0])), trio[4] + " connects to Aspect");
// neighbours of allocated nodes never dim (wheel ring stays visible)
assert.strictEqual(L.nodeDimmed({ ...dimBase, isNeighbor: true }), false, "neighbour stays");
// curved GGG connections: arc around orbit centre, short sweep
const arc = L.edgeArc([1, 100, 0], [2, 0, 100], [0, 0]);
assert(arc && Math.abs(arc.r - 100) < 1e-9 && Math.abs(Math.abs(arc.end - arc.start) - Math.PI / 2) < 1e-9, "quarter arc");
assert.strictEqual(L.edgeArc([1, 100, 0], [2, 0, 50], [0, 0]), null, "unequal radii fall back to chord");
assert.strictEqual(L.edgeArc([1, 0, 0], [2, 1, 1], null), null, "no centre, no arc");
const am = L.arcMap({ arcs: [[5, 2, 10, 20]] });
assert.deepStrictEqual(am.get("2:5"), [10, 20], "arc map key sorted");
console.log("Sisters wheel positions + arc edges OK");
