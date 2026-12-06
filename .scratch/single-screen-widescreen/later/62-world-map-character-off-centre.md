# 62: World map: the main character doesn't stand in the middle of his area

**What to build:** On the world map, the main character's figure should stand where the unmodified game puts it on the area he is in. The user sees it off the area's middle after moving from one area to another, "offset by a certain amount". Find whether the mod moves it, and if so put it back.

**Blocked by:** None. Found by the user while playing (2026-12-06, 14:51-14:52).

**Status:** ready-for-agent

- [ ] Compared with the unmodified game (4:3, `PLAIN=1` or `rom/ffta2.nds`) at the same moment: the figure at the same place relative to its area
- [ ] Checked after a move between two areas, on Deck and 16:9; 4:3 unchanged
- [ ] The area markers (the quest balloon, the cursor) checked the same way, as they may share the cause

Where (Game Mode, 1280x800, the Deck's build ticket 59's):

- `shots/deck/20261206145127_1.jpg`, before the move: the figure's shadow at about x 655, y 432, on the top edge of the lower area (Targ Wood, drawn about x 570-755, y 425-540, middle about x 660, y 480). About 48 px above the middle, and touching the next area up.
- `shots/deck/20261206145211_1.jpg`, after the move (one day later): the shadow at about x 495, y 345, at the top of the upper area (Camoa, drawn about x 360-635, y 310-450, middle about x 495, y 380). About 35 px above the middle. The quest balloon stands at the same spot, partly over the figure.
- In both the figure is about where expected left to right and too high. The Deck view is the 366x228 view enlarged 3.5x, so 35-48 screen pixels are about 10-14 DS pixels.

## Leads

- First check the unmodified game: the game may put the figure at a fixed point of each area that is not its middle. If the 4:3 picture matches the mod's, close this as the game's own look and tell the user.
- If it differs: an offset that is the same in y on both areas points at a sprite or marker drawn by the mod's world-map code with a y adjustment meant for another layer (the clan line on the world map, ticket 57, or the Main Menu button's handling in `src/hook.c` near "the world map's Main Menu button"), or at a widescreen centring that adds the view's extra height to one layer and not the other.
- Test states on the world map: `states/s_worldmap.dst` (standing on Wood Village), `states/late/l_worldmap.dst`. `solo.py` draws only 3D: check first whether the world map's figure is a 3D sprite (ticket 57's notes on the world map's sprites, `src/hook.c` "Animated sprites (units, map markers, the world map's weather icon)").
- Ticket 63 (the zoom between the world map and an area) is on the same screens.
