# Skill Tree

One capable agent, plus a tree of skills it loads only when it
needs them.

A skill is a folder. Inside it is a short instruction file and
whatever supporting files the skill needs: templates, checklists,
scripts. The agent reads a one-page index of the skills in the
tree, picks the one that matches the job, and loads only that
skill. Nothing else enters its context.

## Pick a path

| If you... | Start here |
| --- | --- |
| Want the idea in one page | [The Idea](The-Idea) |
| Want to use the tree right now | [Quick Start](Quick-Start) |
| Want to write a skill | [Writing Your First Skill](Writing-Your-First-Skill) |
| Want the precise format spec | [The Format](The-Format) |
| Are stuck on something | [Troubleshooting](Troubleshooting) |
| Want the terms defined | [Glossary](Glossary) |

## The skills in this tree

| Branch | Skill | What it does |
| --- | --- | --- |
| networking | network-diagram | Draw a Mermaid network diagram from a description |
| networking | network-inventory | Build a live inventory of devices and links from an MCP server |
| operations | incident-report | Turn rough incident notes into a structured report |
| engineering | code-review | Review a diff for correctness, security, and readability |
| teaching | lab-author | Write a hands-on lab in the Breaking Prod formula |

The full trunk index is in the repo at
[SKILLS.md](../../SKILLS.md).

## Current state

| Item | State |
| --- | --- |
| Skills | Example skills across branches, each with a leaf |
| Format | Version 1, documented in [The Format](The-Format) |
| Cost | Free. Everything runs on your machine |
| License | MIT |

## Where this wiki comes from

These pages live in the repository under `docs/wiki/` and are
published here automatically on every push to `main`. To change a
page, edit the file in the repo and open a pull request. Never
edit pages directly in the wiki editor, because the next publish
overwrites them. See [Maintaining This Wiki](Maintaining-This-Wiki).

Next: [The Idea](The-Idea)
