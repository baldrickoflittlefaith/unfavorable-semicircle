"""zlib_version.py FILE SECOND: which version of zlib's notice stands there? Own values and own drift (functions of second.py), all released notices of inflate and deflate; rivals = notices with the wrong pair of version and year. Miss in units of 1/128."""
import sys, subprocess, numpy as np, io, contextlib
argv = sys.argv; sys.argv = ["second.py", argv[1], argv[2], "-"]; OUT = io.StringIO()
with contextlib.redirect_stdout(OUT): exec(open(__file__.rsplit("/", 1)[0]+"/second.py").read())
print("\n".join(OUT.getvalue().split("\n")[:2])); REL = {"1.0.4": 1996, "1.1.0": 1998, "1.1.1": 1998, "1.1.2": 1998, "1.1.3": 1998, "1.1.4": 2002, "1.2.1": 2003, "1.2.2": 2004, "1.2.3": 2005, "1.2.4": 2010, "1.2.5": 2010, "1.2.6": 2012, "1.2.7": 2012, "1.2.8": 2013}
R = []
for ver in REL:
    for y in sorted(set(REL.values())):
        for name in ("inflate", "deflate"):
            t = f" {name} {ver} Copyright 1995-{y} "+("Mark Adler " if name == "inflate" else "Jean-loup Gailly and Mark Adler "); c = np.frombuffer(t.encode(), "u1"); h, h1 = T[c ^ 128], T[(c ^ 128)-1]
            for i in range(n-len(c)):
                w = hi[i:i+len(c)]; s = savgol_filter(np.clip(w-np.where(np.abs(w-h1-np.median(w-h)) < np.abs(w-h-np.median(w-h)), h1, h), -25, 25), 15, 1); m = np.minimum(np.abs(w-s-h), np.abs(w-s-h1)); R.append((float(np.sqrt((np.minimum(m, 60)**2).mean())), t, i, REL[ver] == y))
R.sort(); i0 = R[0][2]; seen = []
for m, t, i, real in R:
    if t not in [s[1] for s in seen]: seen.append((m, t, i, real))
print("best notices:"); [print("  %.2f units at value %d  %s %s" % (m, i, repr(t), "" if real else "(no such pair)")) for m, t, i, real in seen[:8]]
print("best more than 3 values away: %.2f" % min(r[0] for r in R if abs(r[2]-i0) > 3)); c = np.frombuffer(seen[0][1].encode(), "u1"); w = hi[i0:i0+len(c)]
print("heights read (drift left in):", np.round(w).astype(int).tolist()); print("heights of the notice       :", np.round(T[c ^ 128]).astype(int).tolist())
# digits one by one: the drift from the characters that all versions share, a parabola through the 9 nearest of them; the unknown digits are not used
t = " inflate ?.?.? Copyright 1995-???? Mark Adler "; k = np.array([q for q in range(len(t)) if t[q] != "?"]); w = hi[i0:i0+len(t)]; c = np.frombuffer(t.encode(), "u1"); h, h1 = T[c ^ 128], T[(c ^ 128)-1]; dr = np.full(len(t), np.median(w[k]-h[k]))
for _ in range(20):
    e = np.where(np.abs(w-dr-h1) < np.abs(w-dr-h), w-h1, w-h); e2 = dr.copy()
    for q in range(len(t)): j = k[k != q]; j = j[np.argsort(np.abs(j-q))[:9]]; e2[q] = np.polyval(np.polyfit(j-q, e[j], 2), 0)
    dr = e2
print("digits, drift from the shared characters only; typical miss of those %.2f units" % float(np.sqrt(np.mean((e-dr)[k]**2))))
for q in [q for q in range(len(t)) if t[q] == "?"]:
    g = w[q]-dr[q]; o = sorted([(abs(g-T[(48+a) ^ 128]), str(a)) for a in range(10)]+[(abs(g-T[((48+a) ^ 128)-1]), f"{a} (one lower)") for a in range(10)]); print("  character", q+1, "height %.1f" % g, "| nearest:", ", ".join(f"{b} {a:.1f} off" for a, b in o[:5]))
# one lower or not, from the low byte just before each high byte (second.py: lo, its drift dr there is overwritten here, so it is made again)
lo = v[p::2]; ld = np.zeros(len(lo))
for it in range(12): u = LOW[np.abs((lo-ld)[:, None]-LOW[None]).argmin(1)]; ld = savgol_filter(np.clip(lo-u, -60, 60), 21 if it < 6 else 11, 2)
lb = np.array([254, 255, 0, 1, 2, 3, 4, 5])[np.abs((lo-ld)[:, None]-LOW[None]).argmin(1)]; print("heights of low bytes 254 255 0..5:", np.round(LOW, 1).tolist())
for name, off in (("low byte before", 0 if p == 0 else -1), ("low byte after (control)", 1 if p == 0 else 0)):
    neg = np.array([lb[i0+q+off] >= 254 for q in range(len(t))]); ok = [(bool(abs(w[q]-dr[q]-h1[q]) < abs(w[q]-dr[q]-h[q])) == bool(neg[q])) for q in k if abs(h[q]-h1[q]) > 4]
    print(f"{name}: agrees for {sum(ok)} of {len(ok)} shared characters whose two heights differ by over 4 units")
    print("   negative at the digits:", {q+1: bool(neg[q]) for q in range(len(t)) if t[q] == "?"})
