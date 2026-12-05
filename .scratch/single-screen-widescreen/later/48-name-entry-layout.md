# 48: Name entry screen laid out wrong

**What to build:** On the name entry screen (naming the clan), pieces are out of place on the wide screen. The user: the Delete and Done buttons belong inside the empty light-brown box right of the letters; the row of tabs at the top (A a / accented / 1 2 3) is displaced; the title line above them is displaced too. Put each back where the original layout has it relative to the panel.

**Blocked by:** None. Found by the user while playing (2026-12-05).

**Status:** done, approved by the user (2026-12-05). Pictures: `shots/t48/` (see "Checks")

- [x] Delete and Done inside their box, tabs and title in their original places relative to the panel, on Deck and 16:9; 4:3 unchanged
- [x] The other name entries checked: the hero's (opening) and the clan's (pub scene) are the same screen and both are right. No unit-name entry was found in reach of the test saves

Where: `shots/deck/20261205000155_1.jpg` (Desktop Mode, melonDS menu bar on top, so the picture is 1280x775 and squashed slightly). Ticket 10 put name entry in kind F, "nothing", so it was never looked at closely.

## Leads

- (confirmed, see Findings) Ticket 06 (game panels sit at the screen edges) moves panels to the edges by rules in `layout_obj_begin`; Delete/Done at the right edge and the tabs at the left look like those rules catching pieces of this screen.

## Findings (2026-12-05)

- The screen is 8 root objects. Its panel (box 5..251 x -37..169) matched no edge rule and stayed centred; the pieces on it were judged one by one: tabs (33..172 x 23..47) left and up, ornament (177..249 x -1..71) right and up, Delete / Done (197..243 x 79..139) right, name field (43..197 x 164..188) down. The title text followed the ornament's rectangle.
- With the "Proceed?" window open, the game draws the screen and the window on alternate frames, so last frame's rectangle list (`prev_rects`) holds only the window when the screen is drawn. A first fix that listed the panel as an unmoved rectangle worked until that window opened.

## Decisions

- Rule in `layout_obj_begin`: a root object with box left > 2, top < -16 and bottom 161..189 is the name entry's panel; it stamps `name_frame`, and every root object drawn after it in the same frame is left where the game put it (shift and dy 0). The panel is drawn first.
- The name field stays where the original has it too (overlapping the panel's lower edge), not pushed to the bottom of the Deck's taller view. Not asked for in the report; one line to undo (apply the rule to the shift only).

## Checks

- Deck: `shots/t48/a_main.png`, `a_tab2.png`, `a_confirm.png` (hero's), `clan.png` (clan's); before: `before.png`. 16:9: `16x9.png`. 4:3: `4x3.png`, identical to before.
- New state `states/t_name.dst` (in `docs/test-saves.md`); `states/t_clanname.dst` is the clan's, made by the `to_saves.sh` steps from `s_results.dst` up to "ends on clan name entry".
- Every walk of `scripts/solo_menus.sh` before and after (`shots/t48/reg_before`, `reg_after`, 98 pictures each): 12 differ, all by animation phase only (idle frames, cursor); no layout changed.

## Left open

- The blob is now exactly full (32768 of 32768 bytes on the Deck preset, USA and Europe). The next change to `hook.c` that adds code needs room made first: ticket 56.
- `patch.py --guard` does not build at HEAD, before this ticket too: `frame_no % 24` at hook.c:1722 needs a division routine the blob lacks, and the guard code is about 1.6 KB over the blob.
