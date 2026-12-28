"""stretch18.py WORK : what surrounds the stretch of BELT 18 in the seven public maps that hold it: how far do they agree byte for byte, which kind of object is it in (the export table of each package gives start, size and class by its number; only class names of the engine are printed)."""
import sys, struct, numpy as np
W = sys.argv[1]; B = np.memmap(W+"/c.bin", "u1", "r"); I = [l.rstrip("\n").split("\t") for l in open(W+"/c.tsv")]; D = {}
for r in I:
    n = r[4].split("/")[-1]
    if n[:12] in ("21bb796881d4", "4a73ecca3f39", "8486932e2bbd", "955a19ee266f", "99ce86364db6", "e8be0f316dcd", "f2e55e3de9d9") and "stock" in r[4]: D[n[:12]] = B[int(r[0]):int(r[0])+int(r[1])].tobytes()
a = D["21bb796881d4"]; st = a[986899:987750]; P = {k: v.find(st) for k, v in D.items()}; print("places", P, "| in the same file again:", [k for k, v in D.items() if v.find(st, P[k]+1) >= 0])
lo = 0; ref = np.frombuffer(a, "u1")
for k, v in D.items():
    v = np.frombuffer(v, "u1"); p, q = P["21bb796881d4"], P[k]; m = min(p, q); x = ref[p-m:p][::-1] == v[q-m:q][::-1]; b = int(np.argmin(x)) if not x.all() else m; e = min(len(ref)-p, len(v)-q); y = ref[p:p+e] == v[q:q+e]; f = int(np.argmin(y)) if not y.all() else e; print(k, "agrees with the first from", -b, "to", f, "bytes round the stretch")
def names_exports(b):
    s = struct.unpack_from; o = 4; leg, _ue3, ver, lic = s("<4i", b, 4); o = 20; n, = s("<i", b, o); o += 4
    for _ in range(n):
        o += 8 if leg == -2 else 20
        if -5 <= leg <= -3: l, = s("<i", b, o); o += 4+(l if l >= 0 else -2*l)
    head, = s("<i", b, o); o += 4; l, = s("<i", b, o); o += 4+(l if l >= 0 else -2*l); flags, nc, no = s("<Iii", b, o); o += 12
    if ver >= 459: o += 8
    ec, eo, ic, io = s("<4i", b, o); N = []; p = no
    for _ in range(nc):
        l, = s("<i", b, p); p += 4; N.append(b[p:p+l-1].decode("latin1") if l >= 0 else b[p:p-2*l-2].decode("utf-16le", "replace")); p += l if l >= 0 else -2*l
    IM = [s("<7i", b, io+28*i) for i in range(ic)]; EX = [s("<17i", b, eo+68*i) for i in range(ec)]; return ver, N, IM, EX
for k, b in D.items():
    try:
        ver, N, IM, EX = names_exports(b); p = P[k]; e = [x for x in EX if x[7] <= p < x[7]+x[6]] or [x for x in EX if x[8] <= p < x[8]+x[7]]
        for x in e[:2]: c = x[0]; cl = N[IM[-c-1][5]] if c < 0 else "(own class)"; print(k, "version", ver, "exports", len(EX), "| the stretch lies in an object of class", cl, "size and start fields", x[6:9], "place in it", p-(x[7] if x[7] <= p < x[7]+x[6] else x[8]))
        if not e: print(k, "version", ver, "exports", len(EX), "no object found; last object ends at", max(x[7]+x[6] for x in EX), "of", len(b))
    except Exception as z: print(k, "not read:", type(z).__name__)
