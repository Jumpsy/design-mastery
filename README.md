# Design Mastery

**An open-source UI design skill for Codex and Claude Code.** Use it to plan, build, and review websites, dashboards, and native apps with rules for typography, interaction, accessibility, and motion.

For web builds, the skill pairs a screenshot review with a Python delivery gate. Native iOS projects get Apple-specific guidance on navigation, Dynamic Type, and VoiceOver. The bundled local 3D renderer creates product illustrations and transparent PNGs.

[Install](#install) · [Before and after](#showcase) · [Skill instructions](SKILL.md) · [Contribute](#contribute)

[![HookRail landing-page redesign showing how a webhook is saved, retried, and delivered](showcase/redesigns/hookrail-after.png)](showcase/redesigns/README.md#hookrail-landing-page)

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

See the [Apple platform guide](references/categories/apple-platforms.md), [web delivery checklist](SKILL.md#04-delivery-gate-hard-stop-no-exceptions-without-telling-the-user), and [3D rendering setup](render3d/README.md).

Start with the [skill rulebook](SKILL.md), browse the [reference library](references/reference-library-notes.md), or read the [app UX and motion rules](references/app-ux-and-motion-rules.md). The reference library includes 86 brand design-token teardowns.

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

## FAQ

**What is Design Mastery?** A free, MIT-licensed design skill for Claude Code and Codex. It gives an AI coding agent a design rulebook, a plan gate, a screenshot review loop and a delivery check, so the UI it builds looks less generic.

**Is it the best AI design skill?** Not proven. I benchmark it blind against plain Claude and publish the results, including losses, in [benchmarks](benchmarks/). It helps most on app and dashboard screens; it is weaker on bold brand and poster work, and it uses more tokens.

**How do I use it with Claude Code?** Clone it into `~/.claude/skills/design-mastery`, then ask Claude to design or review a UI. See [Install](#install).

**Does it work with Codex or other agents?** Yes, Codex is supported. Any agent that reads `SKILL.md`-style skills can use the rules.

**Who made it?** Jacob Hurvitz, an entrepreneur who builds with AI. Not a professional designer; feedback and issues are welcome.

## Contribute

If a rule misses a real defect or a check flags good output, [open an issue](https://github.com/Jumpsy/design-mastery/issues/new) with the rule or surface involved, a minimal example, and what you expected.

The skill can ask to share one general lesson after a task. It shows the exact text and waits for approval before opening a public PR from your GitHub account. The lesson excludes your project and feedback quotes. GitHub displays the submitting account. [How lessons are handled](learnings/CONTRIBUTING.md)

[MIT License](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Security policy](SECURITY.md)
