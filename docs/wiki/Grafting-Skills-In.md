# Grafting Skills In

Grafting is adding a skill to the tree. There is no install
step and no registry. Grafting is copying a folder.

## The steps

1. Copy the skill folder into `skills/<branch>/`. If the topic
   is new, create the branch folder first.
2. Add one line for the skill in `SKILLS.md`: branch, skill
   name linked to its `SKILL.md`, and the one-line description
   from the frontmatter.
3. Run the validator:

   ```bash
   python3 tools/skill-check.py
   ```

   It checks the new folder and the trunk. A folder with no
   line in `SKILLS.md`, or a line with no folder, fails here.

   Then run the tests:

   ```bash
   pytest
   ```

If both pass, the skill is live. The next session that reads
the trunk will see it.

## Grafting from another tree

A skill folder is self-contained: `SKILL.md` plus its leaves,
with relative links only. To take a skill from another tree,
copy the folder, add the trunk line, and run the checks. The
skill does not know which tree it came from, and it does not
need to.

## Grafting your own first skill

The fastest way to learn grafting is to write a skill. Copy an
existing skill folder, rewrite it completely, add the trunk
line, and run the validator. The full guide is
[Writing Your First Skill](Writing-Your-First-Skill).

## What can go wrong

- **The name is taken.** Skill names must be unique across the
  whole tree, not just inside a branch. Pick a different name.
- **The validator fails.** Read the report: it names the skill
  and the exact problem. Common causes are a missing required
  field, a description that is too long, or a leaf the body
  never mentions.
- **The validator fails on the trunk.** The new skill has no
  line in `SKILLS.md`, or a line points at a folder that is
  not there. The report names the mismatch. Add the missing
  line or delete the stale one.

Next: [Pruning Skills](Pruning-Skills)
