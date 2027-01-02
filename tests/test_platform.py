import json
import re
import sys
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import research_engine as engine  # noqa: E402


class TestKnowledge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k = engine.load_knowledge()

    def test_ten_classes_26_ascendancies(self):
        self.assertEqual(len(self.k["classes"]), 10)
        self.assertEqual(sum(len(c["ascendancies"]) for c in self.k["classes"]), 27)  # 26 + Abyssal Lich alternate

    def test_builds_reference_valid_class_and_ascendancy(self):
        valid = {c["name"]: set(c["ascendancies"]) for c in self.k["classes"]}
        self.assertGreaterEqual(len(self.k["builds"]), 13)
        for b in self.k["builds"]:
            self.assertIn(b["class"], valid, b["id"])
            self.assertIn(b["ascendancy"], valid[b["class"]], b["id"])
            self.assertTrue(b["sources"], b["id"])
            self.assertIn(b["tier"], "SABC")
            self.assertTrue(1 <= b["mapping"] <= 5 and 1 <= b["bossing"] <= 5)

    def test_counts_and_sources(self):
        self.assertGreaterEqual(len(self.k["skills"]), 24)
        self.assertGreaterEqual(len(self.k["items"]), 12)
        self.assertGreaterEqual(len(self.k["sources"]), 90)
        for s in self.k["sources"]:
            self.assertRegex(s["url"], r"^https?://")  # a few researched guides are http-only

    def test_fact_opinion_separation(self):
        kinds = {"official-fact", "verified-community", "community-opinion", "ai-analysis"}
        for section in ("classes", "builds", "skills", "items", "crafting", "mechanics"):
            for e in self.k[section]:
                self.assertIn(e.get("kind"), kinds, f"{section}: {e.get('name')}")
                self.assertTrue(e.get("confidence"))


    def test_every_build_has_progression(self):
        for b in self.k["builds"]:
            prog = b.get("progression") or {}
            for stage in ("leveling", "earlyMaps", "endgame"):
                self.assertTrue(2 <= len(prog.get(stage) or []) <= 4, f"{b['id']}:{stage}")
                self.assertTrue(all(isinstance(x, str) and x.strip() for x in prog[stage]), b["id"])
            self.assertEqual(prog.get("kind"), "ai-analysis", b["id"])
            self.assertTrue(prog.get("note"), b["id"])

    def test_beginner_path_covers_creation_to_pinnacle(self):
        bp = self.k.get("beginnerPath") or {}
        stages = bp.get("stages") or []
        self.assertGreaterEqual(len(stages), 6)
        text = " ".join(st["title"] + " " + " ".join(st["bullets"]) for st in stages)
        for needle in ("Trial of Sekhemas", "75%", "Waystone", "Atlas", "Pinnacle", "Acts 5"):
            self.assertIn(needle, text)
        for st in stages:
            self.assertTrue(st["bullets"] and st.get("kind") and st.get("confidence"), st["title"])
        easy_low = [b for b in self.k["builds"] if b["difficulty"] == "Easy" and b["budget"] == "Low"]
        self.assertGreaterEqual(len(easy_low), 4)



    def test_build_detail_schema_and_basis(self):
        self.assertEqual(len(self.k["builds"]), 35)
        basis = [b["detail"]["basis"] for b in self.k["builds"]]
        self.assertEqual(basis.count("sourced"), 21)
        self.assertEqual(basis.count("partial"), 5)
        self.assertEqual(basis.count("original-derived"), 8)
        for b in self.k["builds"]:
            d = b["detail"]
            for field in ("leveling", "ascendancyOrder", "passivePriorities", "keyUniques",
                          "rotation", "defenses", "budgetUpgrades", "endgameScaling",
                          "mappingTips", "bossingTips", "gaps"):
                self.assertTrue(d[field], f"{b['id']}:{field}")
                self.assertTrue(all(isinstance(x, str) and x.strip() for x in d[field]), b["id"])
            self.assertTrue(d["gemLinks"], b["id"])
            for gl in d["gemLinks"]:
                self.assertTrue(gl["skill"], b["id"])
                self.assertIsInstance(gl["supports"], list, b["id"])
            self.assertTrue(d["gearBySlot"], b["id"])
            for g in d["gearBySlot"]:
                for f in ("slot", "priorities", "budgetOption", "endgameOption"):
                    self.assertTrue(g[f], f"{b['id']}:{f}")
            self.assertTrue(d["confidence"] and d["verification"], b["id"])
            self.assertTrue(d["sources"], b["id"])
            for src in d["sources"]:
                self.assertRegex(src["url"], r"^https?://", b["id"])
                self.assertIn(src["url"], b["sources"], b["id"])

    def test_gem_pick_order_all_builds(self):
        self.assertEqual(len(self.k["builds"]), 35)
        bases = [b["detail"]["gemPickOrderBasis"] for b in self.k["builds"]]
        self.assertEqual(bases.count("sourced"), 11)
        self.assertEqual(bases.count("derived"), 24)
        for b in self.k["builds"]:
            d = b["detail"]
            steps = d["gemPickOrder"]
            self.assertGreaterEqual(len(steps), 10, b["id"])
            self.assertEqual([s["order"] for s in steps],
                             list(range(1, len(steps) + 1)), b["id"])
            types = {s["gemType"] for s in steps}
            self.assertLessEqual(types, {"skill", "spirit", "support", "jeweller"}, b["id"])
            self.assertLessEqual({"skill", "support", "jeweller"}, types, b["id"])
            for s in steps:
                for f in ("when", "pick", "why"):
                    self.assertTrue(isinstance(s[f], str) and s[f].strip(),
                                    f"{b['id']}:{s['order']}:{f}")
                if s["gemType"] in ("support", "jeweller"):
                    self.assertTrue(s.get("forSkill"), f"{b['id']}:{s['order']}")
            self.assertTrue(d["gemPickOrderConfidence"], b["id"])
            self.assertIsInstance(d["gemPickOrderGaps"], list, b["id"])
        tact = next(b for b in self.k["builds"] if b["id"] == "crossbow-tactician")
        picks = [s["pick"] for s in tact["detail"]["gemPickOrder"]]
        self.assertEqual(picks[:2], ["Permafrost Bolts", "Fragmentation Rounds"])
        self.assertIn("Herald of Ice", picks)
        self.assertIn("Shard Scavenger", picks)
        # Corrected 2026-12-18: Frost Bomb is Tier I, Shard Scavenger 30
        # Spirit — build page must agree with the Skill Gems entries.
        steps = {s["pick"]: s for s in tact["detail"]["gemPickOrder"]}
        self.assertEqual(steps["Frost Bomb"]["when"], "Level 1 · tier I")
        self.assertIn("30 Spirit", steps["Shard Scavenger"]["why"])
        tact_text = " ".join(tact["detail"]["leveling"] +
                             [g["notes"] for g in tact["detail"]["gemLinks"]])
        # Shard Scavenger alone is 30 Spirit; 60 is Herald + Shard total
        # after the Act 3 skull (mismatch audit 2026-12-19).
        self.assertNotIn("Shard Scavenger (60 Spirit)", tact_text)
        self.assertIn("60 Spirit (Herald of Ice 30 + Shard Scavenger 30)",
                      tact_text)
        # Exact snapshot upgrade 2026-12-18: elemental crit, not poison.
        ass = next(b for b in self.k["builds"]
                   if b["id"] == "ci-dagger-assassin-topzkung")
        self.assertEqual(ass["detail"]["basis"], "sourced")
        self.assertEqual(ass["detail"]["confidence"], "medium-high")
        self.assertEqual(ass["mainSkill"], "Dagger Stab")
        links = {g["skill"]: g["supports"] for g in ass["detail"]["gemLinks"]}
        self.assertEqual(links["Dagger Stab"],
                         ["Rapid Attacks II", "Elemental Armament II",
                          "Close Combat II", "Elemental Penetration",
                          "Blazing Critical"])
        self.assertIn("Herald of Ash", links)
        self.assertNotIn("Viper Strike", links)
        asc = [a.split(" (")[0] for a in ass["detail"]["ascendancyOrder"]]
        self.assertEqual(set(asc), {"Marked for Death", "Prospero's Blade",
                                    "Reaper's Touch", "Soul Collector"})
        gear_text = " ".join(g["endgameOption"]
                             for g in ass["detail"]["gearBySlot"])
        for needle in ("Empyrean Impaler", "Sacred Flame", "Mageblood",
                       "Kalandra's Touch"):
            self.assertIn(needle, gear_text)
        self.assertIn("75/75/75/100", " ".join(ass["detail"]["defenses"]))
        ta = ass["detail"]["treeAllocation"]
        self.assertIn("Chaos Inoculation",
                      [tg["name"] for tg in ta["targets"]])
        self.assertEqual({tg["name"] for tg in ta["ascendancyTargets"]},
                         set(asc))
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        for needle in ("Gem pick order", "gemPickOrder", "Guide order", "Derived order",
                       "Spirit gems", "Sockets (Jeweller's Orbs)"):
            self.assertIn(needle, js)

    def test_guide_detail_present(self):
        bp = self.k["beginnerPath"]
        self.assertEqual(len(bp["steps"]), 10)
        self.assertTrue(all(st["title"] and st["detail"] for st in bp["steps"]))
        self.assertTrue(bp["gaps"] and bp["sources"])
        gd = self.k["guideDetail"]
        self.assertEqual(len(gd["crafting"]["recipes"]), 8)
        for r in gd["crafting"]["recipes"]:
            self.assertTrue(r["title"] and r["whenToUse"] and r["steps"] and r["mistakes"])
        self.assertTrue(gd["crafting"]["currencyPriority"])
        self.assertEqual(len(gd["farming"]["strategies"]), 6)
        for st in gd["farming"]["strategies"]:
            self.assertTrue(st["title"] and st["steps"] and st["investment"] and st["returns"])
        self.assertTrue(gd["farming"]["atlasProgression"])
        self.assertTrue(gd["passiveTree"]["principles"])
        self.assertEqual(len(gd["passiveTree"]["byArchetype"]), 6)
        self.assertTrue(gd["items"]["affixPriorities"])
        for sec in ("crafting", "farming", "passiveTree", "items", "skills", "bosses", "mechanics"):
            self.assertTrue(gd[sec]["gaps"] and gd[sec]["sources"], sec)
        for b in self.k["bosses"]:
            self.assertTrue(b["howToUnlock"] and b["mechanics"] and b["tips"] and b["rewards"], b["name"])
        for m in self.k["mechanics"]:
            self.assertTrue(m["howItWorks"] and m["numbers"] and m["playerTips"], m["name"])
        detailed_skills = [s for s in self.k["skills"] if s.get("role")]
        self.assertGreaterEqual(len(detailed_skills), 20)
        for s in detailed_skills:
            self.assertTrue(s["scaling"] and s["synergies"], s["name"])
        detailed_items = [i for i in self.k["items"] if i.get("whyItMatters")]
        self.assertGreaterEqual(len(detailed_items), 12)

    def test_hybrid_icons_coverage_and_hosts(self):
        allowed_hosts = {"www.poe2wiki.net", "assets.exiledata.com", "cdn.poe2db.tw"}
        expected = {"skills": (35, 35), "items": (18, 18), "crafting": (19, 23)}
        for sec, (with_icon, total) in expected.items():
            entries = self.k[sec]
            self.assertEqual(len(entries), total, sec)
            icons = [e for e in entries if e.get("iconUrl")]
            self.assertEqual(len(icons), with_icon, sec)
            for e in icons:
                self.assertTrue(e["iconUrl"].startswith("https://"), e["name"])
                host = e["iconUrl"].split("/")[2]
                self.assertIn(host, allowed_hosts, e["name"])
                self.assertTrue(e.get("iconSource"), e["name"])
        # no icons anywhere else (banners/classes/bosses stay original SVG)
        for sec in ("classes", "bosses", "builds", "mechanics", "farming", "passiveTree"):
            for e in self.k[sec]:
                self.assertNotIn("iconUrl", e, f"{sec}:{e.get('name')}")


    def test_build_detail_rework_icons_sockets_roadmap(self):
        # Real icons fetched + HEAD-verified by tools/fetch_build_icons.py
        gi = self.k.get("gemIcons") or {}
        self.assertGreaterEqual(len(gi), 370)
        # Radiance Shaman regression (Jack 2026-12-22): granted skills must be
        # in the shared gemIcons lookup app.js reads, not only on gemLinks.
        for name in ("Radiance", "Candlemaker's Incinerate", "Flameblast",
                     "Solar Orb", "Ember Fusillade", "Blazing Glare",
                     "Searing Flame", "Radiant Grief", "Candlemaker",
                     "Uncut Support Gem", "Eviscerate", "Bloodied Blade",
                     "Incendiary Shot", "Rapid Shot", "Tornado"):
            self.assertIn(name, gi, name)
        rad = next(b for b in self.k["builds"] if b["id"] == "radiance-shaman")
        for g in rad["detail"]["gemLinks"]:
            self.assertTrue(g.get("iconUrl"), g["skill"])
        for name, e in gi.items():
            self.assertTrue(e["iconUrl"].startswith("https://"), name)
            self.assertIn(e["iconUrl"].split("/")[2],
                          {"www.poe2wiki.net", "assets.exiledata.com", "cdn.poe2db.tw"}, name)
            self.assertTrue(e.get("iconSource"), name)
        gl = [g for b in self.k["builds"] for g in b["detail"]["gemLinks"]]
        self.assertGreaterEqual(sum(1 for g in gl if g.get("iconUrl")), 110)
        gear = [g for b in self.k["builds"] for g in b["detail"]["gearBySlot"]]
        self.assertGreaterEqual(sum(1 for g in gear if g.get("iconUrl")),
                                int(len(gear) * 0.9))
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        for needle in ("socketRow", "socket empty-ring", "Jeweller's Orb",
                       "gemIcon", "doll-grid", "build-tiles", "ascendancyChips",
                       "ROAD_STAGES", "roadmap(b)", '"Roadmap"',
                       "Start → Endgame", "Waystone T1–T5", "Pinnacle",
                       "Load recommended tree", "target-chips", "stepCards",
                       "checkList", "gemPanel", "gemPanelRow", "Skills panel (G)",
                       "Spirit listed", "Weapon Set", "gem-toggle on"):
            self.assertIn(needle, js)
        # Roadmap is the first/default tab
        self.assertIn('const tabs = ["Roadmap","Overview"', js)
        self.assertIn('const tab = openTab||"roadmap"', js)
        css = (ROOT / "assets/styles.css").read_text(encoding="utf-8")
        for needle in (".socket-row", ".roadmap", ".doll-grid", ".build-tiles",
                       ".asc-steps", ".step-card", ".gem-panel", ".gem-row",
                       ".skill-socket", ".spirit-orb", ".gem-toggle.on"):
            self.assertIn(needle, css)

    def test_gear_guide_all_classes(self):
        self.assertEqual(len(self.k["classes"]), 10)
        source_urls = {s["url"] for s in self.k["sources"]}
        for c in self.k["classes"]:
            g = c.get("gearGuide") or {}
            self.assertTrue(g, c["name"])
            for f in ("defence", "needs", "archetypes", "upgradeOrder",
                      "confidence", "basis", "gaps", "sources", "slots"):
                self.assertTrue(g.get(f), f"{c['name']}:{f}")
            self.assertIn(g["basis"], ("sourced", "partial"), c["name"])
            self.assertEqual(len(g["slots"]), 10, c["name"])
            for s in g["slots"]:
                self.assertGreaterEqual(len(s["mustHave"]), 3,
                                        f"{c['name']}/{s['slot']}")
                self.assertTrue(s["iconUrl"].startswith("https://www.poe2wiki.net/"),
                                f"{c['name']}/{s['slot']}")
                self.assertTrue(s["iconSource"], f"{c['name']}/{s['slot']}")
                for f in ("bases", "niceToHave", "avoid", "budget", "endgame"):
                    self.assertTrue(s.get(f), f"{c['name']}/{s['slot']}:{f}")
            for src in g["sources"]:
                self.assertIn(src["url"], source_urls, c["name"])
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        for needle in ('"Gear by Class"', "gear(arg)", "class-picker",
                       "statChips", "slotIconEntry", "shortLine"):
            self.assertIn(needle, js)

    def test_item_detail_and_tree_atlas(self):
        for i in self.k["items"]:
            d = i.get("detail") or {}
            for f in ("baseType", "itemClass", "requirements", "mods", "dropSource",
                      "priceTier", "detailSource", "detailConfidence"):
                self.assertTrue(d.get(f), f"{i['name']}:{f}")
            self.assertGreaterEqual(len(d["mods"]), 3, i["name"])
            self.assertTrue(i.get("bigIconUrl", "").startswith("https://www.poe2wiki.net/"), i["name"])
        gd_items = self.k["guideDetail"]["items"]
        self.assertEqual(len(gd_items["extraEntries"]), 3)
        for e in gd_items["extraEntries"]:
            self.assertTrue(e["detail"]["mods"] and e["iconUrl"] and e["bigIconUrl"], e["name"])
        self.assertEqual(len(gd_items["slotGuide"]), 11)
        for s in gd_items["slotGuide"]:
            self.assertTrue(s["iconUrl"].startswith("https://www.poe2wiki.net/"), s["slot"])
            self.assertTrue(s["targetMods"], s["slot"])
        atlas = self.k["passiveTreeAtlas"]
        self.assertEqual(atlas["plannerUrl"], "https://maxroll.gg/poe2/passive-tree/")
        self.assertIn("pathofexile2.com", atlas["officialUrl"])
        starts = [n for n in atlas["nodes"] if n["type"] == "class-start"]
        keys = [n for n in atlas["nodes"] if n["type"] == "keystone"]
        self.assertEqual(len(starts), 10)
        self.assertGreaterEqual(len(keys), 20)
        for n in atlas["nodes"]:
            self.assertTrue(n["name"] and n["effect"], n["id"])
            self.assertTrue(0 <= n["x"] <= 1000 and 0 <= n["y"] <= 860, n["id"])
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        for needle in ("Maxroll planner", "treeAtlas", "itemTooltip",
                       "bigItemArt", "loadTreePlanner", "tree-planner.js", 'rel="noopener"'):
            self.assertIn(needle, js)

    def test_full_tree_planner_data(self):
        import subprocess
        parts = sorted((ROOT / "assets").glob("tree-[0-9]*.js"),
                       key=lambda x: int(x.stem.split("-")[1]))
        self.assertGreaterEqual(len(parts), 10)
        payload = ""
        for part in parts:
            text = part.read_text(encoding="utf-8")
            self.assertLess(len(text), 70000, part.name)
            payload += json.loads(text.split(".push(", 1)[1].rstrip(");\n"))
        tree = json.loads(payload)
        meta = tree["meta"]
        self.assertEqual(meta["repo"], "grindinggear/poe2-skilltree-export")
        self.assertEqual(meta["tag"], "1.0.0")
        self.assertTrue(meta["commit"] and meta["fetched"])
        self.assertEqual(meta["counts"]["keystones"], 38)
        self.assertEqual(len(tree["nodes"]), meta["counts"]["nodes"])
        self.assertEqual(len(tree["edges"]), meta["counts"]["edges"])
        self.assertGreater(len(tree["nodes"]), 5000)
        planner = (ROOT / "assets/tree-planner.js").read_text(encoding="utf-8")
        for needle in ("toggleNode", "encodeState", "decodeState", "123", "poe2-skilltree-export"):
            self.assertIn(needle, planner)
        self.assertNotIn("maxroll.gg", planner.lower())
        out = subprocess.run(["node", str(ROOT / "tests/test_tree_planner.js")],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)

    def test_tree_art_and_recommended_allocations(self):
        # art coordinate parts parse; coverage; CDN host allowlist
        parts = sorted((ROOT / "assets").glob("tree-art-[0-9]*.js"),
                       key=lambda x: int(x.stem.split("-")[2]))
        self.assertGreaterEqual(len(parts), 1)
        payload = "".join(json.loads(x.read_text(encoding="utf-8")
                          .split(".push(", 1)[1].rstrip(");\n")) for x in parts)
        art = json.loads(payload)
        self.assertEqual(art["meta"]["tag"], "1.0.0")
        self.assertTrue(art["meta"]["cdn"].startswith(
            "https://cdn.jsdelivr.net/gh/grindinggear/poe2-skilltree-export@1.0.0/"))
        cov = art["meta"]["coverage"]
        self.assertEqual(cov["total"], 5592)
        self.assertGreaterEqual(cov["mapped"] / cov["total"], 0.85)
        self.assertEqual(len(art["nodeIcon"]), 5592)
        self.assertEqual(cov["byType"]["keystone"], [38, 38])
        self.assertEqual(cov["byType"]["notable"], [1324, 1324])
        for frame in ("KeystoneFrameAllocated", "NotableFrameUnallocated",
                      "PSSkillFrameActive", "JewelFrameAllocated"):
            self.assertIn(frame, art["frames"])
        self.assertEqual(len(art["backgrounds"]), 10)
        planner = (ROOT / "assets/tree-planner.js").read_text(encoding="utf-8")
        for needle in ("skills.webp", "skills-disabled.webp", "frame.webp",
                       "drawImage", "onerror", "Tree data + node art",
                       "applyRecommended", "tp-rec", "tp-stage", "nextTargets",
                       "Dim other nodes", "tp-dim", "nodeDimmed", "tp-dim-others"):
            self.assertIn(needle, planner)
        # recommended allocations: valid, connected, within budget, stages subsets
        tree_parts = sorted((ROOT / "assets").glob("tree-[0-9]*.js"),
                            key=lambda x: int(x.stem.split("-")[1]))
        tpayload = "".join(json.loads(x.read_text(encoding="utf-8")
                           .split(".push(", 1)[1].rstrip(");\n")) for x in tree_parts)
        tree = json.loads(tpayload)
        nodes = tree["nodes"]
        by_id = {n[0]: i for i, n in enumerate(nodes)}
        adj = [[] for _ in nodes]
        for a, b in tree["edges"]:
            adj[a].append(b); adj[b].append(a)
        cls_index = {c["name"]: c["index"] for c in tree["classes"]}
        for b in self.k["builds"]:
            ta = b["detail"]["treeAllocation"]
            self.assertEqual(ta["basis"], "derived-from-priorities", b["id"])
            self.assertLessEqual(len(ta["nodeIds"]), 123, b["id"])
            self.assertLessEqual(len(ta["ascendancyNodeIds"]), 8, b["id"])
            self.assertTrue(all(i in by_id for i in ta["nodeIds"]), b["id"])
            root = next(i for i, n in enumerate(nodes)
                        if n[3] == 4 and cls_index[b["class"]] in n[7])
            alloc = {by_id[i] for i in ta["nodeIds"]}
            seen, stack = {root}, [root]
            while stack:
                cur = stack.pop()
                for nb in adj[cur]:
                    if nb in alloc and nb not in seen:
                        seen.add(nb); stack.append(nb)
            self.assertEqual(seen - {root}, alloc, b["id"] + " connected")
            # Druid spell builds must start at Spell and Attack Damage
            # (50084), not the Armour/ES defence exit (13855) BFS prefers.
            if b["id"] in ("radiance-shaman", "entangle-oracle", "solar-furnace-shaman"):
                self.assertEqual(ta["nodeIds"][0], 50084, b["id"] + " spell start")
                self.assertNotIn(13855, ta["nodeIds"], b["id"] + " no armour exit")
            ai = tree["ascIds"].index(ta["ascendancy"])
            self.assertTrue(all(nodes[by_id[i]][6] == ai
                                for i in ta["ascendancyNodeIds"]), b["id"])
            if ta.get("coreNodeIds"):
                self.assertEqual(ta["nodeIds"][:len(ta["coreNodeIds"])], ta["coreNodeIds"], b["id"] + " core prefix")
                self.assertEqual(ta["stages"]["core"], ta["coreNodeIds"], b["id"])
                self.assertEqual(len(ta["nodeIds"]), 123, b["id"] + " full 123")
            st = ta["stages"]
            self.assertTrue(set(st["leveling"]) <= set(st["earlyMaps"])
                            <= set(st["endgame"]) == set(ta["nodeIds"]), b["id"])
            for tg in ta["targets"]:
                self.assertIn(tg["id"], by_id, b["id"])
                self.assertIn(tg.get("role"), ("core", "mixed", "travel", "optional", "leveling", "extra"),
                              b["id"] + " target role " + tg["name"])
                if tg["role"] != "core":
                    self.assertTrue(tg.get("note"), b["id"] + " non-core target needs note: " + tg["name"])

    def test_no_unlabelled_mismatched_targets(self):
        # Tree audit 2026-12-19: allocated notables whose main stat mismatches
        # the archetype must be removed or carry a non-core role + note.
        tree_parts = sorted((ROOT / "assets").glob("tree-[0-9]*.js"),
                            key=lambda x: int(x.stem.split("-")[1]))
        tpayload = "".join(json.loads(x.read_text(encoding="utf-8")
                           .split(".push(", 1)[1].rstrip(");\n")) for x in tree_parts)
        tree = json.loads(tpayload)
        nodes = tree["nodes"]
        by_id = {n[0]: n for n in nodes}
        variants = tree.get("variants", {})
        forbid = {
            "cyclone-master-at-arms": ["projectile", "spell damage", "minion", "bow", "crossbow", "dagger"],
            "minion-spirit-walker": ["projectile damage", "spell damage", "melee damage"],
            "minion-infernalist": ["projectile", "melee damage"],  # Raw Destruction spell part unused, minion part core
            "entangle-oracle": ["companion", "slam", "melee", "projectile", "minion"],
            "ci-dagger-assassin-topzkung": ["projectile", "spell damage", "bow", "sword"],
            "crossbow-tactician": ["melee damage", "spell damage", "minion", "sword", "dagger"],
            "permafrost-witchhunter": ["melee damage", "spell damage", "minion", "sword"],
            "ed-contagion-lich": ["melee", "projectile damage", "bow", "sword"],  # Raw Destruction minion part unused, spell part core
            "ice-nova-stormweaver": ["melee", "projectile damage", "minion"],
            "slam-titan": ["projectile", "spell damage", "minion", "bow", "sword"],
            "shield-wall-warbringer": ["projectile", "spell damage", "minion", "bow"],
            "whirling-martial-artist": ["projectile", "spell damage", "minion", "sword", "dagger", "bow"],
        }
        # 2026-12-25 variant audit: Guts and Glory / Raw Destruction are the
        # in-game Duelist/Witch variants and are legitimately back.
        removed = {"cyclone-master-at-arms": {"Remorseless", "Ricochet"},
                   "minion-spirit-walker": {"Honed Instincts", "Heavy Ammunition", "Careful Aim"},
                   "minion-infernalist": {"Raw Power", "Empowering Remains"},
                   "entangle-oracle": {"Behemoth", "Captivating Companionship"},
                   "ci-dagger-assassin-topzkung": {"Sharpened Storm"}}
        for b in self.k["builds"]:
            ta = b["detail"]["treeAllocation"]
            names = {tg["name"] for tg in ta["targets"]}
            self.assertFalse(names & removed.get(b["id"], set()),
                             b["id"] + " removed mismatched target back")
            for tg in ta["targets"]:
                # class-variant stats (in-game), not generic
                v = variants.get(ta["class"], {}).get(str(tg["id"]))
                stats = (v[1] if v else by_id[tg["id"]][5]).lower()
                hits = [f for f in forbid.get(b["id"], []) if f in stats]
                if hits:
                    self.assertNotEqual(tg.get("role"), "core",
                                        f"{b['id']} {tg['name']} mismatched {hits} unlabelled")
                    self.assertTrue(tg.get("note"), b["id"] + " " + tg["name"])
        app = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        self.assertIn("target-role", app); self.assertIn("target-note", app)
        planner = (ROOT / "assets/tree-planner.js").read_text(encoding="utf-8")
        self.assertIn("tg.note", planner); self.assertIn("tg.role", planner)

    def test_no_known_build_mismatches(self):
        # Mismatch audit 2026-12-19 (after Jack caught projectile nodes on
        # melee Cyclone): main-skill rendering, wrong-slot uniques,
        # nonexistent/renamed supports, tier-vs-timing, Spirit math.
        builds = {b["id"]: b for b in self.k["builds"]}
        app = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        # Tile/overview/roadmap main link matches mainSkill, not gemLinks[0]
        # (Cyclone lists campaign Bloodied Blade first).
        self.assertIn("function mainLinkOf(b)", app)
        self.assertEqual(app.count("mainLinkOf(b)"), 3)
        self.assertNotIn("(d.gemLinks||[])[0]", app)
        # Roadmap stage mapping handles "Levels 1-23:" leveling lines.
        self.assertIn("levels?|char|area", app)
        cyc = builds["cyclone-master-at-arms"]["detail"]
        self.assertEqual(cyc["gemLinks"][0]["skill"], "Bloodied Blade")
        self.assertIn("Cyclone", [g["skill"] for g in cyc["gemLinks"]])
        # Blood Price is a helmet, never a chest option.
        gear_text = " ".join(g["budgetOption"] + g["endgameOption"]
                             for g in cyc["gearBySlot"])
        self.assertNotIn("Blood Price chest", gear_text)
        self.assertIn("Blood Price helmet", gear_text)
        duelist = next(c for c in self.k["classes"] if c["name"] == "Duelist")
        body = next(s for s in duelist["gearGuide"]["slots"]
                    if s["slot"] == "Body armour")
        self.assertNotIn("Blood Price", body["endgame"])
        # Trinity reserves 100 Spirit; the ~50 target is on top of campaign.
        self.assertIn("Trinity reserves 100", gear_text)
        # Leveling supports in links appear in the pick order.
        picks = " ".join(s["pick"] for s in cyc["gemPickOrder"])
        self.assertIn("Lightning Attunement", picks)
        # Elemental gear is labelled variant-only, not endgame default.
        rings = next(g for g in cyc["gearBySlot"] if g["slot"] == "Rings")
        self.assertIn("only for the elemental", rings["endgameOption"])
        # One Herald at a time: Ash swaps to Blood, Trinity is variant-only.
        self.assertIn("swap (not add)", json.dumps(cyc["gemPickOrder"]))
        self.assertIn("elemental-variant only", json.dumps(cyc["gemLinks"]))
        # Greentusk hand placement (wiki mods + Skycoach weapon-set table):
        # x1 goes in set 3 OFF-HAND (Engage applies Parried, second Engage
        # consumes it for a Frenzy Charge, Gladiator's Prowess = both
        # stances); x2 = one each hand, QoL. It does not grant Parry.
        set3 = next(g for g in cyc["gearBySlot"] if g["slot"] == "Weapon set 3")
        self.assertIn("OFF-HAND", set3["budgetOption"])
        self.assertIn("main hand", set3["budgetOption"])
        self.assertIn("one each hand", set3["endgameOption"])
        self.assertIn("locked set 3 only", set3["endgameOption"])
        self.assertIn("Off-hand Greentusk", set3["priorities"])
        self.assertIn("Engage applies Parried", set3["priorities"])
        self.assertIn("not a Parry grant", set3["priorities"])
        self.assertIn("Frenzy Charge", set3["priorities"])
        # Shopping guardrails (2026-12-20): cheapest Greentusk, fixed
        # implicit; named body bases with Dexterity requirements (Cloaked
        # Mail 25 Dex, Steel Plate Str-only fallback, Explorer/Belly 31).
        self.assertIn("cheapest non-corrupted", set3["priorities"])
        self.assertIn("Parried +1s implicit is fixed", set3["priorities"])
        body = next(g for g in cyc["gearBySlot"] if g["slot"] == "Body armour")
        self.assertIn("Cloaked Mail", body["budgetOption"])
        self.assertIn("25 Dex", body["budgetOption"])
        self.assertIn("Steel Plate", body["budgetOption"])
        self.assertIn("31 Dex", body["budgetOption"])
        self.assertIn("Pariah's Embrace", body["budgetOption"])
        self.assertIn("no life/resistances", body["budgetOption"])
        switch = next(s for s in cyc["leveling"] if s.startswith("Switch to Cyclone"))
        self.assertIn("Greentusk off-hand", switch)
        self.assertIn("locked set 3 only", switch)
        self.assertIn("rest set 1", switch)
        self.assertTrue(any("Greentusk x1 (set 3 off-hand)" in s
                            for s in cyc["budgetUpgrades"]))
        self.assertTrue(any("Greentusk x1 (set 3 off-hand)" in s
                            for s in cyc["keyUniques"]))
        self.assertIn("Engage again (consume, Frenzy Charge)",
                      " ".join(cyc["rotation"]))
        offhand = next(s for s in duelist["gearGuide"]["slots"]
                       if s["slot"] == "Offhand")
        self.assertIn("set 3 off-hand", offhand["budget"])
        self.assertIn("one each hand set 3", offhand["endgame"])
        self.assertTrue(any("set 3 off-hand" in s for s in offhand["mustHave"]))
        self.assertTrue(any("Greentusk x1 set 3 off-hand" in s
                            for s in duelist["gearGuide"]["upgradeOrder"]))
        # Cyclone gem staging (2026-12-20, Jack at level 23 asked about
        # Uncut VII): Engage tier I early, first Uncut VII cuts Cyclone but
        # Charged Slash stays main 23-46, tier IX pair at char 31 from two
        # Uncut IX gems, swap ~46 on items (not forced at 31), first Lesser
        # Jeweller's Orb to Charged Slash. Utility gems have links with no
        # invented supports.
        order = cyc["gemPickOrder"]
        picks = [s["pick"] for s in order]
        engage = next(s for s in order if s["pick"] == "Engage")
        self.assertIn("tier I", engage["when"])
        self.assertIn("weapon set 3", engage["why"])
        cyclone_cut = next(s for s in order if s["pick"].startswith("Cyclone"))
        self.assertIn("first Uncut VII", cyclone_cut["when"])
        self.assertIn("do not main it yet", cyclone_cut["pick"])
        self.assertIn("Charged Slash stays main levels 23–46", cyclone_cut["why"])
        self.assertIn("higher uncut gems after this level Charged Slash first",
                      cyclone_cut["why"])
        for name in ("Gladiator's Prowess", "Blade Conduit"):
            step = next(s for s in order if s["pick"] == name)
            self.assertIn("Char 31", step["when"], name)
            self.assertIn("tier IX", step["when"], name)
            self.assertIn("Uncut IX", step["when"], name)
        swap = next(s for s in order if "Cyclone swap" in s["when"])
        self.assertIn("~46", swap["when"])
        self.assertIn("do not force the swap at 31", swap["why"])
        self.assertIn("Blade Conduit shocked ground until Wake", swap["why"])
        lesser = next(s for s in order
                      if s["pick"].startswith("Lesser Jeweller"))
        self.assertEqual(lesser["forSkill"], "Charged Slash")
        self.assertIn("not Cyclone", lesser["why"])
        links = {g["skill"]: g for g in cyc["gemLinks"]}
        for name in ("Engage", "Gladiator's Prowess", "Blade Conduit"):
            self.assertIn(name, links)
            self.assertEqual(links[name]["supports"], [], name)
            self.assertIn("No supports sourced", links[name]["notes"], name)
            self.assertIn("assets.exiledata.com", links[name]["iconUrl"], name)
        self.assertTrue(any("Defensive Stance" in p and "Ancestral Advantage" in p
                            for p in picks))
        stale = json.dumps(self.k["builds"]) + json.dumps(self.k["classes"])
        for gone in ("One Greentusk acceptable", "Greentusk x1 then x2",
                     "Greentusk x2 (weapon set 3", "Greentusk x2 in weapon set 3"):
            self.assertNotIn(gone, stale)
        # Nonexistent / pre-1.0 support names are gone everywhere.
        blob = json.dumps(self.k["builds"])
        for gone in ("Unleash II", "Overpower", "Fire Infusion"):
            self.assertNotIn(gone, blob)
        # Tier-vs-timing spot checks.
        whirl = builds["whirling-martial-artist"]["detail"]
        fm = next(s for s in whirl["gemPickOrder"] if "Freezing Mark" in s["pick"])
        self.assertIn("tier VII", fm["pick"])
        self.assertNotIn("frees Spirit", json.dumps(whirl))
        ice = builds["ice-nova-stormweaver"]["detail"]
        snap = next(s for s in ice["gemPickOrder"] if s["pick"].startswith("Snap"))
        self.assertIn("Level 6", snap["when"])
        # Spirit math: Herald of Ice + Shard Scavenger is 30 each, not total.
        perma = builds["permafrost-witchhunter"]["detail"]
        self.assertNotIn("30 Spirit total", json.dumps(perma))
        # Snapshot contradiction is flagged, not presented as a link to copy.
        ci = builds["ci-dagger-assassin-topzkung"]["detail"]
        herald = next(g for g in ci["gemLinks"] if g["skill"] == "Herald of Ash")
        self.assertIn("WARNING", herald["notes"])
        # Target "why" text never cites removed mismatched notables.
        removed = {"cyclone-master-at-arms": ("Remorseless", "Ricochet"),
                   "minion-infernalist": ("Raw Power", "Empowering Remains"),
                   "ci-dagger-assassin-topzkung": ("Sharpened Storm",)}
        for bid, names in removed.items():
            for tg in builds[bid]["detail"]["treeAllocation"]["targets"]:
                for name in names:
                    self.assertNotIn(name, tg.get("why") or "",
                                     f"{bid} {tg['name']} why cites {name}")

    def test_support_rules_and_weapon_set_3_steps(self):
        # 2026-12-20 (Jack told wrongly in chat that a support can't repeat
        # across skills; Life Drain described as leech): duplicate normal
        # supports allowed since 0.3.0 with exceptions, attribute capacity
        # disables only that support, cost multiplier != Spirit reservation,
        # Life Drain = cull recovery, exact weapon-set-3 UI steps on site.
        builds = {b["id"]: b for b in self.k["builds"]}
        cyc = builds["cyclone-master-at-arms"]["detail"]
        leveling = " ".join(cyc["leveling"])
        for frag in ("Manifold Master grants set III", "Inventory (I)",
                     "click III above the weapon slots",
                     "Gladiator's Prowess needs dual wield",
                     "Skills panel (G)", "weapon-set checkboxes at bottom",
                     "Engage + Gladiator's Prowess: III only",
                     "Cyclone / Charged Slash / Bloodied Blade: I only",
                     "Herald: all sets (no lock)", "auto-swap to set 3",
                     "X manually cycles sets", "don't lock before"):
            self.assertIn(frag, leveling)
        links = {g["skill"]: g for g in cyc["gemLinks"]}
        self.assertIn("Rapid Attacks I", links["Bloodied Blade"]["supports"])
        self.assertIn("Rapid Attacks I", links["Charged Slash"]["supports"])
        self.assertIn("duplicate supports across skills allowed since 0.3",
                      links["Bloodied Blade"]["notes"])
        self.assertIn("duplicate with Bloodied Blade is intended",
                      links["Charged Slash"]["notes"])
        herald = links["Herald of Ash / Herald of Blood / Trinity"]["notes"]
        self.assertIn("Normal supports don't raise the 30 Spirit", herald)
        self.assertIn("flat-Spirit supports (Precision, Deadly Herald, "
                      "Clarity, Herbalism) add on top", herald)
        self.assertIn("Life Drain = recover 12% max Life over 4s", herald)
        self.assertIn("cull recovery, not leech", herald)
        support = next(s for s in self.k["skills"]
                       if s["name"] == "Support Gems (general)")
        syn = " ".join(support["synergies"])
        self.assertIn("Duplicate normal supports allowed across skills "
                      "since 0.3.0 (verified)", syn)
        self.assertNotIn("(reported)", syn)
        for frag in ("same category/family can't share one skill",
                     "Lineage supports = 1 copy per character",
                     "flat-Spirit-reservation supports = 1 copy per rank",
                     "disables only that support",
                     "does not raise Spirit reservation"):
            self.assertIn(frag, syn)

    def test_attribution_present(self):
        verbatim = ("Unofficial fan site, not affiliated with or endorsed by Grinding Gear Games. "
                    "Path of Exile 2 and game icons are trademarks/property of Grinding Gear Games, "
                    "used for non-commercial guide/commentary purposes.")
        self.assertEqual(self.k["meta"]["attribution"], verbatim)
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn(verbatim, html)

class TestStaticSite(unittest.TestCase):
    def test_no_external_resources(self):
        # Hybrid art: the ONLY external loaded resources allowed are game-icon
        # <img> URLs from the two icon CDN hosts, stored in data (iconUrl).
        # Frontend code itself must contain no literal external src/href/url().
        for rel in ("index.html", "assets/styles.css", "assets/app.js"):
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertNotRegex(text, r'(?:src|href)\s*=\s*"https?://', rel)
            self.assertNotRegex(text, r"url\(\s*['\"]?https?://", rel)
            self.assertNotIn("@import", text, rel)
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        for needle in ('loading="lazy"', 'referrerpolicy="no-referrer"',
                       'onerror="this.remove()"', "entryIcon", "game icon"):
            self.assertIn(needle, js)
        data = "".join(x.read_text(encoding="utf-8") for x in sorted((ROOT / "assets").glob("data-*.js")))
        plain = data.replace(chr(92)+"/", "/").replace(chr(92)+chr(34), chr(34))
        hosts = set(re.findall(r'"iconUrl":"https://([^/"]+)/', plain))
        self.assertTrue(hosts)
        self.assertLessEqual(hosts, {"www.poe2wiki.net", "assets.exiledata.com", "cdn.poe2db.tw"})

    def test_relative_paths_and_pages_entry(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="assets/styles.css"', html)
        self.assertIn('src="assets/data.js"', html)
        self.assertIn('src="assets/app.js"', html)
        self.assertTrue((ROOT / ".nojekyll").exists())

    def test_all_sections_present(self):
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        for label in ("Dashboard", "Beginner Path", "Class Tier List", "Build Database", "Build Comparison",
                      "Skill Gems", "Passive Skill Tree", "Items & Equipment", "Crafting",
                      "Boss Guides", "Farming Guides", "Game Mechanics", "Patch History",
                      "Research Sources", "Research Control Panel"):
            self.assertIn(label, js)


    def test_resistance_guide(self):
        k = engine.load_knowledge()
        r = k["guideDetail"]["resistances"]
        self.assertEqual([p["penalty"] for p in r["penalty"]],
                         [0, -10, -20, -30, -40, -50, -60])
        self.assertEqual([p["needed"] for p in r["penalty"]],
                         [75, 85, 95, 105, 115, 125, 135])
        # Act 5-6 steps reported, not official
        self.assertEqual([p["status"] for p in r["penalty"]],
                         ["confirmed"] * 4 + ["reported"] * 2 + ["confirmed"])
        self.assertGreaterEqual(len(r["checkpoints"]), 8)
        self.assertGreaterEqual(len(r["slots"]), 6)
        self.assertGreaterEqual(len(r["sourcesRanked"]), 8)
        self.assertTrue(any("Sulphite" in g for g in r["gaps"]))
        icons = [x for x in r["slots"] + r["essences"] + r["runes"] if x.get("iconUrl")]
        self.assertGreaterEqual(len(icons), 12)
        for x in icons:
            self.assertIn("poe2wiki.net", x["iconUrl"])
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        self.assertIn('["resistances","Resistance Guide","hexshield","Resistances","Guides"]', js)
        self.assertIn("resistances(){", js)
        # linked from beginner, mechanics, gear, roadmap, search
        self.assertGreaterEqual(js.count("#/resistances"), 5)
        mech = [m for m in k["mechanics"] if m["name"] == "Resistances"][0]
        self.assertIn("135% total", mech["numbers"])
        self.assertNotIn("Acts 5-6 steps unpublished", mech["numbers"])

    def test_charms_guide(self):
        k = engine.load_knowledge()
        c = k["guideDetail"]["charms"]
        self.assertEqual([b["name"] for b in c["bases"]],
            ["Ruby Charm","Sapphire Charm","Topaz Charm","Stone Charm",
             "Silver Charm","Thawing Charm","Staunching Charm","Antidote Charm",
             "Dousing Charm","Grounding Charm","Amethyst Charm",
             "Cleansing Charm","Golden Charm"])
        self.assertEqual([b["level"] for b in c["bases"]],
            [5,5,5,8,10,12,18,24,32,32,40,40,50])
        charges = {b["name"]: b["charges"] for b in c["bases"]}
        self.assertEqual(charges["Thawing Charm"], "40 / 40")
        self.assertEqual(charges["Golden Charm"], "80 / 80")
        self.assertEqual(charges["Ruby Charm"], "20 / 40")
        icons = [b for b in c["bases"] if b.get("iconUrl")]
        self.assertGreaterEqual(len(icons), 12)
        for b in icons:
            self.assertIn("poe2wiki.net", b["iconUrl"])
        # slot sources + ancient vows + weapon-set trap present
        blob = json.dumps(c)
        for needle in ("Ancient Vows", "Kabala", "Sun Clan", "Valley of the Titans",
                       "Hunter's Talisman", "Rune of Liberation", "Idol of Maxarius",
                       "weapon set", "ilvl 30+", "Bijouborne", "Pragmatism",
                       "Intricate Sigils", "17 points", "+9"):
            self.assertIn(needle, blob)
        # stale belt lines swept everywhere
        whole = json.dumps(k)
        self.assertNotIn("2-3 charm slots (ilvl 60+)", whole)
        self.assertNotIn("3-charm rare", whole)
        self.assertNotIn("belt implicits can add", whole)
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        self.assertIn('["charms","Charms Guide","flask","Charms","Guides"]', js)
        self.assertIn("charms(){", js)
        self.assertGreaterEqual(js.count("#/charms"), 5)
        mech = [m for m in k["mechanics"] if m["name"] == "Charms"]
        self.assertEqual(len(mech), 1)
        self.assertIn("ilvl 30+", mech[0]["numbers"])

    def test_beginner_ui_wiring(self):
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        self.assertIn('["beginner","Beginner Path","compass","Beginner","Start"]', js)
        self.assertIn("f-beginner", js)
        self.assertIn("Beginner-friendly", js)
        self.assertIn("b.progression", js)
        self.assertIn("earlyMaps", js)

    def test_original_svg_art_and_ux(self):
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        css = (ROOT / "assets/styles.css").read_text(encoding="utf-8")
        # original in-code SVG art system, applied everywhere
        for needle in ("CLASS_ART", "function banner", "function medallion", "heroArt",
                       "buildArt(b)", "artCards", "aria-label"):
            self.assertIn(needle, js)
        # tabbed build page + poe.ninja-style filtering
        for needle in ('data-tab', "tab-panel", "active-chips", "data-clear",
                       "f-sort", "f-more", "f-reset", "More filters"):
            self.assertIn(needle, js)
        # readability + identity + mobile bottom nav
        for needle in ("font:17px/1.65", "prefers-reduced-motion", ":focus-visible",
                       "Georgia", "@media(max-width:860px)", "[hidden]{display:none!important}"):
            self.assertIn(needle, css)
    def test_ui_refinement_wording(self):
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        css = (ROOT / "assets/styles.css").read_text(encoding="utf-8")
        planner = (ROOT / "assets/tree-planner.js").read_text(encoding="utf-8")
        # grouped nav with short labels; full titles kept for pages
        for needle in ("nav-group", '"Tier List","Builds"', '"Passive Tree","Database"',
                       '"Control","System"', "KIND_LABEL", "Full guide", "Partial guide",
                       "Gaps & sources", "crumbs"):
            self.assertIn(needle, js)
        # meta wording removed from UI copy
        for gone in ("sourced detail", "Detail confidence", "Known gaps",
                     "hybrid-art rule", "From detail research"):
            self.assertNotIn(gone, js)
        # grouped planner toolbar, theme controls, 44px targets
        for needle in ("tp-group", "Recommended build", "Find node", "Fit tree"):
            self.assertIn(needle, planner)
        for needle in (".tp-group{", "minmax(min(340px,100%),1fr)",
                       "grid-template-columns:minmax(0,1fr)", ".nav-group{"):
            self.assertIn(needle, css)

        # ascendancy tree panel: prominent in planner + build Passives tab
        for needle in ("Ascendancy Tree", "tp-ascbox", "mountAscendancy",
                       "ascendancyArt", "drawAscPanel"):
            self.assertIn(needle, planner)
        for needle in ("asc-tree-panel", "mountAscendancy", "Ascendancy Tree"):
            self.assertIn(needle, js)
        for needle in (".tp-ascbox{position:static", ".asc-tree-canvas",
                       "grid-template-columns:minmax(0,1fr) 400px"):
            self.assertIn(needle, css)
        self.assertNotIn("position:absolute;right:10px;bottom:10px;width:300px", css)

        # no binary images in the frontend; icon hotlinks live only in data
        for rel in ("index.html", "assets/styles.css", "assets/app.js"):
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertNotRegex(text, r"\.(png|jpe?g|webp|gif)\b", rel)


class TestEngine(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "test.db"

    def tearDown(self):
        self.tmp.cleanup()

    def test_init_stats_outdated_export(self):
        result = engine.init_db(self.db)
        self.assertGreater(result["sources"], 0)
        s = engine.stats(self.db)
        self.assertEqual(s["classes"], 10)
        self.assertEqual(s["ascendancies"], 27)
        out = engine.outdated(self.db)
        self.assertIn("issues", out)
        js_path = Path(self.tmp.name) / "data.js"
        engine.export_data_js(out_path=js_path)
        text = js_path.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("// Generated"))
        payload = json.loads(text.split("window.POE2_DATA = ", 1)[1].rstrip(";\n"))
        self.assertEqual(len(payload["builds"]), s["builds"])

    def test_crawl_rejects_non_http_and_logs(self):
        engine.init_db(self.db)
        summary = engine.crawl(["ftp://example.invalid/x"], db_path=self.db, delay=0)
        self.assertEqual(summary["skipped"], 1)

    def test_extractor(self):
        p = engine.TextExtractor()
        p.feed("<html><head><title>Hi</title><style>x</style></head>"
               "<body><p>Hello</p><script>bad</script><a href='/x'>l</a></body></html>")
        self.assertEqual(p.title, "Hi")
        self.assertIn("Hello", p.parts)
        self.assertNotIn("bad", p.parts)
        self.assertEqual(p.links, ["/x"])


class TestSkillBarGemLevels(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))

    def test_all_builds_skill_bar_and_levels(self):
        for b in self.k["builds"]:
            d = b["detail"]
            bar = d.get("skillBar") or {}
            self.assertEqual(bar.get("basis"), "suggested", b["id"])
            self.assertGreaterEqual(len(bar.get("slots") or []), 4, b["id"])
            self.assertIn("not official", bar.get("note", ""), b["id"])
            levels = d.get("gemLevelGuide") or []
            self.assertEqual(len(levels), len(d["gemLinks"]), b["id"])
            for lv in levels:
                for f in ("skill", "priority", "action", "target",
                          "requirement", "quality", "why"):
                    self.assertTrue(lv.get(f), f"{b['id']}:{lv.get('skill')}:{f}")
            self.assertIn("max 20", d.get("gemLevelNote", ""), b["id"])

    def test_solar_furnace_detail(self):
        b = next(x for x in self.k["builds"] if x["id"] == "solar-furnace-shaman")
        slots = {s["key"]: s["skill"] for s in b["detail"]["skillBar"]["slots"]}
        self.assertIn("Incinerate", slots["RMB"])
        self.assertEqual(slots["Q"], "Frost Bomb")
        self.assertEqual(slots["Ctrl+Q"], "Radiance")
        lv = {x["skill"]: x for x in b["detail"]["gemLevelGuide"]}
        self.assertIn("Never spend Uncut", lv["Volcano"]["action"])
        self.assertIn("Keep low", lv["Contagion"]["action"])
        self.assertIn("57 Int", lv["Incinerate (real gem 31+)"]["requirement"])
        self.assertIn("30% more Ignite", lv["Living Bomb"]["quality"])
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        for needle in ("skillBarPanel", "gemLevelPanel", "Suggested keybinds, not official",
                       "Gem level-up priority", "skill-slot-key",
                       '["LMB","MMB","RMB"]', '["Q","E","R","T","F"]',
                       "hud-frame", "hud-legend", "empty slot",
                       "Skill Bar", "Gem Menu", "Level Up", "Pick Order",
                       "data-subtab", "data-subpanel", "gemPanel(b,gemPickOrder)"):
            self.assertIn(needle, js)
        css = (ROOT / "assets/styles.css").read_text(encoding="utf-8")
        for needle in (".skill-bar", ".skill-slot", ".gem-level-table", ".lvl-badge",
                       ".hud-frame", ".hud-top", ".hud-orb",
                       ".subtabs", ".subtab.active", ".subtab-panel[hidden]"):
            self.assertIn(needle, css)


class TestSolarEndgameGear(unittest.TestCase):
    def test_level66_guide(self):
        k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        b = next(x for x in k["builds"] if x["id"] == "solar-furnace-shaman")
        eg = b["detail"]["endgameGearGuide"]
        self.assertGreaterEqual(len(eg["rows"]), 12)
        text = json.dumps(eg)
        for needle in ("135 total", "chaos 30-40%", "Entropy Dash", "Guard 327",
                       "sockets FILLED", "corrupted 4-socket", "Ashcaller",
                       "Svalinn", "Magnum Opus", "SKIP 34 Divine"):
            self.assertIn(needle, text)
        for r in eg["rows"]:
            for f in ("slot", "name", "req", "status", "minStats", "why",
                      "downside", "price"):
                self.assertTrue(r[f], f"{r['slot']}:{f}")
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        self.assertIn("endgameGearGuide", js)
        self.assertIn("Why / downside / price skip", js)

    def test_socket_gear_guide(self):
        k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        b = next(x for x in k["builds"] if x["id"] == "solar-furnace-shaman")
        sg = b["detail"]["socketGearGuide"]
        self.assertGreaterEqual(len(sg["rows"]), 12)
        text = json.dumps(sg)
        for needle in ("Runeseeker", "Atziri", "Morior Invictus", "Grasping Ring",
                       "Corona Amulet", "Exceptional", "Corruption +1",
                       "Soul Cores ONLY", "100% increased effect",
                       "replaces Radiant Grief", "Never overwrite"):
            self.assertIn(needle, text)
        for r in sg["rows"]:
            for f in ("slot", "name", "req", "sockets", "status", "minStats",
                      "why", "downside", "price"):
                self.assertTrue(r[f], f"{r['slot']}:{f}")
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        self.assertIn("socketGearGuide", js)
        self.assertIn("${socketGear}", js)


class TestSoulBankLich(unittest.TestCase):
    def test_custom_gpu_light_build(self):
        k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        b = next(x for x in k["builds"] if x["id"] == "soul-bank-lich")
        self.assertEqual((b["class"], b["ascendancy"], b["version"]), ("Witch", "Lich", "1.0.1"))
        self.assertEqual(b["kind"], "ai-analysis")
        text = json.dumps(b)
        for needle in ("UNTESTED", "GPU", "Rending Staff", "Soulrend", "Decay",
                       "Prolonged Duration", "Dark Effigy boss-only",
                       "Intelligence (Dexterity/Strength only"):
            self.assertIn(needle, text)
        self.assertNotIn('"Persistence"', text)  # does not exist in 1.0.1
        d = b["detail"]
        # ascendancy: Eldritch bugged in 1.0.1 (Mobalytics Dec 21 2026),
        # default Rupture 3rd + Crystalline 4th (2026-12-25 best pass)
        order = d["ascendancyOrder"]
        self.assertTrue(order[2].startswith("Rupture the Soul"), order)
        self.assertTrue(order[3].startswith("Crystalline Phylactery"), order)
        self.assertIn("Rupture the Soul -> Crystalline Phylactery", b["passive"])
        for needle in ("Eldritch Empowerment is bugged", "100% increased effect",
                       "50% more mana cost", "non-Unique Basic Jewel"):
            self.assertIn(needle, text)
        # tree completed 107 -> 123 with exactly 2 tree jewel sockets
        ta = d["treeAllocation"]
        self.assertEqual(ta["points"], 123)
        self.assertEqual(len(ta["nodeIds"]), 123)
        self.assertEqual(len(set(ta["nodeIds"])), 123)
        self.assertEqual(len(ta["stages"]["endgame"]), 123)
        self.assertTrue({47055, 50864} <= set(ta["nodeIds"]))
        self.assertEqual(ta["ascendancyPoints"], 8)
        self.assertEqual(len(ta["ascendancyNodeIds"]), 8)
        self.assertIn(28431, ta["ascendancyNodeIds"])  # Eternal Life
        self.assertIn(23352, ta["ascendancyNodeIds"])  # Rupture the Soul
        self.assertNotIn(58932, ta["ascendancyNodeIds"])  # Eldritch bugged
        target_ids = {t["id"] for t in ta["targets"]}
        self.assertTrue({47055, 50864, 116, 16499, 1823, 64046} <= target_ids)
        # Witch class variants (Jack tooltip 2026-12-25): Rapid Recharge
        # 17973 is Living Death (minion) for Witch — never allocate;
        # Principal Infusion 64046 is Entropy, core chaos notable
        self.assertNotIn(17973, ta["nodeIds"])
        self.assertNotIn(22691, ta["nodeIds"])
        self.assertNotIn(7706, ta["nodeIds"])  # Crypt Acolyte corpse dmg
        self.assertTrue({22314, 45522, 64046} <= set(ta["nodeIds"]))
        self.assertIn(64046, ta["stages"]["leveling"])
        self.assertIn("Living Death", text)
        self.assertIn("Entropy", text)
        self.assertNotIn("Rapid Recharge, Lingering", text)
        jg = d["jewelGuide"]
        self.assertIn("3 total at T15", jg["title"])
        self.assertIn("ZERO jewel sockets", jg["summary"])
        self.assertTrue(jg["iconUrl"].startswith("https://"))
        jtext = json.dumps(jg)
        for needle in ("12-18", "24-36", "Chaos Damage", "Cast Speed",
                       "Mana Regeneration", "Prism of Belief", "Crystalline Phylactery"):
            self.assertIn(needle, jtext)
        self.assertIn("jewelGuide", (ROOT / "assets/app.js").read_text(encoding="utf-8"))
        # Dark Effigy 1 totem GPU/mana default, no x2 default anywhere
        self.assertNotIn("Dark Effigy x2", text)
        self.assertEqual([g["skill"] for g in d["gemLinks"]],
                         ["Essence Drain", "Contagion", "Soulrend", "Dark Effigy",
                          "Despair", "Blasphemy", "Withering Presence",
                          "Soul Extraction", "Convalescence", "Sigil of Power"])
        # Gem-links audit (Jack L52 Spirit101, 2026-12-26): Mobalytics
        # Dec21 Act4 ED 4 sockets, 5th Deliberation; Acrimony Infernalist
        ed=next(g for g in d["gemLinks"] if g["skill"]=="Essence Drain")
        self.assertEqual(ed["supports"],["Swift Affliction II","Zenith II","Chain II","Considered Casting","Deliberation"])
        self.assertIn("Level 52 (4 sockets",ed["notes"])
        self.assertIn("Tier 5 (ilvl55+)",ed["notes"])
        cont=next(g for g in d["gemLinks"] if g["skill"]=="Contagion")
        self.assertEqual(cont["supports"],["Unleash","Magnified Area II","Chaotic Freeze","Rapid Casting II","Arcane Surge"])
        dark=next(g for g in d["gemLinks"] if g["skill"]=="Dark Effigy")
        self.assertIn("Overabundance II",dark["supports"])
        self.assertIn("Spirit 101",json.dumps(d["gemLinks"]))
        # Gemstones own menu (Jack corrections 2026-12-26: menu sendiri;
        # level req to USE the uncut gemstone ITEM, bukan nama tiap skill)
        self.assertNotIn("gemRequirements",d)
        req=k["gemWiki"]
        self.assertNotIn("skills",req); self.assertNotIn("supports",req)
        self.assertEqual(len(req["skill"]),20)
        self.assertEqual(len(req["spirit"]),17)
        self.assertEqual(len(req["support"]),5)
        r13=req["skill"][12]
        self.assertEqual(r13["item"],"Uncut Skill Gem (Level 13)")
        self.assertEqual((r13["charLevel"],r13["attr"],r13["dropArea"]),(52,92,53))
        self.assertEqual(req["skill"][19]["charLevel"],90)
        self.assertEqual(req["spirit"][0]["item"],"Uncut Spirit Gem (Level 4)")
        self.assertEqual(req["support"][4]["dropArea"],55)
        app=(ROOT/"assets/app.js").read_text(encoding="utf-8")
        self.assertIn('"gems","Gemstones',app)
        self.assertIn("Uncut Skill Gem (Level 1–20) — level required to use",app)
        self.assertIn("Uncut Spirit Gem (Level 4–20) — level required to use",app)
        self.assertIn("Uncut Support Gem (Level 1–5) — level required to use",app)
        self.assertNotIn("Support gems by skill",app)
        self.assertNotIn("gemRequirementsPanel",app)
        self.assertNotIn("5th Chaos Mastery",b["supports"])
        self.assertNotIn("Prolonged Duration I, Clarity I",b["supports"])
        self.assertNotIn("Intense Agony",ed["supports"])
        # Withering Presence present everywhere (Jack gap 2026-12-25)
        self.assertIn("Withering Presence", b["skills"])
        wp = next(g for g in d["gemLinks"] if g["skill"] == "Withering Presence")
        self.assertEqual(wp["supports"][:2],
                         ["Prolonged Duration II", "Clarity I"])
        self.assertNotIn("Mysticism I", wp["supports"])
        self.assertIn("Chaos Mastery", wp["supports"])
        self.assertIn("Withering Presence",
                      [s["skill"] for s in d["skillBar"]["slots"]])
        for needle in ("Act 5", "100 with Clarity I", "Convalescence",
                       "Withering Presence OFF", "Magnified Area CANNOT"):
            self.assertIn(needle, text)
        self.assertNotIn("Withering Presence OFF, Blasphemy", text)
        # Rending Staff affix gates (Jack gap 2026-12-25): no Withered
        # Magnitude on level-33 staff, suffix needs ilvl50+
        for needle in ("NO Withered Magnitude at 33", "ilvl50+",
                       "Decay inflicted ilvl45+", "Curse Magnitudes ilvl45+",
                       "ilvl36+ for +3"):
            self.assertIn(needle, text)
        self.assertNotIn("best +4/+5 + Wither magnitude", text)
        self.assertNotIn("cast speed > Wither magnitude", text)
        # every skill/support/gear row carries a real icon
        gi = k["gemIcons"]
        for g in d["gemLinks"]:
            self.assertTrue(g["iconUrl"].startswith("https://"), g["skill"])
            for s in g["supports"]:
                self.assertIn(s, gi, f"support icon {s}")
        for g in d["gearBySlot"]:
            self.assertTrue(g["iconUrl"].startswith("https://"), g["slot"])
        eg = d["endgameGearGuide"]
        self.assertEqual(len(eg["rows"]), 7)
        for r in eg["rows"]:
            self.assertTrue(r["iconUrl"].startswith("https://"), r["name"])
            for f in ("slot", "name", "req", "status", "minStats", "why", "downside", "price"):
                self.assertTrue(r[f], f"{r['slot']}:{f}")
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        # gear tables always render an icon (medallion fallback), never bare text
        self.assertIn('entryIcon({name:r.name,iconUrl:r.iconUrl', js)
        self.assertNotIn("r.iconUrl?entryIcon", js)
        # Gameplay Steps tab + early-level gameplay (Jack approved 2026-12-25)
        g = d["gameplaySteps"]
        self.assertEqual([p["id"] for p in g["play"]], ["pack", "rare", "boss"])
        self.assertEqual(len(g["play"][0]["steps"]), 6)
        self.assertEqual(len(g["play"][2]["steps"]), 8)
        gtext = json.dumps(g)
        for needle in ("SAME enemy", "Walk away immediately", "empty bank",
                       "6.5x faster", "under 30%", "Practice order",
                       "Chaos Bolt", "Unearth", "Mud Burrow", "Unleash",
                       "Swift Affliction I", "Chain I", "Chain II",
                       "Withering Presence", "Bonestorm", "Burgeon I",
                       "Raw Destruction", "Geonor", "Temporal Chains",
                       "Trial 1", "Soulless Form", "Jamanra", "Asala",
                       "item level 36+", "Atziri", "Lesser Jeweller",
                       "No Herald", "mana flask"):
            self.assertIn(needle, gtext)
        self.assertEqual([e["band"] for e in g["early"]],
                         ["Levels 1-2", "Levels 3-5", "Levels 6-15",
                          "Levels 16-21", "Levels 22-30", "Levels 31-33",
                          "Levels 34-40", "Maps"])
        for e in g["early"]:
            self.assertTrue(e["press"], e["band"])
            self.assertTrue(e["skills"], e["band"])
        # leveling summary no longer contradicts Act 1-2 research
        self.assertNotIn("L1 Contagion;", json.dumps(d["leveling"]))
        self.assertIn("Act 3 at 60 Spirit", json.dumps(d["leveling"]))
        self.assertIn("gameplayPanel", js)
        self.assertIn('d.gameplaySteps?["Gameplay"]', js)
        # Soul Bank + Oro + Shadow Solo Leveling (Jack chose 2026-12-26) carry tab data
        with_gameplay = {x["id"] for x in k["builds"]
                         if "gameplaySteps" in x.get("detail", {})}
        self.assertEqual(with_gameplay, {"soul-bank-lich", "oro-fire-eviscerate", "shadow-solo-leveling-assassin", "poisonburst-pathfinder", "plague-bank-pathfinder", "knife-cyclone-infiltrator", "eviscerate-master-at-arms", "totik-eternal-guard-lich", "benevolence-chaos-executioner", "gemling-cold-eviscerate", "twin-messer-executioner", "chayula-shield-executioner", "decay-stacking-acolyte"})



class TestOroFireEviscerate(unittest.TestCase):
    """Build #26 Oro fire Eviscerate (Jack approved 2026-12-25); #21 kept."""

    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        cls.builds = {b["id"]: b for b in cls.k["builds"]}

    def test_oro_build_26_and_physical_21_kept(self):
        self.assertEqual(len(self.k["builds"]), 35)
        self.assertIn("oro-fire-eviscerate", self.builds)
        self.assertIn("eviscerate-master-at-arms", self.builds)
        oro = self.builds["oro-fire-eviscerate"]
        self.assertEqual((oro["class"], oro["ascendancy"]), ("Duelist", "Master at Arms"))
        text = json.dumps(oro)
        for needle in ("62 Str / 44 Dex", "1,200", "80% fire", "NOT GPU-light",
                       "GTX 1660 SUPER", "1.4 Divine", "0.07 Divine",
                       "Sand of the Dunes", "Abundance", "Manifold Master",
                       "Vaal Artefacts", "130 Str / 92 Dex", "level 50",
                       "2026-12-21", "build #21", "dodge-roll"):
            self.assertIn(needle, text)
        # sibling cross-reference + stale icon gap fixed
        phys = json.dumps(self.builds["eviscerate-master-at-arms"])
        self.assertIn("build #26 Oro Fire Eviscerate", phys)
        self.assertNotIn("Eviscerate icon not yet", phys)

    def test_oro_supports_gear_tree_icons(self):
        oro = self.builds["oro-fire-eviscerate"]; d = oro["detail"]
        links = {g["skill"]: g for g in d["gemLinks"]}
        self.assertEqual(links["Eviscerate"]["supports"],
                         ["Elemental Armament II", "Fire Attunement", "Close Combat II",
                          "Heightened Charges", "Rageforged II"])
        all_supports = [s for g in d["gemLinks"] for s in g["supports"]]
        for banned in ("Brutality", "Brutality II", "Heft", "Elemental Focus"):
            self.assertNotIn(banned, all_supports)
        self.assertIn("Elemental Focus", json.dumps(d["gaps"] + d["gearProgression"]["warnings"])
                      + d["endgameGearGuide"]["skip"][1])
        gi = self.k["gemIcons"]
        for g in d["gemLinks"]:
            self.assertTrue(g["iconUrl"].startswith("https://"), g["skill"])
            for s in g["supports"]:
                self.assertIn(s, gi, f"support icon {s}")
        slots = [g["slot"] for g in d["gearBySlot"]]
        self.assertTrue(any(s.startswith("Boots") for s in slots))
        self.assertTrue(any(s.startswith("Ring 1") for s in slots))
        self.assertTrue(any(s.startswith("Ring 2") for s in slots))
        for g in d["gearBySlot"]:
            self.assertTrue(g["iconUrl"].startswith("https://"), g["slot"])
        ta = d["treeAllocation"]
        self.assertEqual((ta["points"], len(ta["nodeIds"])), (123, 123))
        self.assertEqual(ta["corePoints"], len(ta["coreNodeIds"]))
        self.assertEqual(ta["ascendancyPoints"], 8)
        # Gameplay steps tab like Soul Bank (Jack approved 2026-12-25)
        g = d["gameplaySteps"]
        self.assertEqual([p["id"] for p in g["play"]], ["pack", "rare", "boss"])
        self.assertEqual([e["band"] for e in g["early"]],
                         ["Levels 1-22", "Levels 22-41", "Levels 41-54",
                          "Levels 50-54", "Level 54", "Levels 54-65", "Levels 65+"])
        gtext = json.dumps(g)
        for needle in ("3 Sacrificial Flames", "12-second", "1 Frenzy Charge every second",
                       "dodge-roll to END", "Sandblast (E) FIRST", "before the cries",
                       "Ancestral Cry", "49% of damage as extra fire", "Echoing Strikes",
                       "400 fire damage per Flame", "1,200/press", "240/press",
                       "120 life/second", "80% cap is a gate", "BEFORE any Infernal Step",
                       "Blood of the Arena -> Sand of the Dunes", "Skip Brutality",
                       "Skip Elemental Focus", "GTX 1660 SUPER", "Dynamic Culling",
                       "current level/gear/ascendancy unconfirmed", "62 Str / 44 Dex",
                       "130 Str / 92 Dex", "NOT GPU-light"):
            self.assertIn(needle, gtext)
        # every gameplay skill exists in gem links + icon set, no new skills
        link_skills = {x["skill"] for x in d["gemLinks"]}
        named = {s for p in g["play"] for s in p["skills"]} | \
                {s for e in g["early"] for s in e["skills"]}
        self.assertTrue(named <= link_skills, named - link_skills)
        for name in named:
            self.assertIn(name, gi, f"gameplay icon {name}")
        for e in g["early"]:
            self.assertTrue(e["press"], e["band"])
            self.assertTrue(e["skills"], e["band"])
        order = " ".join(d["ascendancyOrder"])
        for needle in ("Sand of the Dunes", "Abundance", "Manifold Master", "Vaal Artefacts"):
            self.assertIn(needle, order)


class TestIconTooltips(unittest.TestCase):
    """Jack 2026-12-25: hover/tap/focus tooltip (name + detail) on all icons."""

    def test_tooltip_system_and_surfaces(self):
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        css = (ROOT / "assets/styles.css").read_text(encoding="utf-8")
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        # one reusable system: data-tip stamps + single element + delegation
        for needle in ("function makeTip", "function tipLookup", "function tipAttrs",
                       "function wireIconTooltips", "icon-tooltip",
                       'closest("[data-tip]")', "wireIconTooltips(); wireGearDoll(); iconTipHide();"):
            self.assertIn(needle, js)
        # interaction modes: hover delay, touch tap toggle, focus, Esc, close
        for needle in ('"mouseover"', '"mouseout"', '"focusin"', '"focusout"',
                       '"click"', '"Escape"', "iconTipPinned", "hover: none",
                       "aria-describedby", 'data-tip-mode="hover"'):
            self.assertIn(needle, js)
        # viewport clamp/flip + pointer-events none + theme
        for needle in ("window.innerWidth-w-pad", "window.innerHeight-h-pad",
                       "below", ".icon-tooltip{position:fixed",
                       "pointer-events:none", "[data-tip]:focus-visible"):
            self.assertIn(needle, js + css)
        # every icon renderer stamps a tooltip; no native title= left in app
        self.assertIn("const attrs = tipAttrs(e.name", js)          # entryIcon
        self.assertIn("const gemIcon = (name,cls=", js)
        self.assertIn('kind:"Skill slot · "+key', js)              # skill bar HUD
        self.assertIn('kind:"Support gem"', js)                    # sockets
        self.assertIn("Empty support socket", js)
        self.assertIn("const attrs=tipAttrs(i.name,{entry:i})", js)  # item art
        self.assertIn("{name:b.name,entry:b}", js)                  # bosses
        self.assertIn("{name:m.name,entry:m}", js)                  # mechanics
        self.assertNotIn(' title="', js)
        self.assertIn("data-tip=", html)                           # brand mark
        # content resolved from existing data sections, not invented
        for needle in ("D.skills", "D.items", "D.crafting", "D.bosses",
                       "D.mechanics", "supportUse", "skillUse"):
            self.assertIn(needle, js)


class TestServer(unittest.TestCase):
    def test_api_smoke(self):
        import server as srv
        from http.server import ThreadingHTTPServer
        httpd = ThreadingHTTPServer(("127.0.0.1", 0), srv.Handler)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/stats", timeout=5) as r:
                data = json.loads(r.read())
            self.assertEqual(data["classes"], 10)
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5) as r:
                self.assertIn(b"PoE 2 Research", r.read())
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/outdated", timeout=5) as r:
                self.assertIn("issues", json.loads(r.read()))
        finally:
            httpd.shutdown()


class TestBatchAB(unittest.TestCase):
    """Batch A+B systems audit 2026-12-24 (poe2-systems-research-2026-12-24.md)."""
    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        cls.raw = json.dumps(cls.k)

    def test_a1_sacred_flow(self):
        self.assertNotIn("Sacred Flow 15-20", self.raw)
        self.assertNotIn("NOT +40", self.raw)
        self.assertIn("Sacred Flow +40", self.raw)
        self.assertIn("Prospero's Coin", self.raw)

    def test_a2_block_evasion(self):
        mech = {m["name"]: m for m in self.k["mechanics"]}
        self.assertIn("all directions", mech["Block"]["detail"])
        self.assertIn("red-flash", mech["Evasion / Deflection"]["detail"])

    def test_a3_a4_a5(self):
        self.assertIn("Respecable in 1.0", json.dumps(self.k["beginnerPath"]))
        self.assertNotIn("reported permanent", json.dumps(self.k["beginnerPath"]))
        self.assertIn("spread Poison to 3-5", self.raw)
        self.assertIn("1,667.6", self.raw)  # Soul Extraction combined
        self.assertNotIn("Mektul unlocks", self.raw)
        craft = {c["name"] for c in self.k["crafting"]}
        self.assertTrue({"Orb of Alchemy", "Orb of Annulment", "Vaal Orb"} <= craft)

    def test_a6_keystones_points(self):
        names = [n["name"] for n in self.k["passiveTreeAtlas"]["nodes"]]
        self.assertNotIn("Dance with Death", names)
        for ks in ("Emergency Aid", "Trarthan Ingenuity", "Arcane Archery",
                   "Withering Disintegration", "Indomitable Will", "Embrace the Night"):
            self.assertIn(ks, names)
        self.assertIn("123", self.raw)
        self.assertIn("125", self.raw)
        app = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        self.assertIn("Tree data", app)

    def test_a7_a8(self):
        bosses = {b["name"] for b in self.k["bosses"]}
        for b in ("Kulemak", "Bodach", "Tangmazu", "Aberration", "Sevira"):
            self.assertIn(b, bosses)
        self.assertTrue(any("Atziri" in b for b in bosses))
        self.assertIn("ilvl 55", self.raw)
        self.assertIn("ilvl 78", self.raw)
        self.assertIn("Runeforged: level 55, 97 Dex", self.raw)

    def test_b_sections(self):
        mech = {m["name"] for m in self.k["mechanics"]}
        for m in ("Damage Math: Increased vs More", "Penetration, Exposure & Curses",
                  "Accuracy", "Hit vs Damage over Time", "Decay", "Guard & Ward",
                  "Life, Mana & Resources", "Gem System", "Weapon-Set Locking",
                  "Trials & Ascendancy Points", "Respec & Refund Costs",
                  "Item Levels & Affix Breakpoints"):
            self.assertIn(m, mech)
        skills = {s["name"] for s in self.k["skills"]}
        self.assertTrue({"Soulrend", "Cobra Lash", "Herald of Plague", "Toxic Residue"} <= skills)
        self.assertIn("23.1%", self.raw)  # poe.ninja snapshot dated
        self.assertIn("Abyssal Lich", self.raw)
        sb = next(b for b in self.k["builds"] if b["id"] == "soul-bank-lich")
        self.assertIn("473/s", json.dumps(sb["detail"]["gaps"]))


class TestClassVariantPassives(unittest.TestCase):
    """2026-12-25 audit: targets/text use in-game variant names per class."""
    @classmethod
    def setUpClass(cls):
        cls.k = engine.load_knowledge()
        cls.builds = {b["id"]: b for b in cls.k["builds"]}

    def targets(self, bid):
        return {t["id"]: t["name"]
                for t in self.builds[bid]["detail"]["treeAllocation"]["targets"]}

    def test_variant_target_names(self):
        self.assertEqual(self.targets("ed-contagion-lich")[51184], "Raw Destruction")
        self.assertEqual(self.targets("ed-contagion-lich")[64046], "Entropy")
        self.assertEqual(self.targets("minion-infernalist")[3823], "Power of the Dead")
        self.assertEqual(self.targets("minion-infernalist")[51184], "Raw Destruction")
        self.assertEqual(self.targets("cyclone-master-at-arms")[56910], "Untouchable")
        self.assertEqual(self.targets("cyclone-master-at-arms")[44836], "Effortless Grace")
        self.assertEqual(self.targets("cyclone-master-at-arms")[44605], "Guts and Glory")
        self.assertEqual(self.targets("ci-dagger-assassin-topzkung")[34168], "Assassinate")
        self.assertEqual(self.targets("totem-shaman")[28950], "Bastion of the Forest")
        self.assertEqual(self.targets("soul-bank-lich")[64046], "Entropy")
        self.assertEqual(self.targets("soul-bank-lich")[51184], "Raw Destruction")
        # generic names stay correct for Mercenary/Sorceress
        self.assertEqual(self.targets("crossbow-tactician")[56910], "Battle-hardened")
        self.assertEqual(self.targets("ice-nova-stormweaver")[51184], "Raw Power")

    def test_variant_allocations(self):
        ed = self.builds["ed-contagion-lich"]["detail"]["treeAllocation"]
        self.assertIn(64046, ed["nodeIds"])
        self.assertIn(64046, ed["stages"]["leveling"])
        self.assertEqual(ed["points"], 110)
        mi = self.builds["minion-infernalist"]["detail"]["treeAllocation"]
        self.assertIn(51184, mi["nodeIds"])
        self.assertEqual(mi["points"], 109)
        cy = self.builds["cyclone-master-at-arms"]["detail"]["treeAllocation"]
        self.assertIn(44605, cy["nodeIds"])
        self.assertEqual(cy["points"], 123)
        sb = self.builds["soul-bank-lich"]["detail"]["treeAllocation"]
        self.assertIn(64046, sb["nodeIds"])
        self.assertNotIn(17973, sb["nodeIds"])  # Living Death, minion-only

    def test_no_stale_generic_text(self):
        for bid, bad in [("ed-contagion-lich", "Raw Power"),
                         ("minion-infernalist", "Elemental Force"),
                         ("cyclone-master-at-arms", "Battle-hardened"),
                         ("ci-dagger-assassin-topzkung", "Crashing Wave"),
                         ("totem-shaman", "Devoted Protector"),
                         ("soul-bank-lich", "Principal Infusion"),
                         ("soul-bank-lich", "planner name Rapid Recharge")]:
            self.assertNotIn(bad, json.dumps(self.builds[bid]["detail"]), bid)


class TestShadowSoloLeveling(unittest.TestCase):
    """Build #27 Shadow Solo Leveling Assassin (Jack chose 2026-12-26
    instead of Poisonburst Pathfinder); CI snapshot kept separate."""

    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        cls.builds = {b["id"]: b for b in cls.k["builds"]}

    def test_shadow_build_27_and_ci_snapshot_kept(self):
        self.assertEqual(len(self.k["builds"]), 35)
        self.assertEqual(self.k["builds"][-7]["id"], "knife-cyclone-infiltrator")
        self.assertEqual(self.k["builds"][-8]["id"], "plague-bank-pathfinder")
        self.assertEqual(self.k["builds"][-9]["id"], "shadow-solo-leveling-assassin")
        self.assertIn("ci-dagger-assassin-topzkung", self.builds)
        sh = self.builds["shadow-solo-leveling-assassin"]
        self.assertEqual((sh["class"], sh["ascendancy"]), ("Shadow", "Assassin"))
        self.assertEqual(sh["mainSkill"], "Blade of Night")
        text = json.dumps(sh)
        for needle in ("Eclipse", "level 52", "100 Glory", "60% more",
                       "Coward's Legacy", "req 40", "GTX 1660 SUPER",
                       "Poisonburst", "Soul Bank Lich", "TopzKung_",
                       "First Blood", "Dark Fortune", "Phantom Kris",
                       "197", "374", "derived"):
            self.assertIn(needle, text)
        # CI snapshot cross-links the leveling guide, facts preserved
        ci = self.builds["ci-dagger-assassin-topzkung"]
        self.assertIn("Shadow Solo Leveling", ci["summary"])
        self.assertIn("945k", ci["summary"])

    def test_shadow_supports_gear_tree_icons(self):
        sh = self.builds["shadow-solo-leveling-assassin"]; d = sh["detail"]
        links = {g["skill"]: g for g in d["gemLinks"]}
        self.assertEqual(links["Blade of Night"]["supports"],
                         ["Rapid Attacks II", "Close Combat II", "Brutality II",
                          "Inner Rage", "Momentum"])
        self.assertIn("Conceal", links["Shroud"]["supports"])
        self.assertIn("Bloodstalker", links)
        self.assertIn("Eclipse", links)
        gi = self.k["gemIcons"]
        for g in d["gemLinks"]:
            self.assertTrue(g["iconUrl"].startswith("https://"), g["skill"])
            for s in g["supports"]:
                self.assertIn(s, gi, f"support icon {s}")
        # Shroud icon fixed (was Shrouded Vest art)
        self.assertIn("Shroud_inventory_icon", gi["Shroud"]["iconUrl"])
        for g in d["gearBySlot"]:
            self.assertTrue(g["iconUrl"].startswith("https://"), g["slot"])
        ta = d["treeAllocation"]
        self.assertEqual((ta["points"], len(ta["nodeIds"])), (123, 123))
        self.assertEqual(ta["corePoints"], len(ta["coreNodeIds"]))
        self.assertEqual(ta["ascendancyPoints"], 8)
        self.assertEqual({t["name"] for t in ta["ascendancyTargets"]},
                         {"First Blood", "Prospero's Blade",
                          "Dark Fortune", "Reaper's Touch"})
        # hybrid tree: no CI keystone target
        self.assertNotIn("Chaos Inoculation",
                         [t["name"] for t in ta["targets"]])
        self.assertIn("gameplaySteps", d)
        self.assertIn("stepByStepGuide", d)
        self.assertIn("endgameGearGuide", d)
        # Top Shadow upgrade 2026-12-27: pivot today, Gas rejected GPU/bow
        self.assertEqual(len(d["endgameGearGuide"]["rows"]), 12)
        text = json.dumps(sh)
        for needle in ("Jack pivot today", "Gas Arrow", "47.7", "60.8",
                       "one to two Blade of Night", "Close Combat II",
                       "area 55"):
            self.assertIn(needle, text)


class TestPoisonburstPathfinder(unittest.TestCase):
    """Poisonburst Pathfinder upgraded partial -> full guide 2026-12-26
    (Jack: high research, make best); Shadow #27 preserved."""

    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        cls.builds = {b["id"]: b for b in cls.k["builds"]}

    def test_poisonburst_full_guide_and_shadow_kept(self):
        self.assertEqual(len(self.k["builds"]), 35)
        self.assertIn("shadow-solo-leveling-assassin", self.builds)
        pf = self.builds["poisonburst-pathfinder"]
        self.assertEqual((pf["class"], pf["ascendancy"]), ("Ranger", "Pathfinder"))
        self.assertEqual(pf["mainSkill"], "Poisonburst Arrow")
        self.assertEqual(pf["detail"]["basis"], "sourced")
        text = json.dumps(pf)
        for needle in ("50% less poison duration", "40% less movement",
                       "3-5 enemies", "Deadly Poison II", "area 45",
                       "Slivertongue", "req 39", "GTX 1660 SUPER",
                       "Path Seeker", "Acidic Concoction",
                       "Sustainable Practices", "630k", "derived",
                       "Toxic Residue", "mana"):
            self.assertIn(needle, text)
        # stale guide numbers must not return as fact
        self.assertNotIn("35% less poison duration (", text)

    def test_poisonburst_supports_gear_tree_icons(self):
        pf = self.builds["poisonburst-pathfinder"]; d = pf["detail"]
        links = {g["skill"]: g for g in d["gemLinks"]}
        self.assertEqual(links["Poisonburst Arrow"]["supports"],
                         ["Deadly Poison II", "Bursting Plague",
                          "Escalating Poison", "Fork", "Heft"])
        self.assertIn("Arakaali's Lust", links["Toxic Growth"]["supports"])
        self.assertIn("Persistent Ground II", links["Gas Arrow"]["supports"])
        gi = self.k["gemIcons"]
        for g in d["gemLinks"]:
            self.assertTrue(g["iconUrl"].startswith("https://"), g["skill"])
            for s in g["supports"]:
                self.assertIn(s, gi, f"support icon {s}")
        for g in d["gearBySlot"]:
            self.assertTrue(g["iconUrl"].startswith("https://"), g["slot"])
        self.assertEqual(len(d["gearBySlot"]), 12)
        ta = d["treeAllocation"]
        self.assertEqual((ta["points"], len(ta["nodeIds"])), (123, 123))
        self.assertEqual(ta["corePoints"], len(ta["coreNodeIds"]))
        self.assertEqual(ta["ascendancyPoints"], 8)
        self.assertEqual({t["name"] for t in ta["ascendancyTargets"]},
                         {"Overwhelming Toxicity", "Relentless Pursuit",
                          "Running Assault", "Path Seeker"})
        for key in ("gameplaySteps", "stepByStepGuide", "gearProgression",
                    "endgameGearGuide"):
            self.assertIn(key, d)


if __name__ == "__main__":
    unittest.main()


class TestPlagueBankPathfinder(unittest.TestCase):
    """Build #28 Plague Bank Pathfinder — ORIGINAL twist (Jack tapped
    'Make an original twist version too' 2026-12-26). Untested, labelled."""

    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        cls.builds = {b["id"]: b for b in cls.k["builds"]}

    def test_original_untested_and_meta_kept(self):
        self.assertEqual(len(self.k["builds"]), 35)
        pb = self.builds["plague-bank-pathfinder"]
        self.assertEqual((pb["class"], pb["ascendancy"]), ("Ranger", "Pathfinder"))
        self.assertEqual(pb["detail"]["basis"], "original-derived")
        self.assertEqual(pb["kind"], "ai-analysis")
        text = json.dumps(pb)
        for needle in ("ORIGINAL", "UNTESTED", "22,886", "Toxic Residue",
                       "Acidic Concoction", "5 mana flask charges",
                       "TEST PLAN", "FALLBACK", "GTX 1660 SUPER",
                       "Herald of Plague", "Mobility", "Magnified Area II",
                       "FAST-CLEAR", "derived"):
            self.assertIn(needle, text)
        # fast-clear revision: Herald toggle in, Bursting explosions still out
        links = {g["skill"]: g for g in pb["detail"]["gemLinks"]}
        self.assertIn("Herald of Plague", links)
        self.assertNotIn("Bursting Plague",
                         links["Poisonburst Arrow"]["supports"])
        # cross-linked both ways with meta
        meta = self.builds["poisonburst-pathfinder"]
        self.assertIn("plague-bank-pathfinder", meta["summary"])
        self.assertIn("poisonburst-pathfinder", text)

    def test_supports_gear_tree_icons(self):
        pb = self.builds["plague-bank-pathfinder"]; d = pb["detail"]
        links = {g["skill"]: g for g in d["gemLinks"]}
        self.assertEqual(links["Poisonburst Arrow"]["supports"],
                         ["Deadly Poison II", "Escalating Poison",
                          "Magnified Area II", "Fork", "Mobility"])
        self.assertIn("Toxic Residue", links["Acidic Concoction"]["supports"])
        gi = self.k["gemIcons"]
        for g in d["gemLinks"]:
            self.assertTrue(g["iconUrl"].startswith("https://"), g["skill"])
            for s in g["supports"]:
                self.assertIn(s, gi, f"support icon {s}")
        self.assertEqual(len(d["gearBySlot"]), 12)
        for g in d["gearBySlot"]:
            self.assertTrue(g["iconUrl"].startswith("https://"), g["slot"])
        ta = d["treeAllocation"]
        self.assertEqual((ta["points"], len(ta["nodeIds"])), (123, 123))
        self.assertEqual(ta["corePoints"], len(ta["coreNodeIds"]))
        self.assertEqual(ta["ascendancyPoints"], 8)
        self.assertEqual({t["name"] for t in ta["ascendancyTargets"]},
                         {"Overwhelming Toxicity", "Relentless Pursuit",
                          "Brew Concoction", "Running Assault"})
        self.assertNotIn("Agonising Calamity",
                         [t["name"] for t in ta["targets"]])
        for key in ("gameplaySteps", "stepByStepGuide", "gearProgression",
                    "endgameGearGuide", "skillBar", "gemPickOrder"):
            self.assertIn(key, d)


class TestThunderMeteorExcluded(unittest.TestCase):
    """Thunder Meteor Gemling rejected by Jack ('jelek' 2026-12-27) and
    excluded from site data/push; tool script + poster stay local only."""

    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        cls.builds = {b["id"]: b for b in cls.k["builds"]}

    def test_thunder_absent_knife_is_29(self):
        self.assertEqual(len(self.k["builds"]), 35)
        self.assertNotIn("thunder-meteor-gemling", self.builds)
        self.assertEqual(self.k["builds"][-7]["id"], "knife-cyclone-infiltrator")
        self.assertNotIn("thunder-meteor-gemling",
                         self.builds["oil-grenade-gemling"]["summary"])
        self.assertNotIn("thunder-meteor-gemling",
                         self.builds["slam-titan"]["summary"])
        self.assertIn("30 builds", self.k["meta"]["detailResearch"])
        self.assertIn("4 original-derived", self.k["meta"]["detailResearch"])
        self.assertIn("Knife Cyclone Infiltrator #29",
                      self.k["meta"]["detailResearch"])


class TestKnifeCycloneInfiltrator(unittest.TestCase):
    """Build #29 original Shadow (Jack 2026-12-27, Thunder Meteor jelek)."""
    @classmethod
    def setUpClass(cls):
        cls.k=json.loads((ROOT/"data/knowledge.json").read_text(encoding="utf-8"))
        cls.builds={b["id"]:b for b in cls.k["builds"]}
    def test_knife_cyclone_29_simple_original(self):
        self.assertEqual(len(self.k["builds"]),35)
        self.assertEqual(self.k["builds"][-7]["id"],"knife-cyclone-infiltrator")
        b=self.builds["knife-cyclone-infiltrator"]; d=b["detail"]
        self.assertEqual((b["class"],b["ascendancy"],b["mainSkill"]),("Shadow","Infiltrator","Whirling Blades"))
        text=json.dumps(b)
        for needle in ("SPIN-STAB-SHROUD","fast map 9","fast boss 8","relax 9","GPU-safe 6","UNTESTED","NO Blade Vortex","NO Eclipse","Maligaro","90 Spirit","GTX 1660 SUPER"):
            self.assertIn(needle,text)
        links={g["skill"]:g for g in d["gemLinks"]}
        self.assertEqual(links["Whirling Blades"]["supports"],["Ricochet II","Fork","Brutality II","Rapid Attacks II","Retreat II"])
        self.assertIn("Excision",links["Viper Strike"]["supports"])
        self.assertNotIn("Eclipse",links); self.assertNotIn("Blade Vortex",links)
        ta=d["treeAllocation"]
        self.assertEqual((ta["points"],len(ta["nodeIds"]),ta["ascendancyPoints"]),(123,123,8))
        self.assertEqual(ta["corePoints"],len(ta["coreNodeIds"]))
        self.assertEqual({t["name"] for t in ta["ascendancyTargets"]},{"Target: Maligaro's Workshop","Expert Planning","Stolen Sight","Perfect Crime"})
        self.assertIn("gameplaySteps",d); self.assertIn("endgameGearGuide",d)
        self.assertEqual(len(d["gearBySlot"]),12); self.assertEqual(len(d["gemPickOrder"]),18)
    def test_knife_gear_market_search_numbers_full_detail(self):
        # Jack 2026-12-27: dagger ladder had no stat recommend, cannot search
        # market; all gear slots need stats, more detail, do not abbreviate.
        b=self.builds["knife-cyclone-infiltrator"]; d=b["detail"]
        gear_text=json.dumps({"gear":b["gear"],"gearBySlot":d["gearBySlot"],
            "gearProgression":d["gearProgression"],
            "endgameGearGuide":d["endgameGearGuide"],
            "keyUniques":d["keyUniques"],"budgetUpgrades":d["budgetUpgrades"]})
        for base in ("Glass Shank","Crone Knife","Simple Dagger","Skinning Knife",
                     "Engraved Knife","Obsidian Dagger","Mail Breaker","Phantom Kris",
                     "Cinquedea","Belmund's Bane","Honed Dagger","Spectral Kris",
                     "Ornate Knife","Grinning Mask","Assassin Garb","Secured Wraps",
                     "Daggerfoot Shoes","Jade Amulet","Plate Belt","Emerald",
                     "Ultimate Life Flask","Thawing Charm"):
            self.assertIn(base,gear_text)
        for needle in ("Market search wording","Minimum endgame","Good endgame",
                       "Best endgame","300 Physical Damage per Second",
                       "35% increased Movement Speed",
                       "Leech at least 7% of Physical Attack Damage as Life",
                       "Leech at least 6% of Physical Attack Damage as Mana",
                       "+2 to Level of all Melee Skills",
                       "+3 to Level of all Melee Skills",
                       "135% total resistance","Skip Imperial Greathelm",
                       "Skip Commander Gauntlets"):
            self.assertIn(needle,gear_text)
        ladder=d["gearProgression"]["stages"][0]["rows"]
        self.assertEqual(len(ladder),13)
        self.assertEqual(len(d["gearProgression"]["stages"]),5)
        for stage in d["gearProgression"]["stages"][1:]:
            self.assertEqual(len(stage["rows"]),11)
        self.assertEqual(len(d["endgameGearGuide"]["rows"]),12)
        def _vals(o):
            if isinstance(o,str): yield o
            elif isinstance(o,dict):
                for v in o.values(): yield from _vals(v)
            elif isinstance(o,list):
                for v in o: yield from _vals(v)
        gear_values=" ".join(_vals(json.loads(gear_text)))
        for abbr in (r"\bphys\b",r"\bcrit\b",r"\bAS\b",r"\bMS\b",r"\bES\b",
                     r"\bres\b",r"\bilvl\b",r"\bpDPS\b",r"\breq\b",r"\bmods\b"):
            self.assertIsNone(re.search(abbr,gear_values))


class TestGearIconsAllBuilds(unittest.TestCase):
    """Jack 2026-12-27: Solar Furnace gear had no images; check others too."""
    @classmethod
    def setUpClass(cls):
        cls.k = engine.load_knowledge()

    def test_every_build_gear_row_has_icon(self):
        total = 0
        for b in self.k["builds"]:
            d = b.get("detail") or {}
            rows = list(d.get("gearBySlot") or [])
            gp = d.get("gearProgression") or {}
            for st in gp.get("stages") or []:
                rows += st.get("rows") or []
            rows += (gp.get("resMax") or {}).get("rows") or []
            for key in ("endgameGearGuide", "socketGearGuide"):
                rows += (d.get(key) or {}).get("rows") or []
            self.assertTrue(rows, b["id"])
            for r in rows:
                total += 1
                self.assertTrue(str(r.get("iconUrl") or "").startswith("https://"),
                                f"{b['id']}:{r.get('slot')}:{r.get('name')}")
                self.assertTrue(r.get("iconSource"), f"{b['id']}:{r.get('name')}")
        self.assertGreaterEqual(total, 500)

    def test_no_build_reuses_one_icon_for_all_gear_slots(self):
        for b in self.k["builds"]:
            icons = [g.get("iconUrl") for g in (b.get("detail") or {}).get("gearBySlot") or []]
            if len(icons) > 3:
                self.assertGreater(len(set(icons)), 1, b["id"])

class TestDataChunksComplete(unittest.TestCase):
    """2026-12-27 live blank: index loaded data-30.js but push manifest
    stopped at data-29.js; live 404 truncated JSON, app never rendered.
    Every chunk index.html references must exist, be contiguous, parse as
    one JSON document, and match knowledge-*.part count."""
    def test_index_chunks_exist_contiguous_and_parse(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        nums = [int(n) for n in re.findall(r'src="assets/data-(\d+)\.js"', html)]
        self.assertTrue(nums)
        self.assertEqual(nums, list(range(1, max(nums) + 1)))
        for n in nums:
            self.assertTrue((ROOT / f"assets/data-{n}.js").exists(), f"data-{n}.js")
            self.assertTrue((ROOT / f"data/knowledge-{n}.part").exists(), f"knowledge-{n}.part")
        on_disk = sorted(int(p.stem.split("-")[1]) for p in (ROOT / "assets").glob("data-*.js"))
        self.assertEqual(on_disk, nums, "stale/missing data chunk on disk vs index.html")
        parts = sorted(int(p.stem.split("-")[1]) for p in (ROOT / "data").glob("knowledge-*.part"))
        self.assertEqual(parts, nums, "knowledge parts vs index.html chunks")
        # Reassemble exactly as browser does: push strings, join, JSON.parse
        import subprocess
        script = ("global.window=globalThis;"
                  + "".join(f"require('./assets/data-{n}.js');" for n in nums)
                  + "require('./assets/data.js');"
                  + "const d=window.POE2_DATA;"
                  + "if(!d.builds||d.builds.length<20)process.exit(2);"
                  + "console.log(d.builds.length)")
        out = subprocess.run(["node", "-e", script], cwd=ROOT,
                             capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertGreaterEqual(int(out.stdout.strip()), 20)


class TestEndgameGuides(unittest.TestCase):
    """2026-12-27: all endgame trees/content guides. Hub + 13 guides,
    each with checklist, sections, gaps and sources; nav + route wired."""
    EXPECTED = ["atlas-core-tree", "atlas-masters", "expedition-tree",
                "ritual-tree", "abyss-tree", "fate-of-vaal-tree",
                "breach-tree", "delirium-tree", "faction-castles",
                "pinnacle-bosses", "trials-ascendancy",
                "crafting-reforging-verisium", "farming-loot"]

    @classmethod
    def setUpClass(cls):
        cls.k = engine.load_knowledge()
        cls.e = cls.k["guideDetail"]["endgame"]
        cls.app = (ROOT / "assets/app.js").read_text(encoding="utf-8")

    def test_all_guides_present_in_order(self):
        self.assertEqual([g["id"] for g in self.e["guides"]], self.EXPECTED)

    def test_each_guide_complete(self):
        for g in self.e["guides"]:
            self.assertTrue(g["title"] and g["rank"] and g["intro"], g["id"])
            self.assertGreaterEqual(len(g["checklist"]), 3, g["id"])
            self.assertGreaterEqual(len(g["sections"]), 2, g["id"])
            self.assertTrue(g["gaps"], g["id"])
            self.assertTrue(g["sources"], g["id"])
            for s in g["sources"]:
                self.assertRegex(s["url"], r"^https://", g["id"])
            for sec in g["sections"]:
                self.assertTrue(sec["title"], g["id"])
                self.assertTrue(sec.get("list") or sec.get("ordered")
                                or sec.get("table") or sec.get("cards"),
                                f"{g['id']}: {sec['title']}")
                if sec.get("table"):
                    head = sec["table"]["head"]
                    for row in sec["table"]["rows"]:
                        self.assertEqual(len(row), len(head), g["id"])

    def test_nav_route_and_search_wired(self):
        self.assertIn('["endgame","Endgame Guides"', self.app)
        self.assertIn("views.endgame(decodeURIComponent(arg", self.app)
        self.assertIn("#/endgame/${esc(g.id)}", self.app)
        self.assertIn("#/mapping", self.app)

    def test_key_recommendations_present(self):
        text = json.dumps(self.e)
        for needle in ["Mighty Prey", "Stitch the Flesh", "Eons of Contamination",
                       "Double or Nothing", "Vile Treasures", "Reality Wound",
                       "Recurring Nightmares", "Maraketh", "Avatar of Evolution",
                       "Scouring Flame", "SELL"]:
            self.assertIn(needle, text)


class TestVisualEndgameTrees(unittest.TestCase):
    """2026-12-27: visual trees same shape as game. Exact coordinates and
    connections from client-derived Atlas.json 1.0.1.2.2; gold recommended
    path with cumulative point badges; masters 4x3 boards."""
    EXPECTED = {  # guideId: (nodes incl root, points)
        "atlas-core-tree": (81, 75), "expedition-tree": (25, 24),
        "ritual-tree": (37, 36), "abyss-tree": (36, 35),
        "fate-of-vaal-tree": (37, 36), "breach-tree": (33, 32),
        "delirium-tree": (32, 31)}

    @classmethod
    def setUpClass(cls):
        cls.k = engine.load_knowledge()
        cls.et = cls.k["guideDetail"]["endgameTrees"]
        cls.app = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        cls.css = (ROOT / "assets/styles.css").read_text(encoding="utf-8")

    def test_all_trees_exact_counts(self):
        self.assertEqual(self.et["version"], "1.0.1.2.2")
        self.assertEqual({t["guideId"]: (t["nodeCount"], t["points"])
                          for t in self.et["trees"]}, self.EXPECTED)
        self.assertEqual(sum(t["nodeCount"] for t in self.et["trees"]), 281)

    def test_nodes_edges_route_valid(self):
        for t in self.et["trees"]:
            hashes = {n["h"] for n in t["nodes"]}
            self.assertEqual(len(hashes), t["nodeCount"], t["id"])
            self.assertIn(t["root"], hashes, t["id"])
            for n in t["nodes"]:
                self.assertTrue(n["n"] and n["icon"].startswith("https://"),
                                (t["id"], n["h"]))
                self.assertIsInstance(n["x"], int, t["id"])
                self.assertIsInstance(n["y"], int, t["id"])
            for u, w in t["edges"]:
                self.assertIn(u, hashes, t["id"])
                self.assertIn(w, hashes, t["id"])
            pts = [r["points"] for r in t["route"]]
            self.assertEqual(pts, sorted(pts), t["id"])
            self.assertLessEqual(pts[-1], t["points"], t["id"])
            for r in t["route"]:
                self.assertIn(r["hash"], hashes, t["id"])

    def test_core_route_totals_match_guide(self):
        core = next(t for t in self.et["trees"]
                    if t["guideId"] == "atlas-core-tree")
        self.assertEqual(
            [(r["name"], r["points"]) for r in core["route"][:6]],
            [("Scattered Relics", 1), ("Eons of Contamination", 3),
             ("Eons of Domination", 6), ("Adaptive Biology", 8),
             ("Eons of Escalation", 10),
             ("Environment of the Exceptional", 15)])

    def test_masters_boards(self):
        self.assertEqual([m["id"] for m in self.et["masters"]],
                         ["hilda", "doryani", "jado"])
        for m in self.et["masters"]:
            self.assertEqual(len(m["rows"]), 4, m["id"])
            for row in m["rows"]:
                self.assertEqual(len(row), 3, m["id"])
            flat = [n for row in m["rows"] for n in row]
            for pick in m["picks"]:
                self.assertIn(pick, flat, m["id"])
        self.assertIn("Mighty Prey", self.et["masters"][0]["picks"])

    def test_real_icons_everywhere(self):
        # Jack 2026-12-27 "real icon": no letter fallback; every tree node
        # and every master passive carries a real game icon hotlink.
        nodes = [n for t in self.et["trees"] for n in t["nodes"]]
        self.assertEqual(len(nodes), 281)
        for n in nodes:
            self.assertIn("cdn.poe2db.tw/image/Art/2DArt/SkillIcons/",
                          n["icon"], n["n"])
        total = 0
        for m in self.et["masters"]:
            flat = [n for row in m["rows"] for n in row]
            self.assertEqual(sorted(m["icons"]), sorted(flat), m["id"])
            for name, url in m["icons"].items():
                self.assertIn("/AtlasMasters/", url, name)
                total += 1
        self.assertEqual(total, 36)
        self.assertEqual(
            self.et["masters"][0]["icons"]["Mighty Prey"],
            "https://cdn.poe2db.tw/image/Art/2DArt/SkillIcons/passives/"
            "AtlasMasters/HildaKeystone2.webp")
        self.assertNotIn("et-initial", self.app)
        self.assertNotIn("et-initial", self.css)
        self.assertIn("et-master-icon", self.app)

    def test_renderer_wired(self):
        for needle in ["endgameTreeHtml(g.id)", "wireEndgameTrees()",
                       "Visual tree — same shape as game",
                       "Visual boards — Hilda, Doryani, Jado"]:
            self.assertIn(needle, self.app)
        self.assertIn(".et-svg", self.css)
        self.assertIn(".et-master-node.pick", self.css)


class TestTotikEternalGuardLich(unittest.TestCase):
    """Build #30 Totik Eternal Guard Lich (Jack approved guide 2026-12-27, no push)."""
    @classmethod
    def setUpClass(cls):
        cls.k=json.loads((ROOT/"data/knowledge.json").read_text(encoding="utf-8"))
        cls.builds={b["id"]:b for b in cls.k["builds"]}
    def test_totik_30_simple_zero_button(self):
        self.assertEqual(len(self.k["builds"]),35)
        self.assertEqual(self.k["builds"][-6]["id"],"totik-eternal-guard-lich")
        b=self.builds["totik-eternal-guard-lich"]; d=b["detail"]
        self.assertEqual((b["class"],b["ascendancy"]),("Witch","Lich"))
        text=json.dumps(b)
        for needle in ("Eternal Guard","Gelid Zealot","Pain Offering once","379/395","25 Divine","Necromantic Conduit","Chaos Inoculation","Abandoned Prison","Spires of Deshar","Chain III","Melee Splash","GTX 1660 SUPER","derived","Dec 22"):
            self.assertIn(needle,text)
        links={g["skill"]:g for g in d["gemLinks"]}
        self.assertEqual(links["Bind Spectre — Eternal Guard"]["supports"],["Heft","Rage III","Chain III","Brutality II","Feeding Frenzy II"])
        self.assertTrue(all(g.get("iconUrl") for g in d["gemLinks"]))
        self.assertTrue(all(g.get("iconUrl") for g in d["gearBySlot"]))
        self.assertEqual(len(d["gearBySlot"]),12)
        ta=d["treeAllocation"]
        self.assertEqual((len(ta["nodeIds"]),len(ta["ascendancyNodeIds"])),(123,8))
        self.assertIn("Totik Eternal Guard Lich #30",self.k["meta"]["detailResearch"])


class TestGemlingColdEviscerate(unittest.TestCase):
    """Build #32 Gemling Cold Eviscerate (Jack approved 2026-12-29); Oil kept."""

    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        cls.builds = {b["id"]: b for b in cls.k["builds"]}

    def test_gemling_cold_build_32_and_oil_kept(self):
        self.assertEqual(len(self.k["builds"]), 35)
        self.assertEqual(self.k["builds"][31]["id"], "gemling-cold-eviscerate")
        self.assertEqual(self.k["builds"][32]["id"], "twin-messer-executioner")
        self.assertIn("oil-grenade-gemling", self.builds)
        b = self.builds["gemling-cold-eviscerate"]
        self.assertEqual((b["class"], b["ascendancy"]), ("Mercenary", "Gemling Legionnaire"))
        text = json.dumps(b)
        for needle in ("Agnar", "2.8-3.1 Divine", "NOT cheap", "Greentusk", "41 Strength / 41 Dexterity",
                       "86 Strength / 86 Dexterity", "Bolstering Implants", "Gem Studded",
                       "Tul", "43-47.5 Divine", "Cold Attunement", "Spirit 180",
                       "Herald of Ice", "GTX 1660 SUPER", "Medved",
                       "Belly of the Beast", "Knight Armour", "Dastard Armour",
                       "Closed Helm", "Soldier Helm", "Stone Charm", "Thawing Charm",
                       "Starting variant", "level 41", "Giant Blood", "42 Strength / 33 Dexterity",
                       "Blasphemy", "Infernal Cry", "Heart of the Well"):
            self.assertIn(needle, text)
        d = b["detail"]
        links = {g["skill"]: g for g in d["gemLinks"]}
        self.assertEqual(links["Eviscerate"]["supports"],
                         ["Defy II", "Elemental Armament II", "Rageforged II",
                          "Close Combat II", "Tul's Stillness"])
        self.assertNotIn("Cold Attunement", links["Eviscerate"]["supports"])
        self.assertIn("Cold Attunement", links["Herald of Ice"]["supports"])
        self.assertEqual(links["Engage"]["supports"],
                         ["Rapid Attacks II", "Ancestral Call II", "Charge Profusion II",
                          "Ancestral Advantage", "Rage III"])
        self.assertNotIn("2-button", text.lower())
        self.assertNotIn("two buttons", text.lower())
        ta = d["treeAllocation"]
        self.assertEqual((ta["class"], ta["ascendancyName"]), ("Mercenary", "Gemling Legionnaire"))
        self.assertEqual(ta["points"], 123)
        self.assertEqual(len(ta["ascendancyNodeIds"]), 8)
        self.assertTrue(all(g.get("iconUrl") for g in d["endgameGearGuide"]["rows"]))


class TestGearDollFeature(unittest.TestCase):
    """Equipment paper-doll + item hover tooltip (Jack 2026-12-29)."""

    @classmethod
    def setUpClass(cls):
        cls.app = (ROOT / "assets" / "app.js").read_text()
        cls.css = (ROOT / "assets" / "styles.css").read_text()
        cls.k = json.loads((ROOT / "data" / "knowledge.json").read_text())

    def test_doll_renderer_and_tooltip_present(self):
        for needle in ("function gearDoll(b)", "function gearItemTip",
                       "Stat needed", "eq-doll-card", "data-eq-tab",
                       "data-eq-set", "item-tooltip", "wireGearDoll",
                       "${gearDoll(b)}", "rarity-${tip.rarity}", "iconTipPin",
                       "tip-pinned", "data-tip-close", "Pinned ×",
                       "click or tap item to pin tooltip open",
                       "Exact real gear icon", "representative base icon"):
            self.assertIn(needle, self.app)
        for needle in (".eq-grid", ".eq-cell", ".item-tip-name",
                       "grid-template-areas"):
            self.assertIn(needle, self.css)

    def test_exact_gear_icon_dictionary(self):
        import re
        text = (ROOT / "assets" / "gear-icons.js").read_text()
        m = re.search(r"window\.GEAR_ICONS = (\{.*\});", text, re.S)
        self.assertIsNotNone(m)
        icons = json.loads(m.group(1))
        self.assertGreaterEqual(len(icons), 240)
        for name in ("Agnar", "Greentusk", "Belly of the Beast",
                     "Dastard Armour", "Blood Price", "Morior Invictus"):
            self.assertIn(name, icons)
        hosts = {u.split("/")[2] for u in icons.values()}
        self.assertLessEqual(hosts, {"www.poe2wiki.net", "cdn.poe2db.tw"})

    def test_all_builds_have_gear_rows_for_doll(self):
        self.assertEqual(len(self.k["builds"]), 35)
        for b in self.k["builds"]:
            self.assertTrue(b["detail"].get("gearBySlot"), b["id"])


class TestTwinMesserExecutioner(unittest.TestCase):
    """Build #33 Twin Messer (Jack decided 2027-01-01); no Commander/Benevolence/Agnar core."""
    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        cls.b = {x["id"]: x for x in cls.k["builds"]}["twin-messer-executioner"]
    def test_twin_messer_33(self):
        self.assertEqual(len(self.k["builds"]), 35)
        self.assertEqual(self.k["builds"][-3]["id"], "twin-messer-executioner")
        self.assertEqual((self.b["class"], self.b["ascendancy"]), ("Shadow", "Assassin"))
        d = self.b["detail"]; text = json.dumps(self.b)
        for needle in ("Messer", "78 Strength", "98 Dexterity", "Greentusk", "90 Spirit",
                       "Close Combat II", "Rageforged II", "Execute III", "Coward's Legacy",
                       "Prospero's Blade", "Reaper's Touch", "Soul Collector", "Elusive Shade",
                       "UNTESTED", "GTX 1660 SUPER", "Kopis", "Sabre", "Machete",
                       "1 Engage + 1 Eviscerate", "no Commander Sword, no Benevolence, no Agnar"):
            self.assertIn(needle, text)
        links = {g["skill"]: g["supports"] for g in d["gemLinks"]}
        self.assertEqual(links["Eviscerate"], ["Close Combat II","Heightened Charges","Momentum","Rageforged II","Heft","Vampirism"])
        self.assertEqual(links["Engage"], ["Charge Profusion II","Ancestral Call II","Ancestral Advantage","Rapid Attacks II","Rage III"])
        ta = d["treeAllocation"]
        self.assertEqual((ta["class"], ta["ascendancyName"], ta["points"], ta["ascendancyPoints"]), ("Shadow","Assassin",123,8))
        self.assertEqual(len(ta["nodeIds"]), 123); self.assertEqual(len(set(ta["nodeIds"])), 123)
        self.assertEqual(ta["ascendancyNodeIds"], [43404,1053,49159,12799,36460,29307,25344,11312])
        for name in ("Messer","Kopis","Sabre","Machete","Eviscerate","Engage","Greentusk","Herald of Ash","Ghost Dance","Wind Dancer"):
            self.assertIn(name, self.k["gemIcons"], name)


class TestChayulaShieldExecutioner(unittest.TestCase):
    """Build #34 Chayula Shield (Jack approved 2027-01-01); simple 2-button, fast ES recharge."""
    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        cls.b = {x["id"]: x for x in cls.k["builds"]}["chayula-shield-executioner"]
    def test_chayula_shield_34(self):
        self.assertEqual(len(self.k["builds"]), 35)
        self.assertEqual(self.k["builds"][-2]["id"], "chayula-shield-executioner")
        self.assertEqual(self.k["builds"][-3]["id"], "twin-messer-executioner")
        self.assertEqual((self.b["class"], self.b["ascendancy"]), ("Monk", "Acolyte of Chayula"))
        self.assertEqual((self.b["mapping"], self.b["bossing"]), (5, 5))
        d = self.b["detail"]; text = json.dumps(self.b)
        for needle in ("Herald of Chayula", "Archon of Chayula", "Sap of Nightmares", "Chayula's Gift",
                       "Convalescence", "90 Spirit", "faster start of Energy Shield Recharge",
                       "12.5%", "4,500-5,000", "Chaos Inoculation ONLY", "no physical shield",
                       "Close Combat II", "Chaos Attunement", "Withering Touch", "Execute III",
                       "Greentusk", "Original Sin", "GTX 1660 SUPER", "untested by Jack",
                       "1 Engage + 1 Eviscerate", "Tank 4/5", "locked until endgame Breach quest"):
            self.assertIn(needle, text)
        links = {g["skill"]: g["supports"] for g in d["gemLinks"]}
        self.assertEqual(links["Eviscerate"], ["Close Combat II","Heightened Charges","Chaos Attunement","Withering Touch","Rageforged II","Execute III"])
        self.assertEqual(links["Engage"], ["Charge Profusion II","Ancestral Call II","Rapid Attacks II","Rage III"])
        ta = d["treeAllocation"]
        self.assertEqual((ta["class"], ta["ascendancyName"], ta["points"], ta["ascendancyPoints"]), ("Monk","Acolyte of Chayula",123,8))
        self.assertEqual(len(ta["nodeIds"]), 123); self.assertEqual(len(set(ta["nodeIds"])), 123)
        self.assertEqual(ta["ascendancyNodeIds"], [32771,34817,24475,59759,60251,34567,36788,25781])


class TestDecayStackingAcolyte(unittest.TestCase):
    """Build #35 Decay Stacking (Jack ordered 2027-01-02) + audit fixes same day."""
    @classmethod
    def setUpClass(cls):
        cls.k = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
        cls.by_id = {x["id"]: x for x in cls.k["builds"]}
        cls.b = cls.by_id["decay-stacking-acolyte"]
    def test_decay_35_audit(self):
        self.assertEqual(len(self.k["builds"]), 35)
        self.assertEqual(self.k["builds"][-1]["id"], "decay-stacking-acolyte")
        self.assertEqual((self.b["class"], self.b["ascendancy"]), ("Monk", "Acolyte of Chayula"))
        d = self.b["detail"]; text = json.dumps(self.b)
        for needle in ("Winter's Bite", "6,000 or higher Energy Shield", "GTX 1660 SUPER",
                       "Sap of Nightmares is not taken", "essence-only suffix",
                       "Perfect Essence of Battle", "plus 20 Spirit",
                       "total 80 Spirit", "Chain III", "Durability II",
                       "Living Lightning reported broken", "Archon of Chayula",
                       "45 Strength, 90 Dexterity, 80 Intelligence",
                       "freeze only once per enemy", "Honed Dagger"):
            self.assertIn(needle, text)
        for banned in ("Leech on a ring works with Herald explosions",
                       "+2 to Level of all Attack Skills (prefix)"):
            self.assertNotIn(banned, text)
        links = {g["skill"]: g["supports"] for g in d["gemLinks"]}
        self.assertEqual(links["Blade Vortex"],
                         ["Rapid Attacks II", "Durability II", "Magnified Area II"])
        self.assertEqual(d["roadmapStageSkills"][0], "Glacial Cascade")
        self.assertEqual(d["roadmapStageSkills"][-1], "Whirling Blades")
        ta = d["treeAllocation"]
        self.assertEqual((ta["class"], ta["ascendancyName"], ta["points"],
                          ta["ascendancyPoints"]), ("Monk", "Acolyte of Chayula", 123, 8))
        self.assertEqual(len(set(ta["nodeIds"])), 123)
        for name in ("Herald of Chayula", "Into the Breach", "Longshot II",
                     "Deadly Herald", "Harmonic Remnants II", "Remnant Resonance",
                     "Dominus' Grasp", "Durability II"):
            self.assertIn("cdn.poe2db.tw", self.k["gemIcons"][name]["iconUrl"], name)
    def test_sibling_roadmap_stage_skills(self):
        shield = self.by_id["chayula-shield-executioner"]["detail"]
        self.assertEqual(shield["roadmapStageSkills"][:3], ["Sword Slash"] * 3)
        self.assertEqual(shield["roadmapStageSkills"][3:], ["Eviscerate"] * 5)
        chaos = self.by_id["chayula-chaos"]["detail"]
        self.assertEqual(chaos["roadmapStageSkills"], ["Poisonburst Arrow"] * 8)
        self.assertNotIn("use starting quarterstaff skill (Falling Thunder",
                         json.dumps(chaos))
