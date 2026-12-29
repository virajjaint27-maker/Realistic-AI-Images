# Contributing

Welcome to the crew. This repo stays useful only if every addition obeys the same law as the skill itself: **specify everything that must not change, describe only what must — and change one variable at a time.**

## Ways to contribute

1. **Prompt failures (most valuable).** A clip broke in a repeatable way? Open a *Prompt failure* issue with: model + settings, the full prompt you used, the symptom you saw, and what you changed. Maintainers diagnose symptom → cause line → one-line fix, straight from the Failure Catalogue in `SKILL.md` §12. A failure reported well becomes a permanent AVOID line for everyone.
2. **New or improved templates.** Follow the template format below. Templates that merely rename a place will be sent back.
3. **Filled examples.** A complete before→after (idea → sheets → look block → final prompt → what to check) for a genre we don't cover yet.
4. **Docs & translations.** Install fixes, clearer explanations, translations of sheet prompts (keep `@tags` and block order identical).
5. **Tooling.** Validation, packaging and CI improvements under `scripts/` and `.github/`.

## Template PR checklist (required)

Your PR description must confirm every box:

- [ ] Full paste-ready prompt included (not a summary)
- [ ] Kind of scene stated (chase / quiet / product / …) and closest existing template named
- [ ] Duration + event count respects pacing (8s = 1 event, 15s = 3, 20s = 4)
- [ ] Every person/place/prop tagged; **no appearance described** that a sheet shows
- [ ] Emotions written as physical behaviour — no bare adjectives, no "comedy" in a header
- [ ] One camera body, one lens kit (3–4 lengths), one grade — look block pasted word-for-word
- [ ] Slow motion marked ONLY where it belongs; real speed marked elsewhere
- [ ] AVOID list ends with the mistake *this* scene is most likely to make
- [ ] Pre-flight check (SKILL.md §13) passes — say so explicitly
- [ ] Banned words absent: `cinematic`, `4K`, `8K`, `beautiful`, `masterpiece`, `epic`
- [ ] `python3 scripts/validate.py` and `pytest tests/` pass locally

## Rules for changes to SKILL.md itself

- SKILL.md is the law. Changes must cite the guide page/section they codify, or be labelled clearly as packaging (not craft).
- Never soften a MUST into a MAYBE, never retype-and-edit a locked look block inside an example, and never add a technique the guide doesn't support without flagging it as an extension in the PR.
- Keep the frontmatter `name` identical to the folder name (`ai-filmmaking-field-guide`). CI enforces it.
- After editing the skill or references, regenerate artifacts: `bash scripts/package.sh`, and commit the rebuilt `dist/` files in the same PR.

## Style

- Plain, direct English — pictures/structure first, explanation second (the guide's own reading order).
- One idea per bullet. Numbers over adjectives: "24fps, 1/50" beats "film-like motion".
- Code fences for anything meant to be copied verbatim.

## Code of conduct

Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Be specific, be kind.
