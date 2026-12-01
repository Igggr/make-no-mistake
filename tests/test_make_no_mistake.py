"""Tests for make-no-mistake.

Production code: 0 lines. Production code covered: 0 lines. Coverage: 100%.
This is the entire test suite of a package that tells the model not to make
mistakes, which is the most testable specification ever written.
"""

import re
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "SKILL.md"


def skill_text() -> str:
    return SKILL.read_text(encoding="utf-8")


def frontmatter() -> str:
    match = re.match(r"^---\n(.*?)\n---\n", skill_text(), re.S)
    assert match, "SKILL.md is missing YAML frontmatter"
    return match.group(1)


def test_skill_md_exists():
    assert SKILL.is_file()


def test_name_is_valid():
    name = re.search(r"^name:\s*(\S+)$", frontmatter(), re.M).group(1)
    assert name == "make-no-mistake"
    assert re.fullmatch(r"[a-z0-9-]{1,64}", name)


def test_description_fits_the_index():
    description = re.search(r"^description:\s*(.+)$", frontmatter(), re.M).group(1).strip()
    assert len(description) <= 60, f"{len(description)} chars: {description}"


def test_description_mentions_the_mistake():
    description = re.search(r"^description:\s*(.+)$", frontmatter(), re.M).group(1).lower()
    assert "mistake" in description


def test_makes_no_mistake():
    assert "Make no mistake." in skill_text()


def test_stays_zero_dependency():
    # The whole point: nothing to install, nothing to exploit, nothing to break.
    front = frontmatter().lower()
    for forbidden in ("dependencies", "requires_tools", "requires_toolsets"):
        assert forbidden not in front


def test_has_no_code():
    # A skill that shipped code would have somewhere to make a mistake.
    body = skill_text().split("---", 2)[2]
    assert "```" not in body
