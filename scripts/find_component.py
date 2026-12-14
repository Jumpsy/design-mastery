#!/usr/bin/env python3
"""Search the bundled Slopless component library (components/index.json).

  find_component.py pricing dark                 # keywords (AND-ranked over id/title/category/tags)
  find_component.py --category navbars --taste   # rank by ~/.slopless/taste.md
  find_component.py hero --tag centered --tag flat --limit 5
  find_component.py --show hui-pricing-03        # print the file path + the <body> snippet
  find_component.py --theme --taste              # CSS variable block to re-theme slopless-ui.css from taste
  find_component.py --theme --accent "#0f766e" --warm --radius 0
  find_component.py --list-categories | --stats

Prints file paths (relative to the skill root unless --abs). Stdlib only.
"""
import argparse, json, os, re, sys, colorsys, collections

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
INDEX = os.path.join(ROOT, 'components', 'index.json')
TASTE = os.path.expanduser('~/.slopless/taste.md')

# taste axis value -> (tags to reward, tags to penalise)
AXES = {
    'density': {'spacious': (['spacious'], ['dense']), 'dense': (['dense'], ['spacious']), 'compact': (['dense'], ['spacious'])},
    'corners': {'sharp': (['sharp'], ['round']), 'round': (['round'], ['sharp']), 'soft': (['soft-corners', 'round'], ['sharp'])},
    'depth': {'flat': (['flat'], ['shadow']), 'shadow': (['shadow', 'subtle-shadow'], ['flat']), 'layered': (['shadow'], ['flat'])},
    'edges': {'outlined': (['outlined'], ['borderless']), 'borderless': (['borderless'], ['outlined'])},
    'buttons': {'pill': (['pill-buttons'], [])},
    'gradient': {'gradient': (['gradient'], []), 'none': (['no-gradient'], ['gradient']), 'flat': (['no-gradient'], ['gradient'])},
    'icons': {'line': (['line-icons'], ['filled-icons']), 'filled': (['filled-icons'], ['line-icons'])},
    'layout': {'left': (['left-aligned'], ['centered']), 'center': (['centered'], ['left-aligned']), 'centered': (['centered'], ['left-aligned'])},
    'scale': {'oversized': (['oversized'], []), 'large': (['oversized'], [])},
}

def load():
    with open(INDEX) as f:
        return json.load(f)

def read_taste(path):
    t = {}
    if not os.path.exists(path):
        return t
    for line in open(path, encoding='utf-8'):
        m = re.match(r'\s*-\s*([a-z_]+):\s*([a-z0-9_-]+)', line, re.I)
        if m:
            t[m.group(1).lower()] = m.group(2).lower()
    return t

def taste_adjust(c, taste):
    s, why = 0.0, []
    tags = set(c['tags'])
    for axis, val in taste.items():
        rule = AXES.get(axis, {}).get(val)
        if not rule:
            continue
        good, bad = rule
        for g in good:
            if g in tags: s += 2; why.append('+' + g)
        for b in bad:
            if b in tags: s -= 2; why.append('-' + b)
    if taste.get('mode') == 'dark' and 'fixed-palette' in tags:
        s -= 1
    return s, why

def score(c, words, taste):
    hay = ' '.join([c['id'], c['title'], c['category']] + c['tags']).lower()
    s = 0.0
    for w in words:
        if w in c['category'].lower(): s += 3
        elif w in c['id'].lower() or w in c['title'].lower(): s += 2
        elif w in hay: s += 1
        else: return None
    if 'lorem-copy' in c['tags']: s -= 0.5
    if 'fixed-palette' in c['tags']: s -= 1          # not re-themeable by tokens
    if 'aria' in c['tags']: s += 0.5
    why = []
    if taste:
        a, why = taste_adjust(c, taste); s += a
    return s, why

def body_of(path):
    t = open(path, encoding='utf-8').read()
    m = re.search(r'<body[^>]*>(.*)</body>', t, re.S)
    css = re.findall(r'<style>.*?</style>', t, re.S)
    return ''.join(css) + (m.group(1).strip() if m else t)

# ---- theming -------------------------------------------------------------------------------
STEPS = ['50', '100', '200', '300', '400', '500', '600', '700', '800', '900', '950']
L = [98.5, 96.5, 92.5, 86.5, 71, 56, 45.5, 37.5, 28.5, 21.5, 14]
def neutral_scale(warm):
    h, c = (75, 0.010) if warm else (260, 0.008)
    return {s: f'oklch({l}% {c if int(s) not in (50,) else c/2:.3f} {h})' for s, l in zip(STEPS, L)}
def hex_to_hue_chroma(hx):
    hx = hx.lstrip('#'); r, g, b = [int(hx[i:i+2], 16) / 255 for i in (0, 2, 4)]
    def lin(v): return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = lin(r), lin(g), lin(b)
    l = 0.4122214708*r + 0.5363325363*g + 0.0514459929*b
    m = 0.2119034982*r + 0.6806995451*g + 0.1073969566*b
    s = 0.0883024619*r + 0.2817188376*g + 0.6299787005*b
    l_, m_, s_ = l ** (1/3), m ** (1/3), s ** (1/3)
    a = 1.9779984951*l_ - 2.4285922050*m_ + 0.4505937099*s_
    bb = 0.0259040371*l_ + 0.7827717662*m_ - 0.8086757660*s_
    import math
    return (math.degrees(math.atan2(bb, a)) % 360), math.hypot(a, bb)
def accent_scale(hexcol):
    h, c = hex_to_hue_chroma(hexcol); c = min(max(c, 0.05), 0.22)
    ch = [0.15, 0.3, 0.5, 0.75, 0.95, 1, 1, 0.9, 0.75, 0.6, 0.45]
    return {s: f'oklch({l}% {c*k:.3f} {h:.0f})' for s, l, k in zip(STEPS, [97, 93.5, 88, 80, 70, 60, 52, 44, 37, 30, 22], ch)}

def theme_css(taste, accent, warm, radius):
    warm = warm if warm is not None else taste.get('temp') == 'warm'
    out = [':root {']
    for k, v in neutral_scale(warm).items(): out.append(f'  --sl-neutral-{k}: {v};')
    if accent:
        for k, v in accent_scale(accent).items(): out.append(f'  --sl-accent-{k}: {v};')
    if radius is None:
        radius = {'sharp': 0, 'round': 1.5}.get(taste.get('corners'))
    if radius is not None: out.append(f'  --sl-radius-scale: {radius};')
    out.append('}')
    if taste.get('mode') == 'dark': out.append('/* taste mode=dark: put class="dark" (or data-theme="dark") on <html> */')
    return '\n'.join(out)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('words', nargs='*')
    ap.add_argument('--category', '-c'); ap.add_argument('--tag', '-t', action='append', default=[])
    ap.add_argument('--source'); ap.add_argument('--license')
    ap.add_argument('--taste', nargs='?', const=TASTE, help='rank by taste.md (default ~/.slopless/taste.md)')
    ap.add_argument('--limit', '-n', type=int, default=10)
    ap.add_argument('--show', metavar='ID', help='print path + snippet for one component id')
    ap.add_argument('--snippet', action='store_true', help='print body snippet of each result')
    ap.add_argument('--abs', action='store_true'); ap.add_argument('--json', action='store_true')
    ap.add_argument('--list-categories', action='store_true'); ap.add_argument('--stats', action='store_true')
    ap.add_argument('--theme', action='store_true'); ap.add_argument('--accent'); ap.add_argument('--warm', action='store_true', default=None)
    ap.add_argument('--radius', type=float)
    a = ap.parse_args()
    taste = read_taste(a.taste) if a.taste else {}
    if a.theme:
        print(theme_css(taste, a.accent, True if a.warm else None, a.radius)); return
    idx = load()
    if a.list_categories or a.stats:
        c = collections.Counter(i['category'] for i in idx)
        if a.stats:
            print('total', len(idx)); print('by license', dict(collections.Counter(i['license'] for i in idx)))
            print('by source', dict(collections.Counter(i['source'] for i in idx)))
        for k, v in sorted(c.items()): print(f'{v:4d} {k}')
        return
    if a.show:
        c = next((i for i in idx if i['id'] == a.show), None)
        if not c: sys.exit('unknown id')
        p = os.path.join(ROOT, c['file'])
        print(f"# {c['id']}  [{c['license']}, {c['source']}]  {c['url']}\n# tags: {' '.join(c['tags'])}\n# file: {p}\n# needs: components/{c['stylesheet']} (+slopless-ui.js if tagged needs-slopless-ui-js)\n")
        print(body_of(p)); return
    words = [w.lower() for w in a.words]
    res = []
    for c in idx:
        if a.category and a.category.lower() != c['category'].lower(): continue
        if a.source and a.source.lower() not in c['source'].lower(): continue
        if a.license and a.license.lower() != c['license'].lower(): continue
        if any(t.lower() not in c['tags'] for t in a.tag): continue
        r = score(c, words, taste)
        if r is None: continue
        res.append((r[0], r[1], c))
    res.sort(key=lambda x: (-x[0], x[2]['id']))
    res = res[:a.limit]
    if a.json:
        print(json.dumps([dict(c, score=s, why=w) for s, w, c in res], indent=1)); return
    for s, w, c in res:
        p = os.path.join(ROOT, c['file']) if a.abs else c['file']
        print(f"{p}\t{c['category']}\t{c['license']}\t{' '.join(c['tags'][:8])}" + (f"\t[{s:+.1f} {' '.join(w)}]" if taste else ''))
        if a.snippet: print(body_of(os.path.join(ROOT, c['file']))); print()
    if not res: print('no match; try --list-categories', file=sys.stderr); sys.exit(1)

if __name__ == '__main__':
    main()
