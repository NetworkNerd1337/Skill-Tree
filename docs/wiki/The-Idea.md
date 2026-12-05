# The Idea

## The problem

Modern models are strong generalists. What they lack for a
specific job is procedural know-how: the steps, the checks, the
output format. The usual answer is to build a specialized agent
for every domain, and then a system to coordinate all of them.
Each new agent adds cost, context, and coordination overhead.
Each one has to be maintained. The fleet grows faster than the
work does.

## The answer

Package the know-how as files, organize the files as a tree, and
let one agent load the branch it needs, when it needs it. A
skill is a folder with an instruction file and whatever
supporting files the skill needs. The agent reads a one-page
index of the skills in the tree, picks the one that matches the
job, and loads only that skill.

Nothing gets installed and nothing gets registered. Adding a skill is
copying a folder into the tree. Removing one is deleting the
folder. Anyone who can write Markdown can write a skill.

## Why folders work

Models are fluent with filesystems. They were trained on
`ls`, `cat`, `grep`, path navigation, and incremental edits.
A navigable tree of files gives precise, on-demand context
instead of stuffing everything into a prompt or relying on
approximate retrieval. The agent pulls exactly what the job
needs, and nothing else.

## Why progressive disclosure matters

The trunk index is the only part that is always loaded: names
and one-line descriptions, about 100 tokens per skill. A skill
body loads only when the request matches it. The supporting
files load only when the body points at them. A large tree
should add little to the agent's context until a skill is
actually used, so the context can stay small and focused on the
job in front of it. That is the design intent. In my own
hands-on use, in typical sessions, it has seemed to reduce token
consumption moderately to significantly, but that is a personal
observation and not a measured or reproducible benchmark. Your
results may vary.

## What this is not

- It is not a multi-agent framework. There is one agent and a
  library of skills.
- It is not a registry or a marketplace. There is no central
  list to publish to and no install step.
- It is not a runtime. The filesystem is the runtime. Nothing
  in the tree executes on its own.

## The shape of it

```text
skills/
  <branch>/
    <skill-name>/
      SKILL.md          # required: instructions
      <leaf files>      # optional: templates, checklists, scripts
```

The details are in [The Format](The-Format). The short version
of using it is in [Quick Start](Quick-Start).

Next: [Quick Start](Quick-Start)
