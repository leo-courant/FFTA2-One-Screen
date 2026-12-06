# 63: World map: the zoom in and out of an area glitches

**What to build:** When the player goes from the world map into an area's own map and back (and when moving from area to area), the game zooms in on the area and back out. On the Deck the user sees the picture glitch during these zooms. The zoom should run as smoothly as in the unmodified game.

**Blocked by:** None. Found by the user while playing (2026-12-06, around 14:52).

**Status:** in progress (2026-12-06)

- [ ] The fault seen and described: which frames, what goes wrong (a jump, a flash of the 4:3 layout, a wrong scale, missing edges)
- [ ] The zoom in and the zoom out smooth on Deck and 16:9, compared frame by frame with the unmodified game; 4:3 unchanged

Where: no picture catches the glitch itself (a screenshot is one frame). The two ends of the zoom:

- `shots/deck/20261206145211_1.jpg`: the world map, the figure on Camoa (ticket 62).
- `shots/deck/20261206145217_1.jpg`, six seconds later: Camoa's own map, zoomed in, the area's place drawn large in the middle; the neighbouring area's outline is seen faded at the lower right (about x 780-1160, y 370-590).

The user's words: the camera zooms in and out of the area, and the screen seems to glitch, in zoom-ins and zoom-outs.

## Leads

- Start by catching it: run the zoom in the test emulator from `states/s_worldmap.dst` (enter an area, leave it) and save every frame (`play.py` `s` steps every frame or two), at Deck preset and at 4:3 (`PLAIN=1`). Compare the two series. A melonDS look may be needed if the glitch is in 2D layers (`solo.py` draws only 3D).
- Likely suspects: the mod's widescreen handling of the map's backdrop and border (tickets 04, 05, 36, 47) switching on and off at a frame different from the zoom's start or end; the scale of the zoom applied to the 4:3 view and not to the side areas; ticket 57's clan line on the world map borrowing texture memory while the zoom's own textures load (run `scripts/vram_guard.py` on the zoom).
- Ask the user for a short screen recording from the Deck if the emulator run does not show it (Steam's recording, or several quick screenshots during the zoom).
