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
