---
name: network-inventory
description: Build a live inventory of devices and links from a connected network-inventory MCP server, whenever someone asks what is actually on their network right now.
version: 1.0.0
use-when:
  - the user asks for an inventory of a real network
  - the user asks what devices and links are on their network right now
  - the user asks for live data from network devices
do-not-use-when:
  - the user only describes a network and wants a diagram drawn from the description
  - the user asks for a report about a past incident
  - the user asks for a diagram of a network that does not exist yet
mcp:
  server: network-inventory
  tools:
    - list_devices
    - list_links
    - get_device
  config: mcp-config.example.json
---

# Network Inventory

Build an inventory of a real network, from live data. The data
comes from the network-inventory MCP server. You call its tools
and report what they return. You never guess at a device, a link,
or a fact the tools did not give you.

## How to use

1. Confirm the network-inventory MCP server is connected and the
   three tools exist: `list_devices`, `list_links`, and
   `get_device`. If the server is not connected, or a tool is
   missing, say so and stop. Do not invent the data.
2. Call `list_devices`. Record every device it returns: name,
   kind, and whatever identifiers the tool gives you.
3. Call `list_links`. Record every link it returns: its two
   endpoints and what the link carries, if the tool says.
4. For any device or link where the tools return incomplete
   information, mark it Unknown. Never fill a gap with a guess.
5. If a device needs more detail than `list_devices` gave, call
   `get_device` for that device only. Do not call it for every
   device by default.
6. Produce the inventory: a Devices section, a Links section,
   and an Unknowns section listing every gap. End with the
   counts and the name of the server the data came from.
7. Check your work before showing it:
   - Every device from `list_devices` appears once.
   - Every link's endpoints are devices in the inventory.
   - Nothing appears that the tools did not return.
   - Every gap is listed under Unknowns, not silently dropped.

To wire the server up, see the example in
[mcp-config.example.json](mcp-config.example.json). Replace the
placeholders in it with your own values.

## What this skill does not do

- It does not draw a diagram. If the user wants the inventory
  drawn, use the network-diagram skill on the inventory this
  skill produced.
- It does not discover a network without the server. No server,
  no inventory.
- It does not change anything on the network. It only calls
  read-only tools.

## Example

Input: "What is on the lab network right now?"

Output: an inventory with a Devices section listing the devices
`list_devices` returned, a Links section listing the links
`list_links` returned, an Unknowns section for anything the
tools left blank, and a final line giving the device count, the
link count, and the server name. If the server is not
connected, the output is a single sentence saying so, and
nothing else.
