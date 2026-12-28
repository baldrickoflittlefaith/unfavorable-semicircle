"""shift.py STRANDS.pkl PUB.pkl : numbers of entries in strands 25, 8, 60 against public lists. Marks: CHECKS.txt, step 8"""
from entry_numbers import *
KEYS = {w.encode() for w in FIELDS} - {b"NativeName"}
def keys(n):
    f = FR[n]; h = {x[3]: x for x in heads(n)}; out = []
    for i in range(len(f) - 1):
        if f[i][2] and f[i][2][0] == MAN and f[i + 1][2] and f[i + 1][0] - f[i][1] < 8: x = h.get(f[i][0]); out.append((f[i + 1][2][0], x[1] if x else np.nan, x[2] if x else np.nan, f[i][0]))
    return out
for n, start, occ, at in ((25, b"Description", None, 0), (25, b"SchemaName", b"0D550275", 891), (25, b"SchemaName", b"85B233A8", 3116), (8, b"SchemaName", b"CA056A9F", 688), (8, b"SchemaName", b"B5B1DB0D", 1507), (8, b"SchemaName", b"BEB82810", 2319), (60, b"SchemaName", b"BEB82810", 247)):
    K = keys(n)
    for i0 in (1364, 1369, 380):
        e = entries(q[i0][1]); P = [(x[0], x[4]) for x in e if x[4] in KEYS]
        if occ is None: p0 = next(i for i, x in enumerate(P) if x[1] == start)
        else: g = next(x[0] for x in e if x[5].startswith(occ)); p0 = min(i for i, x in enumerate(P) if x[1] in KEYS and x[0] > g)
        k0 = next((i for i, x in enumerate(K) if x[3] > at and (x[0] == start or at)), None)
        if k0 is None: continue
        d = []; hi = []; i, j = k0, p0; j += next((t for t in range(6) if P[p0 + t][1] == K[k0][0]), 0); same = skip = 0
        while i < len(K) and j < len(P):
            if K[i][0] == P[j][1]:
                same += 1
                if np.isfinite(K[i][1]): d.append((K[i][1] - P[j][0]) % 256); hi.append(K[i][2])
                i += 1; j += 1
            else:
                nx = next((t for t in range(1, 4) if j + t < len(P) and P[j + t][1] == K[i][0]), None)
                if nx is None: break
                j += nx; skip += 1
        d = np.array(d); c = (d - np.median(d) + 128) % 256 - 128; print("strand %d on list %d from %s: %d fields in order (%d missed in the sound), numbers read %d, shift modulo 256: %.1f, spread %.1f, error of the mean %.1f; second byte %.1f, error %.1f" % (n, i0, occ.decode() if occ else start.decode(), same, skip, len(d), np.median(d) + c[abs(c) < 20].mean(), c.std(), c[abs(c) < 20].std() / len(d) ** .5, np.median(hi), np.std(hi) / len(hi) ** .5))
