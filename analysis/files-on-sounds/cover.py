"""cover.py CORPUS_WITH_DOUBLES CORPUS WORK RESULT.npz : how much of a sound does one file explain on one line? For every piece over 0.7 its file is laid along the whole sound at the place and rate given by that piece: windows of 256 values every 128, 3 places either way. Prints for each sound the best three files."""
import sys, os
sys.argv = sys.argv[:5]; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "judge.py")).read().split("if __name__")[0])
def sheet(s, a, file, byte, d=0, n=256, hop=128):
    v = s["v"]; T = np.arange(0, max(1, len(v)-n+1), hop); f = s["fmt"]; pb = per_byte(f); sd = np.array([v[t:t+n].std() for t in T]); r = []
    if f in TAB and d == 0:               # whole at once
        m = H*s["step"]+8; o, L = int(I0[file][0]), int(I0[file][1]); b0 = int(byte)-a-m; q = np.zeros(len(v)+2*m, "u1"); lo, hi = max(b0, 0), min(b0+len(q), L); q[lo-b0:hi-b0] = B0[o+lo:o+hi]; h = np.convolve(TAB[f][q].astype("f8"), kern(s["cut"], s["step"]), "same")
        for t in T:
            w = v[t:t+n].astype("f8"); w = w-w.mean(); g = np.lib.stride_tricks.sliding_window_view(h[m+t-3:m+t+n+3], n); g = g-g.mean(1, keepdims=True); r.append(float(((g@w)/np.maximum(np.linalg.norm(g, axis=1), .3*n**.5)/max(np.linalg.norm(w), 1e-9)).max()))
        return T, sd, np.array(r)
    fs = 1 if d == 0 else -1; return T, sd, np.array([like(s, int(t), file, byte+fs*(t-a)/pb, n, back=d == 1) for t in T])
if __name__ == "__main__":
    best = {}; done = set()
    for i in np.argsort(-R["v"]):
        if R["v"][i] < .7: break
        j = int(R["j"][i]); d = int(R["d"][i]); s = ST[int(M[j][0])]; f = s["fmt"]
        if s["name"].startswith(("OURS", "S15 199018", "PER")): continue
        fi, by = place(R["a"][i], f); a = int(M[j][1]); key = (int(M[j][0]), int(fi), int(round(by*per_byte(f)-(a if d == 0 else -a)))//4, d)
        if key in done or sum(k[0] == key[0] for k in ()) > 0: continue
        done.add(key); L = best.setdefault((s["name"], f), [])
        if len(L) >= 120: continue
        if len(s["v"]) > 700000: s = dict(s, v=s["v"][max(0, a-20000):a+20000]); a = min(a, 20000)
        T, sd, r = sheet(s, a, int(fi), by, d); ok = sd > np.median(sd)/4; e = ok & (r >= .7); k = np.flatnonzero(e)
        L.append((e.sum()/max(1, ok.sum()), int(e.sum()), int(ok.sum()), int(T[k[0]]) if len(k) else 0, int(T[k[-1]]+256) if len(k) else 0, len(s["v"]), d, name(int(fi)), int(by), a, float(np.median(r[ok])), int(fi)))
    import pickle as pk; pk.dump(best, open(W+"/cover.pkl", "wb"))
    for k, L in sorted(best.items(), key=lambda t: (t[0][0].split()[0], -max(x[0] for x in t[1]))):
        L.sort(key=lambda x: (-x[0], -x[1])); print("%-30s %-5s" % k, "; ".join("%.0f%% (%d of %d windows, values %d to %d of %d%s) %s byte %d at value %d, middle %.2f" % (100*x[0], *x[1:6], " BACK" if x[6] else "", *x[7:11]) for x in L[:2]))
