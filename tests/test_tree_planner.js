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
assert.deepStrictEqual(L.decodeState(enc), { cls: "Witch", asc: "Witch1", main: [123, 456], ascNodes: [789], build: "", stage: "endgame" });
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
