# Slopless

A Claude Code skill for producing genuinely considered design output — brand, UI,
motion, typography, illustration, and front-end craft — with zero AI-slop tells. It
loads a dense, researched ruleset (`SKILL.md`) plus a large reference library: an
anti-slop checklist, a category-specific pattern library, 86 real brand design-token
teardowns, an AI-generated-imagery guide, and Remotion guidance for programmatic video.

Install by dropping this repo's contents into `~/.claude/skills/slopless/`.

**Getting the repo:** on GitHub, use the green **Code** button → **Download ZIP** (no git
needed), or `git clone` the repo URL. Unzip/move it so its contents land directly inside
`~/.claude/skills/slopless/` (i.e. `SKILL.md` and `companion-skills/` should be
directly inside that folder, not nested one level deeper).

It bundles 190+ open-source design skills (taste-skill, impeccable, ui-ux-pro-max, GSAP,
designer-skills, 67 style presets, Anthropic's frontend/canvas/theme skills) plus original
`dm-motion-graphics` and `dm-grounding` (anti-hallucination) skills. Run
`bash scripts/install.sh` to expose every one as its own standalone skill. The full list of
1k+ star design skills and their licences is in `COMPANIONS.md`.

## It gets smarter the more people use it

After a design task, Claude can submit one short, general lesson back to this repo as a
pull request **from your own GitHub account**. This is strictly opt-in: Claude asks once; after that every
design task contributes automatically, and you see the exact text, and you can turn it off with `bash scripts/contribute.sh --deny`.
Submissions are validated by an Action and quarantined in `learnings/inbox/`; a
workflow auto-promotes any lesson that 3+ different users independently submit into `learnings/curated.md`, which every install pulls
automatically (`scripts/update.sh`). See `learnings/CONTRIBUTING.md`. Install with
`git clone` (not ZIP) for automatic updates.

## Legal

MIT licensed (see `LICENSE`); third-party material in `THIRD_PARTY_NOTICES.md`. Provided
"as is", without warranty. Not affiliated with any brand mentioned. Submissions are CC0.

## What it's for

Point Claude at a screenshot, a URL, or a blank page and ask for a landing page,
product UI, dashboard, mobile screen, brand identity, poster, package, or deck — this
skill makes it check its own plan and output against a hard anti-slop checklist before
calling anything done, instead of defaulting to the generic gradient-hero,
three-icon-feature-grid, purple-and-black output every LLM converges on without it.

## Output samples

Rendered directly from the benchmark corpus in `benchmarks/outputs_v4_validation/`
via Playwright — real HTML/CSS built by this skill, not mockups.

### Web landing page

![Web landing hero](showcase/landing-hero.png)

### Pricing page

![Pricing page](showcase/pricing.png)

### Dashboard (e-commerce)

![Dashboard e-commerce](showcase/dashboard-ecommerce.png)

### Dashboard (uptime monitoring)

![Dashboard uptime](showcase/dashboard-uptime.png)

### Mobile onboarding

<img src="showcase/mobile-onboarding.png" alt="Mobile onboarding" width="360">

### Brand identity (kids edtech)

![Branding kids edtech](showcase/branding-coffee.png)

### Poster (concert)

<img src="showcase/poster-concert.png" alt="Poster concert" width="500">

### Presentation deck

![Presentation pitch](showcase/presentation-pitch.png)

## How it works

1. **`SKILL.md`** — the main ruleset: a plan gate that has to pass before any code gets
   written, an anti-slop checklist, motion/imagery direction (including when to
   proactively suggest AI-generated imagery to a client instead of stock photography,
   and when to reach for Remotion for actual rendered video), a reference pattern
   library pointer, and an 8-category convergence-loop rubric for self-grading output
   against real accessibility/interaction/consistency defects before calling it done.
2. **`references/`** — the depth layer: per-category design principles (web, product
   UI, mobile, dashboards, branding, logos, posters, packaging, decks), 86 real brand
   `DESIGN.md` teardowns (Stripe, Linear, Apple, Notion, and more), a catalog of
   AI-generated-component "tells" (fake terminals, fabricated testimonials, generic
   bento grids), and process notes on how real design orgs actually critique and ship.
3. **`benchmarks/`** — validation corpus: 24 task categories run through the skill,
   self-critiqued, and graded against a material-defect rubric (WCAG contrast/target
   size, broken keyboard interaction, fake/dishonest UI state, dead CSS tokens,
   hardcoded values duplicating design tokens, internal inconsistency) across iterative
   convergence rounds.

See `SKILL.md` for the full ruleset and `references/reference-library-notes.md` for the
reference library index.


---

## Bundled UI components (`components/`)

All components are MIT licensed (verified against each repository's LICENSE file and the GitHub license API on 2026-12-14),
or original work by Slopless contributors (MIT, see `LICENSE`). Each component file carries its source, license, URL and
copyright in a `slopless-component` HTML comment and in `components/index.json`.

| Source | License | Copyright | URL | Items |
|---|---|---|---|---|
| HyperUI | MIT | Copyright (c) Mark Mead | https://github.com/markmead/hyperui | 319 |
| Meraki UI | MIT | Copyright (c) 2021 Khatab Wedaa | https://github.com/merakiui/merakiui | 201 |
| Flowbite (open-source docs examples only) | MIT | Copyright (c) 2023 Bergside Inc. | https://github.com/themesberg/flowbite | 420 |
| Uiverse Galaxy (elements by individual authors; author named in each file) | MIT | Copyright (c) 2023 Uiverse.io | https://github.com/uiverse-io/galaxy | 106 |
| Slopless originals | MIT | Slopless contributors | this repository | 20 |

Also used while building: Tailwind CSS v4 and `@tailwindcss/forms` (MIT, Tailwind Labs) to compile the shared stylesheet;
Flowbite's default theme tokens (MIT) are folded into `components/slopless-ui.css`; the inline icons inside HyperUI, Meraki UI and Flowbite
snippets are Heroicons / Flowbite Icons (both MIT).

Changes made to third-party snippets: markup copied from the upstream preview pages / docs; `<script>` CDN tags, external image and link URLs removed
(images point to `components/placeholder.svg`); HyperUI dark variants used where they exist (superset of the light markup); Meraki UI Tailwind v3 class names
converted to v4 names; Flowbite examples that need its JS bundle were kept only when `slopless-ui.js` (original) can drive them; Uiverse CSS was scoped
with `@scope (.uv)`, keyframes renamed, bare form controls given an `aria-label`. Items with emoji, purple/pink gradients, neon glow, or external
dependencies were dropped.

Deliberately NOT included: Tailwind UI / Tailwind Plus, Flowbite Blocks / Pro, Preline (its LICENSE is a dual "MIT + Preline UI Fair Use License", unclear for
redistribution), anything scraped from sites without a license file.

### MIT License text (applies to each source above, with its own copyright line)

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"),
to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense,
and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
