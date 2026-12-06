# Troubleshooting

## The validator fails on a new skill

Read the report: it names the skill and the exact problem.
The common causes, in order:

- **Missing required field.** The frontmatter needs all five:
  `name`, `description`, `version`, `use-when`,
  `do-not-use-when`. A missing one fails the check.
- **Description too long or too short.** One line, 20 to 240
  characters. A description that wraps onto two lines is two
  lines, and it fails.
- **Version does not look like X.Y.Z.** `1.0` fails. `1.0.0`
  passes.
- **A leaf the body never mentions.** This one is a warning,
  not a failure. Either link the leaf from the body or delete
  it.
- **A body link that does not resolve.** The linked file must
  exist in the skill folder, spelled exactly as linked.

## The validator fails on the trunk

`SKILLS.md` and the skill folders disagree. Either a skill
folder has no line in the trunk, or a trunk line points at a
folder that does not exist. The report names each one. Add
the missing line or delete the stale one.

## The tests fail on a link

A Markdown link points at a file that does not exist. The test
names the file and the link. Fix the link, or add the missing
file. Links inside fenced code blocks are not checked, so a
link shown as an example does not need to resolve.

## The agent never loads my skill

- The description is too narrow, or the `use-when` list does
  not cover the request you tried. Widen the trigger
  conditions, one at a time, and test again.
- The trunk line has the wrong description. The agent matches
  on the trunk line first; if the trunk line says something
  different from the skill, the agent follows the trunk.
- The agent is not reading the trunk. Tell it to read
  `SKILLS.md` first and try again.

## The agent loads my skill for the wrong job

The `do-not-use-when` list needs work. Add the condition that
describes the wrong job. If a request can match both lists,
rewrite the conditions until it cannot. Do not prune the skill
for a trigger problem.

## The agent loads the wrong skill of two that match

That is allowed by the rules: it loads both bodies, picks the
narrower one, and says which it picked. If it keeps picking
the wrong one, the descriptions overlap too much. Narrow the
description of the skill that should lose, or add a
`do-not-use-when` condition that separates them.

## The wiki did not publish

The Publish Wiki workflow needs the wiki repo to exist, which
happens when the first wiki page is created in the GitHub UI
(Wiki tab). If the workflow fails with the message about the
missing wiki repo, create that first page and re-run the
workflow. See [Maintaining This Wiki](Maintaining-This-Wiki).

Next: [Glossary](Glossary)
