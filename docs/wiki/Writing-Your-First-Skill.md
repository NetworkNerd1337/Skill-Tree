# Writing Your First Skill

## Before you write

A skill captures know-how the agent does not have: the steps,
the checks, the output format. Before writing, answer two
questions in plain language:

1. What job does this skill do, in one sentence?
2. When should the agent load it, and when must it not?

If you cannot answer the second question, the skill is not
ready to write. A skill with no `do-not-use-when` will be
loaded for jobs it was never meant for.

## The steps

1. Pick a branch under `skills/` that matches the topic, or
   create a new branch folder for a new topic.
2. Copy an existing skill folder and rename it to the new skill
   name. Lowercase letters, digits, and hyphens only.
3. Rewrite `SKILL.md` completely. Do not leave any text from
   the skill you copied.
   - Frontmatter: `name` (matches the folder), `description`
     (one line, what it does AND when to use it), `version`
     (`1.0.0` for a new skill), `use-when` (trigger
     conditions), `do-not-use-when` (conditions where the
     agent must not load it).
   - Body: direct orders to the agent, a "How to use" section
     with the steps in order, an example where one helps, and
     a note on what the skill does not do.
4. Add every supporting file as a leaf, and link to each leaf
   from the body by file name.
5. Add one line for the skill in `SKILLS.md`.
6. Run the validator:

   ```bash
   python3 tools/skill-check.py
   ```

   It checks the new folder and the trunk. Then run the tests:

   ```bash
   pytest
   ```

## Writing rules that matter

- **Write conditions, not topics.** "The user asks for a
  network diagram" is a condition. "Networking" is a topic
  and does not belong in `use-when`.
- **Keep `use-when` and `do-not-use-when` apart.** If a
  request could match both, rewrite the conditions until it
  cannot.
- **Write orders, not descriptions.** "Ask for the devices
  and the links" beats "the agent should ask for the devices
  and the links".
- **Every step needs a check.** A step the agent cannot verify
  is a step it cannot tell it finished.
- **Never invent facts.** If the skill needs a fact the user
  did not give, it tells the agent to ask, not to guess.
- **Write in your own words.** Do not copy text from other
  projects' documentation.

## How you know it is good

Ask the agent to use it on a real request, then read what it
did. If it loaded the skill for the right job, followed the
steps, and checked its work, the skill is good. If it loaded
the skill for the wrong job, the `do-not-use-when` list needs
work. If it never loads the skill, the description or the
`use-when` list needs work.

The precise spec is in [The Format](The-Format). The rules the
agent follows when choosing are in [Loading Rules](Loading-Rules).

Next: [Loading Rules](Loading-Rules)
