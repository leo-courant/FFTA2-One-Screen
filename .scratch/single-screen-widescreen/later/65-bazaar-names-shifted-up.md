# 65: Bazaar: recipe names shifted up, the last row has none

**What to build:** In the bazaar's recipe list, the user sees the names shifted upwards: there is a name or title above the first recipe row, and the last row has no name. Each row should show its own recipe's name, level with its icon, as in the unmodified game.

**Blocked by:** 64 (probably the same cause: check this list first after ticket 64's fix, and close this one with it if every row shows its own name).

**Status:** ready-for-agent

- [ ] Every row shows its own name, level with its icon, on Deck and 16:9, compared with the unmodified game on the same list; 4:3 unchanged
- [ ] Checked after scrolling the list down and back up

Where: `shots/deck/20261206144659_1.jpg` (as ticket 64).

- Above the first row, at y about 80 (x 325-490), a line of text sits where no row is: it may be the list's own category title (it is between the panel's header and the first row) or a recipe's name moved one row up. Compare with the 4:3 game to tell which.
- The fifth (last) row, y about 367, has its check box and icon and no name.
- The first, third and fourth rows show names level with their icons; the second is under the bar (ticket 64).
- If the names are one row up, the hidden text on the bar would be the third recipe's name and the fifth recipe's name would be on the fourth row; the icons all look alike, so the picture alone can't settle it.

## Leads

- See ticket 64's leads (ticket 59's change to `window_draw_with`, ticket 33's bazaar case, the bazaar test states).
- One row is 56 screen pixels, 16 DS pixels: an offset of one row height in a text line's stored y would do this, while a few pixels would give only ticket 64.
