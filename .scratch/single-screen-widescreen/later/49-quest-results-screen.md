# 49: Quest results screen out of place

**What to build:** The results screen after a quest (title, Reward, Clan Points, Ability Points) is badly laid out on the wide screen. Seen: the red bar at the top is empty; in Clan Points, the first stat's "+1" box covers the row below with an empty pale area and the next icon is half hidden; pieces sit at odd places. Compare with the unmodified game at the same moment and put it right.

**Blocked by:** None. Found by the user while playing (2026-12-05): "completely out of whack".

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-05), on the Deck (HEAD c776456, sha1 88cca23f), waiting for the user's look. Preview: http://localhost:8765/t49/ (`preview/t49/`)

- [x] Results screen matches the original's layout on Deck and 16:9; 4:3 unchanged (identical to the pixel)
- [x] Checked through its animation: the slide-in frame by frame and the screen after it (on the quest tested, the points and boxes are already in place when the window has slid in; see below)

Where: `shots/deck/20261205000020_1.jpg` (Desktop Mode, 1280x775), after an early quest (the second after battle 1). Ticket 40 made a melonDS state of battle 1's results (banner work); it may reach this screen.

## Findings and fix (2026-12-05)

**Cause:** the window is one root layout object at depth 0 whose pieces span -1..259 x -1..199 in game pixels (with a 260x200 piece as wide as the picture: the dimming behind it). `layout_piece` took it for a **screen-sized frame**: the 4:3 width, from the top, and taller than the screen. A frame's pieces are pulled out to the screen edges, the parts at each side stretched (ticket 06, and ticket 24 for the auction). The window's own panels, rows, the Ability Points counter and the Clan Points boxes were stretched and moved with it. That gives the empty red bar at the top (the title strip was stretched and the title was left behind), the pale "+1" box running over the row below, and the odd places. Before ticket 24 only a frame at depth 0 could reach past the top or bottom. Since ticket 24 any root may, so that the auction's backdrop (tabs above and below the picture) is stretched.

**What tells them apart:** the auction board's root spans -1..259 x **-31**..217: past the top and past the bottom. The results window's spans -1..259 x -1..199: past the bottom only. Read from `layout_slots` with a probe on both screens (DeSmuME).

**Fix** (`src/hook.c`, `layout_piece`, one condition): a root that reaches past the bottom but not past the top is not a frame. Its pieces narrower than 256 stay where the game put them. The one as wide as the picture (the dimming) is still stretched over the whole view as before. No new address. Blob: 32740 of 32768 bytes used on its own (32712 at HEAD).

**The slide-in:** for a frame or two the window slides in from the left. While it moves, the dimming moves with it and covers only part of the view. HEAD does the same. In the unmodified game, captured the same way, the window is already in place one frame after the press, so the slide may only be visible with the mod. Left as it is.

**With ticket 46:** ticket 46's change (uncommitted in the working tree when this was built, its session gone) stretches a strip that runs past both 4:3 edges in a root that isn't a frame. The message bar under the window (one line of text on a 258-wide piece at depth 0) is such a strip, so with 46 it reaches both screen edges, as it reaches both edges of the DS screen in the original. Without 46 it stops at the 4:3 edges. Both are on the preview (3 = with 46).

**Test state:** `build/t49c/qr_pre.dst`, made from `states/s_battle2.dst`: battle won with the event flag 0x61B (poke 0212D7F6=810, ticket 40), Down, Down, A, then 66 x (A, 100 frames). The next A opens the window. `scripts/solo_menus.sh` gains that walk (capture `questresults`).

**Checks:**
- DeSmuME (`solo.py`), Deck, 16:9 and 4:3, HEAD vs fix vs fix with ticket 46 vs `PLAIN=1`: the window, its rows, Clan Points boxes and Ability Points counter as in the original on Deck and 16:9. 4:3 identical to the pixel to HEAD (sliding and done). After A the window closes and the map comes back the same on every build.
- Animation: frame by frame from the A press (16 single frames, then every 6 frames to about frame 260): the window slides in over two frames and is then still. On this quest the points and the Clan Points boxes are already in place when it lands; the counting-up the user saw (Ability Points bar at 0) was the stretched counter, not an animation.
- `solo_menus.sh` (Deck), HEAD vs fix: 95 of 97 identical. `questresults` changed (wanted). `bq20_place` differs in one unit's walk pose: every frame of the fix's walk cycle is also on HEAD, one frame apart (timing).
- An earlier version that excluded every root past the top or bottom lost ticket 24's auction board (backdrop back to 4:3 width); the past-the-bottom-only rule keeps it identical.
- melonDS (`melon_state.py` from `states/m_battle2.ml1`, `POKE=0212D7F6=810`, `Down:0.5 Down:0.5 x:1`, then A every 0.5 s; the window came at the 68th A): Deck build with the fix, the window as in the original (`shots/t49/melon/explore_q68.png`).
- `test_modpatch.py` all passed. No change to `patch.py` or the patch sites, so the patcher and Europe need nothing new (the change has no game address).

Not checked: a quest whose Clan Points boxes or Ability Points actually count up while the window is shown, as in the user's screenshot (the same window object; nothing in it is stretched any more); 16:9 in melonDS.
