#!/usr/bin/env python3
"""Background watcher for the rating page. Run it under Monitor; every stdout line is one event.

  python3 scripts/watch_taste_quiz.py [--every 5] [--idle 15] [--max 120] [--step 10]

Prints PROGRESS "N of M rated" every --step percent, then DONE when rating is finished and
analysis has written taste.md. Exits non-zero on timeout:
  IDLE   no new rating for --idle minutes (partial ratings are kept in ratings.json; run
         `python3 scripts/analyze_taste.py` on them, or ask the user to press Finish now)
  MAX    --max minutes total
  GONE   server stopped before finishing
Reads the server's /status, falling back to ~/.slopless/quiz-status.json + ratings.json.
"""
import argparse, json, time, urllib.request
from pathlib import Path
HOME = Path.home() / ".slopless"


def status():
    try:
        s = json.loads((HOME / "quiz-server.json").read_text())
        return json.load(urllib.request.urlopen(s["url"] + "status", timeout=4)), True
    except Exception: pass
    try: return json.loads((HOME / "quiz-status.json").read_text()), False
    except Exception: return None, False


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--every", type=float, default=5); ap.add_argument("--idle", type=float, default=15)
    ap.add_argument("--max", type=float, default=120); ap.add_argument("--step", type=int, default=10)
    a = ap.parse_args(); t0 = last = time.time(); n_prev = -1; lastp = -1; announced = False; seen = False
    while True:
        s, up = status()
        if s:
            seen = True; n, tot = s.get("rated", 0), s.get("total", 0) or 1
            if n != n_prev: last = time.time(); n_prev = n
            pct = n * 100 // tot // a.step * a.step
            if n and pct != lastp and not s.get("done"): print(f"PROGRESS {n} of {tot} rated", flush=True); lastp = pct
            if s.get("done") and not announced: print(f"FINISHED rating: {n} rated, analyzing sites...", flush=True); announced = True
            if s.get("done") and s.get("analyzed"): print(f"DONE rated={n} taste={HOME/'taste.md'}", flush=True); return 0
            if s.get("error"): print("ERROR analyzer: " + str(s["error"])[:200], flush=True); return 2
        if seen and not up and not (s and s.get("done") and not s.get("analyzed")): print(f"GONE server stopped at {n_prev} rated", flush=True); return 3
        if time.time() - last > a.idle * 60 and not (s and s.get("analyzing")): print(f"IDLE no new ratings for {a.idle:g} min, {max(n_prev,0)} rated so far", flush=True); return 4
        if time.time() - t0 > a.max * 60: print(f"MAX {a.max:g} min reached, {max(n_prev,0)} rated", flush=True); return 5
        time.sleep(a.every)


if __name__ == "__main__":
    raise SystemExit(main())
