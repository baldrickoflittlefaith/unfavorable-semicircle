"""kind.py VDIR: which kind of number do SLIM's groups of four hold? Marks in CHECKS.txt, part 2. VDIR from read.py."""
import sys, numpy as np; sys.path.insert(0, __file__.rsplit("/", 1)[0]+"/../locus-values"); from decode import law
V = sys.argv[1] if len(sys.argv) > 1 else "."; R = np.array([8, -87, -128, -79.])
def groups(nm):
    x = (np.load(f"{V}/{nm}.npy")[:204656].astype("f8")+np.load(f"{V}/{nm}m.npy")[1:204657])/2 if False else np.load(f"{V}/{nm}.npy").astype("f8")
    s = [np.abs(x[p:p+(len(x)-p)//4*4].reshape(-1, 4)-R).max(1) for p in range(4)]; p = int(np.argmax([(d < 8).mean() for d in s])); return p, x[p:p+(len(x)-p)//4*4].reshape(-1, 4)
if __name__ == "__main__":
    for nm in ("SLIM0", "SLIM1"):
        p, G = groups(nm); n = len(G); print(f"\n{nm}: first whole group starts at value {p}, {n} groups; places a b c d"); rest = np.abs(G-R).max(1) < 8; full = np.abs(G-129).max(1) < 8; o = ~rest & ~full; print(" resting %.3f full %.3f other %.3f; resting group mean" % (rest.mean(), full.mean(), o.mean()), G[rest].mean(0).round(1), "full mean", G[full].mean(0).round(1))
        for q in (0, 1, 5, 25, 50, 75, 95, 99, 100): print("  percentile", q, "all", np.percentile(G, q, axis=0).round(0), "other", np.percentile(G[o], q, axis=0).round(0))
        print(" spread of the others", G[o].std(0).round(1), "likeness between places (others)"); print(np.corrcoef(G[o].T).round(2))
        for a in range(4): print("  P1: place", "abcd"[a], "is under another by over 12: %.4f of all, %.4f of others" % (((G[:, [a]]-G) < -12).any(1).mean(), ((G[o][:, [a]]-G[o]) < -12).any(1).mean()), "| P2: at the top %.3f of others" % (G[o][:, a] > 121).mean())
        for a in range(4): h = np.sort(np.bincount(np.clip(G[o][:, a].round()+140, 0, 290).astype(int)))[::-1]/o.sum(); print("  P3: place", "abcd"[a], "codes that hold 95% of the others:", int(np.searchsorted(np.cumsum(h), .95))+1)
        e = np.abs(G[o].max(1)-G[o].min(1)); print("  four values equal within 8: %.3f of others" % (e < 8).mean())
        print("  likeness to the group k on, each place:"); H = G-G.mean(0)
        for k in (1, 2, 3, 4, 5, 6, 7, 8, 12, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096): print("   ", k, np.round((H[:-k]*H[k:]).mean(0)/H.var(0), 2))
        x = G.ravel(); print("  heights: share of neighbouring other groups within 8 codes in all places:", end=" ")
        for l in ("u8", "s8", "alaw", "ulaw"):
            L = law(l); s = np.argsort(L); mid = (L[s][1:]+L[s][:-1])/2; b = s[np.searchsorted(mid, x)].reshape(-1, 4); d = np.abs(np.diff(b, axis=0)).max(1) <= 8; print(l, "%.3f" % d[o[1:] & o[:-1]].mean(), end="  ")
        print()
