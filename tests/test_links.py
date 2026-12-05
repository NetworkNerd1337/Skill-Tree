"""Every internal Markdown link in the repo must resolve."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)


def strip_code_fences(text):
    return FENCE_RE.sub("", text)


def resolve(source, target):
    target = target.split("#", 1)[0]
    if not target:
        return None
    if target.startswith("/"):
        candidate = ROOT / target.lstrip("/")
    else:
        candidate = source.parent / target
    if candidate.is_file():
        return candidate
    if not candidate.suffix:
        with_md = candidate.with_suffix(".md")
        if with_md.is_file():
            return with_md
    return candidate


def test_all_internal_links_resolve():
    broken = []
    for path in sorted(ROOT.rglob("*.md")):
        if "tests" in path.parts:
            continue
        text = strip_code_fences(path.read_text(encoding="utf-8"))
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = resolve(path, target)
            if resolved is None or not resolved.is_file():
                broken.append(f"{path.relative_to(ROOT)}: {target}")
    assert not broken, broken
