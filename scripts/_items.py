"""Shared helpers for checklist.py and gate.py: which rule files a page must satisfy and
how to enumerate every individual rule (BAN, CHECK and pre-flight items) inside them."""
import os, re
from urllib.parse import urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(ROOT, "references")

CHECKLIST_LINE = re.compile(
    r"^- (\S+) :: (.*?) :: STATUS=([A-Za-z]*)\s*;\s*EVIDENCE=(.*)$"
)

CORE = ["second-gen-slop", "craft-rules", "taste-rules", "field-rules", "layout-rules",
        "type-rules", "polish-rules", "copy-rules", "color-and-ui-physiology", "ambition-rules", "recipes"]

def local_styles(src, folder):
    styles = []
    for link in re.findall(r"<link\b[^>]*>", src, flags=re.I):
        match = re.search(r"""\bhref\s*=\s*["']([^"']+)["']""", link, re.I)
        if not match:
            continue
        href = urlsplit(match[1])
        if href.scheme or href.netloc or not href.path.lower().endswith(".css"):
            continue
        path = os.path.join(folder, href.path.lstrip("/"))
        if os.path.isfile(path):
            with open(path, encoding="utf-8", errors="replace") as f:
                styles.append(f.read())
    return "\n".join(styles)

def required_for(low):
    """low = lower-cased page source. Returns the rule files this page must satisfy."""
    req = list(CORE)
    if re.search(r"<img|<picture|<video|background-image|url\(", low): req.append("imagery-rules")
    if re.search(
        r"@keyframes|transition(?:-property)?\s*:|animation(?:-name)?\s*:|"
        r"scroll-behavior\s*:\s*smooth|behavior\s*:\s*['\"]smooth['\"]|"
        r"gsap|scrolltrigger|animation-timeline|intersectionobserver|view-?transition|\.animate\s*\(",
        low,
    ):
        req.append("motion-rules")
    if re.search(r"<(?:form|button|input|select|details|textarea)\b|role=[\"'](?:button|switch|slider|tab)[\"']|addeventlistener|onclick", low):
        req.extend(("interaction-bug-patterns", "app-ux-and-motion-rules"))
    if re.search(r"testimonial|terminal|<canvas|bento|skeleton|<table|chart|mockup", low):
        req.append("ai-generated-component-tells")
    return req

def code_of(name):
    p = os.path.join(REF, name + ".md")
    if not os.path.exists(p):
        return None
    m = re.findall(r"Receipt code:\s*([a-z0-9]+-\d{4})", open(p).read())
    return m[-1] if m else None

def items_of(name):
    """Yield (id, text) for every BAN/CHECK line and every pre-flight / checklist / audit item."""
    p = os.path.join(REF, name + ".md")
    if not os.path.exists(p):
        return []
    out, b, pf, inpf = [], 0, 0, False
    for line in open(p, errors="replace").read().split("\n"):
        if line.startswith("#"):
            inpf = bool(re.search(r"pre-?flight|checklist|audit", line, re.I))
            continue
        if re.match(r"^\s*(\d+\.\s*|[-*]\s*)?(BAN|CHECK)\b", line):
            b += 1
            t = re.sub(r"^\s*(\d+\.\s*|[-*]\s*)?", "", line).strip()
            out.append((f"{name}:B{b}", t))
        elif inpf and re.match(r"^\s*(\d+\.|[-*]|\[ \])\s+\S", line):
            pf += 1
            t = re.sub(r"^\s*(\d+\.|[-*]|\[ \])\s+", "", line).strip()
            out.append((f"{name}:P{pf}", t))
    return out
