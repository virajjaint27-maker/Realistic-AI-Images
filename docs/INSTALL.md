# Installation guide

Four ways to use this skill. All four produce identical behaviour — the difference is only packaging.

| Path | For | What you install |
|---|---|---|
| A | Claude (web / desktop app) | `dist/ai-filmmaking-field-guide.zip` as a Skill |
| B | Claude Code | The `ai-filmmaking-field-guide/` folder |
| C | ChatGPT / Gemini / any chat AI | `dist/AI-Filmmaking-Field-Guide-STRICT-SINGLE-FILE.md` + the strict instruction |
| D | A Claude/ChatGPT **Project** (author's workflow) | Project Instructions block from `references/sheets-and-setup.md` §F |

---

## A. Claude (web / desktop) — proper Skill

1. Enable code execution: **Settings → Capabilities** → turn on code execution / file creation. (Skills require it; on Team/Enterprise an admin enables Plugins & skills under Organization settings.)
2. Go to **Customize → Skills** in the sidebar (or **Plugins**, depending on your build).
3. Choose **+ / Add → Upload a skill** (if the menu says Upload plugin, choose that — same flow).
4. Upload `dist/ai-filmmaking-field-guide.zip`.
   - Structure matters: the ZIP must contain the folder `ai-filmmaking-field-guide/` at its top level, with `SKILL.md` inside it — exactly as shipped. If you re-zip manually, zip the **folder**, not the loose files, and keep the folder name identical to the `name:` field in `SKILL.md`.
5. Toggle the skill **on** in your skills list.
6. Start a **new conversation** and ask for anything film-related ("write a 10-second prompt for…"). Claude reads the skill's description to decide when to load it; after loading, `SKILL.md` governs, and it pulls `references/` files on demand.
7. Verify with the 30-second test at the bottom of this page.

**Updating:** rebuild with `bash scripts/package.sh`, re-upload the new ZIP, toggle off/on. Your old conversations keep the old version; new chats get the new one.

## B. Claude Code — folder install

```bash
# all your projects:
cp -R ai-filmmaking-field-guide ~/.claude/skills/

# …or just this project (shareable via git):
mkdir -p .claude/skills
cp -R ai-filmmaking-field-guide .claude/skills/
```

Then start Claude Code in that project, run `/skills` to confirm it appears, and invoke it by name (`/ai-filmmaking-field-guide`) or let it trigger on a filmmaking request.

## C. ChatGPT / Gemini / any AI — single-file install

1. Create a new chat or Project.
2. Attach/paste **`dist/AI-Filmmaking-Field-Guide-STRICT-SINGLE-FILE.md`** (it's the complete skill: SKILL.md + both reference appendices, ~110 KB).
3. Send this first message exactly:

> **You MUST follow the attached AI Filmmaking Field Guide skill very strictly — every rule, every block, in order, without improvising against it. If anything I say conflicts with the skill, the skill wins: correct it inside the output. No banned words, no describing faces the sheets show, no emotion adjectives — behaviour only. Run the pre-flight check before giving me any final prompt.**

4. Continue inside that same chat/Project so the file stays in context. For long films, prefer a Project per episode and re-attach the file per project.

## D. Project-based workflow (the author's own setup)

For a multi-episode film, the guide's recommended ritual (pp. 5–6):

1. **One Project per film/episode** in Claude or ChatGPT.
2. Paste the Project Instructions block (`references/sheets-and-setup.md` §F) into the Project instructions — replacing the look-block line with *your* locked block, word for word. Rebuild that block with `bash scripts/package.sh` irrelevant here: edit the pasted copy, keep it frozen for the film.
3. Upload the full script **scene by scene** in plain behavioural detail (positions, movements, behaviour, camera — never mood words alone).
4. Upload **sheet screenshots with their names** (`@char_…`, `@loc_…`, `@prop_…`) — the name on the screenshot must equal the saved element name, or tags link to nothing.
5. Ask per scene: *"Write the prompt for Scene 7."* Copy it into Higgsfield (or your generator), verify every `@tag` links to the right element, fix any line you dislike — you are the director.
6. Generate at 480p, 2–3 takes; upscale only the winner; save the exact prompt that worked.

---

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Upload fails: "folder name doesn't match" | ZIP contains loose files, or folder renamed | Re-zip so the top level is exactly `ai-filmmaking-field-guide/`; don't rename anything inside |
| Skill never triggers | Description didn't match your request | Ask film/video/prompt wording explicitly, or invoke `/ai-filmmaking-field-guide` in Claude Code; in chat AIs re-send the strict instruction |
| AI writes "cinematic 4K shot of a sad…" | Skill not actually loaded (wrong chat, file not attached) | Start a new chat, re-attach/re-upload, re-send the ⛔ instruction (paths A/C) |
| Tags link to nothing in Higgsfield | Element name ≠ sheet-screenshot name | Rename the element to match the sheet name exactly, then re-paste |
| Output describes a character's face | Pre-flight skipped | Reply: *"Fix it by the skill: delete the description, tag every mention, behaviour only."* (Then check you're in the right/conversation with the file attached.) |

## The 30-second test

Send this to a freshly installed skill:

> Write an 8-second prompt: my hero `@char_raju` at `@loc_my-house` looks at an empty plate, disappointed. No sheets uploaded yet.

**Strict pass looks like:** 8s = 1 event only · no description of Raju's appearance anywhere · "disappointed" rewritten as behaviour (looks at the empty plate, shoulders drop, one long breath out) · every mention tagged · headcount stated ("exactly 1 person… and no others") · a lens named in the beat · a full locked `CAMERA & LOOK` block · AVOID ending with this scene's likeliest mistake · a note that sheets are needed before generating.

If you instead get a flowery paragraph with banned words, the skill wasn't loaded — reinstall per above.
