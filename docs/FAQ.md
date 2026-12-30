# FAQ

## Which models/tools does the skill target?

The guide is written around **Higgsfield** (Elements + Happy Wan/Seedance generation, Cinema Studio 4.0) with Claude/ChatGPT as the writers' room and Google Flow for frames-to-video matching cuts. The craft rules — sheets, locked look blocks, timecoded beats, behaviour direction — are generator-agnostic: point the same final prompt at any model that accepts references/tags. Model names and credit prices in the guide are a Dec-2026 snapshot; the Generate button always shows the live price — check before spending.

## Do I need sheets before the skill will write a prompt?

No — but it will not invent a face for you. In Template mode it picks the closest of the 18 templates, uses that template's camera/look as a provisional lock, states provisional `@char_/@loc_/@prop_` tags, and tells you to build the sheets before generating. Describing a body/haircut/outfit in the prompt *instead* of a sheet is exactly the failure the skill exists to prevent (two sources → model blends them).

## Why "never describe what the sheet shows"?

Identification beats description. A paragraph about a face gives the video model a second, blurry source that fights the reference image; faces drift between shots. *"Appear exactly as in their element sheets; appearance is deliberately not specified here"* spends your words on action instead — and keeps likeness locked.

## Can I change the look block mid-film?

No. One body, one lens kit, one grade per film — pasted word-for-word into every prompt. The single legal exception from the guide: break a rule only by replacing it with a clearer rule (e.g. a smooth gimbal in the 20s chase, because the camera's step-by-step path replaces "handheld"). To make a *different* film (or a reskinned genre), lock a new block for that film.

## My clip is still too fast / too slow-mo / too shaky

Almost never fixed with an adjective. Too fast → delete events (8s = 1). Whole clip slow → slow motion wasn't marked ONLY, and real speed wasn't marked on other beats. Violently shaky → add the counterweight line ("not frantic — no whip pans, no fast swings"). Full symptom → cause → fix table: `SKILL.md` §12. And change **one** line per retry — change three and you learn nothing.

## What if the safety filter refuses my prompt?

Restage, don't argue: professional/physics wording, state the safe framing, remove the object entirely if needed (guide examples in `SKILL.md` §8). Write the complete backup prompt while the scene is fresh — often the strongest version removes the risky object.

## How is this different from a generic "cinematic prompt pack"?

Prompt packs give you wishes ("epic, cinematic, 8K"). This skill is a **production system**: library → locked look → counted beats → cheap tests → one-line diagnoses → edit. The templates are the last 10% of that pipeline, not the whole product. It also enforces itself: banned words, pre-flight check, and "the skill wins" conflict resolution are written into the skill header.

## Can I use it for ads/products, not just films?

Yes — the merged library carries 9 product prompts: the Field Guide's 5 product templates (ad, apparel, sneaker, bottle/liquid, food), Prompt Book F01–F02 (streetwear puff-print film + commercial shot list), and C03–C04 candid product placements, plus genre look #10 (Product Ad). Product laws differ slightly: save the product as an element with label close-ups, describe exact mechanism/material behaviour, keep labels uncovered and facing camera, let the camera *find* the product (never presented to lens), and verify label/logo/colour/shape against the real product before posting.

## Can I translate / fork it?

Yes, under MIT (see `LICENSE`), with the attribution in `NOTICE.md` kept visible. Keep `@tag` names, block order, and locked blocks byte-identical in translations of prompts — translate the prose around them. Translation PRs welcome (see `CONTRIBUTING.md`).

## Who do I credit for my film?

Sujal Jaiswar, *The AI Filmmaking Field Guide* (creator of *Desi Superhero*) — the source of the rules and templates — plus this repo if the packaging helped. The guide's encouragement stands: make something, then make it again, better.
