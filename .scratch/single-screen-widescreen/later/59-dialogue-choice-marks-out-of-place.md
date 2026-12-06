# 59: Dialogue choice: the cursor is missing and two stray marks sit on the text

**What to build:** When a speech bubble asks the player to pick between options (a question line, then two option lines), the choice's cursor and marks must sit where the unmodified game puts them: beside the selected option. In the mod they land on the text instead, and no cursor points at the selected option.

**Blocked by:** None. Found by the user while playing (2026-12-05, 23:52).

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-06), on the Deck (HEAD e476dd2, sha1 d400d6b1; save backed up as `.sav.bak-t59`), waiting for the user's look. Preview: http://localhost:8765/review/#t59 (pictures in `preview/t59/`)

- [x] The cursor and marks of a dialogue choice at the game's own place relative to the option lines, on Deck and 16:9; 4:3 unchanged
- [x] Checked with the cursor on each option (the marks follow the selection)
- [ ] Checked with the bubble on the left (this shot: done) and on the right (portrait on the right, as in `shots/deck/20261205235215_1.jpg`: not checked, no choice found there; same code, the slide's sign is the only difference)
- [x] The Yes/No boxes that share the drawer (ticket 33's bazaar and shop confirmations) unchanged

Where: `shots/deck/20261205235252_1.jpg` (Game Mode, 1280x800). Portrait bottom left, bubble x about 150-635, y 612-780. Three text lines: the question at y about 630-660, starting x 195; the two options at y 680-710 (selected, orange) and 730-760, both starting x 232.

- An orange glowing dot, about 30x30, at x 355-385, y 625-655: on top of the question line's text, about 160 px right of its start.
- A dark blue square, about 20x20, at x 367-387, y 680-700: on top of the selected option's text, about 135 px right of its start.
- Nothing to the left of the selected option (x 195-232), where a cursor would point at it.

The two marks sit in almost the same column (x about 355-387), one text line apart. The text itself is drawn right.

Where in the game: a clan trial at the pub, after picking a title; the judge's explanation ends with this choice (`shots/deck/20261205235215_1.jpg` is the same scene 37 seconds earlier). No savestate was made. Any story or trial dialogue with a choice should show it.

## Leads

- `choice_marks_draw` (0x0204EBE0, `docs/symbols.tsv`) draws a Yes/No box's marks and cursor at its text lines' stored x/y (`text_line_y_of`, 0x0204CD80); ticket 33 met it for the window drawers. Check first whether the bubble's choice goes through it, and which x/y it reads here.
- Ticket 55 (smaller portraits, 7/8) and ticket 43 (speech bubbles) changed how the bubble and its text are placed and scaled. If the text lines are moved or scaled at draw time while the marks are drawn from stored 4:3 coordinates (or through another matrix), the marks end up at another place than the lines. The offsets seen here (marks about 135-160 px right of the lines' start, and about on the lines' own y) are the first thing to explain.
- Compare with the unmodified game (`rom/ffta2.nds`) at the same moment to see what the marks are (cursor, selection marks) and where they belong.
- The Deck's build at the time was after ticket 53's send (HEAD 92118c3 or later, with ticket 55's 7/8 portraits). Check on HEAD first that the fault is still there.
- A test state is needed: none of `states/` stops on a dialogue choice. `docs/test-saves.md` explains how states are made; the Deck's in-game save (`saves/deck/`, back it up from the Deck first) is at this point of the game.

## Findings (2026-12-06)

- The bubble's choice does go through `choice_marks_draw` (0x0204EBE0): `window_draw_speech` calls it when the window's state (+0x288) is 7, with the choice record at window +0x318. It places each mark at its option line's stored x - 12, y + 4.
- The two marks are the choice's own: the orange dot is the cursor, on the selected option; the dark blue square marks each other option. The game draws both left of the option lines.
- Cause: the mod slides a bubble to the screen's edge (here 55 px left and 18 px down on the Deck) and moves its text lines only as each is drawn (`text_line_x`), so the stored positions the marks are read from stay the 4:3 ones. The marks came out 55 px right of and 18 px above their place: 192 and 63 screen pixels, the offsets measured in the shot (one text line up, so the selected option's dot sat on the question line and the other option's square on the selected line). Ticket 33 had fixed the same for the bazaar's Yes/Cancel box, for y only and in the bazaar only.
- Fix (`window_draw_with`, `src/hook.c`): for a speech bubble's draw, the stored x and y of the lines inside the bubble are moved with it and put back afterwards, as for the bazaar's box. The marks are drawn inside the bubble's 7/8 zoom (ticket 55), as its lines are, so they shrink about the same anchor. No new patch site or game address.

## Test state

`states/deck/d_choice.dst`: the trial's choice, second option selected (the game's default); Up selects the first. Made from the Deck's in-game save as copied on 2026-12-05 18:21 (`saves/deck/One Screen ... (patched).sav`; no fresh pull was needed), with `play.py` on a Deck-preset build:

1. Cold boot, load: `i<save>,w1500,DOWN,w30,A,w180,A,w120,UP,w20,A,w400,w200,A,w120,UP,w20,A,w600,w300,A,w300,A,w300,w600,B,w90` (world map, Targ Wood region).
2. `RIGHT12,w60,UP12,w60,A14,w200` and four `A14,w150`, then `RIGHT12,w60,A14,w200` and eleven `A8,w150`: Wood Village's pub, through its first explanation of clan trials, to the first trial's detail.
3. `A8,w100,UP8,w30,A8,w200,A8,w200,w200,B8,w200,w200,B8,w200,w200`: accept it, leave the pub.
4. `LEFT12,w60,LEFT12,w60,A14,w300,w300,A14,w300,w300`: by the highroad to Camoa (the trial's destination, page 4 of its detail).
5. `LEFT12,w60,A14,w300`, then 45 `A8,w150`: Camoa's arrival scene and the hints after it.
6. `LEFT12,w60,A14,w300`, then 15 `A8,w150`: the red mark left of the town is the trial; the title list, the judge's talk, the choice.

A clan trial is a quest: accepted in a pub, played at its destination. In `saves/late.sav` the first trial's destination is Baptiste Hill.

## Checks

- Deck (`build/t59.nds`) and 16:9 (`build/t59_16x9.nds`), `solo.py` on the state with each option selected: cursor and square left of the option lines, as in the 4:3 picture. Before (HEAD) on the same state shows the shot's fault exactly.
- 4:3 (`build/t59_4x3.nds`): both screens identical, pixel for pixel, to the Deck build with widescreen off (`PLAIN=1`), both selections.
- Bazaar's Yes/Cancel box (`states/late/l_bz_ask.dst`, `l_bazaar_ask.dst`, cursor on each answer): identical before and after. The shop's boxes are not speech bubbles and the bazaar's condition is unchanged.
- `vram_guard.py` on the state with both selections: silent. Europe and Japan build.
- Not checked: a choice in a bubble on the right (none found); a real melonDS capture (no melonDS state at a choice).
