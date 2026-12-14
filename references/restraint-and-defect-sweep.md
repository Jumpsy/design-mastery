# Restraint, human-designer bar, and pre-delivery defect sweep

Added after a blind benchmark (dm-bench/RESULTS.md) showed three failure patterns. Every rule here is BAN or CHECK and adds to, never replaces, the rest of the rulebook.

## R0. The target: what a good human designer would ship
Reject BOTH failure classes:
- AI-slop tells (section 2, second-gen-slop.md).
- Amateur mistakes: cramped spacing, clashing or too-many fonts, low contrast, misaligned edges, clipped or overlapping text, awkward empty areas, noisy decoration.
Before delivery, answer honestly: "Would a good human designer ship this exact screen?" If any item above is visible, fix it. A plain, well-spaced, legible page beats a loud flawed one.

## R1. System-font restraint (BAN/CHECK)
When only system fonts are available (no webfont files, no network, no user-supplied font):
- BAN ultra-condensed or "poster" display looks faked from system fonts. BAN `Arial Narrow`, `Impact`, `Haettenschweiler`, `Helvetica Neue Condensed` and any font-stretch/transform hack (scaleX, negative letter-spacing beyond -0.03em) as the display face or as a fallback in a display stack.
- Use one proven stack and get hierarchy from SCALE and WEIGHT contrast: e.g. `-apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif` for UI; `Georgia, "Times New Roman", serif` or `"Iowan Old Style", Palatino, Georgia, serif` for a serif voice; `ui-monospace, "SF Mono", Menlo, Consolas, monospace` for data/code.
- Max two families. Headline at 2.5x to 4x body, weight 600-800, line-height 1.05-1.15, letter-spacing -0.01em to -0.025em. Body 16-18px, line-height 1.5-1.65.
- Loud signature choices (saturated red + heavy condensed type, tan/cardboard grounds, huge all-caps stacks) degrade without real display fonts. Without the real font, drop the loud move and carry the identity with ONE accent color, a confident scale step, and spacing. Do not fall back to the "default" version of a signature (flat saturated red + heavy sans is itself a default).
- Ground colors: keep text/ground contrast at or above 4.5:1 for body and 3:1 for large text. A saturated mid-tone ground (tan, mustard, cardboard) needs a measured contrast check, otherwise use a near-white or near-black ground.

## R2. Functional screens: legibility and restraint first (CHECK)
Applies to checkout, short forms, settings, onboarding steps, empty states, login, confirmations, and any screen whose job is a task rather than persuasion.
- The ambition/impact-moment/recipe pressure is capped: use at most 2-3 recipes and ONE accent move. Do not add composition the task does not need.
- Priority order: clear task, readable type, obvious primary action, adequate spacing, then personality.
- Empty-state demos must not be the first thing seen. A product proof panel (terminal, preview, dashboard sample) opens in a populated, successful state with realistic data; "No items yet" is a secondary state reachable by interaction, not the opening frame. (A page whose task IS the empty state, e.g. an empty-state design, shows it but with a clear message, one action, and no dead area.)
- Sticky/fixed bars (pay bar, cookie bar, nav, CTA) must never cover content on mobile: reserve space with matching bottom padding (bar height + safe area), verify by scrolling to the end at 390px, and on short pages still pin the pay bar and reserve bottom padding so content never sits under it. In a full-page screenshot a fixed bar must not sit over rows.
- Keep mobile tap targets at least 44px, one column, no horizontal scroll (document.scrollWidth <= 390).

## R3. Mandatory pre-delivery defect sweep (BAN to skip)
Run after the last edit and BEFORE the final screenshot is accepted. Screenshot at 1440 and 390 (full page), look at every region (zoom or crop long pages), then check each item. Fix, re-screenshot, and re-check. A defect you saw and did not fix must be listed in the final message.
1. Horizontal overflow: `document.documentElement.scrollWidth <= innerWidth` at 390 and 1440.
2. Chart axes: tick/axis labels never collide with each other or the data ("12:00Now"); thin labels (show every Nth, shorten, rotate or move the last label). The last label stays inside the plot box. Legends do not overlap the plot.
3. Tables and grids: left and right edges align with the surrounding grid; the table spans the full column; column headers align with their cell text (numbers right-aligned); no row stops short of the container.
4. Clipped or overlapping text: captions, pills, badges, chips, tile labels, footer text, buttons. No text touching or crossing a container edge, no stray pill overlapping another element, no ellipsis on text that must be read.
5. Fixed/sticky elements cover nothing (see R2).
6. Spacing: no cramped clusters (less than 8px between related lines, less than 16px padding in cards), no accidental huge voids (blocks of empty space more than about 160px on a content page) unless intentional.
7. Contrast: body text >= 4.5:1, secondary text >= 4.5:1 (not pale grey), text on images/colored grounds checked.
8. Type: at most 2 families, no clashing pairings, no condensed fallback, headings not cramped (line-height >= 1.05, no touching lines).
9. Both viewports show the same content hierarchy; mobile is composed, not just squeezed.
Optional quick script check (Playwright): for each element, flag `el.scrollWidth > el.clientWidth` with overflow visible/hidden, and any element whose bounding box right edge exceeds the viewport width.

Receipt code: sweep-3946
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
