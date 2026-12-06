# 56: Make room in the blob

**What to build:** The mod's code blob is full: after ticket 48 the Deck preset uses 32768 of 32768 bytes (`BLOB_RESERVE`), USA and Europe. Any further change to `src/hook.c` that adds code fails to link. Free a few kilobytes without raising `BLOB_RESERVE` (raising it moves the game's files in the ROM and makes every test state unusable).

**Blocked by:** None. Found in ticket 48 (2026-12-05). It blocks every ticket that adds code: 52, 53, 54 and the rest of 50.

**Status:** closed by the user (2026-12-06). Nothing to look at: no picture changes. Design in ADR 0022

- [x] The Deck preset builds with at least 2 KB of the blob free, USA and Europe
- [x] `patch.py --guard` builds again (see Leads), or a note in CLAUDE.md that it no longer does
- [x] `scripts/vram_guard_all.sh` and the menu walks unchanged (one walk a frame apart: see Checks)

## Leads

- Ticket 54 (2026-12-05) made `glow_affine` Thumb as well. After tickets 52 and 54 the Deck preset is at 32468 of 32768 (300 free).

- `nm -S --size-sort build/hook.elf` lists what takes the room. The largest piece is not code: `map_art_lz`, 5768 bytes, the packed map art (ADR 0018), sits in the blob as read-only data. Moving it out (a file in the ROM, or the room after the blob if the loader can fill it) would free more than every other measure together. ADR 0017 is the record of how the variables were moved out.
- Next: `hud3d_draw` (5244 bytes), `layout_obj_begin` (2460), `frame_hook` (1912), `ov_step` (1704), `queue_widen` (1536). Functions without the `SMALL` (Thumb) mark are compiled as ARM, about a third larger; the comment at `#define SMALL` gives the rule for which can take it.
- The guard build (`patch.py --guard`) fails at HEAD, before ticket 48 too: `frame_no % 24` at the `guard_backup_check` call in `frame_hook` needs a division routine the blob lacks (use `sdiv`, or a counter), and the guard code is about 1.6 KB more than the blob holds.

- Ticket 52 (2026-12-05) made `ov_step`, `ov_row` and `layer_draw` Thumb to fit its own 100 bytes: about 270 bytes freed, 172 left on the Deck preset after it. The menu walks changed only in animation phase (ticket 52, Checks). The rest of this ticket is still to do.

## Built (2026-12-06)

The map art no longer sits in the blob (ADR 0022). It is linked into a section of its own (`.extra`, `src/link.ld`) right after the mod's variables, and the patcher adds it to the ROM as a fourth autoload section, which the game's startup code copies into the variables' room after zeroing it.

| Deck preset, USA and Europe | before | after |
|---|---|---|
| blob, of 32768 | 32452 | 26684 (6084 free) |
| room after the blob, of 32768 | 24888 variables | 24888 variables + 5768 art (2112 free) |
| guard build's blob | did not link | 28384 |

Findings:

- **Nothing moves in the ROM.** To fit the blob the patcher already moves the overlay table and files 0 to 3 to the end of the ROM, and file 3 is 48 KB. That leaves about 40 KB unused between the blob's end and file 4 (0x137400, both versions). The art's 5.8 KB goes there; file positions, the blob's address and the variables' address are the same as before, so the states load as they did.
- **Raising `BLOB_RESERVE` still breaks the states**, though for that same reason it would move no game file up to about 40 KB more: a build with `--reserve 0xC000` gave wrong pictures from `l_ivalice` and `s_battle2`. The cause is on the RAM side and was not looked for. CLAUDE.md's line is reworded.
- **Storing the art unpacked was tried and dropped.** It would have saved the unpacking code and 5.7 KB of the room, but `check_no_game_bytes.py` finds an 18-byte stretch the unpacked texture shares with the Europe ROM (data offset 0x1EA5 = ROM 0x4D5AC99) and refuses the patcher. Packed, as it has shipped since ticket 36, it passes.
- **The guard build** needed only `frame_no % 24` written with `sdiv`; it fits now.
- **The room is the tight one now** (2.1 KB free). The art's unpacked texture is 16 KB of it. No function was made Thumb here: the leads on `hud3d_draw` and the others stay open for when code room runs short again.
- The mod description's `format` is 2 (`extra`, `extra_addr`); the rigs (`emu.boot`, `melon_state.py`) write the art into a state's RAM as they do the blob.

## Checks

Compared with the build before (HEAD e5efd51; ticket 58's commit since then leaves USA and Europe byte for byte the same):

- **Cold boot** (DeSmuME, 600 frames, no state): the art is in RAM at its address and the blob is whole, on USA, Europe, Japan and both guard builds.
- **Map of Ivalice** (`states/late/l_ivalice.dst`, three positions, `solo.py`): the same pictures as before, bit for bit. Europe's state shows the art too. melonDS (`states/m_ivalice.ml1`): `shots/t56/melon_iv.png`, the art in place.
- **Guard build**: boots; from `s_battle2` with the overlay up it gives the same pictures as the plain build, no red dot.
- **`vram_guard_all.sh`**: the states are silent. The menu walks print four lines (`MAPA` in `s_worldmap` and `s_battle2`, `HUDT` twice in `s_battle2`); the build before prints the same four and one more (`OVTX` at frame 24 of `s_worldmap`). None is new.
- **Menu walks** (`solo_menus.sh`, 103 pictures): 94 the same bit for bit. Nine differ, all from one battle walk after its third B (`help` to `status`): the battle camera rests a few pixels away. Cause: the new build has one more lag frame there (frame 352 of the walk; the per-frame hook's calls were counted on both builds, and they are otherwise frame for frame alike). The mod's functions are the same size and code in both builds, only at other addresses; the test emulator models the CPU's cache, so moved code changes timing by a little. It shows only in `solo.py`'s piece mode; a plain `play.py` run of the same walk gives the same pictures on both builds. The art being in RAM is not the cause (same result with it left out).
- **Patcher**: `make_patcher.py` (with its game-bytes check) and `test_modpatch.py`, all 15 cases, pass; the clean USA and Europe ROMs patch to the same ROMs as `patch.py`.

Not done: no build sent to the Deck (nothing visible changed; the next ticket's build will carry this). `scripts/audit_repo.py --tree` was not run.
