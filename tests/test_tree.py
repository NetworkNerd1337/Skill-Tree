"""Checks on the Skill Tree itself: the validator, the trunk index,
the YAML files, and leftover placeholder text."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

SPEC = importlib.util.spec_from_file_location(
    "skill_check", ROOT / "tools" / "skill-check.py"
)
skill_check = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(skill_check)

# Placeholder strings that should never ship in the repo.
FORBIDDEN = [
    "TO" + "DO",
    "FIX" + "ME",
    "lor" + "em",
]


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
    errors = []
    skill_check.check_trunk(ROOT / "skills", trunk, errors)
    assert errors == []


SAMPLE_SKILL = """---
name: {name}
description: Check a sample skill folder whenever someone asks for a sample.
version: 1.0.0
use-when:
  - the user asks for a sample of the check
do-not-use-when:
  - the user is not asking for a sample
---

# Sample

## How to use

1. Do the sample job and check that it is done.
"""


def write_skill(root, branch, name):
    folder = root / "skills" / branch / name
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(
        SAMPLE_SKILL.format(name=name), encoding="utf-8"
    )


def write_trunk(root, entries):
    lines = [
        "# The Trunk",
        "",
        "| Branch | Skill | Description |",
        "| --- | --- | --- |",
    ]
    for branch, name in entries:
        lines.append(
            f"| {branch} | [{name}](skills/{branch}/{name}/SKILL.md) | "
            "Check a sample skill folder whenever someone asks for a sample. |"
        )
    (root / "SKILLS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_skill_check_fails_when_folder_has_no_trunk_entry(tmp_path, capsys):
    write_skill(tmp_path, "ops", "sample-skill")
    write_trunk(tmp_path, [])
    code = skill_check.run(tmp_path)
    out = capsys.readouterr().out
    assert code == 1
    assert "skills/ops/sample-skill: folder has no trunk entry" in out
    assert "1 problem(s)" in out


def test_skill_check_fails_when_trunk_entry_has_no_folder(tmp_path, capsys):
    write_skill(tmp_path, "ops", "sample-skill")
    write_trunk(
        tmp_path,
        [("ops", "sample-skill"), ("ops", "retired-skill")],
    )
    code = skill_check.run(tmp_path)
    out = capsys.readouterr().out
    assert code == 1
    assert (
        "SKILLS.md: trunk entry skills/ops/retired-skill "
        "has no matching folder"
    ) in out
    assert "sample-skill: folder has no trunk entry" not in out
    assert "1 problem(s)" in out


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
