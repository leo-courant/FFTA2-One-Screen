#!/usr/bin/env python3
"""The versions of the game the mod is built for, and where each USA address is in them.

The mod's sources name every game address as it is in the USA version (the one the
decompile and docs/symbols.tsv describe).  docs/regions.tsv gives the same place in the
other versions; Addr(region) looks it up, and header(region) writes the table as C macros
for src/hook.c (GA(0x0201EA60) -> GA_0x0201EA60).  Standard library only.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLE = os.path.join(ROOT, "docs", "regions.tsv")

# code: the ROM header's game code.  rom: where the clean dump is kept (not in git).
# blob_addr: the main heap's start, where the mod's code goes (ADR 0001).
# arena_lo: the literal holding it.  rom_sha1, arm9_sha1: the clean dump and its ARM9 binary.
REGIONS = {
    "us": {"code": "A6FE", "name": "USA", "rom": "rom/ffta2.nds",
           "rom_sha1": "7ec7646c527be6af87e3c7ab0ed454f952842001",
           "arm9_sha1": "5c3408b37808cdf6590a5dcf466fa4c4a6fc7bce",
           "blob_addr": 0x02143E20, "arena_lo": 0x02007F44},
    "eu": {"code": "A6FP", "name": "Europe", "rom": "rom/ffta2-eu.nds",
           "rom_sha1": "09a4a90eb05d187e7cd896497866d58da36353b0",
           "arm9_sha1": "c6d7818ec4528be8c31d2cc74de55d31cf070141",
           "blob_addr": 0x02143E20, "arena_lo": 0x02007F44},
    "jp": {"code": "A6FJ", "name": "Japan", "rom": "rom/ffta2-jp.nds",
           "rom_sha1": "2b640ad9c7e6c5945bd93c2d9b24b657acfda1bc",
           "arm9_sha1": "e79abace36edae02cbbeb39a929b64e550151b49",
           "blob_addr": 0x02143C20, "arena_lo": 0x02007F40,
           # the save data in memory (USA 0x0212B000-0x0212E400) has the same layout 0xF40 higher (ticket 58)
           "save_shift": 0xF40},
}
BY_CODE = {r["code"]: k for k, r in REGIONS.items()}


def region_of(rom):
    """The region key ("us", "eu", "jp") of a ROM, given its path or its bytes; None if it
    is not a version of the game we know."""
    head = rom[:16] if isinstance(rom, (bytes, bytearray)) else open(rom, "rb").read(16)
    return BY_CODE.get(head[12:16].decode("latin-1"))


def rom_path(region):
    return os.path.join(ROOT, REGIONS[region]["rom"])


def table():
    """[(us, {"eu": addr or None, "jp": ...}, name)] from docs/regions.tsv."""
    rows, cols = [], None
    for line in open(TABLE):
        f = line.rstrip("\n").split("\t")
        if line.startswith("#") or not line.strip():
            continue
        if cols is None:
            cols = f
            continue
        there = {c: (int(v, 16) if v.startswith("0x") else None) for c, v in zip(cols[1:-1], f[1:-1])}
        rows.append((int(f[0], 16), there, f[-1]))
    return rows


class Addr:
    """g = Addr("eu"); g(0x0204B514) -> 0x0204B51C.  A USA address the table lacks, or
    one not found yet in that version, is an error naming it."""

    def __init__(self, region):
        self.region = region
        self.map = {us: (us if region == "us" else there.get(region)) for us, there, _ in table()}
        self.names = {us: name for us, _, name in table()}

    def __call__(self, us):
        v = self.map.get(us, KeyError)
        if v is KeyError:
            raise SystemExit("0x%08X is not in docs/regions.tsv: add a line for it" % us)
        if v is None:
            raise SystemExit("0x%08X (%s) has not been found in the %s version yet (docs/regions.tsv)"
                             % (us, self.names.get(us) or "?", REGIONS[self.region]["name"]))
        return v


def header(region):
    """src/hook.c's addresses for this version, as C macros."""
    out = ["/* made by scripts/regions.py from docs/regions.tsv: %s */" % REGIONS[region]["name"],
           "#define REGION_%s 1    /* for a record's field that sits elsewhere in this version */" % region.upper()]
    for us, there, name in table():
        v = us if region == "us" else there.get(region)
        if v is not None:               # one not found yet fails the compile only if hook.c uses it
            out.append("#define GA_0x%08X 0x%08X%s" % (us, v, "  /* %s */" % name if name else ""))
    return "\n".join(out) + "\n"
