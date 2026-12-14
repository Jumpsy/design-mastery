# design-mastery benchmark v2 (fair re-run)

> Human picks (added later): Jacob's own blind picks over the same 15 pairs were skill 8, no skill 7. He picked the skill on tasks 1, 11, 13, 14, 24 and 25, and no skill on 4, 5, 8 and 9. He and the three AI reviewers agreed on only 5 of 15 pairs. The AI-reviewer numbers below are a second, disagreeing signal.


Run 2026-12-14. Pages: build2/<task>/{A,B}/index.html. Screenshots: shots2/. Blind pairs: blind2/ (random 8-hex ids). Mapping: key2.json. Raw reviewer JSON: results2.jsonl. Scoring script: score2.py. Builder prompts: prompts/. Reviewer prompts: rprompts/.

## Changes to the skill (before this run)
Original backed up to SKILL.before.md. Added references/restraint-and-defect-sweep.md (human-designer bar, system-font restraint with Arial Narrow/condensed ban, functional-screen restraint, empty-state and sticky-bar rules, 9-item defect sweep) plus a short section 2.6 and a mandatory load line in 0.3 of SKILL.md (+2.7K). Removed "Arial Narrow" from a font stack in references/type-rules.md. No existing rule weakened.

## Design
- 15 tasks: the 10 from v1 (1,3,4,5,6,7,8,9,11,13) plus 5 new (10 mobile permissions, 12 dark settings, 14 kids brand system, 24 investor slides, 25 IG carousel slide). All fresh builds.
- Arm A: no skill, same instruction as B to screenshot at 1440 and 390 (shoot2.py) and fix defects in ONE fix round. Arm B: updated skill, same one fix round (this round was also its defect sweep). Both: Sonnet subagents, system fonts only. Screenshots taken one browser at a time with a global lock; no horizontal overflow in any final page at either width.
- Both arms had the same verification step, so the v1 confound (A never opened a browser) is removed.
- 3 independent fresh reviewers per pair (45 reviews), each saw only 4 blind images (2 designs x desktop/mobile), no skill, no key; presentation order varied across the 3 reviewers. Scored 1-5 on hierarchy, type, color, layout, polish, plus "would a good human designer ship this" and a winner.
- Unchanged deviations from the full skill (same as v1): B skipped checklist.py, receipt, gate.py, independent reviewer subagents, 5.5 loop. Several B builders reported skimming or grepping some rule files rather than reading all (5B, 11B, 12B). So B is "skill rules + one self-check", not the full gate.

## Result: B (updated skill) did NOT beat A (no skill)
Pair-level (majority of 3 reviewers): **A wins 9, B wins 6** (of 15). Two-sided sign test p = 0.61.
Review-level: **A 26, B 19** (of 45). Sign test p = 0.37 (reviews are not independent within a pair, so the pair-level number is the honest one).
Not significant, and the direction favours A. v1's 7/10 for the skill did not replicate once A got the same screenshot-and-fix loop.

Mean scores over 45 reviews (A / B): hierarchy 4.18 / 4.13, type 4.18 / 3.82, color 4.11 / 3.71, layout 3.91 / 3.73, polish 3.82 / 3.64. Overall 4.04 / 3.81.
"Good human designer would ship it": A 36/45 yes, B 22/45 yes.

| Task | A votes | B votes | A sum (3 reviewers, max 75) | B sum | Winner |
|---|---|---|---|---|---|
| 1 API hero | 3 | 0 | 63 | 54 | A |
| 3 AI voice waitlist | 2 | 1 | 62 | 56 | A |
| 4 Settings panel | 0 | 3 | 54 | 62 | B |
| 5 Empty state | 1 | 2 | 58 | 61 | B |
| 6 B2B onboarding | 1 | 2 | 60 | 57 | B |
| 7 E-commerce dashboard | 2 | 1 | 57 | 55 | A |
| 8 Uptime dashboard | 0 | 3 | 60 | 63 | B |
| 9 Finance dashboard | 0 | 3 | 57 | 63 | B |
| 10 Mobile permissions | 2 | 1 | 62 | 58 | A |
| 11 Mobile checkout | 3 | 0 | 60 | 52 | A |
| 12 Dark settings | 0 | 3 | 51 | 60 | B |
| 13 Brand guidelines | 3 | 0 | 63 | 51 | A |
| 14 Kids brand system | 3 | 0 | 64 | 57 | A |
| 24 Investor slides | 3 | 0 | 69 | 53 | A |
| 25 IG carousel slide | 3 | 0 | 69 | 55 | A |

Note on 24 and 25: the reviewer comments praising the "serif + italic orange" and "serif + mono" designs belong to the A pages. Raw comments and ids are in results2.jsonl; the id-to-arm mapping is key2.json.

## Where B wins and loses
B won the data-heavy and form-like screens (4 settings, 5 empty state, 6 onboarding, 8 uptime, 9 finance, 12 dark settings), all 3-0 or 2-1. Reviewers liked its specific content (consequence copy in the danger zone, pace-tick budget bars, incident-tied lag chart, contrast token panel).
B lost the brand/visual-identity and poster-like work (1, 11, 13, 14, 24, 25: each 3-0 for A) and narrowly 3, 7, 10.

## Remaining failure patterns for B (from reviewer text and builder self-reports)
1. Decorative cropping read as a bug. Oversized wordmarks cropped at the baseline ("halyard" read as "halvard" in 13B; Bramble wordmark clipped in 14B). The builders left the crop in on purpose ("trims the descender"). The defect sweep does not forbid clipping a headline/logo glyph on purpose; it should.
2. Layout alignment slips at the page edge: 1B desktop card runs flush to the right edge with only left corners rounded and does not align with the nav; reviewers called it a clipping mistake.
3. Empty or unbalanced areas remain: large voids under charts (7B, 9B), sidebars that stop short of the page bottom on the desktop full-page capture (7B), sparse hero (1B, 10B). The sweep's 160px void rule was not enough; builders accepted ~125px to ~270px gaps as "intentional".
4. Loud or inconsistent color: saturated orange/mint blocks (3B), orange traction slide with dark-brown bars on orange (24B), four differently coloured sparklines (7B), multicolour icon chips (12 A-arm lost on this, so not B).
5. Generic functional layouts where the reviewer expected a mobile-native pattern: 11B kept Pay in normal flow at the end of a long page and was called generic; A's sticky pay bar won. R2 says "prefer an in-flow button when the page is short", which here cost B the pair. This rule is arguably wrong for checkout where a pinned total/Pay is the convention; it should say "pin it AND reserve bottom padding", not "prefer in-flow".
6. Fix-round discipline: several B builders did not re-view the desktop screenshot after fixing, or did not crop long pages (13B, 14B, 6 mobile). The sweep is mandatory in the text but the single round still ate budget; the known leftovers listed by the builders were not fixed.
7. Rule volume and cost: B builders used about 4x the tokens and time. Some skipped parts of the 0.3 loading list, so rule-compliance was partial.

## What improved vs v1
- No arm shipped horizontal overflow, axis-label collision, or Arial Narrow display faces. The v1 failure types "colliding axis labels", "tan muddy ground", "empty-state demo first" did not recur in the B pages that were judged (8B, 9B, 5B won). The three v1 patterns the update targeted largely went away, but different failures replaced them (items 1-5 above).

## Caveats
- 15 pairs, 3 Sonnet reviewers per pair, all AI. Reviewers are the same model family as builders. Several reviewers judged downscaled full-page images without cropping (they said so for tasks 8, 13, 14), so small-text defects were under-detected for both arms.
- Reviewer scores are compressed (mostly 3-5) and A's mean is above B's mainly on type and color.
- Single run per cell, no repeat for variance. One fix round was applied to both arms.
- The B arm did not run the full delivery gate; results say nothing about gate-passing output.
- Task 6 and similar multi-step flows were judged on step 1 only.
- Not run: tasks 2, 15-23.
- Nothing was posted and GitHub was not touched.
