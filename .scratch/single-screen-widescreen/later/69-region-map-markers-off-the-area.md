# 69: Region map: the figure, the cursor and the quest balloon stand off the area

**What to build:** Inside a region (the map of one area, after zooming in from the map of Ivalice), the user finds the layout "completely messed up": the main character's figure, the cursor marker and the quest balloon stand away from the area's map, over the empty backdrop, instead of on the area's places. Put every sprite of the region map where the unmodified game puts it relative to the area's map.

**Blocked by:** None. Found by the user while playing (2026-12-06, 19:23).

**Status:** ready-for-agent

- [ ] Compared with the unmodified game (4:3, `PLAIN=1`) on the same region map: the figure, the cursor, the quest balloons, the exit arrows and the X marks at the same places relative to the area's map, on Deck and 16:9; 4:3 unchanged
- [ ] Checked on at least two regions, with the cursor moved to several places, and after zooming in from the map of Ivalice and after moving between regions
- [ ] Checked on both the Deck's build (4c3e019) and HEAD: ticket 62 changed how sprites follow the map of Ivalice, which is drawn faded behind the region map
- [ ] Before-and-after pictures for the user (`scripts/review_page.py`, `#t69`)

Where (Game Mode, 1280x800). The user's melonDS was started at 19:01, so these are build HEAD 4c3e019 (sha1 21ae4ec1), without ticket 61's and 62's fixes; build badcfd8 was copied to the Deck at 19:18 but not loaded yet.

- `shots/deck/20261206192311_1.jpg`: a region map (the region's name top left). The area's map (an orange raised piece with five round places and their roads) is drawn about x 290-920, y 235-560, with two blue arrow markers (x 540, y 370 and x 850, y 360) and a red X (x 395, y 330) on and beside it. The figure, with the cursor marker over its head, stands at about x 790, y 140-240, above the map's upper right edge, on the backdrop. The place description box (name tab at y 590, text box x 200-1100, y 610-800) is up.
- `shots/deck/20261206192322_1.jpg`: the same region a moment later, box closed. The figure is at the same spot (x 790, y 160-240); the cursor marker has moved alone to about x 960, y 580-655, below the map's right end, on the backdrop.
- `shots/deck/20261206192346_1.jpg`: another region. The area's map is about x 130-800, y 125-410 (three round places in a row at y 195-275, a small dock piece at x 700-800, y 250-400). The figure stands at about x 425, y 180-260, between two places; the cursor marker is at about x 425, y 400-480, under the map, on the backdrop; the quest balloon is at about x 725, y 290, over the dock piece.
- `shots/deck/20261206192314_1.jpg`, between them: the map of Ivalice, for comparison (ticket 62's fault, fixed at HEAD).
- In all three the region map's backdrop shows the map of Ivalice faded, behind the area.

## Leads

- Ticket 62 (2026-12-06) found that the mod slides the map of Ivalice where its edge would show (ticket 18's rule for screen-filling objects) and that the sprites did not follow; its fix makes a sprite take the map's move while the map of Ivalice has been drawn in the last 3 frames. Its notes say the region maps never slide. Check that on these regions: the faded map of Ivalice behind the region map may still be drawn and slid, and with ticket 62's fix the region's sprites may now take its move as well. Compare 4c3e019, HEAD and `PLAIN=1`.
- The offsets differ from sprite to sprite (the figure above the map, the cursor below it), so the region's sprites may be placed from different origins (the figure from the area's place, the cursor from the selected place), or the area's map itself is moved and some sprites are not.
- Ticket 63 (the zoom between the map of Ivalice and a region) works on the same screens: read its notes first.
- Test states: `states/s_worldmap.dst` (enter an area from there), `states/late/l_worldmap.dst`. `solo.py` draws only 3D: check whether the region's map and its sprites are 3D or 2D, and use `scripts/melon_state.py` for a real look.

## From ticket 63

Ticket 63's captures (test emulator, Deck and 16:9, every frame against `PLAIN=1`; builds 3ddd0b7 and 63's fix) show one cause of this, for some regions only:

- **Far-west regions (the far-west ruins area under the globe; the far-west cave area the same way): the region's map was slid 55 game pixels right on the Deck, the figure and markers were not.** Behind a region's map the game still draws the map of Ivalice, at twice its size (layout object scale +0x64 = 2.0, `layout_obj_matrix` 0x020B2DC0 in `docs/symbols.tsv`). The mod judged it by its unscaled box, which there looks like a panel running off the view's right edge, so the panel rule in `layout_obj_begin` slid it right, and the region's picture (drawn on it) with it: a black band 55 wide at the left of the region map, and the figure, cursor and balloons 55 pixels left of their places. Also when standing on the region map, not only during the zoom. Ticket 63 fixes this (a scaled object gets no panel rule and follows no moved panel). Picture: `preview/t63/ruins_in_before.png` / `_after.png` (last two frames), http://localhost:8766/review/#t63.
- **Camoa and Targ Wood (middle of the map): no offset at 3ddd0b7 once the zoom has ended**; the figure, arrows and X marks stand where the game puts them (Deck and 16:9). 4:3 had the map and region 2 pixels low (also fixed by 63).
- So the user's regions, if not at the map's left edge, need another cause. Their build 4c3e019 predates ticket 62, which changed how sprites follow the map of Ivalice (`on_ground`); 63 does not change whether the map behind a region's map counts as the ground (it does not: judged by its own pixels), but it does now draw the map's edge art behind a region's map where the far west's edge comes into the view (`tree_big` from where the object shows).
- Test state made for 63: `build/t63/cap/ruins.dst` (standing on the Ruins' region map; game-derived, not in git). Made from `states/late/l_ivalice.dst` by moving to the Ruins and entering it (A).
