# 62: World map: the main character doesn't stand in the middle of his area

**What to build:** On the world map, the main character's figure should stand where the unmodified game puts it on the area he is in. The user sees it off the area's middle after moving from one area to another, "offset by a certain amount". Find whether the mod moves it, and if so put it back.

**Blocked by:** None. Found by the user while playing (2026-12-06, 14:51-14:52).

**Status:** done, approved by the user (2026-12-06); on the Deck (HEAD badcfd8, sha1 512f0d32). Was: built (2026-12-06), waiting for the user's look. Preview: http://localhost:8766/review/#t62 (`preview/t62/`)

- [x] Compared with the unmodified game (4:3, `PLAIN=1` or `rom/ffta2.nds`) at the same moment: the figure at the same place relative to its area
- [x] Checked after a move between two areas, on Deck and 16:9; 4:3 unchanged
- [x] The area markers (the quest balloon, the cursor) checked the same way, as they may share the cause

Where (Game Mode, 1280x800, the Deck's build ticket 59's):

- `shots/deck/20261206145127_1.jpg`, before the move: the figure's shadow at about x 655, y 432, on the top edge of the lower area (Targ Wood, drawn about x 570-755, y 425-540, middle about x 660, y 480). About 48 px above the middle, and touching the next area up.
- `shots/deck/20261206145211_1.jpg`, after the move (one day later): the shadow at about x 495, y 345, at the top of the upper area (Camoa, drawn about x 360-635, y 310-450, middle about x 495, y 380). About 35 px above the middle. The quest balloon stands at the same spot, partly over the figure.
- In both the figure is about where expected left to right and too high. The Deck view is the 366x228 view enlarged 3.5x, so 35-48 screen pixels are about 10-14 DS pixels.

## Leads

- First check the unmodified game: the game may put the figure at a fixed point of each area that is not its middle. If the 4:3 picture matches the mod's, close this as the game's own look and tell the user.
- If it differs: an offset that is the same in y on both areas points at a sprite or marker drawn by the mod's world-map code with a y adjustment meant for another layer (the clan line on the world map, ticket 57, or the Main Menu button's handling in `src/hook.c` near "the world map's Main Menu button"), or at a widescreen centring that adds the view's extra height to one layer and not the other.
- Test states on the world map: `states/s_worldmap.dst` (standing on Wood Village), `states/late/l_worldmap.dst`. `solo.py` draws only 3D: check first whether the world map's figure is a 3D sprite (ticket 57's notes on the world map's sprites, `src/hook.c` "Animated sprites (units, map markers, the world map's weather icon)").
- Ticket 63 (the zoom between the world map and an area) is on the same screens.

## Findings (2026-12-06)

- **The mod moved the map, not the figure.** On the map of Ivalice the map's layout object is the screen's *ground* (ticket 18: a root object bigger than the 4:3 screen). Where the ground's own edge shows inside the wide view, `layout_obj_begin` slides it out to the view's edge. Around Camoa and Targ Wood the map ends 3 pixels below the 4:3 picture (ground box -152..316 x -153..195 in `states/late/l_ivalice.dst`), so on the Deck (18 extra rows below) it was slid 15 pixels down, and the highlighted area with it. What the game places on the map without a layout object stayed: the clan's figure, the quest balloons and the area cursor (animated sprites, `sprite_fix`) and the place name (a text line, `text_line_x`). Here they sat 15 game pixels (about 52 Deck pixels) above their areas; the user saw 10 to 14 (the slide depends on how near the map's bottom the view is). At areas near the map's left side the ground also slides sideways (8 pixels on the Deck, 17 on 16:9), and they stayed behind sideways too. The region maps are not affected: their ground (the brown table) is never slid.
- Ticket 24 had tried sliding the map on purpose and dropped it for this reason; the ground rule (ticket 18, made for the Quest Report board) still slid it whenever its edge showed. The map art (ADR 0018) covers the sides but only 4 texels below the picture, so the slide is still what keeps the bottom covered: kept, and the rest follows it.
- **Fix** (`src/hook.c`): `on_ground(x, y)` gives the ground when the mod slid it and the point lies on it (this frame's ground, or last frame's for the 30 Hz map, and none once no ground has been drawn for 3 frames: `ground_frame`). `sprite_fix` applies its move to a sprite that lies on no listed panel (a sprite on a moved top panel moves with that panel as before; one on any other listed panel stays as before). `text_line_x` applies it to a line on no listed panel. No new game address, patch site or video memory.

## Checks (2026-12-06)

- Same moment against the unmodified game (`PLAIN=1`), every element matched by image offset against the 4:3 picture's middle: before, the map at one offset and the figure 15 pixels higher; after, the map, figure, balloons, cursor and place name all at the same offset as the game's. Late save on the map of Ivalice, 8 stops cycling the areas with R (Camoa, then the next seven) and a move up to Camoa (A, 20 and 40 frames in): Deck and 16:9 all match the game after (left-side areas: both ways); an area where the map is not slid is unchanged.
- melonDS (`melon_state.py states/m_ivalice.ml1`, Deck): the same fix.
- Japan (`states/jp/late/l_ivalice.dst`): matches its unmodified game. Europe builds. 4:3 build: the same walk is identical to the pixel before and after.
- `solo_menus.sh`, before against after: 101 of 103 identical; `late_ivalice` is the fix; `fitting_list` differs only in animation phase (the category arrows' bounce and the unit behind the list are each identical to a frame of the before build a few frames apart: timing, as in ticket 57).
- Previews (http://localhost:8766/review/#t62): Deck before/after on Targ Wood with the cursor on Camoa, right after the move to Camoa, an area on the left side; melonDS; 16:9; the unmodified game beside the fix.
