# DESIGN_RECEIPT.md (copy this file next to the page and fill it in)

Save as `DESIGN_RECEIPT.md` in the same folder as `index.html`. The delivery gate reads it.
Every line must be real. A receipt with invented codes or generic "applied" text is a failed
delivery, and the gate cannot catch a lie the user would catch by looking at the page.

Also required next to the page: `DESIGN_CHECKLIST.md` (generate it with
`python3 -I scripts/checklist.py <index.html>` and fill every line with evidence). The receipt
proves each rule file was read; the checklist proves each individual rule was applied.

## Rule files read

One line per required file. The code is the last line of that file. The "applied" text must
say, in 8 or more words, what you did on THIS page because of that file.

- skill-md: <code> | read this whole SKILL.md to its last line, every time (code is at the very end)
- restraint-and-defect-sweep: <code> | applied: <what you changed or avoided because of it>
- second-gen-slop: <code> | applied: <what you changed or avoided because of it>
- craft-rules: <code> | applied: ...
- taste-rules: <code> | applied: ...
- field-rules: <code> | applied: ...
- layout-rules: <code> | applied: ...
- type-rules: <code> | applied: ...
- polish-rules: <code> | applied: ...
- copy-rules: <code> | applied: ...
- color-and-ui-physiology: <code> | applied: ...
- ambition-rules: <code> | applied: ...
- recipes: <code> | applied: ...
- imagery-rules: <code> | applied: ...   (if the page has any image, illustration or icon art)
- motion-rules: <code> | applied: ...    (if anything moves; paste the motion brief below)
- interaction-bug-patterns: <code> | applied: ...   (if there is any form, menu, toggle or control)
- ai-generated-component-tells: <code> | applied: ...   (if testimonial, chart, table, mockup, canvas)

## Default Test

| Axis | First-instinct answer | What I built instead |
|---|---|---|
| Ground | | |
| Display type | | |
| Accent | | |
| Hero layout | | |
| Section skeleton | | |
| Signature device | | |

Also state: the third-generation defaults you rejected (flat saturated ground, one heavy
grotesque, big-number columns), the business-specific structural idea, and the element that
shows the real subject.

## Motion brief (only if anything moves)

One signature motion idea, where it appears, durations and easing, reduced-motion behavior.

## Compliance walk

One line per rule file group: BAN items checked and the result, CHECK items run and the
result. List every item that failed and what you did about it.

## Not verified

Everything you could not check, or "none". Do not write "none" unless every item above was
actually run.

## Widths checked

State the real widths you loaded and what you looked at: 390, 768 and 1280, with the method
(for example a fixed-width iframe or a headless browser) and `scrollWidth` vs `clientWidth`.

## Visual review

Include the independent reviewer's named defects (or why none could be started) and what you fixed.

Squint test, 3-second test and grayscale test results from the polish rules, what you fixed,
and that you re-screenshotted once after fixing.

## Recipes used

At least 4 distinct recipes from `references/recipes.md`, by number, with where each is used:

- recipe 1: <where on the page and how you adapted it, 6+ words>
- recipe 4: ...

## Impact moments

Name each: the full-bleed or edge-to-edge image, the oversized type moment, the color-contrast
section change, the interaction, and the signature detail that only fits this business.

## Quality review

Scored by an independent reviewer (a fresh subagent that saw only screenshots at 1280 and 390),
using the anchors in `references/ambition-rules.md` section 10. Every score must be 4 or 5.

hierarchy: N
impact: N
polish: N
memorability: N
appropriateness: N

Defects the reviewer found (at least 3, even if the page is strong, and what you fixed):
- <defect, 5+ words>
- <defect>
- <defect>

## Claim audit

List every id from `python3 -I scripts/gate.py --sample <index.html> 25` (a fresh reviewer checked each
against the real page), then:

audited: 25
contradicted: 0

(The final round must have zero contradictions; describe earlier rounds in a sentence.)

## Exceptions (only if a rule was knowingly broken)

- <rule id like craft-rules:B12>: <why the user's brief requires breaking it> (max 3 bullets; the user is told)
