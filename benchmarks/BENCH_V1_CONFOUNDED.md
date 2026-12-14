# design-mastery benchmark results

Run 2026-12-14. 10 of the 25 frozen tasks in BENCHMARK_TASKS.md: 1, 3, 4, 5, 6, 7, 8, 9, 11, 13
(2 web, 3 product UI, 3 dashboards, 1 mobile-first checkout page, 1 brand sheet). Each built twice as one
self-contained index.html by a fresh Sonnet subagent.
Pages: build/<task>/{A,B}/index.html. Screenshots: shots/<task>/. Blind pairs: blind/<task>/. Mapping: key.json (A and B are defined below; the reviewers never saw it).

## Arms
- A (no skill): plain brief + "make it as good as you can", no browser, no skill, told not to read ~/.agents or ~/.claude/skills. Builders never viewed their own page.
- B (design-mastery): read SKILL.md and 16-21 rule/reference files (section 0.3 loading), plan gate and Default Test, built from recipes, then one screenshot-fix-rescreenshot round with shoot.py.
- Skipped for B (too slow, disclosed): scripts/checklist.py (500+ line checklist), DESIGN_RECEIPT.md, scripts/gate.py, claim audit, independent visual and quality reviewer subagents, section 5.5 convergence loop, update.sh/learn.sh. So B is "skill rules + one self-check", NOT the full delivery gate. The skill's own HARD STOP says that work is not delivered; this bench measures the rule-reading portion only.
- Both arms: system fonts only, no network assets, same viewport screenshots (Chrome via Playwright, 1440x900 and 390x844, full page, one browser at a time).

## Scoring
One fresh reviewer per task saw only the 4 blind images (two designs x desktop/mobile), no skill, no key. Scores 1-5 on hierarchy, type, color, layout, polish, plus a winner. Raw reviewer output is in score.py unedited; nothing was re-scored or re-run. n=1 reviewer per pair, so noise is large.

## Per task (sum of 5 axes, max 25)
| Task | A (no skill) | B (skill) | Winner |
|---|---|---|---|
| 1 API webhooks hero | 20 | 16 | A |
| 3 AI voice waitlist | 15 | 18 | B |
| 4 Settings panel | 14 | 20 | B |
| 5 Empty state | 16 | 20 | B |
| 6 B2B onboarding | 20 | 18 | A |
| 7 E-commerce dashboard | 14 | 22 | B |
| 8 Uptime dashboard | 19 | 20 | B |
| 9 Finance dashboard | 16 | 21 | B |
| 11 Mobile checkout | 20 | 17 | A |
| 13 Brand guidelines | 19 | 20 | B |

**Win rate: B (skill) 7 of 10, A 3 of 10. No ties.**

Mean per axis (A / B): hierarchy 3.7 / 4.5, type 3.5 / 3.9, color 3.6 / 3.6, layout 3.5 / 3.8, polish 3.0 / 3.4. Overall 3.46 / 3.84.
Skill helps most on hierarchy; color is a dead tie; polish is lowest for both.

## Caveats, read before believing the 7/10
1. Confound: B ran a screenshot-and-fix loop, A never opened a browser. Three A pages had mobile horizontal overflow (task 1: 405px, task 4: 590px, task 7: 842px) that no B page had in the final shots. Part of the "skill" win is just "looked at it once". This bench cannot separate skill rules from verification. A cleaner design would give A the same screenshot loop.
2. B used about 4x the tokens (about 280k vs about 60k per build) and 4-6 minutes vs under 1 minute.
3. 10 pairs, one Sonnet reviewer each, AI reviewers judging screenshots. A 7/3 split is not statistically significant (p about 0.17 two-sided sign test).
4. Onboarding (6) shows only step 1 for both arms; interaction and states were not judged.
5. A builders were told not to use skills, but I could not technically prevent global skill auto-loading; their self-reports show 1 tool call each, so none was used.

## Where the skill loses, and why
Losses: task 1 (hero), 6 (onboarding), 11 (mobile checkout). Near-losses: 8 (one point), 13 (one point).

1. Heavy "signature" choices that read as loud or muddy. B1 used an ultra-condensed display face (reviewer: cramped in section headings), B6 used a saturated tan/cardboard ground (reviewer: muddy; builder had to use Arial Narrow as display face under the system-fonts constraint and noted the skill bans it), B13's own builder noted flat saturated red plus heavy condensed type is a default the skill itself warns about. The skill pushes bold scale and color moves; without real webfonts available the bold move degrades to a system-font approximation.
2. Spectacle over function on small or product screens. B1's hero demo panel opens as an empty state ("No attempts yet", big dead area), which hides the product proof. B11 put a sticky pay bar over delivery and order-summary content (reviewer: covers rows; builder dismissed it as a full-page-capture artifact). The skill's ambition pressure (recipes, impact moments, 5-7 recipes) adds composition that a simple screen does not need; A's plainer, more conventional pages won exactly where the task was small (mobile checkout, 3-step form).
3. Known defects left unfixed because of the one-fix-round cap. B8 shipped colliding axis labels ("12:00Now 14:20") that the builder knew about but could not fix; B7 left a table that stops short of the grid edge; B13 left a stray overlapping pill, clipped tile captions and a footer text collision. Rule-compliance fixes (removing a banned eyebrow, changing a font token) often ate the single fix budget instead of visible layout defects. The rule volume (16-21 files) also left B with less working context per build.

Also seen but not top-3: B pages are 1.7x larger and noticeably more verbose; long pages (13: 8018px vs 4213px) carry large empty areas.

## Not run
Full gate (checklist.py, receipt, gate.py, independent quality review at 4+ on all axes), tasks 2, 10, 12, 14-25 (mobile frames, branding, logos, posters, packaging, decks), a no-skill arm with the same screenshot loop, repeat runs for variance.
