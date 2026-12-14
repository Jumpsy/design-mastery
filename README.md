# Design Mastery

**A design rulebook and review workflow for Codex, Claude Code, and other coding agents.** Use it to plan a visual direction, build an interface, and check the result against explicit rules for layout, typography, accessibility, and motion.

[Install](#install) · [See the work](#showcase) · [Read the rules](SKILL.md) · [Contribute](#contribute)

[![E-commerce dashboard with revenue trends, order totals, and recent activity](showcase/dashboard-ecommerce.png)](benchmarks/outputs_v4_validation/07-dashboard-ecommerce/)

## Install

Install with Git. The web delivery checks use Python 3.

**Codex**

```sh
mkdir -p ~/.agents/skills
git clone https://github.com/Jumpsy/design-mastery.git ~/.agents/skills/design-mastery
```

Start a new Codex session and ask: “Use `$design-mastery` to review this dashboard. Check keyboard navigation, empty states, and visual hierarchy. Show me the issues before editing.”

**Claude Code**

```sh
mkdir -p ~/.claude/skills
git clone https://github.com/Jumpsy/design-mastery.git ~/.claude/skills/design-mastery
```

Start a new Claude Code session and ask: “Use `/design-mastery` to plan an iOS settings screen. Check the Apple platform guidance, Dynamic Type, and VoiceOver before proposing the layout.”

**Other assistants**

Clone the repository or download its ZIP. Point an assistant with file access at [SKILL.md](SKILL.md) and ask it to read the reference files that match your task. In a chat with file uploads, attach the rulebook and the relevant category files. Run the local review scripts yourself if the assistant cannot execute tools. Results depend on the assistant's file access, tools, and ability to follow the workflow.

For a Git install, run `git -C /path/to/design-mastery pull --ff-only` to update. See the [companion guide](COMPANIONS.md) for standalone Claude Code skills.

## How it works

| Stage | What the skill does |
| --- | --- |
| Plan | Chooses a visual direction, checks it for generic patterns, and selects rules for the task. |
| Build | Applies those rules to the layout, type, color, imagery, accessibility, and interaction. |
| Review | Requires a rule checklist and evidence receipt for web builds. The Python delivery gate checks the submitted evidence and runs automated page checks. A screenshot review covers visual judgment. |

For native iOS and iPadOS projects, the skill routes to [Apple platform guidance](references/categories/apple-platforms.md) for navigation, system controls, Dynamic Type, and accessibility. For custom product imagery and 3D illustrations, use the bundled [path-traced renderer](render3d/README.md) to produce local PNGs with transparent backgrounds, materials, and studio lighting.

Start with the [skill rulebook](SKILL.md), browse the [reference library](references/reference-library-notes.md), or read the [app UX and motion rules](references/app-ux-and-motion-rules.md). The reference library includes 86 brand design-token teardowns.

## Showcase

These screenshots were rendered from the repository’s HTML benchmark outputs. Each preview links to its source directory.

| Landing page | Uptime dashboard |
| --- | --- |
| [![Landing page hero](showcase/landing-hero.png)](benchmarks/outputs_v4_validation/01-web-landing-hero/) | [![Uptime dashboard](showcase/dashboard-uptime.png)](benchmarks/outputs_v4_validation/08-dashboard-uptime/) |
| **Pricing page** | **Pitch deck** |
| [![Pricing page and plan comparison](showcase/pricing.png)](benchmarks/outputs_v4_validation/02-web-pricing/) | [![Pitch deck cover](showcase/presentation-pitch.png)](benchmarks/outputs_v4_validation/24-presentation-pitch/) |

See all eight benchmark previews and the Coca-Cola motion study in the [showcase gallery](showcase/README.md).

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

## Contribute

If a rule misses a real defect or a check flags good output, [open an issue](https://github.com/Jumpsy/design-mastery/issues/new) with the rule or surface involved, a minimal example, and what you expected.

The skill can ask to share one general lesson after a task. It shows the exact text and waits for approval before opening a public PR from your GitHub account. The lesson excludes your project and feedback quotes. GitHub displays the submitting account. [How lessons are handled](learnings/CONTRIBUTING.md)

[MIT License](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Security policy](SECURITY.md)
