#!/usr/bin/env python3
"""Delivery gate. Run before handing back any web design work.

Usage: python3 -I scripts/gate.py <path/to/index.html>
       python3 -I scripts/gate.py --sample <path/to/index.html> 25   (draw the claim-audit sample)

It looks for DESIGN_RECEIPT.md in the same folder, proves the required rule files were
read, lints the page for every mechanically checkable BAN, and exits 1 on any FAIL.
Exit 0 means the gate passed. A pass does not mean the design is good; it means the
checkable rules hold and the receipt is complete. Visual review is still required.
"""
import os, re, sys, html, hashlib, json
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _items import CHECKLIST_LINE, local_styles, code_of, required_for, items_of

fails, warns = [], []
def fail(m): fails.append(m)
def warn(m): warns.append(m)

class PageStructure(HTMLParser):
    def __init__(self):
        super().__init__()
        self.headings = 0
        self.images = []
        self.inline_styles = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("style"):
            self.inline_styles.append(attrs["style"])
        if tag == "h1":
            self.headings += 1
        if tag == "img":
            self.images.append(attrs)


STATIONARY_PROPERTIES = {
    "none", "opacity", "color", "background-color", "border-color",
    "border-top-color", "border-right-color", "border-bottom-color", "border-left-color",
    "outline-color", "text-decoration-color", "fill", "stroke",
}


def stationary_transition(value):
    """Recognize a transition explicitly limited to paint properties or opacity."""
    value = re.sub(r"!important\s*$", "", value)
    value = re.sub(r"(?:cubic-bezier|steps|linear)\([^()]*\)", "linear", value)
    for entry in value.split(","):
        properties = [
            token for token in entry.split()
            if not re.fullmatch(
                r"-?(?:\d+(?:\.\d+)?|\.\d+)m?s|"
                r"ease(?:-in|-out|-in-out)?|linear|step-start|step-end|normal|allow-discrete",
                token,
            )
        ]
        if len(properties) != 1 or properties[0] not in STATIONARY_PROPERTIES:
            return False
    return True


def has_motion_with_possible_movement(css, js):
    if re.search(r"scroll-behavior\s*:\s*smooth\b", css):
        return True
    if re.search(
        r"\bbehavior\s*:\s*['\"]smooth['\"]|\b(?:gsap|scrolltrigger)\s*\.|"
        r"\.animate\s*\(|\bstartviewtransition\s*\(",
        js,
    ):
        return True
    declarations = re.findall(
        r"(?:^|[;{])\s*(?:-webkit-)?(transition(?:-property)?|"
        r"animation(?:-name|-timeline)?)\s*:\s*([^;}]+)",
        css,
    )
    for property_name, value in declarations:
        if property_name.startswith("transition"):
            if not stationary_transition(value):
                return True
        elif not re.fullmatch(r"(?:none|auto)\s*(?:!important)?\s*", value):
            return True
    return False


def sample_mode(target, n):
    import random
    if os.path.isdir(target): target = os.path.join(target, "index.html")
    folder = os.path.dirname(os.path.abspath(target))
    cp = os.path.join(folder, "DESIGN_CHECKLIST.md")
    if not os.path.exists(cp):
        print("no DESIGN_CHECKLIST.md next to the page; fill it first"); sys.exit(1)
    with open(cp, "rb") as f:
        checklist = f.read()
    rows = {}
    for line in checklist.decode(errors="replace").splitlines():
        entry = CHECKLIST_LINE.fullmatch(line)
        if entry and entry[3] in ("PASS", "FIXED"):
            rows[entry[1]] = entry.groups()
    if len(rows) < n:
        print(f"only {len(rows)} filled PASS/FIXED lines; fill the checklist before sampling"); sys.exit(1)
    pick = random.sample(list(rows.values()), n)
    with open(os.path.join(folder, ".gate_sample.json"), "w") as f:
        json.dump({"ids": [r[0] for r in pick], "checklist": hashlib.sha256(checklist).hexdigest()}, f)
    print(f"CLAIM AUDIT SAMPLE ({n} claims). Review each line against the page, independently if available. Record what confirms or contradicts each claim.\n")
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

    css_extra = local_styles(src, folder)
    css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", src, flags=re.S | re.I)) + css_extra
    js = " ".join(re.findall(r"<script(?![^>]*src)[^>]*>(.*?)</script>", src, flags=re.S | re.I))
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", src, flags=re.S | re.I)
    text = html.unescape(re.sub(r"<[^>]+>", " ", body))
    text = re.sub(r"\s+", " ", text)

    # ---------- required reads by condition ----------
    source_and_styles = (src + "\n" + css_extra).lower()
    required = required_for(source_and_styles)

    # ---------- per-rule checklist ----------
    cp = os.path.join(folder, "DESIGN_CHECKLIST.md")
    if not os.path.exists(cp):
        fail("DESIGN_CHECKLIST.md is missing (run: python3 -I scripts/checklist.py <index.html>, then fill every line)")
    else:
        lines = {}
        with open(cp, "rb") as f:
            checklist = f.read()
        for line in checklist.decode(errors="replace").splitlines():
            entry = CHECKLIST_LINE.fullmatch(line)
            if entry:
                if entry[1] in lines:
                    fail(f"duplicate checklist rule: {entry[1]}")
                lines[entry[1]] = (entry[2], entry[3].upper(), entry[4].strip())
        page_all = src + "\n" + css_extra
        n_total = n_pass = n_anch = n_na = n_fixed = 0
        ev_count = {}
        anchor_count = {}
        short = []
        missing, stale, blank, weak, fake = [], [], [], [], []
        for name in required:
            for iid, current in items_of(name):
                n_total += 1
                if iid not in lines: missing.append(iid); continue
                rule, st, ev = lines[iid]
                if rule != current: stale.append(iid); continue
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
        if stale: fail("checklist rule text changed; regenerate and review: " + ", ".join(stale[:6]))
        if blank: fail(f"{len(blank)} rules have no STATUS (PASS, FIXED or NA): " + ", ".join(blank[:6]) + (" ..." if len(blank) > 6 else ""))
        if weak: fail(f"{len(weak)} rules have weak evidence (4+ words; PASS must quote a real `snippet` or start with 'seen:' and a width): " + ", ".join(weak[:5]) + (" ..." if len(weak) > 5 else ""))
        if fake: fail(f"{len(fake)} evidence snippets are not in the page (fabricated or stale): " + "; ".join(fake[:4]))
        if short: fail(f"{len(short)} evidence snippets are under 10 characters, too generic to prove anything: " + "; ".join(short[:3]))
        overused = [a for a, c in anchor_count.items() if c > 4]
        if overused: fail(f"the same code snippet is cited as evidence for more than 4 different rules: `{overused[0][:50]}` (cite the code that actually implements each rule)")
        dup = [e for e, c in ev_count.items() if c > 6]
        if dup: fail("the same evidence text is reused more than 6 times (boilerplate): " + dup[0][:70])
        if n_total and n_na / n_total > 0.45: warn(f"{n_na} of {n_total} rules marked NA: spot-check that each reason is specific to the brief")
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
        sp = os.path.join(folder, ".gate_sample.json")
        if not os.path.exists(sp):
            fail("claim audit missing: run  python3 -I scripts/gate.py --sample <index.html> 25  after filling the checklist, check those claims and record how they were reviewed")
        else:
            try:
                with open(sp) as f:
                    sample = json.load(f)
            except (OSError, ValueError):
                sample = {}
            if not isinstance(sample, dict):
                sample = {}
            ids = sample.get("ids", [])
            if not isinstance(ids, list) or not all(isinstance(i, str) for i in ids):
                ids = []
            if not os.path.exists(cp) or sample.get("checklist") != hashlib.sha256(checklist).hexdigest():
                fail("claim audit sample is stale or invalid; draw a new sample after checklist edits")
            cm = re.search(r"## claim audit[^\n]*\n(.*?)(?=\n## |\Z)", receipt, flags=re.I | re.S)
            cbody = cm.group(1) if cm else ""
            if not cm: fail("receipt has no '## Claim audit' section")
            else:
                if not re.search(r"^reviewer:[ \t]*(independent|self)[ \t]*$", cbody, re.I | re.M):
                    fail("Claim audit must specify 'reviewer: independent' or 'reviewer: self'")
                listed = set(re.findall(r"[a-z][a-z0-9-]*:[BP]\d+\b", cbody)) & set(ids)
                if len(ids) < 20 or len(listed) < len(ids): fail(f"Claim audit lists only {len(listed)} of the {len(ids)} sampled ids")
                a = re.search(r"audited:\s*(\d+)", cbody, re.I); c = re.search(r"contradicted:\s*(\d+)", cbody, re.I)
                if not (a and c): fail("Claim audit needs the lines 'audited: N' and 'contradicted: M'")
                else:
                    if int(a.group(1)) != len(ids): fail("Claim audit count must match the current sample")
                    if int(c.group(1)) > 0: fail(f"the final claim audit still has {c.group(1)} contradicted claims: fix the page (or the claim if the rule truly holds), rerun --sample for a NEW sample, check it in a fresh review pass, and record that clean result (earlier rounds can be described in prose)")
        qm = re.search(r"## quality review[^\n]*\n(.*?)(?=\n## |\Z)", receipt, flags=re.I | re.S)
        if not qm: fail("receipt has no '## Quality review' section (see references/ambition-rules.md section 10)")
        else:
            qb = qm.group(1)
            sc = {}
            for k in ("hierarchy", "impact", "polish", "memorability", "appropriateness"):
                m = re.search(k + r"\s*:\s*([1-5])\b", qb, re.I)
                if not m: fail(f"Quality review is missing the score line '{k}: N' (1 to 5)")
                else: sc[k] = int(m.group(1))
            if len(sc) == 5:
                low_ = [k for k, v in sc.items() if v < 4]
                if low_: fail("Quality review scores below 4 for: " + ", ".join(low_) + ". Improve the page, then rescore in a fresh review pass")
                if sum(sc.values()) < 20: fail("Quality review total is under 20 of 25")
                defects = [l for l in qb.split("\n") if re.match(r"^\s*[-*]\s+\S", l) and len(l.split()) >= 5]
                if len(defects) < 3: fail("Quality review needs three concrete review observations (bullets of 5+ words)")
                if all(v == 5 for v in sc.values()): fail("all-5 scores are not credible; score strictly")
            if not re.search(r"^reviewer:[ \t]*(independent|self)[ \t]*$", qb, re.I | re.M):
                fail("Quality review must specify 'reviewer: independent' or 'reviewer: self'")
        for heading in ("Recipes used", "Impact moments"):
            section = re.search(
                rf"^## {heading}[^\n]*\n(.*?)(?=^## |\Z)", receipt, re.I | re.S | re.M
            )
            if not section or not section.group(1).strip():
                fail(f"receipt needs a '## {heading}' section explaining the design decisions")
            elif heading == "Recipes used" and not re.search(
                r"^scope:[ \t]*(editorial|task-focused)[ \t]*$", section.group(1), re.I | re.M
            ):
                fail("Recipes used must declare 'scope: editorial' or 'scope: task-focused'")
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
    structure = PageStructure()
    structure.feed(src)
    if structure.headings == 0:
        fail("no <h1> in the HTML")
    elif structure.headings > 1:
        warn(f"{structure.headings} <h1> elements in the source: verify one primary heading per visible state")
    if "<main" not in low: warn("no <main> landmark")

    for attrs in structure.images:
        if attrs.get("alt") is None:
            fail("an <img> has no alt attribute: " + (attrs.get("src") or "(no src)")[:80])
        if not (attrs.get("width") or attrs.get("height")) and "aspect-ratio" not in css.lower():
            warn("an <img> has no width/height (layout shift): " + (attrs.get("src") or "(no src)")[:80])

    # characters
    if re.search("[—–]", text): fail("em or en dash in visible text (use commas, periods or colons)")
    emoji = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⬆↔-↪]")
    if emoji.search(text) or emoji.search(css): fail("emoji or pictograph glyph found (draw icons as SVG)")
    if re.search(r"lorem ipsum", low): fail("lorem ipsum text")

    cl = css.lower()
    # visual BANs
    for m in re.finditer(r"border-(left|right)\s*:\s*(\d+(?:\.\d+)?)px\s+solid", cl):
        if float(m.group(2)) > 1: warn(f"strong side border: border-{m.group(1)} {m.group(2)}px. Verify it signals structure or state."); break
    if re.search(r"-webkit-background-clip\s*:\s*text|background-clip\s*:\s*text", cl): fail("gradient or clipped text (BAN)")
    if re.search(r"box-shadow\s*:\s*-?\d+px\s+-?\d+px\s+0(?:px)?\s+(?:0\s+)?[#rh(]", cl): warn("hard offset shadow detected: verify deliberate neobrutalist use and clear focus")
    if re.search(r"backdrop-filter\s*:", cl): warn("backdrop-filter used: only as a specific justified effect")
    if re.search(r"linear-gradient\([^)]*(purple|violet|#[0-9a-f]*8b5cf6|#7c3aed|#6366f1)", cl): warn("purple gradient detected: verify its role, contrast, and relationship to the brief")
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
    inline_css = "\n".join("{" + style.lower() + "}" for style in structure.inline_styles)
    motion_css = re.sub(r"/\*.*?\*/", "", cl + "\n" + inline_css, flags=re.S)
    motion_js = re.sub(r"/\*.*?\*/|^\s*//[^\n]*", "", js.lower(), flags=re.S | re.M)
    if has_motion_with_possible_movement(motion_css, motion_js):
        if "prefers-reduced-motion" not in motion_css and "prefers-reduced-motion" not in motion_js:
            fail("motion present but no prefers-reduced-motion handling")
        else:
            warn("motion handling found: verify the final state and reduced-motion behavior in the browser")
    if re.search(r"animation[^;]*infinite", cl) and not re.search(r"(pause|stop)", low):
        warn("an infinite animation exists with no pause control (needed if it runs over 5 seconds)")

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
        warn("testimonial-like content found: verify attribution, permission, and whether examples are clearly labeled")

    # report
    print(f"gate: {target}")
    print(f"required reads: {', '.join(required)}")
    for w in warns: print("WARN:", w)
    for f in fails: print("FAIL:", f)
    if fails:
        print(f"\nGATE FAILED ({len(fails)} fail, {len(warns)} warn). Fix every FAIL, rerun, and do not hand the work back until this passes.")
        print("Resolve automated failures. Record the review of contextual warnings and any manual exceptions in the receipt.")
        sys.exit(1)
    print(f"\nGATE PASSED ({len(warns)} warn). Now do the visual review (squint, 3-second, grayscale) before delivery.")
    sys.exit(0)

main()
