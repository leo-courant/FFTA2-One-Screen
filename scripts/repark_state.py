#!/usr/bin/env python3
"""Save a test state again with the CPU in the game's own code, not the mod's.

usage: repark_state.py ROM STATE [OUT]
A DeSmuME state saved while the mod's code was running resumes at that address in
whatever build loads it.  Once that code has moved (any edit to an earlier or the same
function), the CPU lands mid-instruction in other code and the state freezes or goes
wrong; the game itself is fine.  This loads STATE on ROM, a build it still runs on,
steps one frame at a time until the CPU stopped outside the mod's code, and saves it
to OUT (default: STATE itself, the old one kept as STATE.bak unless one exists).  A few frames pass; the
moment is otherwise the same.  Ticket 50 found three such states (s_shop, l_bazaar_done,
l_bazaar_list3), all stopped inside layout_obj_begin."""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from emu import boot, blob_addr, rom_blob

rom, state = sys.argv[1:3]
out = sys.argv[3] if len(sys.argv) > 3 else state
lo = blob_addr(rom)
hi = lo + len(rom_blob(rom) or b"")


def in_mod(pc):
    return lo <= pc < hi


emu = boot(state, rom=rom, frames=0)
r = emu.memory.register_arm9
start = r.pc
for n in range(1, 241):
    emu.cycle(False)
    if not in_mod(r.pc):
        break
else:
    sys.exit("%s: still in the mod's code after %d frames (pc %08x)" % (state, n, r.pc))
if out == state and not os.path.exists(state + ".bak"):     # a second run keeps the first original
    shutil.copyfile(state, state + ".bak")
emu.savestate.save_file(out)
print("%s: pc %08x -> %08x after %d frame(s), saved to %s" % (state, start, r.pc, n, out))
