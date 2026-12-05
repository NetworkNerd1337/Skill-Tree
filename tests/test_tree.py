"""Checks on the Skill Tree itself: the validator, the trunk index,
the YAML files, and leftover placeholder text."""

import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

# Placeholder strings that should never ship in the repo.
FORBIDDEN = [
    "TO" + "DO",
    "FIX" + "ME",
    "lor" + "em",
]


def discover_skills():
    skills = set()
    for branch in (ROOT / "skills").iterdir():
        if not branch.is_dir():
            continue
        for skill in branch.iterdir():
            if skill.is_dir() and (skill / "SKILL.md").is_file():
                skills.add(f"skills/{branch.name}/{skill.name}")
    return skills


def test_skill_check_passes():
    result = subprocess.run(
        [sys.executable, "tools/skill-check.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_trunk_lists_every_skill_and_no_extras():
    trunk = (ROOT / "SKILLS.md").read_text(encoding="utf-8")
    listed = set()
    for line in trunk.splitlines():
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
    assert listed == discover_skills()


def test_all_yaml_files_parse():
    yaml_files = sorted(ROOT.rglob("*.yml")) + sorted(ROOT.rglob("*.yaml"))
    assert yaml_files, "expected at least one YAML file"
    for path in yaml_files:
        yaml.safe_load(path.read_text(encoding="utf-8"))


def test_no_placeholder_text_outside_tests():
    hits = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        if "tests" in path.parts:
            continue
        if path.suffix not in {".md", ".py", ".yml", ".yaml", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for word in FORBIDDEN:
            if word in text:
                hits.append(f"{path.relative_to(ROOT)}: {word!r}")
    assert not hits, hits
