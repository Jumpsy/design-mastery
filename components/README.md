# Slopless component library

1066 ready-to-use HTML components, text only, no install, no CDN. Every file is a complete page
(`components/<category>/<id>.html`) that links one shared stylesheet; the markup between `<body>` tags is the
snippet to copy. Browse: open `components/PREVIEW.html`. Search: `python3 scripts/find_component.py --help`.

## Files
- `index.json` : id, title, category, tags (style tags use the taste-profile axes), license, source, copyright, url, file, themeable.
- `slopless-ui.css` : the only stylesheet. Tailwind v4 utilities compiled statically for every snippet (about 245 KB, no build step needed to use it).
- `slopless-ui.js` : optional ~120-line shim for data-attribute patterns (dropdown, modal, drawer, tabs, accordion, collapse, tooltip, popover, dismiss). Only files tagged `needs-slopless-ui-js` include it.
- `placeholder.svg` : neutral stand-in for every photo/avatar. Replace with real imagery (see `references/imagery-rules.md`).

## Re-theme from taste
All colour, radius and font utilities resolve to `--sl-*` variables in `slopless-ui.css`:
`--sl-neutral-50..950` (every gray/slate/zinc/neutral/stone), `--sl-accent-50..950` (every blue, indigo, violet, purple, fuchsia), `--sl-radius-scale` (0 = sharp, 1 = default, 1.5 = round), `--sl-font-sans`, `--sl-font-mono`.
Generate overrides from `~/.slopless/taste.md`:

    python3 scripts/find_component.py --theme --taste --accent "#0f766e"   # warm/cool neutrals, radius from corners, accent scale
    python3 scripts/find_component.py --theme --warm --radius 0

Paste the `:root{...}` block after the stylesheet link. Dark mode: `class="dark"` or `data-theme="dark"` on `<html>`
(`file.html#dark` previews it). Items sourced from Uiverse (`fixed-palette` tag, `themeable:false`) carry their own colours and are scoped with `@scope (.uv)`.

## Rules for using a component
Pull it as a starting point, not a finished design. Do not ship it unmodified if it conflicts with the plan gate, the user's taste profile,
or the anti-slop checklist: replace lorem ipsum (`lorem-copy` tag) and placeholder names, vary the layout, cut anything decorative, and re-run
`scripts/gate.py`. Never present a component's sample data as real.

## Licenses
Everything is MIT (see `THIRD_PARTY_NOTICES.md` for each source, copyright, URL and the exact changes made). Each file carries a
`slopless-component` comment in `<head>` with id, license, source, URL and copyright.

## Counts
By source: HyperUI 319, Meraki UI 201, Flowbite 420, Uiverse (galaxy) 106, Slopless original 20.
By category: inputs 185, buttons 78, cards 50, forms 46, loaders 44, badges 34, tables 33, media 31, dropdowns 28, alerts 26, sidebars 25, avatars 23, tabs 20, toasts 20, modals 18, banners 18, empty-states 17, footers 17, navbars 17, breadcrumbs 16, pagination 16, ecommerce 15, cta 14, tooltips 14, lists 13, progress 12, steps 12, features 12, chat 12, pricing 11, team 11, testimonials 11, templates 11, drawers 11, accordions 10, grids 10, stats 10, auth 10, heroes 9, faq 8, ratings 8, charts 8, email 7, kbd 7, backgrounds 7, dividers 6, timelines 6, sections 6, logos 5, portfolio 5, headers 4, navigation 4, mobile 4, app-shells 3, code 3, filters 3, onboarding 1, dashboard-panels 1.

## Known limits
Tailwind v3 sources (Meraki UI) were mechanically converted to v4 class names and spot-checked, not pixel-audited. Contrast was not machine-audited per component.
Sample copy is placeholder. Hover-only items (tooltips, popovers) were not interaction-tested. No component was verified in Safari/Firefox (`@scope` needs Chrome 118+, Safari 17.4+, Firefox 128+).
