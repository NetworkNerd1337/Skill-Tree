# Example Skills

The tree ships with example skills, each with a leaf. They are
real skills, not placeholders. Use them, copy them as starting
points for your own, or prune them out.

## network-diagram

Branch: `networking`. Draw a Mermaid network diagram from a
plain-language description of devices and links. It asks for
what is missing instead of inventing connections, follows a
fixed visual style, and checks that every node is connected and
every link is labeled before showing the result.

- Skill: [network-diagram](../../skills/networking/network-diagram/SKILL.md)
- Leaf: [mermaid-style.md](../../skills/networking/network-diagram/mermaid-style.md), the visual style template

## network-inventory

Branch: `networking`. Build a live inventory of devices and
links from a connected network-inventory MCP server. It
confirms the server is connected first, calls `list_devices`
then `list_links`, marks gaps Unknown instead of guessing,
and says so and stops when the server is not connected.

- Skill: [network-inventory](../../skills/networking/network-inventory/SKILL.md)
- Leaf: [mcp-config.example.json](../../skills/networking/network-inventory/mcp-config.example.json), the example client config for wiring the server up

## incident-report

Branch: `operations`. Turn rough incident notes into a
structured report: summary, impact, timeline, root cause, what
went well, what to fix, and action items with owners and due
dates. It writes only what the notes prove, and says "Unknown"
where the notes do not prove a cause.

- Skill: [incident-report](../../skills/operations/incident-report/SKILL.md)
- Leaf: [report-template.md](../../skills/operations/incident-report/report-template.md), the report template

## code-review

Branch: `engineering`. Review a diff for correctness, security,
and readability, with findings ranked by severity. It works
through a checklist, quotes the exact lines, never nitpicks
style, and never approves on the author's behalf.

- Skill: [code-review](../../skills/engineering/code-review/SKILL.md)
- Leaf: [review-checklist.md](../../skills/engineering/code-review/review-checklist.md), the review checklist

## lab-author

Branch: `teaching`. Write a hands-on lab in the Breaking Prod
formula: one real thing to break and fix, free, laptop-only,
beginner to intermediate, with a "Check your work" section at
the end. It refuses topics that cannot be done free on a
laptop.

- Skill: [lab-author](../../skills/teaching/lab-author/SKILL.md)
- Leaf: [lab-outline.md](../../skills/teaching/lab-author/lab-outline.md), the lab outline template

## Using an example as a starting point

Copy the folder, rename it, and rewrite `SKILL.md`
completely. The structure is the part worth keeping: the
frontmatter fields, the "How to use" steps, the checks at the
end, and the note on what the skill does not do. The full
guide is [Writing Your First Skill](Writing-Your-First-Skill).

Next: [The Validator](The-Validator)
