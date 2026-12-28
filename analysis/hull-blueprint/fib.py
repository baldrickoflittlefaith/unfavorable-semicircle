"""fib.py HEADS : where two-byte JSON text stands in public packages: how many of each version hold it, where its end lies against the start of the object data (hdr), what tag name precedes it. Prints no file text except property words seen in 20 packages or more. Run: python3 -I fib.py HEADS"""
import sys, os, struct, collections, re
H = sys.argv[1]; C = collections.Counter(); N = collections.Counter(); gap = collections.defaultdict(list); W = collections.Counter(); lens = collections.defaultdict(list); tag = collections.Counter(); ends = collections.Counter()
for f in os.listdir(H):
    if "." in f: continue
    b = open(H+"/"+f, "rb").read()
    if b[:4] != b"\xc1\x83\x2a\x9e" or b"K2Node" not in b: continue
    v = struct.unpack_from("<i", b, 12)[0]; N[v] += 1
    best = None
    for m in re.finditer(rb'(?:[\x09\x0a\x0d\x20-\x7e]\0){100,}', b):
        t = m.group().decode("utf-16le")
        if '":' in t: best = m if best is None or len(m.group()) > len(best.group()) else best
    if best is None: continue
    t = best.group().decode("utf-16le"); C[v] += 1; lens[v].append(len(t)); q = b[max(0, best.start()-24):best.start()]; tag[re.sub(rb"[^ -~]", b".", q)[-16:-4].decode()] += 1
    nc = struct.unpack_from("<i", b, 20+0)[0]; leg = struct.unpack_from("<i", b, 4)[0]; n = struct.unpack_from("<i", b, 20)[0]; p = 24
    for _ in range(n if 0 <= n < 50 else 0):
        p += 20
        if leg >= -5: k = struct.unpack_from("<i", b, p)[0]; p += 4+(k if k >= 0 else -2*k)
    hdr = struct.unpack_from("<i", b, p)[0]; gap[v].append(hdr-best.end()); ends[re.sub(r"\w+", "w", t[-12:])] += 1
    for w in set(re.findall(r'"([A-Za-z_]{2,30})":', t)): W[w] += 1
for v in sorted(N): 
    if N[v] >= 5: print("version", v, "Blueprints", N[v], "with two-byte JSON", C[v], "| letters, middle", sorted(lens[v])[len(lens[v])//2] if lens[v] else "-", "| from its end to the object data, middle", sorted(gap[v])[len(gap[v])//2] if gap[v] else "-", sorted(gap[v])[:3], sorted(gap[v])[-3:])
print(tag.most_common(8)); print(ends.most_common(5)); print([w for w in W.most_common(60) if w[1] >= 20])
