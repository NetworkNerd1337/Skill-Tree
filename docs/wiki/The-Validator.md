# The Validator

The validator is `tools/skill-check.py`. It checks every skill
folder in the tree. Run it from the repo root:

```bash
python3 tools/skill-check.py
```

It exits 0 when the tree is clean and non-zero with a report
otherwise. It needs PyYAML, which is in `requirements.txt`.

## What it checks, per skill

- `SKILL.md` exists in the folder.
- The frontmatter parses as YAML and has all five required
  fields: `name`, `description`, `version`, `use-when`,
  `do-not-use-when`.
- The `name` matches the folder name and uses only lowercase
  letters, digits, and hyphens.
- The `description` is a single line, 20 to 240 characters.
- The `version` looks like `X.Y.Z`.
- `use-when` and `do-not-use-when` are non-empty lists of
  strings.
- The body has a "How to use" section.
- Every local file linked from the body exists.
- Every leaf file in the folder is mentioned in the body. This
  one is a warning, not a failure: the validator lists it and
  still exits 0.

## What it does not check

- Whether the instructions are good. A skill can pass every
  check and still be a bad skill. The validator checks the
  shape, not the sense.
- Whether the trunk index is consistent. The test suite checks
  that: `pytest` fails if `SKILLS.md` lists a skill that does
  not exist, or misses one that does.
- Whether the links in other files resolve. The test suite
  checks every internal Markdown link in the repo.

## When to run it

- After grafting a skill in or pruning one out.
- After editing any `SKILL.md` or leaf.
- Before opening a pull request. CI runs it on every push and
  every pull request, so a failure here is a failure there.

Next: [FAQ](FAQ)
