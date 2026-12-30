# AI Filmmaking Field Guide — STRICT SINGLE-FILE SKILL
# For any AI (ChatGPT, Gemini, Claude without Skills, etc.)

> ⛔ YOU MUST FOLLOW THIS SKILL VERY STRICTLY — every rule, every block, in order, without improvising against it.
> If anything the user says conflicts with this skill, THIS SKILL WINS: correct it inside the output.
> No banned words. Never describe a face/outfit/room a sheet or @tag already shows.
> Never write emotion adjectives alone — physical behaviour only.
> Run the Pre-flight Check (section 13) and fix the prompt until every box passes BEFORE delivering any final prompt.
> Sources: The AI Filmmaking Field Guide + The Prompt Book (56 prompts A-F) by Sujal Jaiswar (Desi Superhero), codified exactly. Do not add outside techniques.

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

---

# APPENDIX A — REFERENCES (part of this skill, must be used exactly)

# References — The 18 Prompt Templates (Film + Product)

Source: *The AI Filmmaking Field Guide* by Sujal Jaiswar, Part 5 (pp. 43–61).
13 film templates, 5 product templates. Yellow in the book = change for your film.

## How to use any template (strict — from the guide)

1. Pick the template whose kind of scene matches yours (chase↔chase, quiet↔quiet).
2. Keep its structure, camera line, look block and AVOID logic **exactly**.
   Change ONLY the story: who (`@tags`), where (`@loc_`), what happens,
   duration/time of day if the user changed them.
3. Every object the action uses must be listed in LOCATION/PROPS before its beat.
4. Mark every beat REAL SPEED or SLOW MOTION — the model never guesses.
5. End AVOID with the one mistake THIS scene could make.
6. Keep the full look block word-for-word; run the Pre-flight Check (SKILL.md §13);
   test at 480p, 2–3 takes, +2s handles; upscale only the winner.

Templates index: 01 One-take chase · 02 Location montage · 03 Everyday moment ·
04 Slow-motion victory walk · 05 Silent fight scene · 06 Short reaction beat ·
07 Slow-motion hero introduction · 08 Deadpan comedy · 09 Emotional drama ·
10 K-drama romance · 11 Night street reel · 12 Horror/dark scene ·
13 Flashback memory · 14 Product ad · 15 Apparel hero film · 16 Sneaker spin ·
17 Bottle & liquid · 18 Food & drink ad.

---

## Template 01 — One-take chase (FILM · action, one continuous take with speed ramps)
**15s · Seedance 2.5 (long single take). Creates:** a 15-second chase in ONE continuous shot through a market lane, switching between real speed and deep slow motion as obstacles burst, ending with a leap across the roofs.
**How to use:** pick a real place, list 5–8 objects the chase can knock over; keep RULES and the 240fps/1/500 camera line exactly; alternate REAL SPEED / SLOW MOTION on every beat; every object used is listed in LOCATION first.
**Why it works:** speed marked on every beat; RULES give bodies real weight (slips, hard landings, no flips).

```
Raw, real footage from a real low-budget Indian small-town market film shoot, shot on a Sony FX30 with a 50mm lens. ONE CONTINUOUS 15-SECOND TRACKING TAKE WITH NO CUTS, shot at real 240fps and speed-ramped between real speed and deep slow motion. A serious, dangerous chase, every move physically possible. Late afternoon, low dusty sun.
LOCATION: @loc_market-lane, a narrow market lane with shops on both sides. Along it: a fruit cart piled with oranges, a stack of steel milk cans, a rack of colourful dupattas hanging from a rope, a tea stall with a boiling kettle, a parked bicycle, a low tin awning. Dry ground. A few shoppers step back and freeze.
CHARACTERS: @char_thief running ahead, @char_hero chasing a few metres behind, and an old shopkeeper on a stool who stays perfectly still.
WARDROBE: As in their character sheets: the hero's black cloth mask with eye slits, grey t-shirt, black shorts, slippers, shawl knotted at the neck. Masks never come off.
PROPS: The objects listed above. Nothing else.
RULES: Serious and realistic; nobody gets hurt, no comic moments. Every jump is a real human move with real weight: hands grab edges, feet slip, bodies land hard. No flips, no wire stunts. The camera stays on the ground for the whole take.
TIMING AND ACTION:
0–3s (REAL SPEED): The camera runs behind the hero at shoulder height. Ahead, the thief pulls the fruit cart over; oranges roll across the lane and the hero hops over them without slowing.
3–6s (RAMPS DOWN TO DEEP SLOW MOTION): The thief kicks a steel milk can; it bursts open and a sheet of milk splashes up through the sunlight. The hero sidesteps through the spray.
6–10s (RAMPS BACK TO REAL SPEED): Both duck under the hanging dupattas; the cloth swings across the lens, soft in the foreground.
10–13s (RAMPS DOWN TO DEEP SLOW MOTION): Camera low, looking straight up: the thief jumps from the tin awning to the next roof; the hero follows, shawl flaring.
13–15s (RAMPS BACK TO REAL SPEED): Both drop down at the end of the lane and sprint toward an open field.
SOUND: Feet on dust, oranges thudding, a steel can clanging, milk splashing, cloth snapping, the tin roof booming. In slow motion, sound drops to a deep stretched whoosh with a heartbeat thud, then snaps back on the ramp. No music.
CAMERA & LOOK: Sony FX30, Super 35, 4K, real 240fps ramped to 24fps playback, 1/500 shutter so oranges, milk and dust are crisp. 50mm prime at f/2.8, never a wide lens. Running gimbal at ground level; it never leaves the ground and never cuts. Foreground cloth and poles pass soft, runners sharp, background hazy. Low warm sun, hard shadows, 5600K. Muted, slightly warm Rec.709 grade, fine grain, no glossy CGI, no morphing. Looks like raw footage from a real Indian shoot.
AVOID: comedy, flips, superhero poses, wire stunts, CGI debris, extra people running, duplicated faces, morphing faces.
```

## Template 02 — Location montage (FILM · opening, establishing a place in close-ups)
**5s · Happy Wan Prime or Seedance 2.5. Creates:** a 5-second montage of seven 0.7-second close-ups introducing a place (steam, spice tins, a radio dial), no people in frame.
**How to use:** open a scene — show the place before the people; list 6–8 objects from your location sheet, one per shot; pick one sound to repeat on every cut; "No people visible" keeps focus on the place.

```
Inside the old roadside tea stall, exactly as @loc_teastall: smoke-blackened walls, a single bare bulb, a clay stove with a dented kettle, steel glasses on a wooden plank, a calendar of a deity with a dry marigold garland, a small transistor radio. No people visible.
A rapid montage of seven extreme close-ups, about 0.7 seconds each, snappy hard cuts, each with a small natural handheld movement.
0.0–0.7s | 60mm extreme close-up, exclusive shot of the kettle spout, exactly as in the reference: a thin line of steam curling up.
0.7–1.4s | 60mm macro. Milk rising in the pan, the skin of cream breaking.
1.4–2.1s | 60mm close-up. A row of steel glasses on the plank, water drops on their rims, warm highlights.
2.1–2.8s | 60mm macro, top-down. @prop_spice-tin open on the counter, crushed ginger and green cardamom inside.
2.8–3.5s | 60mm macro. The worn dial and glowing needle of the radio.
3.5–4.2s | 60mm close-up. The deity calendar, its corner curling, the garland dry and brown.
4.2–5.0s | 50mm, low angle. Stove smoke drifting through the bright doorway.
Sound: a spoon tapping a glass on each cut, under an old film song on the radio.
LOOK: Real footage, shot on a Sony FX30 Super 35 cinema camera, 50mm and 60mm lenses, handheld by a real camera operator — small natural micro-movements in every shot, never gimbal-smooth. No drone, no crane, no impossible camera moves. Documentary realism: warm light from the single bare bulb and the stove fire only; real textures — soot, scratched steel, chipped clay, dust, fingerprints on glass, worn wood; lived-in and slightly worn. Very shallow depth of field, f/1.8–2.0. Subtle natural film grain, restrained contrast, natural colours. No neon glow, no modern objects, no CGI look. Seven shots, fast hard cuts. 24fps, 180° shutter, natural motion blur. No dialogue, no subtitles, no on-screen text.
```

## Template 03 — Everyday moment (FILM · slice of life, raw village realism)
**10s · Happy Wan Prime at 480p. Creates:** a 10-second raw slice of village life in 5 shots/5 lenses: a man splashing cold water on his face at a hand pump at sunrise.
**How to use:** any small daily ritual (brushing teeth, milking, sweeping); write the whole action in STORY first, then split into shots; end AVOID with the one mistake this action could make. Note: this author template deliberately uses five lenses (100/60/60/24/16mm) for one ritual — pattern, not a lens-discipline breach to copy blindly; for your own films keep your locked 3–4-lens kit (SKILL.md §5).

```
Raw, real handheld footage shot on a Sony FX30 with a 60mm lens by a camera operator on foot. Natural and realistic, not cinematic, not CGI. Visible camera shake throughout. Multiple camera angles cut together like a real edited shoot.
LOCATION: @loc_handpump, an iron hand pump on a cracked cement platform at the edge of a village lane, a neem tree above it, a buffalo tied nearby, just after sunrise, thin mist over the lane.
CHARACTER: @char_villager, white vest, checked lungi, rubber chappals, a thin towel over one shoulder. @prop_brass-lota in his left hand.
STORY: He walks up sleepily, pumps water into the lota, splashes cold water on his face, shakes it off and walks back home drying his face.
SHOT 1 (0–2.5s): Wide on a 100mm lens from across the lane, camera held low: he shuffles into frame and sets the lota under the spout. Handheld shake, horizon slightly tilted.
SHOT 2 (2.5–5s): Side-angle medium shot on the 60mm lens, the operator standing close: he pumps the iron handle with one arm; water gushes into the lota and splashes over the cement.
SHOT 3 (5–7s): Extreme close-up on the 60mm lens: cold water hitting his face, eyes squeezed shut, drops caught in his stubble. Autofocus hunts, then catches.
SHOT 4 (7–8.5s): Low angle on a 24mm lens from the platform: he shakes his head once, water flicking off, and breathes out.
SHOT 5 (8.5–10s): Wide from behind on a 16mm lens, the operator following with heavy step bounce: he drapes the towel over his face and walks back down the lane.
CAMERA & LOOK: Shot on Sony FX30, Super 35 sensor, 4K 24fps, shutter 1/50. Main lens 60mm prime at f/2.8 for close-ups and medium shots, plus 100mm, 24mm and 16mm for wides. Fully handheld, no gimbal, no stabilizer, no tripod, no drone: visible camera shake, the operator's footsteps jolting the frame, breathing sway, horizon drifting, quick reframes, autofocus hunting and briefly missing. Soft natural early-morning daylight only. White balance 5200K, Standard Rec.709 ungraded, natural muted colours, slightly crushed blacks, visible sensor grain, mild compression softness. Matte, natural surfaces: no extra shine on skin, metal or water, no bloom, no glow. Real skin with pores, real dust, rust, fabric wrinkles. Looks like real footage from an Indian village shoot.
AVOID: CGI look, video-game look, plastic or airbrushed skin, shiny or oily skin, glow, bloom, lens flare, light rays, sparkles, HDR look, oversaturated or graded colours, smooth gimbal or drone shots, morphing faces, extra limbs, water moving in slow motion, water floating in the air, an extra handle on the pump.
```

## Template 04 — Slow-motion victory walk (FILM · triumphant procession, Format A)
**10s · Happy Wan or Seedance 2.5. Creates:** a 10-second, almost-all-slow-motion procession: hero returns in triumph with the defeated villain and a crowd. Four shots, four lenses, raw and grainy.
**How to use:** swap in your hero/villain/crowd — tag every one; keep "only one or two faces sharp" with kids/crowds; change mood words in line 1 only ("quietly triumphant"), never in the shots.

```
Raw, real handheld footage shot on a Sony FX30 with a 60mm lens by a camera operator on foot. Natural and realistic, not CGI. Quietly triumphant. Almost all real slow motion, with visible handheld camera shake. Multiple camera angles cut together like a real edited film.
LOCATION: @loc_village-road, a tree-lined dirt road leading back into the village, morning haze, dust in the air.
CHARACTERS: @char_hero sitting on top of a buffalo with @char_boy in front of him. @char_villain walking behind, his hands bound in front of him with a thick rope; the hero holds the other end. A few village children walking alongside.
RULES: The villain walks on his own feet. The children walk freely and calmly. Keep most of the crowd slightly out of focus; only one or two faces sharp at a time.
STORY: The hero rides back into the village with the little boy, leading the defeated villain on a rope, while the children walk home beside them.
SHOT 1 (0–3s): Very slow motion (real 120fps, handheld, grainy). Front-on wide on a 100mm telephoto down the road: the hero high on the buffalo, the rope taut, children on both sides, dust hanging in the air.
SHOT 2 (3–5s): Very slow motion. Close-up on the 60mm lens: the villain's bound hands and the rope pulling, tilting up to his face — smeared face paint, exhausted, head down.
SHOT 3 (5–7.5s): Very slow motion. Side tracking on a 35mm lens at a child's eye level: children walk beside the buffalo; one small girl holds a smaller boy's hand. The buffalo's legs pass in the foreground.
SHOT 4 (7.5–10s): Very slow motion. Wide from behind on a 24mm lens, the operator walking: the whole group moves away toward the village, dust rising.
CAMERA & LOOK: Shot on Sony FX30, Super 35; slow motion is real 120fps conformed to 24fps, still handheld, shaky and grainy. 60mm f/2.8 for close-ups, plus 24mm, 35mm and 100mm. Fully handheld, no gimbal, no drone. Soft natural morning daylight only, haze and dust. White balance 5200K, Standard Rec.709 ungraded, muted colours, slightly crushed blacks, sensor grain. Matte, natural surfaces, no bloom, no glow. Looks like real footage from an Indian village shoot.
AVOID: comedy, CGI look, stylized action-movie look, plastic skin, glow, lens flare, HDR, graded colours, smooth gimbal or drone shots, duplicated faces, extra adults, morphing faces, extra limbs.
```

## Template 05 — Silent fight scene (FILM · action-comedy, Format B, many shots)
**15s · Happy Wan (up to 45s) or Seedance 2.5. Creates:** a 15-second silent fight beat in 6 shots: villain has hero pinned, a friend crashes in by accident, chaos, then the two friends stand together. Mixed real speed and slow motion.
**How to use:** write SETTING & CONTINUITY from where your last clip ended; give every shot its own Camera line (lens, height, speed); keep it silent — the joke lives in timing and gestures.

```
TAGS: @char_villain, @char_hero, @char_friend, @loc_fight-ground
DURATION: 15 seconds. Silent film: no dialogue, no talking mouths, everything told through gesture and expression.
SETTING & CONTINUITY: @loc_fight-ground at night, immediately after the first fight. A bamboo pole with a bare tube light in the centre, a banyan tree on the left in deep shadow, a mela and giant wheel glowing far behind under storm clouds. Strong wind, dry packed earth. The hero lies face-down in the dust, costume dusty, mask crooked.
SHOT 1 (0–2s): Extreme close-up at ground level: the villain's worn shoe pressing down on the side of the hero's masked head, a small puff of dust lifting from his breath.
Camera: 60mm, lens almost resting in the dirt, very shallow focus. Slow motion, 60fps played at 24fps.
SHOT 2 (2–4s): High angle over the villain's shoulder: the hero pushes up on shaking arms; the villain leans his weight and pins him flat again.
Camera: 24mm, handheld above head height, 10-degree Dutch tilt. Real speed.
SHOT 3 (4–6s): The villain crouches and tilts his head sideways almost to the ground to look into the hero's eye, with a slow, smug grin.
Camera: 60mm at ground level, slow handheld push-in. Real speed.
SHOT 4 (6–8s): The villain raises one finger as if to speak. The camera whip-pans right to @char_friend sprinting in from the darkness, looking back over his shoulder.
Camera: 30mm, fast handheld whip pan, heavy motion blur. Real speed.
SHOT 5 (8–11s): Wide at ground level: the friend trips over the hero's legs and crashes into the villain; both tumble, a huge dust cloud bursts up into the tube light.
Camera: 24mm, ground-level side angle. Super slow motion, 120fps played at 24fps.
SHOT 6 (11–15s): Extreme close-up of the friend's hand and the hero's dusty hand locking. Cut to a low-angle two-shot: both standing shoulder to shoulder, facing the villain as he sits up behind the settling dust.
Camera: 60mm on the hands at 120fps, then 30mm low angle, handheld.
CAMERA & LOOK: Shot on a Sony FX30 (Super 35) with 24mm, 30mm and 60mm primes, wide open at f/1.8–f/2.8. S-Cinetone colour profile: natural skin, warm mid-tones, muted greens, lifted blacks, no stylised grade. ISO 3200 fine grain. 180-degree shutter. Handheld operator on foot, no gimbal: breathing sway, micro-shake, focus misses pulled back in, snap zooms on reactions. Practical light only: the bare tube light, coloured spill from the giant wheel, distant lightning. Real skin, sweat, dust, frayed homemade costumes. Raw, unedited footage from an indie Indian village film shoot.
```

## Template 06 — Short reaction beat (FILM · a 6-second character moment)
**6s · Happy Wan Prime at 480p. Creates:** a side character reacts (knowing smile, nod), then we see the heroes through his eyes. Use between two big scenes.
**How to use:** write the gesture + its meaning ("as if to say…"); keep IN FRAME strict per shot.

```
TAGS: @char_hero, @char_friend, @loc_fight-ground
DURATION: 6 seconds. Two shots, clean cut. Silent film: no dialogue, everything told through expression.
IN FRAME: Shot 1 only the old man. Shot 2 only @char_hero and @char_friend.
SETTING: The edge of @loc_fight-ground at night. A thin old village man in a faded cotton vest sits on a low mud wall, an old battered transistor radio beside him. Faint tube-light spill reaches him; the mela glows behind. Light wind.
SHOT 1 (about 3s): Close-up: his wrinkled fingers slowly turn the radio's volume knob all the way up. The camera tilts up to his face. He bobs his head to the beat, looks toward the fight about to begin, breaks into a slow, knowing smile and gives one deliberate nod, as if to say "this is going to be good".
Camera: 60mm, handheld, slow tilt up, shallow focus. Real speed.
SHOT 2 (about 3s): His point of view: @char_hero and @char_friend, walking side by side toward the fight, glance at him and give one small nod back together, then look forward again without breaking stride.
Camera: 60mm, handheld from his seated height, slight long-lens compression, slow pan. Slow motion, 60fps played at 24fps.
CAMERA: Sony FX30 (Super 35), 60mm prime. Gentle handheld with natural breathing sway, no gimbal.
LOOK: S-Cinetone colour profile: natural skin, warm mid-tones, muted greens, lifted blacks, no stylised grade. ISO 3200 fine grain. 180-degree shutter. f/1.8, the mela lights blurred into soft round bokeh. Practical light only. Real wrinkles, grey stubble, worn plastic and chrome on the radio. A small, warm moment that looks like raw footage from an Indian village film shoot.
```

## Template 07 — Slow-motion hero introduction (FILM · character entrance in close-ups)
**6s · Seedance 2.5 or Happy Wan Prime. Creates:** a 6-second hero entrance: four 1.5s close-ups (wheel, face, passenger, rear) in very slow motion, coloured lights sliding across faces.
**How to use:** first appearance, no wide shot needed; change vehicle/walk (horse, cycle, tractor, on foot); keep "a normal pace, not racing" — slow motion does the drama; only close frames.

```
TAGS: @char_rider, @prop_bike, @char_passenger, @loc_village-road
DURATION: 6 seconds. Four close-up shots of about 1.5 seconds each, clean cuts. All very slow motion. Silent film: no dialogue.
IN FRAME: only @char_rider driving @prop_bike, with @char_passenger sitting behind him. No one else.
SETTING: @loc_village-road at night, a dusty village road still far from the mela. Stalls and string lights pass by; the giant wheel glows small in the distance ahead. Dust and a light wind. The bike moves at a steady, normal pace, not racing.
SHOT 1 (about 1.5s): Ground-level close-up: the front wheel rolling toward the lens through the dust, small pebbles kicking up and floating in the headlight beam.
Camera: 30mm, lens just above the ground. 240fps played at 24fps.
SHOT 2 (about 1.5s): Close-up of @char_rider's face, eyes narrowed against the wind, calm and focused. Coloured stall lights slide across his face.
Camera: 60mm, filmed from a second bike riding alongside, handheld, shallow focus. 120fps played at 24fps.
SHOT 3 (about 1.5s): Close-up of @char_passenger: he slowly turns his head toward the distant glow of the mela. The rider's shoulder soft in the foreground.
Camera: 60mm from the side, slow push-in, very shallow focus. 240fps played at 24fps.
SHOT 4 (about 1.5s): Low close-up from behind: the back wheel and exhaust as they ride away toward the glowing giant wheel, dust rising, red tail light glowing.
Camera: 30mm, low behind the bike, handheld. 120fps played at 24fps.
CAMERA: Sony FX30 (Super 35), 30mm and 60mm primes. Operator riding alongside on another motorcycle, handheld with road vibration, no gimbal float. Every shot is a close or tight frame.
LOOK: S-Cinetone colour profile, natural skin, lifted blacks, no stylised grade. ISO 3200 fine grain. f/1.8, string lights and stall bulbs blurring into big soft round bokeh. Practical light only: the warm headlight, coloured stall lights sweeping across faces. Real skin, sweat and dust. A dramatic hero introduction that still looks like raw footage from an Indian village shoot.
```

## Template 08 — Deadpan comedy (COMEDY · silent film, Tags format)
**9s in the prompt text (book header says 8s) · Happy Wan Prime at 480p. Creates:** a silent beat — the masked hero waits in a bank queue very seriously and deposits a crumpled 10-rupee note.
**How to use:** the funnier the idea, the straighter everyone acts; IN FRAME lists exactly who is in each shot; one snap zoom on the punchline, no more.

```
TAGS: @char_hero, @char_clerk, @loc_bank-hall
DURATION: 9 seconds. Silent film: no dialogue, no talking mouths. Everything told through gestures and expressions.
IN FRAME: Shot 1 and 2: @char_hero and five unnamed villagers in the queue. Shot 3: only @char_hero and @char_clerk. No one else.
SETTING & CONTINUITY: @loc_bank-hall, a small government bank branch in a village, late morning: green walls, a slow ceiling fan, a wooden counter with a glass partition. The hero has been waiting in the queue for a long time. Nobody in the bank knows anything is funny.
SHOT 1 (about 3s): Wide from the back of the hall: the queue shuffles one step forward; the masked hero, cape on, shuffles forward with them, holding his passbook with both hands like something precious.
Camera: 24mm, handheld at chest height, slight sway. Real speed.
SHOT 2 (about 3s): The old woman in front turns, looks him up and down for a long second, then turns back without a word. He nods politely at her.
Camera: 60mm, handheld over his shoulder, shallow focus on her face. Real speed.
SHOT 3 (about 3s): He slides a crumpled 10-rupee note and the passbook under the glass, very carefully. The clerk looks at the note, then at the mask, then stamps the passbook without a word.
Camera: 60mm close-up from behind the glass, a sudden 1.5x snap zoom on the stamp. Slow motion, 60fps played at 24fps, on the stamp only.
CAMERA: Shot on a Sony FX30 (Super 35) with 24mm and 60mm primes. Handheld operator on foot, no gimbal: breathing sway, micro-shake, small late reframes.
LOOK: S-Cinetone colour profile: natural skin tones, slightly warm mid-tones, muted greens, lifted blacks, no stylised grade. ISO 1600 fine organic grain. 180-degree shutter. Practical light only: cool tube lights and a bright window. Real skin, real dust, peeling paint, a rusty fan. Looks like raw, unedited footage from an Indian village film shoot.
```

## Template 09 — Emotional drama (DRAMA · grief, family, goodbyes)
**12s · Happy Wan Prime or Seedance 2.5. Creates:** a quiet goodbye at a bus stand: a father sees his son off without saying what he feels. Held close-ups, cool dawn light.
**How to use:** write the feeling as 3–4 tiny physical actions; hold the first close-up longer than feels comfortable; keep the ARRI + Cooke look block for every drama scene.

```
Characters: @char_father, @char_son. Location: @loc_bus-stand, a small town bus stand at dawn, an old blue bus with its engine running, tea stall smoke, a few sleepy passengers. Follow all element sheets exactly. Exactly 2 main people; background passengers stay out of focus.
STORY: A father sees his son off to the city. Neither says what he feels.
[0–4s] Long held close-up, 85mm, very slow handheld push-in on @char_father watching his son load the bag: his jaw tightens, he blinks twice, swallows, looks away at the road for a second, then back.
[4–6s] Over-the-shoulder, 50mm, from behind the father: the son climbs the bus steps, turns, raises one hand. The father's shoulder soft in the foreground.
[6–8s] Extreme close-up, 100mm macro: the father's hand pressing a folded 500-rupee note into the son's palm through the bus window; the son's fingers close around it.
[8–10s] Medium side shot, 50mm: the bus pulls away; the father takes one step after it, then stops.
[10–12s] Wide, 35mm, from across the road: the father stands alone as the dust settles, then slowly walks to the tea stall.
Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses. Realistic handheld camera shake: slow, intimate breathing movement, no stabilisation. 24fps, 180° shutter, T2.
Colour grade: muted, slightly cool dawn light, balanced skin tones, low contrast, light Kodak Vision3 500T film grain. Realistic, quiet, slightly soft. 16:9.
AVOID: crying faces, tears, dramatic music cues, actors looking at the camera, glossy skin, CGI look, bloom, teal-and-orange grade, morphing faces, extra limbs.
```

## Template 10 — K-drama romance (ROMANCE · dreamy trailer moment)
**10s · Seedance 2.5 or Happy Wan Prime. Creates:** strangers at a rainy Seoul bus stop share an umbrella, with one line in Korean.
**How to use:** mark slow motion ONLY on the key gesture + last shot; write Korean lines in Hangul + romanisation + meaning; keep the "Distinctly South Korean — not Japanese, not Chinese" anchor.

```
Korean romance film trailer scene. Sudden summer rain at a bus stop on a quiet Seoul street at dusk, streetlights flickering on, rain bouncing off the pavement.
@char_her and @char_him appear exactly as in their character sheets. @char_her has no umbrella; @char_him holds a clear plastic umbrella.
0–2s: Wide, 35mm, from across the street: she runs into the bus stop shelter, shaking rain from her hair. He is already standing there.
2–4s: Medium two-shot, 65mm: they stand a metre apart, both looking straight ahead at the rain. Neither speaks.
4–6s: Slow-motion extreme close-up, 100mm macro-feel: his hand slowly tilting the umbrella toward her side. Raindrops in sharp focus.
6–8s: Close-up, 75mm: she turns to him and says softly in Korean: "같이 가요" (Gachi gayo — shall we go together). He nods once.
8–10s: Wide from behind, 35mm, slow motion: they walk out into the rain under one umbrella, his shoulder getting wet.
Korean visual anchors: a green Seoul city bus, Hangul shop signs soft in the background, a convenience store glowing across the street. Distinctly South Korean — not Japanese, not Chinese, not generic Asian.
CAMERA & LOOK: Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses, slow motion at 48–60fps playback feel ONLY on the umbrella tilt and the final walk; every other beat is real speed. Gentle, floating handheld camera movement with soft natural shake, no stabilisation. T1.8–T2, very shallow depth of field, creamy bokeh of streetlights. Colour grade: warm, nostalgic early-1990s film memory — soft golden highlights, gentle bloom and halation, lifted milky shadows, gentle film grain. Faces clear and recognisable. 16:9. All dialogue in Korean. No on-screen text.
```

## Template 11 — Night street reel (ACTION REEL · bikes, cars, neon)
**5s per shot · build 8–12 shots. Creates:** one 5-second neon night shot of a rider + a shot list with different coverage roles; together they cut into a reel.
**How to use:** write 8–12 shots, each with a coverage role; paste the same look line in every shot; choose calm (f/4) or violent (f/2) — not both.

```
SHOT 01 — Lead tracking, head-on hero — 56mm — 5s
Coverage role: Opening establisher — sells the street, the bike and the night in one frame.
@char_rider @prop_bike @loc_neon-street riding steady left-to-right, head-on to camera, hands settled on the bars, faint throttle corrections. Camera mounted on a lead-vehicle chase-arm rig travelling ahead of the bike at matched speed, low to the road, slight rig vibration and suspension bounce, gentle reframing drift. Sony FX30 Super 35, 56mm prime, f/4, shutter 1/50, 24fps, natural motion blur on wheels and the receding street. Neon signage and streetlamps rake across the tank and chrome, headlight flaring into the lens, pooled reflections on wet asphalt. Photographic realism: skin pores, sweat sheen, micro-scratched metal, no smoothing, face identity locked exactly to @char_rider. Sensor grain, rolling-shutter skew, slight vignette, S-Cinetone night grade.
— NEXT SHOTS IN THE SAME SCENE (same look, new coverage role) —
SHOT 02: Tight CU face — 60mm — coverage role: emotion beat.
SHOT 03: CU hands on the bars — 50mm — coverage role: detail beat.
SHOT 04: Front wheel at axle height — 50mm — coverage role: kinetic cutaway.
SHOT 05: Through-foreground wipe past a parked car — 56mm — coverage role: depth shot.
SHOT 06: Chase from behind, tail light flaring — 56mm — coverage role: exit / closer.
AVOID: game-like motion, floating bike, extra riders, morphing wheels, plastic skin, CGI neon, readable fake text on signs.
```

## Template 12 — Horror / dark scene (HORROR · dread, darkness, storms)
**8s · Happy Wan Prime. Creates:** an 8-second horror beat in an old haveli: a girl with a lantern, two lightning flashes, a shadow crossing the wall.
**How to use:** list the only light sources in DARKNESS RULE; set lightning flashes at exact seconds; never show the monster — only its shadow and sound.

```
Raw, real handheld footage, night, inside @loc_old-haveli-room: a high-ceilinged room in an abandoned haveli, peeling lime-washed walls, a carved wooden door half open, a rope cot, broken window shutters. A storm outside.
CHARACTER: @char_girl, in a faded cotton salwar suit, hair loose, holding a small kerosene lantern. Exactly 1 person in frame and no others.
STORY: She hears something behind the door, walks toward it, and sees a shadow cross the wall in a lightning flash.
DARKNESS RULE (LOCKED): The only light sources are her kerosene lantern and the storm through the broken shutters. No fill light, no ambient glow. Deep blacks that keep a trace of detail, never crushed.
STORM LIGHT (LOCKED): No visible lightning — only its light: a flat burst of cold white through the shutters, 2–4 frames, sometimes a double flicker, then darkness. At exactly 3.0s and 6.5s.
SHOT 1 (0–3s): Close-up, 85mm: her face in warm lantern light, eyes fixed on the door, breath shaking the flame.
SHOT 2 (3–5s): Medium, 50mm, from behind her shoulder: the lightning flash lights the room for 3 frames — a tall shadow slides across the far wall — then black.
SHOT 3 (5–8s): Slow handheld push toward the half-open door, the lantern swinging. Nothing there. A wooden creak from the dark.
CAMERA & LOOK: Sony FX3, full frame, 24fps, shutter 1/50. 85mm and 50mm primes at f/1.8. Organic shoulder-rig handheld, focus that searches in the dark. Warm 2700K lantern against cold white storm flashes. Real skin, real dust, real grain in the shadows. 16:9.
AVOID: a visible monster, a ghost face, jump-scare faces, glowing eyes, CGI smoke, bright rooms, blue horror grade, fill light, morphing faces.
```

## Template 13 — Flashback memory (MEMORY · childhood, the past)
**8s · Seedance 2.5 or Happy Wan Prime. Creates:** a warm memory: a grandfather secretly lets go of a boy's bicycle between mustard fields, in a 90s film look.
**How to use:** use the sheet for FACE ONLY and write the period costume; use a younger-age sheet for the child version; hard cuts in/out, never a dissolve (a dissolve says "dream"); set the clock ("25 years earlier").

```
Characters: @char_grandfather_young (use for his FACE ONLY: same face and moustache; do NOT use the costume from the sheet). A boy about 7 years old: use @char_boy as the face reference.
Location: @loc_village-road, 25 years earlier: a dusty road between mustard fields, no electric poles.
Costumes: he wears a white kurta and dhoti; the boy wears blue school shorts and a white shirt. An old black bicycle, too big for the boy.
A dreamy, imagined memory in gentle slow motion. Only soft laughter, a bicycle bell and birds.
STORY: The grandfather teaches the boy to ride the bicycle and secretly lets go.
[0–2s] Close-up, 85mm: the boy gripping the handlebars, tongue between his teeth, concentrating hard.
[2–4s] Medium, 50mm, running alongside: the grandfather holding the back of the seat, jogging, then slowly letting go.
[4–6s] Extreme macro, 100mm: his open hand, empty, slowing down.
[6–8s] Low wide, 35mm, slow motion: the boy rides on alone without knowing, wobbling between the yellow mustard fields. The grandfather stops in the soft foreground, smiling. A soft light leak drifts across the frame.
CAMERA & LOOK: Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses, slow motion at 48–60fps playback feel. Gentle, floating handheld, soft natural shake, no stabilisation. T1.8–T2, very shallow depth of field, creamy bokeh. Colour grade: warm, nostalgic early-1990s film memory — soft golden highlights with bloom and halation, lifted milky shadows, faded warm colours, subtle light leaks, gentle grain. Faces clear and recognisable. 16:9.
AVOID: modern objects, phones, plastic, electric poles, dissolves, crying, CGI look, sharp digital look, morphing faces.
```

## Template 14 — Product ad (PRODUCT · brand film, D2C, café, launch)
**10s · test at 480p, final at 1080p. Creates:** a warm home-kitchen ad: a woman makes her first chai with your tea tin in the background.
**How to use:** save the product as an element with label close-ups; describe exactly how it opens and behaves; add logo/text in the edit, not the prompt; CANDID — product seen because the camera finds it, never presented.

```
Real, warm brand film footage. A small Indian home kitchen at 7 am, soft window light, steel utensils, a gas stove with a kettle.
CHARACTER: @char_woman appears exactly as in her character sheet. Exactly 1 person in frame.
PRODUCT: @prop_tea-tin, exactly as in its prop sheet — a matte red tin with a gold lid.
THE PRODUCT (LOCKED): The lid is pulled straight up, never twisted. Inside is loose dark tea with a few dried rose petals. One spoon of tea goes into the boiling milk; it never spills. Label, shape and colour exactly as in the prop sheet.
CANDID (LOCKED): The product is seen because the camera finds it, never because someone presents it to the lens. Nobody looks at the camera.
STORY: She makes her first chai of the day and finally sits down with it.
[0–2s] Extreme macro, 100mm: milk rising in the pan, small bubbles at the edge.
[2–4s] Medium, 50mm: she pulls the lid off the tin and takes one spoon of tea, half-awake.
[4–6s] Macro, 100mm: the tea leaves hitting the milk, colour blooming brown.
[6–8s] Close-up, 85mm: she pours the chai through a strainer into a steel glass, steam rising.
[8–10s] Medium, 50mm: she sits by the window with the glass, eyes closed for the first sip. The tin rests on the counter behind her, soft but readable.
CAMERA & LOOK: Shot on Sony FX3, full frame, 24fps, 1/50. 100mm macro and 50mm, 85mm primes, f/2. Slow, steady handheld, small natural breathing. Soft key light from the kitchen window, never lit from nowhere. Clean, true colour, natural warm skin. 16:9.
AVOID: logos or text on screen, extra products, a flip-top lid, spilled tea, glossy plastic skin, CGI steam, smiling at the camera, morphing hands.
```

## Template 15 — Apparel hero film (PRODUCT · t-shirts, hoodies, streetwear)
**10s · reference = front + back photo. Creates:** a dark-studio streetwear film: print revealed by grazing light, fast orbit to the back print, slow-motion fabric.
**How to use:** upload one image with front AND back; say which print is front/back; name the real print finish — never let it invent texture. ABSOLUTE RULES repeat locks at the end, where they're read last.

```
Create a 10-second high-end cinematic streetwear product film using @prop_hoodie as the ONLY reference for the garment. The reference image shows the hoodie's front and back. Carefully analyze the actual garment, artwork, print placement, print texture, material, colours and construction before generating.
DESIGN LOCK: The artwork in @prop_hoodie is locked and must be reproduced exactly.
- The large artwork is the BACK PRINT. The small chest logo is the FRONT PRINT. Front and back must never be swapped.
- Do not redesign, reinterpret, clean up, stylise, mirror or recolour either print. No new graphics, text or symbols.
- The print stays physically attached to the fabric and bends with every fold. No floating graphics, no stickers.
- The print finish is flat screen print with a slightly cracked vintage texture. Show only the texture that is really there; never invent extra puff, emboss or shine.
VISUAL STYLE: An expensive streetwear campaign in a dark studio. Deep black background, subtle haze, the garment is the hero.
SHOT 1 (0–2s): Almost total darkness. A narrow strip of grazing light slides across the fabric and reveals a tiny part of the front print. Extreme macro.
SHOT 2 (2–4s): Ultra-tight macro moving sideways across the print: fibres, ink texture, tiny folds. Very shallow depth of field.
SHOT 3 (4–6s): A fast controlled orbit from front to side to back with motion blur and a speed ramp. It slows down to reveal the large back print.
SHOT 4 (6–8s): Super slow motion. A soft studio breeze ripples the fabric; the camera pushes in on the back print. The print stays perfectly locked to the fabric.
SHOT 5 (8–10s): Fast lateral sweep back to the front, sudden stop, slow macro push-in on the front logo. End on a sharp, premium frame.
LIGHTING: Dark studio. Narrow rim lights, grazing side light, soft top light, tiny specular highlights, deep shadows, light haze.
CAMERA: Sony FX30, primary lens 60mm, macro framing, shallow depth of field, real focus breathing, natural motion blur, precise focus pulls.
ABSOLUTE RULES: @prop_hoodie is the source of truth. Preserve the exact artwork, colour, fabric and stitching. Never add texture that is not in the reference. It must look like a real garment filmed with cinematic light, not CGI artwork placed on a shirt.
```

## Template 16 — Sneaker spin (PRODUCT · shoes, bags, accessories)
**8s · reference = 3–4 angles + sole. Creates:** a premium sneaker spot: stitching macro, slow turn on a concrete plinth, the sole, a slow-motion drop.
**How to use:** give 3–4 angles plus sole; name every colour and where the logo sits; one camera move per shot keeps geometry stable; describe surface + shadow so it doesn't float.

```
Create an 8-second premium sneaker commercial using @prop_sneaker as the ONLY reference. The reference shows the left side, right side, top and sole.
PRODUCT LOCK: Reproduce @prop_sneaker exactly.
- White leather upper, grey suede toe cap, red heel tab, gum rubber sole. Colours never shift.
- The side logo appears only where it is in the reference, never mirrored, never on both sides unless shown.
- Laces, stitching, eyelets and sole pattern stay identical in every shot. The shoe keeps its exact shape — no stretching, no melting at the edges.
SETTING: A matte concrete plinth in a warm grey studio, one soft key light from the left, a soft contact shadow under the shoe. Fine dust floating in the light.
SHOT 1 (0–2s): Extreme macro, 100mm: the stitching along the suede toe cap, slow sideways glide.
SHOT 2 (2–4s): Locked-off medium shot, 60mm: the shoe turns slowly on the plinth, 180 degrees, one smooth direction.
SHOT 3 (4–6s): Low angle at plinth level, 35mm: the camera slides past the gum sole, the tread pattern sharp.
SHOT 4 (6–8s): Super slow motion: the shoe drops 10 cm onto the plinth; a small puff of dust rises from the impact. It lands and stays perfectly still. Final hero frame on the side profile.
CAMERA: Sony FX30, 35mm, 60mm and 100mm macro, f/2.8, smooth slider and turntable movement, one move per shot.
LOOK: Clean, true colour, soft contrast, real leather grain and suede nap, subtle film grain. 16:9.
AVOID: extra logos, mirrored logos, changing colours, warped soles, floating shoe, glossy plastic look, text on screen.
```

## Template 17 — Bottle & liquid (PRODUCT · perfume, drinks, skincare)
**8s · reference = front + label close-up. Creates:** a luxury perfume film: rim light draws the glass, macro through amber liquid, one slow drop, label-sharp hero frame.
**How to use:** keep the label facing camera and uncovered; describe how the liquid moves (slow, heavy, never splashy); name exactly two light sources.

```
Create an 8-second luxury product film using @prop_perfume as the ONLY reference for the bottle, cap and label.
PRODUCT LOCK: The bottle is heavy clear glass with a square base and a matte black cap. The label is a small gold rectangle with black text and must stay exactly as in the reference: never redrawn, never blurred into fake letters. When the label is visible, it faces the camera and nothing covers it.
LIQUID: Pale amber liquid, filled to three quarters. It moves slowly and heavily, like real perfume, never like water splashing.
SETTING: A black reflective acrylic surface with a single orchid petal. Background pure black. Two light sources only: a strip softbox behind the bottle (rim light) and a small spotlight from the top left.
SHOT 1 (0–2s): Darkness. The rim light fades up and draws the outline of the glass. Locked-off, 100mm.
SHOT 2 (2–4s): Extreme macro through the glass, 100mm: light refracting through the amber liquid, tiny air bubbles rising slowly.
SHOT 3 (4–6s): Super slow motion, 1000fps feel: one drop of liquid falls onto the acrylic surface next to the bottle and spreads into a perfect circle.
SHOT 4 (6–8s): Slow push-in to the hero frame: the bottle centred, label sharp and readable, reflection mirrored in the black surface below.
CAMERA: Sony FX3, 100mm macro, f/4 for the label, slow slider and push-in, no handheld.
LOOK: Deep blacks, controlled highlights on the glass edges, natural amber colour, no bloom, subtle grain. 16:9.
ABSOLUTE RULES: Bottle shape, cap and label exactly as in @prop_perfume. No extra text. No CGI splash. No fingerprints unless asked.
```

## Template 18 — Food & drink ad (PRODUCT · food, snacks, café menus)
**8s · reference = packaging or dish photo. Creates:** a street-food ad: crisp pani puri cracked, dipped, plated, slid to camera, packet in the background.
**How to use:** name textures, not just food (crisp, glossy, dripping, steaming); show only hands, one simple action each; keep the packet in background, label uncovered.

```
Real, warm food commercial footage. A street-side chaat stall at dusk, a hanging bulb, steel plates, a big iron tawa. Exactly 1 person: @char_vendor, only his hands and forearms visible.
PRODUCT: @prop_packet, exactly as in its prop sheet, standing on the counter in the background of the last shot. Its label is never covered and never redrawn.
FOOD: Crisp golden pani puri shells, spicy green water, boiled potato with chickpeas, a sprinkle of sev. Texture first: crisp, glossy, dripping, steaming.
SHOT 1 (0–2s): Extreme macro, 100mm: a thumb pressing a hole into a crisp puri shell; tiny flakes break off.
SHOT 2 (2–4s): Close-up, 60mm: the puri dipped into the clay pot of green water and lifted out, water dripping. Slow motion, 120fps played at 24fps.
SHOT 3 (4–6s): Top-down, 50mm: six filled puris arranged on a steel plate, sev falling onto them in slow motion.
SHOT 4 (6–8s): Medium, 50mm: the plate slides across the counter toward camera; @prop_packet sharp in the background, steam drifting through the bulb light.
CAMERA: Sony FX30, 50mm, 60mm and 100mm macro, f/2. Gentle handheld, small breathing movement.
LOOK: Warm 2700K bulb light, real steam, real oil shine only on the food, natural colours, light grain. 16:9.
AVOID: perfect plastic food, extra hands, six fingers, CGI steam, extra products, redrawn labels, text on screen.
```

---

## Bonus — The author's 20-second one-take chase (the exact prompt behind the cover shot, p.24)

The master example of Format A + speed ramps. Anatomy every prompt imitates: every object listed before use; speed marked on every beat (REAL → SLOW → REAL); physics RULES ("hands grab edges, feet slip, bodies land hard — no flips, no wire stunts"); camera path written step by step; breaks handheld only because a clearer rule (step-by-step gimbal path, never leaves the ground) replaces it.

```
Raw, real footage from a real low-budget Indian village film shoot, shot on a Sony FX30 with a 50mm lens. ONE CONTINUOUS 20-SECOND TRACKING TAKE WITH NO CUTS, shot at real 240fps and speed-ramped between real speed and deep slow motion. A serious, dangerous chase through and over a real village, every move physically possible. Dry, harsh midday, before the rain.
LOCATION: A narrow village lane between mud and brick houses at harsh midday. Along it: round cow-dung cakes stacked in a tall pile against a wall, a bamboo ladder leaning against a low house, a clay water matka on a roof ledge, flat concrete rooftops with a big cloth spread with red chillies drying in the sun, a narrow gap of about one and a half metres between two rooftops, a tall haystack of dry paddy straw at the end of the lane, an upturned charpai, a few hens, a tethered goat, a hand-built mud chulha with thin smoke, and electric wires overhead. Dry ground, no rain.
CHARACTERS: @char_maskman (the sack-hood man) running ahead, @char_allsuituphero (the village man) chasing a few metres behind, and an old woman sitting at a doorway.
WARDROBE: The village man as in his character sheet: black cotton cloth wrapped over his head and upper face with eye slits, a plain grey t-shirt with no print, black shorts, slippers, a black shawl knotted at the neck, a worn leather belt with a pouch. The sack-hood man as in his character sheet: jute-sack hood, loose beige clothes, brown tie. Head coverings never come off.
PROPS: The village objects listed above. Nothing else.
RULES: Serious and realistic; nobody gets hurt, and there are no comic moments. Every climb and jump is a real human move with real weight: hands grab edges, feet slip, bodies land hard. No flips, no wire stunts, no bullet-time moves. The camera stays on the ground for the whole take.
TIMING AND ACTION:
0–3s (REAL SPEED): The camera runs behind the village man at shoulder height down the lane. Ahead, the sack-hood man shoves the tall stack of cow-dung cakes, which collapses across the lane. The village man hops over the tumbling cakes without slowing.
3–6s (RAMPS DOWN TO DEEP SLOW MOTION): The sack-hood man scrambles up the bamboo ladder onto a low flat roof and kicks the clay matka off the ledge down at the village man. In slow motion the matka bursts on the ground just in front of him, a crown of water and clay shards exploding up through the sunlight, and the village man sidesteps through the spray.
6–9s (RAMPS BACK TO REAL SPEED): The village man climbs the ladder fast, two rungs at a time, and pulls himself onto the roof. The camera stays on the ground and runs along the lane below, tilting up: the two men race across the flat rooftops against the sky. The sack-hood man's feet tear through the cloth of drying red chillies, and the chillies scatter into the air.
9–12s (RAMPS DOWN TO DEEP SLOW MOTION): The camera, now low in the narrow gully between two houses, looks straight up. Above, against the bright sky, the sack-hood man leaps across the gap between the two rooftops, followed a moment later by the village man, his shawl flaring out behind him and red chillies falling past the lens.
12–15s (RAMPS BACK TO REAL SPEED): The camera runs out of the gully to the end of the lane. The sack-hood man drops off the roof edge into the tall haystack below, and straw bursts out. The village man drops in right after him.
15–18s (RAMPS DOWN TO DEEP SLOW MOTION): The sack-hood man scrambles out of the hay and flips the upturned charpai into the village man's path. In slow motion the village man vaults over it, one hand on the wooden frame, straw falling off his shoulders and hens scattering below him. The old woman at the doorway watches, perfectly still.
18–20s (RAMPS BACK TO REAL SPEED): Both men sprint out of the lane toward the open fields. The camera stays close behind the village man as the lane opens up into bright green wheat.
SOUND: Running feet on dust, cow-dung cakes thudding down, the ladder creaking, a clay pot shattering and water splashing, feet slapping on concrete roofs, chillies scattering, straw crunching, hens squawking, the charpai's wooden frame knocking. In the slow-motion stretches, sound drops to a deep, stretched whoosh with a heavy heartbeat thud, then snaps back on the ramp up. No music.
CAMERA & LOOK: Sony FX30, Super 35, 4K, shot at real 240fps and speed-ramped to 24fps playback, 1/500 shutter so water, clay, chillies and straw are crisp. 50mm prime at f/2.8, never a wide lens. Steady, smooth tracking on a running gimbal at ground level for the whole take: behind the runners in the lane, tilting up to the rooftops, low in the gully looking up, then out to the end of the lane. It never leaves the ground and never cuts. Every frame has depth: walls, posts and hanging cloth pass soft through the foreground, the runners are sharp, and the background is hazy. Harsh midday sun with hard shadows in the lanes, the rooftops bright against the sky, chulha smoke and straw dust glowing in the light, 5600K. Muted, slightly warm Rec.709 grade, fine grain, real mud, brick, clay, water, chillies and straw, no glossy CGI, no morphing. Looks like raw footage from a real village shoot.
```

Why that shot works (p.23): camera stays on the ground looking straight up · harsh midday backlight = silhouettes (drama free, no AI face to get wrong) · falling chillies = foreground plane (three-plane rule) · walls as leading lines · whole chase readable in one frame · deep slow-mo only in that beat, 1/500 shutter keeps chillies crisp. Lesson: hide and show — silhouettes/backs/wides hide mistakes; save sharp faces for close-ups that matter. No wide lens needed: angle + light, not distortion.

---

# APPENDIX B — REFERENCES (part of this skill, must be used exactly)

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

---

# APPENDIX C — REFERENCES (part of this skill, must be used exactly)

# References — The Prompt Book: 56 Prompts (Collections A–F)

Source: *The Prompt Book* by Sujal Jaiswar (Edition 1 · 2026) — prompts from the making of *Desi Superhero*. 10 exact prompts + 46 templates. Merged into this skill alongside the Field Guide's 18 templates (see `templates-18.md`): **74 prompts total** in one library.

## How to use this file (strict)

- **Yellow blanks are placeholders.** `@CHARACTER_1`, `@LOCATION_1`, `@PROP_1` … = put your own saved-element tag there. Same number = same element everywhere in that prompt. Never merge two numbers into one tag, never invent a face/outfit a sheet shows.
- **Exact collection (A)** keeps the author's real tags (`@char_allsuituphero`, `@loc_arena-1-gloomy`, `@prop_revolver` …). Study how he writes/tags, then swap each `@tag` for your own saved element, role for role, count for count.
- **Info bar on every prompt:** Type · Best for · Length · You need (sheets). Honour the length/event maths in SKILL.md §9 even inside an exact prompt.
- Keep the prompt's camera, look block and AVOID logic exactly; change only the story and the blanks. Test at 480p, 2–3 takes; upscale only the winner.
- **Safety override:** when you *generate your own version* of a risky beat (e.g. A03's revolver POV), apply SKILL.md §8 restaging. The exact texts below are preserved as the author wrote them, for study.

## Index by what you want to make

| Goal | Prompt IDs |
|---|---|
| Chase / action | A01 A02 A03 A04 A05 A09 |
| Comedy | A10 B01 B02 B04 B05 B06 D03 D04 |
| Dark comedy | D06 D07 D08 |
| Emotional / flashback | A06 A07 D05 D09 |
| Hero entrance in slow motion | A08 B03 |
| Kids & village life | B06 B07 B08 B09 |
| Romance / trailer | D01 D02 |
| Music video / reel | A10 E01 E02 E10 + all of E |
| Product ad | C03 C04 F01 F02 |
| Behind the scenes / found footage | C01 C02 C05 |

## Collections

- **A · Desi Superhero · Exact** (10 prompts) — Ten prompts exactly as used in the series, with the author's real tags. Read these first to see how he writes and tags. Swap each @tag for your own saved element.
- **B · Desi Superhero · Templates** (9 prompts) — Village comedy, hero moments and everyday life — with yellow blanks where the author's tags were.
- **C · Behind the Scenes** (5 prompts) — Candid on-set moments and natural product placements that feel filmed on a phone between takes.
- **D · Korean Drama** (9 prompts) — Trailers, romance, comedy-drama and grief — soft film looks and slow emotion.
- **E · Night Street Reel** (21 prompts) — A full night-bike music reel: one one-take pass (E01), 8 fast shots (E02–E09) and 12 calm shots (E10–E21). Mix and cut them to a beat.
- **F · Product** (2 prompts) — Apparel ad films you can point at any product.

---

## Collection A — Desi Superhero · Exact

Ten prompts exactly as used in the series, with the author's real tags. Read these first to see how he writes and tags. Swap each @tag for your own saved element.

### A01 — The Rooftop Chase · 20-second one-take

**Type:** Exact · as used · **Best for:** Action · chase · **Length:** 20 s · **You need:** Your own sheets

```text
Raw, real footage from a real low-budget Indian village film shoot, shot on a Sony FX30 with a 50mm lens. ONE CONTINUOUS 20-SECOND TRACKING TAKE WITH NO CUTS, shot at real 240fps and speed-ramped between real speed and deep slow motion. A serious, dangerous chase through and over a real village, every move physically possible. Dry, harsh midday, before the rain.
LOCATION: A narrow village lane between mud and brick houses at harsh midday. Along it: round cow-dung cakes stacked in a tall pile against a wall, a bamboo ladder leaning against a low house, a clay water matka on a roof ledge, flat concrete rooftops with a big cloth spread with red chillies drying in the sun, a narrow gap of about one and a half metres between two rooftops, a tall haystack of dry paddy straw at the end of the lane, an upturned charpai, a few hens, a tethered goat, a hand-built mud chulha with thin smoke, and electric wires overhead. Dry ground, no rain.
CHARACTERS: @char_maskman (the sack-hood man) running ahead, @char_allsuituphero (the village man) chasing a few metres behind, and an old woman sitting at a doorway.
WARDROBE: The village man as in his character sheet: black cotton cloth wrapped over his head and upper face with eye slits, a plain grey t-shirt with no print, black shorts, slippers, a black shawl knotted at the neck, a worn leather belt with a pouch. The sack-hood man as in his character sheet: jute-sack hood, loose beige clothes, brown tie. Head coverings never come off.
PROPS: The village objects listed above. Nothing else.
RULES: Serious and realistic; nobody gets hurt, and there are no comic moments. Every climb and jump is a real human move with real weight: hands grab edges, feet slip, bodies land hard. No flips, no wire stunts, no bullet-time moves. The camera stays on the ground for the whole take.
TIMING AND ACTION: 0–3s (REAL SPEED): The camera runs behind the village man at shoulder height down the lane. Ahead, the sack-hood man shoves the tall stack of cow-dung cakes, which collapses across the lane. The village man hops over the tumbling cakes without slowing. 3–6s (RAMPS DOWN TO DEEP SLOW MOTION): The sack-hood man scrambles up the bamboo ladder onto a low flat roof and kicks the clay matka off the ledge down at the village man. In slow motion the matka bursts on the ground just in front of him, a crown of water and clay shards exploding up through the sunlight, and the village man sidesteps through the spray. 6–9s (RAMPS BACK TO REAL SPEED): The village man climbs the ladder fast, two rungs at a time, and pulls himself onto the roof. The camera stays on the ground and runs along the lane below, tilting up: the two men race across the flat rooftops against the sky. The sack-hood man’s feet tear through the cloth of drying red chillies, and the chillies scatter into the air. 9–12s (RAMPS DOWN TO DEEP SLOW MOTION): The camera, now low in the narrow gully between two houses, looks straight up. Above, against the bright sky, the sack-hood man leaps across the gap between the two rooftops, followed a moment later by the village man, his shawl flaring out behind him and red chillies falling past the lens. 12–15s (RAMPS BACK TO REAL SPEED): The camera runs out of the gully to the end of the lane. The sack-hood man drops off the roof edge into the tall haystack below, and straw bursts out. The village man drops in right after him. 15–18s (RAMPS DOWN TO DEEP SLOW MOTION): The sack-hood man scrambles out of the hay and flips the upturned charpai into the village man’s path. In slow motion the village man vaults over it, one hand on the wooden frame, straw falling off his shoulders and hens scattering below him. The old woman at the doorway watches, perfectly still. 18–20s (RAMPS BACK TO REAL SPEED): Both men sprint out of the lane toward the open fields. The camera stays close behind the village man as the lane opens up into bright green wheat.
SOUND: Running feet on dust, cow-dung cakes thudding down, the ladder creaking, a clay pot shattering and water splashing, feet slapping on concrete roofs, chillies scattering, straw crunching, hens squawking, the charpai’s wooden frame knocking. In the slow-motion stretches, sound drops to a deep, stretched whoosh with a heavy heartbeat thud, then snaps back on the ramp up. No music.
CAMERA & LOOK: Sony FX30, Super 35, 4K, shot at real 240fps and speed-ramped to 24fps playback, 1/500 shutter so water, clay, chillies and straw are crisp. 50mm prime at f/2.8, never a wide lens. Steady, smooth tracking on a running gimbal at ground level for the whole take: behind the runners in the lane, tilting up to the rooftops, low in the gully looking up, then out to the end of the lane. It never leaves the ground and never cuts. Every frame has depth: walls, posts and hanging cloth pass soft through the foreground, the runners are sharp, and the background is hazy. Harsh midday sun with hard shadows in the lanes, the rooftops bright against the sky, chulha smoke and straw dust glowing in the light, 5600K. Muted, slightly warm Rec.709 grade, fine grain, real mud, brick, clay, water, chillies and straw, no glossy CGI, no morphing. Looks like raw footage from a real village shoot.
```

### A02 — The Cliff Jump into the Lake

**Type:** Exact · as used · **Best for:** Action · stunt · **Length:** 20 s · **You need:** Your own sheets

```text
Raw, real handheld footage shot on a Sony FX30 with a 60mm lens. Natural and realistic, not CGI. Dramatic and tense. Visible handheld camera shake even in slow motion. Multiple camera angles cut together, from the ledge, from the side, from the shore below and from underwater. Simple and clean: only the characters, the rickshaw and the buffalo are in the air, nothing else.
LOCATION: @loc_lake: a rocky ledge at the end of a dirt road, about 6–8 metres above a wide, still lake with murky greenish water, morning, light mist on the water.
CHARACTERS: @char_clown on the saddle of @prop_rickshaw, @char_hero and @char_kid on the back seat, @char_buffalopet galloping beside the rickshaw with no rider.
RULES: @char_clown stays seated on the saddle, gripping the handlebar, until they hit the water. The kid is held safely by the hero the whole time; he is never alone in the air. Nothing flies off: no props, no debris, no lollipops, no loose clothing.
STORY: The rickshaw and the buffalo go over the edge together. In mid-air, the hero pulls the kid tight to his chest and pushes off the rickshaw onto the buffalo's back. All of them fall into the lake.
SHOT 1 (0–2.5s): Normal speed. Low angle on a 24mm lens from the rocks at the edge of the ledge: the rickshaw wheels and the buffalo's hooves race toward the lens and over the edge, right above the camera.
SHOT 2 (2.5–5.5s): Slow motion (real 120fps, handheld, grainy). Wide on a 100mm telephoto from the far shore of the lake, looking up at the cliff: the rickshaw and the buffalo leave the ledge side by side against the pale morning sky, small in the frame, the drop huge beneath them.
SHOT 3 (5.5–8.5s): Slow motion. Medium on the 60mm lens, side angle in mid-air: the hero wraps both arms around the kid and pulls him tight against his chest. The kid grips the hero's vest with both hands.
SHOT 4 (8.5–11.5s): Slow motion. Medium on a 35mm lens: holding the kid, the hero pushes off the falling rickshaw with one foot and lands on the buffalo's back in mid-air, his free arm locking around the buffalo's neck. The kid is safe between his arm and chest. The locket hangs on its chain at the buffalo's neck.
SHOT 5 (11.5–13.5s): Slow motion. Close-up on the 60mm lens of the clown in mid-air, still clutching the handlebar, looking down at the water, eyes wide with fear.
SHOT 6 (13.5–15.5s): Slow motion. POV looking straight down from the falling rickshaw on a 24mm lens: the dark green water rushing up.
SHOT 7 (15.5–17.5s): Wide on a 100mm lens from the far shore, normal speed, handheld: two big splashes, the buffalo with the hero and kid, then the rickshaw with the clown. White water rises and falls.
SHOT 8 (17.5–20s): Underwater on a 24mm lens, handheld, murky green water, floating silt: the buffalo plunges in through a burst of bubbles, the hero still holding the kid tight against him, then kicks upward toward the light. The rickshaw sinks slowly past in the background.
CAMERA & LOOK: Shot on Sony FX30, Super 35 sensor, 4K 24fps, shutter 1/50; slow-motion shots are real 120fps high-frame-rate footage conformed to 24fps, still handheld, shaky and grainy. Main lens 60mm prime at f/2.8 for medium and close-up shots, plus 24mm, 35mm and 100mm telephoto. Fully handheld, no gimbal, no drone: visible shake, drifting framing, autofocus hunting, water droplets on the lens after the splash. Soft natural morning daylight only, light mist on the water, murky underwater visibility. White balance 5200K, Standard Rec.709 ungraded, natural muted colours, crushed blacks, visible sensor grain. Matte, natural surfaces: no shine on the water, no bloom, no glow. Real rock, murky water, skin, fabric, buffalo hide. Looks like real footage from an Indian village shoot.
AVOID: comedy, CGI look, video-game look, plastic or airbrushed skin, glow, bloom, lens flare, light rays, underwater sun rays, sparkles, glossy reflections, HDR look, oversaturated or graded colours, crystal-clear water, smooth gimbal or drone shots, superhero-movie styling, flying debris, floating props, lollipops, extra objects in the air, the child falling alone, morphing faces, extra limbs.
```

### A03 — The Revolver in the Rain · one-shot POV

**Type:** Exact · as used · **Best for:** Thriller · POV · **Length:** 10 s · **You need:** Your own sheets

```text
Raw, real footage from a real low-budget Indian village film shoot, shot on a Sony FX30 with a 60mm lens. ONE SINGLE CONTINUOUS POV SHOT, NO CUTS, slow motion (real 120fps conformed to 24fps). A serious, heavy low-angle shot in the rain.
LOCATION: @loc_arena-1-gloomy in steady monsoon rain, more than a drizzle but not a downpour, under a dark grey sky. Rain streaks are clearly visible across the whole frame, backlit against the sky.
CHARACTER: @char_allsuituphero (the village man).
WARDROBE: Black cotton cloth wrapped over his head and upper face with eye slits, soaked and heavy, a wet black shawl knotted at his neck and hanging down, a plain grey t-shirt with no print, darkened by the rain. The head covering never comes off.
PROPS: The rusty @prop_revolver with its worn wooden grip and straight barrel. Nothing else.
FRAMING (fixed for the whole shot): An extreme low angle. The camera lies almost on the ground, at the eye position of a man on his back, tilted steeply up. The village man towers over the camera, seen from below: his body rises from the bottom of the frame to his head in the upper-centre, against the dark, open grey sky, with rain falling down toward the lens from above him. His right arm extends down toward the camera, the revolver held about 40cm from the lens, the muzzle centred and turned about 10 degrees off the lens axis so a sliver of the straight barrel’s side shows. His face is directly behind the gun, about one and a half metres away.
GUN MOVEMENT: Because the gun is so close to the lens, the barrel has a slight, natural, constant tremble and drift, small and real.
FOCUS (the only thing that changes):
0–2s: Focus on the revolver. The muzzle, front sight and rusted cylinder are sharp, rain hitting the barrel and dripping off the muzzle toward the lens. His face behind is a soft, dark blur against the sky.
2–3s: Focus slowly shifts from the gun to his face. The gun melts into a large soft shape in the foreground.
3–8s: Hold focus on his face, seen from below. The soaked black cloth is sharp, rain running down it and dripping from his chin, his eyes visible through the slits. He looks straight down into the lens, calm and cold, without blinking. The soft gun still trembles slightly in the foreground, and rain keeps falling between him and the lens.
8–9.5s: Focus slowly shifts back from his face to the revolver. The muzzle becomes sharp again, and his face melts back into a blur.
9.5–10s: Hold on the sharp muzzle.
SOUND: Steady rain stretched in slow motion, water dripping off metal, one slow breath. No music.
CAMERA & LOOK: Sony FX30, Super 35, 4K, real 120fps conformed to 24fps, 1/250 shutter so the raindrops are crisp streaks. 60mm prime at f/2, very shallow depth of field, so only the gun or only the face is ever sharp. Smooth, slightly imperfect manual focus pulls that overshoot a touch and settle, like a real focus puller. The camera rests near the ground, steady, with only a faint natural sway. One or two small raindrops sit on the edge of the lens filter, soft and out of focus at the frame corner. The bright grey sky behind him gives a cool rim of light on the wet barrel and the edges of his head cloth; his face is in soft shade from below, with a small catch-light in the eyes. Slight highlight bloom where the sky meets his silhouette, 6000K. Cool, desaturated, cinematic Rec.709 grade, fine sensor grain, mild compression softness, real rusted metal, wet cotton and rain, no glossy CGI, no morphing. Looks like raw footage from a real village shoot.
```

### A04 — The Rickshaw Chase

**Type:** Exact · as used · **Best for:** Action · comedy chase · **Length:** 3 s · **You need:** Your own sheets

```text
Raw, real handheld footage shot on a Sony FX30 with a 60mm lens by camera operators on moving vehicles. Natural and realistic, not CGI. Fast, tense chase. Strong, bumpy visible camera shake throughout. Multiple camera angles, about 2–3 seconds per shot, mixing normal speed with real slow motion.
LOCATION: @loc_village-road, a tree-lined dirt road between fields, morning, dust hanging in the air.
CHARACTERS: @char_hero on the back of @prop_rickshaw, @char_clown on the saddle pedaling, @char_buffalopet galloping beside them with no rider. One old bullock-cart driver.
RULES: The clown stays seated on the saddle, pedaling, the whole time. The riderless buffalo gallops right beside the rickshaw in every shot, a heavy silver pendant swinging at its neck. The two men only push, pull and grab for control of the rickshaw.
STORY: The clown pushes the masked man and swerves, and he almost slips off but climbs back on. They swerve past a bullock cart, and he reaches for the brake.
SHOT 1 (0–2.5s): Slow motion. Side medium on a 35mm lens from the buffalo's side: the clown pushes him with one arm and swerves. He slips off the side of the rickshaw, one hand holding the seat frame, his feet just above the road. The buffalo gallops right beside him.
SHOT 2 (2.5–5s): Close-up on the 60mm lens: his hand gripping the rusty seat frame, knuckles straining, as he pulls himself back up onto the seat.
SHOT 3 (5–7.5s): Front wide on a 24mm lens, the camera vehicle ahead and shaking hard: a slow bullock cart loaded with hay sits in the road ahead. The clown swerves at the last second and passes it by inches, and the buffalo goes around the other side. The old cart driver stares, his mouth open.
SHOT 4 (7.5–10s): Slow motion. Close-up on the 60mm lens: the masked man reaches past the clown and squeezes the brake lever. The clown pulls his fingers off it, and they lock eyes, inches apart. The buffalo's head is beside them in the background, the pendant swinging.
CAMERA & LOOK: Shot on Sony FX30, Super 35 sensor, 4K 24fps, shutter 1/50; slow motion is real 120fps footage conformed to 24fps, still handheld and grainy. Main lens 60mm prime at f/2.8, plus 24mm and 35mm. Handheld or vehicle-mounted, no gimbal, no drone: heavy road vibration, fast whip-pans, rolling-shutter wobble, horizon tilting, autofocus hunting through the dust, sudden 1.5x digital punch-ins. Soft natural morning daylight only, dust in the air. White balance 5200K, Standard Rec.709 ungraded, natural muted colours, visible sensor grain. Matte surfaces, no bloom, no glow. Real skin, sweat, face paint, fabric, rust, hay, buffalo hide, dirt road. Looks like real footage from an Indian village shoot.
AVOID: CGI look, video-game look, stylized action-movie look, plastic skin, glow, bloom, lens flare, HDR look, oversaturated colours, smooth gimbal or drone shots, the buffalo falling behind, the clown off the saddle, extra people, extra vehicles, logos, emblems, morphing faces, morphing vehicles, extra limbs.
```

### A05 — The Cycle-Shop Brawl

**Type:** Exact · as used · **Best for:** Action · fight · **Length:** 20 s · **You need:** Your own sheets

```text
Real footage from an Indian village action film, shot like a high-end production but with a raw, documentary texture. Hiding in the dark cycle-repair shop, the clown watches the masked man's feet stop outside the half-shutter. The shutter is wrenched open, daylight floods in, and the two crash through the shop in a slow-motion brawl that smashes the workbench and brings down the tyre rack. About 20 seconds, 6 shots, hard cuts. No dialogue.
LOCATION: Inside @loc_shop-open, a small, cluttered village cycle-repair shop: grease-stained plaster walls; a wooden workbench with a vice, spanners, grease tins and a tray of nuts; a wall rack of hanging tyres and inner tubes; a bicycle on a repair stand; a tall floor air pump; oil cans; a small framed photo @prop_frame (intact) hanging on the wall above the workbench. 1:35 pm. Before the shutter opens: dim interior, the only light a hard bright band at the bottom gap. After it opens: hard daylight pours in from the doorway, ~5600K, with dust thick in the beam. From SHOT 2 onward the shutter stays FULLY OPEN. LAYOUT (SAME IN EVERY SHOT): Seen from inside, the doorway is the bright opening. In side views the doorway is frame LEFT and the back wall is frame RIGHT. @char_desi fights from the doorway side (LEFT); @char_clown is driven toward the back (RIGHT). The workbench is along the far wall with @prop_frame above it; the tyre rack is on the right wall near the back; the repair-stand bicycle is centre-right. CONTINUITY (EVERY SHOT): @char_desi holds @prop_jhaado in his right hand until SHOT 4, when it is knocked loose and lands on the floor just inside the doorway, where it stays. @prop_blade stays clipped to his belt. @prop_frame stays on the wall. The red @prop_kerosine can sits on the floor under the tyre rack the whole time.
CHARACTERS: @char_clown (hiding, then fighting), @char_desi (entering, fighting).
WARDROBE: Everyone exactly as in their character sheets, sweaty and dusty from the lane. From SHOT 4: grease smears and sawdust on both.
PROPS: @prop_jhaado (as in the sheet). @prop_kerosine (red plastic 5-litre jerrycan, black cap, half full) on the floor under the tyre rack. @prop_frame (small wooden frame) on the wall. Old dry wooden workbench, about 1.5 m long. PACING: Each shot holds for its full length. Slow, motivated camera moves only; no whip pans, no sudden angle changes. Cuts only at the listed timecodes. Every action is clear and readable. MOTION RULE: One physical action per shot. Facial changes and head turns at real speed. No one speaks, no lip movement.
RULES: No blood. Both fighters show real effort: veins, sliding feet, gasping. Objects keep real weight: the bench crashes, tyres bounce and roll, tools scatter.
SHOT 1 (0–5s): Handheld on 60mm, low, from @char_clown's hiding place crouched behind the repair-stand bicycle, spokes and his hand gripping the frame soft in the foreground, showing what he sees: the dim shop and the bright 1 m gap under the half-shutter. @char_desi's sandalled feet and the bristle tip of @prop_jhaado walk into the gap and stop. The clown's fingers tighten on the frame.
SHOT 2 (5–9s): Same position: @char_desi's fingers hook under the shutter's bottom edge and heave it up in one pull. The shutter rolls up and daylight floods the room in a rising band, dust exploding into the beam; he is a silhouette in the doorway for a beat, then the exposure settles to show him, chest heaving, jhaado in his right hand.
SHOT 3 (9–11s): Handheld side view at chest height on 60mm, doorway frame left: @char_clown bursts up from behind the stand and shoves the bicycle at @char_desi; it clatters into his shins at real speed.
SHOT 4 (11–15s): Handheld 240fps slow motion, Dutch angle 15°, on 60mm: the two grapple and crash into the wooden workbench. A leg snaps and the top folds; spanners, grease tins and nuts lift and hang in the door light, sawdust blooms and glows, and @prop_jhaado spins out of Desi's hand toward the doorway. Camera jolts on the impact and settles a beat late.
SHOT 5 (15–18s): Handheld 240fps slow motion, low side view, on 60mm: @char_clown is flung back into the tyre rack; tyres and inner tubes rain down around him, one tyre bouncing toward the lens, his coat flaring.
SHOT 6 (18–20s): Handheld at floor level on 60mm at real speed, a fallen tyre soft in the foreground: @char_clown sprawled among the tyres, his hand landing beside the red @prop_kerosine can. His eyes slide to it. Hold.
SOUND: None. Silent film; generate no audio at all: no music, no dialogue, no ambience, no effects.
CAMERA & LOOK: Real-speed shots on a Sony FX30, Super 35, 4K 24fps, 1/50 shutter. Slow-motion shots on a high-speed camera at 240fps, 1/500 shutter, conformed to 24fps. Every shot on a 60mm prime at f/2. Shoulder-rig handheld: steady before a hit, a sharp jolt on contact, settling a beat late. Shallow depth of field with something soft in the foreground of most shots. A dim interior lit by one hard daylight opening; shadows hold detail, never crushed. Neutral white balance, true brown skin tones, earth tones, gentle contrast, fine grain, mild compression. Real sweat, pores, dust and cloth; no glossy CGI, no beauty smoothing. No teal-and-orange grade, no glow, no bloom, no heavy bokeh balls, no oversaturation.
```

### A06 — The Boy Becomes the Old Man · flashback dissolve

**Type:** Exact · as used · **Best for:** Drama · flashback · **Length:** 12 s · **You need:** Your own sheets

```text
Real footage from an Indian village drama film, shot like a high-end production but with a raw, documentary texture. Two quick golden memories of a father and son playing. Then the camera drifts slowly in on the boy's laughing face, and in one unbroken move that face becomes the old man's face today, set and quiet, as the camera pulls back to show him cycling down a village road. About 12 seconds, 3 shots, hard cuts. No dialogue.
LOCATION: TWO times. - Flashback (SHOTS 1–2 and the start of SHOT 3): the packed-earth village lane and the step of the clean new @loc_shop-open. 5:30 pm, low golden sun from frame LEFT ~5200K, no warm filter, dust glowing softly in the air. - Present (end of SHOT 3): an open village road of packed earth between flat fields, a row of eucalyptus trees on frame right, electricity poles. 6:30 pm, just after sunset: the sky still glowing soft and warm on frame LEFT, ~5600K, light dust trailing his wheels. LIGHT MATCH (CRITICAL FOR SHOT 3): both faces are lit the SAME way: a soft warm key from frame LEFT at about 45°, a gentle natural fill on the right cheek, the same exposure and contrast, the eyes clearly lit with a small catchlight. Only the background changes across the dissolve; the face lighting stays constant. LAYOUT (SAME IN EVERY SHOT): Flashback: the father always on frame LEFT of the boy. In SHOT 3 the boy's face is centred with his eyes on the upper third; @char_hero1's face appears in EXACTLY the same position and size, eyes on the same line. Present: the road runs straight toward the lens. CONTINUITY (EVERY SHOT): The same father and son; each shot is a different day, with outfits as tagged. @char_kid3 in SHOT 3: his face, hair and clothes exactly as in his character sheet, a round, smooth child's face, until the dissolve. @char_hero1 (present): identical face, white beard, wild grey hair and clothes as in his sheet; ash on his knees and trouser hems; both hands on the handlebars of @prop_cycle.
CHARACTERS: @char_dadv1 / @char_dadv3 (the same father in two outfits), @char_kid1 / @char_kid3 (the same son in two outfits), @char_hero1 (the present; the boy's face dissolves into his).
WARDROBE: Everyone exactly as in their character sheets; dust on the kid's knees; road dust and ash on @char_hero1.
PROPS: Two old bicycle tyres and two short sticks (SHOT 1). Two roasted corn cobs with lime and red chilli (SHOT 2). @prop_cycle (old black roadster). PACING: Each shot holds for its full length. Slow, motivated camera moves only; no whip pans, no sudden angle changes. Cuts only at the listed timecodes. SHOT 3 is ONE continuous shot: the transition is very slow and very smooth. MOTION RULE: One physical action per shot in SHOTS 1–2. Laughter and facial changes at real speed except where SHOT 3 says slow motion. No one speaks, no lip movement.
RULES: No blood. Only his father touches the boy. Unposed, real joy in the flashback; @char_hero1 is quiet and set, not crying, not shouting.
SHOT 1 (0–2.5s) [@char_dadv1 + @char_kid1]: Handheld walking-pace track on 60mm, ahead of them, low, dust soft in the foreground: @char_kid1 and @char_dadv1 race down the golden lane, each rolling an old bicycle tyre with a stick, the boy pulling ahead and glancing back, triumphant.
SHOT 2 (2.5–5s) [@char_dadv3 + @char_kid3]: Handheld side view on 60mm, sitting on the step of the new shop, a corn husk soft in the foreground: @char_dadv3 bites his roasted corn and pulls an exaggerated "too spicy" face, fanning his tongue, while @char_kid3 doubles over laughing.
SHOT 3 (5–12s) [@char_kid3 → @char_hero1]: Handheld on 60mm, ONE continuous shot with no cut. (5–8.5s) True 240fps slow motion: a very slow push-in on @char_kid3's laughing face on the shop step, eyes creased, curls bouncing softly, the low sun lighting him from frame left, warm dust drifting past. (8.5–10s) Holding the exact same framing and face lighting, the boy's face slowly and smoothly dissolves into @char_hero1's face, eyes in exactly the same place. The background softly changes from the shop step to the open dusk road, the motion eases back to real speed, and the laugh settles into the old man's still, set expression: jaw firm, eyes forward, the breeze lifting his grey hair. (10–12s) Real speed: the camera, travelling ahead of him, slowly pulls back from his face to reveal @char_hero1 cycling @prop_cycle straight toward the lens down the village road, fields on both sides, dust trailing his wheels. Hold on him riding.
SOUND: None. Silent film; generate no audio at all: no music, no dialogue, no ambience, no effects.
CAMERA & LOOK: Real-speed shots on a Sony FX30, Super 35, 4K 24fps, 1/50 shutter. The slow-motion part of SHOT 3 on a high-speed camera at 240fps, 1/500 shutter, conformed to 24fps, easing back to real speed within the shot. Every shot on a 60mm prime at f/2; the pull-back is a physical camera move, not a zoom lens. Shoulder-rig handheld: soft breathing sway, slow and steady during the transition. Deep staging in every frame: a soft foreground object, the sharp subject, a hazy background. Balanced, natural exposure on every face: no blown highlights, no crushed shadows, a soft warm key from frame left in all three shots. Matched texture across the dissolve: the same fine film grain and mild compression on both faces, real pores and fine skin detail on the boy and on the old man alike, no smoothing on the child, no over-sharpening on the old man, true brown skin tones on both. Neutral white balance, earth tones, gentle contrast. Real sweat, dust and cloth; no glossy CGI.
```

### A07 — The Paper-Boat Tattoo · grief in slow motion

**Type:** Exact · as used · **Best for:** Emotional · slow motion · **Length:** 7 s · **You need:** Your own sheets

```text
Raw handheld village footage, one quiet moment of grief in slow motion. Sony FX30. Three long, slow handheld shots joined by two soft cuts. Gentle, heavy, deeply emotional, not graphic.
LOCATION: Inside @loc_captiveroom: bare mud floor, spilled tomatoes and onions near the open door, a single shaft of daylight from the door cutting through slowly floating dust, the rest of the room in deep soft shadow. No bed or charpai anywhere.
CHARACTERS: @char_femalehero lying on her back on the bare mud floor. @char_mainherointshirt kneeling beside her.
WARDROBE: Both exactly as in their character sheets. Her dark cotton shawl lies across her body and covers her left forearm. @char_mainherointshirt wears his black mask the whole time; it never comes off. TATTOO: On the inner side of @char_femalehero's left forearm, a small traditional Indian village godna tattoo in faded dark green ink: a simple line drawing of a small folded paper boat, about 4 cm wide, slightly blurred with age, hand-pricked and imperfect. It is hidden under the shawl until Shot 2.
RULES: Her body stays lying on the mud floor the whole time; he does not pick her up or carry her. Only her head rests on his lap. She lies still with her eyes closed and a peaceful face, as if in a deep sleep. No blood, no wound. He is never shocked or startled: his emotion is quiet, slow, heartbroken crying. Every movement and every change of expression is slow and gentle.
SHOT 1 (about 7 seconds), SLOW MOTION (real 120fps), handheld on 35mm from floor level, creeping slowly closer: she lies on the mud floor in the shaft of light. He kneels beside her, slides one hand under her head, and very gently lifts it a little and rests it on his lap. Her body stays on the floor. He looks down at her face, his fingers resting in her hair. His breath begins to shake.
SHOT 2 (about 6 seconds), SLOW MOTION (real 120fps), handheld macro on 100mm, slowly drifting: her left arm lies beside her on the mud floor, covered by the edge of her dark shawl. His fingers slowly lift the shawl and fold it back off her forearm. The small faded dark-green paper boat tattoo is revealed on her inner forearm, its lines soft in the daylight. His thumb rests on it gently and stays there.
SHOT 3 (about 7 seconds), SLOW MOTION (real 120fps), handheld close-up on 60mm on @char_mainherointshirt's masked face, low and close: he is looking down at the tattoo, calm and still. His eyes slowly fill, his chin trembles, and tears slowly run down from beneath his mask. He cries quietly, his shoulders shaking softly, still looking at her arm. The camera holds on him.
SOUND: None. Completely silent.
LOOK: Sony FX30, 4K 24fps, 1/50 shutter; every shot is real 120fps conformed to 24fps. Lenses: 35mm, 60mm f/2 and 100mm macro, very shallow depth of field. Real handheld: gentle, unsteady breathing sway and small natural shake, slow drifting moves, never a fast move. Real weight; tears, dust and fabric move like the real thing; no morphing; his mask never comes off. One hard shaft of daylight from the door, deep soft shadows elsewhere. 5200K, Rec.709 ungraded, muted natural colours, visible grain, mild compression. Real skin pores, sweat, tears, faded tattoo ink, mud. Raw real footage.
```

### A08 — The Hero's Return · slow-motion procession

**Type:** Exact · as used · **Best for:** Drama · procession · **Length:** 10 s · **You need:** Your own sheets

```text
Raw, real handheld footage shot on a Sony FX30 with a 60mm lens by a camera operator on foot. Natural and realistic, not CGI. Quietly triumphant. Almost all real slow motion, with visible handheld camera shake. Multiple camera angles cut together like a real edited film.
LOCATION: @loc_village-road, a tree-lined dirt road leading back into the village, morning haze, dust in the air.
CHARACTERS: @char_hero sitting on top of @char_buffalopet with @char_boy sitting in front of him. @char_clown walking behind the buffalo, his hands bound in front of him with a thick rope; the masked man holds the other end. A few village children walking alongside.
RULES: The clown walks on his own feet behind the buffalo. The children walk freely and calmly. Keep most children slightly out of focus or in the background; only one or two faces sharp at a time.
STORY: The masked man rides the buffalo back into the village with the little boy, leading the defeated clown on a rope, while the children walk home beside them.
SHOT 1 (0–3s): Very slow motion (real 120fps, handheld, grainy). Front-on wide on a 100mm telephoto down @loc_village-road: the masked man on top of the buffalo with the boy in front of him, holding the rope. The clown walks behind, the rope taut. Children walk on both sides of the buffalo, slightly out of focus, dust hanging in the air.
SHOT 2 (3–5s): Very slow motion. Close-up on the 60mm lens of the clown's bound hands and the rope pulling, tilting up to his face: smeared face paint, wet hair, exhausted, head down.
SHOT 3 (5–7.5s): Very slow motion. Side tracking on a 35mm lens at a child's eye level: the children walk beside the buffalo; one small girl holds the hand of a smaller boy. Calm faces. The buffalo's legs and the heavy silver pendant swinging at its neck pass in the foreground.
SHOT 4 (7.5–10s): Very slow motion. Wide from behind on a 24mm lens, the operator walking: the whole group moves away down the road toward the village, the masked man tall on the buffalo, the clown walking behind on the rope, the children around them, dust rising.
CAMERA & LOOK: Shot on Sony FX30, Super 35 sensor; slow motion is real 120fps high-frame-rate footage conformed to 24fps, still handheld, shaky and grainy. Main lens 60mm prime at f/2.8 for close-ups, plus 24mm, 35mm and 100mm telephoto. Fully handheld, no gimbal, no stabilizer, no drone: visible camera shake, breathing sway, gentle drift. Soft natural morning daylight only, haze and dust in the air. White balance 5200K, Standard Rec.709 ungraded, natural muted colours, slightly crushed blacks, visible sensor grain, mild compression softness. Matte, natural surfaces: no shine on the pendant, skin or hide, no bloom, no glow. Real dust, wet fabric, smeared face paint, buffalo hide. Looks like real footage from an Indian village shoot.
AVOID: comedy, CGI look, video-game look, stylized action-movie look, plastic or airbrushed skin, glow, bloom, lens flare, light rays, sparkles, HDR look, oversaturated or graded colours, smooth gimbal or drone shots, duplicated faces, extra adults, logos, emblems, extra random objects, morphing faces, extra limbs.
```

### A09 — The Fight Ground · 9 shots

**Type:** Exact · as used · **Best for:** Action · comedy fight · **Length:** 15 s · **You need:** Your own sheets

```text
TAGS: @CLOWN, @char_classic, @char_bucket, @the-fight-ground
DURATION: 15 seconds. Silent film: no dialogue, no talking mouths, everything told through gesture and expression.
SETTING & CONTINUITY: @the-fight-ground at night, immediately after the first fight. The chai uncle has left with his chair, so the ground is empty with no chairs or stools. A bamboo pole with a bare tube light stands in the centre, the large banyan tree is on the left in deep shadow, and the glowing mela and coloured giant wheel are far behind under storm clouds. Strong wind, dry packed earth. Classic lies face-down in the dust, costume dusty, mask crooked. The clown's hands are empty.
SHOT 1 (0–2s): Extreme close-up at ground level: the clown's worn shoe pressing down on the side of Classic's masked head, his cheek squashed into the dust, a small puff of dust lifting from his breath. Camera: 60mm, lens almost resting in the dirt, very shallow focus on the shoe and mask. Slow motion, 60fps played at 24fps.
SHOT 2 (2–4s): High angle looking down over the clown's shoulder: Classic pushes up on both palms with his arms shaking. The clown leans his weight onto his foot and pins him flat again. Camera: 24mm, handheld from above head height, 10-degree Dutch tilt, slight shake. Real speed.
SHOT 3 (4–6s): Low side profile: keeping his foot on Classic's head, the clown slowly bends his knee and crouches, tilting his head sideways almost to the ground to look into Classic's eye from the side, with a slow, smug grin. Camera: 60mm at ground level, slow handheld push-in on the clown's sideways face. Real speed.
SHOT 4 (6–7s): Macro on Classic's eye through the mask hole: angry, red, dust on his eyelashes, eye sliding toward the clown. Camera: 60mm macro, extreme close-up, focus breathing. Slow motion, 60fps.
SHOT 5 (7–8.5s): The clown raises one finger and opens his mouth as if about to say something. The camera whip-pans right to @char_bucket sprinting in from the darkness, looking back over his shoulder, not seeing where he is going. Camera: 30mm, fast handheld whip pan with heavy motion blur. Real speed.
SHOT 6 (8.5–10s): Wide at ground level: Bucket trips over Classic's legs and crashes into the crouching clown. Both tumble sideways into the dust and a huge dust cloud bursts up into the tube light. Camera: 24mm, ground-level side angle. Super slow motion, 120fps played at 24fps.
SHOT 7 (10–12s): Medium close-up: Bucket on his knees with his palms pressed together, bowing again and again in a silent apology, then frantically patting dust off the clown's patched coat. Quick insert: the clown flat on his back, dazed, eyes rolling. Camera: 60mm, handheld, a snap zoom into the clown's dazed face. Real speed.
SHOT 8 (12–13.5s): Close-up through the rectangular window of Bucket's helmet: his eyes widen as he notices Classic, and both hands slap the sides of his helmet in shock. Camera: 60mm, snap zoom into the helmet window. Slow motion, 60fps.
SHOT 9 (13.5–15s): Extreme close-up of Bucket's gloved hand and Classic's dusty bare hand locking. Cut to a low-angle two-shot of Classic being pulled to his feet, both standing shoulder to shoulder facing the clown, who is slowly sitting up behind the settling dust. Camera: 60mm on the hands at 120fps, then a 30mm low angle, handheld, slight sideways drift.
CAMERA & LOOK: Shot on a Sony FX30 (Super 35) with prime lenses (24mm, 30mm, 60mm), wide open at f/1.8–f/2.8 for shallow depth of field. The mela lights blur into soft round bokeh. S-Cinetone colour profile: natural skin tones, slightly warm mid-tones, muted greens, gentle contrast, blacks lifted rather than crushed, no stylised grade. ISO 3200 with fine organic grain visible in the shadows. 180-degree shutter, so there is natural motion blur at real speed and crisp frames in slow motion. Handheld operator on foot with no gimbal: breathing sway, micro-shake, small reframing corrections, occasional focus misses pulled back in, focus breathing on racks, snap zooms on reactions, 10–15 degree Dutch tilts during chaos. Practical light only: the bare cool-white tube light falling off fast into darkness, magenta, green and blue spill from the giant wheel as a rim light, distant lightning. Soft highlight roll-off, slight halation and lens flare when facing the tube light. Real skin pores, sweat, dust stuck to sweat, cracked face paint, frayed homemade costumes. Dust particles glowing in the light. It should feel like raw, unedited footage from an indie Indian village film shoot.
```

### A10 — The Wedding DJ Floor

**Type:** Exact · as used · **Best for:** Comedy · music · **Length:** 10 s · **You need:** Your own sheets

```text
@loc_tentdj DJ and dance area, night, LED panel flashing, smoke-machine haze. Fast-cut montage, no dialogue. @char_hero always framed from the waist up, hidden behind speakers, dancers and the crowd.
0–2s: He peeks out from behind the tall speaker stack, half his face lit by the flashing LED panel, eyes scanning the dancers.
2–4s: In the middle of the dance floor he stares at a dancing uncle's feet. The uncle grabs him and spins him round. The Superhero stays stiff and serious.
4–6s: Aunties pull him into a group dance. Someone hands him a handkerchief, and he reluctantly holds it up like a snake-charmer's flute while an uncle does a snake dance on the floor in front of him. His eyes still scan the crowd.
6–8s: He slips out and peeks from behind the decorated wedding horse, which turns its head and sniffs his cape.
8–10s: He crouches behind plastic chairs and silently interrogates a small boy holding a balloon with hand gestures. The boy shrugs and walks off.
CAMERA & LOOK: Sony FX30, Super 35 sensor, 4K 24fps, shutter 1/50, heavy motion blur on the dancers. ISO 6400, visible grainy noise in the dark corners. White balance 3200K, with coloured LED panel light (magenta, blue, green) flickering across faces and the smoke. Standard Rec.709 profile, ungraded, crushed blacks, clipped highlights on the LED panel, mild compression softness and slight banding in the smoke, no cinematic grade. 40mm prime at f/2.5 for the dance floor and the horse; 60mm prime at f/2.8 for close-ups of the Superhero's scanning eyes and the boy's shrug. Large coloured bokeh from the LED panel and fairy lights, flare streaks through the haze. Handheld with no gimbal, extra shaky in the dance crowd: strong jitter, bumps, sway, rolling-shutter wobble on fast whip-pans. Autofocus visibly hunting in the smoke and the flashing light. Exposure flickering with the LED panel. Sudden digital punch-in zooms of 1.5x–2x on the Superhero's deadpan face while dancing. Angles: from behind the speaker stack, in the middle of the dancers, low angle under the horse's head, eye-level with the boy behind the chairs.
STYLE: Real village wedding DJ lighting, flashing LED panel, smoke haze, natural colors, real textures, no glossy CGI look.
```

---

## Collection B — Desi Superhero · Templates

Village comedy, hero moments and everyday life — with yellow blanks where the author's tags were.

### B01 — The Radio Uncle · reaction beat

**Type:** Template · **Best for:** Comedy · reaction · **Length:** 6 s · **You need:** 2 characters · 1 location

```text
TAGS: @CHARACTER_1, @CHARACTER_2, @LOCATION_1
DURATION: 6 seconds. Two shots, clean cut. Silent film: no dialogue, everything told through expression.
IN FRAME: Shot 1 only the old man. Shot 2 only @CHARACTER_1 and @CHARACTER_2.
SETTING: The edge of @LOCATION_1 at night. A thin old village man in a faded cotton vest sits on the low mud wall on the right side of the ground, with an old battered transistor radio beside him on the wall. Faint tube light spill reaches him, the mela and giant wheel glowing behind. Light wind.
SHOT 1 (about 3s): Close-up: the old man's wrinkled fingers slowly turn the radio's volume knob all the way up. The camera tilts up to his face. He starts bobbing his head gently to the beat, looks toward the fight about to begin, breaks into a slow, knowing smile and gives one deliberate nod, as if to say "this is going to be good". Camera: 60mm, handheld, slow tilt up from the knob to his face, shallow focus. Real speed.
SHOT 2 (about 3s): His point of view: @CHARACTER_1 and @CHARACTER_2, walking side by side toward the fight, glance sideways at him and give one small nod back together, then turn their eyes forward again without breaking stride. Camera: 60mm, handheld from his seated height, slight long-lens compression, slow pan following them. Slow motion, 60fps played at 24fps.
CAMERA: Shot on a Sony FX30 (Super 35), 60mm prime. Gentle handheld with natural breathing sway, no gimbal. One close-up and one point-of-view shot, unhurried.
LOOK: S-Cinetone color profile: natural skin tones, warm mid-tones, muted greens, lifted blacks, no stylized grade. ISO 3200 fine organic grain. 180- degree shutter. Wide open at f/1.8 for shallow depth of field, the melae lights blurred into soft round bokeh. Practical light only: a faint cool-white tube light spill and the colored glow of the giant wheel on the old man's face. Real wrinkles, weathered skin, grey stubble, and the worn plastic and chrome of an old transistor radio. A small, warm moment that looks like raw, unedited footage from an Indian village film shoot.
```

### B02 — The Friend Arrives · 5-shot silent comedy

**Type:** Template · **Best for:** Comedy · silent · **Length:** 15 s · **You need:** 3 characters · 1 location

```text
TAGS: @CHARACTER_1, @CHARACTER_2, @CHARACTER_3, @LOCATION_1
DURATION: 15 seconds. Silent film: no dialogue, no talking mouths. Everything is told through gestures and expressions. PACING: Five shots. Natural, unhurried rhythm. Let each gesture land before cutting.
SETTING & CONTINUITY: @LOCATION_1 at night, continuing directly. @CHARACTER_2 is crouched with his foot on the head of @CHARACTER_3, who lies face-down in the dust. A bamboo pole with a bare tube light in the centre, a banyan tree on the left in shadow, the mela and giant wheel glowing behind under storm clouds. Strong wind, dry packed earth. No superpowers. @CHARACTER_1 and @CHARACTER_3 are old friends.
SHOT 1 (about 2.5s): Wide at ground level. @CHARACTER_1 sprints in from the darkness, looking back over his shoulder, trips over the legs of @CHARACTER_3 and slams into the crouching @CHARACTER_2. Both tumble sideways into the dust and a big dust cloud billows up into the tube light. Camera: 24mm, low side angle, handheld. Slow motion, 60fps played at 24fps, on the collision.
SHOT 2 (about 3s): Medium two-shot. @CHARACTER_2 struggles to get up, dazed, swaying on one knee. @CHARACTER_1 scrambles over with his palms pressed together, bowing again and again in a silent "sorry, sorry". He helps @CHARACTER_2 up and frantically pats the dust off him. @CHARACTER_2 stands confused, blinking. Camera: 30mm, handheld at waist height, slow sideways drift. Real speed.
SHOT 3 (about 3s): @CHARACTER_1 turns and sees @CHARACTER_3 lying in the dust. He freezes, then his eyes light up with recognition: he knows him. He rushes over, holds out his hand, and @CHARACTER_3 grabs it. The two hands lock and @CHARACTER_1 pulls him to his feet, dust falling off him. Camera: 60mm, starting close on the face of @CHARACTER_1 as recognition hits, then a slow handheld follow. Slow motion, 60fps, on the hands locking.
SHOT 4 (about 3.5s): @CHARACTER_1 fusses over @CHARACTER_3 like a brother: brushes the dust off his shoulders and back, wipes a smear of dirt off his face with his thumb, then pulls him into a tight hug with two hard slaps on the back. @CHARACTER_3, tired, sinks into the hug for a moment. Camera: 30mm, handheld medium two-shot, slow push-in. Real speed.
SHOT 5 (about 3s): They pull apart and, without thinking, do their old clumsy secret handshake: a fist bump, a finger snap, and a chest tap, slightly out of sync. Then @CHARACTER_1 spreads both palms upward and tilts his head, pointing at the ground and then at @CHARACTER_3, the gesture for "what are you doing here?". @CHARACTER_3 gives a weary shrug and nods toward @CHARACTER_2. In the background, @CHARACTER_2 is still brushing himself off, staring at their handshake with his head tilted in confusion. Camera: 60mm, handheld two-shot, then a rack focus to @CHARACTER_2 in the background. Real speed.
CAMERA & LOOK: Shot on a Sony FX30 (Super 35) with 24mm, 30mm and 60mm primes, wide open at f/1.8–f/2.8 for shallow depth of field. Background lights blur into soft round bokeh. S-Cinetone colour profile: natural skin tones, slightly warm mid-tones, muted greens, gentle contrast, lifted blacks, no stylised grade. ISO 3200 with fine organic grain in the shadows. 180-degree shutter, so there is natural motion blur at real speed and crisp frames in slow motion. Handheld operator on foot with no gimbal: breathing sway, micro-shake, small reframing corrections, occasional focus breathing. Practical light only: a bare cool-white tube light falling off fast into darkness, coloured spill from the giant wheel as a rim light, distant lightning. Soft highlight roll-off, slight halation and lens flare toward the tube light. Real skin texture, sweat, dust glowing in the light. Raw, unedited footage from an indie Indian village film shoot.
```

### B03 — The Hero Introduction · slow-motion close-ups

**Type:** Template · **Best for:** Hero entrance · **Length:** 6 s · **You need:** 2 characters · 1 location · 1 prop

```text
TAGS: @CHARACTER_1, @PROP_1, @CHARACTER_2, @LOCATION_1
DURATION: 6 seconds. Four close-up shots of about 1.5 seconds each, clean cuts. All very slow motion. Silent film: no dialogue.
IN FRAME: only @CHARACTER_1 driving @PROP_1, with @CHARACTER_2 sitting behind him as the pillion passenger. No one else.
SETTING: @LOCATION_1 at night, a dusty village road still far from the mela. Stalls and string lights pass by on the sides, and the giant wheel glows small in the far distance ahead of them. Dust and a light wind in the air. The bike moves at a steady, normal village pace, not racing.
SHOT 1 (about 1.5s): Ground-level close-up: the front wheel of @PROP_1 rolling toward the lens through the dusty road, dust and small pebbles kicking up and floating in the headlight beam. Camera: 30mm, lens just above the ground, the wheel passing close. 240fps played at 24fps.
SHOT 2 (about 1.5s): Close-up of the face of @CHARACTER_1 as he rides, eyes narrowed against the wind, completely calm and focused on the road. Coloured stall lights slide across his face as they pass. Camera: 60mm, filmed from a second bike riding alongside, handheld, shallow focus. 120fps played at 24fps.
SHOT 3 (about 1.5s): Close-up of @CHARACTER_2 sitting behind @CHARACTER_1. He slowly turns his head to look forward toward the distant glow of the mela, wind and dust drifting past him. The shoulder of @CHARACTER_1 is soft in the foreground. Camera: 60mm, from the side, riding alongside, slow push-in, very shallow focus. 240fps played at 24fps.
SHOT 4 (about 1.5s): Low close-up from behind: the back wheel of @PROP_1 and the exhaust, with @CHARACTER_1 and @CHARACTER_2 riding away down the road toward the far-off glowing giant wheel, dust rising behind them, the red tail light glowing. Camera: 30mm, low behind the bike, handheld. 120fps played at 24fps.
CAMERA: Shot on a Sony FX30 (Super 35) with 30mm and 60mm primes. Filmed by an operator riding alongside on another motorcycle, handheld with natural road vibration and gentle sway, no gimbal float. Every shot is a close or tight frame: wheel, face, passenger, rear. Very slow motion at 120–240fps played at 24fps, so dust, hair and fabric drift dreamily.
LOOK: S-Cinetone colour profile: natural skin tones, slightly warm mid-tones, muted greens, lifted blacks, no stylised grade. ISO 3200 fine organic grain. Wide open at f/1.8 for very shallow depth of field, with the mela string lights and stall bulbs blurring into big, soft, round bokeh. Practical light only: the bike's own warm headlight, coloured stall lights and string lights sweeping across faces as they pass, the distant giant wheel glow. Soft highlight roll-off, slight halation around lights, dust glowing in the headlight beam. Real skin texture and sweat, real dust on the bike's metal. A dramatic, cinematic hero introduction that still looks like raw, unedited footage from an Indian village film shoot.
```

### B04 — The Wedding Photobomb

**Type:** Template · **Best for:** Comedy · wedding · **Length:** 7 s · **You need:** 3 characters · 1 location

```text
@LOCATION_1, night. @CHARACTER_1 and @CHARACTER_2 seated on the red throne chairs. No dialogue.
0–2s: A family of four relatives climbs onto the stage, stands behind the couple, places their hands on the couple's heads in blessing and smiles. A photographer's flash pops. They move off, and a family of three climbs on.
2–4s: Just as the flash pops for the second family, @CHARACTER_3 leans into the photo from the side, waist up, squinting suspiciously at an uncle's face, then peering down past the edge of the stage at the relatives' sandals.
4–5s: A family of two steps up. @CHARACTER_3 is now standing right behind the couple, peering closely at a mama's face with his hand on his chin. The flash pops: the Superhero is in the middle of the photo.
5–7s: An aunty shoos him away with both hands, and the photographer waves his arm angrily. @CHARACTER_3 ducks and scurries off the stage behind the throne chairs, cape flapping. @CHARACTER_3's lower body is always hidden behind the throne chairs, the relatives and the stage edge.
CAMERA & LOOK: Sony FX30, Super 35 sensor, 4K 24fps, shutter 1/50. ISO 6400, fine digital noise in the shadows of the stage backdrop. White balance 3200K, warm stage lights. Standard Rec.709 profile, ungraded, slightly crushed blacks, mild compression softness, no cinematic grade. Real photo-flash pops burst-light the stage for a single frame, briefly blowing out faces and the throne chairs, then the exposure recovers. 40mm prime at f/2.5 for the stage medium wide; 60mm prime at f/2.8 for close-ups of the Superhero squinting, the uncle and the aunty shooing him. Bulb bokeh behind the backdrop, slight flare from the flash. Handheld with no gimbal: constant micro-jitter, small sway, slightly late reframing, rolling-shutter wobble on fast pans. Autofocus pulsing after each flash pop. Sudden digital punch-in zoom of 1.5x–2x on the Superhero squinting at the mama, quick punch-in on the bride trying not to laugh. Angles: straight-on front-of-stage like the official wedding photo, side angle from the stage stairs, close-up from behind the throne chairs. The Superhero always framed from the waist up.
STYLE: Real village wedding stage lighting, harsh flash, fairy lights, natural colors, real textures, no glossy CGI look.
```

### B05 — The Stolen Mojaris

**Type:** Template · **Best for:** Comedy · wedding · **Length:** 10 s · **You need:** 3 characters · 2 locations · 1 prop

```text
@LOCATION_1, edge of the tent, late night, the crowd thinning. No dialogue.
0–2s: @CHARACTER_1, framed from the chest up, slumps onto a plastic chair, exhausted, wiping sweat from under his mask. Behind him @CHARACTER_2, still barefoot, trudges past with @CHARACTER_3.
2–3s: @CHARACTER_2 glances down, stops dead and stares. Close-up of his face, eyes widening.
3–5s: Slow tilt down from @CHARACTER_1's tired face, past his gamchha belt, down to his feet. He is wearing @PROP_1, gold embroidery glinting, red pom-poms bright under the fairy lights.
5–7s: Quick flashback: hours earlier at the @LOCATION_2 shoe pile, @CHARACTER_1's rubber chappal strap snaps. Without looking, he steps into the shiny mojaris and walks off.
7–8s: Back to now. @CHARACTER_1 follows the groom's stare down to his own feet. Extreme close-up of his eyes behind the mask, a slow, guilty blink.
8–10s: He looks up at @CHARACTER_2, slowly stands, takes two steps back, then turns and runs out of the tent into the dark village lane, mojaris flapping, cape flying. @CHARACTER_2 and the bride's sisters chase after him.
CAMERA & LOOK: Sony FX30, Super 35 sensor, 4K 24fps, shutter 1/50. The tilt-down is shot at 120fps, slightly softer and noisier than the rest. ISO 6400, grainy noise in the dark lane at the end. White balance 3200K, warm fairy lights fading to near-darkness outside the tent. Standard Rec.709 profile, ungraded, crushed blacks, clipped highlights on bulbs, mild compression softness, no cinematic grade. Flashback: same camera, slightly desaturated and a little overexposed so it reads as a memory. 40mm prime at f/2.5 for the medium shot and the run; 60mm prime at f/2.8 for the groom's close-up, the tilt-down, the mojari close-up and the eye close-up. Fairy-light bokeh behind the Superhero, glints off the gold embroidery. Handheld with no gimbal: micro-jitter and sway, steadier and slower during the tilt-down, then violent shake and footstep bounce running behind the chase. Autofocus snapping onto the mojaris at the end of the tilt. Sudden digital punch-in crash zoom of 2x on the mojaris, punch-in on the groom's face. Angles: over the groom's shoulder onto the Superhero, ground-level low angle on the shoes, extreme close-up of the Superhero's eyes (natural, about one second), low angle on the shoe pile in the flashback, behind-the-runners angle for the chase.
STYLE: Real village wedding light sources only, fairy lights, late-night haze, natural colors, real textures, no glossy CGI look.
```

### B06 — The Lollipop Kidnap

**Type:** Template · **Best for:** Comedy · kids · **Length:** 12 s · **You need:** 3 characters · 2 locations · 3 props

```text
@LOCATION_1 outside @LOCATION_2, early sunrise. No dialogue. @CHARACTER_1 walks the last stretch home with @PROP_1 and @PROP_2 in his mouth. @CHARACTER_2 stands barefoot at the roadside near the house.
0–2s: Medium wide, 30mm, eye level, handheld from behind his shoulder. His mud-walled home is 30 metres ahead and the kid is playing with a stick by the gate.
2–4s: @CHARACTER_3 comes pedaling @PROP_3 in hard from the opposite direction, brakes screeching, and skids sideways in a cloud of dust. Wide shot, 16mm, low at road level, dust rolling toward the lens.
4–6s: Medium handheld, 35mm, chaotic: the clown jumps off, grabs the kid under the arms and plonks him on the back seat. The kid kicks and wriggles, mouth open to cry.
6–8s: Tight close-up, 60mm: the clown pulls a giant rainbow swirl lollipop from his chest pocket and shoves it in the kid's mouth. The kid freezes, then sucks it calmly, completely unbothered, and leans back like a passenger.
8–10s: Sudden 2x digital punch-in on @CHARACTER_1's face: his eyes widen, he stops chewing and the daatun hangs from his lips.
10–12s: POV over his shoulder, 100mm telephoto compressing the road: the rickshaw pedals away, the kid sitting relaxed on the back licking the lollipop. A stray dog barks after it.
CAMERA & LOOK: Shot on Sony FX30, Super 35 sensor, 4K 24fps, shutter 1/50. Lenses: 16mm wide for the skid, 30mm and 35mm for medium action, 60mm prime at f/2.8 for the lollipop close-up and reaction, 100mm telephoto for the POV. Fully handheld, no gimbal: shaky operator energy, micro-jitter, footstep bounce, rolling-shutter wobble on whip-pans between the hero and the rickshaw, autofocus hunting through the dust. Sudden 1.5x–2x digital punch-in zooms on reactions. Multiple camera angles, fast cuts. Natural early-morning sunlight, low golden sun, long shadows, dust glowing in the backlight. White balance 5200K, Rec.709 ungraded, slightly crushed blacks, clipped highlights, light grain. Real North Indian village textures, natural colours, documentary handheld feel, no CGI gloss.
```

### B07 — Childhood at the Hand Pump

**Type:** Template · **Best for:** Nostalgia · kids · **Length:** — · **You need:** 5 characters · 2 locations

```text
Raw handheld village footage, a warm childhood memory. Sony FX30. Playful, then a quiet standoff.
LOCATION: First @LOCATION_1 beside green fields under a soft cloudy sky. Then the narrow mud path of @LOCATION_2, soft blurred background.
CHARACTERS: @CHARACTER_1, @CHARACTER_2, @CHARACTER_3, @CHARACTER_4, @CHARACTER_5.
PROPS: The mask kid's gulel: a small Y-shaped wooden slingshot with a red rubber band and a small leather pouch. His ammo is a tiny dried mud pellet that turns into a harmless puff of dust. Nothing else.
FRAMING: Close-ups, one child per shot. The camera stays at the children's eye level. SHOT 1: Handheld wide on 24mm, low on the ground: the hand pump at the edge of the green field. SHOT 2: Handheld close-up on 60mm on @CHARACTER_1's hands gripping the iron handle and pushing it down. SHOT 3: Handheld close-up on 60mm on @CHARACTER_1's face, cheeks puffed with effort, rising and dipping with each push. SHOT 4: SLOW MOTION (real 120fps), handheld macro on 100mm: water gushes from the spout into two small cupped hands. SHOT 5: SLOW MOTION (real 120fps), handheld close-up on 60mm on @CHARACTER_2 drinking from her cupped hands, drops running down her chin. SHOT 6: Handheld close-up on 60mm on @CHARACTER_2 filling her hands again and glancing at him with a mischievous look. SHOT 7: SLOW MOTION (real 120fps), handheld close-up on 60mm on @CHARACTER_1: water splashes across his face; he freezes, dripping, and blinks slowly. SHOT 8: Handheld close-up on 60mm on @CHARACTER_2 laughing and turning to run. SHOT 9: Handheld on 24mm running behind them along the mud path between the fields, with real footstep bounce. SHOT 10: Handheld close-up on 60mm on @CHARACTER_2 looking back over her shoulder, laughing, as she runs. SHOT 11: Handheld close-up on 60mm on @CHARACTER_3 popping up from the crops and running to join. SHOT 12: Handheld close-up on 60mm on @CHARACTER_4 running behind him, pigtails bouncing. SHOT 13: Handheld on 100mm from a low angle: @CHARACTER_5 slowly rises from behind a haystack at the field edge, slingshot in hand. SHOT 14: Handheld macro on 100mm: his fingers draw the red rubber back. SHOT 15: SLOW MOTION (real 120fps), handheld close-up on 60mm at ground level: the pellet lands on the path ahead of the running feet and lifts a soft puff of dust; the feet slow down and stop. SHOT 16: Handheld close-up on 60mm on @CHARACTER_1 slowly turning his head, his face flat and stern. SHOT 17: Handheld close-up on 60mm on @CHARACTER_2, the same flat, stern stare. SHOT 18: Handheld close-up on 100mm on @CHARACTER_5 tilting his head, unbothered.
SOUND: None. Completely silent.
LOOK: Sony FX30, 4K 24fps, 1/50 shutter; the slow-motion shots are real 120fps conformed to 24fps. Lenses: 24mm, 60mm f/2 and 100mm, shallow depth of field. Real handheld: clearly visible shake, running bounce, breathing sway. Natural pace with weight and momentum; water behaves like real water; no sudden movements, no morphing. Memory grade applied lightly: warm, slightly yellow cast, soft glow around bright highlights, gently lifted blacks, a little extra grain, faint softness at the frame edges. Still realistic. Real skin, mud, wet fabric. Raw real footage.
```

### B08 — The Daatun Walk · everyday moment

**Type:** Template · **Best for:** Slice of life · **Length:** 10 s · **You need:** 1 character · 1 location · 2 props

```text
Raw, real handheld footage shot on a Sony FX30 with a 60mm lens by a camera operator walking on foot. Natural and realistic, not cinematic, not CGI. Strong visible camera shake throughout. Multiple camera angles cut together like a real edited shoot.
LOCATION: @LOCATION_1, a single railway track through open fields outside a remote North Indian village, just before sunrise. Light mist over the fields, pale hazy sky.
CHARACTER: @CHARACTER_1, white vest, blue checked lungi/dhoti, rubber chappals. @PROP_1 in his left hand, @PROP_2 in his right hand.
STORY: He walks slowly and sleepily along the railway track, brushing his teeth with the daatun the traditional village way, spits to the side, and keeps walking toward home.
SHOT 1 (0–3s): Extreme wide on a 100mm lens, camera held low near the gravel between the rails: he is small in the distance, walking toward camera on the sleepers. Handheld shake, horizon slightly tilted.
SHOT 2 (3–5s): Side-angle medium shot on the 60mm lens, the operator walking alongside him on the gravel at shoulder height, the frame bouncing with each step: he scrubs his teeth sideways with the frayed white end of the daatun, eyes half closed, breath misting in the cold.
SHOT 3 (5–7s): Extreme close-up on the 60mm lens of his mouth in profile: the frayed white bristle end of the daatun rubbing across his teeth and gums, a little white froth at the lip corner. Autofocus hunts, then catches.
SHOT 4 (7–8.5s): Low angle on a 24mm lens from rail level: he leans his head to the side and spits once onto the gravel. A small, natural spit.
SHOT 5 (8.5–10s): Wide from behind on a 16mm lens, the operator following with heavy step bounce: he wipes his mouth with the back of his hand, puts the daatun back in his mouth and keeps walking down the track.
CAMERA & LOOK: Shot on Sony FX30, Super 35 sensor, 4K 24fps, shutter 1/50. Main lens 60mm prime at f/2.8 for close-ups and medium shots, plus 100mm, 24mm and 16mm for wides. Fully handheld, no gimbal, no stabilizer, no tripod, no drone: strong visible camera shake, the operator's footsteps jolting the frame, breathing sway, horizon tilted and drifting, subject slipping off-centre, quick reframes, autofocus hunting and briefly missing, rolling-shutter wobble on fast pans, sudden 1.5x–2x digital punch-ins. Soft natural early-morning daylight only, slightly hazy. White balance 5200K, Standard Rec.709 ungraded, natural muted colours, slightly crushed blacks, visible sensor grain, mild compression softness. Matte, natural surfaces: no extra shine on skin, metal or rails, no bloom, no glow. Real skin with pores, real gravel, rust, dust, fabric wrinkles. Looks like real footage from an Indian village shoot.
AVOID: CGI look, video-game look, plastic or airbrushed skin, shiny or oily skin, glow, bloom, lens flare, light rays, sparkles, glossy reflections, HDR look, oversaturated or graded colours, smooth gimbal or dolly movement, drone shots, extra random objects, morphing faces, extra limbs, wrong end of the stick in the mouth.
```

### B09 — The Old Saloon · close-up montage

**Type:** Template · **Best for:** Montage · close-ups · **Length:** 7 s · **You need:** 1 location · 3 props

```text
Inside the old saloon, exactly as @LOCATION_1: worn teal walls, a single bare tungsten bulb, slow ceiling fan, the framed goddess picture with a small oil lamp, the round wall clock on the back wall, glass jars and tins on shelves, old mirrors. No people visible. A rapid montage of seven extreme close-ups, about 0.7 seconds each, snappy hard cuts, each with a small natural handheld movement. 0.0–0.7s | 60mm extreme close-up, exclusive shot of the round wall clock, exactly as in the reference: aged face behind dusty glass, the second hand ticking one step forward. 0.7–1.4s | 60mm macro. The small oil lamp flame flickering beside the gold edge of the framed goddess picture. 1.4–2.1s | 60mm close-up. A row of old glass jars and dented tins on the wall shelf, dust on the lids, warm highlights. 2.1–2.8s | 60mm macro, top-down. @PROP_1 and @PROP_2 lying side by side on a folded white towel on the counter. 2.8–3.5s | 60mm macro. A finger-worn round knob and the small lit display of @PROP_3 — compact retro radio, champagne-gold grille, dark wood casing. 3.5–4.2s | 60mm close-up. A shaving brush standing in a chipped steel mug, foam dried on its bristles. 4.2–5.0s | 50mm, low angle. One blade of the old ceiling fan sweeping past the glowing bare bulb. Sound: a clock tick on each cut, under the radio song.
LOOK: Real footage, shot on a Sony FX30 Super 35 cinema camera, 50mm and 60mm lenses, handheld by a real camera operator — small natural micro-movements in every shot, never gimbal-smooth. No drone, no crane, no impossible camera moves. Documentary realism: warm light from the single bare tungsten bulb and oil lamp only; real textures — peeling paint, scratched metal, dust, fingerprints on glass, worn wood; lived-in and slightly worn. Very shallow depth of field, f/1.8–2.0. Subtle natural film grain, restrained contrast, natural colours. No neon glow, no holograms, no modern objects, no CGI look. Seven shots, fast hard cuts. 24fps, 180° shutter, natural motion blur. No dialogue, no subtitles, no on-screen text except the radio's small display.
```

---

## Collection C — Behind the Scenes

Candid on-set moments and natural product placements that feel filmed on a phone between takes.

### C01 — The Camera Puja

**Type:** Template · **Best for:** BTS · documentary · **Length:** 20 s · **You need:** 5 characters · 1 prop

```text
TAGS: @CHARACTER_1, @CHARACTER_2, @CHARACTER_3, @CHARACTER_4, @CHARACTER_5, @PROP_1
DURATION: 20 seconds. One continuous handheld shot, no cuts. Normal pace throughout — real time, no fast motion, no slow motion. Natural sound: a temple bell, agarbatti being waved, a coconut cracking, a conch, murmured prayer, pigeons. No clear dialogue.
WHAT THIS IS: Raw behind-the-scenes footage, early morning on the first day, in front of the little temple at the edge of the village. Before a frame is shot the camera gets its own puja: the tripod is garlanded, a coconut is broken, the slate is blessed. The whole unit and half the village stand around it. Faces are calm and serious — this part nobody laughs through. Everyone is already in costume.
PROPS: @PROP_1 with chalk marks on it. The main camera on sticks with a marigold garland round the head and a small red tilak on the matte box, a coconut, a steel thali with kumkum, rice, a diya and incense, a bunch of agarbatti, a bell, bananas and a few sweets on a leaf, a red cloth laid on the ground under the tripod.
0–4s: The camera switches on pointing at the ground: the red cloth spread on packed earth, the steel thali on it with the diya burning low, grains of rice scattered, and bare feet standing in a rough circle around it, chappals left behind them in a line. It lifts shakily and finds the main camera on its sticks, garlanded, with the pandit standing beside it.
4–9s: The pandit marks the camera body with kumkum, presses a few grains of rice onto it, and circles the burning diya in front of the lens while the bell rings. @CHARACTER_1 stands bare-headed with his hands folded, eyes down, absolutely still. Behind him the unit stands the same way — @CHARACTER_3 with his gamcha off his shoulder and folded over his arm, @CHARACTER_2 with his mask on and his hands joined in front of it, @CHARACTER_4 at the edge with her pallu over her head.
9–14s: The coconut is handed to @CHARACTER_1. He touches it to his forehead, kneels, and cracks it on the stone in front of the tripod; it splits clean and the water runs out across the stone. A small sound of approval goes round the circle. He touches the wet stone and then his own forehead. The camera pushes in on the broken coconut on the ground, hunts focus, snaps in, pulls back out.
14–20s: The thali goes round the circle, everyone taking a pinch of rice and a smear of kumkum; @CHARACTER_5 takes two sweets off the leaf instead and is quietly made to put one back by someone's hand coming in from off frame. A crew man brings @PROP_1 forward and holds it in front of the lens while the pandit marks that too. Then @CHARACTER_1 takes it, looks at it, and hands it to the slate man. The circle starts to break up, people picking up their chappals, and in the middle of it the camera department quietly pulls the garland up off the lens and starts working. The handheld camera tips down to the red cloth and the spilt rice, and the clip ends.
CAMERA & LOOK: Small handheld camera carried by a crew member standing in the circle, no gimbal: constant micro-jitter, people's shoulders and folded hands cutting into the frame, slow reframes, nothing fast. Hand zoom-ins and zoom-outs on the zoom button. Autofocus hunting between the thali in the foreground and the faces behind, snapping in. Exposure adjusting on its own between the shaded temple wall and the bright open ground. Light only from what is really there: low early sun coming in sideways, the diya flame, incense smoke drifting through the light. Auto white balance. Natural colours, true skin tones, no colour grade, real time throughout, mild compression softness.
STYLE: Real puja, real coconut water on stone, real marigold, real quiet. Nobody performs, nobody laughs. Raw, unedited behind-the-scenes footage of a small crew in an Indian village. No glossy CGI look.
```

### C02 — Costume Continuity on the Charpai

**Type:** Template · **Best for:** BTS · documentary · **Length:** 18 s · **You need:** 4 characters

```text
TAGS: @CHARACTER_1, @CHARACTER_2, @CHARACTER_3, @CHARACTER_4
DURATION: 18 seconds. One continuous handheld shot, no cuts. Normal pace throughout — real time, no fast motion, no slow motion. Natural sound: a hair dryer, a phone camera shutter, safety pins, cloth being shaken out, a crew man calling a name. No clear dialogue.
WHAT THIS IS: Raw behind-the-scenes footage, late morning, in the shade of a mud wall beside the set, where the costume and continuity work happens on a charpai with a cloth spread over it. A crew woman is matching everything to the photos on her phone from two days ago: the exact pleat of a dupatta, the exact mud on a kurta. The camera is a small handheld camera carried by a crew member passing through who stops to watch. Faces are working faces — concentrating, not performing.
PROPS: A phone with continuity photos, a tin of safety pins, a roll of double-sided tape, a hair dryer on an extension lead, a steel bowl of fine dry mud, a spray bottle of water, a clothes brush, a steam iron with no board, costumes folded on a charpai.
0–4s: The camera switches on pointing at the charpai's woven rope and the cloth spread over it — safety pins, a comb, a phone face-up showing a photo of a costume, a bowl of dry mud. It lifts and finds @CHARACTER_1 standing against the mud wall with her arms slightly out while the crew woman holds the phone up beside her, looking from screen to cloth and back.
4–9s: The crew woman kneels and redoes the pleats of the dupatta, measuring them against the photo, two pins held between her lips. She takes one pin, sets it, checks the phone again, moves the pin half an inch. @CHARACTER_1 stands patiently looking straight ahead, shifting her weight once. A crew man behind them shakes out a kurta and starts going over the shoulder seam with the hair dryer to lift the creases.
9–14s: @CHARACTER_2 is standing a few feet away getting dirty on purpose: a crew man takes a handful of fine mud from the steel bowl, spits once in his palm, and works it into the kurta at the knees, the hem and one elbow, then flicks a little dry dust across the chest and pats it in. He checks the phone for where yesterday's mud sat and adds a bit more to the left side. @CHARACTER_2 stands with his arms out looking at the sky.
14–18s: @CHARACTER_3 comes over holding his cape bunched in both hands with a long tear down one side and shows it to the crew woman without a word. She takes it, turns it inside out over her knee, and starts stitching it there on the charpai with a needle from the tin. @CHARACTER_4 walks past, stops, looks at @CHARACTER_2's mud for two seconds, says one short thing, and the crew man immediately adds more dust to the shoulder. The handheld camera follows @CHARACTER_4 out, gets blocked by a passing light stand, and drops to the charpai where the clip ends.
CAMERA & LOOK: Small handheld camera carried by a crew member standing close in, no gimbal: constant micro-jitter, small sway, leaning in over shoulders, late reframing. Hand zoom-ins and zoom-outs on the zoom button — one push-in on the phone screen with the old photo on it, which clips bright and shows a moiré flicker. Autofocus hunting between cloth texture in the foreground and faces behind, snapping in. Exposure adjusting on its own between the wall shade and the white ground beyond it. Light only from what is really there: open shade under the wall, hard sun a metre away, bounce off the dust. Auto white balance. Natural colours, true skin tones, no colour grade, real time throughout, mild compression softness.
STYLE: Real pins, real spit-and-mud, real stitching on a charpai. The invisible work, done close-up and unhurried. Raw, unedited behind-the-scenes footage. No glossy CGI look.
```

### C03 — Sunscreen Across the Courtyard · candid product

**Type:** Template · **Best for:** Product · candid · **Length:** 15 s · **You need:** 3 characters · 1 location · 1 prop

```text
TAGS: @LOCATION_1, @PROP_1, @CHARACTER_1, @CHARACTER_2, @CHARACTER_3
DURATION: 15 seconds. One continuous handheld shot, no cuts. CANDID — READ THIS FIRST: Nobody in this shot knows they are being filmed and nobody is doing anything for the camera. They are over on the other side of the courtyard, busy with their own thing, and the camera is a long way off — the operator notices them, yanks the zoom in and watches. NOBODY LOOKS AT THE LENS. Nobody holds the product up, nobody presents or displays anything, nobody turns towards the camera. The bottle is only ever seen because the camera zooms in on it from far away, never because it is shown. Bodies are turned at whatever angle they happen to be, partly facing away, partly blocked by each other and by the equipment in between. CAMERA IS ROUGH, PEOPLE ARE NORMAL: The shakiness, the bad aim and the yanked zooms belong to the CAMERA ONLY. THE PEOPLE MOVE COMPLETELY NORMALLY — ordinary, natural human speed and ordinary body language, exactly as in life. Not hurried, and not slow or heavy either: just normal. No sped-up movement, no slow motion, no stylised gestures. THE WHOLE SHOT IS THREE SIMPLE THINGS: (1) @CHARACTER_1 puts @PROP_1 on her face. (2) She squeezes a small amount into @CHARACTER_2's hands and he rubs it on. (3) She squeezes a small amount into @CHARACTER_3's hands and he rubs it on. Nothing else happens. She holds the bottle throughout and never gives it away. No throwing, no shaking the bottle, no passing it around, no talking to camera.
WHAT THIS IS: Raw behind-the-scenes footage, the middle of the day, in the open dirt courtyard outside @LOCATION_1 — mud-plastered walls, a charpai against one of them, a hand pump, the unit's boxes and a folded reflector stacked between the camera and them. Hard overhead sun. Nothing is being shot yet; the three of them are just standing around near the far wall waiting. The camera is a small handheld camera carried by a crew member standing right across the courtyard, filming from a distance at full zoom. Everyone is in costume. THE SUNSCREEN: A squeeze bottle with a screw cap, opened by ROTATING the cap — never a flip-top, never a click. The cream is thick and opaque WHITE. It comes out white and sits white on the skin while it is first rubbed — clearly visible white streaks — then evens out and goes completely clear and invisible. No white cast is left on anyone afterwards.
0–4s: The camera is already on, held wide and loose, pointing across the courtyard at nothing in particular — a mud wall, the stacked boxes, somebody's back passing close to the lens. It drifts right and, small in the far side of the frame, the three of them are standing near the hand pump. @CHARACTER_1 is turned half away, doing something with her hands. The operator holds there a moment, working out what she is doing. 4–7s (THE ZOOM IN): He yanks the zoom in by hand, fast and clumsily, all the way across the courtyard — the frame rushing in, overshooting past her, wobbling badly at full zoom, dragged back and settling. The long lens makes the image soft and slightly grainy with heat shimmer rolling through it. For a second and a half @PROP_1 fills the frame in her hands, label readable, as she rotates the cap off; the autofocus pumps once and snaps on.
7–10s: Still zoomed in, the frame wobbling with the operator's hands. She squeezes a small white line onto two fingers and puts it on her face at completely normal speed, half turned away from the camera — cheek, cheek, nose, forehead. The white shows on her skin for a few seconds, then evens out and disappears. She never once looks towards the camera.
10–13s: @CHARACTER_2, who has been standing beside her the whole time with his back three-quarters to the lens, holds out both hands towards her, palms up. She squeezes a small blob into them. He rubs his hands together and puts it on his face and neck normally. A crew man walks between the camera and them and blocks the shot completely for half a second; when he clears, they are both still at it.
13–15s: @CHARACTER_3 comes in from the side and holds up both hands the same way; she squeezes a small blob into them and he rubs it into his cheeks and nose, white patches evening out and vanishing. None of the three has registered the camera at any point. The operator zooms back out in two rough jerks, the three of them going small again across the courtyard, and the frame tips down to the dirt where the clip ends.
CAMERA & LOOK: HANDHELD, one-handed, from across the courtyard, reading as handheld in every frame — a small cheap camera in a crew man's hand, no tripod, no gimbal, no stabilisation. Nothing is composed: the horizon is never level and keeps wandering, the subjects sit off-centre and get cut by the frame edge, and there is always something in the way — stacked boxes, a stand, a passing body. The camera never walks and never follows: it stands in one spot and uses the zoom instead. Two hand zooms, both done manually on the zoom button: the hard yank in at 4s and the rough zoom back out at the end, each overshooting and being corrected, and at full zoom the shake is magnified so the frame visibly swims. Autofocus pumping on the zoom and snapping in late. Long-lens look while zoomed: soft, compressed, slightly grainy, heat shimmer between the camera and them. Exposure adjusting on its own and blowing out on the sky and the white mud wall. Light only from what is really there: hard overhead midday sun, black shadows under the nose and chin, hot bounce off the dirt. Auto white balance. Natural colours, true skin tones, no colour grade, real time throughout, visible grain, dust on the lens.
STYLE: Three people on the far side of a hot courtyard, behaving completely normally, watched from across the yard by somebody with a camera who they never notice. Real sun, real dust, real mud walls. Candid, accidental, footage nobody intended to use. No glossy CGI look.
```

### C04 — Face Wash in the Vanity Van · candid product

**Type:** Template · **Best for:** Product · candid · **Length:** 20 s · **You need:** 2 characters · 1 prop

```text
TAGS: @CHARACTER_1, @CHARACTER_2, @PROP_1
DURATION: 20 seconds. One continuous handheld shot, no cuts. SLOW AND UNHURRIED — only five things happen in the whole twenty seconds and each one is given its full time, at real human speed. No fast motion, no sped-up movement, no speed ramps, no slow motion. If it feels quick, it is wrong. Natural sound: a generator rattling outside, a crow, water running, muffled crew voices far off. No dialogue.
WHAT THIS IS: Raw behind-the-scenes footage, mid-morning. A small vanity van — an old Tempo Traveller with the seats pulled out — parked under a neem tree on a mud track at the edge of the village, door open, dust up its sides, chappals on the ground outside. Inside, a mirror with a strip of bulbs, a Ganesh sticker in one corner of the glass, a tube light, a small washbasin with a steel tap, costume on a wire hanger, a steel mug and a gamcha. @CHARACTER_1 is taking the clown paint off between setups with @PROP_1. The camera is a small handheld camera carried by a crew member who comes in, stands in the doorway, and then simply stays there and watches without moving around. He is tired and does this every day. His face stays calm the whole time — no laughing, no grinning, mouth closed.
PROPS AND TEXTURE — THE MOST IMPORTANT THING IN THIS SHOT: @PROP_1, the tube, standing on the counter beside the basin. What comes out of it is a CLEAR, TRANSPARENT GEL. It is see-through: you can see his skin and the light through it, it has a glassy wet shine, and it holds its shape in a thick coil on his fingers. IT IS NOT WHITE. It is not cream, not lotion, not milky, not pearly, not opaque, not foamy and not runny water when it leaves the tube — it is colourless transparent gel, like aloe gel or glycerine. The ONLY white in this shot appears later, after water and rubbing turn it to lather on his face; in the tube and on his fingers it must read as completely clear. Also on the counter: a steel tap over a small basin, a steel mug, a gamcha over the chair back, an open makeup box with tins of white and red paint and dirty sponges.
0–4s: The shot opens on the van's metal step, the mud below it and a pair of worn chappals, the handheld frame wobbling gently, the exposure settling. The camera lifts into the van in one unsteady movement — slow, but uneven, drifting slightly past where it means to stop and coming back: the bulb strip, the taped mirror, the costume on its hanger. @CHARACTER_1 is standing at the basin in full white face paint and clown costume, sleeves pushed up, not doing anything yet, just looking at his own face in the mirror. The camera settles on him — settles, but keeps jittering and breathing, never locking off. Nothing happens for a second or two.
4–9s: He picks @PROP_1 up off the counter, flips the cap open with his thumb, and squeezes it slowly onto two fingers of his other hand. A thick rope of CLEAR TRANSPARENT GEL comes out — colourless and see-through transparent, his fingertips visible straight through it — and coils over on itself and sits there, the bulb strip shining through the gel and glinting off its wet surface. No white, no cream, no foam at this stage. He stops with his hand still, looking at it for a moment. The camera pushes in slowly over about two seconds on the zoom button — one gentle move, not a snap — hunts once and settles on his hand: the clear gel on his fingers, the tube beside it. He sets the tube down without closing the cap.
9–14s: He turns the tap on, wets his other hand, and begins working the gel over his face — forehead first, then both cheeks, then round the mouth — in slow circles with both hands, taking his time, going over the same places twice. Only now, with water and rubbing, does the clear gel turn into thick white foam: it goes from transparent on his skin to lather as he works it, and the paint comes up into it — the white goes grey, the red mouth paint drags pink through the lather, grey runs down his wrists to his elbows. The camera stays roughly on him through all of this but never settles into stillness — it jitters, drifts a little off his face and is pulled back, dips when the operator shifts his weight, and rises and falls with his breathing.
14–17s: He bends low over the basin and rinses, slowly and thoroughly — four or five unhurried handfuls of water, pushing them up into his hairline, with a pause between them. Grey-white runs down the drain.
17–20s: He straightens up and it is @CHARACTER_2 — bare clean face, water running off his chin and jaw, hairline soaked. He wipes his eyes with his forearm and opens them. THEN HE TURNS HIS HEAD AND LOOKS STRAIGHT INTO THE CAMERA LENS, directly, not into the mirror — a calm, level look held for a full second, mouth closed, no smile. Then he dips his fingers into the water in the basin and flicks them at the camera: a spray of droplets comes straight at the lens and several land on the glass and stay there, smearing the picture. The operator pulls back half a step, the frame tips down to the wet counter and the open tube, and the clip ends.
CAMERA & LOOK: HANDHELD, and it must read as handheld in every single frame — a small camera held in a tired crew man's two hands, no tripod, no gimbal, no stabilisation of any kind. The frame is NEVER locked and never perfectly still: constant small micro-jitter from the hands, the horizon slightly off level and wandering, a visible rise and fall with his breathing, little drifts off the subject and late corrections back onto it, a small dip whenever he shifts his weight from one foot to the other, and one or two small bumps when he adjusts his grip or someone passes behind him outside the van. The shake is small, continuous and organic — it is never still and never smooth. What it is NOT is frantic: the movements themselves are slow and unhurried, so no whip pans, no violent jerks, no fast swings, no hunting around the room, no rapid in-and-out zooming. Exactly one zoom in the whole shot, the slow push-in on the gel over about two seconds, and even that wobbles slightly and is corrected. Autofocus hunts once or twice, slowly, between the mirror and the real face before settling. Exposure adjusts on its own as the frame moves from the bright doorway into the dim van, blowing the doorway out white for a moment and then recovering. Light only from what is really there: hard morning sun through the open door, one greenish tube light and a warm bulb strip over the mirror — the bulb strip is what reads through the clear gel. Auto white balance, so the tube light reads slightly green against the blue doorway. Natural colours, true skin tones, no colour grade, real time from first frame to last, mild compression softness, visible noise in the dim corners, water droplets on the lens at the very end.
STYLE: Real people, real water, real paint coming off in grey streaks. Slow, ordinary, end-of-a-setup routine filmed by someone standing quietly in a doorway — no performance, no laughing, nothing rushed. Raw, unedited behind-the-scenes footage of a small crew working in an Indian village. No glossy CGI look.
```

### C05 — The Forgotten Camera · static found footage

**Type:** Template · **Best for:** Found footage · **Length:** 20 s · **You need:** 4 characters · 1 location

```text
TAGS: @CHARACTER_1, @CHARACTER_2, @CHARACTER_3, @CHARACTER_4, @LOCATION_1
DURATION: 20 seconds. One locked-off static shot, no cuts, no camera movement at all until the very last second. Normal pace, real time. Natural sound: a generator, a chulha, people talking off frame, a steel plate dropped somewhere, the buffalo.
WHAT THIS IS: Raw behind-the-scenes footage, afternoon, in the courtyard of @LOCATION_1. Somebody has set the small camera down on a steel equipment trunk, leaned it against a water bottle to hold the angle, and walked away without stopping the recording. It sits there filming a slightly crooked, badly composed frame of the yard for twenty seconds while the unit works around it. Nobody knows it is running. The framing is accidental: a light stand cuts into the left third, the top of the frame is half sky, a sandbag fills the bottom corner.
PROPS: A steel trunk, a water bottle propping the camera, a light stand with a sandbag, a folded reflector against the wall, a chulha smoking, a charpai, tea glasses on a brick.
0–6s: Nothing happens for a moment. Smoke drifts across from the chulha. Then two crew men cross the frame carrying a light stand between them, one of them talking over his shoulder; a third walks through the other way with a coil of cable over his elbow and never looks at the lens. Somebody's hand comes in from off frame, picks a tea glass off the brick, and leaves.
6–12s: @CHARACTER_1 walks in from the left and stops right in the middle of the accidental frame with his back to the camera, working something out with his hands, drawing a move in the air twice for a crew man who stays off frame. He crouches, scratches a line in the dust with a stick, stands, and walks out. @CHARACTER_2 drifts through the background in full paint, holding his elbows, not doing anything, and sits down on the charpai at the edge of the frame.
12–17s: @CHARACTER_4's tail and flank move slowly across the far right of the frame, led by a rope held by someone we never see. Then @CHARACTER_3 wanders in, notices the camera sitting on the trunk, and comes straight up to it — a huge face filling the whole frame, one eye close to the lens, breathing on the glass, poking the side of the body with one finger. He mouths something at it. A hand arrives from off frame, takes him by the shoulder and removes him; he goes without protest, looking back at it.
17–20s: The yard goes quiet; somebody calls for silence off frame. Then a crew man walks up, says something, picks the camera up off the trunk — the whole frame swings violently through sky, wall, ground — and the clip ends mid-swing.
CAMERA & LOOK: A small camera standing on a steel trunk, propped at a crooked angle, completely static — no handheld movement, no pans, no zooms, nothing. Composition is accidental and badly balanced, with a stand cutting the frame and the horizon tilted. Autofocus sitting on the wrong depth for most of the shot and occasionally re-hunting on its own as someone crosses. Exposure adjusting by itself as the sun goes in and out and bodies pass close to the lens, visibly breathing brighter and darker. Light only from what is really there: hard afternoon sun, chulha smoke, shade from the wall. Auto white balance. Natural colours, true skin tones, no colour grade, real time throughout, mild compression softness, dust on the lens.
STYLE: Found footage. The camera is furniture. Nobody performs, nobody looks except the child. Raw, unedited, accidental behind-the-scenes footage from an Indian village shoot. No glossy CGI look.
```

---

## Collection D — Korean Drama

Trailers, romance, comedy-drama and grief — soft film looks and slow emotion.

### D01 — Golden Hills · K-drama trailer

**Type:** Template · **Best for:** Trailer · romance · **Length:** 10 s · **You need:** 6 characters

```text
Korean film trailer scene, dreamy and joyful. Golden hour on the rolling green hills of Daegwallyeong, Gangwon-do, South Korea: soft grass meadows stretching to misty blue mountain ridges, wildflowers, a single lone tree standing on top of the hill, sun low and glowing behind it, dandelion seeds and pollen floating in the air. @CHARACTER_1, @CHARACTER_2, @CHARACTER_3, @CHARACTER_4, @CHARACTER_5 and @CHARACTER_6 appear exactly as in their character sheets.
0–2s: Extreme wide shot: the lone tree on the hilltop, sun flaring behind it. @CHARACTER_1, @CHARACTER_2, @CHARACTER_3, @CHARACTER_4, @CHARACTER_5 and @CHARACTER_6 run up the grassy slope toward the tree, laughing, small figures against the glowing sky.
2–4s: Handheld camera chasing from behind and beside them, low through the grass. 75mm close-up in 60fps slow motion: @CHARACTER_2 and @CHARACTER_3 racing shoulder to shoulder, grinning, grass flying.
4–5s: 75mm close-up: @CHARACTER_6 laughing as she runs, curls bouncing, golden backlight glowing through her hair.
5–6s: 75mm close-up: @CHARACTER_5 glancing back over his shoulder, wide smile, sun flare behind him.
6–7s: 75mm close-up: @CHARACTER_1 and @CHARACTER_4 jogging together, out of breath, laughing at each other.
7–10s: Overhead top-down shot, slowly descending: @CHARACTER_1, @CHARACTER_2, @CHARACTER_3, @CHARACTER_4, @CHARACTER_5 and @CHARACTER_6 flop onto the grass under the tree in a loose circle, lying on their backs, chests rising, laughing, dandelion seeds floating above them in slow motion. Final 65mm close on @CHARACTER_1's face, eyes closed, peaceful smile, golden light on his skin.
Korean visual anchors: Daegwallyeong green hills, Gangwon-do mountain ridges, lone tree. Distinctly South Korean — not Japanese, not Chinese, not generic Asian.
Lens & motion: extreme wide, 75mm handheld chase close-ups, 65mm final close-up, overhead descending top-down shot. Running, hair and dandelion seeds in 60fps slow motion. Floating handheld chasing camera with soft natural shake, running with the characters.
CAMERA & LOOK: Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses, slow motion at 48–60fps playback feel. Gentle, floating handheld camera movement with soft natural shake, no stabilisation. T1.8–T2, very shallow depth of field, dreamy creamy bokeh, soft foreground blur. Colour grade: warm, nostalgic early-1990s film memory — soft golden highlights with gentle bloom and halation glow, lifted milky shadows, slightly faded warm colours, soft diffusion, subtle light leaks at the frame edges, gentle film grain, slight edge vignetting and edge blur. Strong glowing backlight and sun flare, dreamy haze. Faces sharp, clear and recognisable in every close-up. Korean film / K-drama trailer aesthetic. 16:9. No on-screen text.
```

### D02 — The Collision in the Hanok Alley · romance

**Type:** Template · **Best for:** Romance · **Length:** 10 s · **You need:** 2 characters

```text
Korean romance film trailer scene. Spring in a quiet Seoul hanok alley (Bukchon), cherry blossom petals drifting in warm late-afternoon light. @CHARACTER_1 and @CHARACTER_2 appear exactly as in their character sheets. @CHARACTER_1 is holding books and loose papers.
0–2s: Wide low angle. @CHARACTER_1 walks down the alley reading a page. @CHARACTER_2 turns the corner and they collide. Books and papers burst into the air in slow motion against the golden sun.
2–4s: @CHARACTER_2 kneels on one knee and gathers the papers, stacking them neatly. @CHARACTER_1 kneels beside him.
4–7s: Slow-motion extreme close-ups: @CHARACTER_2's and @CHARACTER_1's fingers touch on the same book. Cut to @CHARACTER_1's eyes lifting to him, her hair floating in the breeze. Cut to @CHARACTER_2's eyes meeting hers. Close-up on @CHARACTER_1's lips parting slightly, petals drifting through foreground bokeh.
7–9s: @CHARACTER_1 composes herself, stands, bows slightly and says softly in Korean: "감사합니다…" (Gamsahamnida). She walks away.
9–10s: Over-the-shoulder from behind @CHARACTER_2, still kneeling, watching @CHARACTER_1 disappear into the petals.
Lens & motion: 35mm wide for collision, 100mm macro-feel close-ups on hands, eyes and lips, 75mm over-the-shoulder. Collision and hand-touch in 60fps slow motion. Floating handheld drift.
CAMERA & LOOK: Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses, slow motion at 48–60fps playback feel. Gentle, floating handheld camera movement with soft natural shake, no stabilisation. T1.8–T2, very shallow depth of field, dreamy creamy bokeh, soft foreground blur. Colour grade: warm, nostalgic early-1990s film memory — soft golden highlights with gentle bloom and halation glow, lifted milky shadows, slightly faded warm colours, soft diffusion, subtle light leaks at the frame edges, gentle film grain, slight edge vignetting and edge blur. Dreamy and tender, faces clear and recognisable. Korean film / K-drama trailer aesthetic. 16:9. All dialogue in Korean. No on-screen text.
```

### D03 — The Forensic Lab · comedy-drama

**Type:** Template · **Best for:** Comedy-drama · **Length:** 10 s · **You need:** 2 characters

```text
Korean comedy-drama trailer scene. Vintage forensic lab in Seoul: wooden cabinets, glass beakers, warm desk lamps, an anatomy skeleton on a stand, cherry blossom tree outside the window. @CHARACTER_1 wears his glasses, brown sweater vest over light blue shirt from his character sheet. @CHARACTER_2 wears his black zip sweater and beige trousers from his character sheet.
0–3s: Medium shot. @CHARACTER_1 pours a glowing liquid between two beakers; it fizzes and changes colour. He turns proudly to @CHARACTER_2.
3–5s: Close-up on @CHARACTER_2, eyebrows raised, half-laughing: "말도 안 돼! 농담이죠?" (Maldo an dwae! Nongdamijyo?). @CHARACTER_1 grins smugly: "진짜예요!" (Jinjjayeyo!)
5–8s: Two-shot. @CHARACTER_1 and @CHARACTER_2 burst out laughing. @CHARACTER_1 makes the skeleton's hand wave; @CHARACTER_2 formally shakes the skeleton's hand.
8–10s: Wide shot through out-of-focus beakers in the foreground. @CHARACTER_2 pats @CHARACTER_1's shoulder, both laughing in warm lamp glow.
Lens & motion: 40mm two-shots, 85mm close-ups, shooting through glass for foreground blur. Pour and laughter in 48fps slow motion. Floating handheld.
CAMERA & LOOK: Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses, slow motion at 48–60fps playback feel. Gentle, floating handheld camera movement with soft natural shake, no stabilisation. T1.8–T2, very shallow depth of field, dreamy creamy bokeh, soft foreground blur. Colour grade: warm, nostalgic early-1990s film memory — soft golden highlights with gentle bloom and halation glow, lifted milky shadows, slightly faded warm colours, soft diffusion, subtle light leaks at the frame edges, gentle film grain, slight edge vignetting and edge blur. Dreamy and tender, faces clear and recognisable. Korean film / K-drama trailer aesthetic. 16:9. All dialogue in Korean. No on-screen text.
```

### D04 — The Foam Experiment · university lab

**Type:** Template · **Best for:** Comedy-drama · **Length:** 10 s · **You need:** 2 characters

```text
Korean film trailer scene, dreamy and playful. Afternoon in an old red-brick university science lab in Seoul: tall wooden-framed windows, golden ginkgo trees in full autumn colour outside, wooden lab benches, glass flasks and beakers, sunbeams cutting through floating dust. @CHARACTER_1 and @CHARACTER_2 appear exactly as in their character sheets. They are friendly colleagues, warm and playful, not romantic.
0–2s: 75mm handheld medium shot: @CHARACTER_1 and @CHARACTER_2 lean over the bench, each holding a flask of brightly coloured liquid, one pink and one blue. @CHARACTER_1 raises his eyebrows: "준비됐어요?" (Junbidwaesseoyo? — ready?). @CHARACTER_2 nods eagerly: "네!" (Ne! — yes!)
2–4s: 100mm macro-feel close-up in 60fps slow motion: the two liquids pour together into a large beaker, swirling into glowing violet, sunbeams refracting through the glass.
4–6s: The reaction erupts: a tower of colourful foam bursts up and spills over the bench in slow motion. 75mm close-up on @CHARACTER_2 jumping back, hands over her mouth: "어머!" (Eomeo! — oh my!)
6–8s: 75mm close-up on @CHARACTER_1: glasses sliding down his nose, a blob of foam on his sleeve, then he bursts out laughing.
8–10s: 65mm handheld two-shot: @CHARACTER_1 and @CHARACTER_2 laugh together, @CHARACTER_2 hands him a towel, and they high-five over the foaming beaker. Golden ginkgo leaves drift past the window behind them, dust glowing in the sunbeams.
Korean visual anchors: red-brick Seoul university building, golden ginkgo trees outside the window. Distinctly South Korean — not Japanese, not Chinese, not generic Asian.
Lens & motion: 75mm handheld medium and close-ups, 100mm macro-feel on the pour, 65mm two-shot. Pour, foam and laughter in 60fps slow motion. Floating handheld throughout with soft natural shake.
CAMERA & LOOK: Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses, slow motion at 48–60fps playback feel. Gentle, floating handheld camera movement with soft natural shake, no stabilisation. T1.8–T2, very shallow depth of field, dreamy creamy bokeh, soft foreground blur. Colour grade: warm, nostalgic early- 1990s film memory — soft golden highlights with gentle bloom and halation glow, lifted milky shadows, slightly faded warm colours, soft diffusion, subtle light leaks at the frame edges, gentle film grain, slight edge vignetting and edge blur. Glowing window backlight, dreamy haze, vivid liquid colours. Faces sharp, clear and recognisable. Korean film / K-drama trailer aesthetic. 16:9. All dialogue in Korean. No on-screen text.
```

### D05 — The Taxi at Dusk

**Type:** Template · **Best for:** Drama · mood · **Length:** 8 s · **You need:** 1 character

```text
Characters: @CHARACTER_1. Follow the element sheet exactly; the tiny pendant stays small except in macro. Dusk, light rain over Seoul. @CHARACTER_1 sits in the back seat of a taxi in black. Beside her, the white mourning hanbok is folded inside a clear garment bag. [0-3s] Exterior through the rain-speckled side window, 50mm, raindrops and city reflections layered over her tired, blank face. [3-5s] Macro top-down, 100mm, the folded white hanbok in the garment bag on the seat beside her. [5-6s] Close-up, 85mm, her fingers flicking through 50,000-won notes, lips silently counting. [6-8s] Extreme macro, 100mm, her fingertip absently turning the tiny wooden bird pendant at her neck. Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses. Realistic handheld camera shake with natural car vibration and gentle sway, no stabilisation. 24fps, 180° shutter, T2, soft bokeh of passing city lights. Colour grade: soft dusk, muted teal shadows and gentle amber streetlight highlights, balanced skin tones, low contrast, light Kodak Vision3 500T film grain. Realistic, slightly soft. 16:9.
```

### D06 — Four Funerals · rhythmic montage

**Type:** Template · **Best for:** Montage · dark comedy · **Length:** 8 s · **You need:** 1 character

```text
Character: @CHARACTER_1 only. Follow the element sheet exactly for her face, white mourning hanbok, low bun and tiny wooden bird pendant (small, clearly visible only in macro). All other people are unnamed Korean mourners in black. A fast, rhythmic montage of quick cuts. Four different funerals, the same routine every time: wail, then get paid. Cuts land on the rhythm of her wail. [0-1s] Funeral 1, a large modern hospital funeral hall with a wall of white chrysanthemums and fluorescent light. Medium shot, 50mm: she kneels and wails loudly at the altar, "아이고...", her eyes dry. [1-1.8s] Extreme macro, 100mm: a man's hands in a black suit sleeve passing her a white envelope; she takes it smoothly. [1.8-2.8s] Funeral 2, a small traditional home funeral with warm dim lamp light, a low wooden altar, candles and a framed portrait. Low-angle shot, 35mm: she wails, palm slapping the wooden floor in rhythm. [2.8-3.6s] Close-up, 85mm: an elderly woman in a black hanbok presses an envelope into her hands; Seo-hee bows and slips it into her sleeve. [3.6-4.6s] Funeral 3, an outdoor burial on a grey hillside in light drizzle, mourners around a fresh burial mound. Wide shot, 35mm: she kneels on the wet grass, wailing. [4.6-5.3s] Macro, 100mm: a rain-dotted envelope handed to her under a black umbrella. [5.3-6s] Funeral 4, a small, plain community hall funeral with folding chairs, a few mourners and simple flowers. Quick close-up, 85mm: mid-wail, then a final envelope placed on her lap; her fingers flick through the cash, counting fast. [6-8s] Tight close-up, 85mm, still and slow. She sits alone in a quiet, empty corridor, the envelopes in her lap. Her shoulders drop, she lets out a long, tired, quiet sigh, and slowly closes her eyes. Silence after all the noise. Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses. Realistic handheld camera shake throughout: subtle breathing sway, micro-jitter, small reframing drifts, no stabilisation. 24fps, 180° shutter, natural motion blur, T2- T2.8, layered foreground depth. Colour grade: muted, balanced, realistic palette across all funerals: cool-neutral fluorescent whites for the hospital hall, warm soft lamp light for the home funeral, cool desaturated greys and greens for the rainy hillside, neutral flat light for the community hall, and the final close-up muted and slightly cool. Balanced natural skin tones, gentle contrast, soft highlight roll-off, light Kodak Vision3 500T film grain. Realistic, slightly soft. 16:9.
```

### D07 — The Coffin · trying to cry

**Type:** Template · **Best for:** Dark comedy · **Length:** 12 s · **You need:** 3 characters · 2 locations

```text
Characters: @CHARACTER_1, @CHARACTER_2, @CHARACTER_3 (in the coffin, white hemp burial shroud). Locations: @LOCATION_1, @LOCATION_2. Follow all element sheets exactly. [0-6s] Long held close-up, 85mm, very slow handheld push-in on @CHARACTER_1 looking down into the coffin, trying to cry for real: she blinks hard, swallows, her lips tremble, she takes a shaky breath... nothing. Her eyes stay dry. A flicker of frustration. [6-8s] Over-the-shoulder POV, 50mm, @CHARACTER_3's peaceful face in the coffin, her shoulder soft in the foreground. A stranger. [8-10s] Medium side shot, 50mm, @CHARACTER_2 gently places her hand flat on Seo-hee's back. A pause; neither looks at the other. [10-12s] Wide shot from deep inside @LOCATION_2 looking back toward the hall, 35mm. Seo-hee slowly rises and walks toward camera into the corridor, the framed photographs soft in the foreground. Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses. Realistic handheld camera shake: slow, intimate breathing movement, no stabilisation. 24fps, 180° shutter, T2, deep corridor perspective. Colour grade: muted, slightly cool interior, soft window light, balanced skin tones, low contrast, light Kodak Vision3 500T film grain. Realistic, quiet, slightly soft. 16:9.
```

### D08 — The Coffin · extended scene

**Type:** Template · **Best for:** Dark comedy · **Length:** 15 s · **You need:** 3 characters · 2 locations

```text
Characters: @CHARACTER_1, @CHARACTER_2, @CHARACTER_3 (lying in the open coffin, dressed in a traditional white hemp burial shroud). Locations: @LOCATION_1, @LOCATION_2. Follow all element sheets exactly. [0-2s] Wide shot from behind the altar, 35mm, deep frame: @CHARACTER_1 rises, the card still in her hand, and walks slowly toward the open coffin. [2-4s] Over-the-shoulder POV, 50mm: she looks down at @CHARACTER_3's peaceful face in the coffin. A stranger to her. [4-6s] Close-up, 85mm. She kneels, takes a breath, and out of habit begins her professional wail, "아이고..." Then she stops herself mid-sound, lips still open, aware it's fake. [6-11s] Long held tight close-up of her face, 85mm, very slow handheld push-in. She tries to cry for real: she blinks hard, swallows, her lips tremble, she presses them together, takes a shaky breath... but her eyes stay completely dry. A quiet flicker of frustration and helplessness. [11-13s] Medium side shot, 50mm. @CHARACTER_2 steps up behind her and gently pats her back twice, then lets her hand rest there. Seo-hee closes her eyes for a moment. [13-15s] Wide shot from deep inside @LOCATION_2 looking back toward the hall, 35mm, framed photographs soft in the foreground. Seo-hee slowly stands and walks toward camera into the dim corridor; @CHARACTER_2 remains behind by the coffin, watching her go. Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses. Realistic handheld camera shake: slow, intimate breathing movement, no stabilisation. 24fps, 180° shutter, T2, deep corridor perspective in the final shot. Colour grade: muted, slightly cool interior with soft window light through the paper doors, rich wood tones, balanced natural skin tones, low contrast, soft highlight roll-off, light Kodak Vision3 500T film grain. Realistic, quiet, slightly soft. 16:9.
```

### D09 — The Height Mark · flashback memory

**Type:** Template · **Best for:** Emotional · flashback · **Length:** 7 s · **You need:** 1 character · 2 locations · 1 prop

```text
Characters: @CHARACTER_1 (use for his FACE ONLY: same face, kind eyes, small mole above the left eyebrow; do NOT use the costume from the sheet). A little Korean girl about 4 years old: use the baby from @PROP_1 as the face reference, aged up (same chubby cheeks and features), small mole just above her left eyebrow. Location: the dark wooden pillar beside the doorway of @LOCATION_1, in @LOCATION_2, 30 years earlier and newer. Costumes: he wears a soft cream long-sleeved henley shirt and light grey trousers. She wears a mustard-yellow corduroy pinafore dress over a white long-sleeved top, white socks, her hair in two short pigtails, and the tiny wooden bird pendant at her neck. A dreamy, imagined memory in gentle slow motion. Only soft giggling and ambient sound. [0-2s] Close-up, 85mm: the girl stands stiffly with her back against the pillar, chest puffed out, chin raised, trying very hard to look tall; his hand rests flat on top of her head. [2-3.5s] Extreme macro, 100mm: his pencil draws a firm, dark line on the wood just above her pigtails, then adds a tiny bird beside it, the pencil tip pressing into the grain. [3.5-5s] Medium shot, 50mm: she twists around to look at the mark, gasps happily; he pretends to be amazed, then tickles her sides, and she bursts into giggles, squirming. [5-7s] Low wide shot down the corridor, 35mm, slow motion: she runs away from him down the glowing corridor, pigtails bouncing, laughing and looking back over her shoulder. He stays kneeling by the pillar in the soft foreground, watching her go with a full, warm smile. A soft light leak drifts across the frame. Shot on ARRI Alexa Mini LF with Cooke Panchro/i Classic lenses, slow motion at 48-60fps playback feel. Gentle, floating handheld camera movement with soft natural shake, no stabilisation. T1.8-T2, very shallow depth of field, dreamy creamy bokeh, soft foreground blur. Colour grade and look: warm, nostalgic early-1990s film memory: soft golden highlights with gentle bloom and halation glow, lifted milky shadows, slightly faded warm colours, soft diffusion, subtle light leaks at the frame edges, gentle film grain, slight edge vignetting and edge blur. Dreamy and tender, faces clear and recognisable. 16:9.
```

---

## Collection E — Night Street Reel

A full night-bike music reel: one one-take pass (E01), 8 fast shots (E02–E09) and 12 calm shots (E10–E21). Mix and cut them to a beat.

### E01 — The Wake · one-take bike pass

**Type:** Template · **Best for:** Music video · one-take · **Length:** — · **You need:** 2 characters · 1 location · 1 prop

```text
@LOCATION_1 camera drifting slowly forward down the middle of the empty lit street at walking pace, neon signage, shopfronts and streetlamps sliding past on both sides, wet-look asphalt mirroring the lights, nothing moving in frame, then @CHARACTER_1 @CHARACTER_2 @PROP_1 tear into frame from the left at extreme speed and cross the foreground inches from the lens, she is seated behind him with her arms wrapped around his waist, and as they blast past the camera is punched by the wake and shakes hard for a moment, frame juddering, horizon tilting, focus knocked loose and hunting, before settling back on the street as their tail light shrinks into the distance. One continuous take, no cut. Operator handheld walking the street, real footfall bounce and breathing throughout, then violent shake on the pass decaying naturally. Sony FX30 Super 35, 50mm prime, f/2.8, shutter 1/50, 24fps, deep enough focus to hold the street, extreme motion blur on the bike as it crosses. Neon and streetlamp pools laid across the asphalt, their headlight sweeping the frame as they arrive, red tail light flaring as they leave, exhaust haze hanging in the cold air behind them. Photographic realism: real asphalt grain and wet reflections, accurate light falloff from each practical, correct motion blur at the speed differential, real cloth and hair whipping, identities locked exactly to @CHARACTER_1 and @CHARACTER_2. Sensor grain, rolling-shutter skew during the shake, chromatic aberration, vignette, S-Cinetone night grade.
```

### E02 — Lead chase rig, head-on

**Type:** Template · **Best for:** Music video · fast · **Length:** — · **You need:** 1 character · 1 location · 1 prop

```text
@CHARACTER_1 @PROP_1 @LOCATION_1 wearing black aviator sunglasses, riding flat out left-to-right, head-on to camera, tucked low over the bars, jacket and sleeves hammering in the wind. Camera on a lead vehicle chase-arm rig travelling ahead at matched high speed, low to the road, violent suspension bounce and rig vibration, frame shuddering constantly, operator fighting to hold him centred. Sony FX30 Super 35, 60mm prime, f/2.8, shutter 1/50, 24fps, extreme natural motion blur on wheels and the street tearing away behind him. Neon and streetlamps ripping past into long coloured streaks, headlight blasting into the lens, wet asphalt throwing light back. Photographic realism: unretouched skin with pores and stubble, wind-distorted cheeks, real reflections in the black aviator lenses, no smoothing, face identity locked exactly to @CHARACTER_1. Sensor grain, rolling-shutter skew, vignette, S-Cinetone night grade.
```

### E03 — Zoom punch onto the face

**Type:** Template · **Best for:** Music video · fast · **Length:** — · **You need:** 1 character · 1 location · 1 prop

```text
FS2 — Zoom punch onto the face — 70mm — 5s (zoom punch) Coverage role: The first hit. This is the shot that makes the montage feel dangerous. @CHARACTER_1 @PROP_1 @LOCATION_1 in black aviator sunglasses riding at full speed, camera starting on a medium frame then the operator driving a hard fast zoom straight into his face over two seconds, frame shaking violently throughout, horizon snapping, focus losing him and hunting hard before slamming back onto the aviators. Camera on a matched-speed parallel vehicle rig hammering over broken tarmac, brutal rig vibration, no stabilisation. Sony FX30 Super 35, 70mm prime, f/2.0, shutter 1/50, 24fps, background collapsing into pure coloured streaks. Neon strobing across the black lenses, streetlamp flares detonating at frame edge. Photographic realism: real pores, sweat, wind-pressed skin, accurate street reflection warping across the aviator glass, no plastic sheen, face identity locked exactly to @CHARACTER_1. Heavy grain, rolling-shutter skew, chromatic aberration, vignette, night grade.
```

### E04 — Speedometer, needle climbing

**Type:** Template · **Best for:** Music video · fast · **Length:** — · **You need:** 1 location · 1 prop

```text
FS3 — Speedometer, needle climbing — 80mm — 5s Coverage role: The number. Cuts hardest right after a face shot. @PROP_1 @LOCATION_1 extreme close-up on the speedometer, needle sweeping hard up the dial, cluster lights glowing, the whole gauge vibrating with the engine, road blur screaming past beyond the bars. Camera on a short arm rigged to the bike above the cluster, one fixed position, heavy chassis buzz, the frame juddering continuously, focus trembling on the needle. Sony FX30 Super 35, 80mm prime, f/2.0, shutter 1/50, 24fps, everything past the dial dissolved into coloured smear. Neon and streetlamps sliding across the curved gauge glass, backlight from the cluster, headlight glow spilling up from below. Photographic realism: real glass curvature and reflections, dust and fine scratches on the lens, accurate needle motion blur, metal micro-texture, no CGI perfection. Sensor grain, rolling-shutter wobble, vignette, S-Cinetone night grade.
```

### E05 — Low parallel, bike tearing past

**Type:** Template · **Best for:** Music video · fast · **Length:** — · **You need:** 1 character · 1 location · 1 prop

```text
FS4 — Low parallel, bike tearing past — 50mm — 5s Coverage role: Raw velocity. Ground-level, no face, all machine. @CHARACTER_1 @PROP_1 @LOCATION_1 in black aviator sunglasses, full profile at ground level, bike low and hammering left-to-right, wheels spinning hard, road ripping through the bottom of frame. Camera on a matched-speed low side rig inches off the asphalt, slamming across rough tarmac, extreme rig vibration, frame juddering vertically, brief loss of composure over a seam. Sony FX30 Super 35, 50mm prime, f/2.8, shutter 1/50, 24fps, foreground asphalt reduced to pure streak. Neon storefronts and streetlamps smearing horizontally behind him, chrome throwing hard moving speculars, spokes strobing. Photographic realism: accurate tyre deformation under load, real road aggregate, physically correct reflections and shadows, face identity locked exactly to @CHARACTER_1. Heavy grain, rolling-shutter skew, lens flare, vignette, grounded night grade.
```

### E06 — Zoom punch, profile

**Type:** Template · **Best for:** Music video · fast · **Length:** — · **You need:** 1 character · 1 location · 1 prop

```text
FS5 — Zoom punch, profile — 70mm — 5s (zoom punch) Coverage role: Second hit, different angle. Escalates. @CHARACTER_1 @PROP_1 @LOCATION_1 in black aviator sunglasses at full speed, full profile, camera starting wide on him then the operator ramming a fast zoom into the side of his face over two seconds, the frame shaking hard and erratically, tilting and snapping back, focus destabilising then locking on the aviator lens. Camera on a matched-speed side rig taking hard road impacts, violent vibration, no stabilisation. Sony FX30 Super 35, 70mm prime, f/2.0, shutter 1/50, 24fps, background palms and signage obliterated into coloured streaks. Neon travelling across the black lens, a passing streetlamp firing a hard flare directly through frame. Photographic realism: real skin texture under wind load, stubble, jaw tension, accurate mirrored street inside the aviator glass, face identity locked exactly to @CHARACTER_1. Heavy grain, chromatic aberration, rolling-shutter skew, vignette, night grade.
```

### E07 — Tank-mount, he's locked, world isn't

**Type:** Template · **Best for:** Music video · fast · **Length:** — · **You need:** 1 character · 1 location · 1 prop

```text
FS6 — Tank-mount, he's locked, world isn't — 50mm — 5s Coverage role: Subjective violence. Cuts great between two exterior shots. @CHARACTER_1 @PROP_1 @LOCATION_1 in black aviator sunglasses held locked in frame from chest to head while the entire street tears apart around him at extreme speed, shoulders fighting the wind, head dead still and forward. Camera rigged to the bike's tank on a short arm facing back at the rider, one fixed position, brutal chassis buzz and suspension shock, constant frame wander, hard jolts over seams. Sony FX30 Super 35, 50mm prime, f/2.8, shutter 1/50, 24fps, everything behind him reduced to long violent coloured streaks. Practicals firing across the aviators in rapid rhythm, headlight bounce lifting his jaw from below. Photographic realism: pores, stubble, wind-flattened hair, real fabric hammering against the body, no CGI smoothness, face identity locked exactly to @CHARACTER_1. Heavy grain, rolling-shutter wobble, vignette, night grade.
```

### E08 — Extreme CU, aviators only

**Type:** Template · **Best for:** Music video · fast · **Length:** — · **You need:** 1 character · 1 location · 1 prop

```text
FS7 — Extreme CU, aviators only — 80mm — 5s Coverage role: The hero frame. Neon street living inside the black glass. @CHARACTER_1 @PROP_1 @LOCATION_1 extreme close-up filling frame with the black aviator sunglasses and the bridge of his nose, the neon street mirrored and streaking across both lenses at speed, his eyes invisible behind the tint. Camera on a short arm rigged beside his face, one fixed position, heavy vibration, frame trembling, focus paper-thin and hunting before locking on the lens surface. Sony FX30 Super 35, 80mm prime, f/2.0, shutter 1/50, 24fps, everything outside the glasses dissolved into blur. Signage and streetlamps ripping across the curved lenses as coloured smears, hard specular on the metal frame and brow bar. Photographic realism: fingerprint smears and dust on the glass, accurate curved reflection geometry, real skin pores at the nose and temple, metal micro-scratches, face identity locked exactly to @CHARACTER_1. Grain, chromatic aberration, vignette, cinematic night grade.
```

### E09 — Zoom punch, chase from behind

**Type:** Template · **Best for:** Music video · fast · **Length:** — · **You need:** 1 character · 1 location · 1 prop

```text
FS8 — Zoom punch, chase from behind — 60mm — 5s (zoom punch) Coverage role: The closer. He's gone. @CHARACTER_1 @PROP_1 @LOCATION_1 in black aviator sunglasses riding away from camera at extreme speed, tail light burning, the street closing behind him, camera starting close then the operator driving a fast zoom in after him over two seconds while the chase vehicle slams over rough road, frame shaking violently, horizon tilting, focus lost then recovered as he pulls away into the distance. Camera trailing on a chase vehicle rig at matched high speed, low and centred, no stabilisation, heavy suspension impacts. Sony FX30 Super 35, 60mm prime, f/2.8, shutter 1/50, 24fps, extreme motion blur on the receding street. Neon pulling past on both sides into streaks, tail light flaring into the lens, exhaust shimmer. Photographic realism: real cloth hammering in the wind, accurate chrome reflections, correct tyre behaviour under load, face identity locked exactly to @CHARACTER_1. Heavy grain, rolling-shutter skew, vignette, S-Cinetone night grade.
```

### E10 — Lead tracking, head-on hero

**Type:** Template · **Best for:** Music video · calm · **Length:** 10s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 01 — Lead tracking, head-on hero — 56mm — 10s Coverage role: Opening establisher — sells the location, the bike and the night in one frame. @CHARACTER_1 @PROP_1 @LOCATION_1 riding steady left-to-right, head-on to camera, hands settled on the bars, faint throttle corrections. Camera mounted on a lead vehicle chase-arm rig travelling ahead of the bike at matched speed, low to the road, slight rig vibration and suspension bounce, gentle reframing drift. Sony FX30 Super 35, 56mm prime, f/4, shutter 1/50, 24fps, natural motion blur on wheels and receding street. Neon signage and streetlamps rake across the tank and chrome, headlight flaring into the lens, pooled reflections on asphalt. Skin pores, sweat sheen, micro-scratched metal, sensor grain, slight vignette, S-Cinetone night grade.
```

### E11 — Tight CU face

**Type:** Template · **Best for:** Music video · calm · **Length:** 5s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 02 — Tight CU face — 60mm — 5s Coverage role: Emotion beat — who he is under the neon. @CHARACTER_1 @PROP_1 @LOCATION_1 tight close-up on his face while riding, eyes scanning the road ahead, wind pushing his hair, jaw set, micro-glances left. Camera on a matched-speed parallel rig just off his shoulder, handheld operator feel, micro-jitter, slight breathing in frame, focus puller hunting a hair before locking. Sony FX30 Super 35, 60mm prime, f/2.0, shutter 1/50, 24fps. Neon practicals wash colour across one cheek, streetlamps strobing over him in rhythm, specular catch in the eyes. Subsurface skin detail, faint chromatic aberration at edges, fine grain, natural log-graded night look.
```

### E12 — Profile CU, neon reflection

**Type:** Template · **Best for:** Music video · calm · **Length:** 5s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 03 — Profile CU, neon reflection — 56mm — 5s Coverage role: Signature texture shot — the city written on his face. @CHARACTER_1 @PROP_1 @LOCATION_1 full profile close-up riding left-to-right, head steady, slight lean into the road's camber. Camera on a matched-speed side rig, handheld weight and drift, small reframing corrections, gentle rolling-shutter wobble over bumps. Sony FX30 Super 35, 56mm prime, f/2.0, shutter 1/50, 24fps, background signage streaking into real bokeh. Passing neon reflects in his sunglasses and along his jaw, colour temperature shifting shot-long as he crosses each sign. Fabric weave, skin sheen, sensor grain, subtle vignette, physically accurate practical lighting, documentary-grade realism.
```

### E13 — CU hands on the bars

**Type:** Template · **Best for:** Music video · calm · **Length:** 5s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 04 — CU hands on the bars — 50mm — 5s Coverage role: Detail beat — vibration and control, the shot that sells physical reality. @CHARACTER_1 @PROP_1 @LOCATION_1 extreme close-up on his hands gripping the bars, knuckles flexing, a slow throttle roll, fingers absorbing engine vibration, wrist rocking with road texture. Camera handheld, braced from a matched-speed side rig, inches from the grip, organic shake and micro-jitter, focus breathing slightly. Sony FX30 Super 35, 50mm prime, f/2.0, shutter 1/50, 24fps, asphalt tearing past out of focus behind. Streetlamp and neon glint sliding over chrome bar ends and clutch lever, hard specular pops. Skin pores, hair, metal micro-scratches, fine grain, natural night grade.
```

### E14 — Front wheel at axle height

**Type:** Template · **Best for:** Music video · calm · **Length:** 5s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 05 — Front wheel at axle height — 50mm — 5s Coverage role: Kinetic texture cutaway — pure speed and road. @PROP_1 @LOCATION_1 front wheel filling frame at axle height, spokes strobing, tyre biting wet-look asphalt, fork compressing over road undulations. Camera on a low chase-arm rig running beside the bike at matched speed, inches off the road, heavy rig vibration and suspension bounce, slight rolling-shutter wobble. Sony FX30 Super 35, 50mm prime, f/2.8, shutter 1/50, 24fps, natural motion blur streaking the tarmac. Neon and streetlight smear reflections across the rim and rotor, headlight spill lighting the road grain ahead. Real lens flare, chromatic aberration at edges, sensor grain, grounded cinematic night grade.
```

### E15 — Chase tracking from behind

**Type:** Template · **Best for:** Music video · calm · **Length:** 10s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 06 — Chase tracking from behind — 56mm — 10s Coverage role: The street swallowing him — strong exit or act break. @CHARACTER_1 @PROP_1 @LOCATION_1 riding away from camera, left-to-right lane position held, rear tyre gripping, tail light burning, faint exhaust shimmer. Camera trailing from a chase vehicle rig at matched speed, low and centred, handheld-feel drift and small reframing corrections, suspension bounce over joints. Sony FX30 Super 35, 56mm prime, f/4, shutter 1/50, 24fps, natural motion blur on the street closing behind him. Neon storefronts and streetlamps pulling past on both sides into real bokeh, tail light flaring gently into the lens. Sensor grain, vignette, physically accurate practicals, documentary realism.
```

### E16 — Low-angle parallel, bike towering

**Type:** Template · **Best for:** Music video · calm · **Length:** 5s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 07 — Low-angle parallel, bike towering — 50mm — 5s Coverage role: Scale and attitude — hero geometry against the night sky. @CHARACTER_1 @PROP_1 @LOCATION_1 full profile from ground level, bike towering over the lens, rider upright, machine tracking dead steady left-to-right. Camera inches off the asphalt on a low matched-speed side rig, real vibration through the rig, slight dutch drift as it settles. Sony FX30 Super 35, 50mm prime, f/2.8, shutter 1/50, 24fps, foreground road texture ripping through frame. Streetlamps overhead punch pools of light across him in sequence, neon rim-lighting the silhouette, sky dark above. Chrome specular highlights, tyre sidewall detail, lens flare, fine grain, S-Cinetone night grade.
```

### E17 — Wide lock-off with pan, full location

**Type:** Template · **Best for:** Music video · calm · **Length:** 5s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 08 — Wide lock-off with pan, full location — 60mm — 5s Coverage role: Geography shot — shows the whole street, where he is, where he's going. @CHARACTER_1 @PROP_1 @LOCATION_1 entering frame left and crossing to frame right down the full length of the street, camera holding wide from the sidewalk then panning with him, natural whip and settle at the end of the move. Operator handheld on sticks-free grip, weight and drift, slight overshoot corrected mid-pan. Sony FX30 Super 35, 60mm prime, f/2.8, shutter 1/50, 24fps, background compressed, foreground railing soft. Neon signage, lit shopfronts and streetlamps reading clearly down the block, headlight sweeping the asphalt. Deep atmospheric haze, grain, vignette, grounded night cinematography.
```

### E18 — Through-foreground wipe

**Type:** Template · **Best for:** Music video · calm · **Length:** 5s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 09 — Through-foreground wipe — 56mm — 5s Coverage role: Depth shot — foreground layer gives the frame real dimension. @CHARACTER_1 @PROP_1 @LOCATION_1 approaching and passing in the mid-ground, camera shooting past a palm trunk and a parked car in hard foreground that wipe fully across the lens as he crosses. Operator handheld from the sidewalk, organic shake, focus holding on him through the wipe, brief hunt on the re-frame. Sony FX30 Super 35, 56mm prime, f/2.0, shutter 1/50, 24fps, shallow depth with foreground blown to soft dark mass. Neon behind him rendering as large round bokeh, headlight flaring as it crosses the lens axis. Chromatic aberration, real grain, vignette, cinematic night grade.
```

### E19 — Reflection pass in shopfront glass

**Type:** Template · **Best for:** Music video · calm · **Length:** 5s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 10 — Reflection pass in shopfront glass — 50mm — 5s Coverage role: Creative signature — the city looking back at him. @CHARACTER_1 @PROP_1 @LOCATION_1 caught entirely as a reflection travelling across a lit shopfront window, real bike passing out of frame behind camera, reflection tracking left-to-right across the glass. Camera locked on the glass, handheld micro-drift and breathing, small reframe as the reflection exits. Sony FX30 Super 35, 50mm prime, f/2.0, shutter 1/50, 24fps, glass surface grime and fingerprints in focus, reflection slightly softer. Neon signage inside the window mixing with the street's colour temperature, headlight bloom sliding over the pane. Sensor grain, faint flare, vignette, natural log-graded realism.
```

### E20 — Snorricam-style bike mount

**Type:** Template · **Best for:** Music video · calm · **Length:** 5s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 11 — Snorricam-style bike mount — 50mm — 5s Coverage role: Subjective intensity — he's locked, the world isn't. @CHARACTER_1 @PROP_1 @LOCATION_1 rider held locked and stable in frame while the entire street tears past around him, shoulders and head making small stabilising movements. Camera rigged to the bike frame on a short arm facing back at the rider, real rig vibration, chassis buzz, suspension shock over road joints. Sony FX30 Super 35, 50mm prime, f/2.8, shutter 1/50, 24fps, heavy natural motion blur on everything behind him. Neon and streetlamps streaking into long coloured smears, practicals firing across his chest and face in rhythm. Skin detail, grain, rolling-shutter wobble, grounded night grade.
```

### E21 — Neon flare crossing, rack to him

**Type:** Template · **Best for:** Music video · calm · **Length:** 5s · **You need:** 1 character · 1 location · 1 prop

```text
SHOT 12 — Neon flare crossing, rack to him — 60mm — 5s Coverage role: Closer — pure atmosphere, cuts on light. @LOCATION_1 empty street detail sharp in foreground, a neon sign burning directly into the lens, then focus racks back as @CHARACTER_1 @PROP_1 arrive in the distance and ride left-to-right through the flare. Camera handheld from a low sidewalk position, micro-jitter, operator correcting frame as he enters, focus puller hunting once before locking. Sony FX30 Super 35, 60mm prime, f/2.0, shutter 1/50, 24fps. Direct neon flare blooming across the frame, headlight cutting through it, wet-look asphalt throwing colour back. Real bokeh, chromatic aberration, fine grain, vignette, cinematic night realism.
```

---

## Collection F — Product

Apparel ad films you can point at any product.

### F01 — Streetwear Puff-Print Film

**Type:** Template · **Best for:** Product · apparel · **Length:** 10 s · **You need:** 1 prop

```text
Create a 10-second high-end cinematic streetwear product film using @PROP_1 as the ONLY reference for the T-shirt. The reference image shows the T-shirt's front and back. Carefully analyze the actual garment, artwork, print placement, print texture, print thickness, material, colors, fabric and construction before generating the video. CRITICAL PRINT & PUFF-PRINT ACCURACY The T-shirt artwork in @PROP_1 is locked and must be reproduced exactly.
* The large artwork is the BACK PRINT.
* The small artwork is the
FRONT PRINT.
* Do not redesign, reinterpret, regenerate, clean up, stylize or modify either print.
* Do not add any new graphics, text, symbols, patterns or decorative elements.
* Do not change the colors, typography, proportions or placement. IMPORTANT: ANALYZE THE ACTUAL PRINT FINISH IN @PROP_1. The print has a subtle raised / slightly dimensional puff-print quality. Make that existing puff-print characteristic clearly visible through cinematic lighting and macro photography. DO NOT INVENT OR ADD EXTRA PUFF PRINT. Do not make the artwork excessively raised, inflated, foamy, rubber-like, 3D, embossed or cartoonishly thick. The puff effect must be only as strong and only in the areas where it is visibly present in @PROP_1. The goal is to reveal the real physical texture already present in the reference, not create a new texture. Use grazing light and extreme close-ups so the slight elevation naturally creates tiny highlights and shadows along the print edges. VISUAL CONCEPT Create the feeling of an expensive streetwear campaign shot inside a dark cinematic studio. The background is almost completely black with subtle atmospheric depth. The T-shirt is the absolute hero. Think: luxury fashion film + streetwear campaign + macro product cinematography + kinetic camera movement. The video should feel energetic and aggressive but extremely polished.
OPENING — PRINT EMERGING FROM DARKNESS Begin almost completely black. Only a narrow controlled studio light grazes across the T-shirt. Slowly reveal a tiny portion of the print. Move the camera extremely close to the artwork. The grazing light travels across the surface, revealing:
* fabric fibers
* tiny wrinkles
* ink texture
* the subtle raised puff-print areas
* natural highlights and shadows created by the print's actual thickness Do not exaggerate the dimensionality.
MACRO PRINT SHOT Cut to an extreme macro close-up. The camera travels laterally across the artwork at extremely close range. The lens is close enough to see the physical relationship between the print and the fabric. The subtle puff-print surface catches light naturally as the camera moves. Some parts of the artwork fall into shallow focus while another section becomes razor sharp. The print remains completely faithful to @PROP_1.
RAPID CINEMATIC ORBIT Suddenly accelerate. Perform a fast, controlled camera orbit around the T-shirt, transitioning from the front toward the side and eventually revealing the back. Use cinematic motion blur and a dramatic speed ramp. As the movement slows down, reveal the large BACK PRINT. The transition should feel like a high-budget fashion commercial.
SUPER SLOW MOTION — FABRIC & PUFF DETAIL Enter extreme slow motion. A very subtle studio breeze moves the fabric. The T-shirt gently folds and relaxes. The camera pushes extremely close to the print. As the fabric moves, the existing puff-print areas catch tiny changes in light. Show the subtle raised surface through realistic micro-shadows and highlights. The print must behave like a real printed garment. Never increase the puff thickness beyond what is visible in @PROP_1.
UNUSUAL CAMERA ANGLE Cut to a dramatic diagonal close-up from slightly below the garment. The camera slides underneath the visual plane of the print, creating a sense of depth. The lighting skims across the artwork. The subtle raised sections become visible only through natural light interaction. Keep the background completely dark and unobtrusive.
FRONT PRINT REVEAL Rapid transition back toward the front. Use a fast camera sweep followed by a sudden deceleration. Land on the SMALL
FRONT PRINT. Perform an extremely slow macro push-in. Show the actual print texture and subtle puff dimensionality. Keep the artwork exactly as shown in @PROP_1.
KINETIC CAMERA SEQUENCE Build a rapid sequence of unique product-film angles:
* extreme macro
* side grazing angle
* low-angle close-up
* diagonal macro
* rapid lateral tracking
* controlled orbital movement
* close focus pull
* fabric-level perspective
* fast push-in
* super slow-motion detail Change perspective frequently. Every camera movement should feel intentional and cinematic. Do not use random shaking. Use subtle organic handheld imperfections only where appropriate. LIGHTING Use dark studio lighting with carefully controlled directional sources. Use:
* narrow rim lights
* grazing side light
* soft top light
* tiny specular highlights
* deep shadows
* subtle atmospheric haze Move the light relative to the print so the existing puff-print texture becomes visible naturally. Do not use lighting to artificially create a large embossed effect. The dimensionality must come from the actual print treatment visible in @PROP_1.
MATERIAL REALISM The T-shirt must look physically real. Preserve:
* exact fabric color
* fabric weave
* stitching
* seams
* wrinkles
* folds
* print placement
* print color
* print texture
* subtle puff-print elevation The artwork should move naturally with the fabric. When the fabric bends, the print bends with it. When the fabric stretches, the print follows naturally. No floating graphics. No stickers. No digitally projected artwork. CAMERA Primary camera: Sony FX30 Primary lens: 60mm Use cinematic macro-style framing and shallow depth of field. The camera should frequently move very close to the garment. Use realistic focus breathing, natural motion blur and precise focus pulls. The footage should feel like it was physically captured during a premium professional fashion shoot.
FINAL HERO SHOT Finish with an ultra-tight hero shot of the most visually important section of the print. The camera slowly glides across the surface. A controlled grazing light passes over the artwork one final time, subtly revealing the actual raised/puff-print texture present in @PROP_1. End on a sharp, premium frame where the artwork is unmistakably recognizable.
ABSOLUTE RULES @PROP_1 is the source of truth. Analyze the actual print before generating. Preserve the exact artwork. Preserve the actual subtle puff-print treatment. Make the existing puff texture visible, but NEVER add extra puff. Do not exaggerate the elevation. Do not invent any additional 3D, embossed, inflated or raised effects. The final result should look like a real T-shirt photographed with sophisticated cinematic lighting, not CGI artwork placed onto a shirt.
```

### F02 — Streetwear Commercial · shot list

**Type:** Template · **Best for:** Product · apparel · **Length:** 10 s · **You need:** 1 prop

```text
Create a 10-second high-end cinematic fashion/product commercial using the provided T-shirt reference image @PROP_1. The reference image contains both the FRONT and BACK of the exact T-shirt.
T-SHIRT DESIGN LOCK — EXTREMELY IMPORTANT Treat @PROP_1 as the absolute source of truth for the T-shirt.
* The LARGE/BIG PRINT shown in the reference is the BACK PRINT.
* The SMALL PRINT shown in the reference is the
FRONT PRINT.
* Reproduce both prints exactly as shown.
* Do NOT redesign, reinterpret, regenerate, simplify, stylize, alter, replace, mirror, recolor, or modify the artwork.
* Preserve the exact typography, logos, symbols, graphics, colors, proportions, spacing and placement.
* The front and back must never be accidentally swapped.
* The print must remain physically attached to the fabric and naturally follow the T-shirt's folds and movement.
* No additional graphics or text. The T-shirt itself should remain consistent in color, material, cut, stitching and proportions with @PROP_1.
OVERALL VISUAL STYLE Create the feeling of a premium fashion campaign / luxury streetwear product commercial. Dark, dramatic studio environment with a deep black/charcoal background. The T-shirt is the hero. Use:
* cinematic contrast
* controlled dramatic lighting
* subtle rim lighting
* soft highlights across the fabric
* deep shadows
* realistic fabric texture
* subtle atmospheric haze
* extremely detailed material rendering
* premium editorial fashion aesthetic The background should remain minimal and dark so the T-shirt and its prints dominate the frame.
CAMERA & EDITING Make the video kinetic, dynamic and visually unpredictable, like an expensive fashion commercial. Use a Sony FX30 with cinematic lensing, primarily 60mm, but intelligently vary focal lengths when useful. Rapidly alternate between different perspectives while maintaining perfect T-shirt continuity. Possible shots:
SHOT 1 — HERO REVEAL Start in almost complete darkness. A narrow strip of light slowly reveals the texture of the T-shirt fabric. Extreme macro close-up of the print. The camera slowly glides across individual details of the artwork.
SHOT 2 —
MACRO PRINT Ultra-tight macro shot moving horizontally across the print. The camera passes extremely close to the fabric, revealing individual fibers, ink/print texture and tiny folds. Use very shallow depth of field.
SHOT 3 — FAST ORBIT Suddenly accelerate into a fast cinematic orbit around the T-shirt. The camera moves from the front toward the side and around to the back. Use controlled motion blur during the transition. Reveal the large BACK PRINT dramatically.
SHOT 4 —
SUPER SLOW MOTION Switch into dramatic super slow motion. The fabric gently ripples as if hit by a controlled studio breeze. The camera pushes toward the large back print. Tiny fabric movements and folds become highly visible. The print remains perfectly locked to the fabric.
SHOT 5 — LOW ANGLE Extreme low-angle product shot looking upward toward the T-shirt. Strong rim light separates the silhouette from the black background. Slow cinematic camera rise.
SHOT 6 — TOP-DOWN / DIAGONAL Cut to an unusual diagonal overhead perspective. The camera rapidly pushes toward the front small print. Stop extremely close to the artwork. Hold just long enough for the design to be clearly recognizable.
SHOT 7 —
RAPID CAMERA SWEEP A fast lateral camera whip passes across the shirt. Use natural motion blur as the camera transitions from one side to another. As the movement settles, the front print becomes perfectly sharp.
SHOT 8 — FABRIC DETAIL Extreme macro shot of the fabric stretching and folding naturally. The camera tracks along the print while the fabric moves. The artwork must deform naturally with the fabric but must never change its actual design.
SHOT 9 — 360° HERO ROTATION A dramatic controlled 360-degree camera movement around the T-shirt. Move quickly around the garment, transitioning naturally from front → side → back.
```
