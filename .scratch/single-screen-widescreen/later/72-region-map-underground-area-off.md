# 72: Region map: the underground region's map is off, and the date runs into the menu button

**What to build:** On one region map (the underground region the user named in their report; its area map is one orange raised piece: three round places down its left side, a pale plaza in the middle joined to them by roads, an X marker top left and an exit arrow top right), the user finds the map "off". Find what differs from the unmodified game on that region and put it right. On the same screen the clan line's date (ticket 57) is drawn over the orange menu button top right: keep them apart.

**Blocked by:** None. Reported by the user while playing (2026-12-12; screenshots of 2026-12-07, -08 and -10).

**Status:** done, approved by the user (2026-12-12). Was: built (2026-12-12), waiting for the user's look. Preview: http://localhost:8766/review/#t72 (`preview/t72/`)

- [x] Compared with the unmodified game (4:3, `PLAIN=1`) on this region: the area's picture, its backdrop, the figure and the markers as the game has them relative to each other, on Deck and 16:9; 4:3 unchanged
- [x] The date and the menu button both readable when both are up; the map of Ivalice's clan line (tickets 57, 70) unchanged
- [x] Checked in melonDS
- [x] Before-and-after pictures for the user (`scripts/review_page.py`, `#t72`)

Where (Game Mode, 1280x800, build 33c8d9a, the same as HEAD: sha1 2e74877b checked on 2026-12-12):

- `shots/deck/20261207205739_1.jpg`: the region map, no box up. Region name top left (x 215-485, y 70-105) beside the emblem. The area's map spans about x 375-890, y 140-500, so its middle is near x 630, y 310; the right part of the view (x 780-1280) shows the faded map of Ivalice. The clan line's CP and Gil at x 685-990, y 25-55; its second line (the date, x 750-990, y 75-105) lies under the orange menu button (x 825-1140, y 55-115), both unreadable.
- `shots/deck/20261208221224_1.jpg`: the same, with the place box up (name tab y 505-545, text box x 200-1100, y 545-735); the same overlap.
- `shots/deck/20261210154013_1.jpg`: the same region, the cursor on the exit arrow; the menu button shows and the clan line does not.
- The user's in-game save of 2026-12-10 is in `saves/deck/deck-2026-12-10.sav` (game data, not in git); no savestate was sent.

## Leads

- What "off" means is not said. Measure the picture against the unmodified game first: the region's picture is centred on 128,74 (ticket 69's findings), which on the Deck is near x 630, y 320 (4:3 part at 55,18), roughly where it is here. So look also at what else could differ: the picture's size or crop (its right end near x 890 looks cut straight), the backdrop (the faded map of Ivalice and ticket 63's edge art behind a region's map; whether the game shows something else behind this region), the sprites (X, arrow, figure). Ask the dispatcher if nothing differs.
- Ticket 69 checked the 13 regions reachable with R from the late save's map of Ivalice; check whether this region was among them. Ticket 63/69's state `build/t63/cap/ruins.dst`; `states/late/l_ivalice.dst`, `states/m_ivalice.ml1`; `docs/test-saves.md` for making a state from the user's save.
- The date: ticket 70 drops it to the second line under Gil when the region name is long. The menu button seems to come up with the cursor on some markers, and the second line then lies under it. Ticket 57 / ADR 0023 for where the line may go.

## Findings (2026-12-12)

**What was off: the corners, not the area.** The area's picture, the figure, the X and the arrows are where the unmodified game puts them (the game's 4:3 picture pasted at the Deck's 4:3 part, 55,18, matches them to the pixel; the user's screenshot against the test emulator differs by about one game pixel up, the emulators' rounding, and the faded map of Ivalice behind matches). What differs from every other region: on the underground region the region's emblem (the globe), the region's name, the menu button and the place box stayed at their 4:3 places instead of going to the view's edges. So the globe hung whole in the view below the top-left corner, the name sat beside it, the button sat in the view at 4:3's top right (x 825-1140, y 55-115 on the Deck) right where the clan line's date goes, and the place box stopped short of the bottom. The 2026-12-10 screenshot (the figure on the mountain road, the arrow seen at the spot it left) is the game's own, as is the clan line missing there (the info screen does not show the clan sheet then; ticket 57's line copies it).

**Cause.** Behind a region's map the game draws the map of Ivalice at twice its size (ticket 63). On this region, its box in its own pixels is 17..485 x -168..180 (USA and Europe; Japan 20..488 x -163..185): from the left like the name entry's panel (5..251 x -37..169, ticket 48), which `layout_obj_begin` knows by its top above -16, left past 2 and bottom between 160 and 190. Taken for it, every object after it in the frame was kept at its 4:3 place (the name entry's things must stay centred). Of the 11 regions R reaches on the late save only this one has such a box (traced: the menu button slid 55,-18 on all others, 0,0 on this one at HEAD).

**Fix** (`src/hook.c`, the name entry's test in `layout_obj_begin`): the name entry's panel must also end inside the 4:3 picture across (x1 under 256) and not be zoomed (scale 1). No new game address, patch site or video memory.

**The date and the button.** With the button back in the corner, the clan line works as on the other regions (ticket 70): with the user's values (112 CP, 4570 Gil) the date fits beside the name on the top line; with the late save's (9999 CP, 99999999 Gil) it takes the second line under Gil, the auction's days under it. Seen on the way, not changed: on that late save the auction line (third line, y 125-155 on the Deck) is drawn over the top of the area's upper-right exit arrow; the user's save has no auction line.

## Checks (2026-12-12)

- States (game-derived, not in git): `build/t72/uw.dst`, the user's save of 2026-12-10 loaded from the title (it stands in the neighbouring mountain region) and walked to the underground region by the mountain road; `build/t72/gal.dst`, the late save (`states/late/l_ivalice.dst`, R six times, A); `build/t72/reg/r0..12.dst`, every region R reaches on the late save.
- Trace of each root object's box and slide on all 11 regions of the late save, HEAD against the fix: only the underground region changes (button 0,0 -> 55,-18); the others are slid at both. Europe and Japan (their R6, the underground region): the same fault at HEAD, fixed.
- Deck, the user's save and the late save: the emblem, name, button and place box at the edges; the area, figure and markers identical to HEAD's (only the old button's edge differs in the area's rows). The neighbouring mountain region and the map of Ivalice with the underground region picked (its clan line, tickets 57 and 70): identical to HEAD to the pixel.
- 16:9: the same fix. 4:3 build: identical to HEAD's on both underground-region states, cursor on and off the area (4:3 never slides; the ROM differs in bytes only).
- melonDS (`melon_state.py states/m_ivalice.ml1`, R six times, A; Deck): HEAD shows the user's fault, the fix the corners at the edges.
- `solo_menus.sh` (Deck), HEAD against the fix: 93 of 109 identical; the 16 others are the animation phase that follows where the code sits (battle walks, the cursor's bounce in the lists, the shop's bar icons), as in tickets 63 and 69; layouts identical.
- `test_modpatch.py` passes; built for USA (Deck, 16:9, 4:3), Europe and Japan.
- Previews: http://localhost:8766/review/#t72 (the user's save before and after, beside the game's own 4:3 picture, cursor off the area, melonDS late save, 16:9, The neighbouring mountain region and the map of Ivalice unchanged).

**For the user to look at:** the underground region's region map (enter it from the map of Ivalice, or by the road from the neighbouring mountain region): the globe and the name in the top-left corner, the menu button in the top-right corner, the date beside the name, the place box down at the bottom edge, as on the other regions.
