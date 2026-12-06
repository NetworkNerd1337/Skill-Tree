# Quick Start

## Use the tree

1. Clone the repo:

   ```bash
   git clone https://github.com/NetworkNerd1337/Skill-Tree.git
   ```

2. Point your agent at it. Tell it to read `SKILLS.md` first.
   That file is the trunk: the list of the skills in the tree
   and what each one is for. Nothing else needs loading until
   a request matches a skill.
3. Ask for something the skills in the tree cover. Examples:
   - "Draw me a network diagram of these three routers and
     the links between them."
   - "Write an incident report from these notes."
   - "Review this diff."
   - "Write a hands-on lab on DNS caching."
4. Check what it did. The agent says which skill it used, so
   you can open that skill folder and see the instructions it
   followed.

## Write your first skill

The short version:

1. Copy an existing skill folder under `skills/` and rename it.
2. Rewrite `SKILL.md`: name, description, `use-when`,
   `do-not-use-when`, and the instructions.
3. Add one line for it in `SKILLS.md`.
4. Run the validator:

   ```bash
   python3 tools/skill-check.py
   ```

The full guide is [Writing Your First Skill](Writing-Your-First-Skill).

## Check the tree is healthy

From the repo root:

```bash
python3 tools/skill-check.py
pytest
```

Both must pass. The validator checks every skill folder and
the trunk. The tests run that same check, then check the YAML
files and every internal link in the repo. See
[The Validator](The-Validator).

Next: [The Format](The-Format)
