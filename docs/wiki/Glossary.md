# Glossary

**Agent**
The capable generalist that reads the tree and does the work.
One agent, plus a library of skills, is the whole design.

**Branch**
A topic folder under `skills/`: `networking`, `operations`,
`engineering`, `teaching`, or a new one. Branches keep the
tree navigable as it grows.

**Description**
The one-line frontmatter field in `SKILL.md`. Says what the
skill does AND when to use it. The agent matches requests
against it.

**Do-not-use-when**
The frontmatter list of conditions where the agent must NOT
load the skill. The exclusion list. Checked before `use-when`.

**Frontmatter**
The YAML block at the top of `SKILL.md`, between `---` lines.
Holds `name`, `description`, `version`, `use-when`, and
`do-not-use-when`.

**Grafting**
Adding a skill to the tree by copying its folder in and adding
a trunk line. No install step, no registry.

**Leaf**
A supporting file in a skill folder: a template, a checklist,
an example, a script. Loaded only when the skill body points
at it.

**Loading levels**
The three levels of progressive disclosure: the trunk (always),
the skill body (when the request matches), the leaves (when
the body points at them).

**Progressive disclosure**
Loading detail only when it is needed. The trunk always loads,
a skill body loads on a match, leaves load on a pointer. The
cost stays small until a skill is actually used.

**Pruning**
Removing a skill from the tree by deleting its folder and its
trunk line.

**Skill**
A folder with a `SKILL.md` file and optional leaves. The unit
of know-how in the tree.

**Trunk**
`SKILLS.md`, the index of the skills in the tree. One line per
skill. The first file the agent reads.

**Tree**
The whole `skills/` directory: branches, skills, and leaves.

**Use-when**
The frontmatter list of trigger conditions. The agent loads
the skill when the request matches one of these.

**Validator**
`tools/skill-check.py`. Checks every skill folder against the
format, checks that the trunk lists those folders, and reports
problems.

Next: [Contributing](Contributing)
