"""waves.py IN OUT : the wave of every record at three places per byte (straight and cubic interpolation), with the first reading of its bytes. AppReadiness from IN/dates.npz; SettingSync found by its public name. -> OUT/w.npz. Prints counts and misfits only."""
import sys, os, glob, uuid; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../golden-again"); sys.dont_write_bytecode = True
IN, OUT = sys.argv[1:3]; sys.argv = [sys.argv[0], IN]
import numpy as np; import date as dt; from head import find; from place_t import u, KNOWN
A, B = -100, 440; P = np.arange(A, B); X = np.arange(-30, 336, 1/3)
FA = dict(dt.FIX); GS = np.frombuffer(uuid.UUID("83d6e83b-900b-48a3-9835-57656b6f6474").bytes_le, "u1").astype("f8")
KS = np.r_[u("Microsoft-Windows-SettingSync"), GS, u("Microsoft-Windows-SettingSync/Debug")]
FS = {a: b for a, b in FA.items() if a < 183}
for i, s in ((12, 28), (14, 58), (16, 70)): FS[42+4*i] = s
FS.update({199+i: b for i, b in enumerate(KS)})
if __name__ == "__main__":
    q3 = np.load(IN+"/filter3.npz"); g = np.arange(-560, 560.001, .05); NF = q3["NF"]; c = q3["c"]; fine = np.arange(0, 1.02, .0005)+.00025; resp = np.interp(fine, NF, c[:len(NF)], right=0); k0 = np.array([(np.cos(np.pi*fine*x)*resp).sum()*.0005 for x in g]); K = np.interp(X[:, None]-P[None], g, k0); S = c[-1]
    m0 = np.load(IN+"/dates.npz")["M"]; Z = []; Zc = []; V = []; T = []; RUN = []; ge = []
    def cub(y, s):
        h = s.astype(int); t = s-h; a, b, c_, d = y[h-1], y[h], y[h+1], y[h+2]; return b+.5*t*(c_-a+t*(2*a-5*b+4*c_-d+t*(3*(b-c_)+d-a)))
    lin = lambda y, s: y[s.astype(int)]*(1-s+s.astype(int))+y[s.astype(int)+1]*(s-s.astype(int))
    for f in sorted(glob.glob(IN+"/fit_*.npz")):
        q = np.load(f); v = np.nan_to_num(q["v"]); y = q["y"].astype("f8"); R = float(q["R"]); p = float(q["p"]); r = int(f[-9:-4]); L = [(int(a[1]), a[4], 0) for a in m0[m0[:, 0] == r] if a[3] <= 1.3]
        for k, _ in find(q["v"]):
            if k < 150 or k+B > len(v) or np.sqrt(((v[k+273:k+343]-KS[74:])**2).mean()) > 4: continue
            ge.append(v[k+257:k+273]-GS); w = v[k+P].copy(); fx = np.array([FS.get(a, -1) for a in P]); w[fx >= 0] = fx[fx >= 0]; m = K@w+S; reg = ((X > 46) & (X < 108)) | (X > 204); best = min((np.sqrt((((lin(y, (k+p+d+X)/R*4410)-m)[reg & (m > 2) & (m < 250)])**2).mean()), d) for d in np.arange(-.1, .101, .02)); L.append((k, best[1], 1))
        for k, d, t in L:
            if k+A < 0 or k+B > len(v): continue
            s = (k+p+d+X)/R*4410; F = (FA, FS)[t]; w = v[k+P].copy(); fx = np.array([F.get(a, -1) for a in P]); w[fx >= 0] = fx[fx >= 0]; Z.append(lin(y, s)); Zc.append(cub(y, s)); V.append(w); T.append(t); RUN.append(r)
    Z, Zc, V, T, RUN = map(np.array, (Z, Zc, V, T, RUN)); at = lambda a: a-A; L = V[:, [at(a) for a in (8, 16, 17, 18, 19, 20)]]; grp = -np.ones(len(L), int); n = 0
    for i in range(len(L)):
        if grp[i] < 0: s = (grp < 0) & (T == T[i]) & (abs(L-L[i]) < 7).all(1); grp[s] = n; n += 1
    np.savez(OUT+"/w.npz", Z=Z, Zc=Zc, V=V, T=T, RUN=RUN, grp=grp); ge = np.array(ge); md = np.median(ge, 0)+GS; rng = np.random.default_rng(1)
    print("AppReadiness %d records (%d different), SettingSync %d (%d different)" % ((T == 0).sum(), len(set(grp[T == 0])), (T == 1).sum(), len(set(grp[T == 1]))))
    print("SettingSync's 16-byte number from memory against the median reading at +257: rms %.2f, per record median %.2f; best of 2,000 shuffled orders %.1f" % (np.sqrt(((md-GS)**2).mean()), np.median(np.sqrt((ge**2).mean(1))), min(np.sqrt(((md-rng.permutation(GS))**2).mean()) for _ in range(2000))))
