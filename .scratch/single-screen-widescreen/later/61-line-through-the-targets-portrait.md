# 61: Battle: a thin vertical line through the target's portrait

**What to build:** In the same moment as ticket 60, the target's portrait (the tomato monster's, drawn above the target's panel, bottom right) shows a one-pixel pale vertical line through the portrait. The actor's portrait (bottom left) has none. Remove it.

**Blocked by:** None. (Was 60; ticket 60's agent found the cause is not the same: after 60's fix the line still shows in melonDS on the wolf's portrait, whose card is not zoomed. See ticket 60's notes.)

**Status:** done, approved by the user (2026-12-06); on the Deck (HEAD badcfd8, sha1 512f0d32). Was: built (2026-12-06), waiting for the user's look. Previews: http://localhost:8766/review/#t61

- [x] No line through the target's portrait at Deck size in melonDS, on Deck and 16:9; 4:3: the plain game has the same fault, so the fix is there too (as ticket 45), the same at 1x
- [x] Checked on at least two targets' portraits (a monster's and a human unit's): the wolf and Luso; the user's tomato is in no test save
- [x] Portraits in speech bubbles (ticket 43, 55) unchanged (a speaker on the right is mirrored: the same to the eye, within a pixel)

Where: `shots/deck/20261206150143_1.jpg` (as ticket 60). The portrait spans about x 1100-1280, y 565-790 and runs past the screen's right edge.

- The line is at x 1131-1132, y about 617-766: pale, one or two screen pixels wide, through the portrait's upper half, the open mouth and down over the panel's level row. About 164 px right of ticket 60's line.
- The actor's portrait (x 0-200, y 515-790) is clean.

## Leads

- Ticket 55 made the portraits 7/8 size; a scaled portrait is drawn in pieces, and a piece's edge landing between texels gives this kind of line. The target's portrait is probably drawn mirrored (ticket 45's half-texel near end, as in ticket 60).
- Measure where the line falls in the portrait's own pieces (its distance from the portrait's left edge in DS pixels) to tell a piece seam from a texture edge. `scripts/gxtrace.py` + `gx_report.py` give each polygon's call site and coordinates.

## Findings (2026-12-06)

**What the line is:** ticket 45's fault, in the portrait's own draw. `portrait_tile_draw` (0x020A42D0) draws a mirrored portrait (the target's in battle, a speaker on the right of a bubble) with each tile's u range shifted half a texel back at both ends (`subne r5, sb, #0x800` and `subne sb, r4, #0x800` at 0x020A439C/0x020A43A0): u runs from u0+w-1/2 at the tile's left edge to u0-1/2 at its right. At the DS's resolution each pixel still takes the right texel. melonDS at 8x takes 8 samples per DS pixel, and the last 4 before a tile's right edge fall in u0-1/2..u0: the texture column just beyond the tile's art. Where that column is the art of the tile next to it on screen, nothing shows; where it is not, a one-pixel line runs down the tile's full height. Not the 7/8 zoom (ticket 55): the wolf's card, which is not zoomed, has the line, and the actor's portrait (not mirrored, u0..u0+w) never does. The user's tomato is not in a test save; the wolf as Cure's target in `m_battle2.ml1` shows the line in the same way (through its snout, x 1110 of 1280).

**Fix (`patch.py`, two instruction words, every preset):** the near end is not shifted (`#0`, as ticket 45) and the far end only 1/16 texel (`#0x100`, the least the 12.4 texcoord holds). A first try changed only the near end, as ticket 45 did: the line went, but each tile then held w-1/2 texels over w pixels, so at 8x the first column of every tile was drawn half wide (slivers of 1-2 screen pixels in the portrait's columns, `shots/t61/wolf_nearonly.png`). With the far end at 1/16 every DS pixel shows one texel at 1x and when upscaled, as an unmirrored portrait does. Addresses in `docs/symbols.tsv` (`portrait_hflip_u_near`, `_far`) and `docs/regions.tsv` (Europe +8, Japan 0x020A2DEC/F0). No code in the blob.

**4:3:** the plain game has the same mirrored ranges, so the fix is on the 4:3 preset too (as ticket 45). At the DS's resolution nothing changes (below); in melonDS at a raised resolution a mirrored portrait moves half a DS pixel to where 1x draws it.

**Checks:**
- melonDS 8x, Deck 1280x800, `shots/t60/wolf_after.ml1` (Cure on the wolf, a monster; its card full size): line there before, gone after; the portrait otherwise the same picture (changes are within a pixel: each art column now on the DS pixel grid). Columns measured along the rows of the portrait: no 1-2 px slivers after.
- Luso as Attack's target (a human unit, `m_battle2.ml1`, `Down:0.5 x:1 x:1 Up:0.7 x:1.5`), Deck, 16:9 at 1920x1080 and 4:3: no line before or after (his tiles' neighbouring columns match); portrait the same to the eye.
- Speech bubble with the speaker on the right (`m_story.ml1`, mirrored portrait, zoomed 7/8): the same to the eye; the only changed pixels are inside the portrait, and fewer irregular column widths after.
- Test emulator at the DS's resolution (`solo_menus.sh`, `RAW=1`, 4:3 build): 103 of 103 screens identical before and after, the battle cards (target, forecast) and the pub's, shop's and story bubbles included.
- Test emulator, Deck build (`solo_menus.sh`, `shots/t61/walk_before`, `walk_after`): 94 of 103 identical. The 9 others (`forecast`, `bq3`, `bq17`, `bq21`, `pub`, `late_pubmenu`, `shopmenu`, `late_shop`, `late_auction`) differ only inside a mirrored portrait drawn at 7/8 (a target card, a bubble's speaker on the right): at the DS's resolution a scaled portrait drops columns, and it now drops a neighbouring one in places. Same picture to the eye; no line, no gap.
- Europe and Japan build (each put checks the game's own word there). `test_modpatch.py` all passed; `check_no_game_bytes.py` passes on the Deck mod description.
- Builds: `build/t61/` (`before_*` = HEAD, `after_*`); captures `shots/t61/`.

Previews: http://localhost:8766/review/#t61 (pictures in `preview/t61/`).
