# 44: Europe and Japan versions

**What to build:** The mod applies to the Europe ROM (game code `A6FP`) as it does to the USA one (`A6FE`), from the same patcher. Japan (`A6FJ`) is a separate, larger piece: split it into its own ticket once Europe is done.

**Blocked by:** None. Asked for by the user (2026-12-04).

**Status:** done, approved by the user (2026-12-06). Was: Europe done (2026-12-04), waiting for the user's look in melonDS. Japan is ticket 58 (started 2026-12-06: it builds and runs through the first battle; much closer to USA than the notes below expected).

- [x] Addresses come from one table per version, not from constants in `src/hook.c` and `scripts/patch.py` (ADR 0019)
- [x] The patcher picks the version from the game code and refuses the others by name
- [x] Europe: test states made, `solo.py` previews and the video memory guard pass
- [ ] Europe: German texts checked where the mod lays text out again (banner, overlay, auctions, bazaar)
- [x] Release holds a patch per preset and per version; README says which versions work

## Europe: what was done (2026-12-04)

- `docs/regions.tsv`: every USA address `hook.c` and `patch.py` use, with its Europe address. Rule found by walking both binaries: the same up to 0x02049DE8, +8 from 0x02049F68 to 0x0210D2E0 (the code between differs), the same after. Data, ITCM and the heap start are the same. Overlay 4 (auction) is 0xA0 longer: the third POWCNT1 literal is at 0x0213DCA0 (USA 0x0213DC54) and the spare bytes after its last string at 0x0213E156 (USA 0x0213E0B6).
- `scripts/regions.py` (versions, ROM paths, hashes, the table as `addr.h`), `region_match.py` (whole-table check), `region_find.py` (one address, lined up function by function; `--show` / `--other` print the code).
- `patch.py` reads the version from the ROM; the USA build is byte for byte the one before the change. `modpatch.py` checks the game code in the mod description; the release patcher holds `<game code>/<preset>` descriptions; `make_release.py` makes `ffta2-1screen-eu-<preset>.bps` and checks every file against both ROMs.
- Test rig: `emu.py`, `play.py` look addresses up by the ROM; the state scripts (`to_saves.sh`, `late_save.sh`, `to_late.sh`, `to_bazaar.sh`, `to_battles.sh`, `solo_menus.sh`, `vram_guard_all.sh`) take `STATES=`, `SAVES=`, `ROM=`. Europe's states: `states/eu/` (all but `battles/`), saves `saves/eu/`.
- Checks: boots, first battle identical to USA's; `solo_menus.sh` on Europe: every picture identical to the current USA build's apart from animation (sky shade in battle 2). `test_modpatch.py`: all passed, with Europe cases (applied by game code, same ROM as `patch.py`; a Europe ROM relabelled USA is refused by the hashes). `make_release.py`: no game bytes against either ROM.
- Found on the way: a USA save does not load in the Europe game. Two emulator runs on the same ROM at once share its battery file and spoil each other's saves: make saves one run at a time.
- `vram_guard_all.sh` on Europe: one clash, in the first world-map menu walk of `solo_menus.sh` (frame 937, the game writes bank B +0x06000..0x0607B, pc 0x01FF84B8). The USA build gives the same line at the same frame, so it is not Europe's; it was not recorded before. Worth a ticket of its own.
- Not done: the later battle maps (`to_battles.sh`, 25 min), melonDS states, German texts.

## Japan: what is known

`scripts/region_find.py` places 45 of the 77 addresses. The rest: ITCM (swap buffers, sprite queue) is laid out differently; the data addresses moved by about +0xF00; the auction overlay's literals are not where USA has them. The layout renderer (`layout_clip_*`) is an older version: it has no off-screen check at all, so those four patches are not needed there, but its pieces are drawn by other code. The text line hook and `label_shadow_2` sit in code that differs. A Japan port is several sessions; it needs its own input scripts for the opening (other texts, other timing).

## Findings (2026-12-04)

Dumps are in `rom/eu/` and `rom/jp/` (not in git). `scripts/region_match.py UNPACKED OUT.tsv` looks for each of the mod's 168 USA addresses (`docs/symbols.tsv` plus the unnamed ones in `hook.c` and `patch.py`) in another version unpacked by `nds_unpack.py`. It matches code by 6-word windows with branch offsets and pointers masked, and data words by reading the same literal-pool slot.

### Europe: close to mechanical

- ARM9 binary is the same size (0x121678). Module parameters at the same place, same two autoload sections, same bss (0x0211E8E0 to 0x02132FC0), so the main heap starts at the same address and the blob goes at 0x02143E20 unchanged.
- 84.5% of the USA code windows have exactly one twin. Only two shifts occur: +0 and +8. Of the 124 code addresses found, 22 are unchanged (all those up to `sprite_stub` 0x02034C5C) and 102 are at +8 (from `text_line_stub` 0x0204B514 on).
- Every data address found through a literal is unchanged (21 of 21). The save-data words (0x0212Dxxx) are not referenced by a literal of their own, but the bss they sit in has the same bounds.
- ITCM code is the same, word for word but 2 of 2888, so `swap_buffers`, `sprite_queue_send`, `sprite_entry_copy` and `sprite_queue_ptr` keep their addresses. (The matcher reports them as "none": its windows are not unique there. Compared directly.)
- Overlays: 18, same load addresses, same sizes except overlay 4 (auction, +0xA0) and overlay 10 (+0x60, mostly different code). Of the four auction literals (`auction_powcnt_lit`), three are at the same address and 0x0213DC54 has moved; `AUC_POW` (the spare bytes after the overlay's last string) must be found again.
- Not matched by the script, to check by hand: `window_speech_call` (0x02053320, neighbours say +8), `backdrop_zoom_width` (0x020D5A8C, a constant in code), `map_hover_place` (0x02163925, overlay memory).
- Same 19 files, all the same size as USA.

### Japan: a real port

- ARM9 binary is 0x880 smaller; bss is 0x0211E880 to 0x02133B00; overlays load at 0x02133B00; the main heap starts at 0x02143C20 (USA 0x02143E20) and `game_heaps` is at 0x02160000 (USA 0x0215B000). The blob address and the room figures (ADR 0001, ADR 0017) need working out again.
- 70.1% of the USA code windows have one twin, with 621 different shifts: every address has to be looked up one by one.
- Of 125 code addresses, 110 match exactly. Not found: `text_line_stub`, `label_shadow_2`, `window_draw`, `res_load`, `event_load`, the four `layout_clip_*` sites; `glyphs_draw` and `grid_list_layout` were found only by their neighbours and their first word differs. The text ones suggest the text drawing code itself differs.
- ITCM is 2 KB smaller (0x2500 against 0x2D20) and overlay 0 has moved: the four ITCM addresses need finding by hand.
- Every overlay differs in size; overlay 4's literals need finding again.
- Data addresses found through literals moved by about +0xF00 (not one shift: +3048 to +3972).
- Two of the 19 files differ in size.

### Not yet known

- Whether a USA battery save loads in the Europe game (it would shorten the making of test states, `docs/test-saves.md`).
- Text widths: Europe adds German; Japan has another font and other widths.
