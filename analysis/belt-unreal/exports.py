"""exports.py OUT.pkl DIR... : from every held Unreal package only numbers are kept: file version, length held, and the export table (class, outer, name number, flags, size, position) with its row length. No names, no paths.
The table is found by its own rule, not through the header: rows of 60 to 104 bytes in which position + size = next position. Run: python3 -I exports.py OUT.pkl DIR..."""
import sys, os, struct, pickle, hashlib, numpy as np
out = {}; seen = set(); n = 0
for d in sys.argv[2:]:
    for r, _, fs in os.walk(d):
        for f in fs:
            try: b = open(r+"/"+f, "rb").read()
            except OSError: continue
            if b[:4] != b"\xc1\x83\x2a\x9e" or len(b) < 400: continue
            h = hashlib.sha1(b).hexdigest()
            if h in seen: continue
            seen.add(h); n += 1; best = None
            for m in (68, 72, 60, 64, 76, 80, 84, 88, 92, 96, 100, 104):
                for ph in range(4):
                    a = np.frombuffer(b[ph:len(b)-(len(b)-ph) % 4], "<u4").astype("i8"); k = m//4
                    if len(a) < 4*k: continue
                    s, p = a[:-1], a[1:]; ok = (s[:-k-0]+p[:-k] == p[k:]) & (s[:-k] > 0) & (p[:-k] > 0) & (s[k:] > 0) & (s[:-k] < 1 << 27)
                    if ok.sum() < 3: continue
                    # longest chain in steps of k
                    for c in range(k):
                        g = np.r_[0, ok[c::k], 0]; e = np.flatnonzero(np.diff(g)); L = e[1::2]-e[::2]
                        if len(L) and L.max() >= 3 and (best is None or L.max() > best[0]): j = L.argmax(); best = (int(L.max()), m, ph+4*(c+k*int(e[2*j])), None)
            v = struct.unpack_from("<iii", b, 4)
            if best:
                L, m, o, _ = best; R = [struct.unpack_from("<iiiii", b, o+m*i-16) + struct.unpack_from("<II", b, o+m*i) if o+m*i >= 24 else (0,)*7 for i in range(L+1) if o+m*i+8 <= len(b)]; out[f] = (v, len(b), m, o, np.array(R, "i8"))
            else: out[f] = (v, len(b), 0, 0, None)
pickle.dump(out, open(sys.argv[1], "wb")); T = [x for x in out.values() if x[2]]; print("packages", n, "with a table", len(T), "rows of", {m: sum(x[2] == m for x in T) for m in sorted({x[2] for x in T})}, "rows in all", sum(len(x[4]) for x in T))
