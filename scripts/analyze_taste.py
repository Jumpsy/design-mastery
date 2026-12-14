#!/usr/bin/env python3
"""Measure the REAL design facts of the sites a user rated, and write measured design tokens.

  python3 scripts/analyze_taste.py [--ratings ~/.slopless/ratings.json] [--out ~/.slopless/taste.md]
                                   [--max-sites 40] [--chrome PATH] [--url URL ...]   (--url: just print facts)

For each loved/liked/hated site (meh is skipped) it opens the LIVE url in headless Chrome (one at a
time, 1440x900, Chrome DevTools Protocol over a tiny stdlib websocket), runs one read-only JS probe
and caches the facts in ~/.slopless/facts/<slug>.json. Then it aggregates loved vs hated into
'why' findings plus concrete design tokens, and rewrites taste.md = axis profile (from the rating
page) + '## Why (measured)' + '## Design tokens'. Only measured numbers are kept, never page images.
"""
import argparse, base64, json, os, re, shutil, socket, struct, subprocess, sys, tempfile, time, urllib.request
from collections import Counter
from pathlib import Path

HOME = Path.home() / ".slopless"
CHROMES = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "google-chrome", "chromium",
           "chromium-browser", "/Applications/Chromium.app/Contents/MacOS/Chromium"]

PROBE = r"""(()=>{
const num=v=>parseFloat(v)||0;const _cx=document.createElement('canvas').getContext('2d',{willReadFrequently:true}),_rc={};
const rgb=c=>{if(_rc[c])return _rc[c];_cx.clearRect(0,0,1,1);_cx.fillStyle='#000';_cx.fillStyle=c;_cx.fillRect(0,0,1,1);const d=_cx.getImageData(0,0,1,1).data;return _rc[c]=[d[0],d[1],d[2],d[3]/255]};
const hex=c=>{const m=rgb(c);if(m[3]<.05)return null;return '#'+m.slice(0,3).map(x=>Math.round(x).toString(16).padStart(2,'0')).join('')};
const lin=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};
const lum=c=>{const [r,g,b]=rgb(c);return .2126*lin(r)+.7152*lin(g)+.0722*lin(b)};
const cr=(a,b)=>{const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
const sat=c=>{const [r,g,b]=rgb(c).slice(0,3).map(x=>x/255);const mx=Math.max(r,g,b),mn=Math.min(r,g,b);return mx<.25||(r==0&&g==0&&b>.9)?0:(mx-mn)/mx};
const cs=e=>getComputedStyle(e);
const els=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>2&&r.height>2}).slice(0,3500);
const W=innerWidth,H=innerHeight;
const top=(o,n)=>Object.entries(o).sort((a,b)=>b[1]-a[1]).slice(0,n);
const add=(o,k,w=1)=>{o[k]=(o[k]||0)+w};
const fam={},size={},wt={},tcol={};let chars=0;
els.forEach(e=>{let t=0;e.childNodes.forEach(n=>{if(n.nodeType==3)t+=n.textContent.trim().length});if(!t)return;
  const s=cs(e);if(s.visibility=='hidden'||s.display=='none')return;chars+=t;
  add(fam,s.fontFamily.split(',')[0].replace(/["']/g,'').trim(),t);add(size,Math.round(num(s.fontSize)),t);add(wt,s.fontWeight,t);const h=hex(s.color);if(h)add(tcol,h,t)});
const body=cs(document.body),bodySize=+(top(size,1)[0]||[16])[0];
let bg=null;for(const e of [document.body,document.documentElement]){const h=hex(cs(e).backgroundColor);if(h){bg=h;break}}
const area={};els.forEach(e=>{const h=hex(cs(e).backgroundColor);if(!h)return;const r=e.getBoundingClientRect();const w=Math.max(0,Math.min(r.right,W)-Math.max(r.left,0)),hh=Math.max(0,Math.min(r.bottom,H)-Math.max(r.top,0));add(area,h,w*hh)});
{const t=Object.entries(area).sort((a,b)=>b[1]-a[1])[0];if(t&&(!bg||t[1]>W*H*.4))bg=t[0];if(!bg)bg='#ffffff'}
const h1=document.querySelector('h1'),h2=document.querySelector('h2');
const sizes=[...new Set(Object.keys(size).map(Number))].filter(x=>x>=10&&size[x]>=8).sort((a,b)=>a-b);
const ratios=[];for(let i=1;i<sizes.length;i++)ratios.push(sizes[i]/sizes[i-1]);
ratios.sort((a,b)=>a-b);
const bigText=Math.max(0,...els.filter(e=>[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim().length>1)).map(e=>num(cs(e).fontSize)));
const btns=els.filter(e=>e.tagName=='BUTTON'||e.getAttribute('role')=='button'||(e.tagName=='A'&&/btn|button|cta/i.test(e.className+'')));
const rad=e=>{const s=cs(e);const r=Math.max(num(s.borderTopLeftRadius),num(s.borderTopRightRadius));const h=e.getBoundingClientRect().height;return r>=h/2-1?9999:r};
const bs=btns.filter(b=>{const r=b.getBoundingClientRect();return r.width>40&&r.height>20&&r.height<90}).slice(0,40);
const btnRad=bs.map(rad),btnFill=bs.filter(b=>hex(cs(b).backgroundColor)).length;
const accent={};bs.forEach(b=>{const h=hex(cs(b).backgroundColor);if(h&&sat(cs(b).backgroundColor)>.25)add(accent,h)});
els.filter(e=>e.tagName=='A').slice(0,200).forEach(a=>{const c=cs(a).color;if(sat(c)>.3){const h=hex(c);if(h)add(accent,h,.3)}});
const cards=els.filter(e=>{const r=e.getBoundingClientRect(),s=cs(e);return r.width>160&&r.width<W*.7&&r.height>80&&r.height<700&&(hex(s.backgroundColor)&&hex(s.backgroundColor)!=bg||s.boxShadow!='none'||num(s.borderTopWidth)>0)}).slice(0,60);
const cardRad=cards.map(rad).filter(x=>x<9999||true);
const shadows=els.filter(e=>cs(e).boxShadow!='none'),bw={};
els.forEach(e=>{const s=cs(e);if(s.borderTopStyle=='solid'&&num(s.borderTopWidth)>0&&e.getBoundingClientRect().width>40)add(bw,Math.round(num(s.borderTopWidth)*2)/2)});
const sp=[],secPad=[];
els.slice(0,1500).forEach(e=>{const s=cs(e);['paddingTop','paddingBottom','paddingLeft','paddingRight','rowGap','columnGap'].forEach(k=>{const v=num(s[k]);if(v>=4&&v<=96)sp.push(Math.round(v))});
  if(/^(SECTION|HEADER|FOOTER|MAIN)$/.test(e.tagName)){const v=Math.max(num(s.paddingTop),num(s.paddingBottom));if(v>=16)secPad.push(Math.round(v))}});
const div=k=>sp.length?sp.filter(v=>v%k==0).length/sp.length:0;
const cw={};els.filter(e=>{const r=e.getBoundingClientRect();return r.width>500&&r.width<W-30&&r.left>10&&e.children.length>1}).forEach(e=>add(cw,Math.round(e.getBoundingClientRect().width/8)*8));
const cols={};els.filter(e=>cs(e).display=='grid').forEach(e=>{const n=cs(e).gridTemplateColumns.split(' ').filter(x=>x&&x!='none').length;if(n>1)add(cols,n)});
const imgs=els.filter(e=>e.tagName=='IMG'),area1=e=>{const r=e.getBoundingClientRect();return r.width*r.height};
const imgArea=imgs.reduce((a,e)=>a+area1(e),0),svgArea=els.filter(e=>e.tagName=='SVG'||e.tagName=='svg').reduce((a,e)=>a+area1(e),0);
const vids=els.filter(e=>e.tagName=='VIDEO'),cans=els.filter(e=>e.tagName=='CANVAS');
const gradBg=els.filter(e=>/gradient/.test(cs(e).backgroundImage)).length;
const anim=els.filter(e=>cs(e).animationName!='none').length,trans=els.filter(e=>{const d=cs(e).transitionDuration;return d&&d.split(',').some(x=>num(x)>0)}).length;
const center=h1?cs(h1).textAlign=='center':null;
const total=document.documentElement.scrollHeight;
const c0=tcol&&top(tcol,1)[0]?top(tcol,1)[0][0]:'#000000';
return {title:document.title,page_h:total,
 fonts:top(fam,3),sizes:top(size,6),weights:top(wt,3),body_px:bodySize,
 h1_px:h1?Math.round(num(cs(h1).fontSize)):null,h1_weight:h1?+cs(h1).fontWeight:null,h2_px:h2?Math.round(num(cs(h2).fontSize)):null,
 display_px:Math.round(bigText),scale_ratio:ratios.length?+ratios[Math.floor(ratios.length/2)].toFixed(3):null,
 h1_family:h1?cs(h1).fontFamily.split(',')[0].replace(/["']/g,'').trim():null,h1_center:center,
 bg,text:c0,contrast:+cr(bg,c0).toFixed(1),dark:lum(bg)<.25,bg_area:top(area,4),accent:top(accent,3),
 btn_radius:btnRad,btn_fill_frac:bs.length?btnFill/bs.length:null,btn_upper:bs.filter(b=>cs(b).textTransform=='uppercase').length,btn_n:bs.length,
 card_radius:cardRad,shadow_frac:+(shadows.length/Math.max(1,els.length)).toFixed(4),shadow_n:shadows.length,shadow_sample:shadows[0]?cs(shadows[0]).boxShadow.slice(0,90):null,
 border_w:top(bw,3),n_cards:cards.length,
 space_div8:+div(8).toFixed(2),space_div4:+div(4).toFixed(2),section_pad:secPad.sort((a,b)=>a-b)[Math.floor(secPad.length/2)]||null,
 container_w:(top(cw,1)[0]||[null])[0],grid_cols:top(cols,2),
 img_frac:+(imgArea/(W*Math.max(total,H))).toFixed(3),svg_frac:+(svgArea/(W*Math.max(total,H))).toFixed(3),videos:vids.length,canvases:cans.length,grad_bgs:gradBg,
 anim_n:anim,trans_n:trans,web_anims:document.getAnimations?document.getAnimations().length:0,uppercase_text:els.filter(e=>cs(e).textTransform=='uppercase').length};
})()"""


# ---------------------------------------------------------------- tiny CDP client (stdlib only)
class WS:
    def __init__(self, url):
        m = re.match(r"ws://([^:/]+):(\d+)(/.*)", url)
        self.s = socket.create_connection((m[1], int(m[2])), timeout=40)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f"GET {m[3]} HTTP/1.1\r\nHost: {m[1]}:{m[2]}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                        f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        buf = b""
        while b"\r\n\r\n" not in buf: buf += self.s.recv(1024)
        if b" 101 " not in buf.split(b"\r\n")[0] + b" ": raise RuntimeError("ws handshake failed")
        self.buf = buf.split(b"\r\n\r\n", 1)[1]; self.id = 0

    def _read(self, n):
        while len(self.buf) < n:
            c = self.s.recv(1 << 16)
            if not c: raise ConnectionError("closed")
            self.buf += c
        r, self.buf = self.buf[:n], self.buf[n:]; return r

    def send(self, method, params=None):
        self.id += 1
        data = json.dumps({"id": self.id, "method": method, "params": params or {}}).encode()
        mask = os.urandom(4); n = len(data)
        hdr = bytes([0x81]) + (bytes([0x80 | n]) if n < 126 else bytes([0x80 | 126]) + struct.pack(">H", n) if n < 65536 else bytes([0x80 | 127]) + struct.pack(">Q", n))
        self.s.sendall(hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))
        return self.id

    def recv(self):
        msg = b""
        while True:
            b1, b2 = self._read(2); n = b2 & 0x7F
            if n == 126: n = struct.unpack(">H", self._read(2))[0]
            elif n == 127: n = struct.unpack(">Q", self._read(8))[0]
            p = self._read(n); op = b1 & 0x0F
            if op == 8: raise ConnectionError("closed")
            if op in (0, 1, 2): msg += p
            if b1 & 0x80 and op in (0, 1, 2): return json.loads(msg)

    def call(self, method, params=None, wait=40):
        i = self.send(method, params); end = time.time() + wait
        while time.time() < end:
            m = self.recv()
            if m.get("id") == i: return m
        raise TimeoutError(method)


def find_chrome(p):
    for c in ([p] if p else CHROMES):
        w = shutil.which(c) or (c if os.path.exists(c) else None)
        if w: return w
    sys.exit("No Chrome/Chromium found. Pass --chrome PATH.")


def probe_url(chrome, url):
    prof = tempfile.mkdtemp()
    proc = subprocess.Popen([chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", f"--user-data-dir={prof}",
                             "--remote-debugging-port=0", "--window-size=1440,900", "about:blank"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        pf = Path(prof) / "DevToolsActivePort"
        for _ in range(100):
            if pf.exists() and len(pf.read_text().split()) >= 2: break
            time.sleep(.2)
        port = pf.read_text().split()[0]
        tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=10))
        tab = next(t for t in tabs if t["type"] == "page")
        ws = WS(tab["webSocketDebuggerUrl"])
        ws.call("Page.enable"); ws.call("Emulation.setDeviceMetricsOverride", {"width": 1440, "height": 900, "deviceScaleFactor": 1, "mobile": False})
        ws.send("Page.navigate", {"url": url})
        end = time.time() + 30
        while time.time() < end:
            try: m = ws.recv()
            except socket.timeout: break
            if m.get("method") == "Page.loadEventFired": break
        time.sleep(2.5)  # let fonts/hydration settle
        r = ws.call("Runtime.evaluate", {"expression": PROBE, "returnByValue": True})
        return r["result"]["result"].get("value")
    finally:
        proc.terminate()
        try: proc.wait(8)
        except Exception: proc.kill()
        shutil.rmtree(prof, ignore_errors=True)


# ---------------------------------------------------------------- aggregation
def wmed(vals):  # vals: [(value, weight)] -> weighted median
    vals = sorted((v, w) for v, w in vals if v is not None)
    if not vals: return None
    half = sum(w for _, w in vals) / 2; acc = 0
    for v, w in vals:
        acc += w
        if acc >= half: return v


def wmode(pairs):
    c = Counter()
    for k, w in pairs:
        if k is not None: c[k] += w
    return c.most_common(1)[0][0] if c else None


def feats(f):
    br = f.get("btn_radius") or []; cr = f.get("card_radius") or []
    med = lambda a: sorted(a)[len(a) // 2] if a else None
    return {"h1_px": f.get("h1_px") or f.get("display_px"), "body_px": f.get("body_px"), "scale_ratio": f.get("scale_ratio"),
            "h1_weight": f.get("h1_weight"), "btn_radius": med(br), "card_radius": med(cr),
            "border_w": float((f.get("border_w") or [[None]])[0][0]) if f.get("border_w") else None, "shadow_frac": f.get("shadow_frac"),
            "section_pad": f.get("section_pad"), "container_w": int(f["container_w"]) if f.get("container_w") else None, "contrast": f.get("contrast"),
            "img_frac": f.get("img_frac"), "anim_n": (f.get("anim_n") or 0) + (f.get("web_anims") or 0),
            "dark": 1 if f.get("dark") else 0, "center": 1 if f.get("h1_center") else 0,
            "base8": f.get("space_div8"), "uppercase": min(1, (f.get("uppercase_text") or 0) / 20)}


def snap(v, opts):
    return min(opts, key=lambda o: abs(o - v))


def aggregate(rows):
    """rows: [(name, rating, facts)] -> (why_lines, tokens)"""
    love = [(n, r, f) for n, r, f in rows if r > 0]; hate = [(n, r, f) for n, r, f in rows if r < 0]
    L = {k: [] for k in feats({})}; Hh = {k: [] for k in feats({})}
    for grp, dst in ((love, L), (hate, Hh)):
        for n, r, f in grp:
            for k, v in feats(f).items():
                if v is not None: dst[k].append((v, abs(r)))
    m = lambda d, k: wmed(d[k])
    def line(label, k, fmt, tol=.25, unit=""):
        a, b = m(L, k), m(Hh, k)
        if a is None: return None
        s = f"- {label}: loved {fmt(a)}{unit}"
        if b is not None:
            same = abs(a - b) <= tol * max(abs(a), abs(b), 1e-9)
            s += f" vs hated {fmt(b)}{unit}" + (" (no real difference)" if same else "")
        return s
    why = [f"Measured from {len(love)} loved/liked and {len(hate)} hated sites (live pages, 1440px wide)."]
    f0 = lambda x: f"{x:.0f}"; f1 = lambda x: f"{x:.1f}"; f2 = lambda x: f"{x:.2f}"; pc = lambda x: f"{x*100:.0f}%"
    for t in [line("display/h1 size", "h1_px", f0, unit="px"), line("body size", "body_px", f0, .15, "px"),
              line("type scale ratio (median step)", "scale_ratio", f2, .06), line("h1 weight", "h1_weight", f0, .15),
              line("button radius", "btn_radius", f0, .5, "px"), line("card radius", "card_radius", f0, .5, "px"),
              line("border width", "border_w", f1, .3, "px"), line("share of elements with shadow", "shadow_frac", lambda x: f"{x*100:.1f}%", .4),
              line("section padding", "section_pad", f0, .25, "px"), line("content container width", "container_w", f0, .2, "px"),
              line("text/background contrast", "contrast", f1, .2, ":1"), line("image area / page", "img_frac", pc, .35),
              line("animations running on load", "anim_n", f0, .5), line("on a dark background", "dark", pc, .2),
              line("centered h1", "center", pc, .2), line("spacing on an 8px grid", "base8", pc, .15), line("uppercase text", "uppercase", pc, .4)]:
        if t: why.append(t)
    famL = wmode([(f.get("h1_family"), abs(r)) for _, r, f in love]); famLb = wmode([((f.get("fonts") or [[None]])[0][0], abs(r)) for _, r, f in love])
    famH = wmode([(f.get("h1_family"), abs(r)) for _, r, f in hate])
    if famL: why.append(f"- display font: loved {famL}" + (f" (body {famLb})" if famLb and famLb != famL else "") + (f" vs hated {famH}" if famH and famH != famL else ""))
    bgL = wmode([(f.get("bg"), abs(r)) for _, r, f in love]); bgH = wmode([(f.get("bg"), abs(r)) for _, r, f in hate])
    if bgL: why.append(f"- page background: loved {bgL}" + (f" vs hated {bgH}" if bgH and bgH != bgL else ""))
    acc = Counter()
    for _, r, f in love:
        for h, w in f.get("accent") or []: acc[h] += w * abs(r)
    if acc: why.append("- accent colors in loved sites: " + ", ".join(h for h, _ in acc.most_common(3)))
    mo = m(L, "anim_n"); why.append("- motion: " + ("loved sites animate on load (subtle motion is welcome)" if (mo or 0) >= 4 else "loved sites are mostly static (keep motion minimal)"))

    # tokens from the loved set
    tok = {}
    tx = wmode([(f.get("text"), abs(r)) for _, r, f in love])
    surf = Counter()
    for _, r, f in love:
        for h, a in (f.get("bg_area") or [])[:3]: surf[h] += r
    surfs = [h for h, _ in surf.most_common(4) if h != bgL][:2]
    tok["palette"] = {"background": bgL, "text": tx, "surface": surfs, "accent": [h for h, _ in acc.most_common(2)] or None}
    sr = m(L, "scale_ratio"); sr = snap(sr, [1.125, 1.2, 1.25, 1.333, 1.414, 1.5, 1.618]) if sr else 1.25
    h1 = m(L, "h1_px") or 64; bp = m(L, "body_px") or 16
    tok["type"] = {"display_font": famL, "body_font": famLb or famL, "h1_px": round(h1), "body_px": round(bp), "scale_ratio": sr,
                   "display_weight": round((m(L, "h1_weight") or 600) / 100) * 100,
                   "steps_px": [round(bp * sr ** i) for i in range(-1, 6)]}
    tok["radii"] = {"button": m(L, "btn_radius"), "card": m(L, "card_radius")}
    b8 = m(L, "base8") or 0
    sp = m(L, "section_pad") or 80
    tok["spacing"] = {"base_px": 8 if b8 >= .6 else 4, "section_padding_px": round(sp), "max_width_px": m(L, "container_w")}
    sh = m(L, "shadow_frac") or 0
    tok["borders_shadows"] = {"border_px": m(L, "border_w"), "shadows": "none/rare" if sh < .005 else "subtle" if sh < .03 else "layered"}
    tok["motion"] = "subtle" if (mo or 0) >= 4 else "minimal"
    tok["avoid"] = [x for x in (
        f"background {bgH}" if bgH and bgH != bgL else None,
        f"display font {famH}" if famH and famH != famL else None,
        f"button radius ~{round(m(Hh,'btn_radius'))}px" if m(Hh, "btn_radius") is not None and m(L, "btn_radius") is not None and abs(m(Hh, "btn_radius") - m(L, "btn_radius")) > 6 else None) if x]
    return why, tok


def tokens_md(t):
    p, ty, r, s, b = t["palette"], t["type"], t["radii"], t["spacing"], t["borders_shadows"]
    rad = lambda v: "n/a" if v is None else ("pill" if v >= 999 else f"{round(v)}px")
    L = ["## Design tokens (use these when designing for this user)",
         f"- palette: background {p['background']}, text {p['text']}" + (f", surfaces {', '.join(p['surface'])}" if p['surface'] else "") + (f", accent {', '.join(p['accent'])}" if p['accent'] else ", no strong accent (stay neutral)"),
         f"- type: display {ty['display_font']} (weight {ty['display_weight']}), body {ty['body_font']}; h1 {ty['h1_px']}px, body {ty['body_px']}px, scale x{ty['scale_ratio']}: {', '.join(map(str, ty['steps_px']))}px",
         f"- radii: buttons {rad(r['button'])}, cards {rad(r['card'])}",
         f"- spacing: {s['base_px']}px base grid, section padding ~{s['section_padding_px']}px" + (f", content max-width ~{s['max_width_px']}px" if s['max_width_px'] else ""),
         f"- borders/shadows: {b['border_px'] or 0}px borders, shadows {b['shadows']}",
         f"- motion: {t['motion']}"]
    if t.get("avoid"): L.append("- avoid: " + "; ".join(t["avoid"]))
    L.append("These are measured defaults from sites the user loved. Use them for open choices; the brief, accessibility and the anti-slop rules still win.")
    return "\n".join(L)


def load_ratings(path):
    j = json.loads(Path(path).read_text())
    return j["ratings"], j.get("md", "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ratings", default=str(HOME / "ratings.json")); ap.add_argument("--out", default=str(HOME / "taste.md"))
    ap.add_argument("--facts", default=str(HOME / "facts")); ap.add_argument("--max-sites", type=int, default=40)
    ap.add_argument("--chrome"); ap.add_argument("--url", nargs="*"); ap.add_argument("--status", help="optional status.json to update progress")
    a = ap.parse_args(); chrome = find_chrome(a.chrome); fd = Path(a.facts); fd.mkdir(parents=True, exist_ok=True)
    if a.url:
        for u in a.url: print(json.dumps({u: probe_url(chrome, u)}, indent=1)); time.sleep(1)
        return
    ratings, md = load_ratings(a.ratings)
    per = {}  # site -> best-signal rating (sum across its items), url
    for r in ratings:
        d = per.setdefault(r["site"], {"name": r["name"], "url": r["url"], "r": 0}); d["r"] += r["rating"]
    ranked = sorted([(s, d) for s, d in per.items() if d["r"] != 0], key=lambda x: -abs(x[1]["r"]))[:a.max_sites]
    rows = []
    for i, (slug, d) in enumerate(ranked, 1):
        fp = fd / f"{slug}.json"
        if fp.exists() and time.time() - fp.stat().st_mtime < 30 * 86400: facts = json.loads(fp.read_text())
        else:
            print(f"[{i}/{len(ranked)}] probing {d['url']}", flush=True)
            if a.status: Path(a.status).write_text(json.dumps({"progress": f"{i} of {len(ranked)}"}))
            try: facts = probe_url(chrome, d["url"])
            except Exception as e: print(f"   failed {slug}: {e}"); facts = None
            if facts: fp.write_text(json.dumps(facts))
            time.sleep(1.5)
        if facts: rows.append((d["name"], d["r"], facts))
    if not rows: sys.exit("no site could be measured")
    why, tok = aggregate(rows)
    axis = md.split("\nJSON:")[0].rstrip() if md else "# Design taste profile"
    jline = ("JSON: " + md.split("\nJSON:")[1].strip()) if "\nJSON:" in md else ""
    out = f"{axis}\n\n## Why (measured)\n" + "\n".join(why) + "\n\n" + tokens_md(tok) + f"\n\nTOKENS: {json.dumps(tok)}\n" + (f"\n{jline}\n" if jline else "")
    Path(a.out).write_text(out); print(f"wrote {a.out} from {len(rows)} measured sites")


if __name__ == "__main__":
    main()
