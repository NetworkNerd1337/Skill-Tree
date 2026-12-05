# The Trunk

Read this file first. It is the index of the skills in this tree: one
line per skill, saying what it does and when to use it. The agent
loads this file at the start of a session and loads nothing else
until a request matches one of these lines.

| Branch | Skill | Description |
| --- | --- | --- |
| networking | [network-diagram](skills/networking/network-diagram/SKILL.md) | Build a Mermaid network diagram from a plain-language description of devices and links, whenever someone asks to see a network drawn out. |
| networking | [network-inventory](skills/networking/network-inventory/SKILL.md) | Build a live inventory of devices and links from a connected network-inventory MCP server, whenever someone asks what is actually on their network right now. |
| operations | [incident-report](skills/operations/incident-report/SKILL.md) | Turn rough incident notes into a structured incident report with timeline, impact, root cause, and action items, whenever something broke and needs writing up. |
| engineering | [code-review](skills/engineering/code-review/SKILL.md) | Review a diff for correctness, security, and readability, with findings ranked by severity, whenever someone asks for a review of a change. |
| teaching | [lab-author](skills/teaching/lab-author/SKILL.md) | Write a hands-on lab in the Breaking Prod formula, one real thing to break and fix, free and laptop-only, whenever someone asks for training a beginner can run. |

## How the trunk is used

The loading rules live in [docs/FORMAT.md](docs/FORMAT.md) and in the
[wiki](https://github.com/NetworkNerd1337/Skill-Tree/wiki/Loading-Rules).
In short: match on the description and the skill's `use-when` list,
check `do-not-use-when` first, and if nothing matches, say so and
work without a skill.

## Keeping the trunk true

Every skill folder in `skills/` has exactly one line here, and every
line here points at a real skill folder. The checks that enforce that
run with:

```bash
python3 tools/skill-check.py
pytest
```
