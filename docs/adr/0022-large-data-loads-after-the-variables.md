# The mod's large data loads after its variables, as a fourth autoload section

The blob was full again (32768 of 32768 bytes after ticket 48), and its largest piece was not code: the map of Ivalice's art (ADR 0018), 5768 bytes packed. Read-only data that big no longer goes in the blob. It is linked into its own section (`.extra` in `src/link.ld`) right after the variables, inside the room ADR 0017 set aside (`BSS_ROOM`), and the patcher appends it to the ROM as a fourth ARM9 autoload section. The game's startup code handles its autoload entries in order: it copies the blob, zeroes the room, then copies the data into the room.

**Why this moves nothing in the ROM.** To make room after the ARM9 binary the patcher already moves the overlay table and the first four files to the end of the ROM, and the fourth is 48 KB long. So the ROM holds about 40 KB of unused room after the blob, up to the next file at 0x137400 (USA and Europe). The 16 KB of data sits there; every game file is where it was, and the blob and the variables keep their addresses, so every test savestate still loads.

**Still packed.** With room in the ROM the art could be stored as the 16 KB texture itself, saving the unpacking code and 5.7 KB of the room. It was tried: `check_no_game_bytes.py` then finds an 18-byte stretch the unpacked texture happens to share with the Europe ROM, and refuses the patcher. The art stays packed, as it has shipped since ticket 36.

## Consequences

- Deck preset: blob 26684 of 32768 bytes (5.9 KB free); the room holds 24888 bytes of variables and 5768 of data, of 32768 (2.1 KB free). The guard build (`--guard`) fits again.
- `patch.py` prints the three figures and asserts that variables and data together fit the room.
- A mod description has two more fields, `extra` and `extra_addr`, and its `format` is 2. `modpatch.py` writes the fourth entry only when they are there (the 4:3 preset has none).
- The test rigs bring a savestate up to the build in ROM: they now also write the data into the room after zeroing it (`rom_extra` in `scripts/emu.py`, used by `emu.boot` and `melon_state.py`).
- The room is now the tight one. Its largest piece is the art's unpacked texture (16 KB of variables); unpacking straight into texture memory would give that back, at the cost of doing it each time the map opens.
