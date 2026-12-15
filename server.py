#!/usr/bin/env python3
"""Local server for the PoE 2 Research Platform (stdlib only, 127.0.0.1).

Serves the static site plus a small JSON API used by the Research Control
Panel. The site itself also works fully offline / on GitHub Pages without
this server — only live research actions need it.
"""
import json
import os
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

import research_engine as engine

ROOT = Path(__file__).resolve().parent
HOST = os.environ.get("POE2_HOST", "127.0.0.1")
PORT = int(os.environ.get("POE2_PORT", "8765"))
_research_lock = threading.Lock()


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(ROOT), **kw)

    def log_message(self, fmt, *args):  # keep console quiet
        pass

    def _json(self, obj, code=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/stats":
            return self._json(engine.stats())
        if path == "/api/outdated":
            return self._json(engine.outdated())
        if path == "/api/logs":
            conn = engine.connect()
            rows = conn.execute("SELECT ts,level,message FROM logs ORDER BY id DESC LIMIT 100").fetchall()
            conn.close()
            return self._json({"logs": [dict(r) for r in reversed(rows)]})
        if path.startswith("/api/"):
            return self._json({"error": "unknown endpoint"}, 404)
        return super().do_GET()

    def do_POST(self):
        path = urlparse(self.path).path
        if path != "/api/research":
            return self._json({"error": "unknown endpoint"}, 404)
        try:
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length) or b"{}")
        except Exception as exc:
            return self._json({"error": f"bad JSON: {exc}"}, 400)
        topic = str(payload.get("topic", "")).strip()
        urls = [str(u).strip() for u in payload.get("urls", []) if str(u).strip()]
        if not _research_lock.acquire(blocking=False):
            return self._json({"error": "research already running"}, 409)
        try:
            engine.init_db()
            if not urls:
                urls = engine.discover(topic) if topic else []
            if not urls:
                urls = engine.seed_urls()[:8]
            summary = engine.crawl(urls, topic=topic)
            engine.export_data_js()
            return self._json({"topic": topic, "urls": urls, "summary": summary})
        finally:
            _research_lock.release()


def main():
    engine.init_db()
    engine.export_data_js()
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"PoE 2 Research Platform: http://{HOST}:{PORT}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
