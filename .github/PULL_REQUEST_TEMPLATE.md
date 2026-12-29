## What this changes

<!-- One paragraph. Which file(s), which guide page/section it codifies (or "packaging only"). -->

## Type

- [ ] Skill rule fix (cite guide page/section)
- [ ] New/improved template
- [ ] Filled example
- [ ] Docs / install fix
- [ ] Tooling / CI

## Pre-flight (required for prompt/template changes)

- [ ] Tagged every mention; nothing described that a sheet shows
- [ ] One body, one look block (word-for-word), 3–4-lens kit
- [ ] Lens in every beat; one physical detail per beat; behaviour, not emotion adjectives
- [ ] Events fit duration (8s = 1, 15s = 3, 20s = 4); slow-mo ONLY + real speed marked
- [ ] AVOID ends with this scene's likeliest mistake
- [ ] No banned words (`cinematic`, `4K`, `8K`, `beautiful`, `masterpiece`, `epic`)

## Validation

- [ ] `python3 scripts/validate.py` passes
- [ ] `python3 -m pytest tests/ -q` passes
- [ ] `bash scripts/package.sh` run; rebuilt `dist/` committed (if skill/references changed)

## Notes for reviewers

<!-- Anything risky, ambiguous, or that future contributors must not "simplify" away -->
