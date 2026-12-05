# Loading Rules

This is the protocol the agent follows when deciding whether to
load a skill. It runs in order, every time.

## The protocol

1. **Read the trunk first.** `SKILLS.md` is the only file
   loaded before a request arrives.
2. **Match on the description and the `use-when` list.** Never
   match on a guess about what the skill might contain.
3. **Check `do-not-use-when` first.** If any condition matches,
   do not load the skill, even if `use-when` also matches.
   The exclusion wins.
4. **If two skills match, load both bodies and pick the narrower
   one.** Say which skill you picked and why.
5. **If no skill matches, say so and work without a skill.**
   Never improvise a skill.
6. **If the skill names MCP tools, confirm the server is
   connected and the tools exist before following the skill's
   steps.** If the server is not connected, say so and stop.
   Do not improvise the data the tools would have returned.
7. **Never load a leaf unless the body of the loaded skill tells
   you to.** Leaves are level 3 for a reason.
8. **After using a skill, say which skill you used.** The user
   should be able to check the choice.

## Why each rule exists

- Rule 2 stops the agent loading skills on a hunch. The trunk
  and the trigger lists are the contract; a guess is not.
- Rule 3 is what stops misfires. Most bad skill loads are not
  wrong matches, they are right matches for the wrong job, and
  only the exclusion list catches those.
- Rule 4 keeps the choice visible. When two skills overlap,
  the agent saying which one it picked is how the user (and
  the skill author) learns the overlap exists.
- Rule 5 is the honesty rule. An agent that invents a skill
  when none matches is worse than an agent that works without
  one, because the invented skill cannot be checked.
- Rule 6 is the same honesty rule, for live data. An agent
  that invents the devices an MCP server would have returned
  is worse than an agent that says the server is not
  connected, because the invented inventory cannot be checked.
- Rule 8 closes the loop. If the agent never says which skill
  it used, nobody can tell whether the tree is working.

## What the user can check

After any answer, ask the agent which skill it loaded. Open
that skill folder and read the instructions. If the agent
followed them, the tree worked. If it loaded the wrong skill,
the `do-not-use-when` list needs work. If it loaded nothing
when a skill existed, the description or the `use-when` list
needs work.

Next: [Skills and MCP](Skills-and-MCP)
