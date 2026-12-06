# 58: Japan version

**What to build:** The mod applies to the Japan ROM (game code `A6FJ`, `rom/ffta2-jp.nds`) as it does to the USA and Europe ones, from the same patcher. Split from ticket 44, which did Europe.

**Blocked by:** None. Asked for by the user (2026-12-04, ticket 44).

**Status:** done, approved by the user (2026-12-06); on the Deck (HEAD a7cf56f, sha1 2b0e9124). Was: built (2026-12-06), waiting for the user's look. Japan runs the mod from the title through the late game, in the test emulator and in melonDS, and is in the release files (`dist/release/`, built here, not published). Review: http://localhost:8766/review/#t58 (20 pictures); every screen: http://localhost:8765/t58/ (`preview/t58/`, made before the third session's fixes)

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
- [x] The clan line on the world map (ticket 57) for Japan (third session)
- [x] A look in melonDS: it showed a black screen from the start; found and fixed (third session)
- [x] The screens the menu walk missed on Japan: law announcement, unit placement, quest report and results now come out of `solo_menus.sh` itself
- [x] Release: `make_patcher.REGIONS`, `make_release.py`, README and setup guide, `test_modpatch.py` cases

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

**Was not done in this session (built in the third, below): the clan line on the world map (ticket 57, built the same day).** It recognises the info screen's clan summary by a checksum of the sheet and cuts its pieces at USA's places; Japan's sheet has other tiles, so the line never shows there (nothing wrong shows either). To do with ticket 57 once the user has accepted it.

## Notes

- `emu.boot` needs the version's usual build at `build/ffta2-jp.nds` (`emu.mod_rom`); `solo.py` says only "a piece failed to run" when it is missing.
- `work/unpacked-jp` is where the unpacked Japan ROM is (not `unpacked-jp/` at the top: only `unpacked/` is ignored by git).
- Text: the mod's banner, panels and hints showed Japan's text without a fault in the first battle. Widths elsewhere (long names in lists, the bazaar, the overlay) not looked at.

## Third session (2026-12-06): the queue pointer, melonDS, the clan line, the release

**The sprite queue was never found in Japan, and melonDS stopped on it.** The Japan build showed a black screen in melonDS from the first second, while it ran in the test emulator. A melonDS savestate holds the CPU's registers: the game sat in the data abort handler, 22 frames into the boot, on a read of address 8 from `queue_widen`. The mod reads the queue through the game's own pointer, `*(*(sprite_queue_ptr))`. In USA the literal holds the address of the word that points to the queue; Japan's routines read one word further (`ldr r6, [r5, #4]` where USA's have `ldr r6, [r5]`), so the same read gave null there. The test emulator reads address 0 as memory (the code in ITCM), took that for an empty queue and went on, which is why two sessions saw nothing: `queue_widen` and `sprite_fix` simply never did anything in Japan. melonDS, as the console would, has no memory mapped there and stops. Fixed with `SPRITE_QUEUE` in `src/hook.c` (+4 under `REGION_JP`); noted in `docs/symbols.tsv`.

With the queue found, two faults nobody had noticed went away, both seen beside USA's pictures: the weather mark on the world map floated outside its circle, and the bar of the law and objective announcements stopped short of the right edge (ticket 39's rule lives in `queue_widen`). The opening's scenes, both battles and all menus were walked again after it: 46 of 81 pictures of `solo_menus.sh` identical to before, the rest differing by those two and by animation phase.

**Lesson, now in CLAUDE.md:** the test emulator does not stop on a read of unmapped memory. A Japan address taken from a literal needs the instruction that uses it read too, and a melonDS run.

**melonDS** (headless gamescope, as the scripts' headers say; `build/t58/melon-jp.nds` is a copy of the build): `melon_capture.sh` (title), `melon_save.sh` with `saves/jp/late.sav` (world map with the clan line), `melon_battle.sh` (the whole opening by key presses into the first battle: banner, turn order, unit card, wide map). `melon_battle.sh`'s probe for the red objective box misses Japan's banner, so it presses to its limit and ends in the battle anyway. `states/jp/m_battle1.ml1` is the state it saved. `melon_state.py` has USA's addresses built in and was left alone.

**The clan line.** Japan's clan summary is another picture: CP sits on the clan's ribbon at the top, Gil under the talents, and the talents stand around a chart (left, right, top, bottom, in USA's order), each level at the icon's lower right. Same design as USA's line (ADR 0023), with Japan's own cuts (`CLAN_CUT`), sheet sum (0x7C7FE3DC, the same cell), and colours: Japan's marks share colours with the ribbon they stand on, so what to keep is named by palette row and index (`CLAN_KEEP`) and not by colour. The auction's words are dark ink in a light halo on the sheet; they come out light with a dark edge, as the date is. Gil is cut without its coin so that a short number closes up to the left. The Main Menu button is narrower in Japan (175..258; USA's test wanted the right end at 262 or more), so the line never started: `CLAN_BTN_X1`. The compositor draws only the cells the pieces of a band lie in (`clan_cols`).
- Japan's digits are 8 wide and its Gil mark longer, so with 8-digit Gil and 4-digit CP the date takes the second line on the Deck (the rule ticket 57 built for this; never seen in USA). It fits on one line on 16:9, and on the Deck with smaller numbers.
- Shown on the region map and the map of Ivalice; gone in the Main Menu, System, Config, the town menu and under SELECT's overlay, back after each (`shots/t58/clanwalk/sheet.jpg`). 4:3 unchanged.

**The walk.** `solo_menus.sh` reads the version from `ROM`: Japan has two more presses to the law announcement, seven more to unit placement, its own battle-won address and 72 presses to the quest report, with the results one press later. (My reading of "three screens the menu walk misses" in the earlier status line: these. The clan menu's six pictures still come out as other menus on Japan with the walk's 4-frame presses, as ticket 57 found for USA; they were looked at with 12-frame presses in the second session, `shots/t58/clan/`.)

**Release.** `make_patcher.REGIONS` has `jp`; the patches are `ffta2-1screen-jp-<preset>.bps`. `make_release.py` first refused Japan's three: the mod moves the autoload list and keeps its first two entries, and in Japan those 19 bytes fell under the BPS encoder's 32-byte window and were stored as new bytes (USA's and Europe's are found by the window). `bps.make` takes a `window` now, and `make_release.py` makes a patch again with 8 when the check finds a stretch in it; USA's and Europe's patches are made as before. `test_modpatch.py` has `jp_deck` (same ROM as `patch.py`'s), `jp_as_usa` and `usa_as_jp` (both refused).

## Checked (third session)

- USA and Europe builds: same sha1 before and after every change to `src/hook.c` (d400d6b1…, 5b487a68…).
- Japan: blob 28992 of 32768 bytes, variables 25000 + 5768 of 32768. Deck, 16:9 and 4:3 build.
- `solo.py`: world map early and late, map of Ivalice, the menus around them; 16:9 (`preview/t58/final/jp169_late.png`); the road into the second battle press by press (`shots/t58/road/`); the opening from the name entry to the first battle (`shots/t58/opening2/sheet.jpg`).
- `vram_guard_all.sh` on Japan with the final build: silent on every state; two lines in the menu walks, both the game's own writes after the mod has let go and both USA's too: GAME-WRITE CLAN when a battle begins (ticket 57), and GAME-WRITE HUDT at the end of the won battle (frame 7756; USA's own walk gives the same kind at frame 7106, with a GAME-WRITE MAPA). The won-battle walk had never run under the guard on Japan: before this session its write went to USA's address.
- `make_release.py`: passed; nine patches and the patcher in `dist/release/`, no game bytes in any of them against the three ROMs, `ROM.txt` lists Japan (CRC32 765172F6).
- `test_modpatch.py`: all passed, 19 lines (the patcher is the release's, copied to `dist/`).
- `audit_repo.py --tree`: passed.

## Left for the user

- A look at http://localhost:8765/review/#t58: the first two pictures are faults and their fixes, the blue ones are USA beside Japan.
- The date on a second line when the numbers are at their largest (Japan, Deck): fine, or should the top line be packed tighter?
- Publishing: the release files are built in `dist/release/` but nothing is pushed or published. README and `docs/setup-guide.md` already say Japan works and name the `-jp` files, so they should go public together with the release, not before.
- Nobody has played Japan on the Deck. The dispatcher's build is USA's; a Japan playthrough needs the user's own Japan ROM patched with `ffta2-1screen-jp-deck.bps`.

## Left to do (not blocking)

- `scripts/melon_state.py` for Japan states (blob address, heap literal and clean ROM are USA's there); `scripts/scion_quads.py` and `scripts/play_event.py` read the queue at USA's address.
- `melon_battle.sh`'s probe pixel for Japan's banner.
- The later battle maps (`to_battles.sh`) and the Scions were not run on Japan; text widths in long lists were not looked at one by one.
