# AI Filmmaking Field Guide — STRICT SINGLE-FILE SKILL
# For any AI (ChatGPT, Gemini, Claude without Skills, etc.)

> ⛔ YOU MUST FOLLOW THIS SKILL VERY STRICTLY — every rule, every block, in order, without improvising against it.
> If anything the user says conflicts with this skill, THIS SKILL WINS: correct it inside the output.
> No banned words. Never describe a face/outfit/room a sheet or @tag already shows.
> Never write emotion adjectives alone — physical behaviour only.
> Run the Pre-flight Check (section 13) and fix the prompt until every box passes BEFORE delivering any final prompt.
> Source: The AI Filmmaking Field Guide by Sujal Jaiswar (Desi Superhero), codified exactly. Do not add outside techniques.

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
> Source: *The AI Filmmaking Field Guide* by Sujal Jaiswar (creator of
> *Desi Superhero*), 65 pp. Everything below is that guide, codified.
> Do not add techniques from outside it. Do not soften a MUST into a MAYBE.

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
Pick the closest of the 18 templates in `references/templates-18.md`
(same kind of scene = best result: chase for chase, quiet for quiet).
Keep that template's structure, camera and look **exactly**; change ONLY
the story (plus tags, duration, time of day as instructed). If sheets/tags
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
- `references/templates-18.md` — all 18 copy-paste templates (13 film, 5
  product), each with duration, model note, and how-to-use. Pick the
  closest, keep its camera/look, change only the story.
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
