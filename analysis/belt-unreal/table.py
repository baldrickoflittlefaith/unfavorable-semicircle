"""table.py R20.npz OUT.tsv : the table of ⊕BELT 20 with whole sizes. The low bytes are read; the high byte of a single size is weak, so the plainest solution is taken: every size lies in 173 to 428 (the one range of 256 that holds most call boxes of version 4.8) unless the positions force a larger one, at a cost of PEN.
Test of that: the same with ranges begun elsewhere, and the positions of the middle row and of the last."""
import sys, numpy as np
from lib import w8
r = np.load(sys.argv[1]); O = r["O"]; D = r["D"]; n = len(O); c = lambda d, s: np.minimum((d/s)**2, 30.)
def solve(lo, pen=12., sig=(3, 3, 3.5, 3, 3), beam=3000):
    ob = lambda p, k: c(w8((p & 255)-O[k, 2]), sig[2])+c(w8((p >> 8 & 255)-O[k, 3]), sig[3])
    p = (np.arange(256)[:, None]+256*(round(O[0, 3])+np.arange(-9, 10))[None] % 65536).ravel()+(round(O[:, 4].mean()) << 16); C = ob(p, 0); H = []
    for k in range(n-1):
        f = np.argsort(C)[:beam]; p, C = p[f], C[f]; s0 = np.arange(round(O[k, 0])-9, round(O[k, 0])+10); b = lo+(s0-lo) % 256; s = (b[:, None]+256*np.arange(-1, 6)).ravel(); cs = (c(s0-O[k, 0], sig[0])[:, None]+pen*(np.arange(-1, 6) != 0)+0*b[:, None]).ravel()+c((s >> 8)-O[k, 1], 6.); m = s > 0; s, cs = s[m], cs[m]; q = (p[:, None]+s).ravel(); cc = (C[:, None]+cs).ravel(); d = np.lexsort((cc, q)); d = d[np.r_[True, q[d][1:] != q[d][:-1]]]; t = cc[d]+ob(q[d], k+1); g = np.argsort(t)[:beam]; H.append((p, s, d[g])); p, C = q[d[g]], t[g]
    j = int(C.argmin()); P = [int(p[j])]; S = []; best = float(C[j])
    for pp, s, d in H[::-1]: i, l = divmod(int(d[j]), len(s)); S.append(int(s[l])); P.append(int(pp[i])); j = i
    return np.array(S[::-1]), np.array(P[::-1]), best
np.set_printoptions(linewidth=170)
for lo in (45, 109, 173, 237, 301): S, P, b = solve(lo); print(f"sizes from {lo} to {lo+255}: cost {b:.0f}, exceptions {int(((S < lo) | (S > lo+255)).sum())}, span {P[-1]-P[0]}")
S, P, b = solve(173); print("sizes", S); print("first position %d, last %d (the third byte is %.1f +- %.1f on average, one unit is 65,536)" % (P[0], P[-1], O[:, 4].mean(), O[:, 4].std()))
d = [w8(O[:, 2]-(P & 255)), w8(O[:, 3]-(P >> 8 & 255)), w8(O[:-1, 0]-(S & 255))]; print("middle miss of position byte 1, byte 2, size byte 1:", [round(float(np.median(abs(x))), 1) for x in d], "| steps in which position + size gives the next position within 8 of 256 in the low byte: %d of %d" % ((abs(w8(O[1:, 2]-O[:-1, 2]-O[:-1, 0])) <= 8).sum(), n-1))
print("places that must be zero in Unreal 4, middle and spread:", {k: (round(float(np.median(D[:, k])), 1), round(float(D[:, k].std()), 1)) for k in (27, 28, 29, 30, 44, 45, 46, 49, 50, 55, 57, 59, 61, 63, 65, 67)}); print("flags (8 = can be undone in the editor): middle %.1f" % np.median(D[:, 43]))
with open(sys.argv[2], "w") as f:
    f.write("row\tsize\tposition\tname_number\tclass\n"); [f.write(f"{i}\t{S[i] if i < n-1 else ''}\t{P[i]}\t{round(D[i, 39]) % 256+256*(round(D[i, 40]) % 256)}\t{round(D[i, 23])}\n") for i in range(n)]
