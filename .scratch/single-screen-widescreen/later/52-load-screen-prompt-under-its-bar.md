# 52: Load screen's prompt sits under its bar

**What to build:** On the load screen (title → Load) the one-line prompt belongs inside the red bar at the top, but the mod draws it below the bar, and the bar stays empty. Put it back in its bar. Check the save screen too, which likely shares the layout.

**Blocked by:** None. Found by the user while playing (2026-12-05).

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-05), on the Deck (HEAD 6f5c5fc, which also holds tickets 48 and 54; sha1 b89d14d2; save backed up as `.sav.bak-t52`), waiting for the user's look. Preview: http://localhost:8765/t52/ (`preview/t52/`)

- [x] The prompt inside its bar on the load screen, Deck and 16:9; 4:3 unchanged
- [x] The save screen (and the copy/delete prompts, if any) checked the same way: the save screen had the same fault and is fixed; the title's Load has no copy or delete prompt

Where: `shots/deck/20261205174559_1.jpg` (Game Mode, 1280x800): bar x 15-1265, y 20-82; the prompt at y about 100-135, centred.

## Leads

- Same kind of fault as ticket 46 (quest list's top bar) and 49 (results screen's empty red bar): the bar was stretched or moved by the panel rules and its text, drawn as a separate piece, followed another rectangle (`text_line_x`, ticket 50's review round). Compare with the unmodified game (`rom/ffta2.nds`) at the same moment.
- `states/t_title.dst` reaches it with Down, A.

## Findings and fix (2026-12-05)

**Cause:** the load screen's backdrop is one root layout object the size of the 4:3 picture (0..256 x 0..192): two background pieces and the red bar (3x3 pieces, 4..253 x 5..25). `layout_piece` treats it as a screen-sized frame (ticket 06) and sends each piece to its screen edge, so the bar goes up by `edge_py` and is stretched across. The prompt is not a text line (`text_line_stub` is never called here) but a **label** of that object, drawn by FUN_0204d344 / `glyphs_draw` with the object's matrix at the label's own x, y (shorts at +4, +6; here 85, 7). A label follows an object the mod moves, through the matrix, but a frame is not moved, only its pieces are. So the label stayed at its 4:3 place. The save screen (System, Save) is the same object with the same fault.

**Fix:** `layout_piece` notes how far down the pieces it pushed to the top edge reach in the frame being drawn (`frame_up`, cleared at each object). A new hook where the game reads a label's y for the draw (`label_y_site`, 0x0204D4A4, `ldrsh r1, [r9, #6]`; Europe 0x0204D4AC) takes `edge_py` off when the label's middle lies above that line (`label_y`). Wide presets only (`patch.py` places the hook with ticket 34's). Entry table slot +92.

**Blob room:** the fix costs 100 bytes and the Deck blob had 120 left; ticket 48's change, uncommitted in the same `src/hook.c`, needs about as much, and the two together overflowed by 100 bytes. `ov_step`, `ov_row` and `layer_draw` are now Thumb (`SMALL`), as other functions were made before: On top of ticket 48 as committed (Deck blob full, 32768 of 32768, ticket 56): Deck 32596 of 32768 with this fix, USA and Europe; 16:9 31884; 4:3 22672. Ticket 56 still stands (172 bytes free).

**Built in a worktree** (`build/t52/wt`) because ticket 48's session was editing `src/hook.c` in the main tree at the same time. Test state: `build/t52/title.dst` (cold boot with `saves/worldmap.sav`, `play.py - OUT isaves/worldmap.sav,w1500`; A opens the load screen. `states/t_title.dst` has no save, so its Load does nothing). A state made on another build needs `STATE_ROM=` that build.

**Checks:**
- `solo.py`, load screen: Deck, 16:9 and Europe (Deck) show the prompt centred in the bar; 4:3 identical to HEAD to the pixel.
- `solo_menus.sh` on Deck, HEAD vs fix, 98 captures each: `save` changed (wanted: its prompt is in the bar). 14 others differ only in animation phase (units' walk frames and the sky behind the battle; the pulse of one icon), as tickets 46 and 49 saw; no panel, label or text moved. 4:3 (`RAW=1`): 97 of 98 identical, `itemlist` differs in the selected tab icon's pulse (224 pixels).
- Rebased on ticket 48's commit and rebuilt: the load screen identical to the build before the rebase; `states/t_name.dst` and `t_clanname.dst` (ticket 48) identical to master's build.
- `test_modpatch.py` all passed; `check_no_game_bytes.py` passed on the patcher.

Not checked: melonDS; a frame other than these two with a label on a piece pushed to the bottom edge (no rule for it: none was seen in the walks).
