#!/usr/bin/env python3
"""Validate the AI Filmmaking Field Guide skill repo.

Checks (the repo's quality gates):
 1. SKILL.md frontmatter parses; `name` matches the folder; description <= 1024 chars.
 2. Every `references/*.md` file named in SKILL.md exists.
 3. templates-18.md contains exactly Templates 01..18, in order.
 4. SKILL.md contains the strict-compliance header, banned-words law, and Master Template [1]..[7].
 5. No TODO/FIXME markers in the skill or references.
 6. Code fences are balanced in all shipped Markdown.
 7. Relative Markdown links in README/docs/examples resolve to real files.
 8. dist/ artifacts exist (regenerate with scripts/package.sh).

Exit code 0 = all pass. Prints PASS/FAIL per check.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "ai-filmmaking-field-guide"
SKILL_MD = SKILL_DIR / "SKILL.md"
TEMPLATES_MD = SKILL_DIR / "references" / "templates-18.md"

failures: list[str] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label}" + (f" — {detail}" if detail and not ok else ""))
    if not ok:
        failures.append(label)


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter (---)")
    block = text.split("---\n", 2)[1]
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(block) or {}
        return {str(k): str(v) for k, v in data.items()}
    except ImportError:
        out: dict[str, str] = {}
        for line in block.splitlines():
            if ":" in line and not line.startswith(" "):
                k, _, v = line.partition(":")
                out[k.strip()] = v.strip().strip('"')
        return out


def main() -> int:
    text = SKILL_MD.read_text(encoding="utf-8")

    # 1. Frontmatter
    try:
        fm = parse_frontmatter(text)
        name, desc = fm.get("name", ""), fm.get("description", "")
        check("frontmatter parses with name+description", bool(name and desc))
        check("name matches folder", name == SKILL_DIR.name, f"name={name!r} folder={SKILL_DIR.name!r}")
        check("name charset (lowercase/digits/hyphens, <=64)", bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)) and len(name) <= 64)
        check("description <= 1024 chars", 0 < len(desc) <= 1024, f"{len(desc)} chars")
    except Exception as exc:  # noqa: BLE001
        check("frontmatter parses", False, str(exc))

    # 2. Referenced files exist
    for rel in sorted(set(re.findall(r"references/([\w.\-]+\.md)", text))):
        check(f"references/{rel} exists", (SKILL_DIR / "references" / rel).exists())

    # 3. Templates 01..18
    tpl = TEMPLATES_MD.read_text(encoding="utf-8") if TEMPLATES_MD.exists() else ""
    nums = [int(n) for n in re.findall(r"^## Template (\d+)", tpl, re.M)]
    check("exactly 18 templates, sequential 01..18", nums == list(range(1, 19)), f"found {nums}")

    # 3b. Prompt Book: exactly 56 prompts A01-F02
    pb_path = SKILL_DIR / "references" / "prompt-book-56.md"
    check("references/prompt-book-56.md exists", pb_path.exists())
    if pb_path.exists():
        pb = pb_path.read_text(encoding="utf-8")
        ids = re.findall(r"^### ([A-F]\d{2}) —", pb, re.M)
        expected = (
            [f"A{n:02d}" for n in range(1, 11)] + [f"B{n:02d}" for n in range(1, 10)]
            + [f"C{n:02d}" for n in range(1, 6)] + [f"D{n:02d}" for n in range(1, 10)]
            + [f"E{n:02d}" for n in range(1, 22)] + [f"F{n:02d}" for n in range(1, 3)]
        )
        check("exactly 56 Prompt Book prompts A01-F02, in order", ids == expected, f"found {len(ids)}")
        check("no spaced placeholders left (@ CHARACTER n)", not re.search(r"@ (CHARACTER|LOCATION|PROP) \d", pb))

    # 4. Contract markers in SKILL.md
    for marker in ["STRICT COMPLIANCE", "BANNED WORDS", "CAMERA & LOOK (LOCKED)", "AVOID:", "Pre-flight"]:
        check(f"SKILL.md contains {marker!r}", marker in text)
    for i in range(1, 8):
        check(f"Master Template block [{i}] present", f"[{i}]" in text)

    # 5. No TODO/FIXME in skill + references
    for p in [SKILL_MD, *sorted((SKILL_DIR / "references").glob("*.md"))]:
        body = p.read_text(encoding="utf-8")
        check(f"no TODO/FIXME in {p.relative_to(ROOT)}", "TODO" not in body and "FIXME" not in body)

    # 6. Balanced code fences in shipped markdown
    shipped = [ROOT / "README.md", SKILL_MD, *sorted(SKILL_DIR.rglob("*.md")), *sorted((ROOT / "docs").glob("*.md")), *sorted((ROOT / "examples").glob("*.md"))]
    seen: set[Path] = set()
    for p in shipped:
        if p in seen or not p.exists():
            continue
        seen.add(p)
        body = p.read_text(encoding="utf-8")
        check(f"balanced code fences: {p.relative_to(ROOT)}", body.count("```") % 2 == 0)

    # 7. Relative links resolve (README / docs / examples)
    link_re = re.compile(r"\]\(([^)\s]+)\)")
    for base in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md")), *sorted((ROOT / "examples").glob("*.md"))]:
        if not base.exists():
            continue
        body = base.read_text(encoding="utf-8")
        for target in link_re.findall(body):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel = target.split("#", 1)[0]
            if rel:
                check(f"link {base.relative_to(ROOT)} -> {rel}", (base.parent / rel).exists())
        for target in re.findall(r'<img[^>]+src="([^"]+)"', body):
            if target.startswith(("http://", "https://", "data:")):
                continue
            check(f"image {base.relative_to(ROOT)} -> {target}", (base.parent / target).exists())

    # 8. dist artifacts
    single = ROOT / "dist" / "AI-Filmmaking-Field-Guide-STRICT-SINGLE-FILE.md"
    check("dist single-file exists", single.exists(), "run scripts/package.sh")
    if single.exists():
        s = single.read_text(encoding="utf-8")
        check("dist single-file contains skill + appendices", "STRICT COMPLIANCE" in s and "APPENDIX A" in s and "APPENDIX B" in s and "APPENDIX C" in s)
    check("dist skill ZIP exists", (ROOT / "dist" / "ai-filmmaking-field-guide.zip").exists(), "run scripts/package.sh")

    print()
    if failures:
        print(f"VALIDATION FAILED ({len(failures)} checks). See FAIL lines above.")
        return 1
    print("All validation checks passed. 🎬")
    return 0


if __name__ == "__main__":
    sys.exit(main())
