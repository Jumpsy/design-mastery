# Type rules

Type is most of a web page. Choose faces from the subject and the personality, set them with numbers, then check the result. BAN: means never do it. CHECK: means verify before delivery.

Before styling text, write down the first item the reader should notice and the next
action or piece of information. If a short editorial title needs its own voice, use
a display face and test line breaks. If users must scan labels or compare values, use
a consistent face and scale within each role. Add emphasis through grouping, position,
or weight where it helps the reading order. [Video research pilot](design-video-research.md#transcript-only-pilot)

## 1. Choose a display face by personality and subject

Process (do it in this order):
1. Write the subject in one line and three personality adjectives (for example "family bakery: warm, handmade, generous").
2. Place the brand on four sliders: formal to casual, cold to warm, quiet to loud, old to new.
3. Pick the display face from the matching row below. Pick the text face last, for reading comfort, not for looks.
4. Test with the real headline, at real size, on the real ground. A specimen line proves nothing.

| Personality | Display face traits | Example free faces | Subjects that fit | Avoid for |
|---|---|---|---|---|
| Warm, human, craft | Soft or wonky serif, low contrast, ball terminals | Fraunces, Young Serif, DM Serif Display, Lora | Food, wellness, family, education, local shops | Fintech, security, devtools |
| Literary, trusted | Old-style or transitional serif with an optical size axis | Newsreader, Source Serif 4, Literata, EB Garamond | News, publishing, law, research, nonprofits | Gaming, nightlife |
| Luxury, fashion | High-contrast serif (didone), light or regular weight, large only | Bodoni Moda, Cormorant Garamond, Playfair Display | Fashion, jewelry, fine hospitality, perfume | Small sizes, dense UI |
| Editorial, modern | Condensed-feeling serif, single weight, italic for accent words | Instrument Serif, Gloock | Portfolios, AI and consumer apps with warmth, magazines | Long headlines (single weight runs thin) |
| Technical, precise | Neutral grotesque, tight tracking, 500-600 weight | Inter Tight, Geist, Hanken Grotesk, Manrope | Devtools, infra, SaaS, fintech | Anything that needs charm |
| Quirky tech | Grotesque with odd shapes | Space Grotesk, Bricolage Grotesque, Familjen Grotesk | Startups, AI tools, creative agencies | Banks, healthcare |
| Friendly, rounded | Rounded terminals, open counters | Fredoka, Nunito, Baloo 2, Quicksand | Kids, games, pets, casual consumer | Luxury, legal |
| Loud, sport, event | Condensed or extended, heavy, usually uppercase | Barlow Condensed, Anton, Bebas Neue, Archivo (wdth 125), Big Shoulders Display | Sport, fitness, festivals, streetwear, automotive | Paragraphs, subheads under 32px |
| Avant-garde, art | Wide or distorted grotesque, extreme weights | Syne, Unbounded, Anybody | Galleries, studios, music, fashion-forward | Trust-first sectors |
| Accessible, institutional | Large x-height, distinct letters (I, l, 1) | Atkinson Hyperlegible, Lexend, Public Sans, IBM Plex Sans | Government, health, education, finance | Fashion-led work |
| Retro, poster | Fat face or slab, high impact | Abril Fatface, Zilla Slab, Roboto Slab | Breweries, diners, vintage goods | Anything modern or minimal |
| Code, brutalist | Monospace as the main voice | JetBrains Mono, Space Mono, IBM Plex Mono | Developer portfolios, zines, hardware | Marketing paragraphs |

Rules:
- BAN: choosing a face because it is current. Justify it with a subject word and a personality word.
- BAN: a display face with no point of view when the brief has one (default system sans on a bakery, a serif on a crypto exchange without a reason).
- BAN: more than two families plus one mono. One display and one text face is the norm. One family used well is also fine.
- BAN: two display faces on one page, or two faces from the same classification that are nearly alike (two geometric sans, two transitional serifs). Contrast must be obvious or absent.
- Put the personality in one place (the headline). The text face stays neutral.
- Pair by contrast of structure (serif with sans), width (condensed with normal) or weight, never by mild similarity.
- CHECK: set the headline in the chosen face and in a plain neutral sans. If a stranger could not tell which brand it is, the choice has no point of view.
- CHECK: the face has the weights you use, real italics if you use italic, and the glyphs for the language (accents, currency signs, Cyrillic, Hebrew, Arabic).

## 2. Pairings (all on Google Fonts)

Weights listed are the working range. D = display, T = text, A = optional accent.

| # | Display (D) | Text (T) | Accent (A) | Use when |
|---|---|---|---|---|
| 1 | Fraunces 500-600, opsz 144, SOFT 50 | Figtree 400/500 | Fraunces italic for one word | Warm consumer, food, wellness, family products |
| 2 | Instrument Serif 400, with italic | Inter 400/500 | Geist Mono 400 labels | Modern AI or creative product with a human voice |
| 3 | Newsreader 400-600 (opsz auto) | Public Sans 400/600 | none | News, reports, long-form, research |
| 4 | Cormorant Garamond 400-500, 48px and up | Jost 400 | Cormorant italic | Luxury, jewelry, high-end hospitality |
| 5 | Bodoni Moda 400-500 (opsz auto) | Work Sans 400 | Work Sans caps, tracked | Fashion, beauty, art direction |
| 6 | Playfair Display 400-600, 36px and up | Source Sans 3 400/600 | none | Editorial, restaurant, heritage brands |
| 7 | DM Serif Display 400 | DM Sans 400/500 (opsz auto) | none | Friendly premium, boutique, real estate |
| 8 | Young Serif 400 | Instrument Sans 400/500 | none | Craft food, bakeries, independent retail |
| 9 | Inter Tight 500-600, tracking -0.03em | Inter 400/500 | JetBrains Mono 400 eyebrows | Infra, devtools, B2B SaaS |
| 10 | Geist 500-600 | Geist 400 | Geist Mono 400 | Developer products, one-family systems |
| 11 | Manrope 600-700 | Inter 400 | none | Fintech, modern business, dashboards |
| 12 | Space Grotesk 500-700 | DM Sans 400 | JetBrains Mono | Startups, AI tools that want some edge |
| 13 | Bricolage Grotesque 600-800 (opsz, wdth) | Hanken Grotesk 400/500 | none | Agencies, personality-led startups, creator tools |
| 14 | Syne 700-800 | Manrope 400/500 | none | Art, galleries, music, experimental studios |
| 15 | Archivo 800 at wdth 112-125 | Archivo 400 at wdth 100 | Archivo caps labels | Automotive, hardware, bold product launches |
| 16 | Barlow Condensed 600-700, uppercase | Barlow 400/500 | none | Fitness, sport, events, race and tour pages |
| 17 | Bebas Neue 400, 64px and up only | Source Sans 3 400 | none | Posters, hero statements, campaign pages |
| 18 | Anton 400, uppercase, 56px and up | Epilogue 400/500 | none | Streetwear, loud drops, youth culture |
| 19 | Lora 500-600 | Nunito Sans 400 | Caveat 500, one short phrase | Calm wellness, mindfulness, gentle consumer |
| 20 | Source Serif 4 600 (opsz auto) | Source Serif 4 400 + Inter for UI | none | Reading apps, blogs, docs with long text |
| 21 | IBM Plex Sans 600 | IBM Plex Sans 400 | IBM Plex Serif for quotes, Plex Mono for data | Banks, enterprise, data-heavy products |
| 22 | EB Garamond 500 | Public Sans 400 | none | Law, academic, archives, institutions |
| 23 | Libre Caslon Text 400-700 | Libre Franklin 400/500 | none | Museums, cultural institutions, history |
| 24 | Atkinson Hyperlegible 700 | Atkinson Hyperlegible 400 | none | Accessibility-first, health, public services |
| 25 | Fredoka 500-600 | Nunito 400/600 | none | Kids, learning, casual games |
| 26 | Abril Fatface 400, 48px and up | Inter 400 | none | Retro menus, breweries, vintage posters |
| 27 | Frank Ruhl Libre 500-700 | Heebo 400/500 | none | Hebrew or bilingual Hebrew and English sites |

Pairing rules:
- Pairs 10, 20, 24 are single-family systems. Use them when the brief is minimal.
- Give each face a job: D for H1 to H3 and big numbers, T for body, UI, buttons, captions. Never swap jobs mid-page.
- Accents (italic word, mono label, script phrase) appear at most once per viewport and at most three times per page.
- BAN: script or handwriting faces for body, nav, buttons or more than a short phrase.
- BAN: Bebas Neue, Anton or Abril Fatface below the sizes in the table (they fall apart and become shouty).
- CHECK: swap the roles in your head. If the swapped version looks equally fine, the pair has no contrast.

## 3. Scale: sizes, ratios, rem values

Choose a scale that makes the roles distinct. Try 1.125 or 1.2 for dense app labels and values, with grouping or weight to make those smaller steps clear. Start at 1.25 for marketing and 1.333 for editorial work. Try 1.5 or larger for a poster-like opening only if the headline still fits. A compact screen may need just a heading, body, and label size. The examples assume a 16px browser base, so 1rem equals 16px at that setting.

Desktop (1280-1440px wide), 1.25 scale with a display step:

| Role | px | rem | Weight (sans) | Line height | Tracking |
|---|---|---|---|---|---|
| Hero display | 72-96 | 4.5-6 | 500-600 | 0.95-1.05 | -0.04 to -0.05em |
| H1 | 56-64 | 3.5-4 | 500-600 | 1.05-1.1 | -0.03em |
| H2 | 40-48 | 2.5-3 | 500-600 | 1.1-1.15 | -0.02em |
| H3 | 28-32 | 1.75-2 | 500-600 | 1.2 | -0.01em |
| Subhead / lead | 20-24 | 1.25-1.5 | 400 | 1.4-1.5 | -0.005em |
| Body | 16-18 | 1-1.125 | 400 | 1.5-1.6 | 0 |
| Small / UI label | 14 | 0.875 | 400-500 | 1.45 | 0 to +0.01em |
| Caption | 12-13 | 0.75-0.8125 | 400-500 | 1.4 | +0.01 to +0.02em |
| Caps label / eyebrow | 11-13 | 0.6875-0.8125 | 500-600 | 1.2-1.3 | +0.08 to +0.12em |

Mobile (360-430px wide), 1.2 scale (never shrink body):

| Role | px | rem | Line height |
|---|---|---|---|
| Hero display | 40-48 | 2.5-3 | 1.0-1.05 |
| H1 | 34-40 | 2.125-2.5 | 1.1 |
| H2 | 28-30 | 1.75-1.875 | 1.15 |
| H3 | 22-24 | 1.375-1.5 | 1.25 |
| Lead | 18-19 | 1.125-1.1875 | 1.45 |
| Body | 16-17 | 1-1.0625 | 1.5-1.6 |
| Small | 14 | 0.875 | 1.45 |
| Caption | 12-13 | 0.75-0.8125 | 1.4 |


Fluid sizes (set both min and max in rem, use vw for the slope):
```css
--step-hero: clamp(2.5rem, 1.2rem + 5.5vw, 6rem);
--step-h1:   clamp(2.125rem, 1.3rem + 3.6vw, 4rem);
--step-h2:   clamp(1.75rem, 1.3rem + 1.8vw, 3rem);
--step-h3:   clamp(1.375rem, 1.15rem + 0.9vw, 2rem);
--step-lead: clamp(1.125rem, 1.05rem + 0.4vw, 1.5rem);
--step-body: clamp(1rem, 0.96rem + 0.2vw, 1.125rem);
```
- Body minimum is 16px on every screen (below that iOS zooms inputs and phones become hard to read). Reading-heavy pages use 17-18px.
- A clamp with a pure vw term breaks browser zoom. Always include a rem term, as above.
- BAN: px for font sizes in the final CSS. Use rem so user settings scale it.
- BAN: arbitrary sizes (13, 17, 23px) outside the scale. One-pixel nudges mean the scale is broken.
- Display type is not scaled by ratio alone. Pick the hero by the column: the longest line of the headline must fit its container at the smallest viewport without a hyphen or a single-word line.
- CHECK: the headline is never more than about 8 to 10 times the body size on desktop, and about 3 times on mobile.

## 4. Line height and letter spacing by size

Line height shrinks as size grows (use unitless values):

| Size | Line height | Notes |
|---|---|---|
| 80px and up | 0.95-1.05 | Lowercase-heavy lines can go 0.95. Check descenders against ascenders of the next line. |
| 48-72px | 1.0-1.1 | |
| 32-44px | 1.1-1.2 | |
| 22-30px | 1.2-1.3 | |
| 18-21px | 1.4-1.5 | Lead paragraphs |
| 16-17px | 1.5-1.65 | Body. 1.6-1.75 for long reading. |
| 13-15px | 1.4-1.5 | |
| 11-12px | 1.3-1.4 | Single-line caps labels 1.2 |
| Uppercase condensed display | 0.9-1.0 | Caps have no descenders, so they tolerate tight leading |

Add 0.05 to line height for light text on dark grounds, for long measures, and for faces with a large x-height.

Tracking (em values are portable across sizes):

| Context | Tracking |
|---|---|
| Hero display 72px and up | -0.04 to -0.05em for sans; -0.02 to -0.03em for serif |
| 40-64px headlines | -0.02 to -0.03em (serif -0.01 to -0.02em) |
| 24-32px | -0.01em |
| 18-22px | -0.005em to 0 |
| Body 16-18px | 0. Never negative. |
| 12-14px small text | +0.01 to +0.02em |
| ALL CAPS labels, 11-14px | +0.08 to +0.12em |
| ALL CAPS display, 40px and up | +0.01 to +0.05em (large caps need less) |
| Small caps (font-variant-caps) | +0.05 to +0.08em |
| Monospace caps labels | +0.04 to +0.08em |
| Light text on dark ground | add +0.01em |

- Tracking rises as the size falls, because small letters need air and big letters need to lock into shapes.
- Do not stack tightening: a display optical-size cut is already drawn tight, so use half the tracking from the table.
- BAN: negative tracking on body text or on anything under 14px.
- BAN: positive tracking on lowercase body text. Do not letterspace lowercase except in tiny tags at 12px or below, and then only 0.01 to 0.03em.
- BAN: line height of 1.0 or less on any text that wraps to more than three lines at under 40px.
- CHECK: display lines do not collide (descender of line one against ascender of line two) at the tightest line height you used.

## 5. Measure (characters per line)

| Element | Characters per line | CSS |
|---|---|---|
| Body, long reading | 55-70 (ideal 60-66, hard max 75) | `max-width: 65ch` |
| Lead / intro | 40-60 | `max-width: 52ch` |
| Hero headline | 12-24 per line, 2-4 lines | `max-width: 14ch` to `20ch` (measure in the display face) |
| H2 section head | 20-40, 1-3 lines | `max-width: 24ch` |
| Card text | 30-45 | container sets it |
| Caption | 40-60 | `max-width: 50ch` |
| Mobile body | 30-45 (the screen sets it) | do not add side margins under 16px |
| Two-column prose | 40-55 per column | gap at least 2rem |

- The `ch` unit is the width of a zero in the face used, so set the cap on the element with that face. Display faces have different widths than the body face.
- Wide screens do not mean wide text. Center the column or place it beside a visual, never stretch it.
- BAN: paragraphs wider than 80 characters, including on 1920px screens.
- CHECK: count characters on one body line at 1440px and at 390px, and write down both numbers.

## 6. Weights and contrast

- Use at most 3 weights per face on a page, and at most 2 visibly different jumps in one view. Typical: 400 body, 500 labels and UI, 600 headings.
- Contrast between heading and body should be at least 200 weight units or at least 1.5x size, usually both. Headline 600 over body 400 works. 500 over 400 looks timid unless size does the work.
- Display weight is a brand signal, not a default. Light (300) display reads refined only when the size is 40px or more and the ground is plain. Regular (400) serif display reads literary. 500-600 sans reads confident and calm. 700-900 reads loud and needs a loud brief.
- Variable fonts allow in-between weights (for example 450 body, 540 label). Use them to fine-tune, but keep a named set of three or four.
- Emphasis inside body: 500-600 or italic, not 800. Pick one method per page.
- Use weight and colour for hierarchy before adding more sizes. A 20px 400 paragraph beside a 20px 500 link reads as two levels.
- Do not move all three levers (size, weight, colour) on adjacent levels. Move one or two.
- BAN: bold (700 and up) for whole paragraphs, whole card bodies or every label on the page.
- BAN: faux bold or faux italic (the browser smears the strokes). Set `font-synthesis: none` and load the real cut or drop the style.
- BAN: weights below 400 for body text, and weights below 300 anywhere under 48px.
- CHECK: squint at the page. Exactly one thing should win, then a second, then the rest.

## 7. Optical size and width axes

- Optical size (opsz) changes the drawing: display cuts have thin hairlines, tight spacing and finer detail; text cuts are sturdier, wider spaced, and sit lower in contrast.
- Faces with a real opsz axis on Google Fonts: Fraunces, Newsreader, Source Serif 4, Literata, Bodoni Moda, Roboto Flex, Bricolage Grotesque, DM Sans, Inter (newer versions). Load the axis and keep `font-optical-sizing: auto`, so the browser matches opsz to the rendered size.
- Never set opsz by hand to the maximum for body text. Small text at display opsz has thin, spiky letters that disappear.
- On faces with no opsz axis, use the heavier weight for small sizes: a hairline serif at 16px needs 500, not 300.
- Width axis (wdth): Archivo (62-125), Instrument Sans and Bricolage Grotesque (75-100), Roboto Flex (25-151), Open Sans (75-100), Anybody (50-150).
  - Narrow a headline to wdth 85-90 so a long word fits a phone, instead of shrinking the size.
  - Widen to 110-125 for short, punchy words and spec labels (3 words or fewer), and use heavier weight.
  - Keep body at wdth 100. Mix at most two widths on a page.
- BAN: loading every axis. Request only the axes and weight range used, because each axis adds payload.
- CHECK: the same face looks right at 14px caption and at 80px headline, which means opsz or a size-based weight change is in place.

## 8. Numerals

| Use | Figures | CSS |
|---|---|---|
| Tables, prices in columns, invoices, timers, scores, live counters | Tabular lining | `font-variant-numeric: tabular-nums lining-nums` |
| Running prose with some numbers | Proportional (old-style optional in serif body) | `font-variant-numeric: proportional-nums` |
| Big stat in a hero ("98%", "$4.2M") | Proportional lining, tight tracking, display weight | default |
| Animated count-up | Tabular, so digits do not jitter | `tabular-nums` |
| Phone numbers, IDs, codes | Tabular, slashed zero if offered | `font-variant-numeric: tabular-nums slashed-zero` |
| Fractions, ordinals | Use the font feature, not a smaller font size | `font-variant-numeric: diagonal-fractions ordinal` |

- BAN: proportional figures in columns of numbers.
- BAN: letterspacing a number string to hit a width.
- CHECK: change a price from 111 to 888 in the layout. The column and the surrounding text must not shift.

## 9. Text colour and contrast on grounds

Minimums (WCAG): 4.5:1 for body, 3:1 for large text (24px regular or 18.66px at 700) and for UI parts. Aim higher for marketing pages.

| Text role | Light ground | Dark ground |
|---|---|---|
| Headlines | #0f0f10 to #1a1a1a (about 16:1) | #f5f5f2 to #ffffff |
| Body | #2a2a2c to #3a3a3c (10:1 to 12:1) | #d8d8d4 to #e8e8e4 |
| Secondary / caption | #5c5c60 to #6b6b70 (5.5:1 to 7:1) | #a0a0a6 to #b4b4ba |
| Disabled / placeholder | #8a8a8e at minimum, never carries meaning alone | #707076 |

- Do not use pure #000 on pure #fff for long text. Use near-black on a warm or cool off-white (#faf9f6, #f7f7f5) to soften glare, or keep the pure pair for short high-impact lines.
- On dark mode, pure #fff at weight 500+ blooms. Use #ececec-#f2f2f2 and weight 400. Raise line height by 0.05.
- Gray on gray is the common failure. Test the lightest text you use against the actual ground, not against white.
- Link colour needs 3:1 against the surrounding text colour, or an underline. Do not rely on colour alone.
- BAN: text lighter than 4.5:1 for anything the user must read (prices, terms, form labels, errors).
- BAN: hiding fees, opt-outs or limits in small, low-contrast type.
- CHECK: compute the ratio for every text and ground pair, including text over hover and selected states.

## 10. Type on saturated and photographic grounds

- The crossover is relative luminance near 0.18. White text passes 4.5:1 only when the ground is darker than that (deep blue, forest green, burgundy, indigo, charcoal). Black or near-black passes when the ground is lighter (yellow, lime, orange, cyan, pink, mint, bright red).
- Pure bright red (#ff0000) fails with white (about 4.0:1). Orange and amber fail with white by a wide margin. Test every brand colour, do not assume white.
- Use near-black tinted toward the ground hue (for example a deep brown on orange) instead of neutral black, so text sits inside the colour.
- Light text on a dark or saturated ground looks bolder than the same weight in dark on light. Drop one weight step (500 to 400, 700 to 600) and add +0.01em tracking.
- Dark text on a bright ground can look thin. Keep it at 500-600 for headlines and 400-500 for body.
- Thin weights (200-300) on saturated grounds vibrate and wash out. Use 500 or higher below 48px.
- Complementary pairs at equal brightness (red on green, orange on blue) shimmer at the edges. Change the lightness difference, not only the hue.
- Text on photos: place it on the calmest area. Use a gradient scrim from 0% at the edge of the text block to 45-65% black behind it, or a solid panel. Test at the brightest part of the photo.
- Text on gradients: check contrast at the lightest stop under the text, not at the middle.
- On a colour block, make the headline the only text at full strength. Secondary text uses 75-80% opacity of the same colour, never a different gray.
- BAN: white text on yellow, lime or pale cyan grounds. BAN: thin weights over images. BAN: coloured text on a coloured ground when both have similar lightness.
- CHECK: convert the section to grayscale. Every line of text must still read.

## 11. Headline wrapping and rag

- Use `text-wrap: balance` on headings (up to about 6 lines in Chromium, 10 in Firefox) and `text-wrap: pretty` on body paragraphs and leads. Always bound the width first (`max-width: 14ch` to `20ch`), because balance only evens out lines inside the box you give it.
- Max lines: hero 3 desktop, 4 mobile. H2 2 desktop, 3 mobile. H3 2. Card titles 2, then clamp with an ellipsis.
- No one-word last line on headlines (a "widow"). No last line shorter than about 30% of the longest line. Fix by rewriting the copy, widening the box, or using `text-wrap: balance`. Do not add forced `<br>` tags that break at other widths.
- Bind short word pairs and units with a non-breaking space: "10 min", "Q3 2026", "No. 5", a name with a title.
- Break at phrase boundaries, not after one-letter or short function words ("a", "of", "to", "in") at line ends.
- Left-align multi-line headlines and body. Centre only one to three short lines, such as a hero of 2-3 lines, a CTA banner or a quote.
- Use `hyphens: auto` with `lang` set for body on narrow columns (under 40ch). Never hyphenate headlines.
- Add `overflow-wrap: anywhere` (or `break-word`) on cards that hold user-written titles, and `min-width: 0` on flex children.
- Rag: avoid stacked lines that end at the same spot (a "wall" or a "staircase" shape). Rewrite or change width instead of using justified text. Justify only with `hyphens: auto` in wide columns.
- BAN: a headline broken manually with `<br>` for the desktop width without testing at 390px.
- BAN: headlines of one word per line on mobile (a sign the size is too big for the column).
- CHECK: render the headline at 360, 390, 768, 1024, 1440 and 1920 widths and look at the last line each time.

## 12. Fallback stacks and loading

Stacks (always end with a generic family; add the real system fonts so the swap is small):
```css
--font-sans:  "Inter", system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
--font-serif: "Newsreader", "Iowan Old Style", "Palatino Linotype", Georgia, "Times New Roman", serif;
--font-mono:  "JetBrains Mono", ui-monospace, "SF Mono", Menlo, Consolas, monospace;
--font-display-sans: "Inter Tight", "Arial Narrow", "Helvetica Neue", Arial, sans-serif;
```
Metric-matched fallback (stops layout shift when the web font arrives):
```css
@font-face {
  font-family: "Inter Fallback";
  src: local("Arial");
  size-adjust: 107%;
  ascent-override: 90%;
  descent-override: 22%;
  line-gap-override: 0%;
}
body { font-family: "Inter", "Inter Fallback", system-ui, sans-serif; }
```
Next.js `next/font` and Fontsource generate this fallback automatically, so prefer them.

Loading rules:
- Self-host WOFF2 when possible (no third-party round trip). If using the Google Fonts URL, add `<link rel="preconnect" href="https://fonts.googleapis.com">` and `<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`, and end with `&display=swap`.
- `font-display: swap` for body and brand-critical display. `optional` for decorative faces so they never cause a shift.
- Preload at most two files: the body regular and the display face used above the fold. `<link rel="preload" as="font" type="font/woff2" crossorigin href="...">`. Preloading more slows the first paint.
- Subset to Latin (`unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+2000-206F, U+20AC`) and add other ranges only when the content needs them.
- Prefer one variable file per family over several static weights. Total font payload should stay under 200KB (aim for 100KB).
- Request only used weights and axes. Remove italic files that are never used.
- Set `font-synthesis: none`, `text-rendering: optimizeLegibility` for headlines, and `-webkit-font-smoothing: antialiased` on dark grounds only.
- Enable features that help: `font-kerning: normal` and `font-feature-settings: "kern", "liga"` on text; switch ligatures off in code.
- BAN: invisible text while loading (no `font-display: block` on body text).
- BAN: loading a font for one word. Use a system serif, or an inline SVG for a one-time logo.
- CHECK: throttle the network to slow 3G. The text must be readable at once and the swap must not move the headline by more than a few pixels.

## 13. Type failures that look bad

1. Everything bold: headings, labels, buttons and body all at 600-700, so no level stands out. Fix: one heavy level per view.
2. Everything one weight and size: no hierarchy. Fix: apply the scale, with headline at least 1.5x the lead.
3. Headline too large for its column: one or two words per line, hyphen breaks, or letters touching the edge. Fix: size by the longest word, cap with a clamp, add max-width in ch.
4. Wrong line height: display text at 1.5 (gappy), body at 1.1 (crushed). Fix: use the table in section 4.
5. ALL CAPS paragraphs or long all-caps headlines: caps remove word shapes and slow reading. Limit caps to 1-3 word labels, buttons and big display words, with tracking added.
6. Centred long text: ragged left edge, hard to find line starts. Centre at most three lines.
7. Letterspaced lowercase body, or tracked-out bold headlines.
8. Light gray text on white or tinted ground, "for elegance". Fails contrast and eyes.
9. Too many sizes (nine or more on a page) or sizes with ratios under 1.1.
10. Mixed display faces fighting (a script, a slab and a grotesque all in the hero).
11. Thin hairline serif (didone, Cormorant) used at 16px or in dark mode. It breaks up.
12. Underline plus colour plus bold on every link. Choose one or two signals.
13. Faux italic or faux bold on a family without those styles.
14. Mismatched baselines: an icon, a button label and a caption on one row at different baselines.
15. Text over busy imagery without a scrim.
16. Orphan eyebrow: a tiny caps label floating far from its headline, or a label bigger than the thing it labels.

## 14. Type pre-flight checklist (15 items)

1. CHECK: every face is chosen from a subject word and a personality word, with the reason written down.
2. CHECK: one display face and one text face (plus at most one mono). No two similar faces.
3. CHECK: text sizes and weights separate the roles at the target sizes and at browser zoom. Dense interfaces can use smaller ratios when grouping or weight makes the difference clear.
4. CHECK: body is 16px or larger on mobile and desktop, set in rem, with a rem term in every clamp.
5. CHECK: line height follows the table (display 0.95-1.1, headings 1.1-1.3, body 1.5-1.65) and nothing wraps at 1.0.
6. CHECK: tracking follows size (display -0.02 to -0.05em, body 0, small +0.01em, caps +0.08 to +0.12em).
7. CHECK: body measure is 55 to 70 characters at 1440px, and nothing exceeds 75.
8. CHECK: no more than 3 weights per face. Heading and body differ by at least 200 weight units or 1.5x size.
9. CHECK: every text and ground pair meets 4.5:1 (3:1 for large text), including on images, gradients and hover states.
10. CHECK: white or black is chosen by the ground's luminance crossover, and light weights are not used on saturated grounds below 48px.
11. CHECK: numbers in columns, prices, timers and counters use tabular figures.
12. CHECK: headlines use `text-wrap: balance` inside a bounded width, with no one-word last line at 360, 390, 768, 1024, 1440 and 1920.
13. CHECK: optical size is on for faces that have it, and no horizontal scaling is used to fake width.
14. CHECK: fallback stack ends in a generic family, a metric-matched fallback exists, `font-display` is set, at most two files are preloaded, and the payload is under 200KB.
15. CHECK: at 200% zoom and on a slow network, nothing clips, overlaps or jumps, and the squint test still shows the hierarchy.

---
Receipt code: vellum-1408
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
