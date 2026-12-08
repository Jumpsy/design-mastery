# Imagery rules

Generated sites fail most often on one thing: nothing on the page shows the subject. Text, cards and gradients stand in for evidence. This file says what imagery each business needs, how to make it, how to place it, and how to stay honest about it. BAN: lines are hard bans. CHECK: lines must be verified before delivery.

## 0. What is available here

- A free image tool with a browser behind it: still images only matter here. Ratios 16:9, 4:3, 1:1, 3:4, 9:16, 1 to 4 images per call, about 30 to 60 seconds, one job at a time. Zero cost, so make several and pick.
- A paid, credit-based image generator with more models, upscaling, background removal, outpainting and reframing. Check the cost estimate before a batch.
- A local 3D renderer for abstract hero art, podiums, orbs, icon tiles. Free, fast, but no people, no glass, no organic forms. Label it as rendered 3D art.
- SVG, CSS patterns and noise textures: always available, always free.
- The client's own photos and screenshots: always win over anything generated. Generation fills gaps only.

Rule: pick the tool by need. Photographic scene: free image tool first. Exact text, logos, vector marks: draw in SVG or HTML, never ask an image model to spell. Transparent cutout: generate on a plain ground, then remove the background.

## 1. The core principle

- Every page needs visual evidence of the subject within the first screen: the food, the van, the room, the product, the interface.
- Imagery proves; decoration does not. If removing an image changes nothing about what the visitor believes, it was decoration.
- BAN: a hero made only of a gradient, blob, orb or abstract shapes for a business that sells a physical thing or a place.
- BAN: stock-looking people shaking hands, laptops on white desks, headset smilers, pointing at screens.
- CHECK: cover the headline. Can a stranger still guess the business from the hero alone?

## 2. Decision table by business type

| Type | Must show | Hero should be | Supporting set | Do not use |
|---|---|---|---|---|
| Food (restaurant, bakery, cafe, caterer) | The actual dishes, close, with texture and steam, crumbs, sauce gloss | One dish or table scene, 45 degree or overhead, natural window light | 4 to 8 dishes, one interior, one hands-at-work shot (hands only, no faces) | Perfect symmetrical plates, glossy plastic food, a generic chef portrait |
| Trades (plumber, electrician, roofer, landscaper, cleaner) | The work and the result: before and after, tools in use, a clean finished job | A finished job in a real setting, or a van and tools at a house | 3 to 6 job shots, one tool or material close-up, one service-area cue | Smiling model in uniform, fake crew photo, fake before and after of a real client |
| Professional services (law, accounting, consulting, clinic admin) | Place, process and artifacts: the office, desk, documents, a meeting room, a neighborhood | A calm interior or a detail of the working surface, not a posed team | 2 to 4 environment shots, texture or pattern for section breaks | Gavels, handshakes, skyline stock, invented partner portraits |
| Retail product (goods, fashion, home) | The product, clean and in context | Product on a seamless ground, then a lifestyle scene with real scale cues | 1 packshot per product, 2 to 3 in-use scenes, 1 detail macro of material | Floating objects with no shadow, wrong proportions, invented labels and logos |
| Software and apps | The interface itself, real or faithfully built | Product UI in a device or browser frame, cropped to the one moment that matters | 3 to 5 UI crops, one diagram of the flow, optional abstract plate behind | Fake dashboards in image form with unreadable text, orb art, "AI glow" |
| Events (conference, wedding venue, festival, class) | Atmosphere, venue, scale, the moment | A wide scene with crowd or space, motion blur allowed, backs and silhouettes | 3 to 6 mood shots, venue details, a map or poster-like graphic | Fabricated crowd faces implying past attendance, fake speaker headshots |
| Health (dental, physio, wellness, therapy) | Calm space, equipment, hands, daylight | Clean treatment room or detail of tools in soft light | 2 to 4 room or equipment shots, soft texture plates | Before and after bodies, clinical close-ups of skin or teeth, invented patients |

For any type: if the client supplies photos, use theirs. If their photos clash with the direction, offer a color grade of their photos instead of replacing them with generated strangers.

## 3. How many images a page needs

- One-page business site: 5 to 9 images total. Hero 1, proof or product 3 to 5, one atmospheric plate, one social card.
- Multi-page site: hero per key page, plus 2 to 4 content images per page. Reuse treatment, never reuse the same crop twice in view.
- Product or app page: 3 to 5 UI crops plus 1 hero.
- Minimalist or typographic brief: as few as 2, but each must carry the subject.
- Always add a 1200 by 630 social card and the favicon set (see section 9).
- BAN: more than one decorative image per section; a section with no image and no data and no diagram for 3 sections in a row.
- CHECK: scrolling the page at phone width, an image or graphic appears at least every 1.5 screens.

## 4. Writing prompts that avoid the synthetic look

A prompt is a photographer's shoot brief. Order it the same way every time:

1. Subject and action, specific and small (one dish, one tool, one room corner).
2. Setting with two or three real objects that belong there.
3. Camera and lens: focal length, aperture, height, angle.
4. Light: source, direction, time of day, quality.
5. Composition: off-center, rule of thirds, foreground element, room for text.
6. Imperfection: wear, crumbs, dust, a slightly uneven shadow, a crease.
7. Palette and mood tied to page tokens: name the hex values or their plain color names.
8. Exclusions: no text, no logos, no watermark, no extra fingers, no plastic skin, no centered stock pose.

What causes the synthetic look, and the fix:

- Smooth waxy skin: avoid close faces; use hands, backs, silhouettes, mid-distance figures, or no people.
- Perfect symmetry and centering: offset the subject, crop part of it off the frame.
- Everything sharp: ask for a shallow depth of field with a real focus plane.
- Showroom cleanliness: add use, wear, small mess, ordinary clutter.
- Floating glow and teal-orange grade: name a restrained film or daylight look and a muted palette.
- Garbled text: write "no text anywhere" and set all type in HTML.
- BAN: prompts that are only adjectives ("beautiful modern professional high quality").
- BAN: asking an image model for readable words, prices, logos or UI copy.
- CHECK: zoom to 100 percent on hands, edges, signs, reflections and teeth. Reject any warping, extra fingers, melted text, doubled objects.

Generate 2 to 4 candidates per slot, pick one, and note the winning prompt so siblings can reuse its camera and light lines.

## 5. Eight or more full example prompts

Palette lines use placeholders; replace with the page's real tokens.

1. Food, restaurant hero (4:3 or 16:9)
"A single bowl of hand-pulled noodles with chili oil and scallions on a worn wooden table, steam rising, chopsticks resting on the rim at an angle. Shot at 45 degrees on an 85mm lens at f/2, shallow depth of field, focus on the front noodles. Late afternoon window light from the left, soft shadow falling right, a few spilled chili flakes and a smudge of sauce on the wood. Subject sits on the right third, empty dark wood on the left for text. Palette: warm brown wood, deep red oil, cream bowl, ink-black background edges, [accent hex]. No text, no logo, no hands, no watermark."

2. Food, bakery detail (1:1)
"Overhead shot of three sourdough loaves on a flour-dusted bench, one torn open showing the crumb, a linen cloth bunched at the corner, flour handprints near the edge. 50mm lens, straight down, even soft light from a large window, slight grain. Loaf cluster off-center lower left. Colors: oat, toasted crust brown, chalk white, [accent hex]. No text, no packaging, no faces."

3. Trades, finished job (16:9)
"A freshly installed stainless kitchen faucet and sink in a lived-in home, a dish towel over the tap, a plant on the sill, tools in a canvas bag on the counter edge. 35mm lens at f/4, eye height, natural daylight from a side window, slightly uneven reflections on the steel. Subject in the left third, window and wall right. Palette: cool gray steel, warm wood counter, soft white wall, [accent hex]. No text, no brand marks, no people."

4. Trades, work in progress (4:3)
"Close shot of gloved hands tightening a copper pipe fitting with a wrench under a sink, scuffed cabinet interior, a headlamp glow, a bucket in the corner. 35mm, f/2.8, low angle, mixed warm work light and cool daylight from the door. Hands and wrench in the lower right, dark cabinet fills the left. Realistic dirt and tape on the pipe. No faces, no logos, no text."

5. Professional services, environment (3:2 or 4:3)
"A small accounting office desk at 9 a.m.: open ledger, a calculator, a ceramic mug, a stack of folders with colored tabs, a window with out-of-focus street trees behind. 50mm lens at f/2.2, slightly high angle, soft overcast daylight, one lamp turned off. Composition off-center, desk edge cropped at the bottom. Palette: [paper hex], deep green, brass, soft gray. No people, no readable documents, no text."

6. Retail product (1:1 packshot, then 3:4 lifestyle)
Packshot: "A matte ceramic pour-over coffee set (dripper and carafe) on a seamless warm gray ground, single large softbox from the upper left with a faint fill, a soft contact shadow, product slightly off-center, 100mm lens at f/8, slight surface imperfections in the glaze. Colors: [product hex], warm gray ground. No text, no logos, no props."
Lifestyle: "The same ceramic dripper on a kitchen counter next to a window, morning light, a hand-written note out of focus, a bag of beans folded shut. 50mm, f/2, 3:4 vertical, product in the lower third, light wall above."

7. Software, product stage (16:9)
"A laptop on a plain desk seen at a three-quarter angle, its screen left blank and filled in later by the real interface, a notebook and a pen beside it, a window blind casting soft stripes of light. 50mm, f/4, cool morning light, muted palette of [bg hex] and graphite. No text on screen, no logos, no hands." Then place the real screenshot in HTML over the blank screen, with matching perspective via CSS or crop.

8. Events, venue atmosphere (16:9)
"A long wooden dinner table set for a community supper in a warehouse hall, string lights overhead, plates and mismatched glasses, a few chairs pulled out, no guests yet. 24mm lens at f/2.8, low angle at table height, warm tungsten light with cool dusk from tall windows, slight haze. Table lines lead to the right, ceiling dark above for text. Palette: amber, charcoal, olive, [accent hex]. No faces, no signage text."

9. Health, treatment room (4:3)
"A quiet physiotherapy treatment room: a treatment table with folded towel, a wooden stool, a plant, an anatomical chart out of focus on the wall, daylight from a tall window. 35mm lens at f/3.5, eye height, soft diffuse light, gentle vignette from the corner. Subject centered-left with generous floor space. Palette: sage, warm white, pale oak, [accent hex]. No people, no readable text, no medical branding."

10. Section texture plate, any type (16:9, no subject)
"Macro photograph of [material from the business: raw linen, brushed steel, flour-dusted wood, cut stone] filling the frame, raking light from the left, real grain and wear, very shallow depth of field at one corner. Muted [bg hex] to [mid hex] tones, very low contrast so text can sit on it. No text, no objects."

## 6. Using a generated image in layout

Crop and ratio
- Generate at the ratio you will show it. Do not generate 1:1 and crop to a banner.
- Hero full-bleed: 16:9 desktop, with a second 3:4 or 9:16 version for phones when the subject sits off-center.
- Content images: 4:3 or 3:2 in grids, 3:4 for portraits of objects, 1:1 for product tiles. Keep one ratio per grid.
- Use object-fit: cover with an explicit object-position that keeps the subject; never stretch.

Art direction at mobile
- On phones, serve a different crop, not just a smaller one: use the picture element with a media-matched source, or change object-position.
- Leave the subject in the safe zone: roughly the central 60 percent of a 9:16 frame.
- Stack text below a tall image on phones before laying text over it.
- CHECK: view at 390 pixels wide; the subject is visible and not cut by the nav or the headline.

Overlays and text contrast
- Prefer a quiet area in the image (generated on purpose with "empty space on the left") over any overlay.
- When text sits on a photo and the area is busy, use a gradient scrim from the text side, or a flat tint, only as strong as needed.
- BAN: a blanket 50 percent black overlay on every image, and any heavy dark-blue or purple wash.
- Text over images needs 4.5 to 1 contrast for body and 3 to 1 for large text, measured at the worst pixel region, not the average.
- CHECK: sample the lightest part behind each text line; if it fails, move the text, change the crop or add the scrim.

Unifying a set
- Same lens range, same light direction family, same palette, same grain across all images.
- Add one shared grade in CSS or in a batch step: slight warm or cool shift, same contrast, a faint shared grain. Keep it subtle.
- Duotone is allowed only when the whole page is duotone on purpose.
- Vary scale across a page: one wide scene, one macro detail, one mid shot. Do not repeat the same distance.
- Match radius, borders and shadows to the page tokens: image corners follow the card radius.

## 7. Alt text

- Describe what the image shows and why it is there, in one sentence, 80 to 125 characters.
- Skip "image of" and "photo of". Do not stuff keywords.
- Decorative plates and textures: alt="" and role presentation.
- If the image carries data (a chart, a UI crop), say the takeaway, not the appearance.
- Never describe AI imagery as a real event in the alt text.
- BAN: filenames or generic words as alt ("hero", "image1").
- CHECK: every img has alt; every decorative one has an empty alt; none repeats the adjacent caption.

## 8. Performance

- Hero image: 1600 to 2000 px wide max, about 150 to 300 KB. Content images 800 to 1200 px wide, 60 to 150 KB. Cutouts about 800 px. Icons 256 px or SVG.
- Formats: AVIF or WebP with a JPEG fallback for photos; PNG only for transparency you need; SVG for marks and illustrations.
- Always set width and height (or aspect-ratio) so nothing shifts when loading.
- Use srcset and sizes with 2 to 3 widths; serve 2x only where it matters.
- Hero: no lazy loading, add a preload link for the exact file, fetchpriority high, decode async. Everything below the fold: loading lazy.
- Use a blurred tiny placeholder or a flat dominant-color background while loading.
- Same-origin hosting, long cache headers, hashed file names.
- Strip metadata; compress after the final color grade, not before.
- CHECK: total image weight on first load under 600 KB on mobile; largest image has dimensions and a preload; no image served at more than 2x its display size.

## 9. When no images can be generated

Use an honest system, not blank boxes and not stock.

SVG illustration system
- One stroke width everywhere (for example 2 px at a 24 px grid), one cap and join style, one corner radius.
- Two to four colors from the page tokens: ink, one accent, one tint, one ground. No gradients unless the brand already uses them.
- Draw objects from the subject: the baker's peel and loaf, the plumber's wrench and pipe fitting, the clinic's chair and plant. Never generic people, blobs or lightbulbs.
- Compose as scenes: a simple still life or tool arrangement on a ground shape, not scattered icons.
- Keep a shared set of 6 to 12 objects reused at different scales so the page feels drawn by one hand.
- Build it inline so it scales, themes and loads instantly. Add aria-hidden or a short title.
- BAN: illustrated humans with blob bodies, floating gradient spheres, isometric clip art that is unrelated to the business.

Pattern and texture
- Patterns from the subject: tile grid for a bathroom fitter, grain lines for a bakery, ruled lines for an accountant. SVG or CSS only.
- Add a faint noise layer to flat grounds so they do not look like default fills.
- Crop macro textures from real materials if the client can supply a phone photo.

Photographic placeholders
- Use a neutral block with the exact final aspect ratio, a one-line description of the intended shot, and a visible label such as "Placeholder: photo of finished kitchen install".
- Label them in the code with a comment and in the handoff list.
- BAN: shipping a labeled placeholder as if final; BAN: random stock URLs that may break or be unlicensed.
- CHECK: a list of every placeholder, the shot needed, size, and ratio is in the handoff.

3D renders
- For software and product-led sites, render a podium, shapes or icon tile in the page palette. Look at the PNG before using it. Say it is rendered art.

## 10. Honesty rules

- BAN: generated faces presented as staff, owners, customers, reviewers or patients.
- BAN: generated work samples presented as the business's real past jobs, projects, dishes, venues or results.
- BAN: invented before and after images, fake awards, fake client logos, fake press, fake certifications.
- BAN: images of a real, identifiable person or a real brand's product or storefront that you did not get permission for.
- Atmospheric and illustrative images (a table, a room, a texture, an abstract plate) are acceptable if the page does not imply they are the business's own real photos.
- If any image is AI-generated, add a plain disclosure: a footer line such as "Some images on this site are AI-generated illustrations", and a caption where an image could be taken as documentation. Mention it in the handoff so the owner decides.
- Where a real person or real work should appear, use initials, an honest placeholder, or leave a clearly marked slot for the client to supply it.
- Health and trades: never imply outcomes or certified results through generated imagery.
- CHECK: no generated image shows a face with a name next to it, a claim of "our team", or a statement of "recent work".

## 11. Imagery pre-flight checklist (15 items)

1. CHECK: the hero shows the business subject, not a mood or abstraction.
2. CHECK: every business-type "must show" item from section 2 is present or listed as missing.
3. CHECK: client-supplied photos are used first; no generated substitute for what they gave.
4. CHECK: image count fits section 3, with an image or graphic at least every 1.5 phone screens.
5. CHECK: every prompt names lens, light, composition, an imperfection and palette tokens.
6. CHECK: all candidates were zoomed to 100 percent; no warped hands, text, edges or doubled objects.
7. CHECK: no readable text, logos or UI copy come from the image model.
8. CHECK: one lens, light and grade family across the set; varied distances.
9. CHECK: each image was generated or cropped at its display ratio.
10. CHECK: a phone crop exists for every full-bleed image; subject visible at 390 pixels wide.
11. CHECK: text over images passes contrast at the worst region, with scrims only where needed.
12. CHECK: alt text is meaningful, decorative images have empty alt.
13. CHECK: hero is preloaded and not lazy; others lazy; all have dimensions; first-load image weight under 600 KB on mobile.
14. CHECK: social card 1200 by 630 and favicon set exist and match the brand.
15. CHECK: honesty pass done: no fabricated people, team, customers or work; AI images disclosed; placeholders labeled in page and handoff.

---
Receipt code: birch-8199
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
