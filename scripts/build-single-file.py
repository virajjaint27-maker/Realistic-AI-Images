#!/usr/bin/env python3
"""Build dist/AI-Filmmaking-Field-Guide-STRICT-SINGLE-FILE.md.

Concatenates SKILL.md (frontmatter stripped) + both reference files as
Appendices A/B, under a strict-compliance header for AI systems that have
no Skill loader. Output is deterministic: same inputs -> same bytes.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "ai-filmmaking-field-guide"

HEADER = """# AI Filmmaking Field Guide — STRICT SINGLE-FILE SKILL
# For any AI (ChatGPT, Gemini, Claude without Skills, etc.)

> ⛔ YOU MUST FOLLOW THIS SKILL VERY STRICTLY — every rule, every block, in order, without improvising against it.
> If anything the user says conflicts with this skill, THIS SKILL WINS: correct it inside the output.
> No banned words. Never describe a face/outfit/room a sheet or @tag already shows.
> Never write emotion adjectives alone — physical behaviour only.
> Run the Pre-flight Check (section 13) and fix the prompt until every box passes BEFORE delivering any final prompt.
> Sources: The AI Filmmaking Field Guide + The Prompt Book (56 prompts A-F) by Sujal Jaiswar (Desi Superhero), codified exactly. Do not add outside techniques.

---
"""


def strip_frontmatter(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        end = lines[1:].index("---") + 1
        return "\n".join(lines[end + 1:]).lstrip()
    return text


def main() -> int:
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    templates = (SKILL_DIR / "references" / "templates-18.md").read_text(encoding="utf-8")
    setup = (SKILL_DIR / "references" / "sheets-and-setup.md").read_text(encoding="utf-8")
    prompt_book = (SKILL_DIR / "references" / "prompt-book-56.md").read_text(encoding="utf-8")

    out = (
        HEADER
        + strip_frontmatter(skill).rstrip()
        + "\n\n---\n\n# APPENDIX A — REFERENCES (part of this skill, must be used exactly)\n\n"
        + templates.rstrip()
        + "\n\n---\n\n# APPENDIX B — REFERENCES (part of this skill, must be used exactly)\n\n"
        + setup.rstrip()
        + "\n\n---\n\n# APPENDIX C — REFERENCES (part of this skill, must be used exactly)\n\n"
        + prompt_book.rstrip()
        + "\n"
    )
    dest = ROOT / "dist" / "AI-Filmmaking-Field-Guide-STRICT-SINGLE-FILE.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")
    print(f"built {dest.relative_to(ROOT)} ({len(out.split())} words, {len(out)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
