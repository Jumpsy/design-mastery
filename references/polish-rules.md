# Polish rules

These rules cover what makes a page look professionally finished, beyond avoiding generic output. They add to the craft, taste and field rules and do not repeat them. BAN means never ship without a written brand reason. CHECK means measure it on the rendered page. The brief still wins over any rule here.

## 1. What amateur looks like and its fixes

1. CHECK: count distinct values. A polished page uses at most 2 font families, 5 to 6 font sizes, 3 to 4 weights, 1 grey family, 1 accent, 3 radii and 3 shadows. More than that reads as assembled by accident. Collapse the extras to the nearest kept value.
2. CHECK: spacing comes from one list (4, 8, 12, 16, 24, 32, 48, 64, 96, 128). Grep the CSS for any padding, margin or gap not on the list and snap it.
3. BAN: equal spacing between every pair of elements. A heading sits at least 2x closer to the text it introduces than to the previous block.
4. BAN: body text under 16px, or grey body text lighter than about #5F5F5F on white. Light grey on white is the most common amateur signal.
5. BAN: text that touches a container edge. Minimum inner padding is 16px on small controls and 24px on cards, 20px on mobile cards.
6. BAN: lines of centered paragraph text longer than 3 lines. Centered text is for headings, short captions and single sentences.
7. BAN: mixed alignment inside one block (a centered heading over left-aligned text over a right-aligned button) without an obvious reason.
8. BAN: a stock photo with a visible watermark, a pixelated logo, a logo smaller than 24px tall, or a stretched image. CHECK: every image keeps its native aspect ratio and uses object-fit with a fixed ratio box.
9. BAN: more than one hero-weight element on screen. One H1, one primary button, one dominant image. If two compete, shrink one to 60 percent of the other.
10. BAN: default browser blue links, default form controls, default focus ring colors and default scrollbars on a designed page.
11. BAN: a template section left in place with only its text swapped (same layout, same icons, same order as the vendor demo).
12. CHECK: fix in this order, because earlier fixes change later ones: spacing and alignment, then type size and weight, then color, then imagery, then depth, then detail. Do not tune shadows on a page with broken spacing.
13. BAN: using bold on everything. If more than about 15 percent of visible words are bold or colored, nothing is emphasized.
14. BAN: icons of mixed fill style (outline next to solid) or mixed corner style (round caps next to square).

## 2. Visual hierarchy tests

1. CHECK: ratio test. The H1 is at least 2.5x the body size on desktop and at least 1.8x on mobile. Subheads sit between, near 1.25x to 1.5x body.
2. CHECK: three sizes per view. Any one screen shows at most three visible text sizes plus small metadata. A fourth size means something should merge.
3. CHECK: two or fewer large elements per screen. Large means taller than 20 percent of the viewport or larger than 32px type.
4. CHECK: contrast is the budget. Pick at most three emphasis tiers (primary ink, secondary ink, tertiary ink) and assign every text element to one. Secondary ink at roughly 65 to 75 percent of primary contrast, tertiary at 45 to 55 percent while staying at 4.5:1 or above for any text a user must read.
5. CHECK: deemphasize before emphasizing. To make a thing stand out, first lower its neighbors (lighter weight, softer ink, smaller size) before making it bigger.
6. BAN: using size alone. Pair each size jump with a weight or ink change so a heading reads as a heading even in grayscale.
7. CHECK: proximity test. Cover all borders and backgrounds with a mental blur. If groups still read from spacing alone, the borders are optional and probably should go.
8. CHECK: label and value pairs. The label is smaller or lighter than the value, never both equal. When a label is the key info (a form field), invert it.
9. CHECK: one primary action per viewport. A second action uses an outline or text style. Three filled buttons in one view is a failure.
10. CHECK: real content test. Replace placeholders with the longest and shortest real strings and one real photo. A single vivid image can override the intended order, so recheck hierarchy after real imagery lands.
11. CHECK: the eye path. List the order you intend (1 headline, 2 image or proof, 3 action). The squint review in section 9 must reproduce that order.
12. CHECK: do not rely on a colored background alone to rank a block. A strongly saturated block outweighs a larger neutral one, so check that the loudest color is the thing that matters.

## 3. Color systems that look good

### Palette construction method

1. Choose the base hue from the subject, then build a ramp of 9 steps (50, 100, 200 ... 900) for the brand color and 10 for neutrals. Do not generate shades on the fly with lighten and darken functions; define them once as tokens.
2. Build in OKLCH. Lightness targets for a 9 step ramp: 97, 93, 86, 77, 67, 57, 47, 37, 27 percent (50 to 900). Recheck by eye, since hues differ in perceived weight.
3. Chroma curve: lowest at the ends, highest at 400 to 600. Roughly 0.02 to 0.04 at step 50, peak 0.15 to 0.22 at 500 (for vivid brands, 0.08 to 0.12 for restrained), and 0.04 to 0.07 at step 900. Do not hold chroma constant down the ramp, because tints turn neon and shades turn muddy.
4. Hue drift: shift hue 5 to 10 degrees toward warm (toward yellow or orange) in lighter steps and toward cool (toward blue or purple) in darker steps. Shades with a fixed hue look flat.
5. The action color is the step that passes 4.5:1 with white text (usually 600 or 700), not the prettiest mid step. Hover goes one step darker, active two steps darker.
6. Define three pale surfaces from the same ramp (step 50, 100 and 200) for tints, selected rows and callouts. Text on them uses step 800 or 900 of the same hue, never neutral grey.
7. Semantic colors (danger, warning, success, info) each get a 3 step ramp: surface (step 50), border (200 to 300), text (700 to 800). Keep their chroma 10 to 20 percent below the brand accent so they do not shout over it.

### Tinted neutrals

8. Neutral ramp: 10 steps from near white to near black. Add chroma of 0.005 to 0.015 in the brand hue (or its complement for a warmer or cooler contrast). More than 0.02 reads as a colored wash.
9. Light ground lightness 96 to 99 percent, never pure white for large fields. Cards can sit one step lighter than the ground (or pure white on an off-white ground) to lift without a shadow.
10. Primary ink at lightness 15 to 22 percent, not black. Borders at 88 to 92 percent on light, 22 to 28 percent on dark.
11. BAN: more than one neutral family. If the page uses a warm grey in the header and a blue grey in the footer, pick one.

### Accent ratio

12. CHECK: the 60 / 30 / 10 split by area. About 60 percent ground (neutral or committed color), about 30 percent secondary surface or ink, and no more than 10 percent accent. An accent above 15 percent of the screen stops working as an accent unless the drenched strategy was chosen on purpose.
13. CHECK: the accent appears at most 3 times per viewport (for example the primary button, one link set, one highlight). Count them.
14. CHECK: keep working surfaces solid when they carry text or data. Use a tonal gradient for subtle light or depth. A multi-hue gradient can work as authored art or a brand field when it preserves contrast, supports the subject, and leaves labels and data on stable surfaces.

### Dark grounds

15. Dark ground lightness 12 to 20 percent with 0.01 to 0.03 chroma in the brand hue. Surfaces step up in lightness by 3 to 5 points per elevation level instead of using shadows alone.
16. Body text on dark: 88 to 92 percent lightness, not pure white. Pure white on near black glares and causes halation for many readers.
17. Reduce accent chroma by about 10 to 15 percent and raise its lightness by 5 to 10 points on dark so it does not vibrate against the ground.
18. Borders on dark use a lighter step of the ground (add 6 to 10 lightness points), not white at low opacity over images.
19. CHECK: dark mode shadows are nearly invisible, so separate layers with lightness and 1px borders instead.

### A bold flat color ground, done well

20. Choose one saturated ground (chroma 0.12 to 0.2). Text on it is either near white (96 percent or more) or a very dark shade of the same hue (under 20 percent lightness), whichever clears 4.5:1. Never neutral grey.
21. Build the supporting set from the same hue: one step lighter and one step darker for panels (6 to 10 lightness points apart), and one complementary or analogous accent used at most twice per screen.
22. Keep the flat ground flat. No shadows on cards over it, no gradient. Separate regions with a lightness step, a 1px border at 15 to 20 percent of the ink color, or generous space.
23. Break up long stretches. Alternate the flat ground with one neutral section every 2 to 3 screens so the color keeps its force. Photos on a flat color ground get a matching duotone or a clean cut-out with a consistent edge treatment.
24. Pair a flat saturated ground with one restrained typographic voice. If the type is also loud, the page tips from bold to shouting.
25. CHECK: print the page in grayscale. A good flat ground still shows clear steps between ground, panel and ink.

## 4. Depth and surface

1. Choose how a surface separates from its ground, then use only that method on the page: tone shift, 1px border, or shadow. Combining all three is the amateur look (see field rules on cards).
2. Borders: 1px at 8 to 14 percent ink opacity on light, 8 to 12 percent white on dark. A border darker than that fights the content. Use a slightly stronger border (18 to 24 percent) only on form controls so they read as interactive.
3. Radius hierarchy: control radius R, card radius about R plus 4 to 8, container or modal radius about R plus 8 to 16. An inner element inside a padded container uses outer radius minus padding (concentric). Pills (full radius) are reserved for tags, toggles and at most one primary button style.
4. Image radius equals its card radius minus the card padding if inset, or equals the card radius if flush to the edge.
5. Shadows: one light source for the page. Offset ratio fixed (vertical about 2x horizontal, or horizontal 0). Raising elevation increases offset and blur together.
6. Natural shadows layer 2 to 4 soft layers whose offsets and blurs roughly double per layer, with low opacity per layer (3 to 10 percent). A single shadow with 25 percent opacity looks pasted on.
7. Tint every shadow with the ground hue at higher saturation and lower lightness. Black at low opacity over a colored ground looks grey and dirty.
8. Elevation tokens: 3 levels only. Rest (cards, 1 to 2px offset), raised (menus, hovered cards, 6 to 12px), overlay (dialogs, 20 to 40px). Do not invent a fourth.
9. BAN: shadow blur smaller than the offset on a soft design (reads as a hard edge), and shadows that bleed onto neighbors at 24px or more of spread on dense layouts.
10. Inset highlights: a 1px top inner highlight (white at 40 to 60 percent over a filled button) gives a tactile edge. Use on buttons only, one style per page.
11. CHECK: shadows survive the grayscale and squint reviews as soft gradients, not as outlines. If you can see the shadow edge in a squint, lower its opacity.
12. Overlap with purpose. A card that overlaps an image by 24 to 48px, or a badge that crosses an edge, is a deliberate break. Random overlap is a bug.

## 5. Component finish

### Buttons

1. Height 40 to 48px for standard, 32 to 36 compact, 52 to 56 for a hero action. Horizontal padding 1.5x to 2x the vertical padding (for example 12px by 24px).
2. Label weight 500 or 600, size 15 to 17px, no all caps unless the whole system is. Sentence case, 1 to 3 words.
3. Fill contrast: label to fill 4.5:1 minimum, fill to ground 3:1 for a filled button.
4. Pressed state moves 1px or darkens two ramp steps. Hover changes tone only (one step), not size.
5. Icon plus label: icon at 1.1x the cap height of the label, gap 8px, optically centered.
6. BAN: two primary buttons side by side. The secondary is a tinted, outlined or text style.
7. Loading state keeps the button width fixed and replaces the label, so layout does not jump.

### Inputs

8. Height 44 to 48px, text 16px, padding 12 to 16px horizontal. Border at 18 to 24 percent ink, focus border or ring in the accent at 2px plus a 3 to 4px outer glow at 20 percent opacity.
9. Label 14px weight 500 above the field with 6 to 8px gap. Helper and error text 13 to 14px, 6px below.
10. Error text and border use the danger tokens and an icon, not color alone.
11. Placeholder at 4.5:1 or darker than a mid grey, clearly lighter than entered text.
12. Group related inputs (first and last name) on one row only at 600px or wider.

### Tables

13. Row height 48 to 56px on comfortable, 36 to 40 on compact. Cell padding 12 to 16px horizontal.
14. Header row: 13 to 14px, weight 600, same ink as body or one step lighter, a 1px bottom border. No heavy fill.
15. Use row dividers or zebra, never both. Hover tint at 4 to 6 percent ink.
16. Numbers right-aligned with tabular figures and a fixed decimal count. Text left-aligned. Header alignment matches its column.
17. A table on mobile either scrolls horizontally with a visible edge fade, or collapses to stacked label and value pairs. Never shrink the text under 14px.

### Charts and data graphics

18. Maximum 5 colors per chart. Beyond that, group the tail into "Other" or use small multiples. Direct label lines and bars instead of a distant legend where space allows.
19. Chart text is 12px minimum on desktop and 11px absolute floor on mobile, at 4.5:1 against its ground. Axis lines and gridlines at 8 to 12 percent ink, thinner than data marks.
20. Data marks are the highest-contrast element in the chart. Line weight 2 to 3px, dot radius 3 to 4px, bar corner radius at most 4px at the top only.
21. Bars start at zero. Truncated axes on bars are banned. Lines may truncate if the axis is labeled.
22. Series colors differ in lightness by at least 15 points as well as hue, so they survive grayscale and color-blindness. Highlight one series in the accent and render the rest in neutrals when the story is one series.
23. Show the one number that matters as text beside the chart (latest value, change, period). Do not make the reader read it off an axis.
24. Sort bars by value unless there is a natural order. Limit to 7 to 10 bars before switching to a table.
25. BAN: 3D charts, pie charts with more than 5 slices, dual-axis charts without clear labeling, and gradients in data fills.

## 6. Details that signal craft

1. Baseline alignment: items in a row that contain text align on the first baseline, not the box top. An icon next to a label centers on the cap height or x-height of the label, whichever reads centered, and is nudged 1 to 2px when optics disagree.
2. Align the left edge of every text block in a section to a single vertical line. Check with a ruler overlay at three widths.
3. Icon weight: one stroke weight (1.5px or 2px on a 24px grid), one corner style, one size set (16, 20, 24). Stroke matches the nearby text weight, so a 16px icon in 400 weight text uses 1.5px stroke.
4. Favicon: a real mark, at least 32x32 and 180x180 for touch, in the page's own palette. A letter on a color tile is acceptable for a small business if drawn at the right weight. BAN: framework default or blank favicon.
5. Selection color: set ::selection to a tint of the accent (20 to 30 percent opacity) with text that stays readable. Set the caret color and accent-color on form controls to the brand.
6. Focus states: 2px ring in a color with 3:1 against both the control and the ground, offset 2px, visible on every interactive element. Use focus-visible so mouse users do not see rings on click.
7. Empty states: an illustration or icon at no more than 96px, one sentence on what belongs here, and one button that does the next step. Never show "No results" while still loading.
8. Link style: underline offset 2 to 4px, thickness 1px, color distinct from body text by hue and lightness. Visited links need no change on a marketing page.
9. Scrollbar and overscroll: set a color-scheme and theme the scrollbar on scroll-heavy surfaces. Set background on html so overscroll shows the ground color, not white.
10. Loading: skeletons use the exact radius and size of the final content and a slow shimmer (1.5 to 2s). Fonts load with a metric-matched fallback so layout does not move.
11. Smoothing and rendering: set text-rendering and antialiased smoothing consistently, and use text-wrap balance on headings and pretty on paragraphs.
12. Image edges: photos get one treatment (same radius, same grade, no border on some and shadow on others). Screenshots in a browser frame use the same frame everywhere.
13. Dividers: 1px, at 8 to 12 percent ink, full width only if sections are unrelated. Inside a section, inset dividers to align with text.
14. Currency, phone and date formatting is locale correct and identical in every place it appears (one phone format throughout).
15. A 404 page, a print stylesheet for pages people print (menus, forms, directions) and a branded email template for form replies each count as craft. Ship at least the 404.
16. CHECK: the footer year is current, copyright matches the business name, and all footer links go somewhere.

## 7. Local and small business sites

1. CHECK: the first screen answers four things without scrolling: what the business is, where it is (city or neighborhood), when it is open or how to book, and how to act (call, book, directions). If any is missing, add it before decoration.
2. Phone number: a real tel link, 18px or larger, visible in the header on mobile as a tap target at least 44px. Show it as text too, not only as a button.
3. Hours: a table or list with the days, using the same format as the business listing, and an open-now state computed from the real timezone. List holiday exceptions in one line. Never show hours as an image.
4. Address with a map link: street address as text, a directions link that opens the user's maps app, and parking or entrance notes if non-obvious. An embedded map is optional and goes below the text, never replacing it.
5. Contact: a short form (name, contact method, one message, at most 4 fields) next to an alternative (phone or email). Promise a reply window only if the owner confirms it.
6. Proof must be real. Use real reviews with first name, last initial and date, a link to the review listing, real project photos with a caption of what was done, license and insurance numbers when they apply, years in business from the real founding date, and real memberships or certifications. BAN: invented testimonials, invented counts, fake awards, fake "as seen in" strips, stock photos presented as the team or shop.
7. Ways to look established without fake claims: show the real storefront, vehicle, workshop or kitchen in daylight photos; the owner's name and face with a two-sentence story; the service area as a named list of towns; the actual price or a price range; a clear policy (cancellation, warranty, returns); a dated recent update (current season menu, this month's special); and consistent business name, address and phone across site, listings and footer.
8. Process photos beat finished-product photos. Show the work in progress and the people doing it, plus one finished shot per service.
9. Pricing: show the starting price or range for the main services. If it cannot be public, state what affects the price and how fast a quote arrives.
10. Service pages: one page per main service with a H1 naming the service and city, a short description, 3 to 6 real photos, price or range, and one action. A single "Services" page with icon cards is the weak version.
11. Limit navigation to 5 to 7 labels in plain words (Menu, Services, About, Contact), with the primary action as a distinct button. No clever category names.
12. CHECK: a stranger can find the phone number, hours and address in under 5 seconds on a phone. Test with a timer.
13. Sticky mobile action bar: a bottom bar with call and directions, 56px high, hidden on scroll down only if the header action stays reachable.
14. BAN: countdown timers, fake scarcity, rotating "someone just booked" pop-ups, and chat widgets that open on load.
15. Link out to the real review profiles and social pages the business owns, and make sure they are current. Third-party proof carries more weight than quotes on the site itself, so treat on-site quotes as supporting material.
16. Typos and broken links are trust failures. Run a link check and read every line aloud before delivery.
17. Photography: one consistent grade across all photos, shot at the same time of day when possible, hero image at least 1600px wide and compressed under 250KB.
18. Look established with restraint: a calm palette, real photography, generous spacing and a clean contact block read as older and steadier than animation and effects.

## 8. Mobile finish

1. CHECK: tap targets 48px with at least 8px between adjacent targets. A 24px icon gets padding to reach 48px.
2. CHECK: base text 16px, line height 1.5 for body, input text 16px to prevent zoom. No horizontal scroll at 360, 390 and 430px wide.
3. Side padding 16 to 20px. Section vertical padding 48 to 72px, which is roughly 60 to 70 percent of desktop.
4. Headlines scale by clamp to 32 to 44px on a 390px screen, with a line count of 3 or fewer. Tighten line height to 1.1 to 1.2 for display text.
5. CHECK: the primary action is reachable by thumb. Place it in the lower half of the viewport or in a sticky bar, and keep a persistent call or book action on service sites.
6. Images crop deliberately. Set object-position for each hero crop so the subject stays in frame at 390 by 700, not only at desktop.
7. Collapse multi-column to one column with the most important item first. Avoid horizontal carousels for essential content, and show a peek of the next card (about 15 percent) if a carousel remains.
8. Navigation: a full-screen or full-height menu with 56px rows, a close target at 48px and the primary action pinned at the bottom.
9. Forms: correct input types (tel, email, numeric), autocomplete attributes, one column, a sticky submit button when the form is longer than one screen.
10. Avoid fixed elements that cover more than 20 percent of the viewport (sticky header plus banner plus bottom bar together).
11. Test on a real narrow device or emulator with the on-screen keyboard open. Fields stay visible and are not hidden under the keyboard or a sticky bar.
12. Respect safe areas and dynamic viewport units for full-height sections.
13. Performance floor: hero image under 200KB on mobile, no layout shift, and text visible before fonts finish loading.

## 9. Review method

How to critique a screenshot, in this order.

1. Squint test: blur the screenshot (or step back to arm's length, eyes half closed). Name the three most prominent things in order. They must match the intended order. If a decorative element is in the top three, shrink or soften it.
2. 3-second test: show the page for 3 seconds, then ask what it is, who it is for, and what to do next. If any answer is wrong or missing, the headline, image or primary action needs rework. For local sites also ask where and when.
3. Grayscale test: remove saturation. Hierarchy, grouping and the primary action must still read. Any button, link or state that disappears relied on color alone.
4. Edge test: draw a vertical line at each major left edge. More than 3 distinct left edges in one section means misalignment.
5. Spacing audit: measure the gaps between sections, groups and items. They should form 3 or 4 repeated values. Outliers get snapped.
6. Squint again after fixes. Hierarchy should have improved, not shifted to something new.
7. Priority order for fixes:
   1. Broken things: overflow, clipping, overlap, unreadable text, broken images, dead links.
   2. Hierarchy: one headline, one image, one action in clear order.
   3. Spacing and alignment to the chosen scale and edges.
   4. Type: size ratio, weight steps, measure, line height.
   5. Color: contrast first, then ratio of accent, then neutral tint.
   6. Imagery: replace weak or mismatched photos, unify the grade, fix crops.
   7. Depth: borders, radius tiers, shadows.
   8. Details: favicon, selection, focus, empty states, 404.
8. CHECK: change only what the review found. After the fixes, run the three tests once more and stop. A finished page is one that survives the tests, not one with nothing left to tweak.
9. CHECK: test on a phone-sized capture and a wide capture, not only the desktop width, since many defects appear only at one end.
10. Write the review as a list of defects with measured values (for example "section gap 41px, expected 64 or 96") rather than adjectives, so each fix is concrete.

## Provenance

Distilled from public design guidance on spacing, hierarchy, color, depth and trust signals, read in 2026-12 and paraphrased into thresholds and tests.

---
Receipt code: willow-8130
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
