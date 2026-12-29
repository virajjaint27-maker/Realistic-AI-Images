# Example 02 — Character sheet: Meera, tea-stall owner

**Teaches:** building L1 (The Library). A sheet prompt is the *one* place where you describe appearance in detail — because this picture becomes the model's memory. In prompts afterwards, you never describe her again; you tag `@char_meera-teastall` and spend your words on action.

**What to notice:** the exact guide layout (front / back / face close-up), flat even light (dramatic light would bake into every later shot), wear-not-dirt realism, unique marks that stop her merging with other people, and the save-name discipline.

## The sheet-generation prompt (filled in, ready to paste into an image model)

```
Create a character reference sheet of a 34-year-old Indian woman who runs a roadside tea stall, strong build, round face, dark hair tied back in a low bun with a loose strand at the temple, a small mole on her left cheek.
Clothes: a faded maroon cotton saree with a washed-out gold border, plain blouse, steel bangles on her right wrist, barefoot in rubber chappals.
LAYOUT: one image, three panels side by side, separated by thin white lines.
Panel 1: full body, FRONT view, standing straight, arms relaxed at the sides, feet visible.
Panel 2: full body, BACK view, same pose — the back of the saree pleats and the bun clearly visible.
Panel 3: large head-and-shoulders CLOSE-UP, facing the camera, neutral expression, eyes to the lens.
BACKGROUND: plain seamless light-grey studio backdrop. No props, no floor marks, no shadow on the wall.
LIGHT: soft, flat, even studio light from the front. No dramatic light, no colour gels.
REALISM: a real photograph. Unretouched skin with pores, dust on the feet, a faded, slightly stretched saree border, sun-dark skin.
RULES: same person, same clothes, same proportions in all three panels. Neutral expression in every panel. No text, no labels, no watermark. 3:2.
```

## Save, check, name

1. **Check before saving:** Is the face the same in all three panels? Is the back complete (bun, pleats)? Mole on the correct (left) side? Any extra props? Regenerate until yes.
2. **Save as an element** named exactly: `@char_meera-teastall`
3. **Use it forever after, by tag only:**

```
[2–5s] Medium, 60mm, handheld at her eye level: @char_meera-teastall pours tea without looking up; steam crosses the frame.
```

Appears exactly as in her sheet — her face, bangles and chappals are never re-described in a video prompt again.

## If Meera needs a second outfit (e.g. festival day)

Don't write "change her saree" in a video prompt. Make outfit B from this first sheet (same face/hair/build, new clothes only — prompt in `sheets-and-setup.md` §B), save it as `@char_meera-festival`, and write in the script which outfit is worn in which scene.
