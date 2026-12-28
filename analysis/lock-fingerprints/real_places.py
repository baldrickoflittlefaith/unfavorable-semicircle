"""Do tukkek's places coincide with true file marks in the two programs that LOCK plays? Check D of CHECKS.txt. The programs are only read
as numbers, never run; only counts, places and the public names of resource types are printed.
  nice python3 -I -B real_places.py LOCK.log Hearthstone.exe DOOM3.exe > real_places.txt"""
import re, struct, sys, numpy as np
H, D = (open(f, "rb").read() for f in sys.argv[2:4]); rng = np.random.default_rng(1)
log, name = [], ""
for line in open(sys.argv[1]):
    if m := re.match(r"Searching: (\w+)", line): name = m[1]
    if m := re.match(r"(\d+)/\d+ @ ([\d,]+)", line): log.append((name, int(m[2].replace(",", "")), int(m[1])))
END = 1644.74 * 480
def span(p, n, which):                     # bytes of the program heard during bits p to p+n; both run backwards
    a, b = p * 100, (p + n) * 100
    if which == "H": return 11236451 - b / 32, 11236451 - a / 32
    return len(D) - (b - 2.64 * 48000) / 32.697826, len(D) - (a - 2.64 * 48000) / 32.697826
TYPES = {1: "cursor picture", 2: "bitmap", 3: "icon picture", 5: "dialog", 6: "strings", 9: "accelerators", 10: "data", 12: "cursor directory", 14: "ICON DIRECTORY", 16: "version", 24: "manifest"}
def parts(d):                              # sections and resources of a program
    pe, = struct.unpack_from("<I", d, 60); n, = struct.unpack_from("<H", d, pe + 6); o, = struct.unpack_from("<H", d, pe + 20); magic, = struct.unpack_from("<H", d, pe + 24)
    s = [struct.unpack_from("<8sIIII", d, pe + 24 + o + 40 * i) for i in range(n)]; raw = lambda r: next(r - va + rp for _, vs, va, rs, rp in s if va <= r < va + max(vs, rs))
    rva, = struct.unpack_from("<I", d, pe + 24 + (96 if magic == 0x10b else 112) + 16); base = raw(rva); out = []
    def walk(q, path):
        a, b = struct.unpack_from("<HH", d, base + q + 12)
        for i in range(a + b):
            k, v = struct.unpack_from("<II", d, base + q + 16 + 8 * i)
            if v >> 31: walk(v & 0x7fffffff, path + [k])
            else: r, z = struct.unpack_from("<II", d, base + v); out.append((TYPES.get(path[0], "other"), raw(r), z))
    walk(0, []); return [(nm.rstrip(b"\0").decode(), rp, rp + rs) for nm, vs, va, rs, rp in s], sorted(out, key=lambda t: t[1])
def find(d, p): return [m.start() for m in re.finditer(re.escape(p), d, re.S)]
MARKS = {"PE": b"MZ", "JPG": b"\xff\xd8\xff\xe0", "GZIP": b"\x1f\x8b", "BZIP": b"BZ", "ICO": b"\0\0\1\0", "TXTa": b"\xff\xfe\0\0"}
hits = [(p, n) for _, p, n in log]
for w, title, d in (("H", "Hearthstone.exe", H), ("D", "DOOM3.exe", D)):
    lo, hi = span(END, 0, w)[0], min(len(d), span(0, 0, w)[1]); sec, res = parts(d); print(f"\n{title}: {len(d):,} bytes, heard: bytes {lo:,.0f} to {hi:,.0f}")
    print("  byte patterns in the whole file / in the part heard:", {k: (len(q := find(d, m)), sum(lo <= i < hi for i in q)) for k, m in MARKS.items()})
    true = {"ICON DIRECTORY": [r[1] for r in res if r[0] == "ICON DIRECTORY"], "icon or cursor picture": [r[1] for r in res if r[0] in ("icon picture", "cursor picture")], "bitmap": [r[1] for r in res if r[0] == "bitmap"],
            "PNG": find(d, b"\x89PNG\r\n\x1a\n"), "JPG": find(d, b"\xff\xd8\xff"), "GZIP with method 8": find(d, b"\x1f\x8b\x08"), "BZh": [m.start() for m in re.finditer(rb"BZh[1-9]1AY&SY", d)], "PE header": [i for i in find(d, b"MZ") if i + 64 < len(d) and (e := struct.unpack_from("<I", d, i + 60)[0]) < 4096 and d[i + e:i + e + 4] == b"PE\0\0"]}
    print("  true files or pictures inside, whole / heard:", {k: (len(v), sum(lo <= i < hi for i in v)) for k, v in true.items()})
    marks = sorted((i, k) for k, v in true.items() for i in v if lo <= i < hi)
    print("  heard at (minutes:seconds):", [(k, "%d:%04.1f" % divmod(((11236451 - i) * 32 / 48000) if w == "H" else 2.64 + (len(D) - i) * 32.697826 / 48000, 60)) for i, k in reversed(marks)][:40])
    M = np.array([i for i, _ in marks]) if marks else np.array([-1e9])
    def touch(shift=0): return sum(bool(((M >= a - 16) & (M <= b + 16)).any()) for p, n in hits for a, b in [span((p + shift) % END, n, w)])
    c = [touch(rng.integers(1, int(END))) for _ in range(1000)]
    print(f"  logged places that touch one of these beginnings (within 16 bytes): {touch()} of {len(hits)}; at 1,000 random shifts mean {np.mean(c):.2f}, highest {max(c)}")
    def where(b):
        for t, q, z in res:
            if q <= b < q + z: return f"{t} {z:,} bytes at {q:,}"
        return "section " + next((s[0] for s in sec if s[1] <= b < s[2]), "?")
    tally = {}
    for k, p, n in log:
        a, b = span(p, n, w); u = where((a + b) / 2) if (a + b) / 2 < len(d) else "zeros or nothing"; tally.setdefault(u, {}); tally[u][k] = tally[u].get(k, 0) + 1
        if k in ("JPG", "ICO", "PE"): print(f"    {k} at bit {p:,}, {p / 480 // 60:.0f}:{p / 480 % 60:05.2f}: bytes {a:,.0f} to {b:,.0f}, in {u}; byte pattern of the mark within: {MARKS[k] in d[max(0, int(a) - 16):int(b) + 16]}")
    print("  where the logged places lie:"); [print("   ", u, v) for u, v in sorted(tally.items(), key=lambda t: -sum(t[1].values()))]
def places(d, thr=.4):                      # the best case: one byte = one height = one bit, inverted, cut at 0.4
    b = (1 - np.frombuffer(d, "u1") / 255 >= thr).astype("u1").tobytes(); return {k: [m.start() for m in re.finditer(b"(?=" + bytes(int(c) for c in bin(int.from_bytes(b"\1" + v, "big"))[3:]) + b")", b)] for k, v in MARKS.items()}
print("\nPOSITIVE CONTROL. The best case, one byte = one height, no loss: the rule used on the programs themselves")
for title, d in (("Hearthstone.exe", H), ("DOOM3.exe", D)):
    q = places(d); print(f"  {title}: marks given by the rule", {k: len(v) for k, v in q.items()}, "| of the true byte patterns, given at the same place:", {k: len(set(q[k]) & set(find(d, m))) for k, m in MARKS.items()}, "of", {k: len(find(d, m)) for k, m in MARKS.items()})
ico = b"\0\0\1\0\1\0\x10\x10\0\0\1\0\x18\0h\3\0\0\x16\0\0\0(\0\0\0" + b"\x10\0\0\0 \0\0\0" ; jpg = b"\xff\xd8\xff\xe0\0\x10JFIF\0\1\1" + bytes(20)
for t, d in (("a true icon's first 34 bytes", ico), ("a true JPG's first 33 bytes", jpg)):
    b = (1 - np.frombuffer(d, "u1") / 255 >= .4).astype(int); print(f"  {t} become the bits", "".join(map(str, b)), "| searched for:", bin(int.from_bytes(b"\1" + d[:4], "big"))[3:])
