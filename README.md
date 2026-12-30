<p align="center">
  <img src="assets/hero-banner.jpg" alt="A film crew shooting on foot in a village lane at golden hour — soft red chillies in the foreground, camera operator and actor walking away into haze" width="100%">
</p>

<h1 align="center">🎬 Realistic AI Images</h1>

<p align="center">
  <strong>Turn any AI video generator into a full film crew — and make images and clips that look filmed, not generated.</strong><br>
  Powered by the <strong>AI Filmmaking Field Guide Skill</strong>: a strict, installable <a href="https://claude.com/docs/skills/how-to">Claude Skill</a> codified page-by-page from
  <em>The AI Filmmaking Field Guide</em> **+** <em>The Prompt Book</em> (56 prompts, collections A–F) by <strong>Sujal Jaiswar</strong> (creator of <em>Desi Superhero</em>) — **74 prompts in one merged library.**
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#see-it-in-action">See it in action</a> ·
  <a href="#the-18-templates">18 templates</a> ·
  <a href="#the-10-genre-looks">Genre looks</a> ·
  <a href="#worked-examples">Examples</a> ·
  <a href="docs/INSTALL.md">Install guide</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

<p align="center">
  <em>Specify everything that must not change. Describe only what must.</em>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/version-1.1.0-blue.svg" alt="Version 1.1.0">
  <img src="https://img.shields.io/badge/Claude%20Skill-SKILL.md-lightgrey.svg" alt="Claude Skill">
  <img src="https://img.shields.io/badge/Prompts-74%20(18%20templates%20%2B%2056%20Prompt%20Book)-brightgreen.svg" alt="74 prompts">
  <img src="https://img.shields.io/badge/Genre%20looks-10%20locked%20blocks-orange.svg" alt="10 genre looks">
  <a href="https://github.com/virajjaint27-maker/realistic-ai-images/actions/workflows/validate.yml"><img src="https://github.com/virajjaint27-maker/realistic-ai-images/actions/workflows/validate.yml/badge.svg" alt="Validate"></a>
</p>

---

<a id="quick-start"></a>
## The problem this skill kills

AI video models are fast, literal crews with **no memory, no cinematographer, and no director**. Left alone, everything they make drifts — faces change between cuts, rooms reinvent themselves, cameras turn glassy-smooth, and every clip slides back into the same glossy teal-and-orange advert.

This skill forces any AI to work the way a real shoot works:

- **Sheets give it a memory** — the same face, room and prop, copied every clip, tagged forever.
- **One locked look block** — one camera body, one lens kit, one grade, pasted word-for-word into every prompt.
- **Timecoded beats** — a lens in every beat, one physical detail per beat, events counted against duration.
- **Behaviour, not mood** — *"he looks at his empty hands, shoulders drop, a long breath out"* — never *"sad"*.

Result: clips that look **filmed, not generated** — and 40 clips that cut together as one film.

## ⚡ Quick start (60 seconds)

### Claude (proper Skill install)

1. Download [`dist/ai-filmmaking-field-guide.zip`](dist/ai-filmmaking-field-guide.zip) (or zip the `ai-filmmaking-field-guide/` folder yourself).
2. In Claude: **Settings → Capabilities** (enable code execution) → **Customize → Skills → + → Upload a skill** → select the ZIP.
3. Toggle it on, start a new chat, and ask for any film prompt. It triggers automatically — or invoke `/ai-filmmaking-field-guide`.

Full steps for Claude web, Claude Code, ChatGPT and every other AI: **[docs/INSTALL.md](docs/INSTALL.md)**.

### Any other AI (ChatGPT, Gemini, …) — no Skill feature needed

Attach [`dist/AI-Filmmaking-Field-Guide-STRICT-SINGLE-FILE.md`](dist/AI-Filmmaking-Field-Guide-STRICT-SINGLE-FILE.md) and send this as your first message:

> **You MUST follow the attached AI Filmmaking Field Guide skill very strictly — every rule, every block, in order, without improvising against it. If anything I say conflicts with the skill, the skill wins: correct it inside the output. No banned words, no describing faces the sheets show, no emotion adjectives — behaviour only. Run the pre-flight check before giving me any final prompt.**

Then give it your script scene-by-scene plus your sheet names (`@char_…`, `@loc_…`, `@prop_…`), one scene at a time.

## Before / after — feel the difference

A beginner writes a wish. The skill writes instructions the model can follow:

| ❌ Beginner prompt | ✅ Skill prompt (excerpt) |
|---|---|
| *"Cinematic 4K shot of a sad Korean woman in a taxi at night, beautiful, realistic, masterpiece."* | `@seo-hee` · `[0–3s]` 50mm through rain-speckled glass · `[6–8s]` 100mm macro, fingertip turning the pendant · Alexa Mini LF + Cooke Panchro/i · 24fps, 180° shutter, T2 · Vision3 500T grain · *"appear exactly as in her sheet; the tiny pendant stays small except in macro"* |

No tag → no time → no lens → no light source → four wishes. Every word above is an instruction.

<a id="see-it-in-action"></a>
## 📸 See it in action

Four frames, four rules — this is what "realistic" is made of:

<table>
  <tr>
    <td width="50%">
      <img src="assets/demo-character-sheet-face.jpg" alt="Character sheet panel 1: full-body front view of a boy in a faded blue t-shirt and red trousers on a plain light-grey backdrop, flat even light">
      <br><strong>L1 · The sheet is the actor's ID card.</strong><br>
      Panel 1 (front) of a character sheet — plain grey, flat light, unique marks, real wear. The full sheet adds the back panel and a large face close-up. In every later prompt: <em>tag, never describe</em>.
    </td>
    <td width="50%">
      <img src="assets/demo-location-classroom.jpg" alt="Village classroom interior with green walls, blackboard, wooden benches and hard morning sun pooling across the floor from a barred window">
      <br><strong>L1 · The window is your light map.</strong><br>
      One locked classroom: green walls, blackboard, benches, hard sun camera-right. Write the light once — <em>"window camera-right, hard morning sun, one key light"</em> — and the room never moves between cuts.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="assets/demo-three-plane-chase.jpg" alt="Worm's-eye view of a man leaping between rooftops against the sky, huge soft red chillies falling in the foreground">
      <br><strong>Three-plane rule · the biggest quality lever.</strong><br>
      Soft chillies (foreground) → sharp runner (subject) → hazy rooftops (background), shot from the ground at 50mm. No wide lens, no effects — angle + light + a real foreground object.
    </td>
    <td width="50%">
      <img src="assets/demo-product-perfume.jpg" alt="Luxury amber perfume bottle with matte black cap and blank gold label on black reflective surface with an orchid petal">
      <br><strong>Product lock · describe the material, not the category.</strong><br>
      Heavy glass, amber liquid, label facing camera and never covered, exactly two named lights. The camera <em>finds</em> the product — nobody presents it to the lens.
    </td>
  </tr>
</table>

<p align="center"><em>Demonstration images generated to illustrate the sheet and frame types codified in the guide — generate your own with the exact prompts in <a href="ai-filmmaking-field-guide/references/sheets-and-setup.md">sheets-and-setup.md</a> and <a href="ai-filmmaking-field-guide/references/templates-18.md">templates-18.md</a>.</em></p>

### Generic prompt pack vs. Realistic AI Images

| | Generic prompt pack | This skill |
|---|---|---|
| Prompt style | Wishes: *"cinematic, epic, 8K, beautiful"* | Instructions: body, lens, fps, shutter, light source, flaws |
| Faces | Described in words → drift every clip | Sheet + `@tag` → same face for 40 clips |
| Camera | "Handheld" (returns glassy gimbal) | Operator described: breathing float, focus hunting, late reframes |
| Pacing | 6 events in 8 seconds | Counted: 8s = 1 event, 15s = 3, dead air prescribed |
| Failures | Regenerate everything, hope | Symptom → cause line → change **ONE** line |
| Cost discipline | Full-price renders to test ideas | 480p tests, 2–3 takes, upscale only winners (~76% saved in the guide's worked example) |
| Output | One-off clips | A library + locked look that cuts as one film |

## How it works — the film stack

Every film has three layers. Confusing their jobs is how continuity dies.

| Layer | What lives there | Changes |
|---|---|---|
| **L1 · The Library** | Character, location & prop sheets. Who and where. | Built once, never changes |
| **L2 · The Look** | One locked block: camera, lens, light, grade, flaws. How it is filmed. | Pasted word-for-word into every prompt |
| **L3 · The Beats** | Timecoded actions. What happens. | The only part written fresh per clip |

```mermaid
flowchart LR
    A["1 · Story beats<br/>(plain words)"] --> B["2 · Sheets<br/>Lock the library"]
    B --> C["3 · Clip list<br/>Honest runtime"]
    C --> D["4 · Look block<br/>Lock it for the film"]
    D --> E["5 · Prompts<br/>Timecoded beats, all written first"]
    E --> F["6 · Generate 480p<br/>2–3 takes per scene"]
    F --> G["7 · Diagnose<br/>Change ONE line"]
    G --> H["8 · Upscale & lock<br/>Only the winner"]
    H --> I["9 · Edit<br/>Music · continuity · colour · B-roll"]
    I --> J["10 · Post / sell<br/>Note failures, repeat"]
```

The full 10-step pipeline, pacing tables and editing laws: **[docs/WORKFLOW.md](docs/WORKFLOW.md)** — and the enforceable version lives in [`SKILL.md`](ai-filmmaking-field-guide/SKILL.md).

### The Master Template (7 blocks, always in this order)

Models listen hardest to what comes first — so what must not break goes at the top:

1. **Header** — genre texture, real place, time, duration, shot count, dialogue status
2. **Cast & locks** — tags only, headcount, scale locks (*"appear exactly as in their sheets"*)
3. **Scene rules (LOCKED)** — layout, facing, three things that must never happen
4. **Beats** — `[0–2s]` size · lens · camera · physical action · one detail
5. **Lens & motion** — slow motion **ONLY** where marked; every other beat real speed
6. **Camera & Look (LOCKED)** — body, lens family, fps, shutter, T-stop, flaws, light, grade, grain
7. **Finish & AVOID** — realism clause, cultural anchor, 16:9, no text — then your failure list

The fill-in-the-blanks Master Template, Format A (Raw Village) and Format B (Tags & Shots): [`SKILL.md` §7](ai-filmmaking-field-guide/SKILL.md).

## 📦 What's inside

```
realistic-ai-images/
├── README.md                     ← you are here
├── LICENSE · NOTICE.md           ← MIT + attribution to the original guide
├── CONTRIBUTING.md · CHANGELOG.md
├── ai-filmmaking-field-guide/    ← THE INSTALLABLE SKILL (zip this folder)
│   ├── SKILL.md                  ← strict operating system for the AI
│   ├── agents/openai.yaml        ← optional Codex/GPT metadata
│   └── references/
│       ├── templates-18.md       ← 13 film + 5 product copy-paste templates
│       ├── prompt-book-56.md     ← Prompt Book A–F: 10 exact + 46 templates
│       └── sheets-and-setup.md   ← exact sheet prompts, Project setup, shortcuts
├── dist/                         ← release artifacts (single-file edition + skill ZIP)
├── docs/
│   ├── INSTALL.md                ← Claude / Claude Code / ChatGPT / any AI
│   ├── WORKFLOW.md               ← pipeline, pacing, coverage kit, editing laws
│   └── FAQ.md
├── examples/                     ← filled, ready-to-study examples
├── scripts/                      ← validate.py · build-single-file.py · package
├── tests/                        ← skill contract tests (run in CI)
└── .github/                      ← issue templates, PR template, CI validation
```

<a id="the-18-templates"></a>
## 🎞️ The 18 templates

Thirteen film, five product. Pick the closest kind of scene, keep its camera and look **exactly**, change only the story. Full prompts + how-to-use + why-it-works for each: [`references/templates-18.md`](ai-filmmaking-field-guide/references/templates-18.md).

| # | Template | Type | Duration | Test model note |
|---|---|---|---|---|
| 01 | One-take chase | Film · speed-ramp one-take | 15s | Seedance 2.5 (long single take) |
| 02 | Location montage | Film · establishing in close-ups | 5s | Happy Wan Prime / Seedance 2.5 |
| 03 | Everyday moment | Film · slice of life | 10s | Happy Wan Prime @480p |
| 04 | Slow-motion victory walk | Film · Format A procession | 10s | Happy Wan / Seedance 2.5 |
| 05 | Silent fight scene | Film · Format B, many shots | 15s | Happy Wan / Seedance 2.5 |
| 06 | Short reaction beat | Film · 6s character moment | 6s | Happy Wan Prime @480p |
| 07 | Slow-motion hero introduction | Film · entrance in close-ups | 6s | Seedance 2.5 / Happy Wan Prime |
| 08 | Deadpan comedy | Film · silent, Tags format | 9s | Happy Wan Prime @480p |
| 09 | Emotional drama | Film · grief / goodbye | 12s | Happy Wan Prime / Seedance 2.5 |
| 10 | K-drama romance | Film · dreamy trailer moment | 10s | Seedance 2.5 / Happy Wan Prime |
| 11 | Night street reel | Film · bikes, cars, neon | 5s/shot, build 8–12 | Per-shot, same look line |
| 12 | Horror · dark scene | Film · dread, storms, darkness rule | 8s | Happy Wan Prime |
| 13 | Flashback memory | Film · 90s film-memory grade | 8s | Seedance 2.5 / Happy Wan Prime |
| 14 | Product ad | Product · D2C / café / launch | 10s | Test 480p → final 1080p |
| 15 | Apparel hero film | Product · streetwear, front+back lock | 10s | Front + back reference |
| 16 | Sneaker spin | Product · shoes/bags, plinth turn | 8s | 3–4 angles + sole reference |
| 17 | Bottle & liquid | Product · perfume/drinks/skincare | 8s | Front + label close-up |
| 18 | Food & drink ad | Product · textures first, hands only | 8s | Packaging/dish reference |

Plus the author's exact 20-second one-take rooftop-chase prompt, annotated block by block, at the end of the templates file.

### ➕ Now merged: The Prompt Book — 56 more prompts (A–F)

The second book by the same author is folded into this skill as a production library with its own ID system, goal index and yellow-blank law (§7A). Full texts: [`references/prompt-book-56.md`](ai-filmmaking-field-guide/references/prompt-book-56.md).

| Collection | Contents | Count |
|---|---|---|
| **A · Desi Superhero Exact** | The Rooftop Chase, cliff jump, revolver-in-rain POV (focus-pull beats), rickshaw chase, cycle-shop brawl, flashback dissolve, paper-boat grief, hero's return, fight ground, wedding DJ | 10 |
| **B · Desi Superhero Templates** | Radio Uncle, friend arrives, hero introduction, wedding photobomb, stolen mojaris, lollipop kidnap, hand-pump childhood, daatun walk, old saloon montage | 9 |
| **C · Behind the Scenes** | Camera puja, costume continuity, candid sunscreen & face-wash product placement, forgotten-camera found footage | 5 |
| **D · Korean Drama** | Golden Hills trailer, hanok-alley collision, forensic lab, foam experiment, taxi at dusk, four funerals, the coffin ×2, height-mark flashback | 9 |
| **E · Night Street Reel** | The Wake one-take + 8 fast shots + 12 calm coverage shots (E10–E21 map 1:1 onto the 12-shot coverage kit) | 21 |
| **F · Product** | Streetwear puff-print film + streetwear commercial shot list (front/back print lock) | 2 |

**Selection rule:** goal index first (Prompt Book ID), Field Guide template when you want the clean blank lesson. Overlap map (chase, reaction, hero intro, night reel, apparel…) lives in `SKILL.md` §7A so the two books never fight.

<a id="the-10-genre-looks"></a>
## 🎨 The 10 genre looks

Pick one per film. Paste its block into every prompt; change only the action. Full camera/lens/light/grade specs and paste-ready blocks: [`SKILL.md` §10](ai-filmmaking-field-guide/SKILL.md).

Raw & Real (village/doc) · K-Drama Dream Trailer · Grounded Drama (grief) · Night Street Action · Thriller/Noir Two-Hander · Horror/Dark · Deadpan Comedy · Memory/Flashback · Montage/Music Video · Product Ad.

## 🧾 The sheets — your film's memory

| Sheet | Layout | Non-negotiables |
|---|---|---|
| **Character** | 3 panels: front full-body · back full-body · face close-up | Plain light-grey, flat even light, no text; the back panel saves your film; one outfit = one sheet = one element |
| **Location** | Exterior wide + room panels (or Angle A/B of one room) | Same materials + time of day; window = your light map; tag it in *every* beat |
| **Prop** | Isolated object, 2–4 angles at one scale | Seamless grey, macro texture, size next to a coin/hand; even a broom gets a sheet |

Exact copy-paste generation prompts for all three (+ new-outfit sheets): [`references/sheets-and-setup.md`](ai-filmmaking-field-guide/references/sheets-and-setup.md).

## 🔒 The strict rules (no negotiating)

<details>
<summary><strong>Click to expand the non-negotiables the skill enforces on the AI</strong></summary>

- **Tag, never describe.** Every mention of every character/location/prop carries its `@tag` — including inside beats. Describing a face a sheet already shows gives the model two sources and it blends them.
- **One body, one look block, per film.** Pasted word-for-word, unmodified, into every prompt. Change the genre by swapping *only* the look block.
- **A lens in every beat; 3–4 focal lengths per film, nothing else.** *"Nothing wider than 60mm, no distortion"* is one of the strongest anti-AI lines there is.
- **24fps + 1/50 shutter** (180° rule) as the base; slow motion marked **ONLY** where it belongs, real speed marked everywhere else. At 240fps, 1s on screen = 0.1s of life — do the maths.
- **Events are counted:** 8s = 1 event · 10s = 2 · 15s = 3 · 20s = 4 · 30s = 6. Too fast? Delete events, not adjectives.
- **Behaviour, not emotion.** Ceilings beat targets: *"the largest expression in the clip is one millimetre at the corner of his mouth."*
- **Banned words in prompts:** `cinematic`, `4K`, `8K`, `beautiful`, `masterpiece`, `epic` — wishes, not instructions. Replace each with a camera, a lens, a light, or a flaw.
- **Named imperfections.** Write the camera's mistakes (breathing float, focus hunting, late reframes) — flaws read as real; *"realistic"* alone reads as render.
- **One variable at a time.** A clip fails → name the symptom → change ONE line → regenerate. Regenerate the shot, never the sequence.
- **Test cheap:** 480p first, 2–3 takes, +2s handles, riskiest shot alone first. Upscale only winners.
- **Pre-flight check before spending credits** — consistency, structure, look, and budget boxes must all pass, or the prompt doesn't ship.

</details>

<a id="worked-examples"></a>
## 📚 Worked examples

Filled, end-to-end examples you can study or copy: [`examples/`](examples/README.md) — a one-take chase adaptation, a character-sheet build, a K-drama reskin, a product-ad transfer, and a failed-clip diagnosis (symptom → cause line → one-line fix).

## ✅ Quality gates

This repo validates itself. Before any PR merges:

```bash
python3 scripts/validate.py     # frontmatter, folder=name, 18 templates, fences, links
python3 -m pytest tests/ -q     # skill contract tests
bash scripts/package.sh         # rebuild dist/ single-file + skill ZIP
```

CI runs the same checks on every push (`.github/workflows/validate.yml`). The `dist/` artifacts are generated by `scripts/build-single-file.py` — never hand-edit them.

## 🛣️ Roadmap

- [x] v1.0 — Complete skill: SKILL.md, 18 templates, sheet prompts, single-file edition, validation + CI
- [x] v1.1 — **Merged *The Prompt Book***: +56 prompts (A–F) = 74-prompt library, goal-index selection, BTS mode, E-reel assembly system
- [ ] Community template submissions (see [CONTRIBUTING.md](CONTRIBUTING.md) for the required format)
- [ ] More filled examples per genre (horror, night-action coverage reel, apparel front/back lock)
- [ ] Tool adapters: Sora / Runway / Pika notes that map the same 7 blocks without changing the look law
- [ ] Translations of the sheet prompts + dialogue guidance (Hangul pattern generalized to other languages)

## 🤝 Contributing

Bug in a rule? A template that failed three times? A genre look worth locking? Read **[CONTRIBUTING.md](CONTRIBUTING.md)** first — template PRs must include the full prompt, the failure it fixes, and a pre-flight pass. Failed-clip diagnoses are gold: open a *Prompt failure* issue with the symptom and we diagnose it by the book (one line at a time).

Be kind, be specific, change one variable. 😉

## 🙏 Credits & license

- **Original sources:** *The AI Filmmaking Field Guide* **and** *The Prompt Book* (56 prompts, collections A–F) by **Sujal Jaiswar**, creator of *Desi Superhero* — production notes, sheets, prompts and camera rules codified here. This repo is a faithful merged skill edition of both books; see [NOTICE.md](NOTICE.md).
- **Skill packaging, validation tooling, docs and examples:** the contributors of this repository.
- **License:** MIT (see [LICENSE](LICENSE)) for the skill packaging and tooling in this repo, with attribution to the original guide as recorded in NOTICE.md. Please keep the credit line when you fork or ship your own films with it.

> *"Every film has three layers: the library, the look, and the beats. Specify everything that must not change. Describe only what must."*

<p align="center">
  Made strictly, one line at a time. ⭐ Star it if it saved your credits.
</p>
