# Taste quiz (first run for every user)

Slopless designs to the USER'S taste, so it asks first. Two modes, both built from REAL websites
(real screenshots, no generated art):

- **Rate mode (default, recommended 200)**: a scrolling page of real full-page screenshots AND cropped UI
  components (hero, navigation bar, content section, lower section). The user rates each Love / Like /
  Meh / Hate. More items = a sharper profile.
- **Pair mode (legacy)**: 23 this-or-that pairs (`python3 scripts/build_taste_quiz.py`, unchanged).

After rating, `scripts/analyze_taste.py` opens the loved and hated sites live in headless Chrome and
MEASURES them (fonts, sizes, scale, colors, contrast, radii, borders, shadows, spacing, container width,
buttons, imagery, motion). The result is saved to `~/.slopless/taste.md`: the axis profile, a
"Why (measured)" section (loved vs hated), and concrete design tokens.

## Built locally, never shipped
The repo ships NO third-party screenshots. It ships only the curated list
(`references/taste-quiz-sites.json`: URLs, names, 20-axis tags and the 23 pairs, no images) and one
script. On first run the script screenshots the live URLs on the user's own machine and assembles
one self-contained page:

```
python3 scripts/build_taste_quiz.py          # writes ~/.slopless/taste-quiz.html
```

- Needs Chrome/Chromium (`--chrome PATH` to override) and Pillow (falls back to macOS `sips`).
- Shoots one site at a time, 1440x900 headless, cached in `~/.slopless/quiz-shots`
  (reruns are instant). Sites that block or fail are dropped, and a pair that loses a site is skipped;
  it never tries to get around bot checks. Takes a few minutes; run it once.
- Never commit, publish or redistribute the cache or the built page: they contain third-party screenshots.
- Pair-mode scoring: a pick votes for the chosen site's tag on that pair's declared axes (only where the two
  sites' tags differ); per axis the majority wins, `either` on a tie or no votes. "Both fine" adds no votes.
- Imagery is a 4-way axis: `photo`, `illustration`, `3d` (3D renders / CGI objects), `abstract`
  (gradient or mesh art), or `either`. Three of the pairs put 3d against photo, illustration and abstract;
  a pick votes for the chosen site's imagery style, and the profile line stays `- imagery: <value>`.
  Sites with no hero imagery carry no imagery tag and never vote on it.
- Fallback: if Chrome is missing or the build fails, use the old generated-mockup quiz,
  `references/taste-quiz.html` (kept unchanged).

## When to run it
- Every time, before the first design task of a session: ask "new quiz / use my saved taste / skip" and never start it silently.
- Again when the user says "retake the quiz", "my taste changed", or "redo my taste".
- Never block urgent work: if the user says "skip the quiz", use the defaults and say so.

## How (agent steps)
1. ASK: "How many things can I give you to rate: 10, 20, 100 or 200? (about 2 / 4 / 15 / 30 min; 200 gives
   the best result and is recommended)". Default to 200 if they have no preference. They can stop early
   with "Finish now", and can keep going with "+50 more" batches afterwards.
2. RUN the local server (no copy/paste, ratings come straight back). Start it in the BACKGROUND:
   `python3 scripts/serve_taste_quiz.py --count N` (builds the page if needed, opens the browser, prints
   `SERVING http://127.0.0.1:PORT/`). First build shoots the sites once (cached in
   `~/.slopless/quiz-shots`): roughly 1 min for 10, 2 min for 20, 8 to 10 min for 200 (2 Chrome at a
   time); later runs are instant. Tell the user the URL.
3. MONITOR (mandatory, so you resume by yourself): start a background watcher with the Monitor tool:
   `python3 scripts/watch_taste_quiz.py --idle 15 --max 120`
   Each output line is an event: `PROGRESS n of m rated` (report it to the user in one short line),
   `FINISHED rating ...` (analysis running), `DONE rated=N taste=PATH` (resume here), or a fallback:
   `IDLE` (no new rating for 15 min), `MAX` (120 min), `GONE` (server died), `ERROR`. On IDLE/MAX with
   some ratings saved, ask once whether to continue; to use what exists, run
   `python3 scripts/analyze_taste.py` (reads `~/.slopless/ratings.json`). Never poll in a sleep loop.
4. On DONE: read `~/.slopless/taste.md`, confirm in one sentence what you learned (axes + two or
   three measured facts), and from then on design from it (below). The server stops itself ~1 min after analysis.
5. FALLBACKS: no Chrome or no Pillow means the build fails. Then publish the static page as a private
   artifact (`python3 scripts/build_taste_quiz.py --mode rate --count N`, publish the html with
   `publish_files`, `claude:search` meta already inside); the user pastes the profile back and you save it
   verbatim to `~/.slopless/taste.md` (no measured section; run `analyze_taste.py --ratings` on a
   downloaded results file if they send one). The old pair quiz and `references/taste-quiz.html` still work.
   The built page embeds third-party screenshots: never commit, publish or share it
   if the user has not asked; the artifact fallback is private and for their own use only.

## Scoring (rate mode)
Each item informs the axes its kind can show (hero: type, color, imagery, scale...; nav bar: nav, buttons,
corners...; section: grid, edges, density...; full page: everything tagged). Love +2, Like +1, Meh 0,
Hate -2, added to each tag's score on those axes (a hate also gives half credit to the opposite value on
two-value axes). Per axis the top value wins only if its score and its lead over the runner-up are both
at least `clamp(round(rated/15), 1, 3)`, otherwise `either`. The sampler guarantees every axis is covered
even at 10 items (greedy coverage of every axis value, per-site caps, kind quotas 30% full page, 22% hero,
20% section, 15% lower, 13% nav). Output also lists ranked loved/hated tags and notable examples.
Components are fixed crops of one tall 1440x2700 screenshot per site, not DOM-targeted element shots.

## Measured analysis (`scripts/analyze_taste.py`)
Probes up to 40 rated sites (strongest signal first, meh skipped), one Chrome at a time, cached 30 days in
`~/.slopless/facts/`. No dependencies beyond Chrome (stdlib CDP client). `--url U ...` prints raw facts.
It writes `taste.md` = axis profile + `## Why (measured)` + `## Design tokens` + a `TOKENS: {json}` line.

## How to use the profile on every design task
- If `taste.md` has a `## Design tokens` section, USE THOSE VALUES for every open choice: palette
  (background, text, surfaces, accent), display/body fonts (or the closest available), type scale and
  h1/body sizes, button and card radii, spacing base and section padding, max width, border and shadow
  policy, motion level. Also obey its `avoid` line. Say in the plan which tokens you applied.
- Treat each answer as a default style choice: type voice, palette temperature, density, corners,
  depth, imagery, scale, texture, copy tone, overall attitude.
- `either` means no preference: choose what fits the brief.
- The profile NEVER overrides contrast and accessibility rules, the anti-slop rules, the plan gate,
  or the delivery gate. If a taste choice conflicts with the brief or a hard rule, follow the rule,
  keep as much of the taste as fits, and note the conflict in the plan.
- When the brief clearly asks for something else (a brand's existing style, a screenshot to match),
  the brief wins; use taste only for the open choices.
- Mention in the plan which taste answers you applied.
