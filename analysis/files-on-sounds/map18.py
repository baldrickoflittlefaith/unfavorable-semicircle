"""map18.py WORK AUDIO.npy : step 3. BELT 18 (left) round 92.75 and 106.02 s on the maps of the Starter Content. AUDIO: BELT 18 at 44,100 a second, two channels (sn-clock/au)."""
import sys, pickle, numpy as np
from collections import Counter
W = sys.argv[1]; x = np.load(sys.argv[2], mmap_mode="r"); ST = [s for s in pickle.load(open(W+"/two/streams.pkl", "rb")) if s["name"].startswith("BELT 18")]; V = {f"BELT 18 {v[1]} {v[2]:.2f}": v for v in pickle.load(open(W+"/../sn-clock/BE/values.pkl", "rb")) if v[0] == "BE18"}
B = np.memmap(W+"/c.bin", "u1", "r"); I = [l.rstrip("\n").split("\t") for l in open(W+"/c.tsv")]; MAP = [r for r in I if r[4].endswith("21bb796881d4467fb9876de7a0854bb13705eeb3") and "stock" in r[4]][0]; F = np.asarray(B[int(MAP[0]):int(MAP[0])+int(MAP[1])]); h = F.astype("i1").astype("f8")
cc = lambda a, b: float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else np.nan
for s in ST:
    nm = s["name"]; v = s["v"].astype("f8"); _, c, a, d, r, _ = V[nm]; n = len(v)
    k = np.lib.stride_tricks.sliding_window_view(h, 512); w = v[128:640]-v[128:640].mean() if n > 700 else None
    if w is None: print(nm, n, "values, too short"); continue
    q = np.zeros(len(k))
    for i in range(0, len(k), 1 << 16): g = k[i:i+(1 << 16)]; q[i:i+(1 << 16)] = (g@w)/np.maximum(g.std(1)*512**.5, 60)/np.linalg.norm(w)
    p = int(q.argmax()); z = q.copy(); z[max(0, p-300):p+300] = -1; print(f"{nm}: {n} values at {r:.2f} a second; best byte {p-128} ({q[p]:.3f}), next place {int(z.argmax())-128} ({z.max():.3f}), places 1 to 40 off: {max(q[p-40:p].max(), q[p+1:p+41].max()):.3f}; reversed {max(((k[i:i+65536]@w[::-1])/np.maximum(k[i:i+65536].std(1)*512**.5, 60)/np.linalg.norm(w)).max() for i in range(0, len(k), 65536)):.3f}")
    p -= 128; print("   whole sound", round(cc(v, h[p:p+n]), 3), "| by 128 values:", [round(cc(v[i:i+128], h[p+i:p+i+128]), 2) for i in range(0, n-127, 128)])
    y = np.asarray(x[:, "LR".index(c)], "f8"); t = np.arange(len(y)); best = max(((cc(np.interp((a+.004)*44100+(o+np.arange(n))*44100/r, t, y), h[p:p+n]), o) for o in np.arange(-6, 6, .1))); e = int(.5*r); i = np.arange(-e, n+e); u = np.interp((a+.004)*44100+(best[1]+i)*44100/r, t, y); ok = (i+p >= 0) & (i+p < len(h)); g = np.where(ok, h[np.clip(i+p, 0, len(h)-1)], 0); L = [(int(i[j]), round(cc(u[j:j+128], g[j:j+128]), 2)) for j in range(0, len(i)-127, 128)]; print("   read again from the wave: %.3f at start %.1f; further out (value: likeness):" % best, " ".join("%d:%.2f" % q for q in L if -1500 < q[0] < n+1500))
    st = F[p:p+n].tobytes(); H = {}
    for lab, piece in (("whole", st), ("first half", st[:n//2]), ("second half", st[n//2:])):
        o = []; al = B
        for r2 in I:
            pass
        H[lab] = piece
    zeros = Counter(st).most_common(3); print("   the stretch: %d different bytes, most common %s, zeros %.0f%%" % (len(set(st)), [(k, c) for k, c in zeros], 100*st.count(0)/n)); pickle.dump(H, open(W+"/two/st_%s.pkl" % nm.replace(" ", "_"), "wb"))
    for lab, piece in H.items():
        hit = []
        for r2 in I:
            z = int(r2[1])
            if z < len(piece): continue
            o = B[int(r2[0]):int(r2[0])+z].tobytes().find(piece) if z < 9e7 else -1
            if o >= 0: hit.append((r2[4].split("/")[-1][:12], z, o))
        print("   byte for byte,", lab, ":", len(hit), "files", hit[:14])
