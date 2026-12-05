# 48: Name entry screen laid out wrong

**What to build:** On the name entry screen (naming the clan), pieces are out of place on the wide screen. The user: the Delete and Done buttons belong inside the empty light-brown box right of the letters; the row of tabs at the top (A a / accented / 1 2 3) is displaced; the title line above them is displaced too. Put each back where the original layout has it relative to the panel.

**Blocked by:** None. Found by the user while playing (2026-12-05).

**Status:** ready-for-agent

- [ ] Delete and Done inside their box, tabs and title in their original places relative to the panel, on Deck and 16:9; 4:3 unchanged
- [ ] The other name entries (unit names) checked if reachable

Where: `shots/deck/20261205000155_1.jpg` (Desktop Mode, melonDS menu bar on top, so the picture is 1280x775 and squashed slightly). Ticket 10 put name entry in kind F, "nothing", so it was never looked at closely.

## Leads

- Ticket 06 (game panels sit at the screen edges) moves panels to the edges by rules in `layout_obj_begin`; Delete/Done at the right edge and the tabs at the left look like those rules catching pieces of this screen.
