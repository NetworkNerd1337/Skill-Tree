# The Trunk

The trunk is `SKILLS.md`, the index of the skills in the tree.
It is the first file the agent reads, and the only file it
loads before a request arrives.

## What is in it

One line per skill: the branch, the skill name (linked to its
`SKILL.md`), and a one-line description saying what the skill
does and when to use it. Nothing else. The trunk is an index,
not a manual.

## How the agent uses it

The agent reads the trunk, then waits for a request. When a
request comes in, it matches the request against the
descriptions and the `use-when` lists, checks
`do-not-use-when` first, and loads the matching skill body.
If nothing matches, it says so and works without a skill. The
full protocol is in [Loading Rules](Loading-Rules).

## Why the trunk stays small

The trunk is always loaded, so its cost is paid on every
session. One line per skill keeps that cost at about 100
tokens per skill. The moment the trunk starts carrying
instructions, examples, or long descriptions, every session
pays for them whether the skill is used or not. Instructions
belong in the skill body, not in the trunk.

## Keeping the trunk true

Two rules, enforced by the checks:

- Every skill folder in `skills/` has exactly one line in the
  trunk.
- Every line in the trunk points at a real skill folder.

If either rule breaks, the validator fails and names the
problem: a folder with no trunk entry, or a trunk entry with
no matching folder. Add the missing line or delete the stale
one, then run the checks:

```bash
python3 tools/skill-check.py
pytest
```

## When the trunk changes

The trunk changes when a skill is grafted in or pruned out, and
when a skill description is rewritten. A description rewrite is
worth doing carefully: the description is what the agent
matches on, so a vague description means the skill loads for
the wrong jobs, and a narrow one means it never loads at all.
See [Writing Your First Skill](Writing-Your-First-Skill).

Next: [Writing Your First Skill](Writing-Your-First-Skill)
