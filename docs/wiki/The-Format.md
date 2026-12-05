# The Format

This page is the plain-language version. The precise spec lives
in the repo at [docs/FORMAT.md](../../docs/FORMAT.md). When the
two disagree, the spec file wins.

## A skill is a folder

```text
skills/
  <branch>/
    <skill-name>/
      SKILL.md          # required: instructions
      <leaf files>      # optional: templates, checklists, scripts
```

- `skills/` is the tree. Every skill lives under it.
- A branch is a topic folder: `networking`, `operations`,
  `engineering`, `teaching`, or a new one you create.
- The skill folder name is the skill name.
- `SKILL.md` is required. Leaves are optional.

## SKILL.md

Two parts: a YAML frontmatter block at the top, delimited by
`---` lines, then the Markdown body.

Frontmatter fields:

| Field | What it is |
| --- | --- |
| `name` | Lowercase letters, digits, and hyphens. Must match the folder name. |
| `description` | One line: what the skill does AND when to use it. |
| `version` | Three numbers, for example `1.0.0`. |
| `use-when` | Trigger conditions. The agent loads the skill when one matches. |
| `do-not-use-when` | Conditions where the agent must NOT load the skill. This stops misfires. |
| `mcp` | Optional. Names the MCP server and tools the skill uses. A skill without it works exactly as before. |

A skill that calls live tools names them in an `mcp` block:
`server` names the MCP server, `tools` lists only the tools
the skill actually calls, and `config` optionally names a leaf
file holding an example client config for wiring the server
up. See [Skills and MCP](Skills-and-MCP).

Body rules:

- Direct orders to the agent, not descriptions of what the agent
  should do.
- A section called "How to use", with the steps in order.
- An example where one helps.
- A link to every leaf, by file name, so the skill still works
  when the folder is copied elsewhere.
- A note on what the skill does not do.

## Leaves

A leaf is a supporting file: a template, a checklist, an
example, a script. Keep leaves small and single-purpose, and
mention every leaf in the body of `SKILL.md`, or the agent will
never load it.

## The three loading levels

| Level | What loads | When | Cost |
| --- | --- | --- | --- |
| 1. Trunk | `SKILLS.md` | Always | About 100 tokens per skill |
| 2. Skill | The full `SKILL.md` body | When the request matches | Usually under 5,000 tokens |
| 3. Leaves | Supporting files | When the body points at them | Effectively free until used |

The loading rules the agent follows are in
[Loading Rules](Loading-Rules).

Skill Tree adds a few frontmatter fields beyond the open Agent Skills
specification. The differences, and why I kept them, are in
[docs/FORMAT.md](../../docs/FORMAT.md#how-this-format-differs-from-the-agent-skills-specification).

Next: [The Trunk](The-Trunk)
