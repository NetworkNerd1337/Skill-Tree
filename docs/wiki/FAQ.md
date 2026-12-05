# FAQ

## Why folders instead of more agents?

One agent with a library of skills is easier to maintain than
a collection of specialized agents that each carry their own
context and coordination overhead. In my own hands-on use it
has also seemed cheaper to run, but that is a personal
observation and not a benchmark, and your results may vary.
The filesystem is something models already know how to use
well.

## Does a skill run code by itself?

No. A skill is text. The agent reads it and follows it. A leaf
can be a script, but nothing in the tree executes on its own;
the agent decides whether to run it.

## Can a skill use MCP tools?

Yes. A skill can name an MCP server and the tools it uses, in
an optional `mcp` block in its frontmatter. The skill is the
procedure; the server is the live capability the procedure
calls. If the server is not connected, the agent says so and
stops. It never invents the data the tools would have
returned. See [Skills and MCP](Skills-and-MCP).

## Which agents does this work with?

Any agent that can read files and follow written instructions.
The format is plain Markdown and YAML, with no dependency on
one vendor's tools.

## How many skills can a tree hold?

As many as you can organize. The trunk index is the only part
that is always loaded, and it costs about 100 tokens per skill.
Keep branches by topic so the tree stays navigable.

## What if no skill matches?

The agent says so and works without a skill. It never invents
a skill. See [Loading Rules](Loading-Rules).

## What if two skills match?

The agent loads both bodies, picks the narrower one, and says
which it picked and why. See [Loading Rules](Loading-Rules).

## Can a skill load another skill?

No. A skill is loaded by the agent, and a skill body points at
leaves, not at other skills. If two skills overlap, that is a
sign one of them needs a narrower description or a better
`do-not-use-when` list.

## Who can write a skill?

Anyone who can write clear instructions in Markdown. There is
no framework to learn. Copy a folder, rewrite it, run the
validator. See
[Writing Your First Skill](Writing-Your-First-Skill).

## Can I share a skill with someone else?

Yes. Copy the folder. A skill folder is self-contained, with
relative links only, so it works in any tree. Add a trunk line
and run the checks.

## Does the tree need the internet?

No. Everything is local files. The agent reads the tree from
disk.

Next: [Troubleshooting](Troubleshooting)
