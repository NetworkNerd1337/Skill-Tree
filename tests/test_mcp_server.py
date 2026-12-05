"""Boot the Skill Tree MCP server over stdio and exercise it.

Skipped when the MCP SDK is not installed; the validator and
format tests do not need it."""

import asyncio
import sys
from pathlib import Path

import pytest

pytest.importorskip("mcp")

from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters

ROOT = Path(__file__).resolve().parent.parent
SERVER = ROOT / "tools" / "skill-tree-mcp-server.py"


def test_server_stdio_initialize_tools_and_load_skill():
    async def run():
        params = StdioServerParameters(
            command=sys.executable,
            args=[str(SERVER)],
        )
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                result = await session.initialize()
                assert result.server_info.name == "skill-tree"

                tools = await session.list_tools()
                names = [tool.name for tool in tools.tools]
                assert "list_skills" in names
                assert "load_skill" in names

                listed = await session.call_tool("list_skills", {})
                assert not listed.is_error
                trunk = listed.content[0].text
                assert "networking/network-diagram" in trunk
                assert "networking/network-inventory" in trunk

                loaded = await session.call_tool(
                    "load_skill", {"name": "network-diagram"}
                )
                assert not loaded.is_error
                body = loaded.content[0].text
                assert "Network Diagram" in body
                assert "How to use" in body

                missing = await session.call_tool(
                    "load_skill", {"name": "no-such-skill"}
                )
                assert missing.is_error

                resource = await session.read_resource(
                    "skill://networking/network-diagram"
                )
                assert len(resource.contents) == 1
                assert "Network Diagram" in resource.contents[0].text

    asyncio.run(run())
