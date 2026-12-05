# Skills and MCP

A skill is know-how. MCP is live capability. They solve
different problems, and they fit together cleanly: the skill
says how to do the job, and the MCP server is the hands that
do the parts the agent cannot do by reading files.

## What MCP is

MCP, the Model Context Protocol, is a client/server protocol
for giving an agent live capabilities. An MCP server is a
small program that exposes tools (functions the agent can
call), resources (data the agent can read), and prompts
(reusable instruction templates). The agent's host program
connects to the server, asks it what it offers, and calls its
tools over JSON-RPC. The server runs the code and returns
real results: rows from a database, devices from an
inventory, actions in an outside system.

A skill, by contrast, is text. It carries no live connection
and runs nothing. It tells the agent the steps, the checks,
and the output format. Where MCP answers "what can the agent
reach?", a skill answers "how should the agent do the job
well?"

## Shape 1: a skill that uses an MCP server

The common case. A skill names the server and the tools it
uses, in an optional `mcp` block in its frontmatter:

```yaml
mcp:
  server: network-inventory
  tools:
    - list_devices
    - list_links
  config: mcp-config.example.json
```

`server` names the MCP server. `tools` lists only the tools
the skill actually calls. `config`, when present, names a leaf
file in the skill folder holding an example client config for
wiring the server up.

Walkthrough: the network-inventory skill. The user asks what
is on their network right now. The agent loads the skill, and
the skill's first step is to confirm the network-inventory
server is connected and its tools exist. Then the skill says
to call `list_devices`, then `list_links`, and to build the
inventory from what those tools return: devices in one
section, links in another, gaps marked Unknown. The skill is
the procedure. The server is the live data. Neither one
replaces the other.

The rule that holds this shape together: if the skill names
MCP tools, confirm the server is connected and the tools
exist before following the skill's steps. If the server is
not connected, say so and stop. Do not improvise the data
the tools would have returned. This is step 6 of the
[Loading Rules](Loading-Rules).

## Shape 2: an MCP server that serves the tree

The reverse direction. Some agents speak MCP but cannot
browse a filesystem. For them, the tree itself can be served
by an MCP server: the adapter reads the skill folders and
exposes them as tools and resources, so the agent pulls
skills through MCP instead of reading files.

The repo ships that adapter at
`tools/skill-tree-mcp-server.py`. It exposes:

- `list_skills`: the trunk index, one line per skill
- `load_skill`: the full `SKILL.md` body of one skill, by name
- `skill://<branch>/<skill-name>`: the `SKILL.md` content as
  a resource

The folders stay the source of truth. The adapter only reads
them; it never writes. Graft a skill into the tree and the
next `list_skills` call sees it. Prune one and it is gone.

Run it over stdio:

```bash
python3 tools/skill-tree-mcp-server.py
```

Point an MCP client at it with a config like this (fill in
the path to your checkout):

```json
{
  "mcpServers": {
    "skill-tree": {
      "command": "python3",
      "args": [
        "/path/to/Skill-Tree/tools/skill-tree-mcp-server.py"
      ]
    }
  }
}
```

Point at a different tree with `--tree`, or set the
`SKILL_TREE_PATH` environment variable. Install the
dependencies first: `pip install -r requirements.txt`.

The full write-up is in the repo at
[docs/MCP.md](../../docs/MCP.md).

## When MCP adds value, and when it does not

MCP adds value when the job needs live data or actions in an
outside system: reading a device inventory, querying a
database, filing a ticket, checking a service that changes
between sessions. If the answer can go stale, or the agent
needs to act somewhere it cannot reach by reading files, a
server earns its place.

MCP does not add value when the job needs only know-how. A
skill that works from the user's words alone, a template, a
checklist, a fixed output format, does not need a server.
Do not add an `mcp` block to such a skill. A named server
that the skill never calls is a promise the tree cannot keep,
and it invites the agent to wait on a connection it does not
need.

The test is simple: if removing the server would leave the
skill with nothing to do, the skill needs MCP. If removing
the server changes nothing, it does not.

Next: [Grafting Skills In](Grafting-Skills-In)
