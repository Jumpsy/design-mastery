# Second-generation slop: when "anti-slop" becomes the new default

First-generation slop is the purple gradient, the 3-icon grid, the glass cards. Everyone
now knows those, so models learned to avoid them and converged on a *second* default that
is just as recognizable. A page can pass every item in SKILL.md §2 and still be slop,
because it is the one page every model produces when told "make it premium, not AI."

Observed case (this skill's own test build, a fictional watch repair shop): bone-colored
paper background, high-contrast display serif, one italic word in the accent color in
every heading, oxblood accent, hairline rules, mono numerals, a dotted-leader price
"ledger", a tilted paper ticket, a dark contrast band with big mono stats. Every choice
was defensible. Together they are the 2026 "editorial" template. Nothing on it could
only belong to that business.

## 1. The Default Test (run in the plan gate, before any code)

Write down your first-instinct answer for each axis. That answer is the model default.
For editorial pages, change at least three axes when the brief leaves that many open.
For task-focused pages, retain familiar layouts when they make a workflow easier. Record
a brief reason for each choice. An established brand, platform convention, or accessibility
need can justify keeping an axis.

| Axis | Common model defaults (reject unless the brand forces it) |
|---|---|
| Ground color | cream / bone / paper `#EDE6D8`-ish; near-black `#0A0A0A`; white |
| Display type | high-contrast serif (Fraunces, Playfair, Instrument Serif, Cormorant); or Inter/Geist |
| Accent | terracotta, oxblood, burnt orange, forest green, one electric lime on black |
| Hero layout | giant left-aligned headline bottom-left, small paragraph + button under it, ornament top-right |
| Section skeleton | heading left / list right on a 4+8 split, repeated; full-bleed dark band in the middle |
| Signature device | hairline rules, numbered 01/02/03, mono labels, italic accent word, "ledger" or "ticket" |

**Third-generation defaults (seen in every skill-guided build so far).** When a page escapes
cream and serif, models jump to the opposite pole: one flat saturated ground (yellow, cobalt,
signal red), one heavy grotesque in a single family, a "big number over small label"
column or stat block, a button plus underlined link, and no imagery. Treat these as the
same kind of default and add them to your first-instinct answers. Changing from cream to
yellow does not count as changing the ground axis.

How to change an axis well: do not swap to the next most common option (cream to sage
green is still a default). Derive the change from the business: its materials, its
trade's own printed matter, its physical environment, its customers' real context.

## 2. Second-generation tells (check the built page against these)

Typography and color
- An italic accent word (or phrase) in the accent color in more than one heading. Once on
  a page can be a voice; in every h2 it is a template.
- Display serif + small mono caps labels + grotesque body, all three at once.
- A single warm accent on a cream ground with nothing else in the palette.
- Large mono numerals as "proof" with a small unit next to them.

Layout and structure
- Two consecutive sections with the same grid split.
- Heading in the left third, content in the right two thirds, repeated down the page.
- One obligatory dark band in the middle for "contrast."
- Hairline rule between every row, numbered rows (01, 02, 03), dotted leaders.
- Decorative object used as a metaphor for the business (gears, tickets, ledgers, blueprints)
  that carries no information. If it can be deleted with nothing lost, it is ornament.

Content and copy
- Short declarative fragments as headlines ("Slow work, done on one bench.").
- Sections that sell a *feeling* (slow, honest, crafted, considered) instead of facts.
- Invented but plausible specifics presented as real (prices, timings, quotes). Fine as
  labeled placeholders; slop when they stand in for what the owner should supply.
- Cute footer lines ("Established in the imagination").
- "No X, no Y, no Z" reassurance lists. "Not A, but B" constructions.

Imagery
- No photography of the real work at all, replaced by line-art ornament. For a trade or
  product business the missing photo is the biggest tell, bigger than any font choice.

## 2b. Evidence of the subject (required)

A page for a physical business must show the subject, not only describe it. Before
delivery, point to the element that shows the real thing: a photograph, a drawn or
rendered object, or a data graphic built from the business's own facts. If no real photo
exists, reserve a labeled slot and say the page is incomplete. A data graphic must be
legible on its own: adjacent fills need clear contrast, a marker needs a text label, and
it must still read on the page's own ground color.

## 3. Where distinctiveness actually comes from

Typography and palette alone never make a site distinctive; they are the cheapest layer
and the one models all copy. Distinctiveness comes from, in order:

1. **Real material.** The owner's photos, products, prices, address, hours, process,
   customer words. If none exist, say so and ask, or ship clearly labeled placeholders and
   state the page is incomplete. Never fill the gap with ornament to hide it.
2. **One structural idea unique to the business.** A page organized around how this
   business's customers actually decide (e.g. a price sorted by what is wrong with the
   watch, a before/after sorted by symptom), not around a generic hero/features/CTA order.
3. **One committed visual decision that costs something.** Photography at scale, a
   full-bleed color field, a type size that breaks the container, a layout that is
   asymmetric on purpose. Commit to it across the page.
4. Typography and palette, last.

## 4. Swap test and one-sentence test (run on the built page)

- **Swap test:** replace the business name and the nouns with a different business (a
  bakery, a law firm). If the page still works unchanged, it is a template. Fix by moving
  structure and content toward what only this business has.
- **One-sentence test:** describe the page in one sentence without the words editorial,
  clean, minimal, elegant, premium, warm, or modern. If the sentence would fit a thousand
  other sites, redo the layout idea, not the colors.
- **Rhythm test:** list each section's grid split and background. No two adjacent
  sections may repeat both.
- **Repetition test:** any device (italic accent, rule style, label style) appearing
  more than twice must be justified as the system or removed.

## 5. Verification must include a real narrow viewport

A screenshot at desktop width is not a mobile check. Resizing a browser window may not
change the layout viewport. Before claiming responsive behavior, confirm the real width:
evaluate `document.documentElement.clientWidth` and `window.innerWidth` in the page, or
load the page inside an `<iframe width="390">` on a scratch page, or use headless
Playwright with a 390x844 viewport and screenshot it. If you could not verify mobile, say
"mobile not verified" in the report. Also check for overlaps between decorative
elements and text at every width tested.

## 6. Reporting honesty

When delivering, name the 3 axes you changed from the model default and which tells in
section 2 remain. If you used the cream + serif + accent combination, say it is the
common default and why this brand forced it. Do not describe the result as free of slop;
describe which listed tells were checked and the outcome.

## 7. Worked example and the next default to watch

Same brief (independent watch repair), two builds from this skill:
- v1 (failed the new tests): cream ground, display serif + italic accent word, oxblood,
  hairlines, dotted-leader price ledger, paper ticket, dark stat band, no photo.
- v2 (changed 5 of 6 axes): saturated cobalt ground taken from the bench cloth in a real
  macro photo, brass accent sampled from that photo, one family (Archivo, expanded width,
  no italics), and a structure only this business has: the hero is a symptom picker
  ("It stops overnight") that returns likely cause, work, price and time. Three sections,
  three different layouts. Verified at 390px and 768px in a fixed-width iframe (no overflow),
  contrast computed (all pairs 5.5:1 or higher), interaction clicked and confirmed.

Known remaining risks in v2, reported rather than hidden: heavy expanded grotesk on a
saturated flat color is itself becoming the next common "bold, not AI" default, so do not
treat v2's look as the new answer; the photo is AI-generated and labeled as such, and a
photo of the real bench must replace it. The transferable part is the process (Default
Test, a structure derived from how customers decide, real imagery, swap test), not the
palette.

## 8. Craft floor after distinctiveness (found by blind grading, 2026-12)

Escaping the default look is not enough. The skill-guided plumbing page scored 4/10 for
slop against 8/10 for a plain-prompt page, but both blind graders still named craft
defects that a distinctive concept does not excuse. Check these before delivering:

- **First-screen load:** one dominant element per screen. A huge headline, a dense card and
  a long picker competing in one viewport reads as crowded. Cut or push one below the fold.
- **Navigation for the non-main visitor:** if the hero serves one urgent task, still give
  every other visitor a route (a small nav or a clearly labeled second path). A header with
  only a phone number strands people with a different job.
- **Table and list geometry:** columns sized to content, not spread edge to edge with dead
  space between the label and its value. Keep a row's label and value within one eye span.
- **Unexplained encodings:** if color or shape carries meaning (red square vs blue square),
  explain it on the page or remove it.
- **Sparse columns:** a tall left column with one headline and a gap under it needs a
  purpose; fill it with the thing that matters or collapse the grid.
- **Locale consistency:** currency, spelling and trade terms must agree (a UK trade term
  next to a dollar price is a tell).
- **Evidence of real people:** for family, trade and local businesses, a real photo of the
  van, bench or crew outweighs any typographic decision. If none exists, say the page is
  incomplete rather than substituting ornament.
- **Verify the widths you claim:** 390px and 768px in a fixed-width iframe, and re-render
  after every late fix.

Also note: heavy condensed or expanded sans on one saturated flat color was named by
graders as the next "bold, not AI" default. Treat it as a candidate default in the Default
Test, not as the answer.

---
Receipt code: ember2-9867
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
