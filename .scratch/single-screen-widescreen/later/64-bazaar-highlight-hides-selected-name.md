# 64: Bazaar: the highlight bar hides the selected recipe's name

**What to build:** In the bazaar's recipe list (the crafting list), the orange bar that marks the selected row is drawn over the selected recipe's name, so its name can't be read. In the unmodified game the selected row's name shows on the bar. Make the name show.

**Blocked by:** None. Found by the user while playing (2026-12-06, 14:46).

**Status:** in progress (2026-12-06)

- [ ] The selected recipe's name readable on the bar on Deck and 16:9, with the cursor on the first, a middle and the last row; 4:3 unchanged
- [ ] Ticket 33's requirement rows and the Yes/Cancel box unchanged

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
