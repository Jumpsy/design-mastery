# Video-derived design rules: INDEX

Source: design-video auto-captions in a local corpus of public YouTube auto-captions (manifest: lists/manifest.json, 622 videos used, 1976895 words total; ids, titles, channels, word counts, search query). Of 2182 caption files fetched, only 659 had >2KB of text (the rest were empty, mostly from rate limiting), and 37 off-topic titles were dropped; the brief mentioned ~1,403 but only 659 existed on disk.
Process: key-sentence digests -> 5 extraction passes -> cluster by topic with token-overlap merge -> keep rules supported by >=2 videos, or containing concrete numbers, or style-specific NEVERs.

## Files (rules per file)
- accessibility.md: 22
- branding.md: 15
- brutalism.md: 12
- color.md: 23
- components.md: 30
- dark-mode.md: 14
- dashboards.md: 8
- ecommerce-pricing.md: 17
- glassmorphism.md: 38
- icons-illustration.md: 12
- landing-pages.md: 36
- layout-grid.md: 46
- minimalism.md: 6
- mobile.md: 18
- motion.md: 20
- neumorphism.md: 22
- outside-the-box-raw.md: 44
- outside-the-box.md: 17
- process-critique.md: 18
- typography.md: 37

Total rule lines: 455.

## Top channels
- None (67)
- Flux Academy (15)
- Satori Graphics (15)
- Juxtopposed (11)
- The Futur Academy (8)
- Figma (8)
- Coding2GO (7)
- Envato (6)
- Self-Made Web Designer (6)
- Kole Jain (6)
- Brandon Shepherd (6)
- LearnFree (5)
- Mizko (5)
- Jesse Showalter (5)
- uxpeak (5)

## Quality notes
- Captions are YouTube auto-generated: brand names and numbers can be mangled; treat numeric values as starting points, not law.
- Extraction was done from per-video key-sentence digests (not full transcripts); about 40%% of videos initially yielded nothing and were re-digested by windowed excerpts. Medium confidence.
- Merge was automatic (word overlap), so near-duplicates remain and "support N" is a lower bound on agreement, not a precise count. Most rules have support 1-3.
- Dedupe against the skill's existing references was only light; where a video rule overlaps a BAN/CHECK in references/*.md the existing rule wins.
- Style files (neumorphism, glassmorphism, brutalism, minimalism, dark-mode) are only to be loaded when that style is chosen. Neumorphism rules conflict with accessibility contrast: low-contrast edges are never allowed to hurt WCAG; flagged below.

## Known conflicts
- Neumorphism "low-contrast, same-color surface" vs accessibility (WCAG 3:1 for UI component boundaries): accessibility wins; add a visible border or label.
- Glassmorphism "sparing on nav/cards" vs skill BAN "glass and blur as decoration": allowed only as a justified effect over real imagery.
- Brutalist hard offset shadows are fine only in an actual neobrutalist brief (skill BAN 11).
- Video rules advising accent-word highlighting or gradient text conflict with skill bans; the bans win.
