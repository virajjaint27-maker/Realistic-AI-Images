# Changelog

All notable changes to this skill are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [Semantic Versioning](https://semver.org/).

## [1.1.0] — 2026-12-29

### Added

- ***The Prompt Book* merged into the skill** (Sujal Jaiswar, Edition 1 · 2026): all 56 prompts converted to a copy-paste reference (`references/prompt-book-56.md`) — A Desi Superhero Exact ×10, B Templates ×9, C Behind the Scenes ×5, D Korean Drama ×9, E Night Street Reel ×21, F Product ×2 — with goal index, info bars and yellow-blank placeholders normalized (`@CHARACTER_1` …). Combined library: **74 prompts**.
- **SKILL.md §7A (new):** Prompt Book operating rules — ID/goal-index selection, yellow-blank law, exact-vs-template handling, Field Guide ↔ Prompt Book overlap map, A03 focus-pull/framing locks, Collection C BTS mode exception, D/E/F collection systems (E01 wake + fast/calm coverage assembly, F front/back + puff-print locks), and the safety override for generating your own versions of exact risky beats.
- README: merged-library collections table, overlap guidance, version badge 1.1.0.
- Validator + contract tests now enforce the 56-prompt library (IDs A01–F02 in order, no spaced placeholders) and the single-file Appendix C.

## [Unreleased]

### Added

- README flagship upgrade: "See it in action" demo gallery (character sheet panel, location light-map classroom, three-plane rooftop frame, product-lock perfume) with generated demonstration images in `assets/`, plus a generic-prompt-pack comparison table and section navigation.
- Project published as **`realistic-ai-images`** on GitHub (slug for "Realistic AI Images"); the installable skill folder keeps its canonical name `ai-filmmaking-field-guide` so ZIP installs are unchanged.

## [1.0.0] — 2026-12-29

### Added

- **The skill** (`ai-filmmaking-field-guide/SKILL.md`): strict-compliance operating system codified from *The AI Filmmaking Field Guide* by Sujal Jaiswar (65 pp.) — activation protocol (Project mode / Template mode), 10-step pipeline, three-layer film stack (Library / Look / Beats), sheet & tag laws, locked look-block system, camera language (12 moves, 8 angles, shot sizes, 180° line, three-plane rule), 14 prompt habits + 4 upgrades, performance & dialogue direction, pacing tables, 12-shot coverage kit, 10 genre looks with paste-ready blocks, generation discipline, full failure catalogue, editing laws, and the pre-flight check.
- **References:** all 18 templates (13 film + 5 product) with how-to-use and why-it-works notes, plus the author's annotated 20-second one-take chase prompt; exact sheet-generation prompts (character / new outfit / location / prop); Project Instructions block; free-ChatGPT shortcut messages; B-roll pattern; glossary; 7-day first-film plan.
- **Single-file edition** (`dist/AI-Filmmaking-Field-Guide-STRICT-SINGLE-FILE.md`) for any AI without a Skill feature, plus a ready-to-upload skill ZIP (`dist/ai-filmmaking-field-guide.zip`).
- **Docs:** install guide for Claude / Claude Code / ChatGPT / any AI, workflow guide with pipeline diagram, FAQ.
- **Examples:** five filled end-to-end examples (chase adaptation, character-sheet build, K-drama reskin, product transfer, failed-clip diagnosis).
- **Tooling:** `scripts/validate.py` (frontmatter/folder/template/fence/link checks), `scripts/build-single-file.py`, `scripts/package.sh`, contract tests in `tests/`, GitHub Actions validation workflow, issue/PR templates.
- Hero banner, MIT license, attribution NOTICE, contributing guide, code of conduct and security policy.

### Notes

- Model names, credit prices and app UI in the source guide are a Dec-2026 snapshot; the skill instructs users (and AIs) to check the live price before spending credits. The craft rules do not depend on any model version.
- Template 08's duration is 9s in its prompt text (the book's header says 8s); the prompt text is preserved.
