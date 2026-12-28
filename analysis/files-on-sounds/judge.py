"""judge.py CORPUS_WITH_DOUBLES CORPUS WORK RESULT.npz [OUT.tsv] : the marks of CHECKS.txt for every target. FIND: over 0.8 and the next 512 values at the predicted place at 0.6 or more. LINE: three pieces or more at 0.5 in one file, as far apart as in the sound. File names are printed by package and base name only."""
import sys, os, pickle, numpy as np
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formats import *
C0, C, W, RF = sys.argv[1:5]; out = open(sys.argv[5], "w") if len(sys.argv) > 5 else None
I0 = [l.rstrip("\n").split("\t") for l in open(C0+".tsv")]; SHA = {r[2]: k for k, r in enumerate(I0)}; B0 = np.memmap(C0+".bin", "u1", "r"); I = [l.rstrip("\n").split("\t") for l in open(C+".tsv")]; S0 = np.array([int(r[0]) for r in I]); ST = pickle.load(open(W+"/streams.pkl", "rb")); z = np.load(W+"/pieces.npz"); M = z["M"]; R = dict(np.load(RF))
H = 40; IDX = np.array([SHA[r[2]] for r in I]); OFF = np.array([int(r[6]) for r in I])
def place(a, f):       # unit place in the corpus -> file, byte in the file
    b = to_byte(np.asarray(a), f); k = np.searchsorted(S0, b, "right")-1; return IDX[k], b-S0[k]+OFF[k]
def kern(cut, step): d = np.arange(-H, H+1); k = np.sinc(cut*d)*np.cos(np.pi*d/(2*H+2))**2; o = np.zeros(2*H*step+1); o[::step] = k/k.sum(); return o
def like(s, a, file, byte, n=512, back=False, slack=3, rev=False):
    """likeness of the sound's values a to a+n with the file from the given byte on, best of +-slack places. back: the sound reversed; rev: the file reversed about the same bytes"""
    f = s["fmt"]; pb = per_byte(f); w = s["v"][a:a+n]
    if a < 0 or len(w) < n or w.std() == 0: return np.nan
    byte = int(round(byte)); m = H*s["step"]+slack+4; lead = 4000 if f == "vox" else 0; o, L = int(I0[file][0]), int(I0[file][1]); b0 = int(byte-np.ceil(m/pb)-lead); b1 = int(byte+np.ceil((n+m)/pb)+2)
    b0 -= (byte-b0) % 2 if f[:3] == "s16" else 0
    q = np.zeros(b1-b0, "u1"); lo, hi = max(b0, 0), min(b1, L)
    if hi <= lo: return np.nan
    q[lo-b0:hi-b0] = B0[o+lo:o+hi]; h = heights(q, f if f[:3] != "s16" else "s16a").astype("f8"); h = np.convolve(h, kern(s["cut"], s["step"]), "same"); c = int(round((byte-b0)*pb)); w = w[::-1] if back else w; w = w.astype("f8")
    if f == "vox": k = np.ones(41)/41; h = h-np.convolve(h, k, "same"); w = w-np.convolve(np.pad(w, 20, mode="edge"), k, "valid")
    best = -1.
    for d in range(-slack, slack+1):
        g = h[c+d:c+d+n]; g = g[::-1] if rev else g
        if len(g) == n and g.std() > .3: best = max(best, float(np.corrcoef(g, w)[0, 1]))
    return best
def name(k): p = I0[k][4].split("/"); return p[0]+"/"+p[1][:28]+"/.../"+p[-1]
def follow(s, a, file, byte, d, n=512):
    pb = per_byte(s["fmt"]); f = 1 if d == 0 else -1; r = [like(s, a+q*n, file, byte+f*q*n/pb, n, back=d == 1) for q in (1, -1)]; return r
if __name__ == "__main__":
    T = defaultdict(list); [T[(ST[int(m[0])]["name"] if not ST[int(m[0])]["name"].startswith(("BELT", "RATE", "OURS")) else " ".join(ST[int(m[0])]["name"].split()[:2]) if ST[int(m[0])]["name"][0] != "R" else "RATE", ST[int(m[0])]["fmt"])].append(j) for j, m in enumerate(M) if R["top"][j].max() > 0]
    byj = defaultdict(list); [byj[int(j)].append(i) for i, j in enumerate(R["j"])]; rows = []
    for (nm, f), J in sorted(T.items()):
        G = defaultdict(list)                       # pieces that differ in their start of reading only count once
        for j in J: G[(ST[int(M[j][0])]["name"], int(M[j][1]))].append(j)
        best = []; finds = []; bestb = []
        for key, js in G.items():
            for d, lst in ((0, best), (1, bestb)):
                js2 = [j for j in js if d == 0 or M[j][3] == 1]
                if not js2: continue
                j = max(js2, key=lambda j: R["top"][j][d]); lst.append((R["top"][j][d], j)); v = R["top"][j][d]
                if v > .8:
                    fi, by = place(R["tw"][j][d], f); s = ST[int(M[j][0])]; a = int(M[j][1]); fo = follow(s, a, fi, by, d, s["n"]); ctl = like(s, a, fi, by, s["n"], back=d == 0), like(s, a, fi, by, s["n"], back=d == 1, rev=True); finds.append((v, d, fo, ctl, s["name"], a, name(fi), int(by), max(x for x in fo+[-1] if x == x) >= .6))
        lines = {}
        for d in (0, 1):
            Q = defaultdict(list)
            for j in J:
                for i in byj[j]:
                    if R["d"][i] == d:
                        fi, by = place(R["a"][i], f); Q[(ST[int(M[j][0])]["name"], int(fi))].append((int(M[j][1]), float(by*per_byte(f)), float(R["v"][i])))
            L = []
            for (sn, fi), q in Q.items():
                if len({a for a, _, _ in q}) < 3: continue
                q = np.array(q)
                for a, p, v in q[np.argsort(-q[:, 2])[:40]]:
                    da = q[:, 0]-a; ok = np.abs(q[:, 1]-p-(da if d == 0 else -da)) <= 8+.003*np.abs(da); u = len(set(q[ok, 0]))
                    if u >= 3: L.append((u, round(float(q[ok, 2].mean()), 2), name(fi), int(p/per_byte(f)), int(a)))
            lines[d] = sorted(L, reverse=True)[:1]
        b = sorted((x for x, _ in best), reverse=True); c = sorted((x for x, _ in bestb), reverse=True); good = [x for x in finds if x[8]]
        c = c or [0.]; rows.append((nm, f, len(G), sum(x > .8 for x in b), b[0], float(np.median(b)), sum(x > .8 for x in c), c[0], float(np.median(c)), len([x for x in good if x[1] == 0]), len([x for x in good if x[1] == 1]), lines[0], lines[1]))
        print("%-32s %-7s %3d pieces | fwd >.8: %2d best %.3f middle %.3f | back >.8: %2d best %.3f middle %.3f | with next piece: %d fwd, %d back | line %s | back %s" % rows[-1], flush=True)
        for x in sorted(good, key=lambda x: -x[0])[:4 if not nm.startswith("KNOWN") else 2]: print("      %.3f dir %d next/before %s controls (sound rev, file rev) %.2f %.2f | %s value %d | %s byte %d" % (x[0], x[1], np.round(x[2], 2), *x[3], *x[4:8]))
        for x in sorted([x for x in finds if not x[8]], key=lambda x: -x[0])[:1]: print("      (no neighbour) %.3f dir %d next/before %s | %s value %d | %s byte %d" % (x[0], x[1], np.round(x[2], 2), *x[4:8]))
        if out: out.write("\t".join(map(str, rows[-1]))+"\n")
