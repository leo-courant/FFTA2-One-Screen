# 50: Unit sheet shown by itself in the clan menus

**What to build:** In the clan menus (party list, unit menu, Change Equipment), the info screen's unit sheet (name, job, level, stats, equipment, the abilities each piece teaches and their progress) should be on screen together with the menu while a unit is selected, without pressing SELECT. Otherwise the player has to open each piece of equipment to find out which ability it teaches or what was learned.

**Blocked by:** None. Found by the user while playing (2026-12-05). This changes ticket 10's decision for kind A (SELECT overlay, ticket 14) into the automatic treatment ticket 16 gave Change Jobs. **Confirm the layout with the user before building** (preview first): the menu and the sheet don't both fit side by side at full size (Deck view 366 game pixels wide, each is up to 256).

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-05): Change Equipment, the party list and the unit menu; on the Deck (sha1 c78d1719), waiting for the user's look

- [x] A layout agreed with the user (which part of the sheet, where, at what size): see Decision below
- [ ] Shown automatically in the party list, unit menu and Change Equipment, following the selected unit and item; SELECT still gives the whole sheet (Change Equipment done; party list and unit menu not yet)
- [x] Never more than one layer of panels (ticket 16's rule), in Change Equipment (on 16:9 the item list's card touches the bar's rim and the hint's top by 1-2 rows)
- [x] The sheet's stat numbers all show (see below: the game's own; the first step shows only the piece's bonuses)

Where: `shots/deck/20261205002949_1.jpg` (item list), `..2951` (unit's equipment), `..2954` (the SELECT sheet).

Also seen in `..2954`, the SELECT sheet: most stat numbers are missing (Move, Jump, Evasion, Speed, Defense, Magick; only Attack 19 and Resistance 5 show), and the sheet is cut straight off at x about 1088. Check whether that is the overlay's redraw losing them (ADR 0005) and fix it here.

## Leads

- ADR 0005 (info screen overlay redrawn into a borrowed texture), ticket 14, ticket 16 (`JOBS_LIST` trigger at 0x021326D4: 2 and 1 in Change Equipment's two steps).

## Design options (2026-12-05)

Preview: http://localhost:8765/t50/ (`preview/t50/index.html`), one picture at a time at Deck size, options flipped with 1-5, screens with the arrow keys. Mock-ups, not a build: made by `build/t50/mock.py` from real captures of the current build (`solo.py SCALE=1`, 366x228) of `states/s_party.dst` (first unit: party list, unit menu, Change Equipment on its second piece, the item list on its third weapon) and `states/late/l_unitmenu.dst` (the same screens with mastered abilities and a scrolling list). The game's panels are the pixels where the capture differs from the same moment on a copy of the build with `hud_hidden` forced on (the bare scene; `build/t50/nohud.nds`, made from a copy of the tree in `build/t50/tree/`, not from `src/`). The info screen's pieces come from `PLAIN=1` captures of the same moments, blended at `OV_ALPHA` as `ov_quad` draws them.

### What the info screen shows (both-screen captures in `build/t50/dual/`, `build/t50/m/d/`)

- Party list and unit menu: the whole unit sheet. Left half (x 0-128): number, name, job, level/EXP, HP/MP, the eight stats. Right half: the equipped pieces and the unit's ability sets.
- Change Equipment, the unit's equipment (step 1, `JOBS_LIST` word 2 or 1): left half as above, but the stat column holds **the highlighted piece's own bonuses** only; right half: the highlighted piece and the abilities it teaches, one row of 32 px per job (icon and name; progress number and bar or the mastered star; the job's tag), up to three rows at y 88/120/152, x 136-250.
- Change Equipment, the item list (step 2): left half with the unit's stats and the change the highlighted item makes (column x 100-124); right half: the highlighted item and its abilities as in step 1.

### Room on the Deck view (366x228, game pixels)

- Party list: the grid of pedestals spans x 96-303 and y 20-171; only the left 96 px are free at every height (the portrait's place, if the portrait goes). Nothing of 128 px or more fits without covering the grid.
- Unit menu: help box x 58-309 y 23-78, unit menu x 266-366 y 90-190, portrait x 0-125 y 135-226.
- Equipment: list x 233-366 y 53-176, portrait as above, hints x 261-366 y 197-227; free: x 0-232 above y 128 (the units and the cursor start at x 128, y 98).
- Item list: category bar x 52-314 y 1-21, list x 71-296 y 40-130, description box x 58-308 y 149-211. The list alone is 225 px wide, so the whole sheet (256) beside it can never fit (481 > 366).

### Options (each keeps ticket 16's rule: whatever the added panels would sit on is moved or put away)

| Screen | Option | Room | Moves / puts away | Shows |
| --- | --- | --- | --- | --- |
| Party list | A: card | 96x190 at x 0 | portrait put away | name, job, level, HP/MP, stats (no equipment or abilities: SELECT) |
| Unit menu | A: card | 96x190 at x 0 | help box slides 41 right; portrait put away | as party A |
| Unit menu | B: whole sheet | 256x192 at x 0 | help box and portrait put away; covers the units | everything; the sheet's right side ends straight at x 256 |
| Equipment | A: abilities | 120x114 top left | nothing | the piece's abilities with progress; no stats or bonuses |
| Equipment | B: whole sheet | 256x192 at x 0 | list slides 25 right (still runs off the edge, as now); portrait put away | everything |
| Equipment | C: card + ability rows | card at x 0, rows 114 wide at x 100 y 2 (one 32-px row per ability, above the units) | portrait put away; nothing slides | everything but the panel's piece header (the list's highlight says it) |
| Item list | A: ability cells | 114x32 cells side by side in the description box's place | description box put away (item type and flavour text, which exist only there) | the item's abilities; no stats |
| Item list | B: card + cells | card 124x188 (with the change column) at x 0 y 22, under the category bar; cells two per line under the list | list slides 59 right (ends at 355, scroll bar fits); description box put away | everything |

Recommendation (for the user to confirm): the card in the portrait's place on all four screens (party A, unit menu A, equipment C, item list B), so the unit's numbers stay in one spot while going from the party to an item, and the ability rows wherever the list leaves room (above the units in step 1, under the list in step 2). Costs: the portrait in all four screens (its numbers are on the card), the help box moves, and the item description box is gone.

Notes for building it:
- Each piece is an `ov_quad` crop of the existing redraw (ADR 0005); only crops and places are new, as in ticket 16. Ability rows: count the filled ones from the info screen's tile map (an empty row is one flat colour), as the bazaar rows do (ticket 33). Rows side by side must share a layer (`hold_layer`); at most three quads stacked.
- Triggers: Change Equipment's two steps have `JOBS_LIST`'s word = 2 and 1 (ticket 16). The party list and the unit menu need their own signal (not looked for).
- Sliding the help box and the item list, and putting away the portrait, help box and description box: `layout_obj_begin`, as the Jobs list and the bazaar's description box.
- The card crop at x 96 cuts the job band and the EXP/HP bars mid-way; the build could end them at a cleaner column.

### The second fault: stat numbers on the SELECT sheet, and its cut at x 1088

Not an overlay fault; nothing is lost in the redraw.
- The missing numbers are the game's own: in Change Equipment's first step the info screen's stat column shows only the highlighted piece's own bonuses, blank where the piece adds nothing (the user's staff adds two stats, hence two numbers). The unmodified game (`rom/ffta2.nds` from `states/s_party.dst`, `build/t50/ref/`) shows the same, and so do `PLAIN=1` and `solo.py` on the current build (`preview/t50/equip_b_select.png`: a shield, two numbers). The party list, the unit menu and the item list step show all eight.
- The cut at x 1088 is the info screen's own right edge: the sheet is 256 game px (896 screen px) centred at 192-1088, and the info screen draws its job band, equipment and abilities panels running off the DS screen's edge, so on the overlay they stop straight there. If it should look finished, the overlay could continue those panels' last column to the frame of the sheet or end the sheet at a panel border; cosmetic, not part of the layout choice above.

## Decision (user, 2026-12-05)

The user's fault: in Change Equipment you see the items without their stats or the progress of the abilities each one teaches; all of it should be on the one screen. Build **Equipment C** (card at the left, the piece's ability rows above the units) and **Item list B** (card with the change column at the left under the category bar, list slid right, ability cells under the list in the description box's place) first. The party list and the unit menu (card A) come after.

## Built: Change Equipment (2026-12-05)

ADR 0020. `src/hook.c`: `EQUIP_STEP`, `eq_panel` (frame_hook), `eq_draw` (ov_draw), `eq_put_away` and the item list's slide (layout_obj_begin), the windows across the middle (window_draw_with).

- **The unit's pieces** (word 2): card (info screen 0,0-96,190) at the left from the view's top edge; the filled ability rows (136,88+32k-250,120+32k) at x 100 from y 2, one under another; the portrait (root object -2..126 from y 144) goes 120 below the view.
- **The item list** (word 1): card with the change column (0,0-124,188) at x 0 under the category bar; the list (root 16..241, y 22..112) slides `EQ_SHIFT` 59 right; the rows two to a line at x edge_px+73, y edge_py+116; the description box (root 3..253 from y 113) goes 120 below the view.
- A row is filled when the info screen's layer 3 has a tile at row 11/15/19, column 19 (the ability's name). An item that teaches nothing shows the card only.
- The put-away objects are remembered by address (the game stops drawing their pieces once off screen), forgotten when their step is left, and dropped when the address draws pieces elsewhere.
- Not while Item Info is up (`ITEM_PANEL`): its own stats panel stays. Widescreen only. On 16:9 the item list's card is cut to rows 3-188 at y 19.
- Room: `layout_obj_begin` is Thumb now (it was the largest ARM function left, 3 KB): 860 bytes freed; its `depth / 0x44` became a comparison (Thumb has no divide, and libgcc is not linked). Blob 32284 of 32768.

Checked: `solo.py` on `s_party.dst` and `late/l_unitmenu.dst` (both steps, an item with three, two and no abilities, a mastered one, the scrolling list, changing category, the in-use message, back to the pieces, the empty slot, Optimize, SELECT in both steps, Item Info, back out to the unit menu and party list with the portrait back); melonDS from `m_ivalice.ml1` (late save: map of Ivalice, B, X, A, A, A; both steps; `shots/t50/melon_*.png`); 16:9 build. `solo_menus.sh` on the build before and after: only Change Equipment's pictures changed, apart from animation phase.

## Found on the way

- `s_shop.dst` froze on the new build: it was saved with the CPU inside `layout_obj_begin`, so any change to that code breaks it (docs/test-saves.md). Twelve of the 155 states stopped in the mod's code; run on the old and new builds, `s_shop`, `late/l_bazaar_list3` and `late/l_bazaar_done` went wrong (the Europe ones and the rest ran the same). New `scripts/repark_state.py` saved the first two again from the old build with the CPU in the game's code (their originals are gone: a second run overwrote the backups, since fixed). `l_bazaar_done` (made by no script) stops in the mod's code every frame and stays broken on new builds.
- The Fitting Room did not open from `late/l_shop.dst` on the old build either (A does nothing there), so whether it raises the same word is not known; the word is 0 on the shop menu.
- The mod's variables are zeroed when a test state is loaded (`emu.py`), so adding variables does not disturb DeSmuME states.

## Review round 1 (user, 2026-12-05)

Everything good except: the message when another unit holds the item was messy (slid right with the list, over a dark square that stopped at the old 4:3 picture); wanted in the centre, shown nicely. And the ability blocks opaque.

- The rows are drawn opaque (`ov_solid` in `ov_texture`); the card stays see-through.
- The dark square is the shade a message window draws behind itself: `window_frame_draw` (0x0204E4AC), when the window's word at +0x270 has bit 8 set, draws a 256x192 rect at 0,0 with the window's alpha (+0x197), so on the wide view it covered only the old picture. `patch.py` widens it to the view like `screen_cover` (ticket 30), with the corner stored in the place of four colour stores the memset before them made redundant (`window_shade_size` 0x0204E510, `window_shade_corner` 0x0204E524; Europe +8). This applies to every shaded message, not only this one; the menu walks showed no other change.
- The message stays where the game puts it (centred); while a shading window is drawn (`shade_frame`, set in `window_draw_with`; the game draws the 3D picture only every other frame then) the card and rows are not drawn, so the message is the only thing on the shade.
- Its text had stayed 59 px right: text follows the first moved rectangle that holds it, and the list's came before the window's. `text_line_x` now takes the last one (drawn last, on top). No other menu picture changed.
- Found on the way: `gxtrace.py` read every write as ARM; the mod's Thumb functions now disassemble as Thumb. While the message is up the game sends no 3D on every other frame, so a trace of one frame can come back empty: trace the next one too.

Sent to the Deck (2026-12-05): the deck build of 7ca698a (sha1 042a9db9), made from a clean export of the commit (the Deck had the build of c776456 before); the save backed up there as `.sav.bak-t50`.

## Built: the party list and the unit menu (user: "do the card on the party list and unit menu too", 2026-12-05)

Option A: the card alone (0,0-96,190) at x 0, y edge_py, as in Change Equipment's first step; the portrait (root -2,144..126,190) goes below the view; the unit menu's help box (window 2,4..254,60, the only full-width window there) slides `EQ_HELP_SHIFT` 41 right, clear of the card; the menu on the right stays. `eq_panel` 3.

- **Signal.** No RAM word found for the party list (the word at 0x021326D4 is 0 there, as on the shop menu). The info screen tells it: layer 2 of the sub engine has tile 0x14A at row 1, column 0 (the sheet's frame) in every unit sheet seen (party list, other units, unit menu, Sort Units, the late save, and the Change Equipment, Change Jobs and Set Abilities steps) and in none of the other screens tried (clan, main menu, map, pub, roster, trials, quests, shop menu, auction, emporium, bazaar, Camoa, battle, results). Set Abilities has it too and keeps its portrait: it is told by its ability sheet (`RES_LOADED(25)`). The battle's unit menu and Status show the same sheet: the first run put the card there too, with a tall portrait's ears showing under it; `in_battle` keeps it out (not asked for).
- The Fitting Room's unit picker is the party list: the card shows there too.
- Room: `text_line_x` is Thumb now. Blob 32564 of 32768 (HEAD alone 32580).

Checked: `solo.py` on `s_party.dst` (party list, another unit, SELECT on and off, unit menu, every entry highlighted, Sort Units, Change Jobs unchanged, Change Equipment and back) and `late/l_unitmenu.dst`, `late/l_setabil.dst` (Set Abilities keeps its portrait); melonDS from `m_ivalice.ml1` (late save, the unit menu); Europe (`states/eu/s_party.dst`), 16:9 and 4:3 builds; `test_modpatch.py`. `solo_menus.sh`, HEAD against HEAD plus these hunks (ticket 46's uncommitted hunks left out): only the party list, the unit menu (early and late) and the Fitting Room changed, apart from animation phase.

Found on the way: in DeSmuME the game runs at half rate while the overlay is up (Change Equipment 120 game frames in 240 against 240 for the unmodified game; the party list with the card 144); melonDS runs the card build at full speed (783 game frames in 786 vblanks, the unit menu, counters 0x02126000 and 0x023FFC3C between two saved states). The slower DeSmuME entry into the Fitting Room cost the regression walk an A press; its wait is longer now.

Sent to the Deck (2026-12-05): the deck build of db67a99 (sha1 c78d1719), from a clean export of the commit; the save backed up there as `.sav.bak-t50b`.

## Next

- The user's look on the Deck: the centred message and opaque rows (sent with 7ca698a), the party list and the unit menu.
