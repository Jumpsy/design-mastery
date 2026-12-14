#!/usr/bin/env python3
"""Serve the rating page on 127.0.0.1 and take ratings straight back, no copy/paste.

  python3 scripts/serve_taste_quiz.py [--count 200] [--more 50] [--port 0] [--no-open] [--rebuild] [--no-analyze]

- builds ~/.slopless/taste-rate-<count>.html (+ .more.json) with build_taste_quiz.py if missing
- GET /  page | GET /status  progress json | GET /more.json?b=K  next 50-item batch
- POST /rate  {ratings, total, done, md}: saves ~/.slopless/ratings.json; when done=true it runs
  scripts/analyze_taste.py (headless Chrome probes of the live sites) which writes ~/.slopless/taste.md
- writes ~/.slopless/quiz-server.json {port,pid,url}; watch it with scripts/watch_taste_quiz.py
Binds 127.0.0.1 only. Stays up until analysis finishes (+ 60 s), idle for --idle minutes, or Ctrl-C.
"""
import argparse, json, subprocess, sys, threading, time, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

HERE = Path(__file__).resolve().parent
HOME = Path.home() / ".slopless"
ST = {"server": True, "rated": 0, "total": 0, "done": False, "analyzing": False, "analyzed": False,
      "analyze_progress": "", "updated": time.time(), "error": None}


def save_status():
    ST["updated"] = time.time()
    (HOME / "quiz-status.json").write_text(json.dumps(ST))


def analyze(args):
    ST.update(analyzing=True, analyzed=False, error=None); save_status()
    pf = HOME / "analyze-progress.json"
    p = subprocess.Popen([sys.executable, str(HERE / "analyze_taste.py"), "--status", str(pf)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    def tail():
        while p.poll() is None:
            try: ST["analyze_progress"] = json.loads(pf.read_text()).get("progress", "")
            except Exception: pass
            save_status(); time.sleep(2)
    threading.Thread(target=tail, daemon=True).start()
    out = p.communicate()[0]
    ST.update(analyzing=False, analyzed=p.returncode == 0, error=None if p.returncode == 0 else out[-300:]); save_status()
    print(out[-400:], flush=True)


def make_handler(page, more, args):
    batches = [more[i:i + 50] for i in range(0, len(more), 50)]

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def _send(self, code, body, ctype="application/json"):
            b = body if isinstance(body, bytes) else body.encode()
            self.send_response(code); self.send_header("content-type", ctype + "; charset=utf-8")
            self.send_header("content-length", str(len(b))); self.send_header("cache-control", "no-store"); self.end_headers(); self.wfile.write(b)
        def do_GET(self):
            u = urlparse(self.path)
            if u.path == "/": self._send(200, page, "text/html")
            elif u.path == "/status": self._send(200, json.dumps(ST))
            elif u.path == "/more.json":
                k = int(parse_qs(u.query).get("b", ["1"])[0]) - 1
                self._send(200, json.dumps(batches[k] if 0 <= k < len(batches) else []))
            else: self._send(404, "{}")
        def do_POST(self):
            if urlparse(self.path).path != "/rate": return self._send(404, "{}")
            try:
                j = json.loads(self.rfile.read(int(self.headers.get("content-length", 0))))
                HOME.mkdir(parents=True, exist_ok=True)
                (HOME / "ratings.json").write_text(json.dumps({"ratings": j["ratings"], "total": j["total"], "done": bool(j["done"]),
                                                               "profile": j.get("profile"), "md": j.get("md", ""), "saved": time.time()}))
                ST.update(rated=len(j["ratings"]), total=j["total"]); first_done = j["done"] and not ST["analyzing"]
                if j["done"]: ST["done"] = True
                save_status(); self._send(200, '{"ok":true}')
                if first_done and not args.no_analyze: threading.Thread(target=analyze, args=(args,), daemon=True).start()
            except Exception as e: self._send(400, json.dumps({"error": str(e)}))
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=200); ap.add_argument("--more", type=int, default=50)
    ap.add_argument("--port", type=int, default=0); ap.add_argument("--no-open", action="store_true")
    ap.add_argument("--rebuild", action="store_true"); ap.add_argument("--no-analyze", action="store_true")
    ap.add_argument("--idle", type=int, default=120, help="minutes without any request before the server exits")
    ap.add_argument("--page", help="serve this html instead of building")
    a = ap.parse_args(); HOME.mkdir(parents=True, exist_ok=True)
    html = Path(a.page) if a.page else HOME / f"taste-rate-{a.count}.html"
    if a.rebuild or not html.exists():
        r = subprocess.run([sys.executable, str(HERE / "build_taste_quiz.py"), "--mode", "rate", "--count", str(a.count), "--more", str(a.more), "--out", str(html)])
        if r.returncode: sys.exit("build failed")
    mj = html.with_suffix(".more.json")
    more = json.loads(mj.read_text()) if mj.exists() else []
    for f in ("ratings.json", "quiz-status.json", "analyze-progress.json"): (HOME / f).unlink(missing_ok=True)  # fresh run
    page = html.read_text()
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(page, more, a))
    port = srv.server_address[1]; url = f"http://127.0.0.1:{port}/"
    ST["total"] = json.loads(page.split("const D=", 1)[1].split(";\nconst {axes", 1)[0])["n"]; save_status()
    import os
    (HOME / "quiz-server.json").write_text(json.dumps({"port": port, "pid": os.getpid(), "url": url}))
    print(f"SERVING {url}  ({ST['total']} items, {len(more)} more)", flush=True)
    if not a.no_open: webbrowser.open(url)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        while True:
            time.sleep(3)
            if ST["analyzed"] and time.time() - ST["updated"] > 60: break
            if time.time() - ST["updated"] > a.idle * 60 and not ST["analyzing"]: print("idle timeout"); break
    except KeyboardInterrupt: pass
    srv.shutdown(); (HOME / "quiz-server.json").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
