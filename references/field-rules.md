# Field rules

Extra rules gathered from public guidance, filtered so nothing here repeats the main
anti-slop checklist or the second-generation tells file. Each rule is checkable.
BAN means never ship it without a brand reason written down. CHECK means run it on the
built page.

## 1. Tells of generated sites

1. BAN: gradient borders on cards, inputs or buttons.
2. BAN: a chevron or arrow glyph appended to every button and link label. Allow it on at
   most one primary action per page.
3. BAN: an icon inside a tinted circle or rounded square on every feature card.
4. BAN: hover lift or scale applied identically to every card. Different element types get
   different hover behavior, and non-clickable cards get none.
5. BAN: fade-and-slide-up entrance on every section.
6. BAN: a hero made of one huge number, a small label, supporting stats and a gradient
   accent.
7. BAN: numbered markers (01, 02, 03) on content that has no real order.
8. CHECK: sequence test. Before adding numbers, steps or a timeline, confirm the items
   truly happen in that order.
9. CHECK: uniformity test. If every card on a screen shares one radius, one padding and
   one height, vary at least the primary element (larger, closer or heavier).
10. CHECK: three-tool test. If a different generic prompt would plausibly give the same
    skeleton, change the skeleton, not the colors.
11. CHECK: first-glance test. Could a visitor tell this product from ten others after one
    screen? If not, it is generic.
12. CHECK: every divider, border, outline, label and number must carry information.
    Delete any that does not.
13. CHECK: removal test. Before finishing, delete one decorative element and look again.
    If nothing is missed, keep it deleted and repeat once.

## 2. Typography

1. BAN: Inter, Plus Jakarta Sans or Geist as the display face unless the brand already
   uses it. Allowed for body text.
2. BAN: the default utility size ladder (12/14/16/18/24/30/36/48/60/72) used untouched.
   CHECK: sizes follow a chosen ratio between 1.125 and 1.333, written down once.
3. CHECK: headlines of 48px or larger carry negative tracking (about -0.02 to -0.03em).
   Headlines of 30px or smaller get none.
4. CHECK: body copy stays at regular weight (400). Semibold body text is a tell.
5. CHECK: line length. Body 60 to 75 characters, long-form 50 to 65, hero headline lines
   30 to 45, hard ceiling about 80.
6. CHECK: numerals in tables, prices and stats use tabular figures so columns align.
7. BAN: all-caps tracked eyebrow labels above headings, and small mono labels over
   content, unless the label is real data (a category, a date).
8. BAN: middle-dot meta strings (A · B · C) and "WORD, fragment" label patterns used as
   decoration.
9. CHECK: at most two typefaces, clearly different from each other. Weights and widths
   follow a stated scale.
10. CHECK: confirm custom fonts actually load. Look at the computed family, weight and
    letter-spacing, not the CSS you meant to write.
11. CHECK: serif body text gets slightly more line height than sans body text.

## 3. Color

1. CHECK: the palette is 4 to 6 named tokens with role names (surface, text, accent,
   danger), not one-off values. No hardcoded hex values in components.
2. CHECK: the brand color appears on at most two or three kinds of surface (for example
   logo, primary button, active state). More than that dilutes it.
3. CHECK: one brand color renders as one value everywhere (buttons, links, nav).
4. BAN: stock default success green (the common 500-level emerald) unless it is the
   brand green.
5. BAN: default framework palette class names left in place. Renaming "indigo" to
   "primary" without changing the value does not count as a change.
6. CHECK: build the palette in a perceptual space (OKLCH) so equal lightness steps look
   equal and contrast is predictable.
7. BAN: tinted near-black (#0B0B0B, #111) as the stock dark background. Pick a dark that
   comes from the brand hue, or use a true neutral on purpose.
8. CHECK: dark mode is designed separately (own surfaces, own elevation, own accent
   lightness). Inverting the light theme fails.
9. CHECK: each card uses only one of shadow, border or tint, not all three.
10. CHECK: color signals function (action, warning, success). Token names such as
    gradient-start in a design file are a warning sign.

## 4. Layout

1. BAN: the hero skeleton of centered headline, paraphrasing subhead, blob or gradient
   background, one centered button.
2. BAN: three or four identical blocks of icon, bold word and one sentence.
3. CHECK: section heights and visual weight vary. Mark each section as anchor or
   supporting, and give anchors more room.
4. CHECK: not everything is centered. Narrative copy is left-aligned or directionally
   aligned.
5. CHECK: left and right content edges are equal across sections, and columns line up on
   one grid.
6. CHECK: a hero survives a very long headline without overlap or clipping.
7. CHECK: progressive disclosure. If a screen shows every panel, table and action at
   once, hide controls until the current step needs them.
8. CHECK: spacing matches the spec exactly. A 24px gap must not become 16 or 32 because
   the nearest utility class was easier.
9. CHECK: test intermediate widths (for example 834 and 900) as well as the standard
   breakpoints.
10. CHECK: one global stacking scale for layers. Modals above nav, dropdowns above hero
    imagery, tooltips never clipped.
11. CHECK: closing footer fits comfortably in one screen.

## 5. Components

1. BAN: one large radius (16 to 24px) applied to every element. Radius follows role
   (control, card, container) and each tier is a token.
2. CHECK: one radius vocabulary and one shadow vocabulary, defined as tokens, used
   everywhere. Components take a variant (default, inset, flat) instead of restyling
   themselves.
3. CHECK: every interactive control has hover, focus, active and disabled states.
4. CHECK: every data-driven view has loading, empty, error, disabled, success and
   zero-data states. An empty state says what to do next.
5. CHECK: error text states what happened and how to fix it, in plain words, without an
   apology.
6. CHECK: inputs have real labels, not placeholder-only labels.
7. BAN: critical actions that appear only on hover.
8. CHECK: no dead buttons, stub handlers, or decorative dashboards with fake numbers.
   Every control does something or is removed.
9. CHECK: icons come from one set with one stroke weight and are used sparingly.
   Generic sparkle, shield and rocket icons for abstract features are a tell.

## 6. Imagery

1. BAN: stock mockups in place of real product screenshots.
2. BAN: placeholder boxes where a real visual belongs. Produce or source the asset, or
   label the gap as incomplete.
3. CHECK: library or generated photos are never presented as the client's own room,
   staff or product. Label them as stand-ins until replaced.
4. CHECK: show the most characteristic object of the subject's world in the first
   screen (hero test).
5. CHECK: images have explicit width and height, alt text for meaningful ones, and are
   compressed. Photo credits go in one footer line, not under each image.
6. CHECK: AI-rendered text inside images is checked letter by letter. Garbled or
   inconsistent lettering is an instant tell.
7. CHECK: detail level varies. A focal element is sharper or richer than its
   surroundings, instead of every element carrying equal texture.

## 7. Motion

1. CHECK: every animation answers a user action or shows a change of state (click
   feedback, loading, hoverability). Cut any that does not.
2. CHECK: one orchestrated moment (page load or a reveal) plus one or two more at most.
3. BAN: nothing moving anywhere, and also BAN: the same fade timing on every element.
   Micro-feedback belongs on primary buttons and inputs.
4. CHECK: scroll animation exists only where it aids navigation or storytelling.
5. CHECK: reduced-motion preference is honored, and phones get static fallbacks for
   heavy effects.
6. CHECK: heavy graphics (shaders, scroll scenes, WebGL) only on software, tech or
   gaming subjects, capped at about four contexts. Cafes, shops, studios and services
   use photo-led or type-led moments.

## 8. Content and data

1. BAN: placeholder person names (John Doe, Jane Smith, Sarah Johnson style) and stock
   fake companies (Acme, Globex, Initech, TechCorp). Use names that fit the real
   audience, or label the gap.
2. BAN: round invented statistics (10x, 47%, 99.9%) and made-up user counts or uptime.
   Use a real figure with its source, or omit.
3. BAN: filler verbs in copy: streamline, unlock, supercharge, empower, transform,
   elevate.
4. BAN: headlines that open with Empower, Unlock or Transform, and feature titles made
   of two abstract nouns ("Seamless Integration").
5. BAN: lorem ipsum, and decorative emoji, in shipped UI.
6. CHECK: at least one specific claim carries a real number, and at least one sentence
   reads like a person said it.
7. CHECK: read the copy aloud. Any line the owner would not say out loud is rewritten.
8. CHECK: one name per action across a flow (Publish leads to Published). Sentence case
   for UI text.
9. CHECK: headlines pass the swap test at line level. A headline that fits any product
   ("Build the future of work") is replaced with a product-specific statement.
10. CHECK: reviews and testimonials differ in phrasing and length from each other, and
    are real or labeled as samples.
11. CHECK: footer year is current. Locale details (currency, spelling, units) agree.

## 9. Accessibility floor

1. CHECK: text contrast meets WCAG AA (4.5:1 body, 3:1 large text and UI parts).
2. CHECK: touch targets are at least 44 by 44px.
3. BAN: removing the focus outline without a visible focus-visible replacement with
   offset. Keyboard focus is visible and focus order is logical.
4. CHECK: form errors are never shown by color alone. Charts carry a text summary or
   labels.
5. CHECK: real landmarks and real heading elements, with no skipped levels.
6. CHECK: custom controls (selects, tabs, dialogs) work by keyboard and expose roles.
7. CHECK: viewport meta tag present, no horizontal scroll at 390px.
8. CHECK: page metadata is specific. Unique title and meta description per page, a real
   favicon (not the default), and a complete share preview (image, title, description).

## 10. Process

1. CHECK: never ship the first generated output. Generate at least two or three
   directions (colors, layout, tone), compare side by side, then choose.
2. CHECK: supply real inputs before building: brand assets, product screenshots,
   positioning text, reference images. Without them, state the page is incomplete.
3. CHECK: define the user journey and content before layout. List the primary path
   including failure, keyboard and mobile routes.
4. CHECK: write design facts (tokens for color, type, spacing, radius) in one file with
   rationale beside it, and reuse role names. Later edits must not invent new colors
   outside it.
5. CHECK: enforce bans mechanically where possible. Lint class names and literals for
   banned patterns, replace (not extend) the default palette in the theme, and run the
   lint in review or CI.
6. CHECK: QA the whole app once before fixing anything, batch fixes by file, and give
   exact values in each fix. Avoid long loops of vague re-prompts.
7. CHECK: use it slowly on a bad connection, on a small screen, and while tired. Watch a
   non-designer use it without helping. Any urge to correct them is a finding.
8. CHECK: closing questions. Does it come from somewhere specific, does it have a voice,
   would anyone notice if it vanished?
9. CHECK: where a brief dictates a look, follow the brief even if it matches a ban here,
   and say so in the report.
10. CHECK: core vitals are measured (largest paint, input response, layout shift) and
    page weight is checked before handover.

## Provenance

Distilled from public design criticism and guidance on the tells of generated and
vibe-coded sites, read in 2026-12. Rules above are paraphrased and kept only when they
could be turned into a threshold, a banned pattern or a test.

---
Receipt code: juniper-2055
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
