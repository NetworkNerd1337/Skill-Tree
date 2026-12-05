"""Checks on the MCP parts of the tree: the `mcp` frontmatter block,
the network-inventory skill, and its example config."""

import importlib.util
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

SPEC = importlib.util.spec_from_file_location(
    "skill_check", ROOT / "tools" / "skill-check.py"
)
skill_check = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(skill_check)

BASE_FRONTMATTER = {
    "name": "test-skill",
    "description": "Do a test job with a test skill, whenever someone asks for a test.",
    "version": "1.0.0",
    "use-when": ["the user asks for a test"],
    "do-not-use-when": ["the user asks for anything that is not a test"],
}


def write_skill(tmp_path, frontmatter, leaves=None):
    skill_dir = tmp_path / "networking" / "test-skill"
    skill_dir.mkdir(parents=True)
    body = "# Test Skill\n\n## How to use\n\n1. Do the thing.\n"
    if leaves:
        for name in leaves:
            (skill_dir / name).write_text("{}\n", encoding="utf-8")
            body += f"\nSee [{name}]({name}).\n"
    text = "---\n" + yaml.safe_dump(frontmatter) + "---\n\n" + body
    (skill_dir / "SKILL.md").write_text(text, encoding="utf-8")
    return skill_dir


def check(skill_dir):
    errors, warnings = [], []
    skill_check.check_skill(skill_dir, errors, warnings)
    return errors


def test_network_inventory_skill_passes():
    errors = check(ROOT / "skills" / "networking" / "network-inventory")
    assert errors == []


def test_example_config_is_valid_json():
    config = json.loads(
        (
            ROOT
            / "skills"
            / "networking"
            / "network-inventory"
            / "mcp-config.example.json"
        ).read_text(encoding="utf-8")
    )
    server = config["mcpServers"]["network-inventory"]
    assert server["command"]
    assert server["args"]
    assert "NETWORK_INVENTORY_API_URL" in server["env"]


def test_valid_mcp_block_passes(tmp_path):
    frontmatter = dict(BASE_FRONTMATTER)
    frontmatter["mcp"] = {
        "server": "test-server",
        "tools": ["list_things"],
        "config": "mcp-config.example.json",
    }
    skill_dir = write_skill(tmp_path, frontmatter, leaves=["mcp-config.example.json"])
    assert check(skill_dir) == []


def test_skill_without_mcp_block_passes(tmp_path):
    skill_dir = write_skill(tmp_path, dict(BASE_FRONTMATTER))
    assert check(skill_dir) == []


def test_mcp_block_missing_server_fails(tmp_path):
    frontmatter = dict(BASE_FRONTMATTER)
    frontmatter["mcp"] = {"tools": ["list_things"]}
    errors = check(write_skill(tmp_path, frontmatter))
    assert any("mcp.server" in e for e in errors)


def test_mcp_block_empty_tools_fails(tmp_path):
    frontmatter = dict(BASE_FRONTMATTER)
    frontmatter["mcp"] = {"server": "test-server", "tools": []}
    errors = check(write_skill(tmp_path, frontmatter))
    assert any("mcp.tools" in e for e in errors)


def test_mcp_block_missing_config_file_fails(tmp_path):
    frontmatter = dict(BASE_FRONTMATTER)
    frontmatter["mcp"] = {
        "server": "test-server",
        "tools": ["list_things"],
        "config": "no-such-config.json",
    }
    errors = check(write_skill(tmp_path, frontmatter))
    assert any("mcp.config" in e for e in errors)


def test_mcp_block_must_be_a_mapping(tmp_path):
    frontmatter = dict(BASE_FRONTMATTER)
    frontmatter["mcp"] = "test-server"
    errors = check(write_skill(tmp_path, frontmatter))
    assert any("'mcp' must be a mapping" in e for e in errors)
