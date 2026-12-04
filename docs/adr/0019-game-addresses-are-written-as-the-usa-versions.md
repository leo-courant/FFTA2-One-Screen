# Game addresses are written as the USA version's and looked up per version

The mod is built for more than one version of the game (ticket 44). Every game address in `src/hook.c` and `scripts/patch.py` stays written as it is in the USA version, wrapped in `GA(0x...)` (C) or `g(0x...)` (Python), and `docs/regions.tsv` gives the same place in each other version. `patch.py` reads the version from the ROM's game code, writes the table as `build/addr.h` for the compile, and puts the version's game code and hashes in the mod description; the release patcher carries one description per version and preset and picks by the ROM's game code. We chose this over one copy of the sources per version, and over finding addresses at run time by searching the game's code, because the USA addresses are the ones the decompile, `docs/symbols.tsv`, the tickets and every comment use, and because one table keeps a new hook from being forgotten in a version: the compile stops on an address the table lacks.

## Consequences

- A new game address needs a line in `docs/regions.tsv` before the mod builds. `scripts/region_find.py` finds it in another version (USA function lined up with the other version's code); `scripts/region_match.py` checks the whole table.
- Europe is the USA code with one 8-byte insertion (addresses from 0x02049F68 to 0x0210D2E0 move by +8), the same memory layout and heap start, and an auction overlay 0xA0 longer. Its states and saves are its own (`states/eu/`, `saves/eu/`); a USA save does not load in it.
- Japan is a different build (other heap start, other ITCM layout, older versions of the layout renderer and text code); its column in the table is mostly empty and a Japan build stops at the first missing address.
