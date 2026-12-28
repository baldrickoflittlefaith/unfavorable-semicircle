"""fib.py FILES... : step 9a and 9c on public packages. Only counts and distances are printed. (A first form printed the strings held by 40 packages or more; labels of strangers' projects were among them, so it was taken out.)"""
import sys, re, os, struct, collections
up = lambda w: bytes(c+1 for c in w.encode()).decode("latin1").encode("utf-16le"); K = [up("FindInBlueprintManager"), up("K2Node_CallFunction"), up("EdGraphSchema_K2")]; ver = collections.defaultdict(collections.Counter); D = collections.defaultdict(collections.Counter); voc = collections.Counter(); gaps = collections.Counter(); raw = 0
for d in sys.argv[1:]:
    for r, _, fs in os.walk(d):
        for f in fs:
            p = os.path.join(r, f)
            if os.path.islink(p) or not 2000 < os.path.getsize(p) < 60e6: continue
            b = open(p, "rb").read()
            if b[:4] != b"\xc1\x83\x2a\x9e": continue
            v = struct.unpack("<iii", b[4:16])[2]; ver[v]["packages"] += 1; raw += "FindInBlueprintManager".encode("utf-16le") in b
            if K[0] not in b: continue
            ver[v]["with the namespace"] += 1; ver[v]["with K2Node_CallFunction"] += K[1] in b; i = b.find(K[0]); j = b.rfind(K[0]); seg = b[max(0, i-40):j+4000]; q = seg[(max(0, i-40)-i) % 2:] if 0 else seg
            o = 0 if (i-max(0, i-40)) % 2 == 0 else 1; ch = seg[o:]; ch = ch[:len(ch)//2*2]; u = struct.unpack("<%dH" % (len(ch)//2), ch); s = bytes((c-1) % 256 if 0 < c < 257 else 255 for c in u); L = [(m.start(), m.group()) for m in re.finditer(rb"[\x20-\x7e]{4,}(?=\x00)", s)]; seen = set()
            for (a, x), (a2, y) in zip(L[:-1], L[1:]): gaps[a2-a-len(x)] += 1
            P = {}
            for a, x in L:
                seen.add(x)
                if x.startswith(b"K2Node_") or x == b"EdGraphNode_Comment": P = (a, len(x))
                if x == b"EdGraphSchema_K2" and P: D[v][a-P[0]-P[1]] += 1; P = {}
            voc.update(seen)
print("version | packages | with the namespace moved by one | with K2Node_CallFunction in the index | commonest distances class to schema")
for v in sorted(ver): 
    if ver[v]["with the namespace"]: print(v, ver[v]["packages"], ver[v]["with the namespace"], ver[v]["with K2Node_CallFunction"], D[v].most_common(5))
print("the namespace in plain two-byte letters:", raw, "packages"); t = sum(gaps.values()); print("gaps between strings:", [(k, round(n/t, 3)) for k, n in gaps.most_common(8)])
