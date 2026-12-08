# Layout rules

Goal: pages that look composed by a strong designer, not merely free of generic tells. Every rule has a number or a test. BAN: marks a hard ban. CHECK: marks something to verify in the rendered result (measure it, do not assume).

Core idea: professional layout is a small set of constrained choices applied everywhere. One spacing scale, one container width, one grid, one alignment edge, one clear focal point per section. Amateur layout is many near-identical but slightly different values.

## 1. Spacing scale and how to use it

Base unit 4px, working steps on an 8px grid:

| Token | px | Use |
|---|---|---|
| 2xs | 4 | icon to label, badge internals |
| xs | 8 | label to input, title to meta line |
| sm | 12 | list item internals, button padding-block |
| md | 16 | paragraph gap, card internal stack |
| lg | 24 | card padding (compact), gap between related cards |
| xl | 32 | card padding (roomy), gap between feature cells |
| 2xl | 48 | heading block to its content |
| 3xl | 64 | sub-section gap, mobile section padding |
| 4xl | 96 | desktop section padding |
| 5xl | 128-160 | hero padding, closing CTA padding |

- BAN: any spacing value off the scale (13px, 17px, 2.3rem, 5vh as padding). Use tokens only.
- Start with too much space and remove. Most drafts are too dense; the usual fix is one step up on every gap between groups.
- Space inside a group must be at least one step smaller than space between groups. Prefer a ratio of 1:2 or more (8 inside, 24 or 32 between).
- Heading to its own content: 16-24px. Section above to the heading: at least 2x that. A heading must sit visibly closer to what it introduces than to what precedes it.
- Two scale steps of difference is the minimum for a gap to read as a deliberate separation. One step reads as an accident.
- CHECK: collect every gap, padding and margin value on the page. All must be tokens. If more than 8 distinct values appear, the system is leaking.

### Section padding (block axis, top and bottom each)

| Viewport | Standard section | Hero | Closing CTA | Dense app/dashboard section |
|---|---|---|---|---|
| Mobile under 640 | 48-64 | 64-96 | 64-80 | 24-32 |
| Tablet 640-1023 | 64-80 | 80-120 | 80-96 | 32 |
| Desktop 1024-1439 | 80-112 | 96-144 | 96-128 | 32-48 |
| Wide 1440+ | 96-128 | 112-160 | 112-144 | 40-48 |

- Use clamp for fluid padding, for example clamp(48px, 8vw, 96px) for standard sections and clamp(64px, 11vw, 160px) for hero.
- Section padding is constant within a page type. Do not give each section a different custom padding. Vary only with intent: hero larger, CTA larger, a stats strip smaller (48-64).
- Inline (side) padding of the container: 16 mobile, 24 tablet, 32-48 desktop. Content never touches the viewport edge below 16px.

## 2. Vertical rhythm

- Choose a line-height grid of 4 or 8 px. Body 16/26 or 16/28; 18/30 for lead text. Keep stacks of text on multiples of 4.
- Stack spacing inside a text block: heading to subhead 12-16, subhead to body 16-24, body to button row 28-40.
- Paragraph gap equals 0.75-1x the line-height (about 16-24px) for prose. Never use a blank line plus extra margin on top.
- Heading line-height: display 1.0-1.1, h2 1.1-1.2, h3 1.25-1.3. Body 1.5-1.7. Captions and table cells 1.4-1.5.
- Heading letter-spacing tightens as size grows (about -0.02em at 48px and above). Uppercase small labels open up (+0.06 to 0.1em).
- Sections alternate density: a roomy section (large type, few items) is followed by a denser one (grid, table, cards), not two of the same kind.
- CHECK: heights of the section gaps follow a repeatable pattern. If two similar sections have different top padding, fix it.

## 3. Container widths and measure

| Element | Width |
|---|---|
| Page container, marketing | 1120-1280px, centered |
| Page container, app or data-heavy | 1280-1440px, or fluid with 24-32 gutters |
| Prose column (article, docs body) | 640-720px, 60-75 characters per line |
| Lead / subhead text | max 55-60ch |
| Headline | max 12-18ch per line target, set max-width in ch (about 14-20ch for display) |
| Centered statement or CTA block | 560-720px |
| Form | 360-520px single column |
| Modal | confirm 400-500, form 500-600, content 600-800 |
| Sidebar nav | 220-260px; right detail panel 320-400px |

- BAN: full-width paragraphs. Any body text wider than 75ch fails.
- BAN: a centered container narrower than 960px holding a wide-screen hero on a 1440 canvas with nothing around it (the lonely narrow column). Either use the full container grid or fill the side space deliberately (see section 8).
- Use ch units for text widths, px or rem for containers.
- Full-bleed is allowed for backgrounds, media bands and one hero visual. Text inside full-bleed bands still sits in the standard container.
- Wide figures inside prose may extend to 1.25-1.5x the prose width, never to the viewport edge unless it is a full-bleed image.
- CHECK: measure the longest text line in characters. Body 45-75, lead 40-60, card text 30-55.

## 4. Building hierarchy

Four levers: size, weight, color/contrast, space. Use position as a fifth. Combine at most two levers per step; spend all of them only on the single focal element.

- Size ratio between hierarchy levels: at least 1.5x. A 20px heading over 16px body is not hierarchy; a 32px heading over 16px body is.
- Typical landing scale (desktop): hero h1 56-80, section h2 36-48, h3 20-24, lead 18-20, body 16, meta/caption 13-14, eyebrow 12 uppercase.
- Weight: body 400, emphasis 500-600, headings 600-700 (or a display serif at 400-500). Avoid more than three weights on a page.
- Contrast levels for text: primary near-black or near-white, secondary about 65-70% contrast, tertiary about 45-50%. Three text tones, no more. Secondary text must still hit 4.5:1.
- Labels and metadata are subordinate: smaller or lighter than the values they describe. In stat blocks the number is large (32-64) and the label small (13-14).
- One primary action per view. Secondary actions are outlined or text-only. Tertiary are links.
- Space as emphasis: the element with the most clear space around it reads as most important. Put the biggest gap around the focal element.
- Position: the eye enters top-left on text-led pages and on the largest image on image-led pages. Put the entry element there.

### Squint test (run it, do not skip)

Blur the render (CSS blur 6-8px or squint). You must still see:
1. exactly one dominant blob (the entry point),
2. the second-level groups as separate masses,
3. the primary button as a distinct spot,
4. no layout of equal-weight blobs.

- CHECK: grayscale the render. Hierarchy must survive without color. If it depends on hue, add size or weight.
- CHECK: name the first, second and third thing the eye reads in each section. If you cannot, there is no hierarchy.
- BAN: two elements in a section with the same size, weight and color both claiming focal status (two competing headlines, two filled primary buttons).
- BAN: bold plus large plus colored on everything. Emphasis that is everywhere is none.

## 5. Grouping by proximity and containment

- Proximity first, background second, border third, shadow last. Use the weakest device that works.
- BAN: a card around every group. Cards are for items that act as units (clickable, comparable, repeated). Prose, stat rows and headings sit directly on the page.
- Nest containers at most two levels deep. Three nested boxes is always wrong.
- Cards in one row share: equal height (stretch), equal padding (24-32), equal radius, equal internal order. Content within each card aligns to the same top edge and the same baselines for title, body and footer.
- Pin card footers (links, prices) to the bottom of the card so rows align across cards.
- Dividers: hairline 1px at 8-12% contrast, used between repeated rows, not around everything. Rules on top of items beat boxes around them for list-like content.
- Related controls (a label and its field, icon and text, price and unit) sit 4-8px apart. Unrelated groups sit 32px or more apart.
- Radius system: pick one set and keep it. Small elements 4-8, buttons and inputs 8-10, cards 12-16, large panels 16-24. Nested radius equals outer radius minus padding (floor 4).
- Shadows: at most two levels. Resting cards use a 1px border or a very soft shadow, never both heavy. Floating things (menus, modals) get the larger shadow.
- CHECK: cover all borders and shadows with your hand. Groups should still read from spacing alone.

## 6. Alignment and edges

- One left edge per section. Headline, lead, body, buttons and the first item of a list share the same x position.
- Choose an alignment mode per section and hold it: left-aligned text blocks by default; center only a short headline, a lead of at most 2-3 lines, and a CTA group.
- BAN: centered body paragraphs longer than 3 lines. Centered multi-line text breaks the reading edge.
- BAN: mixing centered headline with left-aligned body under it in the same block, unless the body is a separate grid.
- Align across columns: the tops of adjacent columns (headline top with image top, or the first baseline with the image top) match within 2px.
- Vertical centering of a text column next to an image is fine when the image is taller; otherwise align tops.
- Icons and bullets hang in the margin or sit in a fixed-width gutter so text lines share one left edge.
- Numbers in columns: right-aligned with tabular figures. Text: left-aligned. Never center-align table data.
- Media that bleeds should bleed on purpose: touch the viewport edge fully and keep the text column on the grid. A half-inset image that stops 20px short of the edge looks like a mistake.
- CHECK: draw vertical lines at the container edges and at each column start. Every element must sit on one of them.
- CHECK: the right edge of a block with text must not be ragged by more than a word or two; set text-wrap balance for headings and pretty for paragraphs.

## 7. Grid and column choices

- Base grid: 12 columns desktop, 8 tablet, 4 mobile. Gutter 24 (16 on mobile, 32 on wide). Outer margin 16 mobile, 24-32 tablet, container-centered desktop.
- Equal-width columns are for items of equal weight (features, prices, stats). Unequal columns are for text beside media.

| Section type | Desktop layout | Gap | Mobile |
|---|---|---|---|
| Hero, text-led | 12 col; text 7 cols + visual 5 cols, or centered 8 cols | 48-96 | stack, text first |
| Hero, visual-led | text 5 + visual 7 | 48-96 | stack, text first, visual below |
| Features, 3 items | 3 equal columns | 32-48 | 1 column |
| Features, 4 items | 2x2 (preferred) or 4 equal | 24-32 | 1 column |
| Features, 5-6 items | 3x2 or 2x3 | 32 | 1 column |
| Feature with proof | alternating split 6/6 or 5/7, flip each row | 64-96 | image after text, always |
| Bento (mixed sizes) | 12 col, spans of 4/8, 6/6, 3/9; rows of equal total span | 16-24 | 1 column |
| Stats | 3 equal (4 max), one row | 32-48 | 1-2 columns |
| Logos / proof strip | 5-6 across, equal cells, muted | 32-48 | 2-3 across or marquee |
| Testimonials | 1 large quote, or 3 equal cards | 24-32 | 1 column, carousel optional |
| Pricing | 3 equal cards, middle emphasized by border and size, not by oversizing | 24 | stack, recommended first |
| Comparison table | full container, first column 30-40% | n/a | horizontal scroll or stacked cards |
| FAQ | 4 cols heading + 8 cols accordion, or single 720px column | 48-64 | single column |
| Blog / log list | single column, date 120-160px, title flexible, tag right | row padding 20-28 | date above title |
| Closing CTA | centered 560-720px, or split with form | n/a | same |
| Docs / content | sidebar 240 + prose 680 + optional toc 200 | 48 | sidebar collapses |
| Dashboard | sidebar 240 + main; KPI row of 4, then 2-col 1.1fr/1fr, then table | 16-24 | single column, KPIs 2x2 |

- Choose column counts that match the content count: 3 items go in 3 columns, 4 in 4 or 2x2, 5 never in a 3-column grid with an orphan. If the count does not divide, use a bento, a feature-plus-list, or change the count.
- BAN: a 3-up row of identical cards with icon circle, bold title and three lines of vague copy as the only feature layout. Mix: one large feature with real visual, then smaller supporting items; or use alternating splits.
- BAN: the same section pattern more than twice in a row (two stat rows, two quote blocks, two feature triplets). Alternate density and structure.
- Unequal splits: pick 5/7 or 4/8 (or 1fr/2fr). Avoid 50/50 for text beside visual unless the visual is as visually heavy as the text.
- Gaps between columns are the same throughout a page for the same section type.
- CHECK: column gaps in one row are identical (measure each). Row gap equals or slightly under column gap.

## 8. Hero composition

A hero must fill the first viewport with intent. Target: hero height 80-100svh on desktop (min 560px, max about 900px), content occupying roughly 60-70% of the width as a composition (text zone plus visual zone), with no dead half.

Choose one pattern and justify it by product type:

1. Split, text left and product visual right (text 5-6 cols, visual 6-7 cols). Visual is real product UI or photography cropped to bleed off the right and bottom edges so it fills the zone. Best for any product with a screen.
2. Centered thesis over a wide product shot. Headline max 14ch per line, 2-3 lines, lead, one CTA pair, then a full-container-width UI screenshot or photo below, partially entering the first viewport (top 20-30% visible above the fold). Best for tools and infra.
3. Full-bleed image or video behind text, with a gradient scrim (dark 40-60% at the text side). Text block in the left 6 cols, bottom-aligned or vertically centered. Best for consumer and brand.
4. Type-only editorial: huge display headline spanning 10-12 cols (clamp 64-160px), one small lead set in a 4-col column offset to the right, metadata strip at the bottom edge. Best when the copy is the product.
5. Product canvas: headline left, right side a composed cluster of 2-3 overlapping UI panels, cards or charts at different depths (offsets 24-48px, one in front). Best for platforms that need several surfaces shown.

What fills the empty side (the right half beside a left text block):
- A real product screenshot or live-looking UI, cropped so it bleeds to the right edge and bottom of the hero.
- A photograph or illustration with a clear subject occupying at least 60% of that zone's height.
- A layered cluster of cards or widgets showing real data (not blank rectangles), with one element overlapping the text column boundary by 24-48px for depth.
- A large quiet graphic that is part of the brand (diagram, map, chart, 3D object), anchored to the right and bottom edge.
- BAN: leaving the visual half empty, or filling it with a blurred blob, empty gradient rectangle, or a placeholder box.
- BAN: a hero whose only content is a centered headline and two buttons floating in empty space.
- Tuck proof into the hero: a logo strip, rating, or one metric 32-48px below the CTAs, inside the first viewport.
- Text zone vertical position: optical center at about 45-50% of the hero height, or bottom-aligned with the visual on top for cinematic layouts.
- Hero text stack: eyebrow (optional, 12px), h1 (56-80), lead (18-20, max 55ch), CTA row (button 48-52px tall), proof. Gaps 16 / 20 / 32 / 40.
- Headline at most 14 words. Lead at most 2 sentences.
- CHECK: at 1440x900, the first screen has a clear focal point, the visual is cropped on purpose, and the next section peeks in by 40-80px (or a deliberate full-height hero ends on a strip) to signal scroll.
- CHECK: at 1920 wide the composition still fills; if the container is max 1280, the visual or background extends full-bleed beyond it.

## 9. Section transitions

- Separate sections with one of: background tone shift (alternate two surface tones, about 3-6% lightness difference), a 1px hairline, or space alone (96+). Choose one method per page.
- BAN: wavy, diagonal or gradient dividers between every section, and alternating loud background colors.
- Alternate section structure so adjacent sections differ in at least two of: alignment, column count, density, media presence.
- Give each section a small lead-in: eyebrow plus h2 (max 14 words) plus optional 1-2 line lead, left-aligned with the content below, 40-56px above the content.
- Keep the page to 5-8 sections. Cut any section that has no real content.
- Closing CTA is the quietest-complex, boldest-simple section: one headline, one button, 96-128 padding, optional contrasting background band.
- Sticky header: 56-72px tall, hairline on scroll, blur at 85-92% opacity. Content offset with scroll-margin-top equal to header height plus 16.
- CHECK: scroll through at 25% steps. Each step should show a different composition, not a repeat.

## 10. Density by page type

| Page type | Section padding | Body size | Card padding | Gap | Info per screen |
|---|---|---|---|---|---|
| Marketing landing | 96-128 | 16-18 | 24-32 | 32-48 | 1 idea per screen |
| Editorial / article | 64-96 | 18-20 | n/a | 24 prose | 1 column, 680px |
| Product docs | 48-64 | 16 | 16-24 | 24 | medium |
| Pricing | 80-96 | 16 | 32 | 24 | 3 plans, one table |
| SaaS app / dashboard | 24-32 | 14-15 | 16-20 | 16 | high |
| Data table app | 16-24 | 13-14 | 12-16 | 8-12 | very high |
| Mobile app screen | 16-24 | 16 | 16 | 12-16 | 1 task |
| Poster / one-pager | one focal element, margins 5-8% of the short side | scale contrast 8-20x between headline and body | n/a | n/a | minimal |

- Compact mode reduces every spacing step by one; spacious increases by one. Apply a density mode to the whole screen, never to one component.
- Dense does not mean cramped: even in dense views group spacing still exceeds item spacing by 2x.
- Show 3-5 KPIs, not 12. Lists beyond 7-9 peer options need grouping or disclosure. A table of 10+ columns needs column hiding and pinned key columns.

## 11. Responsive rules

Breakpoints (min-width): 640, 768 or 1024 (pick based on content), 1280, 1536. Use as few as possible; prefer fluid sizing with clamp and auto-fit grids. Test at 375, 768, 1024, 1440 and 1920.

- Stack: all multi-column groups collapse to one column below about 900px (grids of 2-4 items). Cards in a row of 3 go 3 to 2 (at 1024) to 1 (at 640).
- Order on mobile: heading, lead, CTA, then visual. Text always before image, including in flipped alternating rows.
- Reorder: put the primary action above secondary content; move sidebars below main or into a drawer; move decorative columns after content.
- Hide: decorative backgrounds, secondary nav items (to menu), tertiary table columns, hover-only hints, long captions. Never hide the primary action or price or any information needed for the task.
- Mobile hero: reduce h1 to clamp 36-48px, trim padding to 64-96, visual becomes a cropped band 240-360px tall below the CTA, not a full 100svh image.
- Touch targets at least 44x44 CSS px (48 preferred), 8px minimum between adjacent targets. Primary mobile buttons full width, 48-52 tall.
- Inputs 16px font minimum on mobile (prevents zoom). Body text at least 16.
- Horizontal scroll is allowed only for deliberate carousels, wide tables inside their own scroll container, and code blocks. BAN: page-level horizontal scroll at any width.
- Navigation: horizontal links at 1024+; below that a menu button or bottom bar (max 5 items). Menu opens full width with 48px rows.
- Images: width 100%, fixed aspect-ratio, object-fit cover, art-directed crops per breakpoint.
- Type scales fluidly: h1 clamp(36px, 6vw, 76px), h2 clamp(28px, 4vw, 48px). Line length limits still apply.
- Do not just shrink: re-compose. A wide bento becomes a prioritized vertical list; a 4-col stat row becomes 2x2.
- CHECK: at 375 and 1440 no element overflows, no text is under 14px (13 for captions), every tap target meets the size, and the hero still has a focal point.

## 12. Tables and data layout

- Row height: dense 36-40, standard 44-52, comfortable 56-64. Cell padding 12-16 inline, 8-12 block.
- Header row: small uppercase or medium-weight 12-13px, secondary color, with a bottom border stronger than row borders. Sticky when the table scrolls.
- Rows separated by 1px hairlines at 8-10% contrast, or zebra at 2-4% (choose one, not both). Row hover at 3-5%.
- Alignment: text left; numbers, currency, percentages right-aligned with tabular figures and a consistent decimal count; dates left or fixed-format; status and icons centered or left in a fixed-width column; actions right-aligned last.
- Column widths: identifier 80-140, name 200-320 (flexible primary), date 100-140, status 100-130, number 80-120, action 48-96. The primary column takes the leftover space; others get fixed or min widths.
- Header alignment matches the data alignment of its column.
- Truncate long strings with ellipsis plus title attribute; never wrap numbers. Two-line cells only for name plus secondary line (subtle, 12-13px).
- Limit to 5-8 visible columns by default. Wider tables hide or pin columns.
- Status as a dot plus label or a small pill (22-24px tall, 4-10px padding); not all caps colors in solid fills for every row.
- Avatars 20-24px in rows, circles.
- Empty state: centered in the table area, 48-64px padding, one line plus one action.
- Pagination or footer aligned right, 16px under the table, with row count on the left.
- Stat cards above a table: 3-5 in one row, value 28-40px, label 13px, delta 12-13px; one grid with equal gaps (16-24).
- Charts: fixed container heights (KPI sparkline about 40, main chart 240-320), legends top-left, axis labels 11-12px muted, direct labels preferred.
- Comparison or pricing tables: first column the feature names (30-40%), plan columns equal, highlighted plan marked with a border and a slightly raised header, not a fully tinted column. Numeric rows in mono or tabular.
- CHECK: all numbers in a column share alignment and decimals; header and body alignment match; rows are the same height.

## 13. Forms layout

- Single column by default, width 360-520. Two columns only for natural pairs (first and last name, city and region, start and end date).
- Labels above fields, 6-8px gap, 13-14px medium weight. Helper text 12-13px muted, below the field with 6px gap. Errors replace helper text in the same slot, with an icon and text, not color alone.
- Field height 40-44 desktop, 48 mobile. Padding 10-14 inline. Gap between fields 16-24; between sections 32-48 with a section heading.
- Field width reflects expected input: postal 96-120, phone 200, date 160, name 240, email or address full width of the form.
- Primary button sits left-aligned with the fields (not centered, unless the whole form is a centered card), 24-32px below the last field. Secondary action as text link beside it.
- Mark optional fields, not required ones. Never use placeholders as labels.
- Long forms are split into steps of 4-7 fields with a visible progress indicator.
- Auth form card: 400-440 wide, padding 32-40, centered on a quiet background, with logo 24-32px above it.
- Settings pages: label and description in a left column (about 30%), controls in the right column (about 70%), sections separated by hairlines with 32-40 padding.
- CHECK: all labels share one left edge; all inputs share one width or intentional steps; tab order matches visual order.

## 14. Footer

- Padding 64-96 top, 32-48 bottom. A hairline or tone shift separates it from the last section.
- Layout: brand column (logo, 1-2 line description, optional social icons) 4-5 cols, then 3-4 link columns of equal width. Column heading 13px medium muted, links 14px, 10-12px between links.
- Bottom bar: copyright left, legal links right, 13px muted, separated by hairline, 24-32 padding.
- Mobile: brand block first, then link columns in 2 across, then bottom bar stacked.
- Keep to 4-5 link columns of at most 6 links each. No marketing copy or oversized logos wall in the footer.
- Footer links must have 44px tap height on mobile.
- Optional: a final oversized wordmark, cropped by the bottom edge, as a deliberate flourish, one per page.
- CHECK: footer columns align to the same grid as the page body above.

## 15. Common layout failures and their fixes

| Failure | How it looks | Fix |
|---|---|---|
| Empty half-hero | Text left, nothing or a vague blob right; page feels unfinished | Real product visual or photo cropped to bleed off the right and bottom edges; layered card cluster with one overlap across the text boundary; or switch to centered thesis plus wide screenshot |
| Left-heavy composition | Everything hugs the left edge, right side empty down the page | Alternate split direction row by row; pull a visual into the right 5 cols; widen the visual; add a sticky or aligned secondary column; center the thesis sections |
| Uneven column gaps | Columns look slightly off; gaps differ by a few px | One gap token per section type, gap on the grid parent only (never margins on children); measure every gap |
| Hierarchy jump | An h1 at 72 then h2 at 20; or jumps from huge to tiny with nothing between | Use the ratio scale (1.25-1.5 steps); add the missing middle level (lead or h3) |
| Flat hierarchy | Everything similar size and weight | Increase primary size to 1.5-2x, mute secondary, remove one level of emphasis elsewhere |
| Floating cards | Cards on a plain page with large uncontrolled space around them, no shared edge or container | Align cards to the grid edges, cap the grid width, fill row widths fully, add a section lead-in anchored to the same left edge |
| Orphan content | One card alone on the last row; a single link under a heading; a lone stat | Match item count to columns (3, 4, 6), use spans so the last row fills, or restructure to a feature plus list |
| Cramped stack | Heading, text, button nearly touching | Add the missing gap tokens (16 / 24 / 32); re-run the group spacing ratio |
| Equal spacing everywhere | Same gap between all things, nothing groups | Shrink within-group gaps by a step, raise between-group gaps by a step |
| Centered everything | Every section centered, rhythm feels slide-like | Left-align content sections; center only hero, CTA and short statements |
| Too-wide text | Lines over 90 characters | max-width in ch, 45-75 |
| Image fights text | Image and text same weight, both pull | Make one dominant (image 7 cols vs text 5), mute the other |
| Inconsistent card heights | Ragged bottoms, buttons at different levels | Stretch grid items, pin footers to bottom with flex column and auto margin |
| Dead zone below hero | 200px of empty space before next section | Reduce hero bottom padding to the section token; pull the next section up; add proof strip |
| Mid-page void | A section with one small element and 160px padding | Make the element larger, add real content, or remove the section |
| Decorative-only elements | Floating shapes, orbs and dots with no alignment | Remove them or align them to the grid and give them content |
| Mobile afterthought | Desktop grid squeezed, tiny text, overflow | Re-compose per breakpoint (section 11) |
| Image and CTA collisions | Button overlapping photo faces or busy areas | Add a scrim or move the CTA to a calm area; keep a 24px clear zone |

## 16. Layout pre-flight checklist (20 items)

Run on the rendered page at 1440 and 375. Fix before delivery.

1. CHECK: every gap, padding and margin is a scale token (4, 8, 12, 16, 24, 32, 48, 64, 96, 128). No odd values.
2. CHECK: space inside each group is at most half the space between groups.
3. CHECK: section padding is consistent within the page type and falls in the ranges in section 1.
4. CHECK: one container width for the page (1120-1280), centered, with 16-48px side padding.
5. CHECK: no text line exceeds 75 characters; lead text under 60; headlines under 20ch per line.
6. CHECK: the squint test shows one dominant element per section and a distinct primary button.
7. CHECK: the grayscale render keeps its hierarchy.
8. CHECK: adjacent hierarchy levels differ by at least 1.5x in size (or a clear weight and tone jump).
9. CHECK: exactly one primary action per view; secondary actions are visibly quieter.
10. CHECK: each section has one left edge shared by heading, lead, body and buttons.
11. CHECK: columns are aligned at the top, with identical gaps measured across the row.
12. CHECK: item counts match column counts; no orphaned last row or lone card.
13. CHECK: the hero has a deliberate composition with no empty half; visual crops are intentional and bleed where appropriate.
14. CHECK: adjacent sections differ in structure; no pattern repeats more than twice consecutively.
15. CHECK: cards are only used for items that need a container; no more than two nesting levels; consistent radius, padding and shadow.
16. CHECK: right-aligned tabular numbers, matching header alignment, consistent row heights in every table.
17. CHECK: form is single column, labels above, field widths match the input, primary button aligned with the fields.
18. CHECK: at 375 everything stacks, text comes before images, no horizontal page scroll, tap targets at least 44px, body at least 16px.
19. CHECK: the footer columns sit on the page grid, with hairline separation and a bottom bar.
20. CHECK: scroll through the page in 25% steps; each view has a focal point, and no step shows a void larger than 160px without content.

---
Receipt code: birch-1402
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
