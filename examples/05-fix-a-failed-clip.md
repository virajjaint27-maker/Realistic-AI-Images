# Example 05 — Fixing a failed clip, one line at a time

**Teaches:** the diagnosis loop. Read the clip → name the symptom → find the cause line → change **ONE** line → regenerate → compare. Never change three lines and "learn" nothing.

## The broken prompt (do not use — shown only for diagnosis)

```
Cinematic 4K shot of a sad village boy in a classroom at lunch, he slowly eats
his roti, then his friends laugh and he runs out happily. Slow motion. Beautiful
realistic footage.
```

## What came back (symptoms)

1. The boy's face changed in every cut.
2. The *whole* 10 seconds drifted in slow motion — lunch felt like a dream.
3. Four people cloned in the background during the "run out" beat.
4. Nobody behaved like a real tired kid at lunch; everybody performed sadness.

## Diagnosis (Failure Catalogue) + one-line fixes, in order

| # | Symptom | Cause line in the prompt | The ONE change |
|---|---|---|---|
| 1 | Face changes | "village boy" — appearance described in words, mention untagged | Tag + lock: `@char_kid appears exactly as in his character sheet; appearance is deliberately not specified here.` Tag him in every beat too. |
| 2 | Whole clip slow | "Slow motion." at the end — one unmarked wish slows everything | Mark it: `SLOW MOTION 120fps ONLY in beat 3 (he stands up). Every other beat is real speed.` |
| 3 | Cloned background people | No headcount anywhere | Add to Cast & locks: `Exactly 1 person in frame in beats 1–3; background students stay out of focus and still.` (Never name who is *absent* — list only who is present.) |
| 4 | Overacting + rushed | "sad… happily", "friends laugh and he runs out" = 4 events in 10s + emotion adjectives | Delete events: 10s = 2 events (he eats alone → he stands and leaves). Sadness becomes behaviour: *looks at the roti, tears it slowly, chews without looking up.* Delete the banned words ("Cinematic 4K", "Beautiful") entirely. |

Only after all four single-line iterations pass individually do you assemble the fixed prompt — each fix was tested alone first, exactly as the guide prescribes.

## The repaired prompt (assembled, pre-flight passed)

```
[1] Raw, real handheld footage shot on a Sony FX30 with a 60mm lens by a camera operator on foot. @loc_classroom, a village classroom at lunch break, hard sun through the window camera-right. 10 seconds, 3 shots, hard cuts. No dialogue.
[2] Characters: @char_kid. Location: @loc_classroom. Props: @prop_tiffin-box. @char_kid appears exactly as in his character sheet; appearance is deliberately not specified here. Exactly 1 person sharp in frame and no others; background benches empty. The bent steel tiffin stays dented, lid half-open.
[3] LAYOUT (LOCKED): @char_kid sits alone on the front bench, frame-left, facing camera-right toward the window. RULES (LOCKED): nobody looks at the lens; nothing is presented to camera; the tiffin never changes place. This scene exists to show the quiet minute before he leaves.
[4] [0–4s] Medium, 60mm, handheld at desk height: @char_kid tears the roti slowly, chews without looking up, one slow blink. Real speed.
    [4–7s] Close-up, 85mm, slow push-in: he looks at the half-eaten roti in his hand, shoulders drop a fraction, one long breath out. Nothing else. Real speed.
    [7–10s] Wide from the doorway, 35mm: he stands, picks up @prop_tiffin-box, and walks out into the hard sunlight. SLOW MOTION 120fps ONLY here; every other beat is real speed.
[5] Lens & motion: 60mm f/2.8 mediums and close-ups, 85mm face, 35mm wide. Slow motion ONLY on beat 3. Operator on foot: breathing sway, late reframes, focus that searches before it lands.
[6] CAMERA & LOOK (LOCKED): Shot on Sony FX30, Super 35, 4K 24fps, 1/50. Main lens 60mm f/2.8, plus 35mm and 85mm. Fully handheld, no gimbal, no drone: visible shake, breathing sway, autofocus hunting. Natural daylight only, 5200K, Standard Rec.709 ungraded, slightly crushed blacks, sensor grain. Matte surfaces, no bloom, no glow. Looks like real footage from an Indian village shoot.
[7] Photographic realism: unretouched skin, pores, no smoothing. Distinctly Indian village classroom — not a film set. 16:9. No on-screen text.
AVOID: performed sadness, big expressions, extra students, cloned faces, morphing hands, glossy skin, bloom, teal-orange, whole-clip slow motion.
```

**The lesson in one line:** every symptom above was already written in the broken prompt — the fix is finding that line, not adding adjectives.
