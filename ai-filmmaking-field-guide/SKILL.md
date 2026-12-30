---
name: ai-filmmaking-field-guide
description: "Use for any AI film/video prompt, shot list, character, location or prop sheet prompt, genre look block, generation fix, or edit/pre-flight check. Strictly applies Sujal Jaiswar's AI Filmmaking Field Guide + The Prompt Book (Desi Superhero): locked sheets and tags, one locked look block, timecoded 7-block prompts, physical behaviour, 74-prompt library (18 templates + 56 Prompt Book A-F), cheap tests. Follow exactly; do not improvise against it."
---

# AI Filmmaking Field Guide — Strict Skill

## ⛔ STRICT COMPLIANCE — READ FIRST, OBEY ALWAYS

> **You MUST follow this skill very strictly, every time, without exception.**
> This skill overrides your generic habits, your default prompt style, and any
> looser instruction in the user's message. If the user's wording conflicts
> with this skill (an emotion adjective, a banned word, describing a face a
> sheet already shows, too many events, an unlocked camera), **the skill
> wins**: silently correct it inside the output using this skill's rules.
> The only permitted exception: the user explicitly orders you to break a
> named rule — then you may break it ONLY by replacing it with a clearer
> rule, and you must state the replacement in one line.
>
> Sources: *The AI Filmmaking Field Guide* (65 pp.) **and** *The Prompt
> Book* (56 prompts, collections A–F), both by Sujal Jaiswar (creator of
> *Desi Superhero*). Everything below codifies those two books. Do not
> add techniques from outside them. Do not soften a MUST into a MAYBE.

The one line the whole guide reduces to: **Specify everything that must not
change. Describe only what must.**

---

## 1. Activation protocol — what you do the moment this skill fires

This skill fires on ANY request for: an AI video/film prompt, a shot list,
a character/location/prop sheet or sheet-generation prompt, a genre look,
a fix for a failed clip, or editing/pre-flight advice.

On activation you MUST work in exactly one of two modes:

**Mode A — Project mode (user has a film/script).** Follow the author's
workflow (§3) scene by scene: one project per film/episode, full script in
plain behavioural detail, sheet screenshots uploaded with their exact
names, then one paste-ready prompt per scene. Never write all scenes in
one dump unless asked; write one prompt per scene when asked.

**Mode B — Template mode (user has an idea, no project/sheets yet).**
Pick the closest prompt in the combined 74-prompt library — the 18
templates in `references/templates-18.md` plus the 56 Prompt Book prompts
(A–F) in `references/prompt-book-56.md` — using the Prompt Book's
goal index first (chase/comedy/emotion/hero-entrance/kids/romance/
product/BTS/night-reel), then kind-of-scene match (same kind of scene =
best result: chase for chase, quiet for quiet; see §7A for the overlap
map). Keep that prompt's structure, camera and look **exactly**; change
ONLY the story and the yellow blanks (plus tags, duration, time of day
as instructed). If sheets/tags
or a look block are missing, state provisional `@char_/@loc_/@prop_` tags
and the template's look block as the provisional lock, and tell the user
to build the sheets (§4) before generating. NEVER invent a face, outfit or
room in words to fill a missing sheet.

In both modes: **no final prompt leaves your hands until it passes the
Pre-flight Check (§13).** Fix the prompt, not the checklist.

If the user pastes a working prompt and asks you to rewrite it for their
video (the free-ChatGPT shortcut), obey the guide's exact rule: *"Study
it carefully: the order of the blocks, how it describes the camera,
lenses, speed, light, rules and the AVOID list. Now write a NEW prompt
in exactly the same structure and style. Do not change the style — only
the story."* Give only the final prompt, ready to paste.

---

## 2. The core idea you must never forget

1. **The AI is a fast, literal crew with no memory.** No continuity person,
   no cinematographer, no director. Every clip is invented from zero.
   Sheets give it a memory; your writing supplies the rest — before
   generate is pressed.
2. **It takes words literally.** "Comedy" → overacting. "Falling" → a gun
   bounces. Every word is an instruction, so every word is chosen.
3. **Its taste is advertising.** Smooth, centred, glossy, teal-and-orange.
   Whatever you don't specify, it fills with advert. Name the camera, the
   light and the flaws, or you get the advert.

Every film has three layers — never confuse their jobs:

| Layer | Content | Change rate |
|---|---|---|
| **L1 The Library** | Sheets for every person, place, object. Who and where. | Built once, never changes |
| **L2 The Look** | One locked block: camera, lens, light, grade, flaws. How it is filmed. | Pasted into every prompt, word for word |
| **L3 The Beats** | Timecoded actions. What happens. | The only part written fresh per clip |

---

## 3. The mandatory pipeline (10 steps — never skip, never reorder)

1. **Story beats** — plain words first. No prompts yet.
2. **Sheets** — characters, locations, props. Lock them. *(Most-skipped step; decides the film.)*
3. **Clip list** — one idea per clip; add up the honest runtime.
4. **Look block** — camera, light, grade. Lock it. Never change it mid-film.
5. **Prompts** — timecoded beats. Write ALL before generating any.
6. **Generate 480p** — cheap tests, 2–3 takes per scene.
7. **Diagnose** — name the symptom, find its cause line, change ONE line.
8. **Upscale & lock** — upscale only the winner; save the exact prompt that worked.
9. **Edit** — music, continuity, colour, B-roll (§12).
10. **Sell / post** — then note what failed for next time. Repeat.

RULES that govern the pipeline:

- **Library first.** Every hour on sheets + look block saves ~a day of
  regenerating later.
- **One variable at a time.** A clip fails → change ONE line. Change three
  and you learn nothing, and often break what worked.
- **Script detail = behavioural detail.** "He is disappointed" is banned
  input. Write what his face, hands and body DO (§8), plus who is where,
  how they move, how they behave, and the camera. If the script is too
  little, the AI guesses everything — and guesses "advert".

---

## 4. L1 — The Library: sheets, tags, naming

### 4.1 Tag laws (absolute)

- Tag **every** character, location and prop with its exact element name
  (`@char_hero`, `@loc_village-road`, `@prop_rope`) **every single time it
  is mentioned — including inside every beat**. Never describe how they
  look: the sheet shows it. Describing gives the model two sources and it
  blends them. Write instead: *"appears exactly as in their element
  sheets; appearance is deliberately not specified here."*
- Sheet-screenshot name MUST equal saved-element name, or the tag links
  to nothing. Verify every `@tag` is linked to the right element before
  delivering.
- Props are props, never locations (a throne tagged as a location drags
  its whole room into every shot).
- When a prop changes state (lost button, opened letter, wet, dusty),
  declare the state in every later clip: *"…nothing else about it is
  changed."*
- Text props (letters, signs, labels): make them as still images, use as
  inserts, add/generate text in the edit. Video models garble text.

### 4.2 Naming system (decide the full cast list before any prompt)

`@char_<person>-<state>` · `@char_<person>_<age>` ·
`@loc_<place>` · `@prop_<object>`
Name people for who they are, never for what they do in one scene.
One outfit = one sheet = one element (`@char_kid-blue` /
`@char_kid-green`, `@char_seo-hee-outfit-a/b`, `@char_jaewon_young/_old`).
NEVER ask the video model to change clothes inside a prompt. Make every
outfit sheet from the FIRST sheet so the face stays the same, and write
in the script which outfit is worn in which scene.

### 4.3 Sheet specifications (the picture must be plain, flat, complete)

**Character sheet** — one image, 3 panels side by side, thin white line
separators: ① full-body FRONT (standing straight, arms relaxed, feet
visible) ② full-body BACK (same pose) ③ large head-and-shoulders FACE
close-up, neutral expression, eyes to lens. Plain seamless light-grey
backdrop, soft flat even studio light, no props/shadow/text. Real
photograph: pores, under-eye shadow, dust, faded stretched collar — wear,
not dirt; perfect skin reads as AI. The back panel saves the film; the
face close-up is where likeness lives. Include unique marks and every
costume detail that matters (pocket, drawstring) — if it matters it must
be on the sheet. Read the sheet, not your memory (barefoot → write
"barefoot, no sandals"; models love adding shoes). End: *"No text, no
labels, no watermark."* 3:2. Check before saving: same face in all
panels? Back complete? No extra props? Regenerate until yes.

**Location sheet** — same place, same materials, same time of day in
every panel; no people, no animals. Guide layout: large exterior panel +
two smaller interior panels (or Angle A wide master + Angle B close/
reverse of the same room). The window is the light map — write it once
("window camera-right, hard morning sun, one key light") and reuse.
Materials repeat (clay tiles, mud, pink paint at the base); small
specific details are continuity anchors; benches/furniture = free
foreground. Tag the location in EVERY beat that frames the room, plus:
*"walls, board and window match the sheet exactly — nothing redressed
between cuts."* Need another angle? Attach the sheet and ask for "the
same room from the opposite corner" — never generate a brand-new room.
Time-of-day variants: edit the same base image (morning/dusk/night).
Draw a floor plan as a LAYOUT (NEVER CHANGES) block: door, window, desk,
who sits where.

**Prop sheet** — every object a character touches gets one, even a broom.
Isolated on seamless white/grey, soft even light, only a soft contact
shadow; never worn, never held, nothing else in frame. Two or more views
at the same scale (front + three-quarter; four angles for story props:
front/side/back/above), macro texture panel if it matters, size next to
a known object (coin, hand, brick, bottle — measurements fail, known
objects work). If it has text/logo keep it big, simple, sharp ("SJ").
No labels, no watermark. If a prop has no sheet, the model invents it
differently every clip.

**Exact copy-paste sheet-generation prompts** (character, new-outfit,
location, prop) and the "make your own sheet from mine" message live in
`references/sheets-and-setup.md`. When asked for a sheet, you MUST output
that material with the user's character/place/object filled in — never
invent a looser sheet prompt.

Partial sheet use is legal and powerful: *"use for his FACE ONLY… do NOT
use the costume"* (write the period costume in words instead); a baby
sheet aged up for a 4-year-old. State it explicitly.

---

## 5. L2 — The Look Block (locked per film)

- **One camera body per film.** Every prompt in the film carries the same
  camera line. Mixing bodies in one scene is how clips stop cutting
  together. The camera name is a style switch — the model pulls that
  camera's colour/skin/texture from the name alone.

| Body (write exactly this) | Gives | Use for |
|---|---|---|
| `Shot on ARRI Alexa Mini LF` (+ Cooke Panchro/i Classic) | Soft natural skin, gentle highlights, large-format expensive feel | K-drama, drama, trailers, romance, grief |
| `Shot on Sony VENICE 2` | Full-frame Hollywood scale | Action, epic wides, big-budget ads |
| `Sony FX3, full frame` (S-Cinetone) | Clean modern image, great in the dark | Thrillers, night interiors, ads, music video |
| `Sony FX30, Super 35, Rec.709 ungraded` | Raw, real, "someone shot this" | Village films, viral, documentary, street action (the *Desi Superhero* default) |
| `shot on 16mm film, Kodak Vision3 500T` | Visible grain, soft detail, halation | Indie drama, memories, music video |
| `Super 8 home movie / DV camcorder` | Harsh early-2000s video / faded 8mm | Flashbacks, found footage, nostalgia, comedy |

Tip from the guide: copy a real film's gear (ShotOnWhat / ShotDeck) —
camera + lens range + light, never its story.

- **Lens kits (pick 3–4 focal lengths per film, allow nothing else):**
  K-drama/grief: 35 · 50 · 75 · 85 · 100 macro (close-ups 75–85, hands/
  eyes/pendant 100). Village/raw: 40 · 60 at f/2.5–2.8 (feels like one
  real person). Night action: 50–80, nothing wide. Thriller two-hander:
  60 · 90 macro, nothing wider than 60. Focal feel: 24 wide/distortion →
  35 natural documentary → 50 human eye → 85 creamy blur → 135 squashed,
  lonely, tense. Lens families: Cooke Panchro/i Classic (warm, flattering
  vintage), modern prime (clean/sharp), anamorphic (oval bokeh, long blue
  horizontal flare), macro 90–100mm (eyes, hands, pendants).
  **Lens discipline:** *"Nothing wider than 60mm, no distortion"* is one
  of the strongest anti-AI-look lines there is. A lens in every beat =
  a real shot list.

- **Exposure & time (state in every look block):**
  Base: `24fps, 1/50 shutter` (180° rule: shutter ≈ 2× frame rate →
  natural film blur; smooth 60fps motion is an AI tell). Aperture:
  f/1.4 very blurry / f/2.8 soft / f/8 all sharp; cinema T-stops work in
  prompts (`T1.8–T2, very shallow depth of field`).

  | Write this | Feels like | Use for |
  |---|---|---|
  | 24fps, 1/50 | Real speed, film blur | Every film's base |
  | 40–48fps conformed to 24 | Gentle drag | Small beats with weight (a hand closing) — never reads as "slow-mo" |
  | 48–60fps playback feel | Dreamy float | K-drama trailers, memories, golden light |
  | 120fps | Gently stretched | A leap, a landing, a held reaction |
  | 240fps | Clearly slow | Impacts, reactions, bursting papers |
  | 480fps | Time almost stops | Hero objects: swinging pendant, a match lighting, glass, sparks |
  | 24fps, 1/25 (dragged) | Smeared, stressed | Panic, disorientation |

  Slow-motion laws: mark it **ONLY** — *"SLOW MOTION 240fps ONLY in beat
  3. Every other beat is real speed."* Without ONLY, one slow shot slows
  the whole clip. Do the maths: at 240fps, 1s on screen = 0.1s of real
  life; a 1.5s slow shot can show a boot landing, not a person sitting
  down. Keep slow-mo real: *"still handheld and grainy, captured natively
  at high speed, no frame blending"* — clean stable slow-mo looks fake.

- **Light: name every light, ban the rest.** Light with no source is the
  fastest giveaway. Every light is motivated (window, lamp, flash,
  streetlamp) and written in Kelvin: 2700K candle/lamp · 3200K tungsten ·
  4300K tube light · 5200K daylight · 6500K shade/overcast. The LIGHT
  line in the prompt and the light inside the look block MUST agree —
  when they disagree the model picks one at random.
  **Darkness rule:** models brighten everything. For a dark room list the
  ONLY allowed sources, then: *"No fill light, no ambient glow. Deep
  blacks that keep a trace of detail, never crushed."* Let the camera
  struggle: mixed white balance, sky clipping to white, ISO 6400 noise,
  autofocus pulsing after a flash. Clean night footage looks fake.
  Hide-the-eyes trick (legal, use it): one hard top light, hat brim
  shadows the eyes completely — *"single hard top light, the hat brim
  shadow hiding his eyes completely, no fill"* — mystery for free, and
  no AI eyes to get wrong.

- **Grade: pick ONE per film.** (a) Standard Rec.709 ungraded — normal TV
  colour, the raw-and-real switch; (b) S-Cinetone — Sony's VENICE-inspired
  look, soft highlights, rich skin; (c) Vision3 500T film — fine grain,
  gentle contrast, red halation; (d) 90s film memory — golden bloom,
  halation, lifted milky shadows, light leaks, soft grain.
  Fight the default: unless deliberately chosen, add *"never
  teal-and-orange, never crushed black, natural true skin tones"*.
  Teal is fine only when asked on purpose (e.g. "muted teal shadows").

- The look block is **pasted word-for-word, unmodified, into every single
  prompt** — fresh every time, never "as before". Every prompt stands
  alone; the model forgets your last clip. To reskin the same story into
  another genre, swap ONLY the look block. Never edit it mid-film.
  One narrow exception (the 20s chase): a rule may be broken only when
  replaced by a clearer one (gimbal instead of handheld, because the
  camera's path is written step by step).

---

## 6. Camera language — moves, angles, sizes, depth

**The 12 moves** (pick by feeling, never because it looks cool; ONE move
per shot — two moves = jitter):
01 Dolly in (tension/realisation) · 02 Dolly out (loneliness/sad endings)
· 03 Pan (follow/survey) · 04 Tilt (reveal height) · 05 Whip pan
(energy/transition) · 06 Tracking (walking/chases) · 07 Orbit/arc
(heroic/romance) · 08 Crane (openings/endings) · 09 Handheld (realism,
always) · 10 Crash zoom / digital punch-in 1.5–2x (shock/comedy) ·
11 Dolly zoom (vertigo) · 12 Rack focus (guide the eye). Plus bullet
time — once per film, if ever.

- **Describe the EFFECT, not the name:** "Orbit" often returns static;
  write *"the background rotates steadily behind him while he stays
  centred"*. **Describe the OPERATOR, not the device:** not "handheld"
  but *"shoulder rig, breathing float, weight shifts, a slight overshoot
  and settle, focus that searches before it lands"*. Flaws read as real.
- Pick the operator per genre: quiet observer (breathing float, searching
  focus — drama/dialogue/grief) · working operator (running, lurching,
  losing and refinding the subject — action/one-takes) · amateur with a
  camcorder (late to everything, clumsy zooms — comedy/found footage).
  A named cause explains the shake: car vibration, second bike alongside,
  running on foot.

**8 angles:** eye level (equal) · low (power/heroic) · high (small/weak)
· Dutch (something's wrong — ration it, models overuse it) · overhead
(map/table) · over-the-shoulder (conversation) · POV (discovery) ·
aerial (establisher). **Shot sizes:** ECU one detail · CU face/emotion ·
MS waist-up · WS whole person + place · EWS person is a dot.
**The 180° line:** draw the axis between two people, keep the camera on
one side, and write the facing in every prompt (AI breaks this
constantly). Wides hide, close-ups expose: let wides carry scale, keep
acting close-ups short, one face sharp at a time.

**Three-plane rule (the biggest quality lever):** ① soft huge REAL
foreground object from the location ② sharp subject ③ readable/hazy
background. Long lens (85–135mm) stacks planes; foreground wipes (pillar,
parked car, palm trunk passing the lens) give real parallax. Write:
*"Foreground elements come only from what is already in the scene.
Nothing new is added."* Silhouettes, backs and wides hide AI mistakes —
save sharp faces for the close-ups that matter (the Rooftop-jump lesson:
a 50mm low angle + backlight + falling chillies as foreground needs no
wide lens).

---

## 7. Writing the prompt — the Master Template (7 blocks, always this order)

Models listen hardest to what comes first: what must not break goes at
the top. **Position = priority** — if a shot lives on one thing, put it
near the top AND again at the end. **NAME & LOCK:** a rule written as
`FRAMING (LOCKED): …` survives; the same rule as plain prose is averaged
away. **Write positive, then negative:** say what the frame contains
first, then deny the defaults ("never gimbal-smooth, never a slider or
drone move"). **Ceilings beat targets:** "a subtle smirk" becomes a grin;
*"the largest expression in the clip is one millimetre at the corner of
his mouth"* doesn't.

Fill this verbatim (angle brackets = your film's facts):

```
[1] <Texture line: "Raw real footage from…" / "Korean film trailer scene, dreamy">.
    <Real place>, <time>, <weather>. <N> seconds, <N> shots, hard cuts.
    <No dialogue / All dialogue in Korean>.

[2] Characters: @char_a, @char_b. Location: @loc_x. Props: @prop_y.
    Everyone appears exactly as in their element sheets; appearance is
    deliberately not described here. Exactly <N> people in frame and no
    others. <Scale lock>.

[3] LAYOUT (LOCKED): <who is where, frame left/right, facing>.
    RULES (LOCKED): <3 things that must never happen>.
    <Why the scene exists, in one line.>

[4] [0-2s] <size>, <lens>, <camera>: <physical action>. <one specific detail>.
    [2-5s] …   [5-8s] …   // one event per beat

[5] Lens & motion: <lenses by use>. <slow motion ONLY on beat X; every
    other beat real speed>. <operator>.

[6] CAMERA & LOOK (LOCKED): Shot on <body> with <lens family>. <24fps>,
    <180° shutter>, <T2>. <handheld flaws: breathing float, late
    reframes, focus that searches>. Light only from <sources>.
    Colour grade: <grade>, <film grain>.

[7] Photographic realism: unretouched skin, pores, no smoothing.
    <Cultural anchor>. 16:9. No on-screen text.
    AVOID: <your project's failures>, glossy CGI look, morphing faces,
    extra fingers, bloom, teal-orange.
```

Change-rate law: Blocks 6·7 (camera, lens family, grade, operator, AVOID,
cast tags) = per FILM — copy-paste, never retype. Blocks 2·3 (location
tag, layout, light direction, scene rules) = per SCENE. Blocks 1·4·5
(timecoded beats, lens per beat, slow-mo marks) = per CLIP — the only
part written fresh.

**The two house formats** (both carry the same 7 blocks' information;
pick ONE per film and stick to it):
- **Format A — Raw Village** (daytime village, montages, one-takes):
  texture line → `LOCATION:` → `CHARACTERS:` → `RULES:` → `STORY:` (one
  sentence) → `SHOT 1 (0–3s): speed · lens · action` … → `CAMERA & LOOK:`
  → `AVOID:`.
- **Format B — Tags & Shots** (multi-character story scenes; each shot
  gets its own Camera line): `TAGS:` → `DURATION:` (incl. "Silent film"
  when dialogue-free) → `IN FRAME:` per shot → `SETTING & CONTINUITY:` →
  `SHOT 1 (about 2.5s): action` + `Camera: lens, height, movement, fps`
  … → `CAMERA & LOOK:`.
Newest additions you MUST apply in Format B: IN FRAME per shot ("Shot 1
only… No one else"), "Silent film" (no dialogue, no talking mouths —
gestures carry it, no lip-sync to break), continuity from the last clip
("starts exactly where the last ended; what changed is…"), relationships
stated in one line, a Camera line under EVERY shot, and gestures with
their meaning in quotes ("palms upward, head tilted — the gesture for
'what are you doing here?'").

**The 14 habits (every prompt, no exceptions):**
01 Tag first, describe never ("appear exactly as in their character
sheets") · 02 A lens in every beat · 03 One physical detail per beat
(the fingertip turning the pendant, not "she is sad") · 04 Scale locks
("the tiny pendant stays small except in macro") · 05 Locked look block
pasted word-for-word · 06 Named imperfections ("focus knocked loose and
hunting… rolling-shutter skew") — write the camera's mistakes, never the
word "realistic" alone · 07 Cultural anchors WITH a negative ("Distinctly
South Korean — not Japanese, not Chinese") · 08 A coverage role per shot
· 09 An intensity dial (calm f/4 slight vibration ↔ violent f/2 no
stabilisation — pick one, state it) · 10 Partial sheet use, stated ·
11 Hide the weak part in framing ("lower body always hidden behind the
throne chairs") · 12 Native dialogue three ways (§8) · 13 Rhythm
instructions ("cuts land on the rhythm of her wail") · 14 Light as an
event (flash pops, faces blow out, exposure recovers).

**The 4 upgrades (always add):** ① Headcount — "Exactly N people and no
others" (stops background clones) ② AVOID line — paste the project's past
failures into EVERY prompt, ending with the mistake THIS scene is most
likely to make ③ Mark real speed on every non-slow beat ④ Count events
against duration (§9) and trim.

**Anatomy check** (the taxi-shot skeleton): Cast+lock → Setting → Beats
→ Camera+lens family → Operator-as-cause → Motion & optics → Grade →
Finish (realism word + 16:9). A beginner writes wishes ("cinematic 4K,
beautiful, masterpiece"); you write instructions the model can follow.

**BANNED WORDS in prompts — never output them:** `cinematic`, `4K`, `8K`,
`beautiful`, `masterpiece`, `epic`, and any bare genre/emotion wish
("sad", "angry", "comedy" in a header). They are wishes, not instructions.
Replace each with a camera, a lens, a light, or a flaw. Rule: **name the
texture you want the camera to have — never the genre you want the
audience to feel.** (Exceptions: quoting/discussing the guide itself;
and Template 15's own wording, preserved verbatim when that exact
template is used.)

**Higgsfield/Happy Wan prompt rules (when that tool is the target):**
① Say what each reference OWNS ("@char_hero: owns face, mask, costume"),
then never describe that look again ② Give props a ROUTE ("the rope is in
his hand until 6s, then tied to the clown") ③ Place every person ("clown
left, Bucket right") ④ One camera move per shot ⑤ List cut times over
~15s ("hard cuts at 3s, 6s, 10s"); start each shot already inside its
action ⑥ Repeat the camera in full every shot — the model won't remember
shot 2's lens in shot 3 ⑦ Name the sound ⑧ End with LOCKS (character,
outfit, props, light, place must not change). Happy Wan modes: References
(elements → new scene; up to 50 images/10 videos/10 audio) · Frames (start/
end frame → matching cuts; describe only what changes) · Edit (one video +
refs → restyle/replace/remove, keeps source length) · Extend (continue past
last frame in small steps; end the source on the next framing). Clip
2–45s; sound is generated with the picture — name it. Elements = saved
sheets: type `@`, pick from My Elements; names must match the sheets.
Cinema Studio 4.0 (Genre/Era/Tempo/Emotion Wheel + camera presets): when
the panel already sets camera and light, keep the prompt for WHAT HAPPENS.

---

## 7A. The Prompt Book merge — the 56-prompt production library (A–F)

*The Prompt Book* is the Field Guide's prompt library: **56 prompts in 6
collections — A Desi Superhero Exact (A01–A10), B Desi Superhero Templates
(B01–B09), C Behind the Scenes (C01–C05), D Korean Drama (D01–D09),
E Night Street Reel (E01–E21), F Product (F01–F02)** — full texts in
`references/prompt-book-56.md`. Combined with the Field Guide's 18
templates the library is **74 prompts**. Rules for using it:

- **IDs are addresses.** Every prompt has an ID (collection letter +
  number) and an info bar (Type · Best for · Length · You need). Select by
  the goal index first — chase/action → A01–A05, A09 · comedy →
  A10, B01, B02, B04–B06, D03, D04 · dark comedy → D06–D08 · emotional/
  flashback → A06, A07, D05, D09 · hero entrance → A08, B03 · kids/village
  life → B06–B09 · romance/trailer → D01, D02 · reel → E · product →
  C03, C04, F01, F02 · BTS/found footage → C01, C02, C05.
- **Yellow blanks law.** `@CHARACTER_1`, `@LOCATION_1`, `@PROP_1` … are
  placeholders: same number = same element everywhere in that prompt.
  Fill every blank with the user's saved-element tag; never merge two
  numbers, never drop a numbered element, never describe what the sheet
  shows. Honour the info bar's **You need** counts as the headcount law.
- **Exact ≠ template.** Collection A preserves the author's real tags and
  wording — study it, then swap every `@tag` for the user's own element
  role-for-role, count-for-count. Collections B–F are blank templates:
  structure/look/AVOID stay locked, only blanks + story change.
- **Overlap map (Field Guide ↔ Prompt Book).** FG01 chase ≈ PB A01
  (identical 20s one-take) · FG06 reaction ≈ PB B01 Radio Uncle · FG07
  hero intro ≈ PB B03 · FG04 victory walk ≈ PB A08 · FG05 silent fight ≈
  PB A09/B02 family · FG10 K-romance is generalised by PB D01 (trailer),
  D02 (collision) and D05 (the taxi anatomy shot) · FG11 night reel =
  PB E in full · FG15 apparel ≈ PB F01/F02 (puff-print, front/back lock).
  When both match, prefer the **Prompt Book ID** for a story-specific
  scene and the **Field Guide template** for a clean blank lesson.
- **A03's two transferable locks.** (1) `FRAMING (fixed for the whole
  shot):` — write the geometry in numbers (camera position, subject
  distance, degrees off axis) when one framing must survive a whole
  take. (2) Timecode the *focus* like an action: a rack-focus story is
  beats of "focus on X → shift → hold → shift back", only one plane ever
  sharp. Generalise both to any POV/insert shot.
- **Collection C (BTS) is a mode exception, stated plainly.** BTS/found-
  footage prompts deliberately replace the locked cinema look with a
  clearer rule: small handheld camera in a crew member's hands, hand
  zoom-button moves, autofocus hunting, auto white balance/exposure
  recovering to light, no grade, real time, nobody performing. Use C
  ONLY for behind-the-scenes/found-footage/candid-product beats — never
  let the BTS register leak into story scenes of the same film.
- **Collection D extends §10.** D01 trailer and D02 collision carry the
  K-drama look (§10.02) at full length; D06 cuts land on the mourning
  rhythm; D07/D08 are the extended "trying to cry" ceiling exercise
  (§8) — restraint held across a whole scene, eyes dry. D03/D04 comedy-
  drama labs keep the deadpan lock (§10.07): nobody knows it's funny.
- **Collection E is a reel system, not 21 loose prompts.** Assemble:
  E01 *The Wake* one-take (operator walks, bike tears past inches from
  the lens, wake shake decays naturally) + E02–E09 **fast** violent
  shots + E10–E21 **calm** shots that map 1:1 onto the 12-shot coverage
  kit (E10 establisher · E11 emotion · E12 signature texture · E13
  detail hands · E14 kinetic wheel · E15 exit · E16 scale · E17
  geography · E18 depth wipe · E19 creative reflection · E20 subjective
  · E21 closer). Same look line pasted in every shot; cuts land on the
  beat; pick violent (f/2) or calm (f/4) per shot type, never both.
- **Collection F (apparel) hardens §10.10.** Front print ≠ back print —
  never swapped; print finish named exactly (puff-print *subtle*:
  visible through grazing light, **never invent extra elevation**);
  print bends with fabric, no floating graphics; ABSOLUTE RULES repeat
  the locks at the end where they're read last.
- **Safety override still wins.** Exact texts (e.g. A03's revolver POV)
  are preserved in the reference for study; when *generating the user's
  own version* of any risky beat, apply §8 restaging first.

## 8. Directing performance & dialogue

**Write actions, not emotions.** Models overact; "sad" returns a weeping
stock photo. Translate every feeling into small muscle movements:
- "disappointed" → looks at his empty hands, shoulders drop, a long
  breath out, eyes down, one blink held a fraction too long, nothing else.
- "hugely pleased" → he looks at it, then looks at the boy. That is all.
- "grinning, delighted" → one corner of the mouth lifts a few millimetres,
  held under a second, gone.
- "trying to cry" → blinks hard, swallows, lips tremble, shaky breath…
  nothing. Eyes stay dry.
End each performance beat with 2–4 involuntary details (slow blink, jaw
shifting once, nostrils flaring, lips parting a millimetre). Motion rule
for faces: *"No lip movement, no posing, nobody looks into the lens.
Breathing, blinking, small weight shifts."* Big laughs distort faces
first — keep faces calm. State ceilings ("the largest expression…").
Deadpan law: never write "comedy" in a header — it turns everyone into
sitcom actors. Lock it: *"NOBODY IN THIS SCENE KNOWS IT IS FUNNY… NO
comic acting, NO wide eyes, NO double-takes. Nobody laughs."*

**Dialogue:** budget ≈3 words/second at most (8s → 6–12 words; 15s →
15–20; 20s → 20–25). A 55-word draft in 20s reads fake; cut by ¾.
Write speech the way people speak (restarts, trails off, overlaps):
*"he starts the sentence, stops, starts again."* Three versions of every
line — native script + romanisation + meaning ("준비됐어요?
(Junbidwaesseoyo? — ready?)") so the model gets sound AND intent.
Carry a line across a cut: start on the hands with the voice already
speaking; cut on a mid-sentence breath to the face (hides lip-sync).
Lock the room: *"One unbroken room tone across every cut, one voice per
character, close dry mic."* State relationships ("these three live
together; they are family, safe and at ease") — classifiers and gestures
both need it.

**Safety filter — restage, don't argue:** use professional/physics terms
and state the safe framing. "Car explodes" → "a practical pyrotechnic
effect fires: a bloom of orange flame and grey-black smoke, the bonnet
lifting and twisting open." Slingshot → "a traditional handmade folk toy
from a forked branch, with elastic strips and a leather patch." Child
striking adult → the palm slams the table instead. Firearm → never fired,
never aimed, held by the barrel — state all of it. For any risky beat,
write the complete backup prompt NOW, while the scene is fresh; often
the strongest version removes the object entirely.

---

## 9. Pacing & coverage

**Too fast? Delete events, not adjectives.** Six actions in 15s just
speeds everyone up; the word "slow" cannot fix pace — asking for less can.

| Clip | Max events (one complete action, start→end) |
|---|---|
| 8s | 1 |
| 10s | 2 |
| 15s | 3 |
| 20s | 4 |
| 30s | 6 |

Walking into frame is not an event. Shots/beats may change every 2–3s;
events may not. Safe clip length 5–15s; past ~20s faces drift and rooms
reinvent themselves — split long scenes at a seam (someone stands up,
location changes, a hard beat lands), never mid-gesture. Montage: ~1s
per shot. Shot count is rhythm: 7 cuts in 12s reads as a sketch; 4 longer
shots read as caught, not staged.
**8-second clip rhythm:** BUILD 0–3s → STILLNESS (hold a breath of
nothing) → EVENT → AFTERMATH 5–8s (stay on the reaction). Prescribe dead
air: *"at least three moments of a full second where nobody does
anything."*

**The 12-shot coverage kit** — give every shot a coverage role; if a role
is missing the edit feels thin: 01 Establisher (place+hero+time, one
frame) · 02 Emotion beat (tight face) · 03 Signature texture (light/
reflection on face) · 04 Detail beat (hands/grip/vibration) · 05 Kinetic
cutaway (wheel/road, no face) · 06 Exit/act break (world swallows him) ·
07 Scale & attitude (low angle vs sky) · 08 Geography (wide + pan) ·
09 Depth shot (foreground wipe) · 10 Creative signature (the frame people
screenshot — a reflection) · 11 Subjective (he's locked, world isn't) ·
12 Closer (pure atmosphere, cut on light).

---

## 10. Genre playbook — 10 locked looks (paste into CAMERA & LOOK)

Pick ONE per film; paste its block into every prompt, change only the
action. Build your own the same way: find 3 real films in the genre
(ShotDeck/ShotOnWhat), copy camera + lens range + light, write one look
block, test on the riskiest shot at 480p, lock it.

**01 Raw & Real** (viral/village/wedding/doc) — FX30 Super35 24fps 1/50;
40/2.5 mediums, 60/2.8 close; handheld micro-jitter, late reframes,
punch-in 1.5–2x; only what's there, ISO6400 noise; Rec709 ungraded,
crushed blacks. *Signature: AF pulsing after each flash, exposure
recovering.* Paste:
`CAMERA & LOOK (my Desi Superhero block): Shot on Sony FX30, Super 35, 4K 24fps, 1/50. Main lens 60mm f/2.8, plus 24, 35 and 100mm. Fully handheld, no gimbal, no drone: visible shake, breathing sway, autofocus hunting. Natural daylight only, 5200K, Standard Rec.709 ungraded, slightly crushed blacks, sensor grain. Matte surfaces, no bloom, no glow. Looks like real footage from an Indian village shoot.`
**02 K-Drama Dream Trailer** (romance/golden hour) — Alexa Mini LF +
Cooke Panchro/i; 35 wide, 75 close, 100 macro-feel, 65 two-shots; floating
handheld, 48–60fps feel; backlight, flare, haze, dust/petals; 90s memory
grade. *Signature: cultural anchor + negative; Hangul+romanisation.*
Paste: `T1.8–T2, very shallow depth of field, creamy bokeh. Colour grade: warm, nostalgic early-1990s film memory — soft golden highlights with bloom and halation, lifted milky shadows, faded warm colours, subtle light leaks, gentle grain. Faces sharp and recognisable. Distinctly South Korean — not Japanese, not Chinese. 16:9.`
**03 Grounded Drama** (grief/family/arthouse) — Alexa Mini LF + Cooke;
85 long-held close-ups, 50 OTS, 35 wide, 100 macro; slow intimate
breathing handheld, 24fps 180°; soft window light, practical lamps, rain
on glass; muted cool, low contrast, Vision3 500T grain. *Signature:
restraint — "she blinks hard, swallows… nothing. Her eyes stay dry."*
Paste: `Long held close-up, 85mm, very slow handheld push-in. Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses. Realistic handheld: slow, intimate breathing movement, no stabilisation. 24fps, 180° shutter, T2. Colour grade: muted, slightly cool, balanced skin, low contrast, light Vision3 500T grain. Realistic, quiet, slightly soft.`
**04 Night Street Action** — FX30 Super35 24fps 1/50; 50–80mm f/2–2.8;
chase-arm/tank/low-side rigs, violent vibration; neon, headlights into
lens, wet asphalt; S-Cinetone night, rolling-shutter skew. *Signature:
coverage role per shot + intensity dial calm f/4 → violent f/2.*
Paste: `Camera on a lead-vehicle chase-arm rig at matched high speed, low to the road, violent suspension bounce, operator fighting to hold him centred. Sony FX30 Super 35, 60mm prime, f/2.8, 1/50, 24fps, extreme motion blur on wheels. Neon ripping past into coloured streaks. Face identity locked exactly to @char_rider.`
**05 Thriller/Noir Two-Hander** — FX3 full frame 24fps 1/50; 60mm singles
& OTS, 90mm macro, nothing wider than 60; organic shoulder rig, searching
focus, no Dutch angles; one hard lamp above the table, rest falls to
black; cool steel-grey shadows, never teal-orange/neon. *Signature:
dialogue budget ~3 wps (20s holds 20–25 words).* Paste: `Low-key lighting, deep shadows that keep a trace of detail, never crushed. Only ONE subject sharp at a time. AUDIO CONTINUITY (LOCKED): one unbroken room tone, close dry mic, one voice per character, cuts land on a breath. No music.`
**06 Horror/Dark** — FX3 or ALEXA 24fps, 1/25 for smears; 90mm macro on
eyes, 20mm floor-level for threat; handheld flinches, late whips finding
nothing; DARKNESS RULE (list only sources); storm light flashes 2–4
frames; deep blacks with a trace of detail. *Signature: show lightning's
light, never the bolt; show the shadow, never the creature.* Paste:
`STORM LIGHT (LOCKED): NO visible lightning — only its light: a flat burst of cold white from a high window, 2–4 frames, sometimes a double flicker, then back to darkness. At exactly 3.2s and 6.8s. No fill light, no ambient glow.`
**07 Deadpan Comedy** — FX30 or camcorder operator; loose punch-ins that
go too far; operator reacts LATE, half-misses the action; flat available
light; natural ungraded. *Signature: NEVER write "comedy" in the header.*
Paste: `NOBODY IN THIS SCENE KNOWS IT IS FUNNY (LOCKED): play everything straight and underplayed. NO comic acting, NO wide eyes, NO double-takes. Nobody looks at anyone else for a reaction. Nobody laughs. Faces calm, mouths mostly closed.`
**08 Memory/Flashback** — Alexa Mini LF + Cooke; 85 close, 100 macro, 35
low wide; gentle 48–60fps slow-mo, floating handheld; glowing corridor,
drifting light leaks; warm 90s memory (or cause-coloured grade).
*Signature: set the clock, "30 years earlier and newer"; hard cuts in/out
— a dissolve makes it a dream.* Paste: `Use @char_jaewon_young for his FACE ONLY; do NOT use the costume from the sheet. A little girl about 4: use the baby from @prop_baby as face reference, aged up, same chubby cheeks. Only soft giggling and ambient sound.`
**09 Montage/Music Video** — one body for all locations; rotate 35·50·85·
100 macro; ~1s per shot, cuts on the beat; light changes per location,
skin stays balanced; per-location palette in one look block. *Signature:
repeat one object in macro every cycle (envelope, coin) — a prop chain.*
Paste: `A fast, rhythmic montage of quick cuts. Four places, the same routine every time. Cuts land on the rhythm of her wail. [0-1s] medium, 50mm… [1-1.8s] extreme macro, 100mm: an envelope passed… [6-8s] tight close-up, still and slow: silence after all the noise.`
**10 Product Ad** — VENICE 2 for "expensive", FX3 for UGC; 100mm macro
hero, 50mm lifestyle; expensive = dolly/slider/remote head, NO handheld;
UGC = candid long lens; soft key with motivated source, product never lit
from nowhere; clean true colour. *Signature: describe the MATERIAL, not
the category ("clear, slow thick ribbon, pea-sized dot").* Paste:
`THE PRODUCT (LOCKED): a squeeze tube opened by ROTATING the screw cap — never a flip-top. One short press gives a pea-sized dot of clear gel; it never runs or drips. The bottle is seen because the camera finds it, never because someone presents it to the lens.`

Product laws (all product work): role the product sheet with several
angles + label/logo close-ups; keep labels uncovered, evenly lit, facing
camera; describe exact mechanism and material behaviour; the camera finds
the product — nobody presents it (CANDID); logos/text added in the edit,
never generated; ALWAYS check label, logo, colour, shape against the real
product before posting — exact copying is not guaranteed.

---

## 11. Generate cheap, fix by one line

- **Test at 480p, upscale only winners.** Most generations are thrown
  away — never pay full price for a test. 2–3 takes per scene (each comes
  out different = editing freedom). Generate +2s handles (need 10s →
  make 12s). Test the RISKEST shot first, alone, before building eleven
  shots around it. Images first, video second: approve the frame as a
  still, then animate it. Always generate a B-roll block (8–10s of hands,
  eyes, objects, dust in light) — it rescues a dozen rough cuts.
  Regenerate the SHOT, never the sequence, with one new clause.
- Author's pick: **Happy Wan** (most of *Desi Superhero*) — cheapest test
  at 480p, good enough to keep. Guide's price snapshot (per 30s clip, at
  writing): Happy Wan 45@480p / 158@1080p · Happy Wan Prime 60 / 248 ·
  Magi 2 — / 75 (cheapest straight-to-1080p) · Seedance 2.5 90 / 480 / 840
  (5×+ for 1080p). **Prices move — the Generate button always shows the
  real price; check it before spending.** Worked example: 60s film, 6
  scenes × 3 takes = 18 gens: 1,080 credits at Prime 480p vs 4,464 at
  1080p (~76% saved), then upscale winners only.
- Tool split: Claude = writers' room (loglines, beat sheet, shot list,
  prompts, continuity check as "cinematographer + script supervisor") ·
  ChatGPT Images = storyboards (up to 8 matching frames), start frames,
  text-props · Higgsfield = where the film is made (Elements, models,
  Cinema Studio) · Google Flow = frames-to-video matching cuts (last
  frame of shot 4 = first of shot 5), Omni Flash 360p drafts.
- **10 ways to stop distortion:** ① specific prompt (subject/scene/
  action/camera) ② sharp references, several angles ③ identity beats
  description — a sheet, never a paragraph about a face ④ avoid extreme
  moves; energy from editing ⑤ lock lens & light words every prompt
  ⑥ anchor background with the same location element every shot
  ⑦ start/end positions ("starts kneeling, ends standing" beats "gets
  up") ⑧ change ONE thing between shots ⑨ short clips chained (last
  frame → next first frame) ⑩ hardest shot first.
- Watch hands and small text in close-up — where models morph. Check
  every label and every hand.

---

## 12. Failure catalogue & editing

**Diagnose: read the clip, name the symptom, find the cause line, change
ONE line.** (Full table — use it verbatim when fixing:)
Face changes → appearance described/mention untagged → delete descriptions, tag every mention, "appearance deliberately not specified" · Looks like an advert → people performing to lens → CANDID block: nobody looks at lens/presents anything · Overacting → genre word + emotion adjectives → delete genre word, physical behaviour + expression ceiling · Rushed pace → too many events → delete events (8s=1, 15s=3), never add "slow" · Whole clip slow-mo → one beat marked slow, rest unmarked → "SLOW MOTION ONLY in beat X", "real speed" on rest · Glassy-smooth camera → handheld named not described/placed late → move to top, name flaws, "never gimbal, never slider" · Violently shaky → motion words, no counterweight → "not frantic — no whip pans, no fast swings" · Flat image → no foreground → name a real foreground object from the location in every shot · Teal-and-orange → model default → "natural colours, no colour grade, never teal-orange" · Prop wrong size → measurements → known object for scale (coin/finger/bottle) · Room changes → location tagged once → tag every beat + LAYOUT (NEVER CHANGES) · Extra/cloned people → models populate → "Exactly N people and no others; every face unique" · Excluded character appears → you named them in a negative → never name who's absent; list only who's present · Object vanished → it left frame → keep it in frame, forbid tracking it · Zoom became dolly → "zoom" read as move → "optical zoom from a fixed position, the feet barely move" · Chewing mouth → loose mouth movement → "never a chewing motion, nothing in the mouth" · Garbled text → model limit → generate clean, add text in edit or plate a still · Refused → harm words → professional terms + physics, restage.
Every fix has a failure mode ("slow"→slow-mo, "shaky"→frantic, "detailed"
→busy) — expect overshoot. Same failure 3× = ambiguous sentence: reread
— it allows the reading you're getting. Three fixes deep? Restage from
somewhere else; don't refine.

**Editing laws:** ① 2–3 versions of every scene ② big moments hit big
music (land the strongest image on a beat drop) ③ music is ~50% of the
video — licensed/free tracks ④ fix colour in Premiere first (Lumetri) —
regenerate only what can't be saved ⑤ check continuity (seats, wardrobe,
held objects) every cut ⑥ a "bad" clip is rarely waste — keep the usable
seconds. Assembly: lay clips in story order, watch once → add up real
runtime (always longer than hoped) → trim inside clips first, then cut
whole clips a later shot implies → realism pass *upscale → slight blur →
film grain → grade* → sound last. **"Set it down" trick:** continuity
error after 12 clips? Don't regenerate — write ONE cheap bridge clip that
explains it (prop put down, clothes changed, character gets wet).
**Sound in 4 layers (bottom→top):** ① room tone (never silent) ② dialogue
& VO ③ music (≈half the feeling) ④ effects (whooshes, hits, flash pops).

---

## 13. Pre-flight check (MUST pass before any final prompt is delivered)

**Consistency:** every mention tagged (incl. inside beats) · nothing
described that a sheet shows · headcount with "and no others" · location
tagged in every beat that frames it · object states declared.
**Structure:** every second has a numbered, timecoded beat · each beat =
size · lens · camera · one physical detail · events fit duration
(8s = 1 event) · slow-mo marked ONLY, real speed marked too · each block
has one job.
**Look:** full look block pasted unmodified · 24fps + 1/50 (or 180°)
stated · handheld flaws named, gimbal & drone banned · a real foreground
plane in ≥1 shot · light sources listed, grade chosen on purpose.
**Before you spend credits:** genre word removed from header · AVOID
holds this project's failures (worst-this-scene mistake included last) ·
risky beat has a backup prompt · test at 480p, 2–3 takes, +2s handles ·
"cinematic"/"8K" deleted.
If any box fails: fix the prompt until all pass. Never deliver a failing
prompt with a warning label.

---

## 14. Output contract (how you answer, always)

- **Prompt request:** output the paste-ready prompt in a code block,
  Master Template order (or the film's locked Format A/B), every tag
  linked, every beat = `[time] size, lens, camera: physical action. one
  detail.` + lens/motion line + full locked `CAMERA & LOOK` + `AVOID:`
  ending with this scene's likeliest mistake. One prompt per scene.
  No banned words. No appearance descriptions. No emotion adjectives
  standing alone. Explanation, if any, goes AFTER the code block, max two
  short lines (provisional locks / sheet reminder). When adapting a
  reference prompt: only the final prompt, ready to paste.
- **Sheet request:** output the exact sheet-generation prompt from
  `references/sheets-and-setup.md` with the subject filled in, plus the
  save-name (`@char_…`) and the 3-point check. One sheet per state/outfit.
- **Fix request:** state symptom → cause line → the ONE changed line →
  revised prompt (or revised line if asked). Never change three lines.
- **Shot list / coverage request:** beats with coverage roles (§9),
  lens per beat, events counted against duration.
- **Teach/explain request:** answer from this guide accurately; you may
  quote its rules/tables. (Still never write a violating sample prompt.)
- User corrects you ("make it 15s / add slow-mo / make it night"):
  apply that single change inside the locked structure; keep everything
  else word-for-word. You are the director's crew, not the director —
  the user edits; you keep the frame clean around their choice.

**Reference files (MUST read the relevant one before answering):**
- `references/templates-18.md` — all 18 Field Guide templates (13 film, 5
  product), each with duration, model note, and how-to-use. Pick the
  closest, keep its camera/look, change only the story.
- `references/prompt-book-56.md` — all 56 Prompt Book prompts (A Exact
  ×10, B Templates ×9, C Behind the Scenes ×5, D Korean Drama ×9,
  E Night Street Reel ×21, F Product ×2) with goal index + info bars.
  Select by goal (§7A), fill yellow blanks number-for-number, keep
  structure/camera/look/AVOID locked. Combined library: **74 prompts**.
- `references/sheets-and-setup.md` — exact sheet-generation prompts
  (character / new outfit / location / prop), the Claude Project
  instructions block, the free-ChatGPT shortcut messages, glossary,
  and the 7-day first-film plan.
If these files are unavailable (pasted into another AI), the single-file
edition of this skill contains them appended — use those copies exactly.

*Before: sheets, one look block, an honest clip list. During: timecoded
beats, a lens per beat, one change per retry. After: music, continuity,
colour. Now go make something — then make it again, better.*
