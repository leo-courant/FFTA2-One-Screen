# 61: Battle: a thin vertical line through the target's portrait

**What to build:** In the same moment as ticket 60, the target's portrait (the tomato monster's, drawn above the target's panel, bottom right) shows a one-pixel pale vertical line through the portrait. The actor's portrait (bottom left) has none. Remove it.

**Blocked by:** None. (Was 60; ticket 60's agent found the cause is not the same: after 60's fix the line still shows in melonDS on the wolf's portrait, whose card is not zoomed. See ticket 60's notes.)

**Status:** ready-for-agent

- [ ] No line through the target's portrait at Deck size in melonDS, on Deck and 16:9; 4:3 unchanged
- [ ] Checked on at least two targets' portraits (a monster's and a human unit's)
- [ ] Portraits in speech bubbles (ticket 43, 55) unchanged

Where: `shots/deck/20261206150143_1.jpg` (as ticket 60). The portrait spans about x 1100-1280, y 565-790 and runs past the screen's right edge.

- The line is at x 1131-1132, y about 617-766: pale, one or two screen pixels wide, through the portrait's upper half, the open mouth and down over the panel's level row. About 164 px right of ticket 60's line.
- The actor's portrait (x 0-200, y 515-790) is clean.

## Leads

- Ticket 55 made the portraits 7/8 size; a scaled portrait is drawn in pieces, and a piece's edge landing between texels gives this kind of line. The target's portrait is probably drawn mirrored (ticket 45's half-texel near end, as in ticket 60).
- Measure where the line falls in the portrait's own pieces (its distance from the portrait's left edge in DS pixels) to tell a piece seam from a texture edge. `scripts/gxtrace.py` + `gx_report.py` give each polygon's call site and coordinates.
