# Testing

How the repo gets checked, and what I have not checked.

## What the checks cover

Run from the repo root with `pip install -r requirements.txt`:

- `python3 tools/skill-check.py` validates every skill folder and
  the trunk. It checks the frontmatter fields and the leaf links,
  and it fails if a skill folder has no line in `SKILLS.md` or a
  trunk line points at a folder that is not there.
- `pytest` runs the validator, the trunk index check, the YAML parse
  check, the placeholder text check, the MCP checks, and a check that
  every internal Markdown link resolves.
- CI runs the same checks on every push and pull request. The Publish
  Wiki workflow copies `docs/wiki/` to the GitHub wiki on every push
  to `main` that touches those pages.

## What is not covered

- The validator and tests check structure. They do not run a live
  agent against the skills. The real test is asking an agent to load a
  skill and seeing what it does, and I'd like to hear how those runs
  go. Open an issue.
- Skill Tree adds the `use-when`, `do-not-use-when`, and `mcp`
  frontmatter fields. I have not tried the skills in other tools.
  See [how the format differs from the Agent Skills
  specification](FORMAT.md#how-this-format-differs-from-the-agent-skills-specification).

## Design notes

- `use-when` and `do-not-use-when` are required. The exclusion list is
  what stops misfires.
- The loading rules are a protocol the agent follows in order,
  including the honesty rules: say when no skill matches, never
  improvise a skill, and say which skill was used.
- No skill count is hard-coded in the wording. The text says "the
  skills in this tree", so it stays true as skills are grafted in or
  pruned out.
