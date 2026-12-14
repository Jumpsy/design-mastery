#!/usr/bin/env python3
"""Build the real-UI taste quiz locally.

Reads references/taste-quiz-sites.json (URLs, names, tags, pairs; no images), screenshots each live
site with headless Chrome on THIS machine (1440x900, one at a time), downscales to ~900px JPEG and
writes ONE self-contained HTML page. Screenshots stay in a local cache; nothing third-party is
shipped or uploaded. Sites that block or fail are dropped, and pairs that lose a site are skipped.

  python3 scripts/build_taste_quiz.py [--out PATH] [--cache DIR] [--chrome PATH] [--limit N]
Default out: ~/.slopless/taste-quiz.html   Default cache: ~/.slopless/quiz-shots

Rate mode: `--mode rate --count 10|20|100|200` builds a scrolling love/like/meh/hate page of N items,
a mix of full-page screenshots and cropped UI components (hero, nav bar, content section, lower
section) cut from one tall 1440x2700 screenshot per site. Only the sampled sites are shot (2 Chrome
at a time, throttled). Default out: ~/.slopless/taste-rate-N.html
"""
import argparse, base64, io, json, math, os, random, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "references" / "taste-quiz-sites.json"
CHROMES = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "google-chrome", "chromium",
           "chromium-browser", "chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium"]
AXES = ["density", "type", "temp", "mode", "corners", "depth", "palette", "layout", "imagery", "scale",
        "edges", "grid", "buttons", "texture", "nav", "tone", "gradient", "icons", "mono", "finish"]
LABELS = {"spacious": "Roomy", "dense": "Tight and compact", "serif": "Serif", "sans": "Sans", "warm": "Warm paper",
          "cool": "Cool and crisp", "light": "Light", "dark": "Dark", "sharp": "Sharp corners", "round": "Rounded corners",
          "flat": "Flat", "layered": "Shadows and layers", "restrained": "Neutral with one accent", "colorful": "Colorful",
          "centered": "Centered", "left": "Left-aligned", "photo": "Photography", "illustration": "Illustration", "3d": "3D renders", "abstract": "Abstract gradients",
          "oversized": "Huge headline", "modest": "Modest headline", "outlined": "Outlined cards", "filled": "Filled cards",
          "strict": "Strict grid", "loose": "Loose and broken grid", "pill": "Pill buttons", "rect": "Rectangular buttons",
          "textured": "Paper and grain", "clean": "Clean digital", "minimal": "Simple top bar", "rich": "Rich navigation",
          "plain": "Plain and direct copy", "playful": "Playful copy", "solid": "Solid fills", "gradient": "Gradients",
          "line": "Line icons", "mono": "Monospace accents", "technical": "Monospace accents", "humanist": "Humanist type",
          "raw": "Raw and bold", "refined": "Refined and calm"}


def find_chrome(p):
    for c in ([p] if p else CHROMES):
        w = shutil.which(c) or (c if os.path.exists(c) else None)
        if w:
            return w
    sys.exit("No Chrome/Chromium found. Pass --chrome PATH.")


def shoot(chrome, url, out, size="1440,900"):
    prof = tempfile.mkdtemp()
    try:
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                        f"--user-data-dir={prof}", f"--window-size={size}", "--virtual-time-budget=9000",
                        f"--screenshot={out}", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    except subprocess.TimeoutExpired:
        pass
    finally:
        shutil.rmtree(prof, ignore_errors=True)
    return Path(out).exists() and Path(out).stat().st_size > 5000


def to_jpeg_b64(png):
    try:
        from PIL import Image
        im = Image.open(png).convert("RGB")
        im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=70, optimize=True)
        return base64.b64encode(buf.getvalue()).decode()
    except ImportError:  # macOS fallback
        tmp = tempfile.mktemp(suffix=".jpg")
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "70", "--resampleWidth", "900",
                        str(png), "--out", tmp], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        b = base64.b64encode(Path(tmp).read_bytes()).decode(); os.unlink(tmp); return b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["pair", "rate"], default="pair")
    ap.add_argument("--count", type=int, default=20, help="rate mode: 10, 20, 100 or 200 items")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--more", type=int, default=0, help="rate mode: extra items written to <out>.more.json for +50 batches")
    ap.add_argument("--out", default=str(Path.home() / ".slopless" / "taste-quiz.html"))
    ap.add_argument("--cache", default=str(Path.home() / ".slopless" / "quiz-shots"))
    ap.add_argument("--chrome"); ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--data", default=str(DATA))
    a = ap.parse_args()
    d = json.loads(Path(a.data).read_text())
    chrome = find_chrome(a.chrome)
    cache = Path(a.cache); cache.mkdir(parents=True, exist_ok=True)
    if a.mode == "rate":
        return main_rate(a, d, chrome, cache)
    needed = {s for p in d["pairs"] for s in (p["a"], p["b"])}
    sites = {s["slug"]: s for s in d["sites"] if s["slug"] in needed}
    if a.limit: sites = dict(list(sites.items())[:a.limit])
    ok = {}
    for n, (slug, s) in enumerate(sites.items(), 1):
        png = cache / f"{slug}.png"
        if not (png.exists() and png.stat().st_size > 5000):
            print(f"[{n}/{len(sites)}] shooting {s['url']}", flush=True)
            if not shoot(chrome, s["url"], str(png)):
                print(f"   dropped {slug} (no screenshot)"); continue
            time.sleep(1)
        ok[slug] = {"name": s["name"], "tags": s["tags"], "img": to_jpeg_b64(png)}
    pairs = [p for p in d["pairs"] if p["a"] in ok and p["b"] in ok]
    print(f"{len(ok)} sites, {len(pairs)}/{len(d['pairs'])} pairs usable")
    if not pairs: sys.exit("no usable pairs")
    payload = {"sites": ok, "pairs": pairs, "axes": AXES, "labels": LABELS}
    html = TEMPLATE.replace("__DATA__", json.dumps(payload).replace("</", "<\\/")).replace("__N__", str(len(pairs)))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(html)
    print(f"wrote {a.out} ({Path(a.out).stat().st_size/1e6:.1f} MB)")


# ---------------------------------------------------------------- rate mode
TALL = (1440, 2700)
# kind -> (label, crop box in the 1440x2700 shot, output width, JPEG quality, axes the item informs; None = every tagged axis)
KINDS = {
    "page":    ("Full page", (0, 0, 1440, 2700), 520, 62, None),
    "hero":    ("Hero", (0, 0, 1440, 900), 860, 68,
                ["density", "type", "temp", "mode", "palette", "layout", "imagery", "scale", "gradient", "tone", "finish", "buttons", "texture"]),
    "nav":     ("Navigation bar", (0, 0, 1440, 150), 980, 70,
                ["nav", "type", "mode", "temp", "buttons", "corners", "mono", "icons", "palette"]),
    "section": ("Content section", (0, 900, 1440, 1800), 860, 68,
                ["density", "layout", "grid", "edges", "corners", "depth", "imagery", "icons", "texture", "type", "mono", "mode"]),
    "lower":   ("Lower section", (0, 1800, 1440, 2700), 860, 68,
                ["grid", "edges", "corners", "depth", "icons", "density", "texture", "buttons", "mono", "mode", "scale"]),
}
QUOTA = {"page": .30, "hero": .22, "section": .20, "lower": .15, "nav": .13}
BUDGET = 14.5e6  # bytes of embedded base64 before quality is stepped down


def item_axes(site, kind):
    want = KINDS[kind][4]
    return [ax for ax in (want or AXES) if site["tags"].get(ax) not in (None, "neutral")]


def sample(sites, n, seed, exclude=(), used0=()):
    """Pick n (slug, kind) items: kind quotas, per-site cap, greedy coverage of every (axis, value)."""
    rnd = random.Random(seed)
    pool = [s for s in sites if s["slug"] not in exclude]
    cap = max(1, math.ceil(n / max(1, len(pool))))
    kinds = []
    for k, q in sorted(QUOTA.items(), key=lambda kv: -kv[1]):
        kinds += [k] * round(n * q)
    while len(kinds) < n: kinds.append("page")
    kinds = kinds[:n]
    seen, per_site, used, out = {}, {}, set(used0), []
    for k in kinds:
        best, bs = None, -1
        for s in pool:
            if (s["slug"], k) in used or per_site.get(s["slug"], 0) >= cap: continue
            gain = sum(1 / (1 + seen.get((ax, s["tags"][ax]), 0)) for ax in item_axes(s, k))
            gain += rnd.random() * .6 - per_site.get(s["slug"], 0) * .4
            if gain > bs: best, bs = s, gain
        if not best: break
        for ax in item_axes(best, k):
            seen[(ax, best["tags"][ax])] = seen.get((ax, best["tags"][ax]), 0) + 1
        used.add((best["slug"], k)); per_site[best["slug"]] = per_site.get(best["slug"], 0) + 1
        out.append((best["slug"], k))
    rnd.shuffle(out)
    for i in range(1, len(out)):  # no same site back to back
        if out[i][0] == out[i - 1][0]:
            for j in range(i + 1, len(out)):
                if out[j][0] != out[i - 1][0] and (j + 1 >= len(out) or out[j][0] != out[i][0]):
                    out[i], out[j] = out[j], out[i]; break
    return out


def crop_b64(png, kind, scale=1.0):
    from PIL import Image
    label, box, w, q, _ = KINDS[kind]
    im = Image.open(png).convert("RGB")
    im = im.crop((box[0], box[1], box[2], min(box[3], im.height)))
    w = round(w * scale)
    im = im.resize((w, max(1, round(im.height * w / im.width))), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=max(40, round(q * scale)), optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def main_rate(a, d, chrome, cache):
    try: import PIL  # noqa
    except ImportError: sys.exit("Rate mode needs Pillow: pip3 install pillow")
    if a.count not in (10, 20, 100, 200): print(f"note: count {a.count} is non-standard (10/20/100/200)")
    by = {s["slug"]: s for s in d["sites"]}
    failed = set()
    while True:
        items = sample(d["sites"], a.count, a.seed, failed)
        more = sample(d["sites"], a.more, a.seed + 1, failed, set(items)) if a.more else []
        need = sorted({s for s, _ in items + more})
        todo = [s for s in need if not (cache / f"{s}.tall.png").exists() or (cache / f"{s}.tall.png").stat().st_size < 5000]
        print(f"{len(items)}+{len(more)} items from {len(need)} sites, {len(todo)} to shoot", flush=True)
        def job(slug):
            time.sleep(1.5)  # throttle: max 2 Chrome at once, small gap between shots
            ok = shoot(chrome, by[slug]["url"], str(cache / f"{slug}.tall.png"), f"{TALL[0]},{TALL[1]}")
            print(("   shot " if ok else "   dropped ") + slug, flush=True); return slug, ok
        with ThreadPoolExecutor(2) as ex:
            bad = {s for s, ok in ex.map(job, todo) if not ok}
        if not bad: break
        failed |= bad
    def encode(lst, base, scale):
        return [{"id": base + i, "site": s, "name": by[s]["name"], "url": by[s]["url"], "kind": k, "label": KINDS[k][0],
                 "axes": item_axes(by[s], k), "tags": by[s]["tags"], "img": crop_b64(cache / f"{s}.tall.png", k, scale)}
                for i, (s, k) in enumerate(lst)]
    scale = 1.0
    for _ in range(4):
        data = encode(items, 0, scale)
        tot = sum(len(x["img"]) for x in data)
        if tot <= BUDGET: break
        scale *= .85; print(f"{tot/1e6:.1f} MB too large, re-encoding at scale {scale:.2f}")
    payload = {"items": data, "axes": AXES, "labels": LABELS, "n": len(data), "more": len(more)}
    mins = {10: "2", 20: "4", 100: "15", 200: "30"}.get(len(data), str(max(1, round(len(data) * .15))))
    html = (RATE_TEMPLATE.replace("__DATA__", json.dumps(payload).replace("</", "<\\/"))
            .replace("__N__", str(len(data))).replace("__MINS__", mins))
    out = Path(a.out) if a.out != str(Path.home() / ".slopless" / "taste-quiz.html") else Path.home() / ".slopless" / f"taste-rate-{a.count}.html"
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(html)
    if more:  # batches of 50 served by serve_taste_quiz.py at /more.json?b=K
        out.with_suffix(".more.json").write_text(json.dumps(encode(more, len(data), scale * .9)).replace("</", "<\\/"))
    kc = {}
    for x in data: kc[x["kind"]] = kc.get(x["kind"], 0) + 1
    print(f"wrote {out} ({out.stat().st_size/1e6:.1f} MB, {len(data)} items, kinds {kc})")


RATE_TEMPLATE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Slopless: rate __N__</title>
<meta name="claude:search" content="A scrolling visual taste rating page. Real website screenshots and cropped UI components (heroes, navigation bars, sections) appear one at a time and you rate each one love, like, meh or hate. It shows a progress counter, lets you finish at any time, and writes a design taste profile you can paste back to Claude. Also called a UI taste test or design preference rating.">
<style>
:root{--ink:#17140f;--mute:#6b665c;--line:#e3ded2;--bg:#f7f4ec}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}
button{font-family:inherit}
.wrap{max-width:980px;margin:0 auto;padding:24px 18px 90px}
h1{font:600 26px/1.2 ui-serif,Georgia,serif;margin:0 0 6px;letter-spacing:-.01em}
.sub{color:var(--mute);margin:0 0 14px}
.top{position:sticky;top:0;background:var(--bg);padding:10px 0 8px;z-index:5;border-bottom:1px solid var(--line)}
.bar{height:5px;background:var(--line);border-radius:5px;overflow:hidden;margin:0 0 6px}
.bar i{display:block;height:100%;background:var(--ink);width:0;transition:width .25s}
.meta{display:flex;justify-content:space-between;align-items:center;color:var(--mute);font-size:14px}
.card{margin:0 0 34px;min-height:260px;content-visibility:auto;contain-intrinsic-size:auto 640px}
.tag{display:flex;gap:10px;align-items:baseline;margin:0 0 8px}
.tag b{font:600 17px/1.3 ui-serif,Georgia,serif}.tag span{font-size:12px;color:var(--mute);border:1px solid var(--line);border-radius:999px;padding:1px 10px;background:#fff}
.tag em{margin-left:auto;font-style:normal;font-size:12px;color:var(--mute)}
.shot{background:#fff;border:1px solid var(--line);border-radius:12px;padding:6px;overflow:hidden}
.shot img{display:block;width:100%;height:auto;border-radius:7px;min-height:80px;background:#eee9dd}
.card.page .shot{max-width:560px}
.rate{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:12px}
@media(max-width:520px){.rate{grid-template-columns:1fr 1fr}}
.rate button{font-weight:600;font-size:17px;min-height:64px;border-radius:12px;border:2px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;transition:transform .08s,border-color .1s,background .1s}
.rate button:hover,.rate button:focus-visible{border-color:#8f8977;outline:none}
.rate button:active{transform:scale(.97)}
.rate small{display:block;font-weight:400;font-size:11px;color:var(--mute);margin-top:4px}
.rate button.on{background:var(--ink);color:#fff;border-color:var(--ink)}.rate button.on small{color:#cfc9ba}
.rate button[data-r="-2"].on{background:#8a2c1f;border-color:#8a2c1f}
.rate button[data-r="2"].on{background:#1f5c3a;border-color:#1f5c3a}
pre{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px;white-space:pre-wrap;word-break:break-word;font:13px/1.55 ui-monospace,Menlo,monospace;max-height:520px;overflow:auto}
.cta{font-weight:600;font-size:16px;background:var(--ink);color:#fff;border:1px solid var(--ink);border-radius:10px;padding:13px 20px;margin:6px 8px 14px 0;cursor:pointer}
.cta.ghost{background:#fff;color:var(--ink)}
.cta.sm{padding:6px 14px;margin:0;font-size:14px;border-radius:999px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 18px}
.chips span{border:1px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;font-size:14px}
.chips.hate span{border-color:#d9b3ac}
#res{display:none;padding-top:14px}
#msg{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:0 0 16px}
</style>
</head>
<body>
<div class="wrap">
<h1>Design taste: rate __N__</h1>
<p class="sub">Real websites and cropped UI parts. Scroll and rate each one: Love, Like, Meh or Hate (keys 1 to 4). About __MINS__ minutes. Stop whenever you like with Finish now; more ratings just sharpen the result.</p>
<div class="top"><div class="bar"><i id="pb"></i></div><div class="meta"><span id="cnt">0 of __N__ rated</span><button class="cta sm ghost" id="fin">Finish now</button></div></div>
<div id="feed"></div>
<div id="res"></div>
</div>
<script>
const D=__DATA__;
const {axes,labels}=D;let items=D.items.slice();
const R=[['2','Love','+2'],['1','Like','+1'],['0','Meh','0'],['-2','Hate','-2']];
const rating={};
const feed=document.getElementById('feed');
const OPP={density:['spacious','dense'],type:['serif','sans'],temp:['warm','cool'],mode:['light','dark'],corners:['sharp','round'],depth:['flat','layered'],palette:['restrained','colorful'],layout:['centered','left'],scale:['oversized','modest'],edges:['outlined','filled'],grid:['strict','loose'],buttons:['pill','rect'],texture:['textured','clean'],nav:['minimal','rich'],tone:['plain','playful'],gradient:['solid','gradient'],finish:['raw','refined'],mono:['technical','humanist']};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const im=e.target;im.src=im.dataset.src;io.unobserve(im)}}),{rootMargin:'1800px 0px'});
function addCards(list){
  list.forEach(it=>{
    const c=document.createElement('section');c.className='card '+it.kind;c.id='c'+it.id;
    c.innerHTML=`<div class="tag"><b>${it.name}</b><span>${it.label}</span><em>${it.id+1}</em></div><div class="shot"><img alt="${it.label} from ${it.name}" decoding="async" data-src="data:image/jpeg;base64,${it.img}"></div><div class="rate">${R.map(r=>`<button data-r="${r[0]}">${r[1]}<small>${r[2]}</small></button>`).join('')}</div>`;
    c.querySelectorAll('button').forEach(b=>b.onclick=()=>pick(it.id,+b.dataset.r));
    feed.appendChild(c);io.observe(c.querySelector('img'));
  });
}
addCards(items);
const total=()=>items.length;
function pick(id,r){
  rating[id]=r;const c=document.getElementById('c'+id);
  c.querySelectorAll('button').forEach(b=>b.classList.toggle('on',+b.dataset.r===r));
  update();post(false);
  const nx=items.find(x=>rating[x.id]===undefined&&x.id>id);
  if(nx)setTimeout(()=>document.getElementById('c'+nx.id).scrollIntoView({behavior:'smooth',block:'start'}),160);
  else if(Object.keys(rating).length==total())finish();
}
function update(){const n=Object.keys(rating).length;document.getElementById('pb').style.width=n/total()*100+'%';document.getElementById('cnt').textContent=n+' of '+total()+' rated'}
addEventListener('keydown',e=>{const k={'1':2,'2':1,'3':0,'4':-2}[e.key];if(k===undefined)return;
  const cs=[...document.querySelectorAll('.card')];
  const cur=cs.find(c=>{const b=c.getBoundingClientRect();return b.bottom>140&&b.top<innerHeight*.6});if(cur)pick(+cur.id.slice(1),k)});
function ratings(){return items.filter(x=>rating[x.id]!==undefined).map(x=>({id:x.id,site:x.site,name:x.name,url:x.url,kind:x.kind,rating:rating[x.id]}))}
function score(){
  const rated=ratings();const v={},tv={};axes.forEach(a=>v[a]={});
  const byId=Object.fromEntries(items.map(x=>[x.id,x]));
  rated.forEach(r=>{const it=byId[r.id];it.axes.forEach(ax=>{
    const val=it.tags[ax];v[ax][val]=(v[ax][val]||0)+r.rating;tv[ax+':'+val]=(tv[ax+':'+val]||0)+r.rating;
    if(r.rating<0&&OPP[ax]&&OPP[ax].includes(val)){const o=OPP[ax].find(x=>x!==val);v[ax][o]=(v[ax][o]||0)+(-r.rating)/2}
  })});
  const thr=Math.max(1,Math.min(3,Math.round(rated.length/15)));
  const prof={};
  axes.forEach(ax=>{const e=Object.entries(v[ax]).sort((a,b)=>b[1]-a[1]);
    const top=e[0],sec=e[1]?e[1][1]:0;
    prof[ax]=(top&&top[1]>=thr&&top[1]-Math.max(sec,0)>=thr)?top[0]:'either'});
  const tags=Object.entries(tv).filter(x=>x[1]!==0).sort((a,b)=>b[1]-a[1]);
  const nice=k=>{const val=k.split(':')[1];return k.split(':')[0]+': '+(k.startsWith('icons')?val:(labels[val]||val))};
  const loved=tags.filter(x=>x[1]>0).slice(0,10).map(x=>nice(x[0])+' ('+x[1]+')');
  const hated=tags.filter(x=>x[1]<0).reverse().slice(0,10).map(x=>nice(x[0])+' ('+x[1]+')');
  const ex=f=>rated.filter(f).sort((a,b)=>Math.abs(b.rating)-Math.abs(a.rating)).slice(0,5).map(r=>r.name+' ('+byId[r.id].label.toLowerCase()+')');
  return {prof,loved,hated,exLoved:ex(r=>r.rating>0),exHated:ex(r=>r.rating<0),n:rated.length};
}
function markdown(s){
  const {prof}=s;
  const strong=axes.filter(a=>prof[a]!='either').map(a=>labels[prof[a]]||prof[a]);
  const md=`# Design taste profile (from the Slopless rating quiz, ${s.n} rated)\n\nUse this as the user's personal taste when designing. It sets style choices, but never overrides accessibility, contrast, or the anti-slop rules.\n\n${axes.map(a=>`- ${a}: ${prof[a]}${prof[a]=='either'?' (open to either)':''}`).join('\n')}\n\n## Loved tags (ranked, score)\n${s.loved.map(x=>'- '+x).join('\n')||'- none yet'}\n\n## Hated tags (ranked, score)\n${s.hated.map(x=>'- '+x).join('\n')||'- none yet'}\n\n## Notable examples\n- Loved: ${s.exLoved.join('; ')||'none'}\n- Hated: ${s.exHated.join('; ')||'none'}\n\nJSON: ${JSON.stringify(prof)}`;
  return {strong,md};
}
let srv=false,timer=null;
function post(done){
  if(!srv)return;clearTimeout(timer);
  const go=()=>{const s=score(),m=markdown(s);fetch('/rate',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({ratings:ratings(),total:total(),done,profile:s.prof,md:m.md})}).catch(()=>{})};
  done?go():timer=setTimeout(go,700);
}
fetch('/status').then(r=>r.ok&&r.json()).then(j=>{if(j&&j.server)srv=true}).catch(()=>{});
function finish(){
  if(!Object.keys(rating).length){document.getElementById('cnt').textContent='Rate at least one item first';return}
  const s=score(),{strong,md}=markdown(s);post(true);
  const r=document.getElementById('res');r.style.display='block';
  const save=srv?`<div id="msg">Saved. Claude is measuring the real design facts of the sites you rated (type, colors, radii, spacing) and will update your taste profile. <span id="st"></span></div>`:`<p class="sub">Copy this and paste it back to Claude. Slopless will save it and design to your taste from now on.</p>`;
  r.innerHTML=`<p style="font:600 20px ui-serif,Georgia,serif">Your taste, in short (${s.n} rated)</p><div class="chips">${strong.map(x=>`<span>${x}</span>`).join('')||'<span>Not enough signal yet. Rate more.</span>'}</div>${s.hated.length?`<div class="chips hate">${s.hated.slice(0,5).map(x=>`<span>avoid ${x.replace(/ \(-?\d+\)$/,'')}</span>`).join('')}</div>`:''}${save}<button class="cta" id="copy">Copy my taste profile</button>${/^(file:|http:)/.test(location.protocol)?`<button class="cta ghost" id="dl">Download results</button>`:''}${srv&&D.more?`<button class="cta ghost" id="more">Keep going: rate 50 more</button>`:''}<button class="cta ghost" id="redo">Retake</button><pre id="out"></pre>`;
  document.getElementById('out').textContent=md;
  document.getElementById('copy').onclick=async()=>{try{await navigator.clipboard.writeText(md);document.getElementById('copy').textContent='Copied'}catch(e){const g=document.createRange();g.selectNodeContents(document.getElementById('out'));const q=getSelection();q.removeAllRanges();q.addRange(g);document.getElementById('copy').textContent='Selected: press copy'}};
  const dl=document.getElementById('dl');if(dl)dl.onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({ratings:ratings(),profile:s.prof,md},null,1)],{type:'application/json'}));a.download='slopless-ratings.json';a.click()};
  document.getElementById('redo').onclick=()=>location.reload();
  const mb=document.getElementById('more');
  if(mb)mb.onclick=async()=>{mb.disabled=true;mb.textContent='Loading';
    const b=(window.__batch=(window.__batch||0)+1);const j=await (await fetch('/more.json?b='+b)).json();
    if(!j.length){mb.textContent='No more items';return}
    items=items.concat(j);addCards(j);document.getElementById('res').style.display='none';update();
    document.getElementById('c'+j[0].id).scrollIntoView({behavior:'smooth'})};
  if(srv){const t=setInterval(async()=>{try{const j=await (await fetch('/status')).json();const e=document.getElementById('st');if(e)e.textContent=j.analyzed?'Done: your profile is saved. You can close this tab.':(j.analyzing?'Analyzing '+(j.analyze_progress||'')+'...':'');if(j.analyzed)clearInterval(t)}catch(e){}},3000)}
  r.scrollIntoView({behavior:'smooth'});
}
document.getElementById('fin').onclick=finish;
window.__quiz={rating,score,markdown,pick,finish,ratings,items:()=>items};
</script>
</body>
</html>
'''

TEMPLATE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Design taste: real sites, this or that</title>
<meta name="claude:search" content="A scrolling this-or-that quiz about visual taste, built from screenshots of real, live websites. Each card shows two sites side by side and you click the one you like more, or say both are fine. At the end it writes a short design taste profile you copy and paste back to Claude. Also called a website style preference test.">
<style>
:root{--ink:#17140f;--mute:#6b665c;--line:#e3ded2;--bg:#f7f4ec}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}
.wrap{max-width:1180px;margin:0 auto;padding:28px 20px 80px}
h1{font:600 26px/1.2 ui-serif,Georgia,serif;margin:0 0 6px;letter-spacing:-.01em}
.sub{color:var(--mute);margin:0 0 22px}
.top{position:sticky;top:0;background:var(--bg);padding:10px 0 8px;z-index:5}
.bar{height:4px;background:var(--line);border-radius:4px;overflow:hidden;margin:0 0 6px}
.bar i{display:block;height:100%;background:var(--ink);width:0;transition:width .25s}
.meta{display:flex;justify-content:space-between;color:var(--mute);font-size:13px}
.card{margin:0 0 38px}
.q{font:600 18px/1.3 ui-serif,Georgia,serif;margin:0 0 10px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media(max-width:760px){.pair{grid-template-columns:1fr}}
.opt{background:#fff;border:3px solid var(--line);border-radius:12px;padding:8px;cursor:pointer;text-align:left;font:inherit;color:inherit;transition:border-color .12s,opacity .12s}
.opt:hover,.opt:focus-visible{border-color:#9a9484;outline:none}
.opt.on{border-color:var(--ink)}
.card.done .opt:not(.on){opacity:.55}
.opt img{display:block;width:100%;height:auto;border-radius:6px;border:1px solid rgba(0,0,0,.08)}
.opt .lab{font-size:12px;color:var(--mute);margin:8px 2px 0}
.skip{margin-top:10px}
.skip button,.cta{font:inherit;background:none;border:1px solid var(--line);border-radius:999px;padding:6px 14px;cursor:pointer;color:var(--ink)}
.skip button:hover{border-color:var(--ink)}
.skip button.on{background:var(--ink);color:#fff;border-color:var(--ink)}
pre{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px;white-space:pre-wrap;word-break:break-word;font:13px/1.55 ui-monospace,Menlo,monospace}
.cta{background:var(--ink);color:#fff;border-radius:10px;padding:12px 20px;font-weight:600;margin:6px 8px 14px 0}
.cta.ghost{background:#fff;color:var(--ink);border-color:var(--ink)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 18px}
.chips span{border:1px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;font-size:14px}
#res{display:none;padding-top:10px}
</style>
</head>
<body>
<div class="wrap">
<h1>Design taste: this or that</h1>
<p class="sub">__N__ pairs of real, live websites. Scroll, and click the one you like more. Skip with "Both fine". No right answers, about three minutes.</p>
<div class="top"><div class="bar"><i id="pb"></i></div><div class="meta"><span id="cnt">0 of __N__</span><button class="cta ghost" id="fin" style="padding:3px 12px;margin:0">Finish now</button></div></div>
<div id="feed"></div>
<div id="res"></div>
</div>
<script>
const D=__DATA__;
const {sites,pairs,axes,labels}=D;
const choice=pairs.map(()=>null); // 0,1,-1(both) or null
const feed=document.getElementById('feed');
pairs.forEach((p,i)=>{
  const c=document.createElement('section');c.className='card';c.id='c'+i;
  c.innerHTML=`<p class="q">${i+1}. Which would you rather use?</p><div class="pair">`+[p.a,p.b].map((s,k)=>`<button class="opt" data-k="${k}" aria-label="${sites[s].name}"><img loading="lazy" alt="Screenshot of ${sites[s].name}" src="data:image/jpeg;base64,${sites[s].img}"><div class="lab">${sites[s].name}</div></button>`).join('')+`</div><div class="skip"><button data-k="-1">Both fine</button></div>`;
  c.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>pick(i,+b.dataset.k));
  feed.appendChild(c);
});
function pick(i,k){
  choice[i]=k;const c=document.getElementById('c'+i);c.classList.add('done');
  c.querySelectorAll('.opt').forEach((o,j)=>o.classList.toggle('on',j==k));
  c.querySelector('.skip button').classList.toggle('on',k<0);
  const n=choice.filter(x=>x!==null).length;
  document.getElementById('pb').style.width=n/pairs.length*100+'%';
  document.getElementById('cnt').textContent=n+' of '+pairs.length;
  if(n==pairs.length)finish();
  else{const nx=document.getElementById('c'+choice.findIndex(x=>x===null));if(nx&&i<pairs.length-1&&choice.slice(0,i+1).every(x=>x!==null)||true){const t=document.getElementById('c'+(i+1));if(t&&choice[i+1]===null)t.scrollIntoView({behavior:'smooth',block:'start'})}}
}
/* score: each pick votes for the chosen site's tag on the pair's declared axes where the two sites differ */
function score(){
  const votes={};axes.forEach(a=>votes[a]={});
  pairs.forEach((p,i)=>{
    const k=choice[i];if(k===null||k<0)return;
    const w=sites[[p.a,p.b][k]].tags,l=sites[[p.a,p.b][1-k]].tags;
    (p.axes||axes).forEach(ax=>{
      const x=w[ax],y=l[ax];
      if(!x||x=='neutral'||!y||y=='neutral'||x==y)return;
      votes[ax][x]=(votes[ax][x]||0)+1;
    });
  });
  const prof={};
  axes.forEach(ax=>{
    const e=Object.entries(votes[ax]).sort((a,b)=>b[1]-a[1]);
    prof[ax]=(!e.length||(e.length>1&&e[0][1]==e[1][1]))?'either':e[0][0];
  });
  return prof;
}
function markdown(prof){
  const strong=axes.filter(a=>prof[a]!='either').map(a=>labels[prof[a]]||prof[a]);
  return {strong,md:`# Design taste profile (from the Slopless quiz)\n\nUse this as the user's personal taste when designing. It sets style choices, but never overrides accessibility, contrast, or the anti-slop rules.\n\n${axes.map(a=>`- ${a}: ${prof[a]}${prof[a]=='either'?' (open to either)':''}`).join('\n')}\n\nJSON: ${JSON.stringify(prof)}`};
}
function finish(){
  const prof=score(),{strong,md}=markdown(prof);
  const r=document.getElementById('res');r.style.display='block';
  r.innerHTML=`<p class="q">Your taste, in short</p><div class="chips">${strong.map(s=>`<span>${s}</span>`).join('')}</div><p class="sub">Copy this and paste it back to Claude. Slopless will save it and design to your taste from now on.</p><button class="cta" id="copy">Copy my taste profile</button><button class="cta ghost" id="redo">Retake</button><pre id="out"></pre>`;
  document.getElementById('out').textContent=md;
  document.getElementById('copy').onclick=async()=>{try{await navigator.clipboard.writeText(md);document.getElementById('copy').textContent='Copied'}catch(e){const g=document.createRange();g.selectNodeContents(document.getElementById('out'));const s=getSelection();s.removeAllRanges();s.addRange(g);document.getElementById('copy').textContent='Selected: press copy'}};
  document.getElementById('redo').onclick=()=>location.reload();
  r.scrollIntoView({behavior:'smooth'});
}
document.getElementById('fin').onclick=finish;
window.__quiz={choice,score,markdown,pick,finish};
</script>
</body>
</html>
'''
if __name__ == "__main__":
    main()
