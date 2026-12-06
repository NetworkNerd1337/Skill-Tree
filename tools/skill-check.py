#!/usr/bin/env python3
"""Validate every skill folder in the Skill Tree.

Checks each skills/<branch>/<skill-name>/ folder:

- SKILL.md exists
- the frontmatter parses as YAML and has the required fields
- the name matches the folder name and uses only lowercase
  letters, digits, and hyphens
- the description is one line, 20 to 240 characters
- the version looks like X.Y.Z
- use-when and do-not-use-when are non-empty lists
- when a skill has an `mcp` block, it is a mapping with a
  non-empty `server` string, a non-empty `tools` list, and a
  `config` file that exists when one is named
- the body has a "How to use" section
- every local file linked from the body exists
- every leaf file in the folder is mentioned in the body
  (a warning only, not a failure)

Also checks the trunk, SKILLS.md:

- every skill folder has a trunk entry
- every trunk entry points at a skill folder

Usage: python3 tools/skill-check.py
Exit 0 when the tree is clean, 1 when any check fails.
"""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

REQUIRED_FIELDS = ("name", "description", "version", "use-when", "do-not-use-when")
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)


def strip_code_fences(text):
    return FENCE_RE.sub("", text)


def find_skills(skills_dir=None):
    skills = []
    if skills_dir is None:
        skills_dir = SKILLS_DIR
    if not skills_dir.is_dir():
        return skills
    for branch in sorted(skills_dir.iterdir()):
        if not branch.is_dir():
            continue
        for skill in sorted(branch.iterdir()):
            if skill.is_dir():
                skills.append(skill)
    return skills


def parse_trunk(text):
    listed = set()
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        link = cells[1]
        if "SKILL.md" not in link:
            continue
        target = link[link.index("(") + 1: link.index(")")]
        listed.add(target.rsplit("/SKILL.md", 1)[0])
    return listed


def find_skill_paths(skills_dir):
    found = set()
    if not skills_dir.is_dir():
        return found
    for branch in skills_dir.iterdir():
        if not branch.is_dir():
            continue
        for skill in branch.iterdir():
            if skill.is_dir() and (skill / "SKILL.md").is_file():
                found.add(f"skills/{branch.name}/{skill.name}")
    return found


def check_trunk(skills_dir, trunk_text, errors):
    on_disk = find_skill_paths(skills_dir)
    listed = parse_trunk(trunk_text)
    for path in sorted(on_disk - listed):
        errors.append(f"{path}: folder has no trunk entry")
    for path in sorted(listed - on_disk):
        errors.append(
            f"SKILLS.md: trunk entry {path} has no matching folder"
        )


def parse_frontmatter(text, errors, label):
    if not text.startswith("---\n"):
        errors.append(
            f"{label}: SKILL.md must start with a YAML frontmatter "
            "block delimited by ---"
        )
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        errors.append(f"{label}: frontmatter block is not closed with ---")
        return None, text
    raw = text[4:end]
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        errors.append(f"{label}: frontmatter does not parse as YAML: {exc}")
        return None, text
    if not isinstance(data, dict):
        errors.append(f"{label}: frontmatter must be a mapping of fields")
        return None, text
    return data, text[end + 4:]


def check_skill(skill_dir, errors, warnings):
    name = skill_dir.name
    label = f"skills/{skill_dir.parent.name}/{name}"
    path = skill_dir / "SKILL.md"
    if not path.is_file():
        errors.append(f"{label}: missing SKILL.md")
        return
    text = path.read_text(encoding="utf-8")
    frontmatter, body = parse_frontmatter(text, errors, label)
    if frontmatter is None:
        return
    for field in REQUIRED_FIELDS:
        if field not in frontmatter or frontmatter[field] in (None, ""):
            errors.append(f"{label}: frontmatter is missing required field '{field}'")
    if frontmatter.get("name") != name:
        errors.append(
            f"{label}: frontmatter name '{frontmatter.get('name')}' "
            f"does not match folder name '{name}'"
        )
    if not NAME_RE.match(name):
        errors.append(
            f"{label}: skill name must use only lowercase letters, "
            "digits, and hyphens"
        )
    desc = frontmatter.get("description", "")
    if isinstance(desc, str):
        if "\n" in desc.strip():
            errors.append(f"{label}: description must be a single line")
        if not 20 <= len(desc.strip()) <= 240:
            errors.append(
                f"{label}: description must be 20 to 240 characters, "
                f"got {len(desc.strip())}"
            )
    else:
        errors.append(f"{label}: description must be a string")
    version = str(frontmatter.get("version", ""))
    if not VERSION_RE.match(version):
        errors.append(f"{label}: version '{version}' must look like X.Y.Z")
    for field in ("use-when", "do-not-use-when"):
        value = frontmatter.get(field)
        if value is not None and (
            not isinstance(value, list)
            or not value
            or not all(isinstance(v, str) and v.strip() for v in value)
        ):
            errors.append(f"{label}: '{field}' must be a non-empty list of strings")
    mcp_block = frontmatter.get("mcp")
    if mcp_block is not None:
        if not isinstance(mcp_block, dict):
            errors.append(f"{label}: 'mcp' must be a mapping of server, tools, and config")
        else:
            server = mcp_block.get("server")
            if not isinstance(server, str) or not server.strip():
                errors.append(f"{label}: 'mcp.server' must be a non-empty string")
            tools = mcp_block.get("tools")
            if (
                not isinstance(tools, list)
                or not tools
                or not all(isinstance(t, str) and t.strip() for t in tools)
            ):
                errors.append(
                    f"{label}: 'mcp.tools' must be a non-empty list of tool names"
                )
            config = mcp_block.get("config")
            if config is not None:
                if not isinstance(config, str) or not config.strip():
                    errors.append(f"{label}: 'mcp.config' must name a file")
                elif not (skill_dir / config).is_file():
                    errors.append(
                        f"{label}: 'mcp.config' names '{config}', "
                        "which does not exist in the skill folder"
                    )
    body_no_fences = strip_code_fences(body)
    if "how to use" not in body_no_fences.lower():
        errors.append(f"{label}: body must have a 'How to use' section")
    for target in LINK_RE.findall(body_no_fences):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        candidate = skill_dir / target
        if candidate.is_file():
            continue
        if not target.endswith(".md") and (skill_dir / (target + ".md")).is_file():
            continue
        errors.append(f"{label}: body links to '{target}', which does not exist")
    for leaf in sorted(skill_dir.iterdir()):
        if leaf.is_file() and leaf.name != "SKILL.md":
            if leaf.name not in body_no_fences:
                warnings.append(f"{label}: leaf '{leaf.name}' is not mentioned in SKILL.md")


def run(root=None):
    root = ROOT if root is None else Path(root)
    errors = []
    warnings = []
    skills_dir = root / "skills"
    skills = find_skills(skills_dir)
    for skill_dir in skills:
        check_skill(skill_dir, errors, warnings)
    trunk_path = root / "SKILLS.md"
    if not trunk_path.is_file():
        errors.append("SKILLS.md: missing trunk index")
    else:
        check_trunk(skills_dir, trunk_path.read_text(encoding="utf-8"), errors)
    for warning in warnings:
        print(f"WARNING: {warning}")
    if not skills and not errors:
        print("No skills found under skills/.")
        return 1
    if errors:
        print(f"\n{len(errors)} problem(s) in {len(skills)} skill(s):")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"Skill Tree is clean: {len(skills)} skill(s) checked, 0 problems.")
    if warnings:
        print(f"{len(warnings)} warning(s) listed above.")
    return 0


def main():
    return run(ROOT)


if __name__ == "__main__":
    sys.exit(main())
