# 58: Japan version

**What to build:** The mod applies to the Japan ROM (game code `A6FJ`, `rom/ffta2-jp.nds`) as it does to the USA and Europe ones, from the same patcher. Split from ticket 44, which did Europe.

**Blocked by:** None. Asked for by the user (2026-12-04, ticket 44).

**Status:** in progress (2026-12-06). The Japan build runs the mod through everything the test states reach: opening, both early battles, every menu, the late save's screens, a bazaar trade and an auction, each compared with USA picture by picture. Left: a look in melonDS, three screens the menu walk misses, and the release. Preview: http://localhost:8765/t58/ (`preview/t58/`)

- [x] `docs/regions.tsv` has Japan's address for everything the mod uses there (78 of 87; the other nine are not there, see below)
- [x] `patch.py rom/ffta2-jp.nds build/ffta2-jp.nds` builds, all three presets; USA and Europe builds unchanged byte for byte by each change
- [x] Boots; title, name entry, opening scenes and the first battle look right (`solo.py`), video memory guard silent in the first battle
- [x] Test states beyond the first battle (`states/jp/`): `to_saves.sh` makes them all on Japan (world map, shop, party, equipment, second battle)
- [x] Menu walk (`solo_menus.sh` on Japan) looked at, picture by picture, beside USA's; four Japan-only faults fixed (below)
- [x] `bazaar_word` checked at run time: the estimate is right (the bazaar's rows show through a whole trade)
- [x] Auctions: the mod's bidding layout works in Japan, from a signal of its own (below)
- [x] Late save for Japan (`late_save.sh`, `to_late.sh`, `to_bazaar.sh` run as they are with `STATES=states/jp SAVES=saves/jp ROM=build/ffta2-jp.nds`)
- [x] `vram_guard_all.sh` on Japan: silent on every state and menu walk, after the map art moved (below)
- [x] Quest report and results walked by hand on Japan (below); law announcement, placement and the privilege list show in `solo_menus.sh`'s walk as they are
- [ ] The clan line on the world map (ticket 57) for Japan: see below
- [ ] A look in melonDS
- [ ] Release: `make_patcher.REGIONS`, `make_release.py`, README's list of versions, `test_modpatch.py` cases

## What was found (2026-12-06)

Ticket 44 expected "a real port, several sessions". It is much less: the code the mod hooks is nearly all there unchanged, at other addresses.

**Addresses.** `scripts/region_find.py work/unpacked-jp ADDR...` (unpack with `nds_unpack.py rom/ffta2-jp.nds work/unpacked-jp`) places 55 of the 84 by itself. The rest, by hand:

- **ITCM routines are in overlay 0**, not in the ARM9 binary's ITCM section, in every version: that section ends at 0x01FFAD20 (USA) / 0x01FFA500 (Japan) and overlay 0 loads right after it (USA 0x01FFAD20, Japan 0x01FFA520). That is why the finder never sees them. Lined up overlay 0 against overlay 0 (4775 of 5152 words): `sprite_queue_send` 0x01FFAC04, `swap_buffers` 0x01FFAD90 (both also read from the `bl` at their call sites), `sprite_queue_ptr` 0x01FFC788.
- **The sprite projections are not in DTCM in Japan.** USA's DTCM section has 0x1320 bytes of variables, Japan's 0x20; overlay 0 has 0x520 of its own instead. `sprite_projection` 0x01FFF800 and `sprite_projection_top` 0x01FFF7C0, each read from two literals in overlay 0 that agree.
- **Data words**: through the literal in the same place of the same function. They moved by +3048 to +3972, not by one amount, so each was read from its own literal: `battle_obj_ptr`, the three `window_rect_*`, `res_table`, `battle_phase`, `battle_outcome`, `battle_tex_heap`, the three `dual3d_*`, `jobs_list_word`.
- **`bazaar_word` is an estimate**: 0x0212F9C4 = USA + 3900, the shift of the words on both sides of it (`res_table` below, `battle_phase` above). No code holds its address in either version (USA's was found at run time, ticket 33). Check it in Japan's bazaar.
- Reordered code: `text_line_stub` 0x0204B684 (same instruction; the y is loaded before it as in USA), `label_shadow_2` 0x0204D2D4 (the second copy's loop), `window_draw_other` 0x0204FE28, `grid_list_layout` 0x020B188C and `event_load` 0x020929DC (from the `bl` at their callers).
- **Not in Japan**: the four `layout_clip_*` checks (the layout renderer there does not skip pieces off the old screen, so `patch.py` leaves those four changes out), and the auction's four POWCNT1 literals and spare bytes (Japan's overlay 4 holds no word 0x04000304).

**Every change to the game's code applied as it is**: the bytes each one replaces are the same in Japan (the patcher checks them by hash), and the registers each stub relies on are loaded the same way at the sites whose surroundings differ (text line, the two label shadows, label y, layout object, list, window shade).

**One record differs so far.** The window record's fields from about +0x190 on sit 4 bytes earlier in Japan (flag word 0x26C against 0x270; seen in `window_draw_other` and `window_frame_draw`); the alpha byte moved the other way (0x1AB against 0x197). The mod reads only the flag word: `WIN_FLAGS` in `src/hook.c`. The text line record also differs past +0xC8 (fields at 0xCC/0xCE against 0x124/0x126); the mod reads nothing there. `addr.h` now carries `REGION_US` / `REGION_EU` / `REGION_JP` for such cases.

**Memory.** Blob at 0x02143C20 (Japan's heap start), variables and their room up to 0x02153C20; the game's fixed heaps start at 0x02160000 there (ticket 44), so the room is as free as in USA by the same reasoning (ADR 0017). Not dumped to confirm it stays zero.

## Built

- `docs/regions.tsv`: Japan column filled.
- `scripts/regions.py`: the header names the version (`REGION_JP`).
- `scripts/patch.py`: the four layout clip changes are left out for Japan.
- `src/hook.c`: `WIN_FLAGS`; the four menu fixes and the auction signal of the second session (all under `REGION_JP`; the first four went into git with ticket 57's commit e4e201a, which took the whole file).
- `scripts/to_saves.sh`, `scripts/cheat_save.py`, `scripts/regions.py` (`save_shift`): the test states and the late save for Japan.

## Checked

- `build/ffta2-jp.nds` (Deck preset: blob 25720 of 32768), `build/t58/jp-16x9.nds`, `jp-4x3.nds` build. USA and Europe builds have the same sha1 as before the changes. `test_modpatch.py`: all passed.
- Cold boot to the title (`states/jp/t_title.dst`); `solo.py`: title and difficulty menu with the mirrored sides, as USA.
- The opening with USA's inputs (`to_battle.sh`'s: A presses to the name entry, X, Up, A, then A presses): name entry, classroom, library, the fall, the first battle. `states/jp/t_name.dst` (name entry, field full), `states/jp/p_battle.dst` (first battle, first unit's command menu).
- First battle on the one screen (`shots/t58/solo/`, `shots/t58/menus/`): wide map, unit panel and command menu at the edges, banner with objective and law, turn order, hint bars, the system menu, the law panel with its bars to the edge, a shaded question with the shade over the whole view.
- `vram_guard.py` on `states/jp/s_battle1.dst` with a menu walk: silent.

## Second session (2026-12-06): states, menus, late game

**Test states.** `scripts/to_saves.sh` reads the version from `ROM` and has Japan's inputs for the tutorial battle and the scenes up to the first world map; from there USA's inputs work, ten frames late (`PRE`). What differs in Japan's battle 1: after a move the cursor is already on the action entry; the hero's turn comes one talk later; and the battle only ends with the four enemy HP words set to 1 (0x0212AF28 and three more, 0x11C apart; USA's are 0xF40 lower and its script says they are not needed).

**The save data sits 0xF40 higher, same layout** (USA 0x0212B000-0x0212E400): the hero's unit record, story progress, event flags all line up. `regions.py` carries it as `save_shift`, and `cheat_save.py` adds it to every write, so USA's cheat file makes Japan's late save. Japan's save file is 32 KB (a 256 Kbit chip; USA's is 512 Kbit).

**Menus, Japan beside USA** (`shots/t58/cmp*.png`, `shots/t58/solo_menus/` and `solo_menus_us/`). Same layout everywhere except these, now fixed in `src/hook.c` under `REGION_JP`:

- *Unit menu help box over the card.* Japan's box is 8..248 wide, not 2..254, so the rule that slides it clear of the card missed it.
- *Change Jobs stat labels cut at the left.* Japan's labels start further left: the cut from the info screen starts at x 0 there (`JOBS_SRC_X0`).
- *Change Jobs without the unit's portrait.* Japan's renderer still draws the pieces of a panel that is out of the picture (it has no check to skip them, which is also why the four `layout_clip_*` changes are not needed). A portrait put away below the view therefore kept following its own rectangle of last frame and never came back. It now returns to the bottom edge once nothing puts it away.
- *View Abilities list not compacted* (ticket 22). Japan's grid list record has cell width and column count 4 bytes earlier (+0x90, +0x9A), the pitch is 117, and the panel is another shape (-5..266 from the top, four rows, no scroll bar for seven abilities).

Not faults, Japan's own: no "B back" icon, no arrows on scroll bars, some hints elsewhere, Item Info's L page.

**Auction.** Japan's overlay 4 never moves the 3D engine: the bidding field stays on the gameplay screen and the token list is on the info screen, laid out as USA's. So the mod's layout fits as it is; it only lacked a signal that bids are being placed. Found by recording a whole auction in both versions (USA's bit against the auction's state, frame by frame): a pointer in the state (`auction_state` +8, then +0xA18 in USA, +0xA1C in Japan) is set exactly while the field is up, through every stage. `auction_check` uses it for Japan, after checking two literal words that tell overlay 4 from what else loads there. The stage label and the Retire hint are cut wider for Japan. The Retire question blacks the field in both versions (the game's own).

**Late game.** `late_save.sh late`, `to_late.sh` and `to_bazaar.sh` run on Japan with USA's inputs (Japan's auction has one more step, the token shop, so the `l_auction_*` names are one step off). Pub, clan trials, quest roster, shop with bazaar, a whole bazaar trade, Ivalice map, Camoa, auction house: all as USA.

**Map art.** Japan's map screen has a 256x256 texture at 0x22600-0x2A5FF that it draws whole (seen on Camoa's map), where USA's has unused room: the map art (0x26000-0x29FFF) overwrote part of it, a scrap of torn paper showed bottom right, and the guard reported it (`GAME-DRAW MAPA`). For Japan the art now goes in the free top of the world map's texture area (0x4C000, bank D, the area ticket 57's clan line uses), and only while the game's free list has nothing there (`MAP_ART_FREE` in `src/map_art.c`). States made before this hold the damaged texture: Japan's late states were remade.

**Quest end.** The "battle won" flag is save data too: `p0212E736=810` on Japan (USA 0x0212D7F6). Japan's closing scene takes about 69 presses, not 65; its quest report is a speech bubble, its results window is laid out as USA's. `solo_menus.sh`'s `questreport` / `questresults` pictures therefore show a later moment on Japan (the script pokes USA's address there).

**Not done for Japan: the clan line on the world map (ticket 57, built the same day).** It recognises the info screen's clan summary by a checksum of the sheet and cuts its pieces at USA's places; Japan's sheet has other tiles, so the line never shows there (nothing wrong shows either). To do with ticket 57 once the user has accepted it.

## Notes

- `emu.boot` needs the version's usual build at `build/ffta2-jp.nds` (`emu.mod_rom`); `solo.py` says only "a piece failed to run" when it is missing.
- `work/unpacked-jp` is where the unpacked Japan ROM is (not `unpacked-jp/` at the top: only `unpacked/` is ignored by git).
- Text: the mod's banner, panels and hints showed Japan's text without a fault in the first battle. Widths elsewhere (long names in lists, the bazaar, the overlay) not looked at.
