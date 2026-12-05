---
name: network-diagram
description: Build a Mermaid network diagram from a plain-language description of devices and links, whenever someone asks to see a network drawn out.
version: 1.0.0
use-when:
  - the user asks for a network diagram
  - the user describes devices and how they connect
  - the user wants a topology drawn from a description
do-not-use-when:
  - the diagram is not a network (a process, an org chart, a timeline)
  - the user asks for live discovery of a real network
  - the user asks for a 3-D rendering
---

# Network Diagram

Draw a network diagram as a Mermaid flowchart, from a description
the user gives you. You do not discover anything. You draw what
the user described.

## How to use

1. Read what the user gave you. List the devices and the links
   between them. If a device has no links, ask the user how it
   connects. Do not invent a connection.
2. Give every device a short id: lowercase letters and digits,
   no spaces. Use the device name as the label.
3. Write the diagram as a Mermaid flowchart. Follow the style in
   [mermaid-style.md](mermaid-style.md). Keep the direction top
   to bottom unless the user asks for left to right.
4. Label every link with what it carries: the interface names, or
   the purpose of the link, or both.
5. Check your work before showing it:
   - Every device in the description appears once as a node.
   - Every node has at least one link, unless the user said it
     is standalone.
   - Every link has a label.
   - The Mermaid code has no syntax errors you can spot by
     reading it.
6. Show the Mermaid code in a fenced code block, then list what
   you assumed. Assumptions go in plain text after the code, one
   per line.

## What this skill does not do

- It does not discover a real network. If the user wants live
  data from devices, say so and stop.
- It does not draw anything that is not a network. A process
  flow or an org chart is a different job.
- It does not render the diagram. It writes Mermaid code the
  user can paste into a Mermaid viewer.

## Example

Input: "Two routers, r1 and r2, connected to each other, and a
host h1 hanging off r1."

Output: a Mermaid flowchart with three nodes (r1, r2, h1), a link
from r1 to r2 labeled with the link, a link from r1 to h1, and a
note after the code saying you assumed the r1-r2 link is a routed
link because the user did not specify otherwise.
