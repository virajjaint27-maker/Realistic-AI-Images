# References — Sheet Prompts, Project Setup & Shortcuts

Source: *The AI Filmmaking Field Guide* by Sujal Jaiswar (Part 1 sheets, pp. 5–8, 10–16; glossary/plan p. 62).
Use these blocks exactly. Fill the subject details; change nothing else unless the user asks.

---

## A. Character sheet — exact generation prompt (p.11)

Run in: ChatGPT Images or Higgsfield image models. With a real face: attach it and add "use the face from the attached photo". Save as element `@char_<name>`; use that exact name forever.

```
Create a character reference sheet of a thin 10-year-old Indian village boy, messy curly black hair, big dark eyes.
Clothes: a faded royal-blue t-shirt, loose red cotton trousers, barefoot.
LAYOUT: one image, three panels side by side, separated by thin white lines.
Panel 1: full body, FRONT view, standing straight, arms relaxed at the sides, feet visible.
Panel 2: full body, BACK view, same pose — the back of the costume and the hair clearly visible.
Panel 3: large head-and-shoulders CLOSE-UP, facing the camera, neutral expression, eyes to the lens.
BACKGROUND: plain seamless light-grey studio backdrop. No props, no floor marks, no shadow on the wall.
LIGHT: soft, flat, even studio light from the front. No dramatic light, no colour gels.
REALISM: a real photograph. Unretouched skin with pores, dust on the feet, a faded, slightly stretched collar, sun-dark skin.
RULES: same person, same clothes, same proportions in all three panels. Neutral expression in every panel. No text, no labels, no watermark. 3:2.
```

Check before saving: same face in all three panels? Back complete? Any extra props? Regenerate until yes. Then name it, e.g. `@char_kid-blue`.

Rules behind it (p.10): plain light-grey backdrop + flat soft light (dramatic light gets baked into every later shot) · unique marks (wild curly hair, face shape) stop merging with others · costume details that drift must be ON the sheet (chest pocket, drawstring, back pocket) · read the sheet, not your memory ("barefoot, no sandals" — models love adding shoes) · back panel = the moment he walks away, the model no longer invents his back · face close-up is where likeness lives (pores/stubble/eye shape at that size keep close-ups on-model) · wear not dirt (pores, under-eye shadow, rolled sleeve, dust on a hem; perfect skin = AI).

## B. Same person, new outfit — exact prompt (p.12)

One outfit = one sheet = one element. Never ask the video model to change clothes inside a prompt. Make every outfit from the FIRST sheet. Naming: `@char_kid-green`, `@char_seo-hee-outfit-b`. Write in the script which outfit is worn in which scene (montage: time passes in the clothes).

```
Use the attached character sheet as the reference for the face, hair, skin tone, height and build.
Create a NEW character sheet of the SAME person — same face, same curly hair, same age — wearing different clothes: a faded green t-shirt with a chest pocket and navy-blue drawstring joggers, barefoot.
Same layout: three panels side by side — full body front, full body back, large face close-up.
Same plain light-grey background and the same flat, even light.
Change ONLY the clothes. Do not change the face, the hair or the body. Neutral expression. No text. 3:2.
```

## C. Location sheet — exact generation prompt (p.14)

Tag `@loc_home` in **every** shot that shows it, not just the first. Need another angle: attach this sheet, ask "the same room from the opposite corner" — never a brand-new room. Time-of-day variants: edit the same base image (morning/dusk/night), don't regenerate a new room.

```
Create a location reference sheet of a poor mud-house home in a North Indian village.
LAYOUT: one image. A large panel on the left and two smaller panels stacked on the right, separated by thin white lines.
Left (exterior): wide establishing view at eye level, daylight — clay-tile roofs, a thatched shed with a yellow tarpaulin, mud walls with pink-painted bases, a big stone basin in the courtyard, palm trees behind.
Top right (room 1): wide corner view — a rope charpai with a pink quilt, a wall niche with steel utensils, a clay pot, cow-dung cakes on the floor.
Bottom right (room 2): wide corner view — a mud chulha with steel plates, a bamboo basket, a small window with clay pots on the sill.
RULES: the same place, the same materials and the same time of day in every panel. No people, no animals.
LIGHT: soft natural daylight, the way it really falls through the doorway and the small window.
REALISM: a real photograph — cracked mud, soot, dust, worn wood, real wear. No text, no labels. 1:1.
```

Classroom variant rules (p.13): Angle A = wide master (blackboard, benches, window in one frame = your geography) · the window is your light map, write once and reuse ("window camera-right, hard morning sun, one key light") · Angle B = same room close/reverse, same wall colour/bars/benches · light falls the same way in both, identical for the whole scene unless story moves time · benches = free foreground · continuity anchors = small specific details the eye checks between cuts (tin roof, green walls, chart, board). PRO TIP: draw a floor plan (door, window, desk, who sits where) as a `LAYOUT (NEVER CHANGES)` block.

## D. Prop sheet — exact generation prompt (p.16) + checklist

Every object a character touches gets a sheet — even a broom (@prop_jhadu, red binding + loose bristles = identity; @prop_matchbox with big simple "SJ" label; @prop_bull-blade brushed metal, exact silhouette). Story props get four angles + how it hangs + macro texture + scale next to a coin/fingertip (the 100-won-coin lesson: measurements fail, known objects work). Isolated, never worn/held/next to another prop.

Checklist for a good prop sheet: plain white/grey background, soft light · two or more angles at same scale · isolated · texture/text close-up if it matters · size next to hand or coin for small things.

```
Create a product reference sheet of an old dented brass water pot (lota) with a green patina.
LAYOUT: two views side by side on one image, the same size and scale — front view and three-quarter side view. Optional: a third panel with a macro close-up of the dents and patina, and one next to a hand or a coin for size.
BACKGROUND: plain seamless white or light-grey. Soft, even studio light. Only a soft contact shadow.
ISOLATED: the object alone — not worn, not held, nothing else in the frame.
REALISM: a real photograph. Scratched metal, small dents, green patina in the grooves. If it has text or a logo, keep it big, simple and sharp: "SJ".
No labels, no watermark, no extra text. 3:2.
```

Prop state law: a prop that changes (lost button, opened letter) gets its state declared in every later clip: "…nothing else about it is changed." Text props: make letters/signs/labels as still images (ChatGPT Images), then use as inserts — video models garble text.

## E. Naming system (p.15) — decide the full cast list before any prompt

```
@char_seo-hee-outfit-a   person + state
@char_jaewon_old         person + age
@loc_hanokhall-main-funeral-hall
@prop_bikegta            object
```

Name people for who they are, never what they do in one scene. Tag objects as props, not locations.

## F. Project Instructions — paste into Claude/ChatGPT Project once (p.6)

This skill already behaves this way; this block is for setting up a dedicated Project per film/episode in Claude or ChatGPT. Replace the look-block line with your locked block, word for word.

```
You are the prompt writer for my AI film Desi Superhero — Episode 3. I will give you the full script scene by scene, and screenshots of my character, location and prop sheets with their names.
For every prompt you write:
1. Tag every character, location and prop with its exact name from the sheets (@char_hero, @loc_village-road, @prop_rope) — every single time it is mentioned. Never describe how they look; the sheets already show that.
2. Use this structure: texture line → LOCATION → CHARACTERS → RULES → STORY → SHOT 1, SHOT 2… (time, speed, lens, framing, action) → SOUND → CAMERA & LOOK → AVOID.
3. Write emotions as physical behaviour — what the face, hands and body do. Never write "sad" or "angry".
4. Paste my CAMERA & LOOK block word for word in every prompt: paste your locked look block here.
5. About one event every 2–3 seconds. Mark slow motion only on the shots that need it.
6. End with an AVOID list, including the mistake this exact scene is most likely to make.
Write one prompt per scene when I ask, ready to paste into Higgsfield.
```

House workflow (p.5), six steps every episode: ① open Claude/ChatGPT, one Project per film/episode — everything about the film lives in it ② give the whole script scene by scene (where everyone is, how they move/behave, the camera — behaviour not mood: "the clown is defeated — shoulders slumped, eyes on the ground, never looks at the kids") ③ upload sheet screenshots with names so it tags them (`char_kid`, `loc_classroom`, `prop_pendant` — same names as saved elements) ④ ask per scene ("Write the prompt for Scene 7") — it returns full prompt with @tags ⑤ copy into Higgsfield, verify each @tag links to the right element, fix any line you dislike — you are the director ⑥ generate cheap (480p, 2–3 takes), pick best, upscale only that one. Script detail law: too little ("Everyone is happy") → AI guesses "advert"; just right = place/time, positions, physical behaviour, camera (speed, lens, angle order) — Claude then turns exactly that into the prompt. Read every prompt before pasting: cut extra events, fix a lens, add an AVOID.

## G. Free-ChatGPT shortcuts (pp.7–8) — exact messages

### G1. Turn any prompt into YOUR video (p.7)
Pick the prompt closest to your idea (same kind of scene = best result), paste the message + that prompt into free ChatGPT, use what returns in Higgsfield (read once, fix what's off). Be specific second-by-second; changes = just reply ("make it 15 seconds", "add a slow-motion shot", "make it night").

```
Here is a video prompt that worked very well for me in Higgsfield. Study it carefully: the order of the blocks, how it describes the camera, lenses, speed, light, rules and the AVOID list.
Now write a NEW prompt for MY video in exactly the same structure and style. Do not change the style — only the story.
MY VIDEO: who is in it, where it happens, what happens from start to end, the mood.
LENGTH: 10 seconds.
MY TAGS: @char_raju, @char_amma, @loc_my-house, @prop_cycle. Use these tags every time someone or something appears. Do not describe how they look — my sheets already show that.
Give me only the final prompt, ready to paste.
PROMPT TO COPY:
paste the prompt from this book here
```

### G2. Make your own sheet from mine (p.8)
Upload one of the guide's sheets as the example (+ a face photo if you have one), send this, check (same face in all three panels? back complete?), save in Higgsfield as e.g. `@char_raju`. Locations/props: attach that sheet type instead, change "character" → "location"/"prop", describe place/object. Free-version limit: a few images/day — retry later or use a Higgsfield image model.

```
I'm attaching a character reference sheet as an example. Study its layout exactly: three panels side by side — full body FRONT, full body BACK, and a large FACE close-up — on a plain light-grey background, with flat, even studio light and no text.
Now create a NEW character sheet in exactly the same layout and style for MY character:
a 25-year-old village boy, thin, short curly hair, light stubble; faded blue shirt with rolled sleeves, brown trousers, rubber chappals, a red thread on his wrist.
If I attached a photo of a person: use the face from that photo.
Same person, same clothes in all three panels. Neutral expression. Looks like a real photograph. No text, no labels, no watermark.
```

### G3. Then make a picture/video with it (p.8)

```
Use the attached sheets for the look of my character and my location. Do not describe or change them.
@char_raju what he does, in one or two actions at @loc_my-house, time of day, light.
Copy the CAMERA & LOOK block from any prompt in this book here.
```

## H. B-roll block (p.41) — generate with every scene

```
B-ROLL BLOCK · 10s · no dialogue
[0-2s] Extreme macro, 100mm: fingertip turning the tiny wooden bird pendant.
[2-4s] Close-up, 85mm: rain on the taxi window, city bokeh.
[4-6s] Macro: hands folding a white envelope.
[6-8s] Insert, 50mm: dust drifting in a window light shaft.
[8-10s] Close-up: eyes lifting, one slow blink.
Same look block as the scene.
```

## I. Glossary (p.62) — use these terms exactly this way

Anamorphic — lens squeezing a wide image: oval bokeh, horizontal flares · Asset/element sheet — tagged reference image of character/location/prop, reused · B-roll — extra shots cut over the main story (hands, objects, places) · Bokeh — quality of out-of-focus background · Conformed — high-fps played at 24fps = slow motion · Coverage — all shots of one scene (wide, medium, close-ups, inserts) · Depth of field — how much of the frame is in focus, front to back · Dutch angle — tilted horizon; strong statement, usually ban it · Halation — red-orange glow around bright lights; only real film makes it · Handles — extra seconds at each end for clean cuts · Hero prompt — the one tested prompt setting a film's look; every other prompt copies its look block · Insert — close detail shot (letter, pendant, hand) · Kelvin (K) — light colour (3200K tungsten, 5200–5600K daylight) · Locked block — identical text pasted into every prompt of a film · Log/Rec.709 — log is flat for grading; Rec.709 is normal display colour · Motivated light — light with a visible/believable source · Practical light — a light you can see in shot (lamp, neon, candle) · Punch-in — sudden digital zoom into the frame · Rack focus — focus moving between planes in one shot · S-Cinetone — Sony's VENICE-inspired look for FX cameras · Shutter 1/50 — pairs with 24fps for natural film blur · Super 35/LF — classic film sensor vs large format · T-stop — aperture by real light through a cinema lens · Three-plane rule — soft foreground, sharp subject, readable background · Upscale — enlarging an approved 480p take to 1080p/4K.

## J. Your first film in 7 days (p.62)

Day 1 — write 6–8 story beats in plain words. Day 2 — make the character, location and prop sheets. Day 3 — pick a genre look, test it on your hardest shot. Day 4 — write every prompt with the 7-block template. Day 5 — generate at 480p, 2–3 takes per scene. Day 6 — upscale the winners, edit to music. Day 7 — post it; note what failed for next time.

Note on time (p.62): model names and prices change every few months. The craft — knowing the shot, locking what must not move, building the frame in layers, directing behaviour — does not. Sources in the guide: Higgsfield Creator Hub (Happy Wan guide, Cinema Studio 4.0, consistent characters/locations, avoiding distortion, product video guides, Dec 2026), Cooke Optics Panchro/i, Sony S-Cinetone/FX30/FX3, ARRI, Leitz Cine, Kodak, StudioBinder, Google Flow Help, plus the author's production notes and prompts.
