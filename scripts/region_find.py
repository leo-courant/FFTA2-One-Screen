#!/usr/bin/env python3
"""Find a USA address in another version of the game, function by function (ticket 44).

usage: region_find.py UNPACKED_OTHER ADDR...          one line per address
       region_find.py UNPACKED_OTHER --show ADDR [N]  both versions' code around it, side by side
       region_find.py UNPACKED_OTHER --other ADDR [N] the other version's code at its own address

UNPACKED_OTHER is made by nds_unpack.py (USA is unpacked/).  The USA function holding ADDR
(work/decomp/functions.tsv) is lined up with the other version's code around the places
where region_match.py's windows agree (difflib on the words, branch offsets and pointers
masked), so an address inside a function that has changed a little is still found.
Output: us, other, how ("same": the word there is the same after masking; "moved": lined
up, the word differs; "?": not lined up, the nearest lined-up neighbours are given).
Main binary and autoload sections (ITCM) only.
"""
import bisect
import collections
import difflib
import os
import struct
import sys

W = 6
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(path):
    a = open(os.path.join(path, "arm9.bin"), "rb").read()
    mp = 0xBA0
    ls, le, astart = struct.unpack_from("<3I", a, mp)
    base = 0x02000000
    segs = [(base, a[:astart - base])]
    off = astart - base
    for e in range(ls - base, le - base, 12):
        ram, size, bss = struct.unpack_from("<3I", a, e)
        segs.append((ram, a[off:off + size]))
        off += size
    raw = {}
    for ram, b in segs:
        for i, w in enumerate(struct.unpack_from("<%dI" % (len(b) // 4), b)):
            raw[ram + 4 * i] = w
    return raw


def mask(w):
    if w is None:
        return None
    if (w & 0x0E000000) == 0x0A000000:
        return w & 0xFF000000
    if 0x01FF0000 <= w < 0x02400000 or 0x027E0000 <= w < 0x027E4000:
        return 0xFFFFFFFF
    return w


class Finder:
    def __init__(self, other):
        self.us, self.tg = load(os.path.join(ROOT, "unpacked")), load(other)
        idx = lambda raw: self._index(raw)
        ui, ti = idx(self.us), idx(self.tg)
        self.anchor = {v[0]: ti[k][0] for k, v in ui.items() if len(v) == 1 and len(ti.get(k, ())) == 1}
        self.keys = sorted(self.anchor)
        self.funcs = []
        p = os.path.join(ROOT, "work", "decomp", "functions.tsv")
        for line in open(p).read().splitlines()[1:]:
            f = line.split("\t")
            self.funcs.append((int(f[0], 16), (int(f[1], 16) | 3) + 1))
        self.starts = [f[0] for f in self.funcs]

    @staticmethod
    def _index(raw):
        idx = collections.defaultdict(list)
        for a in raw:
            ws = tuple(mask(raw.get(a + 4 * i)) for i in range(W))
            if None not in ws:
                idx[ws].append(a)
        return idx

    def span(self, a):
        """The USA function holding a, as (start, end); a stretch around a when none does."""
        i = bisect.bisect(self.starts, a) - 1
        if i >= 0 and self.funcs[i][0] <= a < self.funcs[i][1] + 0x40:     # + its literal pool
            end = self.funcs[i + 1][0] if i + 1 < len(self.funcs) else self.funcs[i][1]
            return self.funcs[i][0], min(end, self.funcs[i][0] + 0x4000)
        return a - 0x100, a + 0x100

    def lineup(self, a):
        """{usa address: other address} for the words of a's function that line up."""
        fs, fe = self.span(a)
        deltas = collections.Counter(self.anchor[k] - k for k in self.keys[bisect.bisect_left(self.keys, fs - 0x400):bisect.bisect(self.keys, fe + 0x400)])
        if not deltas:
            return {}, (fs, fe)
        best = {}
        for d, _ in deltas.most_common(3):
            lo, hi = fs + d - 0x300, fe + d + 0x300
            u = [mask(self.us.get(x)) for x in range(fs, fe, 4)]
            t = [mask(self.tg.get(x)) for x in range(lo, hi, 4)]
            sm = difflib.SequenceMatcher(None, u, t, autojunk=False)
            m = {}
            for blk in sm.get_matching_blocks():
                if blk.size >= 3:
                    for k in range(blk.size):
                        m[fs + 4 * (blk.a + k)] = lo + 4 * (blk.b + k)
            if len(m) > len(best):
                best = m
        return best, (fs, fe)

    def find(self, a):
        w = a & ~3
        m, (fs, fe) = self.lineup(w)
        if w in m:
            return m[w] + (a & 3), "same", m
        # between two lined-up words that moved by the same amount: the word changed, the place did not
        before = [k for k in m if k < w]
        after = [k for k in m if k > w]
        if before and after:
            p, n = max(before), min(after)
            if m[p] - p == m[n] - n:
                return w + m[p] - p + (a & 3), "moved", m
        return None, "?", m


def dis(raw, at, n):
    import capstone
    md = capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_ARM)
    out = []
    for a in range(at, at + 4 * n, 4):
        w = raw.get(a)
        if w is None:
            out.append((a, "--"))
            continue
        ins = list(md.disasm(struct.pack("<I", w), a))
        out.append((a, "%s %s" % (ins[0].mnemonic, ins[0].op_str) if ins else ".word 0x%08x" % w))
    return out


def main():
    other = sys.argv[1]
    f = Finder(other)
    args = sys.argv[2:]
    if args[0] == "--other":          # the other version's own code at one of its addresses
        for x, text in dis(f.tg, int(args[1], 16) & ~3, int(args[2]) if len(args) > 2 else 32):
            print("%08X  %s" % (x, text))
        return
    if args[0] == "--show":
        a = int(args[1], 16)
        n = int(args[2]) if len(args) > 2 else 16
        t, how, m = f.find(a)
        print("0x%08X -> %s (%s)" % (a, "0x%08X" % t if t else "-", how))
        fs, fe = f.span(a)
        lo = max(fs, (a & ~3) - 4 * n)
        for x, text in dis(f.us, lo, 2 * n + 1):
            y = m.get(x)
            other_text = dis(f.tg, y, 1)[0][1] if y else ""
            print("%s %08X  %-38s %s  %s" % (">" if x == a & ~3 else " ", x, text[:38], "%08X" % y if y else "   --   ", other_text[:38]))
        return
    for s in args:
        a = int(s, 16)
        t, how, m = f.find(a)
        fs, fe = f.span(a)
        print("0x%08X\t%s\t%s\t(function 0x%08X: %d of %d words line up)" % (a, "0x%08X" % t if t else "-", how, fs, len(m), (fe - fs) // 4))


if __name__ == "__main__":
    main()
