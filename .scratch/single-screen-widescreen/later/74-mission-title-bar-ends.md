# 74: The mission title bar stops short, ending in darker boxes

**What to build:** When a mission starts, its title is shown on a grey-green bar across the middle of the screen. On the Deck the bar stops about 25 pixels short of each edge, and each end is a darker slate-grey square instead of the bar. Make the bar run to both edges of the view, as the action name bar (ticket 37) and the announcement panels (ticket 39) do, the title still centred.

**Blocked by:** None. Reported by the user while playing (2026-12-12; screenshot of 2026-12-10).

**Status:** ready-for-agent

- [ ] The bar from edge to edge on Deck and 16:9, the title centred, no darker boxes; 4:3 unchanged
- [ ] Its opening and closing animation checked frame by frame
- [ ] Tickets 37 and 39's bars unchanged
- [ ] Checked in melonDS
- [ ] Before-and-after pictures for the user (`scripts/review_page.py`, `#t74`)

Where (Game Mode, 1280x800, build 33c8d9a, the same as HEAD):

- `shots/deck/20261210153656_1.jpg`: a town interior at night, the mission title shown. The bar is y 370-430. From x 52 to 1225 it is grey-green, with a dark navy line along its top and bottom edges. At x 25-52 and 1225-1255 a darker slate-blue square fills the bar's height (y 372-428), with no edge lines; beyond x 25 and 1255 the scene shows. The title is centred (x 495-790).
- The user's report: "the gray banner doesn't span the entire screen and ends in these weird darker gray boxes".

## Leads

- Tickets 37 and 39 widened other bars to the edges: read how, and whether this bar is the same kind (layout object, 2D background layer or 3D quads). The slate squares may be the game's own end pieces, pulled to the edge of a 4:3-wide layout, or the 4:3 picture's edge with the mod's fill.
- No savestate. A mission start comes after accepting a quest at a pub and going to its place; `docs/test-saves.md` and `states/` (`p_story*`, `states/late/`) may hold one close to it.
