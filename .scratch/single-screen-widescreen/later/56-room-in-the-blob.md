# 56: Make room in the blob

**What to build:** The mod's code blob is full: after ticket 48 the Deck preset uses 32768 of 32768 bytes (`BLOB_RESERVE`), USA and Europe. Any further change to `src/hook.c` that adds code fails to link. Free a few kilobytes without raising `BLOB_RESERVE` (raising it moves the game's files in the ROM and makes every test state unusable).

**Blocked by:** None. Found in ticket 48 (2026-12-05). It blocks every ticket that adds code: 52, 53, 54 and the rest of 50.

**Status:** ready-for-agent

- [ ] The Deck preset builds with at least 2 KB of the blob free, USA and Europe
- [ ] `patch.py --guard` builds again (see Leads), or a note in CLAUDE.md that it no longer does
- [ ] `scripts/vram_guard_all.sh` and the menu walks unchanged

## Leads

- Ticket 54 (2026-12-05) made `glow_affine` Thumb as well. After tickets 52 and 54 the Deck preset is at 32468 of 32768 (300 free).

- `nm -S --size-sort build/hook.elf` lists what takes the room. The largest piece is not code: `map_art_lz`, 5768 bytes, the packed map art (ADR 0018), sits in the blob as read-only data. Moving it out (a file in the ROM, or the room after the blob if the loader can fill it) would free more than every other measure together. ADR 0017 is the record of how the variables were moved out.
- Next: `hud3d_draw` (5244 bytes), `layout_obj_begin` (2460), `frame_hook` (1912), `ov_step` (1704), `queue_widen` (1536). Functions without the `SMALL` (Thumb) mark are compiled as ARM, about a third larger; the comment at `#define SMALL` gives the rule for which can take it.
- The guard build (`patch.py --guard`) fails at HEAD, before ticket 48 too: `frame_no % 24` at the `guard_backup_check` call in `frame_hook` needs a division routine the blob lacks (use `sdiv`, or a counter), and the guard code is about 1.6 KB more than the blob holds.

- Ticket 52 (2026-12-05) made `ov_step`, `ov_row` and `layer_draw` Thumb to fit its own 100 bytes: about 270 bytes freed, 172 left on the Deck preset after it. The menu walks changed only in animation phase (ticket 52, Checks). The rest of this ticket is still to do.
