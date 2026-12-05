#!/usr/bin/env python3
"""Serve the Skill Tree over MCP (Model Context Protocol).

An MCP client that cannot read files can still use the tree
through this server. It exposes two tools and one resource
per skill:

- list_skills: the trunk index, one line per skill
- load_skill: the full SKILL.md body of one skill, by name
- skill://<branch>/<skill-name>: the SKILL.md content

The folders stay the source of truth. This server only reads
them; it never writes. Run it over stdio and point an MCP
client at it:

    python3 tools/skill-tree-mcp-server.py

Point at a different tree with --tree, or set SKILL_TREE_PATH.

Usage: python3 tools/skill-tree-mcp-server.py [--tree PATH]
"""

import argparse
import os
from pathlib import Path

import yaml
from mcp.server.mcpserver import MCPServer

DEFAULT_TREE = Path(__file__).resolve().parent.parent
TREE = DEFAULT_TREE

mcp = MCPServer("skill-tree")


def read_frontmatter(text):
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    try:
        data = yaml.safe_load(text[4:end])
    except yaml.YAMLError:
        return {}
    return data if isinstance(data, dict) else {}


def find_skills():
    skills = []
    skills_dir = TREE / "skills"
    if not skills_dir.is_dir():
        return skills
    for branch in sorted(skills_dir.iterdir()):
        if not branch.is_dir():
            continue
        for folder in sorted(branch.iterdir()):
            skill_file = folder / "SKILL.md"
            if not folder.is_dir() or not skill_file.is_file():
                continue
            frontmatter = read_frontmatter(skill_file.read_text(encoding="utf-8"))
            skills.append(
                {
                    "branch": branch.name,
                    "name": folder.name,
                    "description": frontmatter.get("description", ""),
                }
            )
    return skills


def skill_path(branch, name):
    return TREE / "skills" / branch / name / "SKILL.md"


@mcp.tool()
def list_skills() -> str:
    """Return the trunk index: branch, name, and one-line description for each skill."""
    lines = [
        f"{skill['branch']}/{skill['name']}: {skill['description']}"
        for skill in find_skills()
    ]
    return "\n".join(lines)


@mcp.tool()
def load_skill(name: str) -> str:
    """Return the full SKILL.md body of the named skill."""
    for skill in find_skills():
        if skill["name"] == name:
            return skill_path(skill["branch"], name).read_text(encoding="utf-8")
    raise ValueError(
        f"No skill named '{name}' in the tree. "
        "Use list_skills to see the skills in the tree."
    )


@mcp.resource("skill://{branch}/{name}")
def skill_resource(branch: str, name: str) -> str:
    """Return the SKILL.md content of one skill, as a resource."""
    path = skill_path(branch, name)
    if not path.is_file():
        raise ValueError(f"No skill at skill://{branch}/{name}.")
    return path.read_text(encoding="utf-8")


def main():
    global TREE
    parser = argparse.ArgumentParser(description="Serve the Skill Tree over MCP.")
    parser.add_argument(
        "--tree",
        default=None,
        help="Path to the skill tree (default: the repo root, or SKILL_TREE_PATH)",
    )
    args = parser.parse_args()
    override = args.tree or os.environ.get("SKILL_TREE_PATH")
    if override:
        TREE = Path(override).resolve()
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
