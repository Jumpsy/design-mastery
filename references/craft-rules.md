# Craft rules

A working rulebook for building interfaces that look designed for one subject instead of generated for any. Rules marked BAN are hard stops. Rules marked CHECK are verified on the built result, not merely intended. The brief always wins: if the user pins a look, era, font, or palette, honor it even where it collides with a rule below.

## 0. Ground rules

1. The brief wins. Never steer a clear brief toward your own taste.
2. Refinement preserves, redesign replaces. When asked to refine, keep the existing identity, copy, behavior, and everything outside the named scope. When asked to redesign, keep the product's facts and function but treat the old look as an anti-reference. Never split the difference.
3. Name the subject, the audience, and the primary job before designing. Distinctive choices come from the subject's own materials, vocabulary, and context, not from the category's habits.
4. Pick the mode first (see Persuade vs operate). It decides how much expression the surface may carry.
5. Spend boldness in one place. One memorable element, everything around it quiet and disciplined. If every element got louder, the page got flatter.
6. Do not announce the checklist while building. Build to the floor silently, then verify.
7. Never use symbols tied to hate movements or militarism as decoration, even when the subject's world touches them. Use that world's neutral forms.
8. Ask before replacing factual copy or adding claims. Demonstration data may be invented but label it as sample data.

## 1. Bans

These are the category's reflexes. Only the brief's own words can earn one back, except where marked absolute.

1. BAN (absolute): a small label or eyebrow above a heading. The heading carries its own weight. Delete the label.
2. BAN: tracked-out ALL-CAPS labels as a habit above every heading or section.
3. BAN: section numbers (01 / 02 / 03) unless the content truly is a sequence the reader needs, such as steps or a timeline.
4. BAN: same-size cards of icon plus heading plus text as the structure of the page. Cards are the lazy container.
5. BAN (absolute): cards nested inside cards.
6. BAN: the hero-metric template, meaning a big number, a small label, a row of supporting stats, and an accent.
7. BAN: gradient text. Emphasis comes from weight or size.
8. BAN: accenting one word in a headline with italic, bold, or a different color as a default move.
9. BAN: glass and blur used as decoration. Use them only as a specific, justified effect.
10. BAN: a colored border-left or border-right thicker than 1px on cards, list items, callouts, or alerts.
11. BAN: hard offset shadows such as 4px 4px 0 outside a genuinely neobrutalist world. A zero-blur block shadow is a costume, not a depth system.
12. BAN: zero-offset colored glow halos as shadows. Shadows need an offset and a soft blur.
13. BAN: a modal for a task that needs neither interruption nor protected focus. Exhaust inline and progressive options first.
14. BAN: sparklines, progress rings, and soft-shadowed rounded rectangles used as stand-ins for real content.
15. BAN: monospace as a costume for "technical". Mono is for code, data, and measurement only.
16. BAN: emoji or Unicode glyphs standing in for icons. Draw icons from one real library or authored SVG, in one consistent stroke and weight.
17. BAN: a system display face (Impact, Arial Black, the platform sans) as the display voice of a page with its own world. Source a face whose character fits.
18. BAN: geometric masks (circle, polygon, radial cutout) faking the outline of a photographic subject. Derive a real matte or use a cut-out asset, or omit the effect.
19. BAN: choosing light or dark by category. Decide from the use scene: who is looking, where, under what light.
20. BAN: one identical fade-and-slide-up entrance on every section, and a hover lift on every card.
21. BAN: a spaced em dash in labels ("WORD - fragment"), middle-dot meta strings ("A · B · C"), and a trailing arrow appended to every link or button.
22. BAN: one border radius and one soft grey shadow applied to everything regardless of hierarchy.
23. BAN: gradient washes as decoration, and gradients or glass standing where an authored asset belongs.
24. BAN: tinted near-black (#0B0B0B, #111) used as a stand-in for a considered dark.
25. BAN: bounce and elastic easing used by reflex.
26. CHECK: if someone could guess your aesthetic from the product category alone, or from the category plus its most obvious avoidance, rework it until neither guess works.

## 2. Saturated looks to avoid when the brief leaves the axis free

AI output clusters in a few looks. They are legitimate only when chosen for the subject.

1. Warm cream ground, high-contrast serif display, terracotta or warm-clay accent (near #D97757).
2. Near-black ground with one neon accent (acid green or vermilion) and glowing edges.
3. Broadsheet editorial: hairline rules, zero radius, italic display serif, dense newspaper columns, small tracked mono labels.
4. Flat saturated ink with black boxes, hard offset shadows, and heavy condensed display type.
5. The SaaS kit: identical rounded cards, same grey shadow, gradient wash.
6. Warm, bookish, family, or child-facing subjects drifting to cream, serif with italic accents, and lamplight. Treat that first palette as already spent and start from the subject's saturated materials (cloth, thread, jackets, endpapers, toys).
7. Fonts that signal you stopped looking: Fraunces, Playfair Display, Cormorant, Lora, Crimson, Newsreader, Syne, Space Grotesk, Space Mono, IBM Plex, Inter as display, DM Sans, DM Serif, Outfit, Plus Jakarta Sans, Instrument Sans. Use one only with a reason no other face could meet. "Books want a serif" or "tech wants a mono" is never that reason.
8. CHECK: write a short plan (4 to 6 named hex colors, type roles, a layout concept with alignment, 2 or 3 principles), then compare it against what you would produce for any similar prompt. Revise any part that matches the generic version before coding.

## 3. Color and contrast

1. CHECK: body text and placeholder text at least 4.5:1 against its ground. Large text at least 3:1. Controls, icons, and focus indicators at least 3:1.
2. CHECK: contrast in every state (hover, disabled, selected), over images and overlays, and in both light and dark themes. Do not trust your eyes; compute it.
3. On colored surfaces, derive secondary text from that hue or from the foreground. Never put washed-out neutral grey on a colored ground.
4. Pick a color strategy before picking colors: Restrained (tinted neutrals plus one accent), Committed (one saturated color owning roughly 30 to 60 percent), Full palette (3 or 4 named roles), or Drenched (the surface is the color). Persuade pages may go bolder; operate pages default to Restrained.
5. Color commits at page scale. Let the strongest color own whole regions or roles instead of scattering tiny accents over a neutral field.
6. Build roles, not swatches: canvas, elevated surface, primary and secondary text, action, focus, selection, border, success, warning, error, info, and data series if needed.
7. Reserve the accent for primary actions, selection, and state. Never spend the action color on decoration.
8. Tint neutrals toward the brand hue only when it creates cohesion. A plain grey is fine if the world calls for it.
9. For new web palettes use OKLCH. Vary lightness along a ramp and reduce chroma near white and black. Prefer explicit colors over stacks of translucent overlays so contrast does not depend on what sits behind.
10. Dark mode is composed, not inverted: design surface elevation and contrast explicitly.
11. Never rely on color alone. Pair it with text, shape, icon, or position. For data series vary lightness, shape, label, or pattern too.
12. Keep semantic meanings stable (red for danger and so on) but respect domain conventions.
13. Choose hue from product meaning and the subject's world, never from a stock category association.
14. Quiet is not grayscale. When toning down, drop saturation to roughly 70 to 85 percent, cut color variety, and let neutrals work, but keep the point of view.

## 4. Type

1. CHECK: body measure 65 to 75 characters (never above 80). Serif can run slightly longer and wants slightly more line height than sans.
2. CHECK: display size at most 6rem, tracking no tighter than -0.04em, headings balanced (text-wrap: balance).
3. CHECK: obvious steps in size and weight between roles. If two adjacent sizes or weights are too close to mean different things, separate them.
4. Body at least 16px on the web. Use 14px only for genuinely secondary text. Inputs under 16px trigger forced zoom on iOS Safari.
5. Use one family or two. If two, make them clearly distinct and give the second a job the first cannot do.
6. Choose faces deliberately for the subject, not the defaults you would reach for on any project (see section 2).
7. Set a real scale with named roles (heading, body, label, metadata, data). Repeated roles stay identical across screens and states.
8. Let size, weight, space, and tone share the work of hierarchy. Do not ask size alone.
9. On dark grounds, give light text slightly more line height, a touch more tracking, and one weight step up if the face needs it.
10. Tune line height to the face, measure, language, and contrast. Wider lines get more leading.
11. Use tabular numerals for aligned data, and proper code and label styling where content calls for it.
12. Pick either paragraph spacing or first-line indent for paragraph rhythm. Using both double-marks the boundary.
13. Load only the font files and weights actually used, with metric-matched fallbacks so text never goes invisible or jumps.
14. Preserve browser zoom and user font settings. Test 200 percent zoom.
15. Type used as a headline or visual element should be an active design choice, not a neutral delivery vehicle.
16. Persuade pages: display type may carry the voice with decisive contrast and fluid scale. Operate and read pages: a fixed rem scale, a tighter ratio (about 1.125 to 1.2 per step), often a single well-tuned family. Do not use fluid headings in product UI.
17. Monospace is for code, parameters, and small data labels. Never for running text or headings by default.
18. Never use display fonts for UI labels, buttons, or data.

## 5. Layout and spacing

1. CHECK: tight within groups, generous between groups, and more space above a heading than below it. Read the computed values rather than trusting the eye.
2. Group by proximity before adding containers or dividers. Boxes should not compensate for weak spacing.
3. Use a documented spacing scale on a 4-unit base. An 8-only scale lacks useful middle steps. Do not invent one-off values.
4. Create rhythm from contrast between tight and generous intervals. One spacing value repeated everywhere gives everything equal weight.
5. Squint test: with the page blurred, you should still identify the primary element, the secondary element, and the major groups in order.
6. Use cards only when content is genuinely a set of equivalent items. Prefer spacing and alignment for structure. Repetition should aid recognition; break it when priority changes.
7. Pick an alignment (left or center) and hold it. Fix optical alignment as well as mathematical alignment, but only after inspecting the render.
8. Use gap for sibling rhythm. Prefer container-aware components when one component appears in different contexts.
9. Responsive is structural: reorder, collapse, reflow, or reveal based on what matters, not just shrink. DOM and focus order must still match visual order.
10. Breakpoints come from content, not device names. Three usually suffice (about 640, 768, 1024). Use clamp() for fluid values in marketing surfaces.
11. Touch targets at least 44 by 44px, even when the visible mark is smaller. Never make functionality depend on hover; gate hover effects with the hover media query and the pointer media query.
12. Respect safe areas on notched devices (env(safe-area-inset-*)).
13. Use depth only when it clarifies state or hierarchy.
14. Pace a long page like a studio: vary density, scale, image, motion, and quiet inside one grammar. A dense passage earns a quiet one. End on a real close. Keep one spacing rhythm throughout.
15. The first viewport is a thesis, not a header. Open with the most characteristic thing in the subject's world (a headline, image, live demo, or interaction), shown at real scale. Memory test: after one viewport, what would someone describe an hour later? If the answer is only a mood, commit harder.
16. Prove, do not claim. Show the product doing its job instead of describing it.
17. Overlays must escape clipped containers. A dropdown inside an overflow hidden or auto ancestor gets cut off; use a dialog, the popover API, fixed positioning, or a portal.
18. Watch selector specificity. Type-based and element-based classes (a section class versus a button class) can cancel each other's padding and margin.

## 6. Components and states

1. CHECK: every interactive control has default, hover, focus, active, disabled, loading, and error states, plus success where it applies. Do not ship half.
2. CHECK: visible keyboard focus on everything, logical tab order, proper labels, semantic HTML.
3. CHECK: real content in the layout, working controls, responsive composition.
4. Use skeletons for loading, not a lone spinner in the middle of content. Show determinate progress only when it is real; never fake progress or delay completion for a flourish.
5. Empty states teach and invite. Distinguish first use, no results, active filters, no permission, and failure. Always give a next action.
6. Errors say what failed, why when known, and how to recover. Do not use raw codes as the message. Do not apologize or joke about money, privacy, loss, or blocked work.
7. Forms: persistent labels (placeholders are examples), format rules shown before submit, inline errors near the field, preserved input after an error, no needless blocking, double-submit prevention.
8. Destructive actions name the object and the consequence. Prefer undo over a confirm dialog when recovery is safe. If a confirm is needed, label buttons with the action, not Yes, No, OK, or Submit.
9. Keep one component vocabulary across the whole product: the same button shape, the same form controls, the same icon style. If two save buttons differ, one is wrong.
10. Do not reinvent standard affordances (scrollbars, selects, modals) for flavor on operate surfaces.
11. Copy is design. Use the product's own language, active voice, sentence case, and specific verbs ("Save changes", not "Submit"). Name an action the same way through the whole flow (Publish then "Published"). Say each idea once; cut headers that restate intros.
12. Name things by what users understand, not by how the system is built.
13. Write complete translatable messages, keep variables reorderable, and leave room for expansion. Use proper plural handling.
14. Icon-only controls need accessible names. Alt text conveys the image's information; decorative images get empty alt.
15. Theme the browser surfaces you did not draw: text selection color, caret, scrollbars, focus rings, underline offset, tabular numerals. Defaults there are the cheapest sign of an assembled page.
16. Author the content: names, entries, covers, thumbnails, copy at production fidelity. Do not fill the gap with chrome (gradients, generic icon tiles, many-point clip-path polygons).
17. Delight belongs at moments that earn it (first use, completion, recovery), proportional to frequency and consequence, and must not block the task, play sound uninvited, or wear out on repeat. Generic whimsy is worse than neutral clarity.

## 7. Motion

1. CHECK: one authored moment per page, not scattered effects. Operate surfaces get feedback and state motion only, with no orchestrated page-load sequence.
2. Motion must acknowledge an action, explain a state or spatial change, preserve continuity, or direct attention. Otherwise cut it.
3. Timing: 100 to 150 ms for immediate feedback, 150 to 300 ms for routine state change, 300 to 500 ms for layout, overlay, or view changes, 500 to 800 ms only for a deliberate focal entrance. Exit faster than entrance. Product UI stays at 150 to 250 ms.
4. Easing: exponential ease-out such as cubic-bezier(0.16, 1, 0.3, 1) for arrivals, ease-out-quart for understated motion.
5. Content must be visible in its default state so a failed load never hides the page.
6. Reach beyond transform and opacity when it serves the idea (blur, backdrop-filter, clip-path, mask, shadow), but bound those effects to small regions and confirm they stay smooth. Use one strong material idea, not a stack of techniques.
7. Stagger only when a list appears as a list, and cap total delay. Never stagger every scrolled section.
8. Do not animate layout-driving properties (width, height, top, left, margins) casually. Use transforms, FLIP, or grid techniques. Apply will-change only during known animation. Aim for 60fps; below about 50, simplify.
9. CHECK: every animation has a reduced-motion path that removes spatial movement but keeps opacity, color, and state feedback. Reduced motion means gentler, not none.
10. Nonessential loops stop when offscreen or hidden. Respect autoplay and sound preferences.
11. A focal moment must come from this product. A generic fade-and-rise, hover lift, parallax layer, or scroll reveal is not a concept.
12. Quieter motion: shorten distances to 10 to 20px instead of 40, remove decorative animation, never bounce.
13. Interrupted gestures: if a second pointer lands, the gesture is cancelled, capture is lost, the pointer releases outside, or the window loses focus mid-drag, clear the drag state and release capture. The next tap or drag must work without a reload.

## 8. Imagery

1. Use real, verified imagery when the brief implies it. Search for the subject's actual physical object, not the category. One decisive photo beats five mediocre ones. Confirm stock URLs resolve.
2. An image slot names a job, an anchor, and a piece of evidence. It is not a cue to drop in a decorative photo.
3. Reserve space to prevent layout shift: set aspect-ratio or dimensions, use responsive sources, never load a 3000px file for a 300px slot, and write useful alt text.
4. Keep text readable over any image (check contrast at the worst region).
5. Icons come from one family with one stroke weight, size, and optical alignment.
6. A raster or illustration that the world needs is authored or generated at asset quality, not approximated with CSS shapes.
7. When a world is an object (a book, a facade), the page is that object seen once, with its real form. Its parts must still work as a page: navigation reads as links, text reads against its backdrop, actions look clickable.

## 9. Make it bolder, or simpler, on purpose

Bolder:
1. Scope is sovereign. Touch only the named target. Add no new colors, fonts, radii, shadows, or primitives the surface does not already own. If the system cannot express the direction, ask first.
2. A flat section usually opts out of moves its neighbors already make. Raise it to that level: full-strength display type, the signature motif, the density and pacing.
3. Commit, then clarify: make one decisive move completely and quiet what surrounds it.
4. Give the target its own rhythm so it reads as a peak in the scroll.
5. Skeleton test: strip the copy. If the bare structure no longer says what the section is and why it matters, the boldness lives only in text size.
6. Adding more effects is the opposite of bold.

Simpler:
1. There is one primary goal per surface and one primary action per view.
2. Cut redundant elements, repeated information, decorative noise, and extra variants. Use 1 or 2 colors plus neutrals, one family, 3 or 4 sizes, 2 or 3 weights.
3. Flatten nesting; remove cards that spacing can replace.
4. Use progressive disclosure for secondary detail; use smart defaults; remove steps.
5. Halve the copy, then halve it again. Plain language, active voice.
6. Do not remove needed function, accessibility, or hierarchy, and do not make things so spare they are unclear.

## 10. Polish checklist

Fix in this order: broken or blocked tasks and misleading state, then missing states, then flow and hierarchy drift, then visual and motion inconsistency, then code cleanup. Do not perfect one corner while the rest sits below the same bar.

1. CHECK: match neighboring screens in terminology, disclosure, save behavior, and patterns. Promote a repeated value to a token; do not build an abstraction for a single exception.
2. CHECK: contrast, focus, and touch targets in every state and both themes.
3. CHECK: no layout shift, no console errors, no dead code, debug output, unused imports, or obsolete styles.
4. CHECK: test mobile, a mid-width, and a wide layout, plus zoom.
5. Hardening, test with real extremes:
   - Names of 100+ characters, empty and single-character values, emoji, RTL text, CJK text, accents.
   - Lists of 1000+ items; virtualize or paginate, never load 10,000 rows.
   - German-length translations (budget 30 to 40 percent more space). No fixed widths on text containers.
   - Offline, slow connection, timeouts, 400/401/403/404/429/500 responses, permission-limited and read-only states.
   - Rapid repeat clicks (disable while submitting), race conditions, optimistic updates with rollback.
6. Truncation patterns: single-line ellipsis, multi-line clamp, overflow-wrap for long strings, min-width 0 on flex and grid children so they can shrink.
7. Use logical CSS properties (margin-inline-start, padding-inline) so RTL works. Format dates, numbers, and currency with Intl.
8. Validate on the server as well as the client. Never block the whole interface because one component errored.
9. Accessibility resilience: full keyboard use, focus management in dialogs, skip links on long pages, live regions for dynamic changes, do not depend on color alone, check high-contrast mode.
10. Performance: LCP under 2.5s, INP under 200ms, CLS under 0.1. Lazy-load below the fold, size images correctly, debounce search (about 300ms) and throttle scroll handlers, clean up listeners, timers, and requests on unmount.
11. Finish with a source diff: remove accidental churn, orphaned code, and temporary artifacts.
12. A clean automated scan is a floor, not proof of quality. Judge the rendered result and the real interaction path.

## 11. Verification protocol: build once, inspect once, fix once

1. Build fully and committed on the first pass. Later passes make the committed thing clearer; they never dilute it.
2. Inspect once, in a single batched round: desktop and mobile together on the web (add the user's own viewport width if known), or each shipped device class on native. Run every CHECK above against that one render.
3. Before capturing, settle or disable entrance animations. An element hidden mid-animation looks missing and gets "fixed" into a regression. Capture full-page shots from the top of the document, then open each file once to confirm it shows what its name claims (no blank or black regions, no half-loaded state).
4. Critique the render against the brief: coverage of every requirement, first-time clarity (what is this, why care, what to do, within seconds), and the concept's actual promise.
5. Fix everything the round showed in one batch. Confirm with at most one more round. Two rounds is the ceiling.
6. After round two, stop polishing. No further defect hunts, micro-edit loops, or rebuilds. Report remaining gaps honestly.
7. Run any automated style scan once on the changed files, fix what is mechanical, and report the rest.
8. For gestures and device behavior, say what produced the evidence (emulated viewport, synthesized touch, which engine, or real hardware) and name what stayed untested. Screenshots verify layout, never gestures.
9. Give a verdict at the scope you actually checked. "These three fixes are resolved" is a claim you can support; "nothing remains" usually is not.

## 12. Persuade vs operate

Choose the mode from the surface requested, not from the product. A tool's landing page is persuade. A fashion house's documentation is read.

Persuade (landing pages, campaigns, pricing, marketing):
1. The visitor decides and acts; the design is the product.
2. The opening must make the offer understandable and desirable, expose the real action in working form (a route search, open appointment slots, add to cart), and show something only this product can prove. A decorative link pointing elsewhere does not count.
3. A world may own the page's type, ground, and major surfaces, but never reduce to a painted poster with no working parts. Navigation stays readable as links, text stays readable over art, the primary action stays unmistakable, and sections keep a steady vertical rhythm.
4. A world reduced to an accent on a neutral template is the category default wearing a sticker. A split hero (copy left, product right, badge row below) or a centered headline over a row of equal cards is the template whatever its paint.
5. Bolder color strategies and display type with a point of view are allowed. Ship real imagery when the brief needs it.

Experience (portfolios, galleries, showcases):
1. The work leads from the first viewport; the interface recedes.

Operate (app UI, dashboards, editors, admin, settings, tools):
1. Familiarity is a feature. A user fluent in the category should trust the screen at once and never pause at an oddly built component. The bar is earned familiarity, and the tool disappears into the task.
2. The world lends only type, palette, density, and one named signature move. It never supplies the layout, navigation model, or controls. Use standard buttons, tabs, inputs, selects, sortable tables, and recognizable navigation.
3. Never dress the screen as the world's own interface (a terminal function-key bar, an instrument bezel, ledger paper as a table).
4. Restrained color is the floor, but color does real jobs: a committed shell or rail, state colors, data series, selection. A grey screen with one accent is the default without the polish.
5. Use a semantic state vocabulary (hover, focus, active, disabled, selected, loading, error, warning, success, info) and a second neutral layer for sidebars, toolbars, and panels.
6. Density is allowed. Tables with many rows and dense labels are fine when users need them. Prose still holds 65 to 75 characters.
7. Motion at 150 to 250 ms, state only, no load choreography.
8. Design the shell first (navigation, work areas, the data read first, its states), then place the signature move. Use realistic data with plausible values and units, and show at least one meaningful state such as an alert, a degraded service, or an empty filter result. A headline number that changes over time shows its recent history.
9. Self-check: with the name covered, does it read as a working product of its category, can the task be done from it, and is it at least as clean as the category standard and more distinctive?

Read (docs, articles, guides, help, changelogs):
1. Structure for comprehension first. Documentation reads as documentation, a guide as a guide, a changelog as a changelog.
2. The world owns the frame (masthead, navigation rail, ground, title and section openers, the way code and tables are set). The reading column stays calm: a reading face, real contrast, a measure of 60 to 75 characters at about 16px, nothing performing behind the text.
3. Show where the reader is, how to go on (contents, next and previous), and answer the reader's question early.
4. Monospace is for code and small labels, never body or headings by default.
5. Never let the page read as a poster, cover, or photographed book. If the world reaches into the column, pull it back to the frame.

## 13. Critique method

1. Review the rendered page, not only the source. Form your design judgment before reading any automated scan output so the scan cannot anchor it.
2. Run two independent assessments, a design review and a mechanical scan, then merge them into one report: where they agree, what the scan missed, which scan hits are false positives. Never paste them side by side.
3. CHECK: open with a specificity verdict. Could an unrelated product use this composition, interaction, and visual language unchanged? If yes, that outranks every craft note.
4. Score ten usability heuristics from 0 to 4 and be honest: 4 means genuinely excellent and most real interfaces land at 20 to 32 of 40. The ten: system status, match to the real world, user control and freedom, consistency and standards, error prevention, recognition over recall, flexibility and efficiency, minimalist design, error recovery, help.
5. Mark a heuristic n/a with a one-line reason when it cannot apply (shortcuts and help on a landing page or portfolio) and score against the applicable maximum. Read bands as a percentage: 90+ excellent, 70+ good, 50+ acceptable, 30+ poor, below that critical.
6. Tag each issue P0 (blocks the task), P1 (major difficulty or confusion, fix before release), P2 (annoyance with a workaround), P3 (polish). If torn between two levels, ask whether a user would contact support; if yes it is at least P1.
7. Report 3 to 5 priority issues ranked by impact, each with the problem named, why it hurts users, and a concrete fix. Add 2 or 3 specific strengths, minor observations, and a few provocative questions. Cut hedging such as "consider exploring".
8. Be specific ("the submit button", not "some elements"), do not soften criticism, and do not pad the list with P3 noise. If everything is important, nothing is.
9. Walk the primary action as 2 or 3 personas and name the exact elements that break for each. Power user: no shortcuts, forced tutorials, unskippable animation, one-at-a-time where batch fits. First-timer: icon-only nav, jargon, no visible help, no confirmation. Accessibility-dependent user: click-only interaction, missing focus, color-only meaning, unlabeled fields, time limits. Stress tester: silent failures, empty states with no guidance, data lost on refresh. Distracted mobile user: key actions at the top of the screen, no state persistence, heavy assets, tiny targets.
10. Pick personas by surface: landing page (first-timer, stress tester, mobile), dashboard (power user, accessibility), checkout (mobile, stress tester, first-timer), onboarding (first-timer, mobile), data-heavy tools (power user, accessibility), forms (first-timer, accessibility, mobile). Add an audience-specific persona only from real product context; never invent audience details.
11. CHECK: cognitive load, 8 items: single focus, chunking (4 or fewer per group), grouping, visual hierarchy, one decision at a time, 4 or fewer visible choices at a decision point, no working-memory bridge between screens, progressive disclosure. 0 to 1 failures is low load, 2 to 3 moderate, 4 or more critical.
12. Working-memory limits: up to 4 options is fine, 5 to 7 needs grouping, 8 or more is overloaded. One primary and one or two secondary buttons with the rest in a menu, top-level navigation of at most 5, documentation sidebars of at most 4 siblings per level before grouping, and a gallery index that asks one question per screen.
13. Name recurring load failures when you see them: wall of options, memory bridge (step 3 needs step 1), hidden navigation (no current location), jargon barrier, uniform visual weight, inconsistent patterns for the same action, multitasking demand, context switching between screens for one decision. Fix by grouping, repeating context where needed, showing location, sequencing, and co-locating what a decision needs.
14. Review the emotional journey: peak-end rule, valleys, and reassurance at high-stakes moments.
15. Reviewing a finished build, confirm evidence first. Every required viewport capture must exist and be valid (no blank or black regions, content matching the filename, document top visible). A missing capture fails the same as a malformed one, a review on invalid evidence binds nothing, and the user's own screenshot outranks yours.
16. Check fidelity against an inventory of the reference's salient elements written before you read the builder's summary. Classify each as match, acceptable adaptation, missing, contradicted, or added without approval. An adaptation counts only when it cites the answer, brief, accessibility need, or product fact that forced it.
17. CHECK: three rows are mandatory in every fidelity pass. Type: lettering character, width, weight, contrast, terminals. Material: flat CSS or clean vector where the reference shows painted, textured, or photographic material is contradicted. Ground: sample the page field's value and temperature; drift toward warm cream (light) or blue-black slate (dark) is the usual miss.
18. BAN: faked physicality (CSS bevels, embossing, stamped-metal or chalk effects imitating a material the page never renders). It is contradicted on its face. A primary action the reference physically works, stamps, or dissolves is a signature element; its plain rectangle is contradicted.
19. Hold the build against the section 1 bans as well. A banned element is a fix even when the reference contains it.
20. Dispositions: recapture (evidence failed), rebuild (fidelity failed wholesale), fix (material fixes remain), ship (no contradicted or missing row). Calibrate against the reference and the world's quality bar, never against visible effort. A page a design director would send back is "fix" at best.
21. When the focal element's material is contradicted, or contradiction is the page rather than the exception, do not order patches. Make the first fix a rebuild directive naming the regions to re-derive and the assets to produce. Phrase any fix that needs an asset as "produce this region as a raster", never as a style tweak.
22. List at most 8 ordered fixes, fidelity failures ahead of craft, plus one line naming what must not be diluted while fixing.
23. Scoring fixes afterward: mark each resolved, partial, or unresolved from what the new capture visibly shows. A fix you cannot see is unresolved, moved positions without the named quality is partial, and the verdict covers only the fixes scored. Name at most three regressions the batch introduced and start no new hunt.
24. Never suppress a scan finding to get past it. Fix real problems. Exempt only a confident false positive or sanctioned exception (a deliberate demo, a literal bouncing ball, a user-confirmed choice) at the narrowest scope with named evidence, and ask once when unsure.
25. Technical audit, which documents and does not fix: score accessibility, performance, theming, responsive behavior, and implementation integrity 0 to 4 each (of 20: 18+ excellent, 14 to 17 good, 10 to 13 acceptable, 6 to 9 poor). State impact for every issue, list systemic patterns ("hard-coded colors in 15+ components") and positives, and verify false positives before reporting.
26. CHECK: a global reduced-motion rule that crushes every duration to near zero is a defect because it kills useful feedback. Also flag flashing above threshold and motion that blocks focus, reading, or task completion.
27. CHECK: custom sliders, drag surfaces, and scrollable control strips. Tap, complete a full drag with the target input, swipe across the control along the page's scroll axis (page scrolls, control stays inert), and start a drag along the control (control moves, page stays). Code tells: mouse-only handlers, no touch-action on a pointer drag surface, drag state nothing clears on cancel.

## 14. Native and mobile platform rules

On native, platform conventions govern structure, navigation, and interaction in every mode. Brand expresses through tint, type, motion, content, and the platform's theming layer.

1. CHECK: would a fluent user of this platform trust the app or pause at off-spec controls? The tell is a port: web-shaped buttons, hover-dependent affordances, reinvented navigation bars, a back arrow that ignores the system gesture, or one platform's idioms wearing the other's skin.
2. Declare the platform before designing: web, iOS, Android, or adaptive (one product that adapts its language per OS). Mobile web stays web. A native wrapper around a site does not make its design language native. A cross-platform app that uses Android's system on both still owes iPhone safe areas, Reduce Motion, and edge-swipe back.
3. iOS structure: lay out inside safe-area insets (nothing under the notch, island, home indicator, or rounded corners). Tab bar for 2 to 5 top-level sections (sections, never actions), navigation stack for hierarchy, sheet for a self-contained task. No custom global navigation or mixed metaphors.
4. BAN: disabling or overlaying the left-edge swipe back on iOS. Use large titles on top-level screens that collapse to inline on scroll; deep detail screens stay inline.
5. iOS touch and type: 44 by 44 pt minimum with breathing room. Use the system text styles so Dynamic Type works, with no hard-coded point sizes. Keep body and controls on the system face (a brand face may appear in display moments), body at 17 pt, never below 11 pt.
6. iOS color and materials: semantic system colors that adapt to Dark Mode and increased contrast (raw hex breaks there), Dark Mode designed and tested, one tint color for interactive elements, and system materials for blur behind bars and sheets instead of hand-rolled glass.
7. iOS components: use platform controls (switch, segmented control, stepper, pickers, action sheets, alerts, context menus, swipe actions) and the platform symbol set at matching weight. Reinventing these is the most common native slop. Use sheets for focused dismissible tasks and full-screen covers for immersion, with clear Cancel and Done and swipe-to-dismiss honored unless data loss needs a guard. Settings-shaped content uses grouped inset lists, not bespoke card stacks.
8. iOS motion: system transitions (push slides, sheets rise, dismiss reverses the entrance). Custom transitions that fight the navigation model disorient. With Reduce Motion on, crossfade instead of parallax and large slides.
9. Android structure: follow Material 3 and theme the brand through its color roles, type scale, shape, and motion. Navigation bar (3 to 5 destinations) at compact width, rail or drawer at expanded width; never ship a phone bottom bar untouched on a tablet. Top app bar for screen context, paired with a FAB when there is one primary action.
10. Android system behavior: honor the Back button and predictive Back gesture without trapping or hijacking it. Go edge-to-edge and apply status bar, navigation bar, cutout, and keyboard insets so nothing hides behind them.
11. Android touch and type: 48 by 48 dp minimum with at least 8 dp between targets. Map text to the scale roles (display, headline, title, body, label) instead of hand-picking sizes, set type in sp so it follows the system font size, and theme a brand face through the scale.
12. Android color: use semantic color roles that resolve light, dark, and contrast variants (raw hex breaks there). Derive from the wallpaper (dynamic color) where it fits, with a static fallback scheme. Dark is a first-class scheme. Convey elevation with tonal surface levels, not arbitrary drop shadows.
13. Android components: use the real component set (filled, tonal, outlined, and text buttons, chips, snackbars, bottom sheets, dialogs). Never port iOS controls. One FAB for one primary action, never stacked or spent on a secondary task. Snackbars for transient feedback, dialogs only for decisions that must interrupt. Use container transform, shared axis, and fade-through motion, and honor the system remove-animations setting with a crossfade or cut.
14. Adapting phone to tablet means restructuring, not stretching. Drive structure from size classes or window size classes, never device-model checks. Sidebar or rail replaces the bar, list and detail sit side by side, popovers replace phone sheets. Split-screen and multi-window can hand a phone-width window to a tablet, so size-class layout must handle it.
15. BAN: locking orientation to dodge a layout bug, and hiding core functionality on smaller devices. Landscape restructures into panes and repositioned controls; it never clips or letterboxes. Foldables react to posture and hinge; test folded, unfolded, and tabletop.
16. Translate idioms between platforms, never transplant them: tab bar to navigation bar or rail, edge-swipe back to predictive Back, action sheet to bottom sheet or dialog, platform pickers and switches to their counterparts, symbol set and system face to the other platform's, push and sheet transitions to shared-axis and container transform. Carry only the expressive layer (palette intent, type accent, motion personality).
17. Porting a website: reconform, do not reflow. Replace web navigation with the platform model, HTML-shaped controls with native controls, hover affordances with touch-first ones, and px type with scalable type.
18. Verification: capture from the simulator or emulator, never a browser, for every shipped device class (at least one phone, plus one tablet when tablets are a target). Include dark appearance and a large text size (about 130 percent) in the pass to catch clipped labels. State whether the evidence came from a simulator or hardware; gestures, refresh rate, and performance need real devices.
19. CHECK: native audit dimensions, 0 to 4 each: accessibility (labels, traits, focus order, text scaling, targets, Reduce Motion, contrast), performance (startup, virtualized lists, main-thread jank, wasted re-renders, full-size images decoded for thumbnails), theming (no hard-coded colors, both appearances, static fallback), platform conformance (system gestures, insets, navigation, controls, one icon set), adaptivity (size classes, orientation, keyboard insets, multitasking, foldables).

## 15. Asset and imagery pipeline

1. CHECK: classify every region by what its pixels are, not by what feels easy to build. A figure, product object, machinery, any illustration with perspective, shading, or draftsmanship, and any named texture (cloth, paper grain, leather, brushed metal) ships as a raster asset. Text, controls, chrome, diagrams with countable elements, flat shape systems, and anything that moves, scales, or responds are drawn in code.
2. BAN: describing a sculpted finish as "CSS", faking a torn edge with a many-vertex clip-path, or drawing an illustration as inline SVG beyond icon scale (under about 64px, a few paths). Callout lines and arrows that annotate a drawing belong to that drawing's asset, with only the labels set as text. A chart drawn from data at runtime is a chart, not an illustration.
3. Dropping an image-native region is a scope decision the user makes, never a silent flattening after approval.
4. Produce each raster at least 1.5 times its slot size, regenerated from the reference with UI text and chrome removed. The page draws text, controls, radius, shadow, and layout; the asset carries only what code cannot draw.
5. BAN: shipping a crop of the reference mock as an asset. A crop is a reference only, and shipping it turns a beautiful mock into a blurry site.
6. Isolated figures, objects, and line drawings are transparent cutouts with native alpha so they sit on the page's own ground. Photographs, full-frame illustrations, and textures stay opaque. Never chroma-key or flatten a transparent output.
7. CHECK: inspect every cutout on light and dark grounds. White paint stays solid, interior holes clear, fine edges carry no halo, and glass or soft shadows read as translucent (partial alpha alone does not prove it). If a tool returns opaque pixels or a painted checkerboard, retry another route or report the blocker.
8. Textures are a clean patch mirror-tiled to size. A frame (window, doorway, arch) is a transparent cutout with a fully transparent opening, no baked view or glow across it, and the content seen through it is its own image region.
9. Split regions by what varies independently: content the site swaps (room photos, products, people), moving parts (shutters, doors, anything an interaction moves), and structure (frames, surrounds, ornament). Overlaps are composited in the page, not baked.
10. CHECK: an asset's box holds its whole artwork with a margin. A box that cuts the artwork shows the artwork minus the cropped side under cover-fit unless the page really crops it there.
11. BAN: an asset applied at near-zero opacity or buried under a wash. That is a compliance token, not a shipped material.
12. Two misses on one asset: keep the better one, flag it for review, and name the drift. Do not loop.
13. CHECK: provenance. Every raster the page references carries the exact generation prompt, or its origin if sourced or stock, embedded in the file. A raster a fix round abandons is deleted in the same batch, and a raster a fix creates is produced under the same rules.
14. Generated imagery is a material, not a claim. Evidence rules bind assertions, specs, testimonials, and photographs presented as real; label synthetic imagery wherever a visitor could mistake it.
15. Source and self-host a face that matches the approved lettering. The closest installed font is a failure, not a fallback. Serve font files from the project instead of a hosted stylesheet.
16. Mock prompts: keep them short (150 to 300 words) and carry only what the image model cannot know, because it stops deciding whatever the prompt pins down. Name the surface as a finished screen edge to edge (no browser window, device, or desk), the product and the visitor's job with real content, what leads, the parts in reading order, and a one-line frame (mark, navigation, utility controls, far edge). Leave sizes, positions, and component styling out unless the user pinned them.
17. CHECK: point at the subject in every render. A render that depicts the world and nothing of the subject fails however faithful its atmosphere. If it could hang as a poster or reads as a photograph with text on it, it is not a mock; regenerate. The visitor's job must be readable from the image alone.
18. Look comes from a picture where one exists. For an established identity, pass a screenshot of a representative page as the reference and add one sentence on what it contributes (chrome, palette, type, component character) and what it must not (its own content, banners, or cards). Describing the style as well overrides the picture.
19. Show three mocks, not one, varied on structure (what leads, topology, sequence, density, focal composition, interaction framing) with the world held fixed. Do not use the first mock as an input image for the others, or all three collapse into one composition. A tidier version of the first adds no choice. Frame portrait at device size for mobile-first surfaces, landscape for desktop.
20. Commitment is depth, not spread. One dominant world move plus supporting material, type, and spacing; the remaining regions hold still at real reading size. Two elements competing at the same scale is shouting. Busy is louder, not bolder.
21. When a mock is approved, it is a spatial contract for composition, topology, element inventory, density, lettering character, and material, not a pixel spec for semantics, accessibility, or reflow. Translation is allowed; replacement is not. Anything not in the mock does not exist on the page: no extra borders, rules, containers, or chrome. Only fonts, icon glyphs, and genuine defects in the mock are open to concession.
22. Build and check the first viewport at the mock's own dimensions with its approved copy verbatim, type sized from measured cap height, before building the rest. Rewording is a stated decision after that check, never a silent one. Then verify the same viewport holds at common desktop widths (1280 to 1600) with proportional sizing, not pixel floors, so nothing it shows is pushed below the fold.
23. Review the plan before building: which regions code draws and which ship as assets. A painted region planned as code is the most expensive mistake in a mock-led build. After three failed attempts at the first-viewport match, stop iterating and put the build in front of the user.
24. Responsive images: srcset with width descriptors plus sizes, the picture element when crops differ per viewport (art direction), modern formats, about 80 to 85 percent quality, and no lazy-loading above the fold.

## 16. Direction finding and mode depth

1. Before choosing a world, name the product's unique mechanism in one sentence, the audience's real scene and cultural home, and what this first surface must prove. Name the page this category always ships and its predictable opposite. Both are the rut.
2. List seven concrete visual systems, artifacts, places, or rituals the audience knows by heart, ordered by resonance, each with a line on why it fits the mechanism and a line on how it looks. Include their graphic and screen traditions (notation, publications, identity programs, data graphics, interfaces), not only physical objects. Also ask what the thing would look like as a physical object and what its world looked like before the web.
3. CHECK: if more than three of the seven share one material family, the search stopped at the subject's most obvious artifact. Dig until the list spans at least three families. A brief that paints its own picture (a product name, a governing metaphor) adds its literal reading to the rut: spend at most one candidate on it.
4. On operate and read surfaces, still draw candidates from the audience's graphic traditions and rituals, never from the tools the audience operates (a terminal, scope, or control panel), which come back as a costume. On persuade and experience surfaces, spend at most one candidate on the audience's own tools.
5. Borrow discipline, not clothes. A challenger's palette commitment, grid density, or structural honesty can raise a direction; a button shadow, display face, or lifted motif is clothes. One world owns the page.
6. Present one fully committed direction with its first viewport, visitor path, signature interaction, and an honest risk line. Keep the familiar category standard available as a quiet exit the user can take, executed at full fidelity if chosen, never recommended by you.
7. Never re-roll or change a direction on taste. Change it only on named factual grounds (it cannot carry the product's truth or task), and when only its materials clash with a pinned look, translate the material and say so.
8. A direction must be viable before it is offered: every claim it visualizes true, a real palette and component family, a distinctive composition with one product-specific experience. Truth binds claims, not demonstrations. Author illustrative material at full fidelity and label it synthetic; refusing a bold direction because its demo data does not exist yet is timidity dressed as honesty.
9. Record the chosen direction in six short blocks before building: thesis (the idea owned and the default refused), own-world (palette and component language recognizable with the content removed), story (what the visitor understands, believes, does), first viewport (exact composition and scale, primary action position), form (the chosen form), and finish (review and documentation are part of done). A block that reads like a mood is not decided.
10. BAN: copying that direction record into anything the browser receives (comments, hidden DOM, data attributes, metadata, bundles).
11. Persuade: the action is the one visitors came for, in working form (route search, open slots, add to cart). A decorative link pointing elsewhere does not count. A committed form that hides the offer or the action has not finished translating.
12. Persuade: the world carries the page but never becomes a picture of it. A viewport painted whole as a facade, cover, or travel poster with no working parts is a picture of the world, not its site. Fix a poster by making its parts work where the world put them, never by moving them into a standard layout on the world's color. The section below starts as a section, not more painting.
13. When the world is an object, the page is that object seen once, at one scale and from one point of view, with its real form. A book opens to two pages on one gutter, never a third panel, and a spine that carries navigation is the book on the page, not a second book.
14. Operate: the signature move gets a concrete name (service health drawn as a transit map, a schedule set in a timetable's column rhythm). A world that shows up only as a color scheme has not found its move. Variants differ in organization (navigation model, work-area division, which data leads, density), never in how much world they carry, and must differ at thumbnail size.
15. Operate: the finish bar is the best product in the category (aligned grid, consistent spacing, a real type scale, clear hierarchy). The signature move adds to a screen that is already that clean. If it reads as an artifact of the world before a product, pull the world back to four things: type, palette, density, one move.
16. Read: the world owns the frame (masthead, rail, ground, openers, how code and tables are set) and the reading column stays calm. The signature move is one system used where it earns its place, never a frame repeated around every element. Pitch candidates from the world's publishing traditions (reference books, specimens, timetables, field guides, manuals). Test with the hardest content the surface holds (a code sample, a reference table, a diagram).
17. When exploring alternatives of an existing element, extract an identity sentence first (real surface and accent values, loaded fonts, topology, corner and shadow treatment, voice). Each variant takes a different primary axis (hierarchy, layout topology, type system, color role, density, structural decomposition) within that identity. Three variants of one axis is a failure, and three color variants must not share a dominant hue. New fonts or hues belong only to an explicit redesign.
18. Refinement versus redesign stays binary. Inside an established world, a section, component, or state inherits the surface and gets no concept tournament. A missing design-system document does not make a project greenfield; first decide whether to preserve, expand, or replace the incumbent.

## 17. Setup and project-context rules

1. Capture durable product truth separately from visual decisions: users and jobs, purpose, positioning (the mechanism a neighbor could not truthfully copy), operating context, capabilities and constraints, voice and brand commitments, evidence on hand, accessibility, platform. Keep visual worlds, palettes, type, and page concepts out of it.
2. BAN: inventing testimonials, customers, benchmarks, pricing, licensing, or deployment claims. Record undecided facts as undecided, and label anything inferred without an answer.
3. Interview only for material gaps the project and request do not answer. Two or three related questions per round, assert the likely reading and invite correction, confirm inferences, and never repeat settled facts. Do not ask for CSS values, colors, fonts, or canned aesthetic lanes. A sparse request needs at least one answer round; a precise one needs a compact confirmation.
4. Questions worth asking: who reaches this, in what situation and state of mind; what must they understand or do; what is uniquely true here; what real content and ranges (minimum, typical, maximum) it carries; which states matter; what must stay untouched; what would make a polished result feel wrong; which platform, performance, accessibility, and localization constraints bind.
5. For greenfield work with no stack, ask once whether they want plain static files, a specific framework, or your pick, and record the answer even when they delegate.
6. When PRODUCT facts already exist, update them rather than creating a competing source, and do not reopen confirmed fields without a reason. In a child app that inherits root context, confirm what is shared and what is app-specific. One inherited record cannot hold two platforms.
7. Keep route-level strategy (mode, audience, job, proof, constraints, chosen direction, memorable moment, open decisions) in a small per-surface brief, not in the product record or the design-system doc.
8. Write the design-system doc after the build, from the built code. Every token and rule must be evidenced by shipped code, and where plan and build diverge the build wins. A rulebook written first gets defended against reality.
9. BAN: canonizing a craft-ban element into the system. A kicker, hard offset shadow, glyph icon, or system display face the build happens to carry is recorded as a defect, never as a house rule future surfaces inherit. Also avoid the reverse: a prohibition that bans a device the world itself uses natively, and a value recorded to make a finding disappear. A value earns its place by the build and legibility.
10. Design-system doc format: tokens in front matter are normative and prose explains them, so never restate a token with a different value. Use up to eight sections in a fixed order (Overview, Colors, Typography, Layout, Elevation and Depth, Shapes, Components, Do's and Don'ts) with exact headings, omitting irrelevant ones. Component tokens cover only background, text color, typography, radius, padding, size, height, width; shadows, motion, focus rings, and breakpoints live in an extension layer.
11. Document with descriptive names plus exact values in parentheses ("deep muted teal-navy (#...)", "gently curved edges (8px)"), group colors by role (primary, secondary, tertiary, neutral), explain where and why each token is used, and add 1 to 3 named rules per section ("The One Voice Rule: the accent covers at most 10 percent of any screen"). Never paste raw class names, extract one-offs, or invent components that do not exist. State plainly when depth comes from tonal layering instead of shadows.
12. Reusable component snippets in documentation are self-contained: utility classes expanded to literal CSS, tokens as variables or literal values, icons inline as SVG, hover and focus-visible states included, scoped class prefixes, no reset bloat. Cover 5 to 10 components that represent the system.
13. Extract to shared components or tokens only what appears 3 or more times with the same intent. Premature abstraction is worse than duplication. Tokens carry semantic names, theme changes remap semantic roles, and two similar-looking buttons with different intent stay separate. Do not create a design system the project does not have without asking where it should live.
14. When drift appears during refinement, classify it before fixing: missing token, one-off that should use a shared component, conceptual mismatch with neighboring flows, or local defect. Fix at the narrowest correct level and ask when a binding principle cannot be inferred.
15. Do not repair project-context drift as a side effect of design work. Report it. Treat a deprecated field as absent for every decision and offer to delete it. A count of commits since a document was edited is not evidence the document is wrong; read it against the current tokens before claiming staleness.

## 18. Adaptation, responsive, and performance

1. Adaptation is rethinking the experience for the new context, not scaling pixels. Name the source assumptions (screen, input, connection, posture) and what breaks in the target before planning.
2. Desktop to mobile: single column, full-width components, bottom navigation or a drawer, bottom sheets instead of dropdowns, thumb-reachable controls, progressive disclosure, shorter and larger (16px minimum) text, a back path in every flow.
3. Tablet: two-column layouts, side panels, master-detail, orientation-aware, denser than a phone but still 44px targets. Desktop: use horizontal space with max-width constraints (do not stretch to 4K), persistent navigation, hover detail, keyboard shortcuts, context menus, drag and drop, multi-select.
4. Print: break pages at logical points, drop navigation and interactive chrome, limit color, expand hidden or shortened content (full URLs), add page numbers and metadata, convert charts to print-friendly versions. Email: 600px maximum, single column, inline CSS, table layout, large button CTAs, no hover, deep links for complex tasks.
5. Write base styles for the smallest viewport and layer complexity with min-width queries. Detect input method with the pointer and hover media queries, not screen size (a laptop may have touch). Never hide core functionality on mobile and never use a different information architecture per context.
6. Viewport-fit cover plus safe-area insets (with max() fallbacks) for notched devices. Prefer feature detection to device or browser detection. Use display none sparingly because the content still downloads.
7. Responsive navigation in stages: hamburger and drawer on mobile, compact horizontal on tablet, full labels on desktop. Tables become labeled cards on mobile. Collapsible detail uses native disclosure elements.
8. Test on real devices (one iPhone, one Android, a tablet), both orientations, 320px and very wide screens, throttled networks, and several browsers. Cheap Android phones reveal what simulators hide.
9. CHECK: measure before optimizing and after. Find the actual bottleneck for this interface (load, interaction, or animation; all users, mobile only, or slow connections) and fix the biggest one first. Do not optimize what is not slow, and never trade away accessibility or function.
10. Loading: modern image formats, correct sizing, lazy-load below the fold only, route-based code splitting, remove unused dependencies, inline critical CSS, preload critical assets and fonts, font-display swap or optional, subset fonts (unicode-range), and limit weights loaded.
11. Rendering: batch layout reads then writes (no read-write loops that force reflow), shallow DOM, containment on independent regions, content-visibility auto for long lists, virtualization for very long ones. Use will-change sparingly, only for known expensive animations.
12. Network: paginate, compress, cache, and request only needed fields. Adapt to slow connections with progressive enhancement and optimistic UI. Remove unused third-party scripts, and measure on real devices and networks, not fast desktop Chrome.
13. Handle each failure status distinctly: 400 show validation, 401 return to sign-in, 403 explain permission, 404 not-found state, 429 rate-limit message, 500 generic error with a support route. Offer retry on network errors and handle timeouts. Core content should survive without scripts where feasible, with fallbacks for unsupported features.

## 19. Onboarding, first run, and message craft

1. Onboarding gets users to the first moment that proves value, not to a full product tour. Define the aha moment and the key first action, teach the 20 percent that delivers 80 percent of the value, and save advanced features for contextual discovery.
2. BAN: forced long onboarding before use, a separate tutorial mode disconnected from the real product, an unskippable or hard-to-find Skip, repeating a tooltip after dismissal, and showing initial onboarding to returning users. Track completion and respect dismissals.
3. Show with working examples and real functionality, one concept at a time, 1 to 3 core concepts, with progress shown ("step 1 of 3"). Collect the minimum at account setup, say why each item is asked, and give smart defaults and sample data so actions work.
4. Guided tours: 3 to 7 steps, spotlight a real element, let users click through, include Skip tour, make it replayable from help, and teach workflow ("Create a project"), not feature labels ("This is the project button"). Tooltips appear at the relevant moment, point at the element, give one line plus the benefit, and are dismissable.
5. An empty state needs what will appear here, why it matters, how to start, a visual, and help when useful. Types differ: first use (emphasize value, offer a template), user cleared (light touch, easy to recreate), no results (suggest a different query, clear filters), no permission (explain and say how to get it), error (what happened plus retry).
6. Message hierarchy per state: the one fact the user needs now, the available next action, context that changes the decision, and the right tone. Say each idea once; when a heading explains the state the intro adds new information or disappears.
7. Action labels name outcomes with a specific verb and object, not the gesture used. Keep one noun and verb per concept across the product and keep a short glossary when inconsistency spans the product. Do not vary words for literary effect.
8. Helper text answers an implicit question instead of restating the control. Link text makes sense out of context. Loading text names the real operation and sets an honest expectation. Routine success is brief and mentions a next consequence only when it changes what the user should do.
9. Never promise a cause or resolution the system cannot know. Do not expose internal codes as the message. Accessible names match visible labels and outcomes, and no message relies on punctuation, color, or an icon alone.
10. Delight: state one thesis, in one sentence, of what the user should feel and why it belongs to this product. Do not manufacture a celebration for an ordinary click, never delay completion to stage a flourish, never trivialize loss, money, privacy, or blocked work, and keep it satisfying on the hundredth use. A moment is specific enough when a neighboring product could not use it unchanged.

## 20. Ambitious effects, color, and motion extras

1. For an ambitious effect, propose 2 or 3 directions with their trade-offs (support, performance cost, complexity) and get the user's pick before writing code. Technically ambitious effects rarely work first try, so preview and iterate visually.
2. Ambition fits context: a particle system suits a creative portfolio and embarrasses a settings page, where instant optimistic saves and a morphing dialog are the extraordinary move. The technique serves the experience.
3. BAN: effects that jank on mid-range devices, bleeding-edge features without a working fallback, sound without explicit opt-in, ambition used to mask weak fundamentals, and several competing extraordinary moments. Focus creates impact, excess creates noise.
4. Every enhancement degrades gracefully (feature-query the CSS, fall back from newer graphics APIs to older ones, keep a good CSS-only experience). Scroll-driven motion is used only when the scroll relationship carries meaning, with a robust static fallback. Lazy-initialize heavy resources near the viewport and pause what is offscreen. Aim for 60fps and simplify below 50.
5. CHECK: removal test (take it away; does the experience feel diminished, or does nobody notice?), device test (phone, tablet, modest laptop), and context test (does it fit this brand and audience?).
6. Write a short motion plan before animating: the focal moment, the continuity changes needing explanation, the feedback needing acknowledgment, and the budget of expensive effects. Test interruption and repeated use. Do not add a dependency for an effect the existing stack expresses cleanly.
7. Color: name the emotional temperature, dominant relationship, contrast range, and dosage before editing, and define primitives plus semantic tokens so a theme change remaps roles. Simulate common color-vision deficiencies. Information carried by color also gets text, shape, an icon, or position. Tonal ramps run about 8 steps from roughly 15 to 95 percent lightness at the same hue.
8. Quieting a loud design: drop weights a step or two (900 to 600, 700 to 500), thin or remove borders, flatten shadows and glows, reduce radius extremes, shrink scale jumps, and return rogue elements to the grid. Check afterward that it still functions, still has character, and reads better over long stretches.
9. Simplifying: replace complex grids with linear flow where possible, move sidebars inline or hide them, reduce a component's 12 variants to the 3 that cover 90 percent of cases, and document what was removed and whether it needs another access point. Do not oversimplify a domain whose real complexity the task needs.
10. Applying a polish pass: walk the whole path with mouse, keyboard, and touch, fix the cause at the narrowest level, and ship only when the feature is functionally complete and consistently finished across the path. Do not smuggle a redesign into polish; if the concept is wrong, say so.

---
Receipt code: granite-2280
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
