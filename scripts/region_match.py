#!/usr/bin/env python3
"""Find the mod's USA addresses (docs/symbols.tsv, hook.c, patch.py) in another version of the game.

usage: region_match.py UNPACKED_OTHER OUT.tsv   (UNPACKED_OTHER made by nds_unpack.py; USA is unpacked/)

Code is matched by 6-word windows with branch offsets and pointers masked; data words by
reading the same literal-pool slot in the other binary.  Main binary and autoload sections
only: overlay addresses come out as "none" and need a look by hand (ticket 44).
"""
import sys, struct, re, json, collections
W = 6
def load(path):
    a = open(path + "/arm9.bin", "rb").read()
    mp = None
    for m in re.finditer(re.escape(struct.pack("<I", 0xDEC00621)), a):
        c = m.start() - 0x1C
        l0, l1 = struct.unpack_from("<2I", a, c)
        if l1 - 0x02000000 == len(a) and 0 < l1 - l0 < 100: mp = c
    print("module params at", hex(mp))
    ls, le, astart, bss_s, bss_e = struct.unpack_from("<5I", a, mp)
    base = 0x02000000
    segs = [(base, a[:astart - base])]
    off = astart - base
    al = []
    for e in range(ls - base, le - base, 12):
        ram, size, bss = struct.unpack_from("<3I", a, e)
        segs.append((ram, a[off:off + size])); al.append((ram, size, bss)); off += size
    return dict(segs=segs, bss=(bss_s, bss_e), autoload=al, astart=astart, code=json.load(open(path + "/rom.json"))["gamecode"])
def mask(w):
    if (w & 0x0E000000) == 0x0A000000: return w & 0xFF000000
    if 0x01FF0000 <= w < 0x02400000: return 0xFFFFFFFF
    return w
def words(seg):
    ram, b = seg
    n = len(b) // 4
    return ram, struct.unpack_from("<%dI" % n, b)
def index(rom):
    idx = collections.defaultdict(list); raw = {}
    for seg in rom["segs"]:
        ram, ws = words(seg)
        m = [mask(w) for w in ws]
        for i in range(len(m) - W + 1):
            idx[tuple(m[i:i + W])].append(ram + 4 * i)
        for i, w in enumerate(ws): raw[ram + 4 * i] = w
    return idx, raw
us = load("unpacked"); tg = load(sys.argv[1])
ui, uraw = index(us); ti, traw = index(tg)
amap = {}
for k, v in ui.items():
    if len(v) == 1 and len(ti.get(k, ())) == 1: amap[v[0]] = ti[k][0]
tot = sum(len(v) for v in ui.values())
print("game code", tg["code"], " bss", [hex(x) for x in tg["bss"]], "(US", [hex(x) for x in us["bss"]], ")")
print("autoload US", [(hex(a), hex(b), hex(c)) for a, b, c in us["autoload"]]); print("autoload   ", [(hex(a), hex(b), hex(c)) for a, b, c in tg["autoload"]])
print("US 6-word windows: %d, with one twin in target: %d (%.1f%%)" % (tot, len(amap), 100.0 * len(amap) / tot))
deltas = collections.Counter(amap[a] - a for a in amap)
print("distinct shifts:", len(deltas), "most common:", [(d, n) for d, n in deltas.most_common(8)])
skeys = sorted(amap)
import bisect
def mapcode(a):
    a &= ~3
    hits = set(amap[s] + (a - s) for s in range(a - 4 * (W - 1), a + 4, 4) if s in amap)
    if len(hits) == 1: return hits.pop(), "exact"
    if len(hits) > 1: return None, "conflict"
    i = bisect.bisect(skeys, a)
    if 0 < i < len(skeys):
        p, n = skeys[i - 1], skeys[i]
        if amap[p] - p == amap[n] - n and a - p < 0x200 and n - a < 0x200: return a + amap[p] - p, "near"
    return None, "none"
# data: literal-pool vote
lit = collections.defaultdict(collections.Counter)
for a, w in uraw.items():
    if 0x01FF0000 <= w < 0x02400000:
        t, how = mapcode(a)
        if how == "exact" and t in traw: lit[w][traw[t]] += 1
def incode(rom, a):
    return any(r <= a < r + len(b) for r, b in rom["segs"])
def mapany(a, kind):
    if kind != "data" and incode(us, a):
        t, how = mapcode(a)
        if t is not None:
            same = mask(uraw.get(a & ~3, 0)) == mask(traw.get(t, 1))
            return t, how + ("" if same else "/word-differs")
        if kind in ("func", "site"): return None, how
    c = lit.get(a)
    if c:
        (t, n), = c.most_common(1)
        return t, "literal x%d%s" % (n, "" if len(c) == 1 else " (of %d values!)" % len(c))
    # base+offset: nearest lower literal-known address within 0x400
    for d in range(4, 0x1000, 4):
        c = lit.get(a - d)
        if c and len(c) == 1: return list(c)[0] + d, "literal-0x%x" % d
    return None, "none"
syms = {}
for l in open("docs/symbols.tsv"):
    f = l.rstrip("\n").split("\t")
    if len(f) >= 3 and f[0].startswith("0x"): syms[int(f[0], 16)] = (f[1], f[2])
extra = set()
for fn in ("src/hook.c", "scripts/patch.py"):
    for m in re.findall(r"0x0[0-9A-Fa-f]{7}\b", open(fn).read()):
        v = int(m, 16)
        if 0x01FF0000 <= v < 0x02400000 and v not in syms: extra.add(v)
for v in extra: syms[v] = ("code?" if incode(us, v) else "data", "(unnamed, in hook.c/patch.py)")
res = collections.Counter(); out = []
for a in sorted(syms):
    kind, name = syms[a]
    t, how = mapany(a, "data" if kind == "data" else kind)
    cls = how.split(" ")[0].split("-")[0]
    res[(kind, cls)] += 1
    out.append("%08x\t%s\t%s\t%s\t%s\t%s" % (a, kind, name, "%08x" % t if t else "-", ("%+d" % (t - a)) if t else "", how))
open(sys.argv[2], "w").write("\n".join(out) + "\n")
for k in sorted(res): print(k, res[k])
print("total", len(syms))
