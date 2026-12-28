"""lines_all.py DONE.txt OUT_LINES.txt OUT_FOLD.txt : for every sound (1) single rates from 6 to 60 a second, no list: R and five bands over up to 600 s in one phase (peaks.py), at most 2 parts; the ten strongest that are not on the coders' lattice (a whole number of 1/8 to 1/1 of the MP3's 38.28 or the coder's 43.07 or 46.88 a second, or of 50/8), and whether one is a length of SoundTouch within 0.3 sample; (2) for sounds not yet in DONE.txt, the fold of constants.py on the same 2 parts."""
import sys, time; from constants import *
def lattice(f, sr): return any(abs(f/(b/q)-round(f/(b/q)))*(b/q) < .004 for b in (44100/1152, sr/1024, 44100/1024, 48000/1024, 50.) for q in (1, 2, 3, 4, 5, 6, 8, 9))
if __name__ == "__main__":
    done = {tuple(l.split()[:2]) for l in open(sys.argv[1])}; o1 = open(sys.argv[2], "w"); o2 = open(sys.argv[3], "w")
    for n, c, sr, ch, d, f in table():
        t0 = time.time(); sr, ch, d = int(sr), min(2, int(ch)), float(d); same = None; T = {}; S = {}
        z = sorted((pathlib.Path("SCRATCH/hidden-pieces/scan")).glob("%s_[01].npz" % n.replace("/", "~")))
        if not z: continue
        at = np.unique(np.concatenate([np.load(p)["at"] for p in z])); L = min(600., d); starts = [0.] if d <= 700 else sorted({float(min(at[len(at)//8], d-L)), float(min(at[len(at)*5//8], d-L))})
        for a in starts:
            x = read(P/f, a, L, ch, sr)
            if ch == 2 and same is None and x.std() > 1e-3: same = np.corrcoef(x[:, ::7])[0, 1] > .9995
            for s in range(ch):
                if (s and same) or x[s].std() < 2e-4: continue
                y = x[s].astype(float); e = np.flatnonzero(np.abs(y) > 1e-4); y = y[e[0]:e[-1]+1]
                if len(y) < 8*sr: continue
                C = curves(y, sr, h); N = 1 << int(np.ceil(np.log2(600*sr/h))+1); fr = sr/h/N; A = 0
                for v in C.values(): q = np.abs(np.fft.rfft(v*np.hanning(len(v)), N))**2; w = int(2/fr); m = len(q)//w; bg = np.interp(np.arange(len(q)), np.arange(m)*w+w/2, np.median(q[:m*w].reshape(m, w), 1))/np.log(2); A = A+q/(bg+1e-30)
                T.setdefault(s, []).append((A/len(C), len(y)/sr, fr))
                if (n, str(s)) not in done:
                    k = sr/44100/h; W = np.array([folds(v.astype("f8"), ALL*k, 4, nB) for v in C.values()]); m = max(1, round(len(y)/sr/120)); V = np.array([np.mean([folds(q.astype("f8"), ALL*k, 4, nB) for q in np.array_split(v, m)], 0) for v in C.values()]) if m > 1 else W; S.setdefault(s, []).append((W, V))
        for s, v in T.items():
            m = min(len(a) for a, _, _ in v); A = np.mean([a[:m] for a, _, _ in v], 0); fr = v[0][2]; i0, i1 = int(6/fr), int(60/fr); u = []; wid = 2.5/max(b for _, b, _ in v)
            for i in i0+np.argsort(-A[i0:i1])[:20000]:
                g = i*fr
                if any(abs(g-w) < wid for w in u) or lattice(g, sr): continue
                u.append(g)
                if len(u) == 10: break
            R = ["%.4f(%.1f)%s" % (g, A[int(round(g/fr))], "".join("=%d!" % p for p in PS if abs(44100/g-p) < .3)) for g in u]; print("%-28s %s %4.0f s  %s" % (n, s, sum(b for _, b, _ in v), "  ".join(R)), file=o1, flush=True)
        for s, v in S.items():
            sys.stdout = o2; tell(n, s, np.array([a for a, _ in v]), np.array([b for _, b in v]), "  %.0f s" % (time.time()-t0)); sys.stdout = sys.__stdout__
