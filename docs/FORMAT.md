# The Skill Tree Format

This is the precise spec for a skill. The README and the wiki
explain the idea; this file is the reference an author checks
against while writing.

## What a skill is

A skill is a folder:

```text
skills/
  <branch>/
    <skill-name>/
      SKILL.md          # required
      <leaf files>      # optional
```

- `skills/` is the tree. Every skill lives under it.
- `<branch>` is a topic folder: `networking`, `operations`,
  `engineering`, `teaching`, or a new one you create. Branches
  keep the tree navigable as it grows.
- `<skill-name>` is the skill's folder. The folder name is the
  skill's name.
- `SKILL.md` is required. It holds the frontmatter and the
  instructions.
- Leaf files are optional. A leaf is any supporting file the skill
  needs: a template, a checklist, an example, a script.

## SKILL.md

`SKILL.md` has two parts: a YAML frontmatter block at the top,
delimited by `---` lines, followed by the Markdown body.

### Frontmatter fields

| Field | Required | What it is |
| --- | --- | --- |
| `name` | Yes | The skill's name. Lowercase letters, digits, and hyphens only. Must match the folder name exactly. |
| `description` | Yes | One line. Says what the skill does AND when to use it. One line only, 20 to 240 characters. |
| `version` | Yes | Three numbers separated by dots, for example `1.0.0`. Bump it when the meaning of the instructions changes. |
| `use-when` | Yes | A list of trigger conditions. The agent loads the skill when the request matches one of these. |
| `do-not-use-when` | Yes | A list of conditions where the agent must NOT load the skill. This is what stops misfires. |
| `mcp` | No | Names the MCP server and tools the skill uses. Optional. A skill without it works exactly as before. |

### The MCP block

A skill that calls live tools names them in an optional `mcp`
block in the frontmatter:

```yaml
mcp:
  server: network-inventory
  tools:
    - list_devices
    - list_links
  config: mcp-config.example.json
```

Rules:

- `server` is a non-empty string naming the MCP server the
  skill uses.
- `tools` is a non-empty list of tool names the skill calls.
  List only the tools the skill actually uses.
- `config` is optional. When present, it names a leaf file in
  the skill folder holding an example client config for wiring
  the server up. The file must exist, and the body must mention
  it like any other leaf.
- A skill with no `mcp` block is unchanged and still valid. Do
  not add an `mcp` block to a skill that has no live data to
  fetch; a skill that works from the user's words alone does
  not need a server.

Rules for the two trigger fields:

- Write conditions, not topics. "The user asks for a network
  diagram" is a condition. "Networking" is a topic and does not
  belong here.
- `use-when` and `do-not-use-when` must not overlap. If a request
  could match both, rewrite the conditions until it cannot.
- At least one item in each list. A skill with no `do-not-use-when`
  will be loaded for jobs it was never meant for.

### Body rules

- Write direct orders to the agent. "Ask for the devices and the
  links" beats "the agent should ask for the devices and the
  links".
- The body must have a section called "How to use". It lists the
  steps in order, with the check at the end of each step where a
  check exists.
- Include an example where one helps. A short input and the
  expected output, not a lecture.
- Link to every leaf by its file name, with a relative link from
  the skill folder. A leaf the body never mentions is a leaf the
  agent will never load.
- Say what the skill does not do. The `do-not-use-when` list says
  when not to load it; the body says what is out of scope once it
  is loaded.
- Never invent facts. If the skill needs a fact the user did not
  give, it tells the agent to ask, not to guess.

## Leaves

A leaf is a supporting file in the skill folder. Common kinds:

- A template the agent fills in.
- A checklist the agent works through.
- An example of good output.
- A script the agent may run, when the body says to.

Rules:

- A leaf must be mentioned in the body of `SKILL.md`, or the
  validator will flag it.
- A leaf must be referenced by relative link, so the skill still
  works when the whole folder is copied somewhere else.
- Keep leaves small and single-purpose. A template with one job
  beats a template that tries to cover every case.

## The three loading levels

| Level | What loads | When | Cost |
| --- | --- | --- | --- |
| 1. Trunk | `SKILLS.md`: names and one-line descriptions | Always, at the start of a session | About 100 tokens per skill |
| 2. Skill | The full `SKILL.md` body | Only when the request matches the description and `use-when` | Usually under 5,000 tokens |
| 3. Leaves | Supporting files the body points at | Only when the body tells the agent to | Effectively free until used |

These costs are rough estimates, not guarantees. A long skill
body costs more than a short one. Keep bodies short enough that
level 2 stays cheap.

## How this format differs from the Agent Skills specification

The open [Agent Skills specification](https://agentskills.io/specification)
defines these frontmatter fields: `name`, `description`, `license`,
`compatibility`, `metadata`, and `allowed-tools`. Only `name` and
`description` are required there.

Skill Tree shares the folder layout, the `SKILL.md` file, the
`name` and `description` fields, and the three loading levels. It
differs in a few ways:

| Skill Tree | Specification |
| --- | --- |
| `version` is a required top-level field. | Not defined. The spec's own example puts a version under `metadata`. |
| `use-when` and `do-not-use-when` are required top-level lists. | Not defined. |
| `mcp` is an optional top-level block. | Not defined. |
| `license`, `compatibility`, `metadata`, and `allowed-tools` are not checked by the validator. | Optional fields. |

I kept the extra fields at the top level on purpose. The
`do-not-use-when` list is what stops a skill from loading when it
should not, and I want it to be required and easy to see. The cost
is that a tool which only accepts the spec's fields may ignore the
extras or reject the file. I have not tested Skill Tree skills in
other tools, so treat compatibility as unconfirmed. If you try one
and it works or fails, please open an issue and tell me.

## Loading rules

The agent follows this protocol, in order:

1. Read the trunk first. `SKILLS.md` is the only file loaded
   before a request arrives.
2. Match on the description and the `use-when` list. Never match
   on a guess about what the skill might contain.
3. Check `do-not-use-when` first. If any condition matches, do
   not load the skill, even if `use-when` also matches.
4. If two skills match, load both bodies and pick the narrower
   one. Say which skill you picked and why.
5. If no skill matches, say so and work without a skill. Never
   improvise a skill.
6. If the skill names MCP tools, confirm the server is connected
   and the tools exist before following the skill's steps. If the
   server is not connected, say so and stop. Do not improvise
   the data the tools would have returned.
7. Never load a leaf unless the body of the loaded skill tells
   you to.
8. After using a skill, say which skill you used, so the user can
   check the choice.

## Grafting a skill in

Grafting is copying a folder. There is no install step and no
registry.

1. Copy the skill folder into `skills/<branch>/`.
2. Add one line for it in `SKILLS.md`.
3. Run the validator: `python3 tools/skill-check.py`.

The validator checks the skill folder and the trunk. A folder
with no line in `SKILLS.md`, or a line with no folder, fails
the run. If the validator exits 0, the skill is live. The next
session that reads the trunk will see it.

## Pruning a skill out

1. Delete the skill folder.
2. Remove its line from `SKILLS.md`.
3. Run the validator: `python3 tools/skill-check.py`.

The same trunk check fails if the line is still in `SKILLS.md`
after the folder is gone. Nothing else references a skill, so
nothing else breaks.

## Naming rules

- Skill names: lowercase letters, digits, and hyphens only.
  `network-diagram`, not `NetworkDiagram` and not
  `network_diagram`.
- Branch names follow the same rule.
- A skill name must be unique across the whole tree, not just
  inside its branch. Two skills with the same name in different
  branches would confuse the trunk.

## Validation

Run the validator from the repo root:

```bash
python3 tools/skill-check.py
```

It checks every skill folder: `SKILL.md` exists, the frontmatter
parses, the required fields are present, the description is a
single line of sane length, the version looks like `X.Y.Z`, both
trigger lists are non-empty, the body has a "How to use" section,
every file linked from the body exists, and every leaf is
mentioned in the body. When a skill has an `mcp` block it checks
that too: the block is a mapping, `server` is a non-empty string,
`tools` is a non-empty list of tool names, and `config`, when
present, names a file that exists in the skill folder. It also
checks the trunk: every skill folder has a line in `SKILLS.md`,
and every skill line points at a skill folder. It exits 0 when
the tree is clean and non-zero with a report otherwise. The
test suite in `tests/` runs the same check plus link checks;
run it with `pytest`.
