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
        self.assertEqual(sum(len(c["ascendancies"]) for c in self.k["classes"]), 26)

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
        self.assertGreaterEqual(len(self.k["sources"]), 13)
        for s in self.k["sources"]:
            self.assertRegex(s["url"], r"^https://")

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


class TestStaticSite(unittest.TestCase):
    def test_no_external_resources(self):
        for rel in ("index.html", "assets/styles.css", "assets/app.js"):
            text = (ROOT / rel).read_text(encoding="utf-8")
            # external links in <a href> are fine; loaded resources are not
            self.assertNotRegex(text, r'(?:src|href)\s*=\s*"https?://', rel)
            self.assertNotRegex(text, r"url\(\s*['\"]?https?://", rel)
            self.assertNotIn("@import", text, rel)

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


    def test_beginner_ui_wiring(self):
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        self.assertIn('["beginner","Beginner Path","compass"]', js)
        self.assertIn("f-beginner", js)
        self.assertIn("Beginner friendly", js)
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
        # no binary images / hotlinks anywhere in the frontend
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
        self.assertEqual(s["ascendancies"], 26)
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


if __name__ == "__main__":
    unittest.main()
