#!/usr/bin/env python3
"""Regenerate components/PREVIEW.html (lazy, dependency-free gallery) from components/index.json."""
import json, os
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
idx = json.load(open(os.path.join(ROOT, 'components', 'index.json')))
rows = [[i['id'], i['category'], i['title'], ' '.join(i['tags']), i['file'].split('/', 1)[1], i['source'], i['license']] for i in idx]
html = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Slopless components</title>
<style>
:root{--bg:#fafaf9;--fg:#1c1917;--mut:#78716c;--line:#e7e5e4}
body.d{--bg:#171512;--fg:#f5f5f4;--mut:#a8a29e;--line:#2c2926}
*{box-sizing:border-box}body{margin:0;font:14px/1.4 system-ui,sans-serif;background:var(--bg);color:var(--fg)}
header{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:12px 16px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}
input,select,button{font:inherit;color:inherit;background:transparent;border:1px solid var(--line);border-radius:999px;padding:6px 12px}
input{min-width:220px}button{cursor:pointer}:focus-visible{outline:2px solid #2563eb;outline-offset:2px}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:14px;padding:16px}
.c{border:1px solid var(--line);border-radius:12px;overflow:hidden}
.v{height:230px;overflow:hidden;position:relative;background:#fff}
.v iframe{width:760px;height:511px;border:0;transform:scale(.45);transform-origin:0 0;pointer-events:none;background:#fff}
.v a{position:absolute;inset:0}
.m{padding:8px 12px;font-size:12px;color:var(--mut)}.m b{display:block;color:var(--fg);font-size:13px;font-weight:600}
#n{color:var(--mut)}
</style></head><body>
<header><strong>Slopless components</strong><input id="q" type="search" placeholder="search: pricing, dark, sharp..." aria-label="Search"><select id="cat" aria-label="Category"></select><select id="src" aria-label="Source"></select><button id="th" aria-pressed="false">Dark</button><span id="n"></span></header>
<main id="g"></main><div style="text-align:center;padding:16px"><button id="more">Load more</button></div>
<script>
const D=__DATA__;const g=document.getElementById('g'),q=document.getElementById('q'),cat=document.getElementById('cat'),src=document.getElementById('src'),n=document.getElementById('n'),more=document.getElementById('more');
const cats=[...new Set(D.map(r=>r[1]))].sort(),srcs=[...new Set(D.map(r=>r[5]))].sort();
cat.innerHTML='<option value="">All categories</option>'+cats.map(c=>`<option>${c}</option>`).join('');src.innerHTML='<option value="">All sources</option>'+srcs.map(c=>`<option>${c}</option>`).join('');
let list=[],shown=0,dark=false;const PAGE=48;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const f=e.target;f.src=f.dataset.s+(dark?'#dark':'');io.unobserve(f)}}),{rootMargin:'300px'});
function esc(s){return s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function add(){list.slice(shown,shown+PAGE).forEach(r=>{const d=document.createElement('div');d.className='c';d.innerHTML=`<div class="v"><iframe data-s="${r[4]}" title="${esc(r[0])}" tabindex="-1"></iframe><a href="${r[4]}" target="_blank" rel="noopener" aria-label="Open ${esc(r[0])}"></a></div><div class="m"><b>${esc(r[0])}</b>${esc(r[1])} &middot; ${esc(r[5])} &middot; ${r[6]}</div>`;g.appendChild(d);io.observe(d.querySelector('iframe'))});shown=Math.min(list.length,shown+PAGE);more.hidden=shown>=list.length}
function run(){const w=q.value.toLowerCase().split(/\s+/).filter(Boolean);list=D.filter(r=>(!cat.value||r[1]===cat.value)&&(!src.value||r[5]===src.value)&&w.every(x=>(r[0]+' '+r[1]+' '+r[2]+' '+r[3]).toLowerCase().includes(x)));g.innerHTML='';shown=0;n.textContent=list.length+' of '+D.length;add()}
[q,cat,src].forEach(e=>e.addEventListener('input',run));more.onclick=add;
document.getElementById('th').onclick=e=>{dark=!dark;document.body.classList.toggle('d',dark);e.target.setAttribute('aria-pressed',dark);g.querySelectorAll('iframe[src]').forEach(f=>{f.src=f.dataset.s+(dark?'#dark':'')})};
run();
</script></body></html>'''
open(os.path.join(ROOT, 'components', 'PREVIEW.html'), 'w').write(html.replace('__DATA__', json.dumps(rows, ensure_ascii=False, separators=(',', ':'))))
print('wrote components/PREVIEW.html', len(rows))
