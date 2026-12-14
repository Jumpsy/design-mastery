#!/usr/bin/env python3
"""Delivery gate. Run before handing back any web design work.

Usage: python3 -I scripts/gate.py <path/to/index.html>
       python3 -I scripts/gate.py --sample <path/to/index.html> 25   (draw the claim-audit sample)

It looks for DESIGN_RECEIPT.md in the same folder, proves the required rule files were
read, lints the page for every mechanically checkable BAN, and exits 1 on any FAIL.
Exit 0 means the gate passed. A pass does not mean the design is good; it means the
checkable rules hold and the receipt is complete. Visual review is still required.
"""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _items import required_for, items_of

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(ROOT, "references")

CORE = ["second-gen-slop", "craft-rules", "taste-rules", "field-rules", "layout-rules",
        "type-rules", "polish-rules", "copy-rules", "color-and-ui-physiology"]

fails, warns = [], []
def fail(m): fails.append(m)
def warn(m): warns.append(m)

def code_of(name):
    p = os.path.join(REF, name + ".md")
    if not os.path.exists(p):
        return None
    m = re.findall(r"Receipt code:\s*([a-z0-9]+-\d{4})", open(p).read())
    return m[-1] if m else None

def sample_mode(target, n):
    import random, json
    if os.path.isdir(target): target = os.path.join(target, "index.html")
    folder = os.path.dirname(os.path.abspath(target))
    cp = os.path.join(folder, "DESIGN_CHECKLIST.md")
    if not os.path.exists(cp):
        print("no DESIGN_CHECKLIST.md next to the page; fill it first"); sys.exit(1)
    rows = []
    for l in open(cp, errors="replace"):
        m = re.match(r"^- (\S+) :: (.*?) :: STATUS=(PASS|FIXED)\s*;\s*EVIDENCE=(.*)$", l.rstrip("\n"))
        if m: rows.append(m.groups())
    if len(rows) < n:
        print(f"only {len(rows)} filled PASS/FIXED lines; fill the checklist before sampling"); sys.exit(1)
    pick = random.sample(rows, n)
    json.dump({"ids": [r[0] for r in pick]}, open(os.path.join(folder, ".gate_sample.json"), "w"))
    print(f"CLAIM AUDIT SAMPLE ({n} claims). Give a fresh reviewer the page and exactly these lines. For each, it must say CONFIRMED or CONTRADICTED with what it saw.\n")
    for iid, rule, st, ev in pick:
        print(f"- {iid} :: {rule[:150]} :: {st} ; {ev[:220]}")
    print("\nThen add '## Claim audit' to DESIGN_RECEIPT.md listing every id above, with the lines: audited: <n>, contradicted: <m>, fixed: <k>.")

def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--sample":
        sample_mode(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 25); sys.exit(0)
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    target = sys.argv[1]
    if os.path.isdir(target):
        target = os.path.join(target, "index.html")
    if not os.path.exists(target):
        print("FAIL: no such file", target); sys.exit(1)
    folder = os.path.dirname(os.path.abspath(target))
    src = open(target, encoding="utf-8", errors="replace").read()
    low = src.lower()

    # extra local css files
    css_extra = ""
    for href in re.findall(r'<link[^>]+href=["\']([^"\']+\.css)["\']', src, flags=re.I):
        if not href.startswith(("http", "//")):
            p = os.path.join(folder, href)
            if os.path.exists(p):
                css_extra += open(p, errors="replace").read()
    css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", src, flags=re.S | re.I)) + css_extra
    js = " ".join(re.findall(r"<script(?![^>]*src)[^>]*>(.*?)</script>", src, flags=re.S | re.I))
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", src, flags=re.S | re.I)
    text = html.unescape(re.sub(r"<[^>]+>", " ", body))
    text = re.sub(r"\s+", " ", text)

    # ---------- required reads by condition ----------
    required = list(CORE)
    if re.search(r"<img|<picture|<video|background-image|url\(", low): required.append("imagery-rules")
    if re.search(r"@keyframes|transition\s*:|animation\s*:|gsap|scrolltrigger|animation-timeline|intersectionobserver|view-transition", low):
        required.append("motion-rules")
    if re.search(r"<form|<button|<input|<select|<details|addeventlistener|onclick", low):
        required.append("interaction-bug-patterns")
    if re.search(r"testimonial|terminal|<canvas|bento|skeleton|<table|chart|mockup", low):
        required.append("ai-generated-component-tells")

    required = required_for(low)

    # ---------- per-rule checklist ----------
    cp = os.path.join(folder, "DESIGN_CHECKLIST.md")
    if not os.path.exists(cp):
        fail("DESIGN_CHECKLIST.md is missing (run: python3 -I scripts/checklist.py <index.html>, then fill every line)")
    else:
        lines = {}
        for l in open(cp, errors="replace"):
            m = re.match(r"^- (\S+) ::.*?:: STATUS=([A-Za-z]*)\s*;\s*EVIDENCE=(.*)$", l.rstrip("\n"))
            if m: lines[m.group(1)] = (m.group(2).upper(), m.group(3).strip())
        page_all = src + "\n" + css_extra
        n_total = n_pass = n_anch = n_na = n_fixed = 0
        ev_count = {}
        anchor_count = {}
        short = []
        missing, blank, weak, fake = [], [], [], []
        for name in required:
            for iid, _t in items_of(name):
                n_total += 1
                if iid not in lines: missing.append(iid); continue
                st, ev = lines[iid]
                if st not in ("PASS", "FIXED", "NA"): blank.append(iid); continue
                if len(ev.split()) < 4: weak.append(iid); continue
                ev_count[ev] = ev_count.get(ev, 0) + 1
                if st == "NA": n_na += 1
                if st == "FIXED": n_fixed += 1
                anchors = re.findall(r"`([^`]{3,})`", ev)
                for a in anchors:
                    anchor_count[a] = anchor_count.get(a, 0) + 1
                    if len(a.strip()) < 10: short.append(f"{iid}: `{a[:30]}`")
                    if a not in page_all and a.strip() not in page_all:
                        fake.append(f"{iid}: `{a[:50]}`")
                if st == "PASS":
                    n_pass += 1
                    if anchors and all(a in page_all for a in anchors): n_anch += 1
                    elif not anchors and not ev.lower().startswith("seen:"):
                        weak.append(iid + " (PASS needs a `quoted snippet` from the page or 'seen:' plus width)")
                    elif not anchors and ev.lower().startswith("seen:") and not re.search(r"390|768|1280", ev):
                        weak.append(iid + " ('seen:' evidence must name a width: 390, 768 or 1280)")
        if missing: fail(f"{len(missing)} rules are missing from DESIGN_CHECKLIST.md (rerun checklist.py): " + ", ".join(missing[:6]) + (" ..." if len(missing) > 6 else ""))
        if blank: fail(f"{len(blank)} rules have no STATUS (PASS, FIXED or NA): " + ", ".join(blank[:6]) + (" ..." if len(blank) > 6 else ""))
        if weak: fail(f"{len(weak)} rules have weak evidence (4+ words; PASS must quote a real `snippet` or start with 'seen:' and a width): " + ", ".join(weak[:5]) + (" ..." if len(weak) > 5 else ""))
        if fake: fail(f"{len(fake)} evidence snippets are not in the page (fabricated or stale): " + "; ".join(fake[:4]))
        if short: fail(f"{len(short)} evidence snippets are under 10 characters, too generic to prove anything: " + "; ".join(short[:3]))
        overused = [a for a, c in anchor_count.items() if c > 4]
        if overused: fail(f"the same code snippet is cited as evidence for more than 4 different rules: `{overused[0][:50]}` (cite the code that actually implements each rule)")
        dup = [e for e, c in ev_count.items() if c > 6]
        if dup: fail("the same evidence text is reused more than 6 times (boilerplate): " + dup[0][:70])
        if n_total and n_na / n_total > 0.45: fail(f"{n_na} of {n_total} rules marked NA (over 45%): most rules apply to every page; justify or fix the page")
        if n_pass and n_anch / n_pass < 0.5: fail(f"only {n_anch} of {n_pass} PASS lines quote verifiable code from the page (need at least half)")
        print(f"checklist: {n_total} rules, {n_pass} PASS ({n_anch} with verified code), {n_fixed} FIXED, {n_na} NA")

    # ---------- receipt ----------
    rp = os.path.join(folder, "DESIGN_RECEIPT.md")
    if not os.path.exists(rp):
        fail("DESIGN_RECEIPT.md is missing next to the page (copy references/receipt-template.md and fill it in)")
        receipt = ""
    else:
        receipt = open(rp, errors="replace").read()
    rl = receipt.lower()
    # ---------- whole-skill read proof (SKILL.md + restraint sweep) ----------
    for label, path in (("skill-md", os.path.join(ROOT, "SKILL.md")),
                        ("restraint-and-defect-sweep", os.path.join(REF, "restraint-and-defect-sweep.md"))):
        if not os.path.exists(path): continue
        cm_ = re.findall(r"Receipt code:\s*([a-z0-9]+-\d{4})", open(path, errors="replace").read())
        if not cm_: continue
        if not re.search(re.escape(label) + r"[^\n]*" + re.escape(cm_[-1]), receipt, flags=re.I):
            fail(f"receipt does not show you read the whole of {label} (missing line '{label}: {cm_[-1]}'); read it to the end every time")
    for name in required:
        c = code_of(name)
        if not c:
            warn(f"no receipt code found in references/{name}.md (cannot check)"); continue
        m = re.search(re.escape(name) + r"[^\n]*" + re.escape(c) + r"[^\n]*", receipt)
        if not m:
            fail(f"receipt does not show you read references/{name}.md (missing its code {c})"); continue
        mm = re.search(r"applied:\s*(.+)$", m.group(0), flags=re.I)
        if not mm or len(mm.group(1).split()) < 8:
            fail(f"receipt line for {name} needs 'applied: <at least 8 words on how you used it on this page>'")
    if receipt:
        for sect in ["default test", "compliance walk", "not verified", "widths checked"]:
            if sect not in rl:
                fail(f"receipt is missing the section '{sect}'")
        wc = rl[rl.find("widths checked"):] if "widths checked" in rl else ""
        for w in ("390", "768", "1280"):
            if w not in wc:
                fail(f"receipt 'Widths checked' does not mention {w}px")
        dt = rl[rl.find("default test"):rl.find("default test") + 2500] if "default test" in rl else ""
        if dt and dt.count("|") < 12:
            fail("Default Test in the receipt must be a table covering the six axes")
        for axis in ["ground", "display", "accent", "hero", "section", "device"]:
            if dt and axis not in dt:
                fail(f"Default Test is missing the axis '{axis}'")
        import json
        sp = os.path.join(folder, ".gate_sample.json")
        if not os.path.exists(sp):
            fail("claim audit missing: run  python3 -I scripts/gate.py --sample <index.html> 25  after filling the checklist, have a fresh reviewer check those claims, and record it")
        else:
            ids = json.load(open(sp)).get("ids", [])
            cm = re.search(r"## claim audit[^\n]*\n(.*?)(?=\n## |\Z)", receipt, flags=re.I | re.S)
            cbody = cm.group(1) if cm else ""
            if not cm: fail("receipt has no '## Claim audit' section")
            else:
                listed = [i for i in ids if i in cbody]
                if len(listed) < max(20, len(ids) - 3): fail(f"Claim audit lists only {len(listed)} of the {len(ids)} sampled ids")
                a = re.search(r"audited:\s*(\d+)", cbody, re.I); c = re.search(r"contradicted:\s*(\d+)", cbody, re.I)
                if not (a and c): fail("Claim audit needs the lines 'audited: N' and 'contradicted: M'")
                else:
                    if int(a.group(1)) < 20: fail("Claim audit must cover at least 20 claims")
                    if int(c.group(1)) > 0: fail(f"the final claim audit still has {c.group(1)} contradicted claims: fix the page (or the claim if the rule truly holds), rerun --sample for a NEW sample, have a fresh reviewer check it, and record that clean result (earlier rounds can be described in prose)")
        qm = re.search(r"## quality review[^\n]*\n(.*?)(?=\n## |\Z)", receipt, flags=re.I | re.S)
        if not qm: fail("receipt has no '## Quality review' section (independent 'client would pay for this' scoring, see references/ambition-rules.md section 10)")
        else:
            qb = qm.group(1)
            sc = {}
            for k in ("hierarchy", "impact", "polish", "memorability", "appropriateness"):
                m = re.search(k + r"\s*:\s*([1-5])\b", qb, re.I)
                if not m: fail(f"Quality review is missing the score line '{k}: N' (1 to 5)")
                else: sc[k] = int(m.group(1))
            if len(sc) == 5:
                low_ = [k for k, v in sc.items() if v < 4]
                if low_: fail("Quality review scores below 4 for: " + ", ".join(low_) + ". Improve the page, then rescore with a fresh reviewer")
                if sum(sc.values()) < 20: fail("Quality review total is under 20 of 25")
                defects = [l for l in qb.split("\n") if re.match(r"^\s*[-*]\s+\S", l) and len(l.split()) >= 5]
                if len(defects) < 3: fail("Quality review must list at least 3 specific defects the reviewer found (bullets of 5+ words), even on a strong page")
                if all(v == 5 for v in sc.values()): fail("all-5 scores are not credible; score strictly")
            if not re.search(r"independent|fresh reviewer|subagent", qb, re.I): fail("Quality review must say it was scored by an independent reviewer (a fresh subagent), not by you")
        rm = re.search(r"## recipes used[^\n]*\n(.*?)(?=\n## |\Z)", receipt, flags=re.I | re.S)
        if not rm: fail("receipt has no '## Recipes used' section (name at least 4 recipes from references/recipes.md and where each is used)")
        else:
            nums = set(re.findall(r"recipe\s*(\d{1,2})\b", rm.group(1), re.I))
            nums = {n for n in nums if 1 <= int(n) <= 17}
            if len(nums) < 4: fail(f"Recipes used must name at least 4 distinct recipes by number ('recipe 3: ...'); found {len(nums)}")
        im = re.search(r"## impact moments[^\n]*\n(.*?)(?=\n## |\Z)", receipt, flags=re.I | re.S)
        if not im: fail("receipt has no '## Impact moments' section")
        else:
            ib = im.group(1).lower()
            for k, label in (("full-bleed", "full-bleed or edge-to-edge image"), ("oversized", "oversized type moment"), ("contrast", "color-contrast section change"), ("interaction", "interaction"), ("signature", "signature detail that only fits this business")):
                if k not in ib: fail(f"Impact moments must name the {label} (the word '{k}' is missing)")
        em = re.search(r"## exceptions[^\n]*\n(.*)", receipt, flags=re.I | re.S)
        if em:
            body_ex = em.group(1).strip()
            if body_ex and not re.match(r"^(none|n/a|no exceptions)\b", body_ex.lower()) and "the rule, why the brief requires" not in body_ex.lower():
                bullets = [b for b in body_ex.split("\n") if b.strip().startswith("- ")]
                prose = [b for b in body_ex.split("\n") if b.strip() and not b.strip().startswith("- ")]
                if prose and not bullets: fail("Exceptions must be bullets, one per waived rule: '- <rule id>: <why the user's brief requires breaking it>'")
                if len(bullets) > 3: fail(f"{len(bullets)} exceptions waived; the limit is 3, and only for rules the user's brief itself requires breaking. Fix the page instead")
                for b in bullets:
                    if not re.search(r"[a-z-]+-rules?:[BP]\d+|second-gen-slop:[BP]\d+", b) or not re.search(r"\bbrief\b|\buser (asked|required|wants)", b.lower()):
                        fail("each exception must name its rule id (like craft-rules:B12) and cite the user's brief: " + b.strip()[:70])
        if re.search(r"\b(todo|tbd|fill in|xxx)\b", rl):
            fail("receipt still contains template placeholders (TODO / TBD / fill in)")

    # ---------- page lint ----------
    if "<meta" not in low or "viewport" not in low: fail("missing <meta name=viewport>")
    if not re.search(r"<html[^>]*\blang=", low): fail("missing lang attribute on <html>")
    if "<title" not in low: fail("missing <title>")
    h1 = len(re.findall(r"<h1[\s>]", low))
    if h1 != 1: fail(f"page must have exactly one <h1> (found {h1})")
    if "<main" not in low: warn("no <main> landmark")

    for m in re.finditer(r"<img\b[^>]*>", src, flags=re.I):
        t = m.group(0).lower()
        if "alt=" not in t: fail("an <img> has no alt attribute: " + t[:80])
        if not re.search(r"\bwidth=", t) and not re.search(r"\bheight=", t) and "aspect-ratio" not in css.lower():
            warn("an <img> has no width/height (layout shift): " + t[:80])

    # characters
    if re.search("[—–]", text): fail("em or en dash in visible text (use commas, periods or colons)")
    emoji = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⬆↔-↪]")
    if emoji.search(text) or emoji.search(css): fail("emoji or pictograph glyph found (draw icons as SVG)")
    if re.search(r"lorem ipsum", low): fail("lorem ipsum text")

    cl = css.lower()
    # visual BANs
    for m in re.finditer(r"border-(left|right)\s*:\s*(\d+(?:\.\d+)?)px\s+solid", cl):
        if float(m.group(2)) > 1: fail(f"colored side stripe: border-{m.group(1)} {m.group(2)}px (BAN)"); break
    if re.search(r"-webkit-background-clip\s*:\s*text|background-clip\s*:\s*text", cl): fail("gradient or clipped text (BAN)")
    if re.search(r"box-shadow\s*:\s*-?\d+px\s+-?\d+px\s+0(?:px)?\s+(?:0\s+)?[#rh(]", cl): fail("hard offset zero-blur shadow (BAN outside a neobrutalist brief)")
    if re.search(r"backdrop-filter\s*:", cl): warn("backdrop-filter used: only as a specific justified effect")
    if re.search(r"linear-gradient\([^)]*(purple|violet|#[0-9a-f]*8b5cf6|#7c3aed|#6366f1)", cl): fail("purple gradient (BAN)")
    if re.search(r"transition\s*:\s*all\b", cl): warn("transition: all (animate named properties only)")
    if re.search(r"outline\s*:\s*(none|0)", cl) and "focus-visible" not in cl: fail("outline removed with no :focus-visible replacement")
    if cl.count("!important") > 5: warn("many !important declarations")
    fonts = set(re.findall(r"font-family\s*:\s*([^;}{]+)", cl))
    if re.search(r"(inter|roboto|open sans|arial)\b", " ".join(fonts)) and not re.search(r"fonts\.googleapis", low) :
        warn("default system or generic sans in font-family with no sourced typeface")
    sizes = [float(x) for x in re.findall(r"font-size\s*:\s*(\d+(?:\.\d+)?)px", cl)]
    if sizes and min(sizes) < 12: fail(f"font-size {min(sizes)}px is below 12px")
    elif sizes and min(sizes) < 14: warn(f"smallest font-size is {min(sizes)}px (keep body copy at 16px+, labels at 14px+)")

    # motion
    animated = re.search(r"@keyframes|animation\s*:|transition\s*:|gsap|animation-timeline", low)
    if animated and "prefers-reduced-motion" not in low: fail("motion present but no prefers-reduced-motion handling")
    if re.search(r"animation[^;]*infinite", cl) and not re.search(r"(pause|stop)", low):
        warn("an infinite animation exists with no pause control (needed if it runs over 5 seconds)")
    for sel in ("scroll-behavior:smooth",):
        pass

    # copy tells (visible text)
    banned = ["delve", "seamless", "elevate your", "unlock the", "leverage", "game-changer", "game changer",
              "cutting-edge", "cutting edge", "revolutioni", "in today's", "tapestry", "testament to",
              "supercharge", "next-level", "next level", "unleash", "crafted with passion", "world-class",
              "state-of-the-art", "one-stop", "synergy", "holistic", "empower"]
    tl = text.lower()
    hits = [b for b in banned if b in tl]
    if hits: fail("banned copy words/phrases in visible text: " + ", ".join(hits))
    for lab in ("learn more", "get started", "click here", "submit"):
        if re.search(r">\s*" + lab + r"\s*<", low): warn(f"generic button/link label '{lab}' (name the outcome)")
    if re.search(r"\bnot (just )?[a-z ]{2,30}, but\b", tl): warn("'not X, but Y' construction in copy")

    # honesty
    if re.search(r"testimonial|\"[^\"]{20,}\"\s*[-,]\s*[A-Z][a-z]+ [A-Z]\.", text) and "placeholder" not in tl and "sample" not in tl:
        fail("testimonial-like content without a placeholder/sample label (never fabricate reviews)")
    if re.search(r"<img[^>]+(ai|generated)", low) is None and re.search(r"flow_image|generated|midjourney", low) is None:
        pass

    # report
    print(f"gate: {target}")
    print(f"required reads: {', '.join(required)}")
    for w in warns: print("WARN:", w)
    for f in fails: print("FAIL:", f)
    if fails:
        print(f"\nGATE FAILED ({len(fails)} fail, {len(warns)} warn). Fix every FAIL, rerun, and do not hand the work back until this passes.")
        print("If a FAIL is wrong for this brief, do not skip it quietly: record it under Exceptions in the receipt with the reason and tell the user.")
        sys.exit(1)
    print(f"\nGATE PASSED ({len(warns)} warn). Now do the visual review (squint, 3-second, grayscale) before delivery.")
    sys.exit(0)

main()
