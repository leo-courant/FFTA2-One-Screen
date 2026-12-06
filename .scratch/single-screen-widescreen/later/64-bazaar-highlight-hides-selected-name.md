# 64: Bazaar: the highlight bar hides the selected recipe's name

**What to build:** In the bazaar's recipe list (the crafting list), the orange bar that marks the selected row is drawn over the selected recipe's name, so its name can't be read. In the unmodified game the selected row's name shows on the bar. Make the name show.

**Blocked by:** None. Found by the user while playing (2026-12-06, 14:46).

**Status:** done, approved by the user (2026-12-06); on the Deck (HEAD b38fa82, sha1 50b3e4d0). Was: built (2026-12-06), waiting for the user's look. Preview: http://localhost:8766/review/#t64

- [x] The selected recipe's name readable on the bar on Deck and 16:9, with the cursor on the first, a middle and the last row; 4:3 unchanged
- [x] Ticket 33's requirement rows and the Yes/Cancel box unchanged

Where: `shots/deck/20261206144659_1.jpg` (Game Mode, 1280x800, the Deck's build ticket 59's). The list panel spans about x 205-1075, y 20-420; a title line at y about 80 ("category" line, x 325-490), then five rows 56 px apart, at y about 143, 199, 255, 311, 367, each with a check box at x 240 and an item icon at x 270-320.

- The bar is on the second row: y about 183-217, x 220-1000, the cursor dot at x 240.
- The name on that row is hidden: only the top two or three pixels of its letters show, just above the bar (y about 174-180, from x 325). So the name is drawn a few pixels high and the bar is drawn on top of it.
- The other rows' names sit level with their icons, except the last row (ticket 65).

## Leads

- Ticket 59 (2026-12-06) changed `window_draw_with` in `src/hook.c` to move the stored x and y of a window's text lines while it draws; it was meant for speech bubbles only and "the bazaar's condition is unchanged", but ticket 33's bazaar case is in the same function and moves stored y of lines in the bazaar. Check both: build HEAD and the commit before e476dd2, and look at the bazaar's list on each.
- Bazaar test states: `states/late/l_bz_list.dst`, `l_bz_list3.dst`, `l_bazaar_list.dst`, `l_bazaar_list3.dst` (tickets 33's notes say what each shows). Compare each with `PLAIN=1`.
- `bazaar_word` (0x0212EA88) is 5 from the recipe list until the bazaar is left.
- Ticket 65 (the names one row up, the last row empty) is probably the same fault; fix them together if so.

## Also seen in Change Jobs (2026-12-06, 19:21)

`shots/deck/20261206192126_1.jpg` and `20261206192132_1.jpg` (the Deck's build HEAD 4c3e019): Change Jobs' list (panel about x 495-1195, y 200-545; rows at y about 215, 270, 327, 383, 440, 497) shows the same fault as the bazaar's. The first job's name is drawn over the list's title (y about 215, over the title tab at x 510-580), every name is one row up, the highlighted row's name is hidden under the bar (only its first letter's top shows in the second shot), and the last row has no name. The fix must cover this list too: check whether the cause is the same `window_draw_with` change of ticket 59, and check the other list windows built the same way (Set Abilities, the shop's lists, the quest list) while you are there.

## Findings (2026-12-06)

**Not ticket 59.** The fault shows only once the list has scrolled a few rows (the test states sit at its top). With `PLAIN=1` on the Deck build it shows in DeSmuME too, while the unmodified game (`patch.py --display 4x3 --no-hooks`) and the 4:3 build are right. Bisected with `PLAIN=1` over the commits that changed `src/hook.c`: the commit before e476dd2 already has it; 2799f6e is clean, **82f1c67 (ticket 52)** brings it.

**Cause:** ticket 52's `label_y` (hook at 0x0204D4A4) moves a label up by `edge_py` when its y plus the origin of the object being drawn (`layout_cur->base_y`) is above `frame_up`, the lowest edge of the pieces `layout_piece` pushed to the top. A scrolled list's names are labels, not text lines: in the bazaar each is at y -1 under an object whose origin is 46 px above the picture (traced: label y -1, `base_y` -46, `frame_up` 0). So -1 + 6 - 46 < 0 held for every name, though nothing had been pushed up: every name went up 18 px (`edge_py`; `PLAIN=1` keeps the build's `edge_py`, hence the fault there too). That puts each name a row up, the first one over the list's top, the bar (drawn over the row above) on the selected row's name, and the last row empty. Ticket 65 is this fault.

**Fix:** `label_y` moves a label only when a piece of that object did go to the top edge (`frame_up` non-zero), which is the load and save screens' case it was made for.

**Checks**
- DeSmuME, `l_bz_list.dst` scrolled 9 rows, `PLAIN=1`: the list area identical to the unmodified game to the pixel (HEAD: 3698 pixels differ). 4:3 build: identical to the unmodified game.
- melonDS from `states/m_shopmenu.ml1` (`FPS=60`, ticket 33's steps to the list, Down x12, Up x2, Up x2), Deck and 16:9: every row shows its own name with the cursor on the last, a middle and the first row shown, the selected name on the bar; HEAD shows the fault in the same places.
- Change Jobs (`states/s_party.dst`, `solo.py`, scrolled to the end and two rows back up): the user's fault on HEAD (a name over the list's title tab, the bar's name hidden, the last row empty), each row right after the fix.
- `scripts/solo_menus.sh` HEAD against the fix: 98 of 103 identical to the pixel; `equip_list`, `jobs2`, `jobs_ov`, `setabil_clear` differ only in a unit's walking frame, `fitting_list` only in the tab arrows' bounce. `save` (ticket 52's prompt in its bar) identical.
- Ticket 33's screens (`l_bz_ask`, `l_bazaar_ask` with the Yes/Cancel box, `l_bz_two`, `l_bz_craft`, `l_bz_new`, `l_bz_clear`): identical before and after.
- Set Abilities, the shop's buy list, the quest list and the battle ability list: the test states' lists are too short to scroll (or did not scroll with the walk), so not seen; the fix applies to every label the same way, so a scrolled one there was hit the same way and is fixed the same way.

**For the user:** the bazaar's recipe list and Change Jobs, scrolled down past the fifth row and back up: each row's name on its own row, the selected one readable on the bar. Pictures: http://localhost:8766/review/#t64 (`preview/t64/`).
