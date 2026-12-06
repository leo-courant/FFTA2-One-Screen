"""Shared helper: open ROM + state quietly."""
import os, sys
os.environ.setdefault("SDL_VIDEODRIVER", "dummy"); os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desmume.emulator import DeSmuME
import regions
BLOB_ADDR = 0x02143E20      # USA and Europe; blob_addr(rom) for any version


def region(rom):
    """"us", "eu" or "jp", from the ROM's game code."""
    return regions.region_of(rom) or "us"


def blob_addr(rom):
    return regions.REGIONS[region(rom)]["blob_addr"]


def addr(rom):
    """g = addr(rom); g(0x02093964) gives where that USA address is in the ROM's version."""
    return regions.Addr(region(rom))


def mod_rom(rom):
    """The usual mod build for the ROM's version: the one its test states were made on."""
    return {"us": "build/ffta2-1screen.nds"}.get(region(rom), "build/ffta2-%s.nds" % region(rom))


def rom_blob(rom):
    """The mod's code blob as patched into ROM (the third ARM9 autoload section),
    or None for an unmodified ROM."""
    d = open(rom, "rb").read()
    u32 = lambda o: int.from_bytes(d[o:o + 4], "little")
    lst = 0x4000 + u32(0x4000 + 0xBA0) - 0x02000000
    if u32(0x4000 + 0xBA4) - u32(0x4000 + 0xBA0) < 36 or u32(lst + 24) != blob_addr(rom):
        return None
    n = u32(lst + 28)
    x = rom_extra(rom)[1]
    return d[lst - len(x) - n:lst - len(x)]


def rom_extra(rom):
    """The mod's large data (the map art, ticket 56): (address, bytes) of the fourth autoload
    section, which loads inside the variables' room; (0, b"") when the build has none."""
    d = open(rom, "rb").read(0x4000 + 0x130000)
    u32 = lambda o: int.from_bytes(d[o:o + 4], "little")
    lst = 0x4000 + u32(0x4000 + 0xBA0) - 0x02000000
    if u32(0x4000 + 0xBA4) - u32(0x4000 + 0xBA0) < 48 or u32(lst + 24) != blob_addr(rom):
        return 0, b""
    n = u32(lst + 40)
    return u32(lst + 36), d[lst - n:lst]


def rom_bss(rom):
    """Where the mod's variables are (ADR 0017): (address, size) of the zeroed area the
    blob's autoload entry declares after it, or (address, 0) for older builds."""
    d = open(rom, "rb").read(0x4000 + 0x130000)
    u32 = lambda o: int.from_bytes(d[o:o + 4], "little")
    lst = 0x4000 + u32(0x4000 + 0xBA0) - 0x02000000
    at = blob_addr(rom)
    n = u32(lst + 28) if u32(lst + 24) == at else 0
    return at + n, u32(lst + 32) if n else 0


def view_settings(blob):
    """Where the display settings sit in the blob (view_cfg in src/hook.c, after its
    "VIEW" marker) and their values: screen_w, screen_h, wide_x, wide_y, nudge_x, nudge_y."""
    at = blob.index(b"VIEW") + 4
    v = [int.from_bytes(blob[at + 4 * i:at + 4 * i + 4], "little", signed=True) for i in range(6)]
    return at, dict(zip(("screen_w", "screen_h", "wide_x", "wide_y", "nudge_x", "nudge_y"), v))
_slot = None


def emu_slot():
    """Wait for one of EMU_SLOTS (default 8) emulator slots shared by every session on
    this machine, and hold it until the process exits. One emulator takes about 380 MB,
    and scripts that start 8-15 at once in several sessions at the same time made the
    system kill VS Code with every session in it. The kernel drops the lock on exit,
    crash included. EMU_SLOTS=0 turns the limit off."""
    global _slot
    n = int(os.environ.get("EMU_SLOTS", "8"))
    if _slot is not None or n <= 0:
        return
    import fcntl, time
    d = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "build", ".emu-slots")
    os.makedirs(d, exist_ok=True)
    while True:
        for i in range(n):
            f = open(os.path.join(d, str(i)), "w")
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                _slot = f
                return
            except OSError:
                f.close()
        time.sleep(0.2)


def boot(state=None, rom="rom/ffta2.nds", frames=3):
    emu_slot()
    emu = DeSmuME(); emu.open(rom); emu.volume_set(0)
    if state:
        emu.savestate.load_file(state)
        # re-inject the hook code: BLOB if given, else the blob inside the ROM
        b = open(os.environ["BLOB"], "rb").read() if os.environ.get("BLOB") else rom_blob(rom)
        if b:
            b += bytes(-len(b) % 4)
            for i in range(0, len(b), 4):
                emu.memory.write_long(blob_addr(rom) + i, int.from_bytes(b[i:i+4], "little"))
            # the mod's variables start at zero, as they did when they sat in the blob
            at, n = rom_bss(rom)
            for i in range(0, n, 4):
                emu.memory.write_long(at + i, 0)
            at, x = rom_extra(rom)              # and its large data, loaded into that room
            for i in range(0, len(x), 4):
                emu.memory.write_long(at + i, int.from_bytes(x[i:i+4], "little"))
            # and re-apply the code patches (hooks) the state's RAM predates, or undo the
            # ones it carries that this ROM lacks (patch.py --no-hooks, ticket 02)
            R = regions.REGIONS[region(rom)]
            clean = open(regions.rom_path(region(rom)), "rb").read()
            size = int.from_bytes(clean[0x2C:0x30], "little") - 0x18      # the static ARM9 binary, without its autoload list
            new = open(rom, "rb").read()[0x4000:0x4000 + size]
            old = clean[0x4000:0x4000 + size]
            mod = open(os.environ.get("STATE_ROM", mod_rom(rom)), "rb").read()[0x4000:0x4000 + size]
            for i in range(0, len(new), 4):
                if (new[i:i+4] != old[i:i+4] or mod[i:i+4] != old[i:i+4]) and i != R["arena_lo"] - 0x02000000:   # keep the state's heap start
                    emu.memory.write_long(0x02000000 + i, int.from_bytes(new[i:i+4], "little"))
    for _ in range(frames): emu.cycle(False)
    return emu


def save_clean(emu, path, tries=240, at=BLOB_ADDR):
    """Save a state at a frame where the CPU is not inside the mod's code (program counter
    and live stack), so the state also runs on later builds, whose code has moved.
    Returns how many frames were waited, or None if every frame was inside (saved anyway)."""
    m, r = emu.memory.unsigned, emu.memory.register_arm9
    inside = lambda v: at <= v < at + 0x8000
    for n in range(tries):
        sp = r.sp & 0xFFFFFFFC
        stack = [m.read_long(a) for a in range(sp, min(sp + 0x400, 0x027E3F80), 4)] if 0x027E0000 <= sp < 0x027E4000 else []
        if not inside(r.pc & 0xFFFFFFFF) and not inside(r.lr & 0xFFFFFFFF) and not any(inside(v) for v in stack):
            emu.savestate.save_file(path)
            return n
        emu.cycle(False)
    emu.savestate.save_file(path)
    return None
