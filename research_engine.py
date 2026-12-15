#!/usr/bin/env python3
"""PoE 2 Research Engine — Python standard library only.

Crawls public seed/topic URLs respecting robots.txt and a rate-limit delay,
stores extracted text incrementally in SQLite (content-hash dedupe), tracks
sources/logs/errors, detects outdated knowledge, and exports assets/data.js
so the static site works offline and on GitHub Pages.

No login or paywall bypass: only public pages, honest User-Agent.
"""
import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_JSON = ROOT / "data" / "knowledge.json"
DATA_JS = ROOT / "assets" / "data.js"
DB_PATH = ROOT / "data" / "poe2.db"
USER_AGENT = "PoE2ResearchPlatform/1.0 (personal research tool; respects robots.txt)"
RATE_LIMIT_SECONDS = 2.0
MAX_BYTES = 1_500_000
STALE_DAYS = 14


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_knowledge(path=DATA_JSON):
    path = Path(path)
    if path.exists():
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    # Repo copy is split into parts (GitHub file-by-file push size limit).
    parts = sorted(path.parent.glob("knowledge-*.part"))
    if not parts:
        raise FileNotFoundError(path)
    return json.loads("".join(x.read_text(encoding="utf-8") for x in parts))


def connect(db_path=DB_PATH):
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS sources(
            url TEXT PRIMARY KEY, name TEXT, type TEXT, use_for TEXT,
            first_seen TEXT, last_checked TEXT, content_hash TEXT,
            status TEXT, title TEXT);
        CREATE TABLE IF NOT EXISTS pages(
            url TEXT PRIMARY KEY, title TEXT, text TEXT, links TEXT,
            content_hash TEXT, fetched_at TEXT);
        CREATE TABLE IF NOT EXISTS builds(
            id TEXT PRIMARY KEY, name TEXT, class TEXT, ascendancy TEXT,
            tier TEXT, version TEXT, confidence TEXT, verification TEXT);
        CREATE TABLE IF NOT EXISTS logs(
            id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT, level TEXT, message TEXT);
        CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);
        """
    )
    return conn


def log(conn, level, message):
    conn.execute("INSERT INTO logs(ts,level,message) VALUES(?,?,?)", (now_iso(), level, message))
    conn.commit()
    print(f"[{level}] {message}")


def init_db(db_path=DB_PATH, knowledge=None):
    knowledge = knowledge or load_knowledge()
    conn = connect(db_path)
    for s in knowledge.get("sources", []):
        conn.execute(
            "INSERT INTO sources(url,name,type,use_for,first_seen,status) VALUES(?,?,?,?,?,?) "
            "ON CONFLICT(url) DO UPDATE SET name=excluded.name,type=excluded.type,use_for=excluded.use_for",
            (s["url"], s.get("name", ""), s.get("type", ""), s.get("use", ""), now_iso(), "seed"),
        )
    for b in knowledge.get("builds", []):
        conn.execute(
            "INSERT INTO builds(id,name,class,ascendancy,tier,version,confidence,verification) "
            "VALUES(?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET name=excluded.name,"
            "class=excluded.class,ascendancy=excluded.ascendancy,tier=excluded.tier,"
            "version=excluded.version,confidence=excluded.confidence,verification=excluded.verification",
            (b["id"], b["name"], b["class"], b["ascendancy"], b["tier"], b["version"],
             b.get("confidence", ""), b.get("verification", "")),
        )
    conn.execute("INSERT INTO meta(key,value) VALUES('game_version',?) "
                 "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                 (knowledge["meta"]["gameVersion"],))
    conn.execute("INSERT INTO meta(key,value) VALUES('researched_at',?) "
                 "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                 (knowledge["meta"]["researchedAt"],))
    conn.commit()
    log(conn, "info", f"Database initialised: {len(knowledge.get('sources', []))} sources, "
                      f"{len(knowledge.get('builds', []))} builds")
    conn.close()
    return {"sources": len(knowledge.get("sources", [])), "builds": len(knowledge.get("builds", []))}


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self._in_title = False
        self._skip = 0
        self.parts = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self._skip += 1
        if tag == "title":
            self._in_title = True
        if tag == "a":
            href = dict(attrs).get("href", "")
            if href:
                self.links.append(href)

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self._skip:
            self._skip -= 1
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._skip:
            return
        text = data.strip()
        if not text:
            return
        if self._in_title:
            self.title += text
        else:
            self.parts.append(text)


_robots_cache = {}


def robots_allows(url):
    parsed = urllib.parse.urlparse(url)
    base = f"{parsed.scheme}://{parsed.netloc}"
    if base not in _robots_cache:
        rp = urllib.robotparser.RobotFileParser()
        rp.set_url(base + "/robots.txt")
        try:
            rp.read()
        except Exception:
            rp = None  # no robots.txt reachable -> allowed, still rate-limited
        _robots_cache[base] = rp
    rp = _robots_cache[base]
    return True if rp is None else rp.can_fetch(USER_AGENT, url)


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read(MAX_BYTES)
        charset = resp.headers.get_content_charset() or "utf-8"
    return raw.decode(charset, errors="replace")


def crawl(urls, db_path=DB_PATH, topic="", delay=RATE_LIMIT_SECONDS, max_pages=25):
    """Incremental crawl. Returns summary dict; failures are logged, never hidden."""
    conn = connect(db_path)
    summary = {"fetched": 0, "unchanged": 0, "blocked_robots": 0, "errors": 0, "skipped": 0}
    queue = list(dict.fromkeys(urls))[:max_pages]
    for i, url in enumerate(queue):
        if not re.match(r"^https?://", url):
            summary["skipped"] += 1
            log(conn, "warn", f"Skipped non-http URL: {url}")
            continue
        if not robots_allows(url):
            summary["blocked_robots"] += 1
            conn.execute("UPDATE sources SET status='robots-blocked',last_checked=? WHERE url=?",
                         (now_iso(), url))
            conn.commit()
            log(conn, "warn", f"robots.txt disallows: {url}")
            continue
        try:
            html = fetch(url)
        except Exception as exc:  # network, HTTP, TLS — recorded honestly
            summary["errors"] += 1
            conn.execute(
                "INSERT INTO sources(url,first_seen,last_checked,status) VALUES(?,?,?,?) "
                "ON CONFLICT(url) DO UPDATE SET last_checked=excluded.last_checked,status=excluded.status",
                (url, now_iso(), now_iso(), f"error: {exc}"))
            conn.commit()
            log(conn, "error", f"Fetch failed {url}: {exc}")
            continue
        digest = hashlib.sha256(html.encode("utf-8", errors="ignore")).hexdigest()
        row = conn.execute("SELECT content_hash FROM pages WHERE url=?", (url,)).fetchone()
        if row and row["content_hash"] == digest:
            summary["unchanged"] += 1
            conn.execute("UPDATE sources SET last_checked=?,status='unchanged' WHERE url=?",
                         (now_iso(), url))
            conn.commit()
            log(conn, "info", f"Unchanged (hash match), skipped reprocessing: {url}")
        else:
            parser = TextExtractor()
            try:
                parser.feed(html)
            except Exception as exc:
                log(conn, "warn", f"Parse warning {url}: {exc}")
            text = "\n".join(parser.parts)[:200_000]
            links = [urllib.parse.urljoin(url, h) for h in parser.links]
            links = [h for h in links if re.match(r"^https?://", h)][:200]
            if topic and topic.lower() not in (parser.title + " " + text).lower():
                log(conn, "info", f"Fetched but topic '{topic}' not found on page: {url}")
            conn.execute(
                "INSERT INTO pages(url,title,text,links,content_hash,fetched_at) VALUES(?,?,?,?,?,?) "
                "ON CONFLICT(url) DO UPDATE SET title=excluded.title,text=excluded.text,"
                "links=excluded.links,content_hash=excluded.content_hash,fetched_at=excluded.fetched_at",
                (url, parser.title[:300], text, json.dumps(links), digest, now_iso()))
            conn.execute(
                "INSERT INTO sources(url,first_seen,last_checked,content_hash,status,title) "
                "VALUES(?,?,?,?,?,?) ON CONFLICT(url) DO UPDATE SET last_checked=excluded.last_checked,"
                "content_hash=excluded.content_hash,status=excluded.status,title=excluded.title",
                (url, now_iso(), now_iso(), digest, "ok", parser.title[:300]))
            conn.commit()
            summary["fetched"] += 1
            log(conn, "info", f"Fetched {url} — '{parser.title[:80]}' ({len(text)} chars, {len(links)} links)")
        if i < len(queue) - 1 and delay:
            time.sleep(delay)
    conn.close()
    return summary


def discover(topic, db_path=DB_PATH, limit=20):
    """Find already-crawled pages/links matching a topic (no search-engine scraping)."""
    conn = connect(db_path)
    rows = conn.execute("SELECT url,title,links FROM pages").fetchall()
    conn.close()
    hits = []
    for r in rows:
        if topic.lower() in (r["title"] or "").lower() or topic.lower() in r["url"].lower():
            hits.append(r["url"])
        for link in json.loads(r["links"] or "[]"):
            if topic.lower().replace(" ", "-") in link.lower() or topic.lower().replace(" ", "_") in link.lower():
                hits.append(link)
    return list(dict.fromkeys(hits))[:limit]


def stats(db_path=DB_PATH, knowledge=None):
    knowledge = knowledge or load_knowledge()
    conn = connect(db_path)
    out = {
        "gameVersion": knowledge["meta"]["gameVersion"],
        "league": knowledge["meta"]["league"],
        "researchedAt": knowledge["meta"]["researchedAt"],
        "classes": len(knowledge["classes"]),
        "ascendancies": sum(len(c["ascendancies"]) for c in knowledge["classes"]),
        "builds": len(knowledge["builds"]),
        "skills": len(knowledge["skills"]),
        "items": len(knowledge["items"]),
        "sourcesSeeded": len(knowledge["sources"]),
        "pagesCrawled": conn.execute("SELECT COUNT(*) c FROM pages").fetchone()["c"],
        "sourcesTracked": conn.execute("SELECT COUNT(*) c FROM sources").fetchone()["c"],
        "logEntries": conn.execute("SELECT COUNT(*) c FROM logs").fetchone()["c"],
        "errors": conn.execute("SELECT COUNT(*) c FROM logs WHERE level='error'").fetchone()["c"],
    }
    conn.close()
    return out


def outdated(db_path=DB_PATH, knowledge=None, stale_days=STALE_DAYS):
    knowledge = knowledge or load_knowledge()
    issues = []
    try:
        researched = datetime.fromisoformat(knowledge["meta"]["researchedAt"]).date()
        age = (datetime.now(timezone.utc).date() - researched).days
        if age > stale_days:
            issues.append({"item": "whole knowledge base", "reason": f"researched {age} days ago (>{stale_days})"})
    except Exception:
        issues.append({"item": "meta.researchedAt", "reason": "unparseable date"})
    for b in knowledge["builds"]:
        if b["version"] != knowledge["meta"]["gameVersion"]:
            issues.append({"item": b["name"], "reason": f"build version {b['version']} != game {knowledge['meta']['gameVersion']}"})
        if "stale" in b.get("verification", "") or "disputed" in b.get("verification", ""):
            issues.append({"item": b["name"], "reason": f"verification: {b['verification']}"})
    conn = connect(db_path)
    for r in conn.execute("SELECT url,status FROM sources WHERE status LIKE 'error%' OR status='robots-blocked'"):
        issues.append({"item": r["url"], "reason": r["status"]})
    conn.close()
    return {"staleDaysThreshold": stale_days, "issues": issues}


CHUNK = 60000  # keep every generated file under GitHub push size limits

def export_data_js(knowledge=None, out_path=DATA_JS):
    knowledge = knowledge or load_knowledge()
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(knowledge, ensure_ascii=False, separators=(",", ":"))
    if out_path != DATA_JS:  # custom path (tests): single file
        out_path.write_text(
            "// Generated by research_engine.py — do not edit by hand.\n"
            f"window.POE2_DATA = {payload};\n", encoding="utf-8")
        return str(out_path)
    chunks = [payload[i:i + CHUNK] for i in range(0, len(payload), CHUNK)]
    for old in out_path.parent.glob("data-*.js"):
        old.unlink()
    tags = []
    for i, chunk in enumerate(chunks, 1):
        name = f"data-{i}.js"
        (out_path.parent / name).write_text(
            "window.__POE2_PARTS=(window.__POE2_PARTS||[]);"
            f"window.__POE2_PARTS.push({json.dumps(chunk, ensure_ascii=False)});\n",
            encoding="utf-8")
        tags.append(f'<script src="assets/{name}"></script>')
    out_path.write_text(
        "// Generated by research_engine.py — do not edit by hand.\n"
        "window.POE2_DATA = JSON.parse(window.__POE2_PARTS.join(''));\n",
        encoding="utf-8")
    # Knowledge source split for the repo copy (same size-limit reason).
    for old in (ROOT / "data").glob("knowledge-*.part"):
        old.unlink()
    for i, chunk in enumerate(chunks, 1):
        (ROOT / "data" / f"knowledge-{i}.part").write_text(chunk, encoding="utf-8")
    index = ROOT / "index.html"
    html = index.read_text(encoding="utf-8")
    block = "<!--data-parts-->\n" + "\n".join(tags) + "\n<!--/data-parts-->"
    import re as _re
    if "<!--data-parts-->" in html:
        html = _re.sub(r"<!--data-parts-->.*?<!--/data-parts-->", block, html, flags=_re.S)
    else:
        html = html.replace('<script src="assets/data.js"></script>',
                            block + '\n<script src="assets/data.js"></script>')
    index.write_text(html, encoding="utf-8")
    return str(out_path)


def seed_urls(knowledge=None):
    knowledge = knowledge or load_knowledge()
    return [s["url"] for s in knowledge["sources"]]


def main(argv=None):
    ap = argparse.ArgumentParser(description="PoE 2 Research Engine")
    ap.add_argument("--db", default=str(DB_PATH))
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    p = sub.add_parser("crawl"); p.add_argument("urls", nargs="*"); p.add_argument("--limit", type=int, default=8)
    p = sub.add_parser("topic"); p.add_argument("topic"); p.add_argument("--limit", type=int, default=8)
    sub.add_parser("stats"); sub.add_parser("outdated"); sub.add_parser("export")
    args = ap.parse_args(argv)
    db = Path(args.db)
    if args.cmd == "init":
        print(json.dumps(init_db(db), indent=2)); print("Exported:", export_data_js())
    elif args.cmd == "crawl":
        init_db(db)
        urls = args.urls or seed_urls()[: args.limit]
        print(json.dumps(crawl(urls, db), indent=2)); print("Exported:", export_data_js())
    elif args.cmd == "topic":
        init_db(db)
        found = discover(args.topic, db)
        urls = found or seed_urls()[: args.limit]
        print(f"Topic '{args.topic}': {len(found)} discovered URLs" + ("" if found else ", falling back to seeds"))
        print(json.dumps(crawl(urls, db, topic=args.topic), indent=2)); print("Exported:", export_data_js())
    elif args.cmd == "stats":
        print(json.dumps(stats(db), indent=2))
    elif args.cmd == "outdated":
        print(json.dumps(outdated(db), indent=2))
    elif args.cmd == "export":
        print("Exported:", export_data_js())
    return 0


if __name__ == "__main__":
    sys.exit(main())
