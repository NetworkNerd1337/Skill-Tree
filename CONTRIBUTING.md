# Contributing

Skill Tree is a small project with one rule: a contribution is a
folder. If you can write clear instructions in Markdown, you can add
a skill. Try it, break it, and tell me what happened.

## Adding a skill

1. Pick a branch under `skills/` that matches the topic, or create a
   new branch folder for a new topic.
2. Copy an existing skill folder and rename it to the new skill name.
3. Rewrite `SKILL.md` completely: name, description, `use-when`,
   `do-not-use-when`, and the instructions. Do not leave any text
   from the skill you copied.
4. Add every supporting file the skill needs as a leaf, and link to
   each leaf from the body of `SKILL.md`.
5. Add one line for the skill in `SKILLS.md`.
6. Run the checks:

   ```bash
   python3 tools/skill-check.py
   pytest
   ```

   Both must pass before you open a pull request. The validator
   checks each skill folder and checks that `SKILLS.md` matches
   the folders on disk.

## Fixing a skill

Small fixes are welcome: a wrong step, a broken link, a clearer
example. Bump the `version` in the frontmatter when the meaning of
the instructions changes. A typo fix does not need a version bump.

## Writing rules

- Write it in your own words, and test it on a real task before you
  send it. A skill should read like it was written by someone who
  actually uses it.
- Plain language, direct orders to the agent, short sentences. Say
  what to do, in what order, and how to check the result.
- If a skill makes a claim about a tool or a command, you should
  have run it. If you have not checked it, say so in the skill or
  leave it out.
- Credit for ideas goes in the README, not inside skill files.

## Pull requests

One skill per pull request, or one fix per pull request. Say what
you changed and why, and paste the output of the validator and the
test run. I'll run the same checks in CI before merging.
