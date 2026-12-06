<div align="center">

# Skill Tree

**One capable AI agent, plus a tree of skills it loads only when it needs them.**

[![CI](https://github.com/NetworkNerd1337/Skill-Tree/actions/workflows/ci.yml/badge.svg)](https://github.com/NetworkNerd1337/Skill-Tree/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Wiki](https://img.shields.io/badge/docs-wiki-03a9f4.svg)](https://github.com/NetworkNerd1337/Skill-Tree/wiki)
[![Format: Markdown and YAML](https://img.shields.io/badge/format-Markdown%20%2B%20YAML-555.svg)](docs/FORMAT.md)

[Quick start](#quick-start) · [How it works](#the-three-loading-levels) · [Wiki](https://github.com/NetworkNerd1337/Skill-Tree/wiki) · [Format spec](docs/FORMAT.md) · [Roadmap](ROADMAP.md)

![Skill Tree: one capable agent, a folder tree of skills, loaded only when needed](docs/assets/skill-tree-hero.svg)

</div>

I built Skill Tree to see how far one capable agent can get with
nothing but a folder of skills. A skill is a folder: a short
instruction file, plus whatever it needs (templates, checklists,
scripts). The agent reads a one-page index, picks the skill that fits
the job, and loads just that one. Nothing else gets into its context.

What's here is a working version of that idea: a format, a handful of
example skills, a validator, and a wiki. Use it, fork it, tear it
apart. Issues and pull requests are welcome.

## What it is, in 60 seconds

Most agents are generalists. What they lack for a specific job is
procedural know-how: the steps, the checks, the output format. The
usual answer is to build a specialized agent for every domain, and
then a system to coordinate all of them. I wanted to try the other
road: package the know-how as files, lay the files out as a tree,
and let one agent load the branch it needs, when it needs it.

Three ideas carry the design:

- **Skills are folders.** A skill is a directory with a `SKILL.md`
  file and optional supporting files. Anyone can write one with a
  text editor. No framework, no registry, no install step.
- **Loading is progressive.** The agent always sees the trunk index:
  names and one-line descriptions. It sees a skill's full
  instructions only when the job matches. It sees the supporting
  files only when the instructions point at them.
- **The tree is the interface.** The agent navigates the tree the
  way it navigates any filesystem: read, list, search. The folder
  structure is the control surface.

## The shape of the tree

```text
Skill-Tree/
├── SKILLS.md                      the trunk: one line per skill, always loaded
├── skills/
│   ├── networking/
│   │   ├── network-diagram/       SKILL.md + mermaid-style.md
│   │   └── network-inventory/     SKILL.md + mcp-config.example.json
│   ├── operations/
│   │   └── incident-report/       SKILL.md + report-template.md
│   ├── engineering/
│   │   └── code-review/           SKILL.md + review-checklist.md
│   └── teaching/
│       └── lab-author/            SKILL.md + lab-outline.md
├── docs/FORMAT.md                 the format spec
└── tools/skill-check.py           the validator
```

## Quick start

1. Clone this repo:

   ```bash
   git clone https://github.com/NetworkNerd1337/Skill-Tree.git
   ```

2. Point your agent at it. Tell it to read `SKILLS.md` first. That
   file is the trunk: the list of the skills in the tree and what
   each one is for.
3. Ask for something the skills in the tree cover, for example:
   "draw me a network diagram of these three routers" or "write
   an incident report from these notes". The agent loads the
   matching skill and follows it.
4. Check what it did. The skill says what it used, so you can see
   which branch of the tree did the work.

That's really it for using the tree. Writing your own skill is just
as short; see [Writing Your First Skill](https://github.com/NetworkNerd1337/Skill-Tree/wiki/Writing-Your-First-Skill).

## The three loading levels

| Level | What the agent loads | When | Cost |
| --- | --- | --- | --- |
| 1. Trunk | `SKILLS.md`: skill names and one-line descriptions | Always, at the start | About 100 tokens per skill |
| 2. Skill | The full `SKILL.md` body | Only when the request matches the skill | Usually under 5,000 tokens |
| 3. Leaves | Supporting files the body points at | Only when the body tells the agent to | Effectively free until used |

A large tree should add little to the agent's context until a skill is
actually needed. The figures above are design estimates, not
measurements.

**Observation, not a benchmark.** In my own hands-on use, in typical
sessions, this approach has seemed to reduce token consumption
moderately to significantly compared with a traditional agent
harness, because memory and skills load only when they are needed.
That is my personal observation. It is not a measured or reproducible
benchmark, and your results may vary.

The token figures follow the progressive disclosure numbers in
Anthropic's
[Agent Skills documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview):
about 100 tokens of metadata per skill, and under 5,000 tokens for an
instruction body. Your numbers will vary with your skills and your model.

## The format at a glance

```text
skills/
  <branch>/
    <skill-name>/
      SKILL.md          # required: instructions
      <leaf files>      # optional: templates, checklists, scripts
```

`SKILL.md` starts with a short YAML frontmatter block:

```yaml
---
name: network-diagram
description: Build a Mermaid network diagram from a plain-language description of devices and links, whenever someone asks to see a network drawn out.
version: 1.0.0
use-when:
  - the user asks for a network diagram
do-not-use-when:
  - the diagram is not a network
---
```

The body is Markdown instructions written as direct orders to the
agent, with a "How to use" section and examples where they help.
The full spec is in [docs/FORMAT.md](docs/FORMAT.md).

One thing to know: Skill Tree adds a few frontmatter fields that the
open [Agent Skills specification](https://agentskills.io/specification)
does not define. I kept them on purpose. See
[how the format differs from the spec](docs/FORMAT.md#how-this-format-differs-from-the-agent-skills-specification).

A skill that uses live tools can name its MCP server in the
frontmatter. This block is optional; a skill without it works
exactly as before.

```yaml
mcp:
  server: network-inventory
  tools:
    - list_devices
    - list_links
```

See [docs/MCP.md](docs/MCP.md) for how skills and MCP fit
together.

## The example skills

| Branch | Skill | What it does |
| --- | --- | --- |
| networking | [network-diagram](skills/networking/network-diagram/SKILL.md) | Draw a Mermaid network diagram from a description |
| networking | [network-inventory](skills/networking/network-inventory/SKILL.md) | Build a live inventory of devices and links from an MCP server |
| operations | [incident-report](skills/operations/incident-report/SKILL.md) | Turn rough incident notes into a structured report |
| engineering | [code-review](skills/engineering/code-review/SKILL.md) | Review a diff for correctness, security, and readability |
| teaching | [lab-author](skills/teaching/lab-author/SKILL.md) | Write a hands-on lab in the [Breaking Prod](https://github.com/NetworkNerd1337/Breaking-Prod) formula |

The trunk index is [SKILLS.md](SKILLS.md).

The `network-diagram` skill writes Mermaid, which you can open and edit
in [NerdGram1337](https://github.com/NetworkNerd1337/nerdgram1337), my
free, local-first Mermaid editor for network diagrams.

## How to write your own skill

1. Pick a branch (a topic folder under `skills/`), or make a new one.
2. Copy an existing skill folder and rename it.
3. Rewrite `SKILL.md`: name, description, `use-when`,
   `do-not-use-when`, and the instructions.
4. Add a line for it in `SKILLS.md`.
5. Run the validator:

   ```bash
   python3 tools/skill-check.py
   ```

   It checks the skill folder and the trunk. A folder missing
   from `SKILLS.md`, or a trunk line with no folder, fails the
   run.

The full guide is in the
[wiki](https://github.com/NetworkNerd1337/Skill-Tree/wiki/Writing-Your-First-Skill).

## FAQ

**Why folders instead of more agents?**
One agent with a library of skills is easier to maintain than a
collection of specialized agents that each carry their own context
and coordination overhead. In my own hands-on use it has also seemed
cheaper to run, but that is a personal observation and not a
benchmark, and your results may vary. The filesystem is something
models already know how to use well.

**Does a skill run code by itself?**
No. A skill is text. The agent reads it and follows it. A leaf can
be a script, but nothing in the tree executes on its own; the agent
decides whether to run it.

**Can a skill use MCP tools?**
Yes. A skill can name an MCP server and the tools it uses, in an
optional `mcp` block in its frontmatter. The skill is the
procedure; the server is the live capability the procedure calls.
If the server is not connected, the agent says so and stops. It never invents the data the tools would have returned. See
[docs/MCP.md](docs/MCP.md).

**Which agents does this work with?**
Any agent that can read files and follow written instructions. The
format is plain Markdown and YAML, with no dependency on one
vendor's tools.

**How many skills can a tree hold?**
As many as you can organize. The trunk index is the only part that
is always loaded, and it costs about 100 tokens per skill. Keep
branches by topic so the tree stays navigable.

**What if no skill matches?**
The agent says so and works without a skill. It never invents a
skill. See [Loading Rules](https://github.com/NetworkNerd1337/Skill-Tree/wiki/Loading-Rules).

## Where the idea comes from

Skill Tree is my own interpretation of an idea Barry Zhang and Mahesh
Murag of Anthropic laid out in their talk
[Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog),
given at the AI Engineer Code Summit in New York in November 2025.
Anthropic describes Agent Skills in its engineering post
[Equipping agents for the real world with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)
(October 16, 2025) and in the
[Agent Skills documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).
The shared reference for the format is the
[Agent Skills specification](https://agentskills.io/specification).
Skill Tree is an independent project. It is not affiliated with or
endorsed by Anthropic.

## Contributing

Try it, break it, and tell me what happened. A contribution is a
folder, so a new skill is the easiest pull request there is. See
[CONTRIBUTING.md](CONTRIBUTING.md), or open an
[issue](https://github.com/NetworkNerd1337/Skill-Tree/issues) with a
question, a bug, or an idea for a skill.

## Author

Skill Tree is written and maintained by Ryan Thomas Huff
(NetworkNerd1337). I write about AI, networking automation, and modern
technology at [ryanthomashuff.com](https://ryanthomashuff.com).

[Website](https://ryanthomashuff.com) ·
[LinkedIn](https://www.linkedin.com/in/networknerd1337) ·
[Mastodon](https://mastodon.social/@networknerd1337) ·
[X](https://x.com/networknerd1337) ·
[GitHub](https://github.com/NetworkNerd1337)

## License

MIT. See [LICENSE](LICENSE). Copyright 2026 Ryan Thomas Huff.
