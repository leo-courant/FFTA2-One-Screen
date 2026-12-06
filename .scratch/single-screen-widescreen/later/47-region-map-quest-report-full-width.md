# 47: Region map with the quest report doesn't fill the width

**What to build:** On a region's map with the Quest Report box up, the frame and the map backdrop do not stretch across the wide screen: the frame's border sits in from the left and right edges and the area is a flat dark brown. Make it fill the screen like the world map does (ticket 04, 05).

**Blocked by:** None. Found by the user while playing (2026-12-05).

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-05), on the Deck (HEAD fe8fbfb, sha1 a415ad44; save backed up as `.sav.bak-t47`), waiting for the user's look. Preview: `shots/t47/` (see "Checks")

- [x] Region map fills the width on Deck and 16:9, with and without the quest report; 4:3 unchanged
- [x] The Quest Report runs edge to edge as in the original, also while it slides in

## Findings (2026-12-05)

**The map and its frame were already right.** Without the Quest Report, the region map's frame matches the original at both screens' edges, pixel for pixel: 4 pixels of gold, a 2-pixel dark line, then the flat dark brown (the original's backdrop is that flat brown too). The frame border "at x about 15 and 1265" in the Deck shot is those 4 game pixels at 3.5x. What did not fill the width was the **Quest Report panel**: in the original it runs from the screen's left edge (the portrait cut off by it) to 4 pixels short of the right edge, with the map frame's gold beyond. The mod left it at its 4:3 place, a box floating in the middle with the map frame showing on both sides.

**The panel:** one root layout object, -1..252 x 99..190 (`layout_slots`, read with a probe). Its pieces: three background strips at x -1, 245 wide, each stretching one texel column; the right border (x 244, 8 wide) with two ornaments beside it (x 239); the wing emblem (186..250, 102..190) and its two swirls along the bottom (167, 205; y 182); the title row (Q icon, the title, the line beside it, all ending above y 126). The portrait (drawn by FUN_020a42d0, 32x256 tiles) and the two text lines (`glyphs_draw`) are not its pieces but follow it as things inside a moved panel do. No rule placed it: not as wide as the picture (`full` needs 254), not on one side.

**Fix** (`src/hook.c`, `report_panel`): a root at the bottom 250..254 wide whose left end is at or past the left edge and whose right end is at most 253 slides to the real left edge (`layout_obj_begin`). In `layout_piece` its background strips are lengthened by both side areas, and the right end (pieces ending in the last 16 pixels, or reaching below the title row) moves right by both side areas. The panel then runs from the screen's left edge to 4 pixels short of the right one, as in the original. Known by its size, not by its place, because it slides in from the left: the wide panel slides in with it. No new game address, no patch site.

**Not done:** on the panel's first frame (the first of its slide), the mod has not yet seen its pieces, so for that one frame it is drawn at the 4:3 width, mostly off the left edge. The next frame is wide.

## Checks

- State `build/t47/qrep_pre.dst`: from `states/s_battle2.dst`, battle won (`p0212D7F6=810`, ticket 40), Down, Down, A, then 62 x (A, 100 frames); one more A, about 100 frames, and the panel slides in. (In ticket 49's walk the panel comes at the 64th press; the results window follows the next A.)
- Deck (`solo.py`): `shots/t47/exp/x2.png` (at rest), `shots/t47/slide_grid2.png` (the slide, frame by frame). Right end: the panel's dark edge, then the gold frame for the last 14 screen pixels, as the original's 4 game pixels.
- 16:9: `shots/t47/s169/q.png`, the same layout.
- 4:3: identical to the pixel to the original (`PLAIN=1`) at the slide, just after, and at rest.
- melonDS (`melon_state.py` from `states/m_battle2.ml1`, `POKE=0212D7F6=810`, `Down:0.5 Down:0.5 x:1`, then A every 0.5 s; the panel is up after the 68th A, the results window after the 69th): `shots/t47/melon/end_q68.png`, the same as the DeSmuME picture.
- `solo_menus.sh` (Deck), before vs after: 94 of 97 identical; `abil_mage`, `abil_mage_list` and `privpick` differ only in units' poses (timing). A first version, known by its width alone, also caught the clan menu's Quest Report (`report`): its quest window is as wide (-1..253) but from y 120, with borders at both ends, and came apart. The height condition (top 96..104, bottom 186..192) leaves it identical.
- `solo_menus.sh` gains `questreport` (the walk to `questresults`, captured after the 65th press; `questresults` unchanged).
- Committed without ticket 46's uncommitted change in `layout_piece` (still in the working tree, its session gone): the fix does not depend on it, and that build alone was checked (the Quest Report, the clan report and the world map identical; the quest list's tab bar and the results window's message bar differ by 46's change only).
- `test_modpatch.py` all passed (no change to `patch.py` or the patch sites).

Where: `shots/deck/20261205002542_1.jpg`: frame border at x about 15 and 1265.

## Leads

- Tickets 04 (map continues into the side areas), 05 (backdrop) and 12 (still pictures) widened the world map and backdrops; this screen may be a separate layer they did not reach.
