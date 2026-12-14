# Ambition rules

These rules add visual ambition on top of the anti-generic rules. A page can pass every polish, layout, type and imagery check and still look plain. Plain is the failure this file fixes. Apply each BAN within its stated scope and follow the precedence in SKILL.md §0.3. CHECK means run it and record the result. Numbers are starting points; adjust by eye, then re-run the tests.

Choose the layout scope in SKILL.md §0.5. The scale ratios, full-bleed treatments,
color bands, overlaps, and signature effects below are editorial options. Apply their
corresponding checks when that treatment serves the brief. For task-focused work, use
the same quality rubric and judge hierarchy, impact, and memorability by how clearly
the interface makes the important information and action recognizable. A precise
comparison table can supply the signature detail in a dashboard.

## 1. Why restraint turns into boring

Removing flaws gets a page to neutral. Neutral is not beautiful. Pages built only from "do not" rules converge on the same look: pale ground, one grey sans, one accent button, three icon cards, a stock-looking photo. Visitors cannot tell one from another.

1. Failure mode: everything is medium. Type sizes sit within 2x of each other, sections are the same height, images are the same size. CHECK: if a dramatic type contrast serves an editorial opener, verify it still fits and reads at narrow widths (section 2).
2. Failure mode: one idea per page is missing. If you cannot say in one sentence what the page looks like ("a cream page with a huge red serif and tilted photos"), it looks like nothing. CHECK: write that sentence before building and again after. If the second one is generic, rework.
3. Failure mode: all sections share one rhythm. Same padding, same grid, same background, same centered heading. CHECK: no more than 2 adjacent sections share a background, height band or layout skeleton (section 8).
4. Failure mode: safe color. White, grey, one blue. CHECK: at least one place on the page where color covers 40 percent or more of a full viewport (section 3).
5. Failure mode: imagery is a fill. Photos are placed in boxes at the same size with the same radius. CHECK: if an editorial image is full-bleed or tightly cropped, verify the focal point and any text stay legible (section 4).
6. Failure mode: no commitment. Hedged choices (a slightly bigger heading, a slightly warmer grey) are invisible. BAN: any deliberate contrast step smaller than 1.5x in size or 20 lightness points in tone when the goal is emphasis. Make it obvious or leave it equal.
7. Failure mode: no tension. All elements are aligned, centered and evenly spaced, so nothing pulls the eye. Add one controlled asymmetry per section (offset, overlap, crop, size jump).
8. Failure mode: no surprise. Every section is what the visitor expected. CHECK: identify a distinctive detail relevant to the task or subject (section 9).
9. Failure mode: stripped content. Thin copy and removed proof make pages feel hollow and also hurt search and conversion. Reducing clutter is not reducing context. BAN: removing real details (prices, hours, process, reviews) to look cleaner. Make them beautiful instead.
10. Failure mode: warmth removed with ornament. Texture, material, regional reference and human detail are what make a space feel lived in. Add them back in controlled doses (sections 6 and 9).
11. Ambition is not noise. Bold choices still need hierarchy, contrast and one clear action. Big and loud everywhere is as flat as small everywhere. Pair every loud element with a quiet neighbor.
12. Match ambition to the client. A funeral home and a skate shop do not get the same dial. Pick a level and write it down: calm (A), confident (B) or loud (C). The levels change the numbers in this file as marked, never the principles.

## 2. Beauty is not the absence of flaws

Delight comes from five things: scale contrast, tension, rhythm, surprise and craft details. A page needs at least four.

### Scale contrast (numbers)

1. Display to body ratio. Level A: 6x. Level B: 8x to 10x. Level C: 12x to 20x. On a 17px body that means a 100px to 170px headline at level B. CHECK: measure the biggest and smallest text on the first screen; compute the ratio.
2. Use clamp so the ratio survives. Desktop display: clamp(3.5rem, 11vw, 11rem). Mobile floor 44px, and the word must still fit the width without hyphenation.
3. Big next to tiny. Place one very small element (11 to 13px uppercase label, a caption, a number) within 24 to 48px of the biggest text. The distance between sizes is what makes both read as intentional.
4. Image scale contrast. Pair one large image (60 to 100 percent of container width) with one small one (15 to 25 percent). BAN: three or more images of equal size in a row as the main visual moment.
5. Space contrast. Alternate a dense block (24px gaps) with an empty field (160 to 240px of padding) holding a single statement. The emptiness only reads as luxury beside density.
6. Weight contrast. Mix an ultra light or regular weight with a heavy one only if the gap is at least 300 weight units (300 and 700, not 400 and 500).
7. Tone contrast. Put the lightest and darkest value of the page within the same viewport at least once. CHECK: grayscale screenshot shows a true black-to-white range in one screen.
8. BAN: scale contrast that applies to only one property. A huge heading with tiny but equal-weight, equal-color supporting text is half done; also lower its ink and tighten its measure.

### Tension, rhythm, surprise

9. Tension: break one alignment on purpose per page. An image that bleeds off the right edge by 5 to 10 percent, a heading that starts 1 column left of the text, a number that hangs outside the container. Do it once per section at most, and keep everything else on the grid.
10. Rhythm: repeat a motif 3 times with a variation on the 4th (three left-aligned blocks, the fourth centered; three square images, the fourth tall). Repetition builds a beat; one variation gives it a hook.
11. Surprise: a visitor should meet one unexpected thing per two screens. Examples: a full-viewport color flip, an image that overlaps two sections, a giant number, a line of text set at 4x size mid-paragraph, a section that scrolls sideways on desktop only.
12. Craft details: see section 10 for a list by business type. A page with none of these reads as a template.
13. Real-world material. Reference something physical from the business (paper stock, tile, wood grain, thread, steel). Pull one color and one texture from it.
14. Point of view. Choose a stance in the copy and the visual (precise, cozy, rowdy, calm, old-world) and apply it to type, color, photo grade and motion together. A mixed stance reads as generic.
15. CHECK: remove the logo and the name from a screenshot. Could this be any business in the category? If yes, add one signature detail (section 10).

## 3. Color boldness done well

Rules first, then 12 full palettes.

1. Commit to one of three modes and write it down: Field (a saturated color covers 40 to 100 percent of the main surfaces), Contrast (neutral ground, one hot accent used big), or Dark (deep ground, one glowing accent).
2. 60 / 30 / 10 is the default: 60 ground, 30 secondary surface or ink, 10 accent. Alternatives:
   - 70 / 20 / 10 for calm pages (more neutral).
   - 50 / 40 / 10 for two-color brands where both colors are structural.
   - 80 / 15 / 5 for editorial pages with a rare, sharp accent.
   - 90 / 10 for one-color field pages: one saturated color plus near-black ink and one off-white.
3. Saturated field: set an entire section background to chroma 0.14 to 0.22. Use 1 field section per 3 screens at level B, every other screen at level C. Text is off-white (96 percent L) or deep ink (under 20 percent L), whichever passes 4.5:1. BAN: pure black text on a saturated field with no tint; use the darkest shade of the same hue.
4. Field with photography: crop the photo into a shape with a 24 to 80px color margin, or run it as a duotone of the field color and the ink color. Never drop a full-color photo on a field of a competing hue.
5. Dark sections: use a deep tinted ground (L 10 to 16, chroma 0.02 to 0.05), not #000. Put one dark section inside a light page as a "moment" (testimonial, pricing, closing call), 80 to 100 percent of the viewport tall, then return to light. An all-dark page needs a light card or image strip to rest the eye.
6. Hot accent: used big and rarely. One accent object at 120 to 300px (a circle, a sticker, a number, a button) beats ten small accent touches.
7. Tinted photos: apply a multiply layer of the ground color at 8 to 18 percent, plus a matching shadow tint, so photos look like part of the palette. Same grade on every photo.
8. Duotone: map shadows to the deep ink and highlights to the bright color of the palette. Pick a photo with one clear subject and large flat areas; busy photos turn to mud in two colors. Keep contrast high (levels pushed, not flattened) so text stays legible on top.
9. Gradients: two stops within 30 degrees of hue; a glow is a blurred shape (200 to 500px) at 20 to 40 percent opacity behind content, not a rainbow wash.
10. Color contrast beats color count. Two colors with a 50-point lightness gap look bolder than five similar mid-tones.
11. CHECK: grayscale test. Field, panel and ink must separate. CHECK: the loudest color on the page is on the thing that matters (primary action or headline).
12. BAN: three or more saturated hues on one screen without a neutral buffer. BAN: bright text on a saturated field of an adjacent hue (orange on red, blue on purple).

### 12 palettes by mood

Each: ground / panel / ink / accent / spare. Contrast checked as ink on ground at 4.5:1 or better.

1. Warm bakery (cozy, edible): #FFF1DC / #F6D7A7 / #3A1E12 / #D9381E / #7A9A3B
2. Surf and sea (fresh, outdoor): #F4EFE6 / #BFE3E0 / #0B2B3D / #FF6B3D / #1B8A8F
3. Electric studio (creative, loud): #2B2BFF / #1A1AC9 / #F5F1E8 / #FFE14D / #FF7AB8
4. Moss and clay (craft, trades): #EDE8DA / #C9B79A / #20301F / #B4532A / #5B7A4A
5. Midnight gallery (premium, dark): #0E1018 / #1A1D2B / #ECE7DC / #D9B45B / #5E6AD2
6. Citrus clinic (clean, friendly health): #FBFBF6 / #FFE9A8 / #14302B / #00A67E / #FF9A1F
7. Blood orange field (bold salon, bar): #E8441C / #C23610 / #FFF3E6 / #1A0F0A / #FFD6B8
8. Dusty rose atelier (soft luxury): #F3E3DC / #E2BFB3 / #3B1F26 / #A63D5B / #7B8F7A
9. Forest and brass (heritage, legal, restaurant): #14382B / #0D281F / #F1E9D6 / #C9A24B / #8FB59B
10. Ink and signal (tech, repair, fitness): #F2F2EC / #D9DCD2 / #101312 / #D7FF3F / #3B4AFF
11. Lavender dusk (wellness, studio, calm bold): #E6DDF5 / #C7B6EA / #231A3D / #6A3DE8 / #F2A65A
12. Terracotta noon (southwestern, ceramics, hospitality): #F5E6D3 / #E3B58E / #3D2116 / #C4512B / #2F6F6B

How to use any palette: ground 60 percent, panel 20 to 30 percent (cards, bands), ink for all text, accent 5 to 10 percent, spare once or twice. For field mode, swap ground and accent, then check contrast. For dark mode, take the ink as ground at 12 percent lightness and raise the accent lightness 5 to 10 points.

## 4. Photography and image treatment

Photos carry most of the beauty on small-business sites. A cohesive set of 5 to 8 treated photos beats 20 unrelated ones.

1. One art direction sentence per site (light, distance, color, mood), for example "low morning sun, close, warm, hands in frame." Every photo must match it. CHECK: lay all photos in a grid; they should look shot on one day.
2. Crop tighter than feels safe. For hero and feature images, the subject fills 60 to 80 percent of the frame and an edge cuts something (hand, rim of a bowl, shoulder). Wide scene shots go small; detail shots go big.
3. Scale jump. Pair one macro or detail image (texture, tool, steam) at large scale with one wide context image at small scale. Do this in every 3 to 4 sections.
4. Full-bleed: if an editorial photo carries important context and has a safe crop, let it run edge to edge, with text placed on a quiet zone of the photo (sky, wall, blur) and a 20 to 40 percent tinted gradient behind it for contrast. BAN: text over a busy part of a photo with no scrim.
5. Overlap: let an image cross a section boundary by 48 to 120px, or tuck a card over an image by 24 to 48px. Add one offset secondary image behind at 4 to 8 percent rotation or 24px shift only if the style supports it.
6. Masks that are not fake: use shapes that belong to the subject (an arch for a doorway or a bakery, a circle for a dish or a coin, a tall pill for a bottle, a notch for a ticket). BAN: random blobs, wavy dividers and organic shapes with no link to the business.
7. Aspect variety: use 3 ratios at most (for example 4:5, 3:2, 1:1). Tall crops (4:5, 2:3) feel editorial and are the best use of phone width. BAN: all images at 16:9.
8. Grain: a light noise overlay (2 to 6 percent opacity, static image, mix-blend multiply or soft-light) unifies photos and removes the plastic look. Apply to photos, not to text. Do not animate grain on mobile.
9. Grade: pick one: warm film (lift blacks to #1A1410, warm highlights), clean daylight, or moody (crushed blacks, desaturated greens). Apply identically via CSS filter or baked in. BAN: mixed grades.
10. Photos with people: faces at 30 to 50 percent of frame, looking at the work or just off camera, not at the lens with a smile, unless it is the owner portrait.
11. Backdrop and shadow: cut-out products sit on a color field with a tinted shadow beneath (ellipse, 12 to 20px blur, 25 percent of ground hue darkened). Consistent angle and shadow on every cut-out.
12. Sequence: a row or strip of 3 to 5 images with varied crops and a shared baseline (or a filmstrip with a slight stagger of 16 to 40px) reads as designed. Equal tiles read as a template.
13. Space for copy: when shooting or generating, leave one third of the frame calm for text in both landscape and portrait crops. Set object-position per breakpoint.
14. CHECK: cover the text; the images alone should still tell you what business this is and what it feels like.

## 5. Typography as image

1. Treat one word per page as an image. Give it 40 to 100 percent of container width. It can be the business name, the city, a number or one verb.
2. Crop it: let type run off the edge by 4 to 12 percent of its height, or tuck the bottom of the letters behind the next section (clip with overflow hidden). Keep enough visible that the word reads.
3. Outline vs fill: pair a filled word with an outlined word in the same line (stroke 1.5 to 3px, same color as the fill). Use outline only at 80px or larger. BAN: outline text under 48px, thin outlines on busy backgrounds.
4. Mixed weights used well: switch weight between words (light and black of one family, or serif roman and serif italic) with a consistent rule, such as "verbs heavy, nouns light" or "emotive word in italic." Maximum 2 switches per headline. BAN: random weight changes.
5. Tight leading on display: 0.85 to 0.95 line height for 3 or fewer lines at 100px or larger; tracking minus 2 to minus 4 percent. Check descenders and ascenders do not collide; nudge by 2 to 4px.
6. Type over image: set the headline huge across a photo and let a key part of the subject (a head, a cup, a hand) overlap the letters using a cut-out layer. Only works with a clean cut-out; otherwise lower the letters behind the subject by 10 to 20 percent opacity.
7. Numbers as heroes: an 8rem to 16rem figure (years, rating, price, count) with a 12px label beside it. Use tabular or display figures that match the face.
8. Stacked and staggered lines: break a headline into 2 to 4 lines with indents of 0, 1 to 2 em, 0 to make a shape. Keep reading order obvious.
9. Marquee or ticker strip: one band of large repeating type (60 to 90px) between sections is a good rhythm break. Speed 20 to 40 seconds per loop, pause on hover, off for reduced motion.
10. Variable and optical sizes: use width and weight axes to make a headline fit its box exactly (condensed for tall, extended for wide) rather than shrinking the size.
11. Color: a headline in the accent at huge scale works; the same accent on body text does not. Limit accent type to 1 element per screen.
12. Pair display with a quiet text face. The display face has a personality; the text face has none. BAN: two display faces on one page.
13. CHECK: the type-as-image moment survives a 390px screen. If it does not, set a different treatment for mobile (stack the lines, reduce to 3.5rem, keep the crop).

## 6. Depth and layering

1. Build 3 depth planes: background (color, texture, or large faint shape), midground (content and cards), foreground (one overlapping element: badge, image corner, sticker). A page with one plane looks flat.
2. Overlap budget: 3 to 5 deliberate overlaps per page, each 24 to 120px. Overlaps must cross a boundary (section edge, card edge, image edge). Add z-index tokens (0, 10, 20) and keep them.
3. Shadow system (one light, top-left or top): three tokens only.
   - Rest: 0 1px 2px rgba(ink,0.06), 0 2px 6px rgba(ink,0.06)
   - Raised: 0 2px 4px rgba(ink,0.05), 0 8px 16px rgba(ink,0.08), 0 16px 32px rgba(ink,0.06)
   - Overlay: 0 4px 8px rgba(ink,0.05), 0 16px 32px rgba(ink,0.10), 0 32px 64px rgba(ink,0.12)
   Use the darkest ink-tinted color of the palette for "ink", not black. Layers double offset and blur each step.
4. Contact shadows: a tight 4 to 8px shadow directly under an object plus a wide soft 40 to 80px one reads as real weight. Use on cutout photos and floating cards.
5. Colored light: a blurred accent shape at 30 percent opacity behind a card or image makes it glow. One per section at most.
6. Hard offset shadow (a solid block 6 to 12px right and down) is a legitimate bold style for playful brands. Use one color, no blur, on 1 to 2 element types only (buttons, cards). BAN: mixing soft and hard shadows.
7. Glass only when earned: frosted panels (backdrop blur 16 to 24px, white 10 to 20 percent over a colorful or photographic ground) need something interesting behind them. BAN: glass over a flat color, glass on every card, glass behind body text under 4.5:1.
8. Texture: pick one of paper grain, fine noise, halftone dots, linen, or subtle line pattern. Opacity 3 to 8 percent, tile size 128 to 256px, applied to 1 to 2 surfaces (hero ground, one field section, footer). Do not combine two textures.
9. Borders as layers: a 1px inset line 12 to 16px inside a card or image (a frame inside a frame) adds a printed feel at no cost.
10. Parallax and offset: move background layers at 0.9x and foreground at 1.1x of scroll, max 40px of travel. Disable for reduced motion.
11. Scale as depth: a very large faint shape (letter, circle, logo mark) at 5 to 10 percent opacity cropped at a corner sets a background plane.
12. CHECK: squint test shows at least two clear planes. CHECK: shadows are felt, not seen.

## 7. Motion that makes it feel alive

Use only effects that improve comprehension or provide feedback. Prefer transform and opacity for animated transitions. For reduced motion, make the final state available immediately. A brief opacity fade is optional if it does not delay the task.

1. Hero entrance (500 to 800ms): headline lines slide up 24 to 40px from a clipped mask with a 60 to 90ms stagger per line, ease-out expo. Image fades and scales from 1.04 to 1 over 900ms. Total under 1.2s. Play once.
2. Scroll reveal for sections: elements rise 16 to 24px and fade over 500 to 600ms, 50ms stagger, cap total stagger at 400ms, trigger at 15 percent visible, fire once. BAN: reveal on every element, reveal that hides content for more than 800ms.
3. Hover that responds: images zoom to 1.04 to 1.06 over 600ms inside an overflow-hidden frame; buttons shift color and lift 2 to 3px over 150 to 200ms; links get an underline that grows from the left over 250ms. BAN: scale on buttons above 1.03, bounce or elastic easing.
4. Signature scroll moment: one pinned or sticky sequence of 100 to 200vh where something changes (image swaps, a number counts up, a word is revealed, a dark section wipes in). One per page.
5. Cursor or touch response: a custom cursor only on desktop and only when it carries meaning (a "View" label on images, a size swell on links). Off for touch.
6. Number count up: 1 to 1.5s ease-out when visible, once, for real stats only.
7. Marquee strip: slow, 20 to 40s per loop.
8. Timing table: instant feedback 100 to 150ms; hover and state 200 to 300ms; layout 300 to 500ms; entrances 500 to 800ms; exits 75 percent of entrance. Easing: ease-out quart or expo for entering, ease-in for leaving. BAN: the default ease curve on hero motion.
9. Budget: no more than 2 things animating at once in any viewport; no autoplay video with sound; first paint never waits on an animation.
10. CHECK: turn motion off. The page must still look finished. CHECK: motion has a job (guides the eye, confirms an action, adds depth). If it only decorates, cut it.

## 8. Section rhythm

1. Build a page as a sequence of beats, not a stack of identical bands. Target a rhythm such as: HERO (huge, full-bleed) > QUIET (short, airy statement) > DENSE (grid or list) > IMAGE (full-bleed) > DENSE > FIELD (color flip) > QUIET (proof) > CLOSE (dark or color, big action).
2. Alternate density: after a dense section (6 or more items or 3 or more columns), place an airy one (one statement, 160 to 240px padding). Never place two dense ones in a row.
3. Alternate tone: light, light, dark or color, light. Dark or field sections appear every 2 to 3 sections and last 1 to 1.5 viewports.
4. Alternate scale: pair a section whose largest type is 8rem with one whose largest is 2.5rem. Never repeat the same heading size in 3 sections in a row.
5. Alternate layout skeleton: centered, split 50/50, 7/5 asymmetric, full-bleed, offset grid, list. Use at least 4 distinct skeletons on a page of 6 or more sections.
6. Alternate alignment axis: if a section is left-heavy, the next puts weight right or center.
7. Transitions: use a hard cut for energy, an overlap for flow. An angled edge or curved edge only when used 2 times or fewer and tied to the brand shape.
8. Length variety: section heights vary between 50vh and 150vh. Equal heights read as a template.
9. CHECK: zoom the page out to 25 percent. You should see a changing pattern of light, dark, big and small, not stripes of the same weight.
10. CHECK: each section has one element that is the "hero" of that section (largest or highest contrast). Name it.
11. Close strongly. The last section before the footer is the second biggest moment on the page: large type, a color field or dark ground, one action.

## 9. Signature details by business type

A signature detail is one memorable, ownable thing. Add at least one at the first screen and one lower down. All must be real to the business.

1. Restaurant: a menu where dish names are set at 6rem with a tiny price and a cut-out photo that swaps on hover.
2. Bakery or cafe: hand-drawn or stamped "baked at 5am" badge that rotates slowly, paper-grain ground, a flour-dust texture on the footer.
3. Salon or barber: a before and after slider using the actual client work, and a giant script word cropped off the screen edge.
4. Plumber or electrician: a huge phone number as the hero type (10rem), an open-now pulse dot, and a van photo with the real plate crop.
5. Landscaper: full-bleed seasonal photo strip that changes by month, plus a map of named towns served as a typographic list.
6. Dentist or clinic: a calm color field, one friendly illustration of the team, and a booking widget that slides in from the right at 2 taps.
7. Law or accountancy: editorial serif at huge scale, a pull-quote of a real result, a deep green or navy closing section with brass line details.
8. Yoga or wellness studio: a slow looping breath-sized circle (6s in, 6s out) behind the schedule; large type with wide tracking.
9. Photographer or filmmaker: full-bleed work with cursor-follow title, grid that reorders on hover, caption set in tiny mono.
10. Architect or interior studio: asymmetric grid with a 1px frame inside each image, plan drawings overlapping photos at 8 percent opacity.
11. Gym or fitness: giant outline and fill type pair, dark ground with one signal color, a counter of real member days.
12. Boutique or retail: cut-out products on color fields with contact shadows, a horizontal scroll rail on desktop for new arrivals.
13. Auto repair or detailer: macro shots of paint or engine at huge scale, a before and after wipe, a price table styled like a spec sheet.
14. Florist or events: overlapping rotated photos at 3 degrees, a color field that changes hue with the season, stems cropped by the edge.
15. Tutor, school or studio class: a big hand-drawn underline or circle on one headline word, a real schedule laid out as a timetable poster.

## 10. The "client would pay for this" test

Run it on a desktop capture, a 390px capture and a scroll of the live page. Time-box to 3 minutes: 30 seconds per category, 30 seconds to write defects. Score each category 1 to 5, using the anchors. Be strict; a 3 is average and does not ship.

### Hierarchy (what do I look at, in what order)
1. Two or more equal focal points, or the loud thing is not the important thing.
2. The order is right but weak; many things compete.
3. Order is clear in the squint test, but only by size.
4. Order is clear by size, tone and space; the action is obvious.
5. Order is clear in grayscale at 25 percent zoom, on mobile and desktop, and the eye travels in a path.

### Impact (what do I feel in 3 seconds)
1. Nothing stands out; could be any site.
2. One element is slightly bolder than the rest.
3. Clean but expected; big-to-body ratio under 6x.
4. A clear big move (ratio 8x or more, a color field, a full-bleed image).
5. Two or more big moves that work together and a first screen worth a screenshot.

### Polish (is it finished)
1. Broken spacing, alignment, contrast or images.
2. Several visible inconsistencies.
3. No errors, but details are defaults.
4. Consistent system, tuned shadows, focus states, details.
5. Nothing to fix at 200 percent zoom; hover, focus, empty and mobile states done.

### Memorability (what will I remember tomorrow)
1. Nothing.
2. A color or a photo.
3. A good headline.
4. One named signature detail (section 9).
5. A signature detail plus a distinct stance in color, type and photography.

### Appropriateness (does it fit this client and audience)
1. Wrong tone or hard to use for the customer's task.
2. Tone is off in places, or key info is buried.
3. Tone fits; task works.
4. Tone fits, task is easy, and level A, B or C matches the brand.
5. It looks like only this business could own it, and the phone, hours and action are found in 5 seconds.

### Required score before delivery
1. Every category is 4 or higher. Total at least 20 of 25.
2. Any 3 or lower: fix that category, then re-score only the changed categories and the one before it.
3. Impact and memorability both at 4 or more is the ambition gate; polish at 4 or more is the craft gate. Both must pass.
4. BAN: handing back a page with a self-scored 5 in every category and no written defects. Record at least three concrete observations. List defects where observed.
5. Run the test once more after fixes, then stop.

## 11. Ambition pre-flight checklist (15 items)

1. CHECK: the one-sentence description of the look is written and is not generic.
2. CHECK: ambition level (A, B or C) is chosen and written down.
3. CHECK: display to body size ratio meets the level (6x, 8 to 10x or 12 to 20x).
4. CHECK: one very small element sits near the biggest type.
5. CHECK: a color field or dark section covers at least 40 percent of a viewport at least once.
6. CHECK: palette is one of the 12 or an equally complete set with ground, panel, ink, accent and spare, and a stated ratio.
7. CHECK: for any full-bleed image, tight crop, or scale jump used, show how the treatment improves emphasis and verify its responsive behavior.
8. CHECK: all photos share one grade and a light grain or tint.
9. CHECK: one word or number is treated as an image (huge, cropped, outline or overlapped).
10. CHECK: 3 depth planes and 3 to 5 deliberate overlaps; shadows use the three tokens in the ink tint.
11. CHECK: 3 or 4 motion moments only, with timing in the table, and the page is complete with motion off.
12. CHECK: section rhythm alternates density, tone, scale and skeleton; the 25 percent zoom test shows a pattern.
13. CHECK: at least one signature detail on screen one and one lower down, real to the business.
14. CHECK: the content is not stripped; prices, hours, proof and process are present and styled.
15. CHECK: the five-category test is scored, every category is 4 or more, and three concrete review observations are listed.

---
Receipt code: harbor-5521
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
