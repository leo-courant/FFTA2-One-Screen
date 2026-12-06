# 60: Battle: a thin vertical line through the target's panel

**What to build:** When a unit is the target of an attack or ability, the target's unit panel (bottom right, red) shows a one-pixel bright vertical line running from the panel's top edge to its bottom, through the HP and MP rows. The actor's panel (bottom left, blue) has none. The user reports it is always there on the target's panel. Remove it.

**Blocked by:** None. Found by the user while playing (2026-12-06, 15:01).

**Status:** done, approved by the user (2026-12-06); on the Deck (HEAD a7cf56f, sha1 2b0e9124). Was: built (2026-12-06), waiting for the user's look. Previews: http://localhost:8766/review/#t60 (`preview/review/`, from `scripts/review_page.py`; pictures in `preview/t60/`)

- [x] No line on the target's panel at Deck size in melonDS, on Deck and 16:9; 4:3 unchanged (byte-identical build)
- [ ] Checked with several targets (a monster and a human unit) and with the panel on each side if the game swaps them: a human target in melonDS; the monster's card (wolf) was not zoomed (see below), so it is untouched; an enemy's turn not seen
- [x] The actor's panel and ticket 45's Law Bonus panel unchanged

Where: `shots/deck/20261206150143_1.jpg` (Game Mode, 1280x800, the Deck's build was ticket 59's, sha1 d400d6b1). A guest uses an ability on a tomato monster; the action name bar is up and the hit chance shown.

- The target's panel spans about x 900-1280, y 650-790. The line is at x 968, y 649-789: a pale, almost white column one screen pixel wide, the full height of the panel, about 68 px right of the panel's left end. It cuts the panel's top-left mark and the HP and MP labels' right edge.
- The portrait above the panel has a second line (ticket 61).
- The actor's panel (x 0-380, y 630-790) is clean.

## Leads

- Ticket 45 removed the same kind of line beside the judge on the Law Bonus panel: the near end of a mirrored layout piece's texture range was shifted half a texel, so melonDS at Deck size sampled the texel next to the art. The target's panel looks like the actor's panel mirrored (its slanted end is on the left), so the mirrored-piece path of `layout_piece_draw` (`layout_hflip_u_near` 0x020b0828 and the sites beside it in `docs/symbols.tsv`) is the first place to look. Ticket 43 (hairline in speech bubbles, the projection's rounding) is the other known cause of lines like this.
- The test emulator may not show it (ticket 45's line only showed in melonDS at Deck size). Battle states: `states/m_battle1.ml1` for `scripts/melon_state.py`; `docs/test-saves.md` lists DeSmuME states with a targeted unit.
- No savestate was made. The Deck's in-game save as of 2026-12-06 15:27 is in `saves/deck/` (`... (patched) 20261206.sav`): the party is at this battle's area.

## Findings (2026-12-06)

**What the line is:** a gap between two pieces of the card, through which the ground shows (its colour is the sand behind the card; the card's "-" mark and text, drawn later, cover it). Not the mirrored texture range of ticket 45: the target card's end piece is mirrored but its near end is already fixed, and its other pieces are not mirrored.

The card's background is two layout pieces: the band, a 2-texel strip of the art stretched 103 wide (the body), and the end with the slant, 25 wide. On the target's card the end is at x 2 and the band at x 27; on the actor's, the band at x -2 and the end at x 101. Since ticket 55 the card is drawn at 7/8 through its object matrix, and the 3D hardware cuts each piece's translate under that scale to a whole pixel (`(x * 3584) >> 12`), while sizes scale exactly. Target: the end covers 1 .. 22.875, the band starts at 23: 1/8 game pixel open. Actor: the band ends at 88.125, the end starts at 88: 1/8 overlap, so it never shows. In melonDS at 8x the 1/8 pixel (0.09 DS pixel after the wide squeeze) is one internal pixel or less, so whether a column of the screen falls in it depends on where the card lands to a fraction of a pixel: the line comes and goes with the card's position. In the test battle (`states/m_battle2.ml1`) the target's card shows no line where it lands on the Deck preset, and shows it when the card is moved 1 px left (where the user's card was: line at x 965 there, 968 on the Deck), or 4, 6 or 8 px right; on the 16:9 preset it shows where the card lands (x 1475 of 1920). The test builds moved the zoom's anchor (`ZOOM_TEST_DX`, in a copy of the source only).

**Fix (`layout_piece`, `src/hook.c`):** while a battle info card is zoomed (`card_zoom`, set where `rect_zoom` picks the card), a piece stretched sideways (texture range less than half its width: the band) is drawn one pixel wider on each side (x - 1, width + 2). It is the same in every column, so nothing moves; the end piece, drawn after it, lies over the overlap. Only on the wide presets with the zoom on: the 4:3 build is byte-identical to the one before.

**The card's gauge** (found on the way): the slanted band of the end piece is a gauge, filled from the bottom to the unit's byte +0xC in percent (`battle_card_update` 0x020DD6F8 through `unit_stat` 0x020B5278, stat 0x35; both now in `docs/symbols.tsv`). The test battle's units have it at 0; `POKE=02129bd0=0a,02129c60=0a` (Luso and Alulis in `m_battle2.ml1`) or `02129ab0=..` (the wolf) fills it for a capture. It plays no part in the line.

**Seen on the way, not fixed (for a ticket if wanted):** a target card with the D-pad hint above it (the arrows to change targets, e.g. Cure on the wolf in `m_battle2.ml1` in melonDS) is not zoomed: the hint makes its box reach y 133, and cards are zoomed from y 140 down. The card is then drawn at full size while the actor's is at 7/8.

**Checks:**
- melonDS 8x, Deck 1280x800, from `states/m_battle2.ml1` (`Down:0.5 x:1 x:1 Up:0.7 x:1.5`, Attack on Luso, gauge poked to 10%): with the card at the four places where the line showed, the line is gone and nothing else in either card changed (only that one column differs). At the usual place, before and after are identical in both cards.
- 16:9 at 1920x1080 (the rig's 8x): the line is gone; only that column differs in the cards.
- Wolf (a monster) as target with Cure: its card is not zoomed (above), so the fix does not touch it; before and after identical in both cards. Human target: Luso, above. Not seen: an enemy's turn, where the enemy's card is the actor's (the fix does not depend on the side: it acts on any stretched piece of a zoomed card).
- `solo_menus.sh` (Deck), before against after, 103 screens (`shots/t60/walk_before`, `walk_after`): 98 identical. `forecast` and `bq3`: the test emulator shows the same gap (one DS pixel wide there, at x 965..969 of 1280, through the target's card), gone after; nothing else in them changed. `equip_list`, `jobs_ov` (the pointer's bob) and `fitting_list` (units walking): animation timing, outside battle, where the change cannot act. `lawbonus` identical.
- 4:3 build byte-identical to HEAD's. Europe and Japan build. Blob 28684 of 32768 on the Deck preset (+104 bytes). `test_modpatch.py` all passed.
- Test builds and captures: `build/t60/`, `shots/t60/` (`dx*` with the anchor moved, `fix*` the same with the fix).
