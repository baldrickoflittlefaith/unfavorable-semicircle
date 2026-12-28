"""packages.py FILES... : two-byte text in public Unreal packages. Prints counts and public class names only."""
import sys, re, struct, collections, os
tot = collections.Counter(); where = []
for d in sys.argv[1:]:
    for r, _, fs in os.walk(d):
        for f in fs:
            p = os.path.join(r, f)
            if os.path.islink(p) or not 2000 < os.path.getsize(p) < 60e6: continue
            with open(p, "rb") as h:
                if h.read(4) != b"\xc1\x83\x2a\x9e": continue
                b = b"\xc1\x83\x2a\x9e"+h.read()
            v = struct.unpack("<iii", b[4:16]); tot["packages"] += 1; tot["version", v[2]] += 1; w = "K2Node_CallFunction"; a, u = b.count(w.encode()), b.count(w.encode("utf-16le")); tot["one byte a letter"] += a > 0; tot["two bytes a letter"] += u > 0; n = sum(len(m.group())//2 for m in re.finditer(rb"(?:[\x20-\x7e]\0){6,}", b)); tot["with 200 or more two-byte letters"] += n >= 200
            if u: where.append((v[2], u, n, len(b), b.find(w.encode("utf-16le")), b.count("K2Node_".encode("utf-16le"))))
print(tot); print("version, places of the word in two bytes, letters of two bytes, size, first place, K2Node_ names:"); [print(x) for x in sorted(where)[:40]]; print(len(where))
