# 57: Clan summary shown on the world map

**What to build:** On the world map the info screen shows the clan summary: the date, the clan's Gil and CP, the four clan talents with their levels, and the clan's counts (members, dispatched, areas controlled, quests accepted and completed). In the mod it is only seen on a tap of SELECT, as an overlay that covers the map (ticket 10, kind C; ticket 14). Show it on the gameplay screen itself while the player is on the world map, both on a region's map and on the map of Ivalice when travelling between regions, in a layout that reads logically and does not clutter the map.

**Blocked by:** None. Asked for by the user (2026-12-06). **Layout previews first**, the user decides; build only the chosen one.

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-06), on the Deck (HEAD e4e201a, sha1 0a7d9afd; save backed up as `.sav.bak-t57`), waiting for the user's look. Preview: http://localhost:8765/t57/ (`preview/t57/`, layout 5 is the built line)

- [x] List of everything the info screen shows on the world map, with when each item changes (see "What the info screen holds")
- [x] Two or three layout previews at Deck size for the user, each on a region's map and on the map of Ivalice, with the largest values (late save) and the smallest (early save)
- [x] The user has chosen a layout (2), and what is always shown against what stays behind SELECT
- [x] Built for Deck and 16:9, on a region's map and on the map of Ivalice; the values follow the game (the date after a move, Gil after a purchase)
- [ ] Decided with the user what the 4:3 preset does (it has no side areas): the same layout if it fits, or unchanged
- [x] Nothing covers the game panels (region name, Main Menu button, place name and description box, the Quest Report of ticket 47) or the place the cursor is on
- [x] Gone as soon as the world map is left (town menu, Main Menu, a battle, a story scene), with no stale piece left behind
- [x] `vram_guard.py` silent on the world map states; `solo_menus.sh` otherwise unchanged
- [ ] The SELECT overlay on the world map: kept, or dropped if everything is now on screen (the user's choice)

## What the info screen holds on the world map

Seen in `docs/pictures/catalogue/world-map-sheet.png` (early save) and `map-of-ivalice.png` (late save). Check the list against the game before designing; there may be states not seen yet.

| Item | Changes | Largest seen |
| --- | --- | --- |
| Date (day and month) | every move between places | |
| A line under the date counting the days to the auction's end | daily, and only shown at times | late save only |
| Gil | shops, quests | 8 digits |
| CP | quests | 4 digits |
| Four clan talents, each an icon, a level and a bar | after quests and trials | level 99, full bar |
| Clan name and emblem | never | |
| A row of six marks under the clan name (meaning not known) | not known | |
| Clan members, dispatched | recruiting, dispatch quests | |
| Areas controlled | auctions | 19 |
| Quests accepted (out of 15), quests completed | the pub, quests | |

The date is the item that matters while travelling: each move costs days, and quests and the auction run on days. That argues for the date (and the auction line when present) being the most visible item, Gil and CP next, the talents and counts last.

## Leads on the layout

- **Room on a region's map** (`shots/t55/walk_on/worldmap.png`, `late_worldmap.png`): at Deck size the region sits in the middle and the frame holds flat brown on both sides, about 55 game pixels of side area each side plus what the region leaves free. The game panels take the top left corner (region name and weather), the top right (Main Menu button) and the bottom middle (place name and description). The top edge between the two corners and both sides down to the description box are free.
- **Room on the map of Ivalice** (`docs/pictures/catalogue/map-of-ivalice.png`): the map fills the whole screen (ADR 0018) and the cursor travels across all of it, so anything placed there hides map. The description box is at the bottom, the Main Menu button top right. A layout that works here likely works on a region's map, not the other way round.
- **Layouts worth previewing:**
  1. One line along the top, between the region name and the Main Menu button: date, Gil, CP (and the auction line when present). Talents and counts stay behind SELECT.
  2. The top line as in 1, plus the four talents as a narrow column of icon and level (no names, no bars) down one side.
  3. Two columns in the side areas, counts on the left and talents with Gil and CP on the right, the date along the top. Everything shown; the fullest, and the one most at risk of clutter on the map of Ivalice.
- The game's own look for these items (the green date ribbon, the tan talents panel) is at info screen size, 256 wide. Shown whole it covers the map as the overlay does now, so the previews need the items taken apart and set again, not the screen scaled down.
- Mock the previews by pasting pieces of an info screen capture onto a `solo.py` picture (`scripts/preview_saves.py` renders both screens), before any hook code.

## Leads on the build

- States: `states/s_worldmap.dst` (region map, early), `states/late/late.dst` and `l_camoa.dst` (late), `states/m_ivalice.ml1` (melonDS, map of Ivalice). `solo_menus.sh` already walks `worldmap`, `worldmap_ov` and `ivalice`.
- Two known ways to get info screen content onto the gameplay screen: copy the text the game already rendered for the info screen (the banner, ADR 0002), or redraw the info screen into a borrowed texture (the overlay, ADRs 0005 and 0013). The banner's texture memory is shared with the battle heap (ADR 0008): check what is free on the world map before reusing it, and add any new range to `borrowed_vram[]`.
- The map of Ivalice already has the mod's art in texture memory (`src/map_art.c`); ticket 36 found that writing there at the wrong moment corrupted the region map's textures. Watch for the same.
- The values themselves (date, Gil, CP, talent levels) are not in `docs/symbols.tsv` yet. Reading them from RAM and drawing the mod's own digits is the alternative to copying rendered text; pin the addresses down with a write watch while a move advances the date, and add them to `symbols.tsv` and `regions.tsv`.
- Room: about 6 KB of code and 2 KB of variables are free in the blob (ticket 56). A copy of the game's rendered pieces costs less code than a new renderer with its own glyphs.
- "Clan summary" is ticket 10's word for this info screen content. If the feature is built, add it to `GLOSSARY.md`, and record the chosen layout as an ADR.

## Layout previews (2026-12-06)

`preview/t57/index.html`, made by `build/t57/mock.py`: pieces of the info screen (captured from `s_worldmap`, `late/l_worldmap`, `late/l_ivalice` into `shots/t57-clan/`; `shots/t57/` belongs to another session) pasted onto the solo pictures of the same states, at the view's 366x228 and enlarged to 1280x800. Pictures only; no hook code yet. Three scenes (region map early and late, map of Ivalice late), five layouts flipped in place:

0. Now.
1. Top line: date, CP, Gil in white outlined text (as the region name is), right-aligned against the Main Menu button; the auction line under the date.
2. As 1, with the talents as a 2x2 of icon and level in the corner right of the description box, which is free on both maps.
3. As 1, with the talents in a column under the Main Menu button.
4. Everything: the game's counts panel at the left (labels and numbers closed up, 121 wide) and its talents panel with CP and Gil at the right (105 wide).

Measured for them (info screen pixels): date text 40..112 x 163..174; auction line 54..178 x 178..188; CP digits and icon 203..251 x 142..152; Gil 176..251 x 156..165; talent icon with its level 160..180, 24 apart from y 39; talent name and bar 180..250.

Seen while making them:
- **The top line is full with the largest values.** Between the region name and the Main Menu button there are about 225 pixels; 8-digit Gil, 4-digit CP and the date take 215. A longer month name or a longer region name would touch. The build must give way somewhere (drop the date to a second line, or shorten the gap); the 16:9 preset has 18 pixels more.
- CP and Gil are dark ink on the tan panel in the game. Over the map they need recolouring (white with an outline in the mock) or a plate under them.
- In layout 4 the two panels leave the region itself clear on Targ Wood but cover a third of the map of Ivalice, places and quest marks included.
- The corner in layout 2 is 48 pixels wide: the four icons fit with 2 pixels to spare, nothing else does.

## Built (2026-12-06): layout 2, the clan line

ADR 0023 has the design; `GLOSSARY.md` has **clan summary** and **clan line**. In `src/hook.c`: the block "the clan line on the world map" (`clan_scene`, `clan_frame`, `clan_draw`), the key colours in `ov_row`, the button test in `layout_obj_begin`. One new game address, `vram_areas` (0x0212F12C; `symbols.tsv`, `regions.tsv`). No new patch site.

**How the info screen is built on the world map** (`scripts/sublayers.py`): BG0 is one picture with the labels, the talent icons, the CP and Gil marks and the auction's words drawn into it; BG1 is text alone (clan name, date, the auction's number); every number and the talents' levels and bars are sprites. So the date is a clean cut, and the rest needs the sheet's background colours left clear.

**When it shows:** widescreen, the Main Menu button drawn in the last 4 frames (a root object at the top right, 72 wide or more; the menus' B button in the same corner is half that and first fooled the test, showing the line in Config), the info screen's BG0 is the clan summary's (register 0x0006 and the sum 0x31A65A61 of the tile under the Gil mark; the same in Europe), no overlay up, and the game's free lists leave the texture and palette memory alone.

**Memory:** found by `build/t57/areas.py` (the game's areas and free lists; kept out of git with the other probes in `build/t57/`). `texzero.py` first looked for texture memory that is zero: there is next to none on the world map, but area 1's free top is 110 KB of stale bytes the game no longer owns.

**Top line when full:** right-aligned, so the date moves left as Gil and CP grow. If its left end would pass x 60 it drops to a second line, right-aligned. Not seen in any state (the late save, with the largest numbers, leaves it at x 73 on the Deck).

## Checks (final build, `build/t57/final.nds`; base = HEAD bff8e25 built in `build/t57/wt`)

- Deck (`solo.py`): region map early and late, map of Ivalice: `preview/t57/*_5.png`. Hidden in the Main Menu, the town menu, Config and the System Menu; SELECT's overlay as before, the line back after it; the date and the auction's days follow a move into a region (`shots/t57-clan/b2/sheet.png`, `b3/sheet.png`).
- melonDS (`melon_state.py states/m_ivalice.ml1`): `preview/t57/melon_ivalice.png`, the same as the DeSmuME picture.
- 16:9 (region and Ivalice), Europe (Deck preset), 4:3 unchanged: `shots/t57-clan/b4/sheet.png`.
- `vram_guard.py`, four walks (menus, town and pub, SELECT, moves; six areas of the map of Ivalice and into a region; a quest into its battle): no draw of the mod's from bytes the game changed, no game draw from the mod's bytes. It does report the game's own writes after the mod has let go: GAME-WRITE OVPL when a region is entered or the pub opened (the game claims that palette memory; the line goes for half a second), GAME-WRITE CLAN once when a battle begins. See ADR 0023. (Before the fix for it, stale palette entries the line no longer used were reported as MOD-DRAW after such a claim: the line now writes all 256 entries when it starts again.)
- **Found on the way, not this ticket's:** on the base build too, the Camoa walk reports GAME-DRAW MAPA (the pub draws from 0x26000 while the map art's bytes are still there, 26 frames) and GAME-WRITE MAPA. Ticket 36's memory; needs its own ticket.
- Cost: the game draws 1198 frames in 1200 on the map of Ivalice against 1199 on the base (one frame, when the line starts). After the first pass nothing is written until a piece changes (`build/t57/pace.py`: 0 writes in 500 frames, colours steady at 124 to 136).
- `solo_menus.sh`, base against final: 74 of 103 identical. The world map ones differ by the line (`quest`, and `worldmap` only in animation: it is captured 10 frames in, before the line's first pass). Battle and unit menu captures differ in units' poses and backdrop noise (timing, as in ticket 47). The first walk's clan menus (`clan`, `quests`, `report`, `loot`, `priv`, `laws`) came out as other menus: one frame of timing makes its 4-frame presses miss on the world map. Walked again with 12-frame presses on both builds, those six are identical to the pixel.
- `test_modpatch.py` all passed; `check_no_game_bytes.py` clean on the changed files.
- Blob: 28524 of 32768 bytes (was 26684), variables 25004 + 5768 of 32768.

## Left for the user

- The 4:3 preset: unchanged for now (no room for the line beside the button). Say if it should get something.
- SELECT's overlay on the world map: kept (the clan's name and counts are only there).
- `docs/catalogue.md` and the README's world map pictures predate the line; `scripts/readme_pictures.py` remakes them at the next publish.
- The corner icons stay when the description box is away (while the unit walks): they stand alone there for a moment.
