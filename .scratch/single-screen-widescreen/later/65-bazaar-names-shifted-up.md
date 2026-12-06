# 65: Bazaar: recipe names shifted up, the last row has none

**What to build:** In the bazaar's recipe list, the user sees the names shifted upwards: there is a name or title above the first recipe row, and the last row has no name. Each row should show its own recipe's name, level with its icon, as in the unmodified game.

**Blocked by:** 64 (probably the same cause: check this list first after ticket 64's fix, and close this one with it if every row shows its own name).

**Status:** done, approved by the user (2026-12-06); on the Deck (HEAD b38fa82, sha1 50b3e4d0). Was: built (2026-12-06) with ticket 64, waiting for the user's look. Preview: http://localhost:8766/review/#t64

- [x] Every row shows its own name, level with its icon, on Deck and 16:9, compared with the unmodified game on the same list; 4:3 unchanged
- [x] Checked after scrolling the list down and back up

Where: `shots/deck/20261206144659_1.jpg` (as ticket 64).

- Above the first row, at y about 80 (x 325-490), a line of text sits where no row is: it may be the list's own category title (it is between the panel's header and the first row) or a recipe's name moved one row up. Compare with the 4:3 game to tell which.
- The fifth (last) row, y about 367, has its check box and icon and no name.
- The first, third and fourth rows show names level with their icons; the second is under the bar (ticket 64).
- If the names are one row up, the hidden text on the bar would be the third recipe's name and the fifth recipe's name would be on the fourth row; the icons all look alike, so the picture alone can't settle it.

## Leads

- See ticket 64's leads (ticket 59's change to `window_draw_with`, ticket 33's bazaar case, the bazaar test states).
- One row is 56 screen pixels, 16 DS pixels: an offset of one row height in a text line's stored y would do this, while a few pixels would give only ticket 64.

## Fixed with ticket 64 (2026-12-06)

The same fault: once the list has scrolled, every name was drawn 18 px up (ticket 52's `label_y` moved the list's labels with nothing pushed to the top), so each name sat a row up, the first over the list's top (the line at y about 80 is a recipe's name, not a title) and the last row empty. Ticket 64 has the cause, the fix and the checks: after it each row shows its own name in melonDS (Deck and 16:9) with the list scrolled down and back up, and with `PLAIN=1` the scrolled list is identical to the unmodified game.
