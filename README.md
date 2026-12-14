<div align="center">

<img src="docs/media/hero.gif" alt="Slopless hero banner. On a dark ground a default AI landing page (purple-to-blue gradient, centered 'Supercharge your workflow', three identical cards) is annotated in red: gradient, same grid split, generic copy, no product shown, verdict slop. A scan line wipes it away and a fixed version (neutral ground, one accent, left-aligned specific headline, a readable webhook trace) is annotated in green, verdict slopless. It ends on the word Slopless and the line no AI slop UI." width="100%">

<sub>An audit pass: the default (slop), then the fixed version. The demo UI is fictional and made for this README. <a href="#the-glow-up">Real benchmark outputs are below</a>, including where I preferred plain.</sub>

<br>

# Slopless

**No AI slop UI.**

An agent skill that makes Claude Code and Codex build interfaces that look decided instead of defaulted, then checks them with a screenshot review and a delivery script instead of taking the agent's word for it.

<br>

[![Agent skill](https://img.shields.io/badge/agent%20skill-SKILL.md-111111?style=flat-square)](SKILL.md)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-supported-D97706?style=flat-square)](#install)
[![Codex](https://img.shields.io/badge/Codex-supported-111111?style=flat-square)](#install)
[![Python 3](https://img.shields.io/badge/delivery%20gate-Python%203-3776AB?style=flat-square&logo=python&logoColor=white)](#the-delivery-gate)
[![Rules](https://img.shields.io/badge/rules%20from%20video-438-F59E0B?style=flat-square)](#where-the-rules-come-from)
[![Benchmark](https://img.shields.io/badge/blind%20picks-8%20vs%207%20(near%20tie)-orange?style=flat-square)](#honest-benchmark)
[![Status](https://img.shields.io/badge/status-early%20release-orange?style=flat-square)](#early-release-and-known-limits)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

[The scale](#the-scale) &nbsp;&middot;&nbsp; [The glow-up](#the-glow-up) &nbsp;&middot;&nbsp; [Why your AI UI is mid](#why-your-ai-ui-is-mid) &nbsp;&middot;&nbsp; [Where the rules come from](#where-the-rules-come-from) &nbsp;&middot;&nbsp; [Taste quiz](#taste-quiz) &nbsp;&middot;&nbsp; [Delivery gate](#the-delivery-gate) &nbsp;&middot;&nbsp; [Install](#install) &nbsp;&middot;&nbsp; [Toolbox](#toolbox) &nbsp;&middot;&nbsp; [Known limits](#early-release-and-known-limits) &nbsp;&middot;&nbsp; [FAQ](#faq)

</div>

<br>

Your AI interface is probably mid. Not broken, not ugly, just undecided: a purple gradient, a centered headline, three identical feature cards, copy that would fit any product. **Slopless** is a free, MIT-licensed skill for Claude Code and Codex that gives the agent a design rulebook, a plan gate that asks "is this just the default?", a screenshot review loop, and a Python delivery gate that checks the receipt and lints the page. For native iOS it adds Apple-specific guidance (navigation, Dynamic Type, VoiceOver). A bundled local 3D renderer makes product illustrations and transparent PNGs.

I am an entrepreneur who builds with AI, not a professional designer. So this README says what was measured and what was not, and it includes the benchmark where the skill did not beat plain Claude.

## The scale

| Rating | What it looks like on screen |
|---|---|
| **Slop** | The default stack: gradient hero, centered everything, identical icon cards, generic copy, no real product shown, overflow on mobile |
| **Mid** | Clean and competent, and nobody decided anything: neutral card grid, safe type, the same split in every section |
| **Slopless** | A visible point of view, specific content, proof of the product on screen, checked at desktop and phone widths, and a delivery gate that passes |

The skill's job is to move an interface one notch right and to say which notch it landed on. It does not promise a pro designer's result, and my own blind picks were a near tie against plain Claude; see the [benchmark](#honest-benchmark).

## The glow-up

Same brief, built twice by an AI agent: once **without** the skill, once **with** it. Both arms got the same instruction to screenshot and fix their page in one round. Left is without, right is with. These are real outputs from the [fair re-run benchmark](benchmarks/BENCH_V2_FAIR_RERUN.md): fictional products, sample data. Taste is subjective, so the captions say whose pick each one is.

**Where I picked the skill: brand guidelines.**

![Brand guidelines, without the skill (left, Tidewell, serif wordmark on cream) and with Slopless (right, Halyard, oversized wordmark on navy with a ring mark)](docs/media/compare-brand-guidelines.png)

**Where I picked the skill: investor slides.**

![Investor slides, without the skill (left, serif headline with an orange number and a bar chart) and with Slopless (right, heavy sans headline on a dark green card)](docs/media/compare-investor-slides.png)

**Where I picked the skill: Instagram carousel slide.**

![Instagram carousel slide, without the skill (left, serif and italic orange on cream) and with Slopless (right, heavy white sans on deep purple with a giant euro sign)](docs/media/compare-ig-carousel.png)

I picked the skill version on all six brand, poster and slide tasks (API hero, mobile checkout, brand guidelines, kids brand system, investor slides, IG carousel). Three AI reviewers per pair picked the plain version on each of those six, 3 to 0.

### Where I preferred plain

**Uptime dashboard.** I picked the no-skill version here, and also on the settings panel, the empty state and the finance dashboard. The three AI reviewers preferred the skill on the uptime pair, 3 to 0.

![Uptime dashboard, without the skill (left, dark status page with a dense services list) and with Slopless (right, light page with a plain-language incident panel and a lag chart)](docs/media/compare-uptime-dashboard.png)

So the skill's best case depends on who is judging: I liked it on brand and poster work and not on app screens, the AI reviewers liked the reverse.

## Why your AI UI is mid

Most AI interfaces fail in recognisable ways. These are the tells the rulebook targets (see [second-generation slop](references/second-gen-slop.md) and [AI component tells](references/ai-generated-component-tells.md)), and what catches each one.

| The tell | What it looks like | Caught by |
|---|---|---|
| **The default look** | Purple-to-blue gradient, glass cards, gradient headline word | Plan-gate Default Test, [`second-gen-slop.md`](references/second-gen-slop.md) |
| **Same grid split everywhere** | Heading left, content right, repeated down the page; one forced dark band | Built-page review against the tell list |
| **Three identical cards** | Icon, one word, one line, times three | Rulebook BAN items, screenshot review |
| **Generic copy** | "Supercharge your workflow", feeling words with no facts, "No X, no Y, no Z" lists | [`copy-rules.md`](references/copy-rules.md), swap test and one-sentence test |
| **Missing proof** | No product shown, or the demo opens as an empty state | Evidence-of-the-subject rule, screenshot review |
| **Mobile overflow** | Horizontal scroll at 390 px, colliding labels | Narrow-viewport check, defect sweep ([`restraint-and-defect-sweep.md`](references/restraint-and-defect-sweep.md)) |
| **Small page-level mistakes** | Em dashes, emoji used as icons, missing alt text or `lang`, more than one `h1` | `scripts/gate.py` lints these mechanically |
| **"It looks great" with no evidence** | The agent says it checked | Receipt, checklist with quoted code, claim audit, in `gate.py` |

The lint is a lead, not a verdict. It cannot judge taste, and a pass does not mean the design is good.

## Where the rules come from

Most design skills are a list of opinions. Part of this one started from a pile of videos.

- **622 YouTube design videos** were distilled into **438 if/then rules across 19 topics** (type, color, layout, components, mobile, motion, accessibility, landing pages, dashboards, dark mode and more). Rules needed support from at least two videos, or a concrete number, or a style-specific NEVER. Captions were auto-generated, so numbers are starting points, not law; the extraction notes say medium confidence.
- **86 brand design-token teardowns** sit in the reference library.
- **46 BAN and CHECK rules** cover app UX and motion.
- A **taste quiz** measures what you like (next section).

None of that is proof the output is better. The benchmark is.

## Taste quiz

On first use the skill asks you to rate real websites and cropped UI parts: Love, Like, Meh or Hate, with 10, 20, 100 or 200 items (about 2 to 30 minutes, stop whenever). A local script then measures the sites you loved and hated in headless Chrome and writes your design tokens (palette, type scale, radii, spacing, borders, motion) and an `avoid` line to `~/.slopless/taste.md`. The skill designs from that file.

![The taste rating page with a card, a Love, Like, Meh, Hate row and a progress bar. Placeholder wireframes stand in for the real site screenshots.](docs/media/taste-quiz.png)

<sub>The image uses placeholder wireframes. The real quiz screenshots live sites on your own machine and caches them locally; no third-party screenshots are shipped in this repository and nothing is uploaded. <a href="references/taste-quiz.md">How the quiz works</a></sub>

## The delivery gate

For web builds the skill will not call a page done until this passes:

```sh
python3 -I scripts/gate.py path/to/index.html
```

The gate looks for a `DESIGN_RECEIPT.md` and a checklist next to the page, checks that the required rule files were actually read, verifies that cited evidence snippets exist in the page, runs the mechanical page lints, and exits 1 on any failure. A screenshot review at desktop and phone widths covers what a script cannot judge. Honest caveat: in the benchmark below, the skill arm skipped the full gate, so the benchmark says nothing about gate-passing output.

## Honest benchmark

The first run said the skill won 7 of 10 pairs by AI reviewers. That did not hold up: the no-skill arm never opened a browser, so part of the win was just "looked at it once" ([v1 notes](benchmarks/BENCH_V1_CONFOUNDED.md)). The fair re-run gave both arms the same screenshot-and-fix loop and was judged two ways: by me (blind, one person) and by three AI reviewers per pair (blind, no skill, no key).

| Fair re-run (v2), 15 tasks | My blind picks | 3 AI reviewers per pair |
|---|---|---|
| Skill vs no skill | **Skill 8, no skill 7** (a near tie) | Skill 6, no skill 9 (sign test p = 0.61) |
| Where the skill won | All six brand, poster and slide tasks | Data-heavy and form-like screens: settings, empty state, onboarding, uptime, finance, dark settings |
| Where plain won | App screens: settings, empty state, uptime, finance | Brand, poster and deck work, an API hero and mobile checkout (six pairs, 0 to 3) |

My picks and the reviewers' agreed on only 5 of the 15 pairs, and on the app-screen versus brand split they point in opposite directions. Taste is subjective, one person is one data point, and AI reviewers are the same model family as the builders. The honest read: on this evidence the skill is not clearly better than plain Claude, it costs about 4x the tokens and time per build, and which kind of work it helps depends on who you ask. In the AI reviews, "a good human designer would ship it" was 22 of 45 for the skill and 36 of 45 for plain.

The skill arm did not run the full delivery gate, so none of this says anything about gate-passing output. Full tables, failure patterns and caveats: [benchmarks/BENCH_V2_FAIR_RERUN.md](benchmarks/BENCH_V2_FAIR_RERUN.md).

## Install

Install with Git. The web delivery checks use Python 3.

**Codex**

```sh
mkdir -p ~/.agents/skills
git clone https://github.com/Jumpsy/slopless.git ~/.agents/skills/slopless
```

Start a new Codex session and ask: “Use `$slopless` to review this dashboard. Check keyboard navigation, empty states, and visual hierarchy. Show me the issues before editing.”

**Claude Code**

```sh
mkdir -p ~/.claude/skills
git clone https://github.com/Jumpsy/slopless.git ~/.claude/skills/slopless
```

Start a new Claude Code session and ask: “Use `/slopless` to plan an iOS settings screen. Check the Apple platform guidance, Dynamic Type, and VoiceOver before proposing the layout.”

**Other assistants**

Clone the repository or download its ZIP. Point an assistant with file access at [SKILL.md](SKILL.md) and ask it to read the reference files that match your task. In a chat with file uploads, attach the rulebook and the relevant category files. Run the local review scripts yourself if the assistant cannot execute tools. Results depend on the assistant's file access, tools, and ability to follow the workflow.

For a Git install, run `git -C /path/to/slopless pull --ff-only` to update. See the [companion guide](COMPANIONS.md) for standalone Claude Code skills.

## Toolbox

| Piece | What it is |
| --- | --- |
| [`SKILL.md`](SKILL.md) | The rulebook and workflow the agent follows: taste quiz, plan gate, build, review, gate |
| `scripts/gate.py`, `scripts/checklist.py` | Delivery gate and rule checklist generator |
| `scripts/build_taste_quiz.py`, `serve_taste_quiz.py`, `analyze_taste.py` | Taste quiz builder, local server and the analyzer that turns ratings into design tokens |
| [`references/`](references/) | Rule files, recipes, visual directions, brand token teardowns |
| [`render3d/`](render3d/README.md) | Local 3D renderer for product illustrations and transparent PNGs |
| [`references/categories/apple-platforms.md`](references/categories/apple-platforms.md) | iOS guidance: navigation, Dynamic Type, VoiceOver |
| [`companion-skills/`](COMPANIONS.md) | Bundled standalone skills with their licences |

## Showcase

Two benchmark pages were redesigned around the questions a visitor needs answered first. The examples use fictional products and illustrative data.

| HookRail landing page | Kestrel Engine pricing |
| --- | --- |
| [![HookRail redesign with an example webhook delivery trace](showcase/redesigns/hookrail-after.png)](showcase/redesigns/README.md#hookrail-landing-page) | [![Kestrel Engine redesign with aligned prices and a billing selector](showcase/redesigns/kestrel-after.png)](showcase/redesigns/README.md#kestrel-engine-pricing) |
| [Before and after](showcase/redesigns/README.md#hookrail-landing-page) | [Before and after](showcase/redesigns/README.md#kestrel-engine-pricing) |

For more examples, see the [showcase gallery](showcase/README.md).

## Explore the repository

| If you want to… | Start here |
| --- | --- |
| Choose or combine a visual style | [Visual directions guide](references/visual-directions.md) |
| Understand the workflow | [Skill rulebook](SKILL.md) and [reference library](references/reference-library-notes.md) |
| See what the benchmark measures | [Benchmark tasks](BENCHMARK_TASKS.md) and [validation outputs](benchmarks/outputs_v4_validation/) |
| Research new design rules | [Design video research workflow](references/design-video-research.md) |
| Browse the bundled skills | [Companion guide](COMPANIONS.md) |
| Run the review checks | [Delivery gate instructions in §0.4](SKILL.md) |
| Learn how community lessons work | [Submission guide](learnings/CONTRIBUTING.md) |

## Early release and known limits

- **Not proven better than plain Claude.** My blind picks were 8 to 7 for the skill (a near tie) and the AI reviewers' were 6 to 9 against it, and it uses about 4x the tokens.
- **Judges disagree.** I preferred the skill on brand and poster work and plain on app screens; the AI reviewers preferred the opposite.
- **Benchmark limits:** one human rater, AI reviewers of the same model family, one run per cell, 15 of 25 frozen tasks, and the skill arm did not run the full delivery gate.
- **The gate checks evidence, not taste.** A pass means the checkable rules hold and the receipt is complete.
- **Taste quiz needs Chrome and Pillow** for the full version; there is a manual fallback.
- **Results depend on the agent** following the workflow and having file and tool access.

## Ethics and credits

- All demo content in this README is own-made and fictional. The taste quiz ships no third-party screenshots; it captures live sites on your machine for your own use.
- The rules draw on public design videos (auto-captions, distilled into rules, not copied). Bundled companion skills keep their licences: see [COMPANIONS.md](COMPANIONS.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
- The structure of this README was inspired by [motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing).

## FAQ

**What is Slopless?** A free, MIT-licensed design skill for Claude Code and Codex. It gives an AI coding agent a design rulebook, a plan gate, a screenshot review loop and a delivery check, so the UI it builds looks less generic.

**Is it the best AI design skill?** Not proven. I benchmark it blind against plain Claude and publish the results in [benchmarks](benchmarks/). My own blind picks were 8 to 7 for the skill, a near tie: I preferred it on brand, poster and slide work and plain Claude on app screens. Three AI reviewers per pair leaned the opposite way, and taste is subjective. It also uses about 4x the tokens.

**How do I use it with Claude Code?** Clone it into `~/.claude/skills/slopless`, then ask Claude to design or review a UI. See [Install](#install).

**Does it work with Codex or other agents?** Yes, Codex is supported. Any agent that reads `SKILL.md`-style skills can use the rules.

**Who made it?** Jacob Hurvitz, an entrepreneur who builds with AI. Not a professional designer; feedback and issues are welcome.

## Contribute

If a rule misses a real defect or a check flags good output, [open an issue](https://github.com/Jumpsy/slopless/issues/new) with the rule or surface involved, a minimal example, and what you expected.

The skill can ask to share one general lesson after a task. It shows the exact text and waits for approval before opening a public PR from your GitHub account. The lesson excludes your project and feedback quotes. GitHub displays the submitting account. [How lessons are handled](learnings/CONTRIBUTING.md)

[MIT License](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Security policy](SECURITY.md)
