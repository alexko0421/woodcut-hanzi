---
name: woodcut-hanzi
description: 木刻字 — retro Chinese lettering that looks cut from an old woodblock, set large on plain coloured paper with a line or two of verse. Drawn by code, so every character is correct. Use when asked for 「木刻字」「複古中文字」「復古字體」「woodcut-hanzi」, or a poem, saying or title set as a quiet retro Chinese poster, cover or wallpaper. macOS only.
---

# 木刻字 woodcut-hanzi

Look at the pictures in `references/` before you start and match them.

The characters are the picture. Never add an illustration, a border, a paper texture, a gradient or a shadow. Why: the calm comes from one paper, one ink and the empty lower half.

## 1. Choose the words

- **Title**: 1 to 4 characters, or a couplet. It must be worth reading large.
- **Lines**: one or two, from the user or a real verse the title comes from. Never write imitation poetry to fill the space. Quote a verse exactly; look it up if you are not sure of every character.
- **Source**: author, a full-width space, title. Empty for the user's own words.
- **English**: at most 22 letters, capitals, plain. Only with `across` and `hang`.
- **script**: `tc` or `sc`, as the user wrote it. Never mix the two.

## 2. Pick the layout

| Layout | Title | Lines |
|---|---|---|
| `across` | 1 to 4 in a row | centred underneath |
| `hang` | 1 to 3 in a row | upright, hanging below, first line on the right |
| `down` | 1 to 4 in a column | first line on the left and high, second on the right and low |
| `pair` | a couplet of two equal halves, 2 to 5 characters each, written `知人者智，自知者明` | upright, left of the title: what the couplet means, in plain words |

## 3. Paper and age

Papers: `night` (default), `sand`, `sage`, `moon`, `lotus`. Each has its own ink; `ink="black"` for the heaviest look.

`age=0` is a clean print, `1` rubs a little ink off, `2` rubs off more. Only the ink ages; the paper stays one flat colour.

## 4. Draw it

```python
import sys
sys.path.insert(0, "<this skill's folder>/scripts")
from poster import make
make("out.png", layout="pair", title="知人者智，自知者明", age=1,
     lines=["看懂別人，是聰明", "看懂自己，是清醒"], source="老子　道德經　第三十三章")
```

It writes a 2160 × 2880 PNG. It refuses, and says why, when the font lacks a character or a line is too long. Fix the words, never the check.

## 5. Look at it

Open the PNG at full size and read every character. If wear or a cut makes one hard to read, change `seed`.
