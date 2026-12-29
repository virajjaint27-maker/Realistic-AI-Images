# Workflow — from idea to finished film

The user-facing summary. The enforceable rules live in [`../ai-filmmaking-field-guide/SKILL.md`](../ai-filmmaking-field-guide/SKILL.md); this page is the map.

## The one idea

AI is a fast, literal crew **with no memory**. It makes everything look like an advert unless you stop it. Your job is to supply, in writing and *before* you press generate, what it lacks: a face (sheets), a camera (look block), and a reason (beats).

> **Specify everything that must not change. Describe only what must.**

## The 10-step pipeline

| # | Step | Output | Skip cost |
|---|---|---|---|
| 1 | Story beats | Plain-word beat sheet — no prompts yet | — |
| 2 | Sheets | Character / location / prop elements, named + locked | Faces and rooms reinvent themselves every clip |
| 3 | Clip list | One idea per clip; honest total runtime added up | Films balloon past their runtime |
| 4 | Look block | One body, lens kit, light, grade, flaws — locked | Clips stop cutting together |
| 5 | Prompts | All written, timecoded, before generating anything | Credits burned testing half-ideas |
| 6 | Generate 480p | 2–3 cheap takes per scene, +2s handles | Full-price tests; ~76% wasted credits in the guide's worked example |
| 7 | Diagnose | Symptom → cause line → change **ONE** line | Random rewrites that break what worked |
| 8 | Upscale & lock | Winner upscaled; exact prompt saved | Re-rolling a working shot |
| 9 | Edit | Order → trim → realism pass → sound | Continuity errors you could have bridged for 1 clip |
| 10 | Post / sell | Publish; log failures for next film | Relearning the same lesson by wallet |

Steps 2, 4 and 5 are the three most people skip — and the three that decide whether 40 clips become a film.

## The three layers

- **L1 Library** (who/where — built once): sheets for every person, place and object. One outfit = one sheet = one element; never ask the video model to change clothes inside a prompt.
- **L2 Look** (how it's filmed — pasted verbatim): `Shot on Sony FX30, Super 35, 24fps, 1/50…` + your lens kit + light + grade + flaws. Swap only this block to reskin the same story into another genre.
- **L3 Beats** (what happens — written fresh): timecoded actions, one event per beat, one physical detail per beat.

```mermaid
flowchart TD
    L1["L1 · LIBRARY<br/>@char_ · @loc_ · @prop_<br/>sheets, built once"] --> P["Every prompt:<br/>7-block Master Template"]
    L2["L2 · LOOK<br/>one locked CAMERA & LOOK block<br/>pasted word-for-word"] --> P
    L3["L3 · BEATS<br/>[0–2s] … [2–5s] …<br/>written fresh per clip"] --> P
    P --> G["Generate 480p → diagnose →<br/>change ONE line → upscale winner"]
```

## Pacing cheat-sheet

| Clip length | Max complete events | Dialogue budget (~3 words/sec max) |
|---|---|---|
| 5–15s (safe zone) | per table below | 8s → 6–12 words |
| 8s | 1 | 15s → 15–20 words |
| 10s | 2 | 20s → 20–25 words |
| 15s | 3 | |
| 20s | 4 | Past ~20s, faces drift — split at a seam, never mid-gesture |

Rhythm of a great 8-second clip: **BUILD** (0–3s) → **STILLNESS** (hold a breath of nothing — prescribe dead air) → **EVENT** → **AFTERMATH** (stay on the reaction).

Every shot earns its place with a **coverage role**: establisher · emotion beat · signature texture · detail beat · kinetic cutaway · exit/act break · scale & attitude · geography · depth shot · creative signature · subjective · closer. Missing role = thin edit.

## Editing (where clips become a film)

1. Lay everything in story order; watch it once; add up the real runtime (always longer than hoped).
2. 2–3 versions of every scene — options are editing freedom.
3. Trim inside clips first, then cut whole clips a later shot implies.
4. Fix colour in Premiere first (Lumetri) — regenerate only what can't be saved. A "bad" clip is rarely waste: keep its good seconds.
5. Realism pass: **upscale → slight blur → film grain → grade**.
6. Sound in four layers, bottom-up: room tone (never silent) → dialogue/VO → music (~50% of the feeling) → effects. Big moments land on beat drops.
7. Continuity error found late? Don't regenerate 12 clips — shoot **one cheap bridge clip** that explains it (prop put down, clothes changed, character gets wet). The "set it down" trick.

## Your first film in 7 days

Day 1 beats in plain words → Day 2 sheets → Day 3 pick a genre look, test hardest shot at 480p → Day 4 write every prompt (7-block template) → Day 5 generate 480p, 2–3 takes → Day 6 upscale winners, edit to music → Day 7 post it, log failures.

---

Next: [`INSTALL.md`](INSTALL.md) · templates in [`../ai-filmmaking-field-guide/references/templates-18.md`](../ai-filmmaking-field-guide/references/templates-18.md) · examples in [`../examples/`](../examples/README.md).
