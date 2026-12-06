# Pruning Skills

Pruning is removing a skill from the tree. It is the mirror of
grafting, and it is just as short.

## The steps

1. Delete the skill folder.
2. Remove its line from `SKILLS.md`.
3. Run the validator:

   ```bash
   python3 tools/skill-check.py
   ```

   It fails if the trunk line is still there. Then run the
   tests:

   ```bash
   pytest
   ```

Nothing else references a skill, so nothing else breaks. The
next session that reads the trunk will not see it.

## When to prune

- The skill is wrong and nobody wants to fix it. A bad skill
  that stays in the tree will keep being loaded for the wrong
  jobs.
- The skill is superseded. A better skill covers the same job.
  Point the old skill's users at the new one in the commit
  message, then prune the old one.
- The skill is unused and unmaintained. A skill nobody loads
  still costs trunk space on every session, and its
  instructions go stale silently.

## When not to prune

- The skill is loaded for the wrong jobs. That is a
  `do-not-use-when` problem, not a pruning problem. Fix the
  exclusion list first.
- The skill never loads. That is a description or `use-when`
  problem. Fix the triggers first, and prune only if the skill
  has no real job at all.

## Pruning a branch

A branch with no skills left in it is an empty folder. Delete
it with the last skill. An empty branch in the tree is clutter
the agent has to navigate around.

Next: [Example Skills](Example-Skills)
