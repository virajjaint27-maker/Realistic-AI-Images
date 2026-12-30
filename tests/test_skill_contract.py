"""Contract tests for the AI Filmmaking Field Guide skill.

These tests pin the promises the README and SKILL.md make to users:
folder/name identity, reference files, exactly 18 templates, the
Master Template, and the strict-compliance/banned-words laws.
Run: python -m pytest tests/ -q
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "ai-filmmaking-field-guide"
SKILL_MD = SKILL_DIR / "SKILL.md"


def skill_text() -> str:
    return SKILL_MD.read_text(encoding="utf-8")


def frontmatter(text: str) -> dict[str, str]:
    try:
        import yaml

        return {str(k): str(v) for k, v in (yaml.safe_load(text.split("---\n", 2)[1]) or {}).items()}
    except ImportError:
        out = {}
        for line in text.split("---\n", 2)[1].splitlines():
            if ":" in line and not line.startswith(" "):
                k, _, v = line.partition(":")
                out[k.strip()] = v.strip().strip('"')
        return out


def test_frontmatter_name_matches_folder():
    fm = frontmatter(skill_text())
    assert fm["name"] == SKILL_DIR.name == "ai-filmmaking-field-guide"
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fm["name"])


def test_description_within_limits_and_names_use_cases():
    fm = frontmatter(skill_text())
    desc = fm["description"]
    assert 0 < len(desc) <= 1024
    for trigger in ["prompt", "sheet", "look"]:
        assert trigger in desc.lower()


def test_references_exist_and_are_linked():
    text = skill_text()
    for rel in ["templates-18.md", "sheets-and-setup.md"]:
        assert (SKILL_DIR / "references" / rel).exists()
        assert rel in text  # SKILL.md must point agents at its references


def test_exactly_18_templates_sequential():
    tpl = (SKILL_DIR / "references" / "templates-18.md").read_text(encoding="utf-8")
    nums = [int(n) for n in re.findall(r"^## Template (\d+)", tpl, re.M)]
    assert nums == list(range(1, 19))


def test_master_template_seven_blocks():
    text = skill_text()
    for i in range(1, 8):
        assert f"[{i}]" in text, f"Master Template block [{i}] missing"
    assert "CAMERA & LOOK (LOCKED)" in text


def test_strict_compliance_and_banned_words_law():
    text = skill_text()
    assert "STRICT COMPLIANCE" in text
    assert "BANNED WORDS" in text
    for word in ["cinematic", "masterpiece"]:
        assert word in text.lower()


def test_preflight_and_failure_catalogue_present():
    text = skill_text()
    assert "Pre-flight" in text
    assert "Failure catalogue" in text or "FAILURE CATALOGUE" in text.upper()


def test_no_todo_markers_in_skill():
    for p in [SKILL_MD, *sorted((SKILL_DIR / "references").glob("*.md"))]:
        body = p.read_text(encoding="utf-8")
        assert "TODO" not in body and "FIXME" not in body, p


def test_prompt_book_56_merged():
    pb = SKILL_DIR / "references" / "prompt-book-56.md"
    assert pb.exists()
    text = pb.read_text(encoding="utf-8")
    ids = re.findall(r"^### ([A-F]\d{2}) —", text, re.M)
    expected = (
        [f"A{n:02d}" for n in range(1, 11)] + [f"B{n:02d}" for n in range(1, 10)]
        + [f"C{n:02d}" for n in range(1, 6)] + [f"D{n:02d}" for n in range(1, 10)]
        + [f"E{n:02d}" for n in range(1, 22)] + [f"F{n:02d}" for n in range(1, 3)]
    )
    assert ids == expected
    # merged skill must govern the Prompt Book library
    skill = skill_text()
    assert "prompt-book-56.md" in skill
    assert "7A." in skill  # Prompt Book merge section
    assert "74" in skill  # combined library count


def test_validate_script_passes():
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate.py")],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
        timeout=120,
    )
    assert result.returncode == 0, result.stdout + result.stderr
