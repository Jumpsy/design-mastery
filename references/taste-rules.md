# Taste rules

A rulebook for landing pages, portfolios, marketing sites and redesigns. Goal: output that does not look templated. Not for dashboards, data tables or multi-step product UI.

Legend: BAN = hard ban, never ship. CHECK = verify before delivering.

---

## 1. Read the brief first

1. Before any code, identify: page kind (SaaS landing, consumer, agency, portfolio, editorial, redesign), audience, vibe words, references the user gave, existing brand assets, quiet constraints.
2. The audience picks the aesthetic, not your habits. A procurement panel, a design-conscious buyer and a recruiter scanning a portfolio need different pages.
3. Quiet constraints (accessibility-first, public sector, regulated, kids, trust-first commerce) override aesthetic preference.
4. State one line before building: "Reading this as: [page kind] for [audience], [vibe] language, leaning toward [direction]."
5. If the brief is truly ambiguous, ask exactly one question (for example: calm and clean, or experimental). If you can infer, do not ask. Never dump a list of questions.
6. BAN: jumping to a default look. The defaults to reach past on purpose: purple or blue AI glow, centered hero over a dark mesh, three equal feature cards, glass on everything, infinite micro-loops everywhere, Inter on slate.
7. If the brief matches a real design system (government, enterprise suite, devtool, marketplace admin), install and use the official package. Do not hand-copy its CSS, and do not import its tokens then override most of them. One system per project.
8. If the brief is an aesthetic (glass, bento, brutalist, editorial, dark tech, kinetic type), build it with native CSS plus utilities and be honest in comments that it is an approximation, not an official system.

---

## 2. The three dials

Set three numbers from 1 to 10 after reading the brief. Say them out loud with a one-line reason. Do not silently use the baseline.

- VARIANCE: 1 symmetric and predictable, 10 chaotic and asymmetric.
- MOTION: 1 static, 10 cinematic and physics-driven.
- DENSITY: 1 gallery-airy, 10 cockpit-packed.

Baseline if nothing else applies: 8 / 6 / 4.

### Setting dials from the brief

| Brief signal | Variance | Motion | Density |
|---|---|---|---|
| minimalist, calm, clean, editorial | 5-6 | 3-4 | 2-3 |
| premium consumer, luxury, brand | 7-8 | 5-7 | 3-4 |
| playful, experimental, awwwards-style, agency | 9-10 | 8-10 | 3-4 |
| generic landing or portfolio | 7-9 | 6-8 | 3-5 |
| trust-first, public sector, regulated | 3-4 | 2-3 | 4-5 |
| redesign, preserve brand | match existing | match +1 | match existing |
| redesign, overhaul | existing +2 | existing +2 | match existing |

### Presets by page type

| Page type | V | M | D |
|---|---|---|---|
| SaaS landing | 7 | 6 | 4 |
| Agency or creative landing | 9 | 8 | 3 |
| Premium consumer landing | 7 | 6 | 3 |
| Designer or studio portfolio | 8 | 7 | 3 |
| Developer portfolio | 6 | 5 | 4 |
| Editorial or blog | 6 | 4 | 3 |
| Public-sector service | 3 | 2 | 5 |

### What each band means

- Variance 1-3: symmetric 12-column grids, equal padding, centered. Variance 4-7: small overlaps (about -2rem), mixed aspect ratios (4:3 beside 16:9), left-aligned headings over centered data. Variance 8-10: masonry, fractional columns (for example 2fr 1fr 1fr), big empty zones (for example 20vw left padding).
- Motion 1-3: no automatic animation, hover and active states only. Motion 4-7: fluid CSS transitions with a spring-like curve, cascaded load-ins, transform and opacity only. Motion 8-10: scroll-triggered choreography, parallax, scroll-driven animation.
- Density 1-3: huge section gaps (py-32 to py-48). Density 4-7: py-16 to py-24. Density 8-10: tight padding, 1px lines instead of card boxes, monospace for every number.
- CHECK: for variance 4 and up, every asymmetric layout collapses to a strict single column below 768px (full width, px-4, py-8). Declare the collapse per section in the same component.

---

## 3. Stack and engineering defaults

1. Default stack: React or Next with server components, Tailwind v4, Motion for animation. Respect the project's existing stack on redesigns.
2. Any component using motion, scroll listeners or pointer physics is an isolated client leaf. Server components render static layout only.
3. BAN: useState for continuous values (mouse position, scroll progress, magnetic hover). Use motion values and transforms outside the render cycle.
4. Fonts: self-host or use the framework font loader with font-display swap. BAN: runtime link tags to a font CDN in production.
5. Icons: one family per project, one global stroke width. Preferred: Phosphor, HugeIcons, Radix icons, Tabler. Discouraged: Lucide or Feather unless requested or already in the project. BAN: hand-drawn SVG icon paths. If a glyph is missing, add a second library or compose from primitives.
6. BAN: emoji in markup, copy or alt text, unless the user explicitly asks for a playful or chat-native vibe.
7. Full-height hero uses min-h-[100dvh]. BAN: h-screen.
8. Multi-column layouts use CSS Grid. BAN: flexbox percentage math like w-[calc(33%-1rem)].
9. Contain content with max-w-7xl or about 1400px, centered.
10. Standard breakpoints: 640, 768, 1024, 1280, 1536.
11. CHECK: before importing any third-party package, confirm it is in package.json. If missing, print the install command first. Never assume a library exists.
12. Z-index: only for systemic layers (sticky nav, modal, overlay, grain). BAN: scattering z-10, z-50 and z-[9999]. Keep a documented scale.
13. Code hygiene: semantic tags (nav, main, section, article), no inline-style mixing, relative units, real alt text, no dead commented code, meta title, description and og tags, a favicon, a custom 404, legal links in the footer, a skip-to-content link.

---

## 4. Typography

1. Headlines: tight tracking (tracking-tighter), leading-none to 1.1. Body: leading-relaxed, max width about 65ch, softened gray (not pure black).
2. Default hero scale: text-4xl md:text-5xl lg:text-6xl. Only go to text-6xl or 7xl when the headline is 3 to 5 words. A hero headline that wraps to 4 lines is always a font-size error.
3. BAN: oversized H1s that just shout. Build hierarchy with weight and color contrast, not raw scale alone.
4. Sans choice: prefer characterful grotesks (Geist, Outfit, Cabinet Grotesk, Satoshi, Neue Montreal style, Diatype style). Inter is discouraged as a default. It is acceptable when the user asks for a neutral standard feel or the site is public-sector or accessibility-first.
5. Known good pairings: Geist with Geist Mono, Satoshi with JetBrains Mono, Cabinet Grotesk with Inter Tight, a grotesk with IBM Plex Mono.
6. Serif is very discouraged as a default. "Creative" or "premium" is not a reason. Allowed only when the brief names a serif, or the direction is genuinely editorial, luxury, publication or heritage and you can say why this serif fits this brand. Otherwise use a sans display face.
7. BAN as defaults: Fraunces and Instrument Serif. If a serif is justified, rotate through a pool (PP Editorial New, GT Sectra, Cormorant Garamond, Playfair Display, EB Garamond, Canela, Domaine, Tiempos, Recoleta, Saol) and never reuse the same serif on consecutive projects.
8. Emphasis inside a headline uses italic or bold of the SAME family. BAN: dropping a random serif word into a sans headline, or the reverse.
9. CHECK: italic display words containing y, g, j, p or q need leading of at least 1.1 and about pb-1 reserve, or the descender clips.
10. Use more than just weights 400 and 700. Add 500 and 600 for subtle hierarchy.
11. Numbers in data contexts use monospace or font-variant-numeric: tabular-nums.
12. Negative tracking on big headings, positive on small caps and labels.
13. Fix orphans with text-wrap: balance or pretty. Prefer sentence case over Title Case On Every Header. Avoid all-caps subheaders everywhere.
14. Use one type mood per page. Do not stack many font personalities.
15. Typography is a primary material: obvious size contrast, clear reading order, short supporting copy. BAN: giant heading with weak tiny subcopy, gradient-filled headline text as a shortcut for premium.
16. BAN: vertical rotated text, and headlines forced into styled line breaks as a "design move", unless the brief is agency or experimental and the composition needs it.

---

## 5. Color and surfaces

1. One accent color, saturation under 80 percent. One neutral family (all warm or all cool grays, never mixed). Tint neutrals consistently.
2. BAN: the purple or blue AI glow, random neon gradients, automatic purple button glows. If the brand is purple, use it with intent: harmonized neutrals, restrained gradients.
3. Prefer neutral bases (zinc, slate, stone) with a single high-contrast accent (emerald, electric blue, deep rose, burnt orange).
4. CHECK, color lock: once an accent is chosen, it is the only accent on the whole page. No teal badge in the footer of a rose site, no blue CTA in section 7 of a warm site.
5. BAN: pure #000000 and pure #ffffff as page surfaces. Use off-black (zinc-950, charcoal) and off-white.
6. BAN: warm beige or cream background, brass, clay, oxblood or ochre accent, espresso text as the default for premium-consumer briefs (cookware, wellness, artisan, luxury, DTC home). It makes every brand invisible. Allowed only if the brand names those colors or is genuinely vintage-artisan and you can say why.
7. Alternatives to rotate for premium consumer: cold silver, chrome and smoke; forest green with bone and amber; off-black with warm tan; cobalt with one neutral; terracotta with slate; olive with brick and paper; monochrome plus one saturated pop. If the previous premium-consumer project used the beige and brass family, this one must use a different family.
8. CHECK, theme lock: one theme for the whole page (light, dark or auto). BAN: a random dark section in a light page or the reverse. Tints within the same theme family are fine. One deliberate, single theme switch is allowed only when the brief calls for a color-block story.
9. Shadows: tint to the background hue, low opacity. BAN: harsh pure-black drop shadows and default heavy utility shadows. Keep one consistent light direction.
10. BAN: neon or outer glows by default. Prefer inner borders and subtle tinted shadows.
11. Add texture to avoid sterile flatness: grain, noise, or subtle patterns. Break perfectly even 45-degree linear gradients with radial or noise treatment.
12. Gradients are allowed when low-chroma, palette-matched and supporting imagery (tonal ink to graphite, cream to sand, soft vignettes, atmospheric grades). BAN: rainbow or mesh-blob gradients, pink-to-orange defaults, gradients that compete with imagery.
13. Dark mode: design both modes from the start for consumer pages. Pick one token strategy (utility dark variants or CSS variables). Keep hierarchy, brand recognizability and contrast parity across modes. Test in both before finishing.
14. Contrast: WCAG AA minimum (4.5:1 body, 3:1 large text). Hero copy should aim higher.

---

## 6. Layout and grid

1. Break symmetry when variance is above 4: split screen (50/50 or 60/40), left-aligned content with an asset on the other side, asymmetric whitespace, offset margins, scroll-pinned structures. A centered hero is fine only for manifesto, launch or editorial briefs where the message is the design.
2. Hero composition alternatives to try before the default text-left, image-right: centered low over a full-bleed image, bottom-left over image, bottom-right, top-left lead with support bottom-right, stacked center, image as canvas, inverted classic, off-grid editorial offset, mini minimalist (tiny logo, short statement, thin CTA, lots of negative space).
3. Pick a hero scale and commit: giant statement, mid editorial or mini minimalist. Do not split the difference.
4. Section system: pick one dominant structure (bento rhythm, alternating editorial blocks, poster-like stacked story, gallery cadence, strict grid discipline, asymmetric marketing flow).
5. Layout-family variety: a layout family (three image cards, full-width quote, split text and image) appears at most once. An 8-section page uses at least 4 different families. Across the page use at least 3 different composition anchors, and never the same anchor more than 2 sections in a row.
6. BAN: three equal feature cards in a row. Use a 2-column zigzag, asymmetric grid, scroll-pinned stack, horizontal scroll, or masonry.
7. Zigzag cap: no more than 2 consecutive image-and-text split sections. The third is a failure. Break with a full-width section, vertical stack, bento, marquee or different family.
8. Bento rules: exactly as many cells as content (3 items, 3 cells; 5 items, 5 cells; never an empty tile). Vary composition, do not repeat six same rows. At least 2 to 3 cells need real visual variation (image, tinted fill, pattern, gradient), not six white cards of text.
9. BAN: split-header pattern (big left headline plus small right explainer paragraph, or a floating top-right sub-paragraph). Stack headline and body vertically with 65ch max. Use two columns only when the right column carries a real visual or interactive element.
10. Breakouts and depth: use small negative margins, overlap, bleeding images and offset elements to create layering. Avoid everything sitting flat and aligned.
11. Rhythm: vary density, scale, alignment, image-to-text ratio, background intensity and whitespace from section to section. Mix large art-directed sections with small calm ones, but keep spacing between sections even and controlled. Alternate lighter, richer and calmer intensity at least twice down the page.
12. Whitespace: double your instinct on marketing pages (py-24 to py-40 at low density). Optical padding: bottom is often slightly larger than top.
13. Card groups: pin buttons to the bottom of each card. Align titles, prices and feature lists to the same Y position across columns. Align baselines of side-by-side items. Nudge icons and play buttons 1 to 2px optically.
14. Radius: pick ONE corner system for the page (all sharp, all soft 12 to 16px, or a documented mix such as pill buttons, 16px cards, 8px inputs) and apply it everywhere. Inner elements get tighter radii than their containers (concentric curves).
15. Cards: use only when elevation communicates hierarchy. Otherwise group with border-t, divide-y or space. BAN: boxes inside boxes inside boxes, and giant rounded wrappers around entire sections. Prefer open layouts and one framing move.
16. At density 8 or above, drop card containers entirely and let data sit in plain layout with hairlines.
17. Optional premium component: double-bezel containers (outer shell with hairline border and small padding, inner core with its own fill, inset highlight and a concentric smaller radius). Button-in-button: a trailing arrow sits in its own small circular chip flush inside the pill, never naked beside the label.
18. Navigation: one line at desktop, height 64 to 72px (hard cap 80px). A floating detached pill nav is a strong alternative to an edge-glued bar. Mark the current page. Condense or hamburger if items do not fit at 1024px.

---

## 7. The hero

1. CHECK: the hero fits the first viewport on a small laptop. Headline max 2 lines (3 absolute maximum), subtext max 20 words and max 4 lines, primary CTA visible without scrolling.
2. Top padding cap: pt-24 at desktop. If the hero needs more air, enlarge type or asset, never padding.
3. Hero stack discipline: at most 4 text elements: optional eyebrow (or brand strip), headline, subtext, CTAs (1 primary and at most 1 secondary). If you have an eyebrow and a tagline, drop the tagline.
4. BAN in the hero: tiny tagline under the CTAs, trust micro-strip, pricing teaser, bullet list, avatar social-proof row, version labels (V0.6, BETA, INVITE-ONLY, EARLY ACCESS), "Brand · No. 01" sub-eyebrows, weather or locale strips, decoration word strips like "BRAND. MOTION. SPATIAL.", scroll cues of any kind.
5. The hero needs a real visual: photography, product image, art-directed media or a real component preview. Text over a gradient blob is a placeholder, not a hero.
6. Headline: 5 to 10 strong words, 1 to 2 lines preferred. Cut words instead of shrinking type below readability. Plan type size and image size together.
7. Logo wall belongs in its own section directly below the hero, never inside it.
8. Keep one focal point. Do not compete with cards, pills, stats and tiny logos.

---

## 8. Content, copy and placeholder data

1. Default section shape: headline up to 8 words, sub-paragraph up to 25 words, one visual or one CTA. Cut ruthlessly.
2. BAN: data-dump sections (20-row tables, 30-row award lists, giant pricing matrices) on marketing pages. Show 3 to 5 highlights plus a "view all" link, or use a marquee or separate page.
3. Lists of more than 5 items need a different component than a bulleted list or divide-y rows: grouped two-column split, image-and-label card grid, tabs or accordion, scroll-snap pills, carousel, or a marquee.
4. BAN: spec tables with a hairline under every row. Alternatives: a 2-column card grid (spec, big value, one-line why it matters), grouped clusters with one divider each, featured specs as large tiles plus a "full specifications" disclosure. Never use border-t and border-b on every row.
5. Names and brands: BAN "John Doe", "Jane Smith", "Sarah Chan" and similar. Use varied, realistic, locale-appropriate names. BAN Acme, Nexus, SmartFlow, Cloudly, NovaCore, Flowbit and other startup-slop names. Invent believable contextual brand names.
6. Numbers: BAN fake-perfect values (99.99%, 50%, 1234567, $100.00). Use organic messy values (47.2%, $99.00, +1 (312) 847-1928). Fake-precise spec numbers are banned unless sourced, or clearly marked as mock.
7. Words: BAN elevate, seamless, unleash, next-gen, revolutionize, game-changer, delve, tapestry, powerful solution, transformative platform, "in the world of". Use concrete verbs and plain specific language.
8. BAN: lorem ipsum, identical blog dates, the same avatar for different people, generic egg or user-icon avatars, exclamation marks in success messages, "Oops!" errors, passive voice errors. Say "Connection failed. Please try again."
9. BAN: poetic fake-craftsman labels ("From the field", "Field notes", "On our desks", "Currently on the bench", "Loose plates"), mock-humble asides, "Quietly in use at", and micro-meta sentences under section headings ("Each of these ships today, not a roadmap promise"). Use plain functional labels (Testimonials, Latest writing) or none.
10. BAN: generic step labels (Stage 1, Step 1, Phase 01, Pass One). Use the verb itself (Install, Configure, Ship).
11. One copy register per page. Do not mix technical mono jargon, editorial prose and marketing punch unless the brand voice demands it.
12. CHECK, copy self-audit: reread every visible string (headlines, labels, buttons, captions, alt text, footer, errors). Rewrite anything grammatically broken, with unclear referents, cute-but-wrong wordplay, or an LLM trying to sound thoughtful. When unsure, replace with a plain functional sentence. Boring beats cute-and-wrong.
13. Quotes: max 3 lines of body, attribution is name plus role (plus company), never a first name only. Use real typographic quotes or none. BAN: dash flourishes inside quotes.
14. Dashes: BAN the em dash and the en dash anywhere visible, in every context (headlines, body, labels, captions, alt text, attributions). Use a hyphen for ranges and compounds, or restructure with a period, comma, colon or parentheses. The only dashes allowed are the plain hyphen and a true minus sign.
15. Separators: at most one middle dot per line of metadata. BAN: middle dots as the default separator for everything.
16. BAN: section-number eyebrows ("00 / INDEX", "001 · Capabilities"), "01 / 4" pagination on tiles, range labels like "Index of Work, 2018-2026", version footers and build strings on marketing pages, live-stock counters ("Reservation 412 of 800") unless real, and city, time or weather strips unless the brief is a globally distributed studio, a travel brand or a physical venue.
17. BAN: decorative status dots before nav items, list rows and badges. Allowed only for real semantic state, one per section at most.
18. Eyebrows: at most 1 per 3 sections (hero counts as one). Mechanical test: count small uppercase wide-tracked labels above headlines; the count must be at most ceil(sectionCount / 3). If a section has one, the next two do not. Usually the headline alone is enough.
19. CTA rules: one label per intent across the whole page (do not use "Get in touch", "Contact us" and "Let's talk" together). Primary CTA labels are 1 to 3 words. A label must fit on one line at desktop (shorten it or widen the button, never cap max-width).
20. CTA hierarchy: one unmistakable primary action. Secondary actions look secondary (outline, ghost or text link). Vary CTA style at least once on the page (pill, ghost, underlined link with arrow, banner), not the same pill every time. Avoid the filled-plus-ghost pair as an automatic default.
21. Conversion spine: every section has a job (hook, proof, educate, convert). The last section closes with one strong CTA plus a trust cue.
22. Avoid cliche icon metaphors (rocket for launch, shield for security). Prefer less obvious icons. Avoid pill-shaped "New" and "Beta" badges as decoration.

---

## 9. Imagery and visual assets

1. Landing pages and portfolios are visual products. Text-only pages with fake screenshots are slop, and even restrained or minimalist pages need at least 2 to 3 real images.
2. Priority order for assets: (a) generate with an image tool if any is available, at the right aspect ratio per section; (b) real images by direct URL, or a seeded placeholder with a descriptive seed (picsum.photos/seed/{description}/{w}/{h}); (c) if neither is possible, leave clearly labeled placeholder slots and list needed images in the final message. Do not fill the gap with hand-drawn SVG art.
3. BAN: div-built fake product screenshots, fake dashboards, fake terminals, fake task lists, fake version footers inside them. Use a real screenshot, a generated image, a real mini component preview, or editorial photography.
4. BAN: hand-rolled decorative SVG illustrations. A single simple geometric mark is the only exception.
5. Logo walls: real SVG logos for real brands (an open icon set), generated monogram marks for invented brands. Logo only: no category or industry labels under logos. Must render in both themes. Place under the hero, never inside it. Avoid a 6-blob endless ticker of unreadable tiny logos.
6. BAN: tag pills or labels overlaid on photos ("Plate 03", "Brand · 02"). Let the image speak or caption directly below it. BAN: pretentious photo-credit captions on stock images. A credit appears only for a real photographer with permission.
7. Use image variety: at least two distinct crops (macro plus environment, portrait plus widescreen). Use imagery as full-bleed backgrounds, duotone or graded atmospheres where the brief allows, with a tonal overlay so text stays readable. For minimalist briefs, restraint is the design.
8. Keep images in controlled frames: fixed aspect ratios, repeatable modules, consistent radius and one color grade across the whole page.
9. Avoid stock "diverse team" photos, irrelevant scenery and tiny decorative thumbnails. Use candid or real team shots, or one consistent illustration style.
10. Sections should not feel empty and flat. Add depth through imagery (low-opacity, blurred or masked), ambient radial light, subtle patterns or grain.
11. Charts, sparklines and KPI rows appear only when the site type logically needs them. BAN: three identical stat columns (99%, $10 saved, infinity). BAN: scoring bars with filled background tracks as comparison visuals. Prove with quotes, receipts, timelines and real workflow screenshots instead.
12. BAN: crosshair or hairline grid lines drawn just to feel designed. Lines must organize real content.
13. BAN: custom mouse cursors.

---

## 10. Motion

1. "Motion claimed, motion shown": if MOTION is above 4, the page must actually move (hero entry, scroll reveals on key sections, hover physics on CTAs at minimum). If you cannot ship working motion in scope, drop the dial to 3 and ship a clean static page. Never ship half-built motion.
2. CHECK, motivated motion: every animation must communicate one of hierarchy, storytelling in sequence, feedback to an action, or a state change. "It looks cool" is not a reason. Each scroll trigger, marquee and pinned section needs a one-sentence justification.
3. Marquees: at most one horizontal text or logo marquee per page.
4. Easing: BAN linear and default ease-in-out for UI. Use springs (stiffness about 100, damping about 20) or custom curves such as cubic-bezier(0.16, 1, 0.3, 1) or (0.32, 0.72, 0, 1), 600 to 800ms for reveals.
5. Animate only transform and opacity. BAN: animating top, left, width or height. Use will-change sparingly and only on actively animating elements.
6. Scroll: BAN window scroll event listeners and scrollY stored in React state, and requestAnimationFrame loops that write React state. Use motion scroll hooks, scroll-trigger libraries, IntersectionObserver or CSS scroll-driven animation (animation-timeline: view()).
7. Simple reveal-on-enter uses a lightweight viewport reveal (fade up about 12 to 24px, once, staggered 60 to 100ms per item). Reserve heavy scroll libraries for real pin and scrub work.
8. Sticky card stack: every card except the last is pinned with start "top top"; the previous card scales (about 0.92) and fades (about 0.55) driven by the NEXT card's trigger. A trigger that starts at "top center" or "top 80%" fires mid-scroll and is a bug.
9. Horizontal pan: pin the wrapper at "top top", end at the horizontal travel distance (track width minus viewport), scrub the inner track, invalidate on refresh. If the animation begins before the pin, users see half a slide.
10. Effects like magnetic hover and perpetual micro-loops (pulse, shimmer, float, typewriter) only when MOTION is above 5 and the section benefits. Not every card needs an infinite loop. Informational sections stay still.
11. Do not mix GSAP or WebGL with the React motion library inside the same component tree. Isolate each in its own leaf with strict effect cleanup (revert contexts on unmount).
12. Use layout and shared-element transitions only for visible state changes. Do not wrap static content in layout props.
13. Press feedback: on active, scale about 0.98 or translate 1px. Add hover states, visible focus rings, and 200 to 300ms transitions on all interactive elements. Smooth anchor scrolling. Hamburger icon morphs into an X rather than swapping.
14. CHECK, reduced motion: anything above MOTION 3 honors prefers-reduced-motion. Infinite loops, parallax, scroll hijack and magnetic physics collapse to static or instant.
15. Grain and noise overlays go only on fixed, pointer-events-none layers. Backdrop blur only on fixed or sticky elements, never on scrolling containers. Glass needs a 1px inner border, inner highlight and a solid fallback for reduced transparency.
16. Performance targets: LCP under 2.5s (priority-load the hero image), INP under 200ms, CLS under 0.1 (reserve space for images, fonts, embeds). Lazy-load below-the-fold heavy code.

---

## 11. Components and states

1. Full state cycle, not just the happy path: loading (skeletons shaped like the final layout, not generic spinners), empty (composed, says how to populate), error (inline for forms, toast only for transient), plus hover, active, focus and disabled.
2. Forms: label above the input, helper text allowed, error text below, gap-2 between blocks. BAN: placeholder as label.
3. CHECK, button contrast: no white text on a white button, no ghost button without a border or backdrop, ghost buttons over photos get a scrim or stroke. AA contrast on every CTA.
4. CHECK, form contrast: inputs, placeholders, focus rings, helper and error text all pass AA against the section background.
5. No dead links: BAN buttons linking to "#". Link somewhere real or visibly disable.
6. Replace common cliches where it helps: FAQ accordion with an inline or side-by-side layout; three-card dotted testimonial carousels with a masonry wall, embedded posts or a single rotating quote; three-tower pricing with a recommended tier highlighted by color and emphasis, not just extra height; modals for simple actions with inline edit or slide-over; four-column footer link farms with a focused footer; sun and moon toggle with a menu or system detection; round avatars with squircles.
7. Avoid dashboards that always default to a left sidebar. This rulebook does not cover dense product UI.
8. Shadows and borders on cards: do not stack border plus shadow plus white fill. Choose one.

---

## 12. Redesign rules

1. Detect the mode first: greenfield, redesign-preserve (modernize without breaking the brand) or redesign-overhaul (new visual language over existing content and structure). If unclear, ask once whether to preserve the brand or start visually from scratch.
2. Process: scan (framework, styling method, existing patterns), diagnose (list every generic pattern, weak point and missing state), then fix with targeted upgrades. Do not rewrite from scratch.
3. Audit before touching: brand tokens (colors, type, logo treatment, radii), information architecture (page tree, nav, conversion paths), content blocks (what works, what is filler), patterns to preserve (signature interactions, recognizable hero, copy voice), patterns to retire (slop tells, broken layouts, dead links, bad stock, perf traps), a dial reading of the existing site, and the SEO baseline (ranking pages, titles, structured data, og cards). SEO migration is the biggest redesign risk.
4. Preserve by default: IA, slugs, anchor IDs and nav labels; copy voice; accessibility wins (focus, alt, keyboard, contrast); analytics event names and form field names. Extract brand colors before applying palette rules (a purple brand stays purple).
5. BAN without explicit approval: changing URL structure or route slugs, primary nav labels, form field names or order, the logo or wordmark, legal or cookie copy.
6. Work inside the existing stack. Do not migrate frameworks or styling libraries. Check the Tailwind version before touching config. If there is no framework, use vanilla CSS. Keep changes small, reviewable and tested after each step.
7. Fix priority order (biggest lift at lowest risk first): font swap; color cleanup (one accent, one gray family, desaturate, off-black); hover, active and focus states; layout and spacing (grid, max width, padding); replace generic components; add loading, empty and error states; polish type scale and spacing.
8. Modernisation levers in order, stopping when the brief is satisfied: typography, spacing and rhythm, color recalibration, motion layer, hero and key-section recomposition, full block replacement only if unsalvageable.
9. Decision rule: sound IA, content and SEO means targeted evolution (about 70 percent of the value at about 40 percent of the risk). Structural debt (broken IA, no system, broken mobile) means full redesign with strict content preservation. A changing brand means greenfield.
10. Audit checklist items to hunt for: browser-default fonts, weak headline presence, wide body text, only two font weights, proportional numerals, pure black backgrounds, oversaturated accents, several accents, mixed grays, generic shadows, inconsistent light direction, random theme-inverted sections, flat empty sections, everything centered, three equal cards, 100vh, flex percentage math, no max width, equal-height forced cards, uniform radius, no overlap, no hover or focus states, instant transitions, spinners instead of skeletons, no empty or error states, dead links, no current-page indicator, layout-property animation, lorem ipsum, round numbers, filler brand names, title case everywhere, missing alt text, missing favicon and meta tags, no legal links, no 404, no form validation, no skip link.
11. Upgrade techniques to pull from when replacing generic patterns: variable-font weight animation, outline-to-fill text, text mask reveals, broken-grid asymmetry, maximized negative space, parallax card stacks, split-screen scroll, staggered entry, spring physics, scroll-driven mask and wipe reveals, spotlight borders, grain overlays, tinted shadows, true glass with inner border.

---

## 13. Style directions (pick one and commit)

Pick one coherent direction. Do not blend them.

1. Quiet editorial minimal: warm monochrome canvas (white or soft bone), off-black text (about #111 to #2F3437), muted secondary gray, ultra-light 1px borders (about #EAEAEA), pastel tag fills with dark matching text, crisp radii (8 to 12px cards, 4 to 6px buttons), flat bento with generous 24 to 40px padding, solid near-black CTA with no shadow, no gradients or heavy shadows, accordions as plain divider lines, desaturated warm photography, content width max-w-4xl to 5xl. Keep faint ambient depth (low-opacity radial light, background imagery) so sections are not dead flat.
2. Soft premium agency: deepest dark or silver-white surfaces, wide geometric grotesk, doubled whitespace (py-24 to py-40), double-bezel cards, pill CTAs with nested icon chips, floating glass pill nav, heavy fade-up with slight blur resolving over 800ms or more, very soft diffused ambient shadows.
3. Industrial brutalist: choose either Swiss print (off-white paper, near-black ink, one hazard red accent) or tactical terminal (dark, white phosphor text, same red, optional single green indicator). Never mix the two. Massive uppercase heavy grotesk with tight tracking (-0.03 to -0.06em) and 0.85 to 0.95 leading; small uppercase monospace metadata with wide tracking; zero border radius; visible 1px or 2px grid lines (gap-1px grid trick); ASCII framing and registration marks used structurally; optional halftone, scanlines and global grain. No gradients, soft shadows or translucency.
4. Image-led art direction: choose theme (light, dark, bold solid color, quiet neutral), background character (grid, soft gradient, full-bleed imagery, tactile texture), one typographic character, one hero architecture, one section system, four signature components, two implied motion languages, one narrative spine (artifact, journey, instrument, living system, stage, archive) and exactly one deliberate "second-read" detail (an asymmetric bleed, one oversized numeral, one material switch, a narrow side rail note, or a macro crop in brand color).
5. Map brief words to direction: minimalist or swiss leads to mini hero, solid surfaces, stacked center, skip full-bleed; editorial leads to mid or giant hero, duotone or side-image, off-grid; cinematic or luxury leads to giant hero, full-bleed with overlay, bottom-left or centered-low text; SaaS leads to mid hero, clear product framing, subtle gradients; agency leads to giant or mini hero, bold background variety, poster-like off-grid; e-commerce leads to product-led hero and unmistakable CTAs.

---

## 14. Image-first workflow (when an image tool exists and the task is visual)

1. Generate reference images before coding: one large horizontal image per section (default counts: landing 6, full site 8, hero only 1). Do not collapse sections into one board where text becomes unreadable.
2. Never crop a section out of an older image. If a section or detail is unclear, regenerate it fresh as its own image in the same palette, type mood, button style and radius logic, with larger readable text.
3. Analyze each image like a spec before coding: exact text, type scale and weights, line counts, spacing between headline, sub and buttons, gutters, card padding, radius logic, button hierarchy, colors, image treatment, grid and section order.
4. Implement faithfully. BAN design drift: no collapsing generous spacing into dense layout, no replacing distinctive sections with generic rows, no reintroducing nested boxes. Resolve ambiguity in this order: visible design language, layout and spacing logic, component family, mood, then extra detail image, then the most buildable faithful option.
5. Keep all images in one brand world: same palette, type logic, CTA family, radius language, color grade and copy tone. Vary only anchor, background mode and section size.
6. Skip the image-first step for bug fixes, purely technical work or when the user supplied a precise design system.

---

## 15. Pre-flight checklist (answer yes to all before delivering)

1. Did I state the one-line read of the brief and set the three dials with reasons?
2. If the brief matched a real design system, did I use the official package (and only one system)?
3. For a redesign, did I detect the mode, audit first and preserve IA, slugs, copy voice and brand tokens?
4. Is the page free of em dashes and en dashes everywhere visible, including alt text?
5. Is there one theme across the whole page, one accent color and one corner-radius system?
6. Is the palette free of AI purple glow and, for premium consumer, free of the beige, brass and espresso default?
7. Are the fonts free of banned defaults (Inter unless justified, Fraunces, Instrument Serif), and is any serif justified and rotated?
8. Does the hero fit the first viewport, with a headline of at most 2 lines, subtext of at most 20 words, a visible CTA and at most 4 text elements?
9. Is the hero free of version labels, trust strips, taglines under CTAs, decoration word strips and scroll cues?
10. Is the eyebrow count at most ceil(sections / 3), and are there no section-number labels or decorative dots?
11. Are there no three equal feature cards, no split-header sections, and no more than 2 consecutive image-and-text splits?
12. Does an 8-section page use at least 4 layout families, with bento grids having exact cell counts and visual variety?
13. Is every CTA readable (AA contrast), on one line at desktop, with one label per intent and a clear primary?
14. Are all images real, generated or honestly placeholdered, with no div-built fake screenshots, no hand-drawn SVG art and no overlaid pills or decorative credits?
15. Are logo walls logo-only, real or monogram marks, and placed below the hero?
16. Did I reread every string and remove filler words, fake-perfect numbers, generic names, startup-slop brands and cute-but-wrong phrases?
17. Can every animation be justified in one sentence, and is there at most one marquee?
18. Does the page actually move if MOTION is above 4, and does it honor reduced motion above 3?
19. Is animation limited to transform and opacity, with no window scroll listeners, cleanup in every effect, and motion isolated in leaf components?
20. Does every asymmetric layout collapse to a clean single column below 768px, using min-h-[100dvh] rather than h-screen?
21. Are loading, empty, error, hover, active and focus states present, with form contrast passing AA?
22. Is the page tested in both light and dark where dual-mode applies, and do Core Web Vitals targets look plausible?
23. Are long lists and spec tables presented with a better component than hairline-under-every-row?
24. Does the page read as one coherent, art-directed world rather than a template with nice fonts?

---
Receipt code: willow-6661
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
