# 46: Quest list's top bar stops short of the screen edges

**What to build:** In the pub's quest list (Accepted / Dispatched tabs), the top bar with the tab names stops at the edges of the original 4:3 picture instead of running across the whole width. Make it reach the screen edges on the wide presets.

**Blocked by:** None. Found by the user while playing (2026-12-05).

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-05), on the Deck (HEAD a3db64d, sha1 92fd3a3a; save backed up as `.sav.bak-t46`), waiting for the user's look. Preview: http://localhost:8765/t46/ (`preview/t46/`)

- [x] The tab bar runs edge to edge on Deck and 16:9; 4:3 unchanged (identical to the pixel)
- [x] Other menus with the same bar checked (pub lists, clan menu lists)

Where: `shots/deck/20261205002750_1.jpg`: bar from x about 190 to 1095 of 1280; brown backdrop either side.

## Leads

- Ticket 37 (action name bar full width) and 39 (announcement bars to the edge) stretched similar bars; one of their rules may only need to cover this bar.

## Findings and fix (2026-12-05)

The change was written by an earlier session that ended before checking or committing it; it stayed uncommitted in `layout_piece` while tickets 47 and 49 were built (both note it). This session checked it and committed it as it was.

**Cause:** the tab bar is drawn as three pieces spanning -1..259 in game pixels, each stretching one texel column, in a layout object that is not screen-sized (so it is not a frame for ticket 06's rules). Nothing moved or stretched it, so it stopped at the 4:3 edges.

**Fix** (`src/hook.c`, `layout_piece`): a piece that runs past both 4:3 edges (x <= 0 and x + w >= 256) in an object that is not a frame, not moved (`e->moved`), not the auction and not a board bigger than the screen (`tree_big`) is stretched by `edge_px` on each side. The arrows and tab names on the bar stay where they are. `layout_piece` is now Thumb (`SMALL`): blob 32500 of 32768 bytes (32744 at HEAD). No game address, no patch site: the patcher and Europe need nothing new (the Europe build compiles: 32500 bytes).

**What it reaches** (`solo_menus.sh`, HEAD vs fix, 98 captures each): on Deck and 16:9 these now run to the screen edges, as each one runs past both edges of the DS screen in the original:
- the tab bars of the pub's current quests, the clan menu's quest list, the quest roster (New / Recent / Other), the loot list, the shop's Buy and Sell lists and the equipment list;
- the Token Emporium's title bar;
- the quest results window's message bar (ticket 49 noted it).

The other differences are units' walk frames in battle captures (abilities, privilege pick, unit info, fitting room, Status, the battle placements on 16:9): timing, as ticket 49 saw. Laws, rumours, privileges, the Quest Report, the trials list and the pub menu have no such bar and are unchanged. 4:3: 98 of 98 identical.

**Checks:** `test_modpatch.py` all passed. Not checked in melonDS: from `states/m_shopmenu.ml1` the rig's A presses did not arrive (twice; ticket 33 opened menus from that state with the same keys), probably because the rig's `xdotool keydown` goes to the window that has focus and another window had it. The solo.py captures are exact pictures of the mod's screen, so the bars are shown as they will draw.

**Not sent to the Deck:** it could not be reached over SSH (2026-12-05, about 19:00; asleep or off). The Deck build of this commit is `build/t46/fix-deck.nds` (sha1 92fd3a3a); it also holds tickets 47, 49 and 50 as committed. Send it as in `docs/playtesting.md` (in-game save, melonDS closed, back up the `.sav`).

**Sent to the Deck** (2026-12-05, later): rebuilt from a clean worktree of a3db64d (identical to `build/t46/fix-deck.nds`, sha1 92fd3a3a), replacing a415ad44 (fe8fbfb). melonDS was closed; the save (last written 18:20) backed up as `.sav.bak-t46`.
