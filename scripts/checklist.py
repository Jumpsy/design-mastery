#!/usr/bin/env python3
"""Generate DESIGN_CHECKLIST.md: one line per individual rule the page must satisfy.

Usage: python3 -I scripts/checklist.py <path/to/index.html>

Fill every line. Format of a finished line:
  - craft-rules:B12 :: <rule text> :: STATUS=PASS ; EVIDENCE=`.hero{padding:96px}` header spacing uses the 8px scale
Statuses:
  PASS   the rule holds. Evidence must quote, in backticks, a snippet that really exists in the page
         (CSS, HTML or JS) OR start with 'seen:' and describe what you saw in a screenshot at a named width.
  FIXED  the page broke the rule and you fixed it. Evidence says what changed.
  NA     the rule does not apply to this page. Evidence is the reason, at least 4 words.
Rerun this script after changing the page's features (adding images, motion, forms): it keeps
evidence for unchanged rules. Changed rules need new evidence.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _items import CHECKLIST_LINE, local_styles, required_for, items_of

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    target = sys.argv[1]
    if os.path.isdir(target): target = os.path.join(target, "index.html")
    if not os.path.exists(target):
        print("no such file", target); sys.exit(1)
    folder = os.path.dirname(os.path.abspath(target))
    with open(target, encoding="utf-8", errors="replace") as f:
        source = f.read()
    low = (source + "\n" + local_styles(source, folder)).lower()
    out = os.path.join(folder, "DESIGN_CHECKLIST.md")
    old = {}
    if os.path.exists(out):
        for l in open(out, errors="replace"):
            entry = CHECKLIST_LINE.fullmatch(l.rstrip("\n"))
            if entry and entry[3] in ("PASS", "FIXED", "NA"):
                old[(entry[1], entry[2])] = l.rstrip("\n")
    lines = ["# DESIGN_CHECKLIST.md", "",
             "One line per rule. Replace STATUS= and EVIDENCE= on every line. See the top of scripts/checklist.py for the format.",
             "Do not delete lines or rule text. The gate checks every id.", ""]
    total = retained = 0
    for name in required_for(low):
        its = items_of(name)
        if not its: continue
        lines += [f"## {name}", ""]
        for iid, text in its:
            total += 1
            previous = old.get((iid, text))
            retained += previous is not None
            lines.append(previous or f"- {iid} :: {text} :: STATUS= ; EVIDENCE=")
        lines.append("")
    open(out, "w").write("\n".join(lines))
    print(f"wrote {out} with {total} rules ({retained} unchanged claims retained)")

main()
