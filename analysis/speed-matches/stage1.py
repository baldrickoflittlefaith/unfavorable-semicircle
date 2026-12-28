"""Stage 1: leads for soundtracks that share a recording at another speed or pitch. See CHECKS.txt.
PYTHON -I stage1.py prep WORK i n   (features of every sound)   then   PYTHON -I stage1.py search WORK i n"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *; from scipy.signal import resample; import scipy.fft as sf, json, time, glob
NB, HZ, NFFT, MAXS, L = 40, 4, 4096, 24, 60
hz = 250*2**(np.arange(NB+1)/12); _fr = np.fft.rfftfreq(NFFT, 1/FS); _lo = np.searchsorted(_fr, hz[:-1]); _hi = np.maximum(np.searchsorted(_fr, hz[1:]), _lo+1); _hw = np.hanning(NFFT).astype(np.float32)


def power(x, fps=HZ, nfft=NFFT):
    hop = FS/fps/3; m = (int((len(x)-nfft)/hop)+1)//3*3; i = (np.arange(max(m, 0))*hop).astype(int); out = []
    for a in range(0, m, 1024):
        X = np.abs(sf.rfft(x[i[a:a+1024, None]+np.arange(nfft)]*_hw, axis=1))**2; c = np.concatenate([np.zeros((len(X), 1)), X.cumsum(1)], 1); out.append((c[:, _hi]-c[:, _lo])/(_hi-_lo))
    return np.concatenate(out).reshape(-1, 3, NB).mean(1) if out else np.zeros((0, NB))


def feat(E, fps=HZ):
    """Each pitch less its own 3-second average, then each moment less its average over all pitches, so that a plain click or a
    sound starting out of silence has no shape left. Silent moments count as nothing."""
    Y = np.log(E+1e-7); w = int(3*fps)|1; on = (E.mean(1) > 1e-4).astype(float); k = uniform_filter1d(on, w, mode="constant"); Y = (Y-uniform_filter1d(Y*on[:, None], w, axis=0, mode="constant")/np.maximum(k, 1e-3)[:, None])*on[:, None]
    Y -= Y.mean(1, keepdims=True); return np.clip(Y/(np.sqrt((Y*Y).sum(0)/max(on.sum(), 1))+1e-2), -3, 3).astype(np.float32)


SHF = np.arange(-MAXS, MAXS+1); OV = NB-abs(SHF); NF = 2*NB; BL = 2048; WT = np.sqrt(OV/NB).astype(np.float32)
def g(a, nt): return sf.fft(sf.rfft(a, nt, axis=0), NF, axis=1)
def back(V, nt, rows): return sf.irfft(sf.ifft(V, axis=1)[:, SHF % NF], nt, axis=0)[:rows]


class Query:
    """One piece at one speed, ready to be laid over anything."""
    def __init__(s, q): c = np.r_[0, (q*q).sum(0).cumsum()]; ed = c[np.minimum(NB, NB-SHF)]-c[np.maximum(0, -SHF)]; s.w = (WT/np.sqrt(np.maximum(ed, 1))).astype(np.float32); s.q, s.f = q, {}
    def at(s, nt):
        if nt not in s.f: s.f[nt] = np.conj(g(s.q, nt))
        return s.f[nt]


class Hay:
    def __init__(s, R, n):
        """n: rows of every piece. Cut into overlapping blocks."""
        s.n, s.m = n, len(R)-n+1; s.nt = 2048 if len(R)+n > 2000 else 1536 if len(R)+n > 1000 else 1024; s.nt = max(s.nt, sf.next_fast_len(2*n, True)); st = s.nt-n; s.at = list(range(0, max(1, s.m), st)); one = np.conj(g(np.ones((n, NB), np.float32), s.nt)); s.b = []
        for a in s.at: r = R[a:a+s.nt]; s.b.append((g(r, s.nt), (1/np.sqrt(np.maximum(back(g(r*r, s.nt)*one, s.nt, min(st, s.m-a)), 1))).astype(np.float32)))
    def best(s, q, block=None):
        q = q if isinstance(q, Query) else Query(q); Q = q.at(s.nt); top = (-1, 0, 0)
        for a, (R, er) in zip(s.at, s.b):
            v = back(R*Q, s.nt, len(er)); v *= er; v *= q.w
            if block is not None: lo, hi = max(0, block[0]-a), max(0, block[1]-a); v[lo:hi] = -1
            j = np.unravel_index(v.argmax(), v.shape); top = max(top, (float(v[j]), int(j[0]+a), int(SHF[j[1]])))
        return top


def loudparts(x, sr=FS):
    """True for each second with sound."""
    n = len(x)//sr; y = x[:n*sr].reshape(n, sr); return y.std(1) > 1e-3


def prep(W, i, n):
    os.makedirs(W+"/f", exist_ok=True)
    for k, it in enumerate(items()):
        if k % n != i or os.path.exists(f"{W}/f/{it[0]}.npz"): continue
        key, name, du = it[:3]; o = {}
        if du <= 1200: segs = [(0, read(it))]
        else:
            # where is there sound? listen at 1,000 samples a second
            z = read(it, sr=1000).astype(np.float32); on = np.zeros(len(z)//1000, bool)
            for c in z.T: on |= loudparts(c, 1000)
            s = np.flatnonzero(on)
            if len(s) <= 1200: segs = [(int(s[0]), read(it, int(s[0]), int(s[-1]-s[0]+1)))] if len(s) and s[-1]-s[0] < 1800 else [(int(s[min(int(u*len(s)), len(s)-1)]), read(it, int(s[min(int(u*len(s)), len(s)-1)]), 300)) for u in (0, .35, .7)] if len(s) else []
            else: segs = [(int(s[a]), read(it, int(s[a]), 300)) for a in (0, len(s)//2-150, len(s)-301)]
        if segs:
            ref = np.concatenate([x for _, x in segs]); which = {k: (0 if k in ("", "L") else 1) for k in sides(ref)}; both = "" in which and ref.shape[1] == 2
            for sd, c in which.items():
                for q, (t, x) in enumerate(segs):
                    y = x.mean(1) if both else x[:, c]
                    on = loudparts(y)
                    if on.sum() < 1 or len(y) < 3*FS: continue
                    o[f"{sd}|{t}"] = feat(power(y, 20 if du < 15 else HZ), 20 if du < 15 else HZ); o[f"on|{sd}|{t}"] = on
        np.savez(f"{W}/f/{key}.npz", **o); print(name, len(segs), list(o)[::2], flush=True)


SPEEDS = np.exp(np.arange(0, 85)*.025)
def pieces(it, d):
    """Four starts, spread evenly over the seconds with sound. (side, start in the video)"""
    out = []
    for sd in sorted({k.split("|")[1] for k in d if k.startswith("on|")}):
        s = np.concatenate([int(k.split("|")[2])+np.flatnonzero(d[k]) for k in d if k.startswith("on|"+sd+"|")]); s.sort()
        for u in (.02, .27, .52, .77): out.append((sd, int(s[int(u*len(s))])))
    return out


def search(W, i, n):
    I = items(); short = [x for x in I if x[2] < 15]; long_ = [x for x in I if x[2] >= 15]; out = open(f"{W}/s1_{i}.tsv", "a"); done = {l.split("\t")[0] for f in glob.glob(W+"/s1_*.tsv") for l in open(f)}
    for grp, fps in ((short, 20), (long_, HZ)):
        F = {x[0]: dict(np.load(f"{W}/f/{x[0]}.npz")) for x in grp}; F = {k: v for k, v in F.items() if v}; hay = {}; HL = L if fps == HZ else None
        def hays(rows):
            if rows not in hay:
                if fps != HZ: hay.clear()
                hay[rows] = [(k, t, Hay(v[t], rows)) for k, v in F.items() for t in v if not t.startswith("on|") and len(v[t]) >= rows]
            return hay[rows]
        jobs = [(x, sd, t) for x in grp if x[0] in F for sd, t in (pieces(x, F[x[0]]) if fps == HZ else [(k.split("|")[1], 0) for k in F[x[0]] if k.startswith("on|")])]
        if fps == HZ: cnt = {}; jobs = [j for _, _, j in sorted((cnt.setdefault((j[0][0], j[1]), []).append(0) or len(cnt[(j[0][0], j[1])]), a, j) for a, j in enumerate(jobs))][i::n]
        else: jobs = jobs[i::n]
        for x, sd, t0 in jobs:
            tag = f"{x[0]}:{sd}:{t0}"
            if tag in done: continue
            T = time.time(); c = 1 if sd == "R" else 0; a = read(x, t0, L if fps == HZ else None, 44100); a = a.mean(1) if sd == "" else a[:, c]; res = {}; note = ""
            for r in (SPEEDS if fps == HZ else np.exp(np.arange(0, 105, 1)*.02)):
                p = a[:int(L/r*44100)] if fps == HZ else a; m = int(len(p)/44100*r*FS)
                if len(p) < .97*L/r*44100 and fps == HZ: continue
                E = power(resample(p, m).astype(np.float32), fps)
                if r == 1:
                    if fps == HZ and ((p[:len(p)//4410*4410].reshape(-1, 4410).std(1) > 1e-3).mean() < .5): note = "silent"; break
                    if np.median(np.log10(E+1e-12).std(0))*10 < 1: note = "steady"; break
                q = feat(E, fps); q = q[:L*fps-8] if fps == HZ else q
                if fps != HZ and len(q) > 14*fps: break
                if len(q) < 20: continue
                if r == 1:
                    own = max([Hay(v, len(q)).best(q, (max(0, int((t0-int(k.split('|')[1])-1)*fps)), max(0, int((t0-int(k.split('|')[1])+1)*fps)+1)) if fps == HZ else (0, 1))[0] for k, v in F[x[0]].items() if k.split("|")[0] == sd and len(v) > len(q)+fps]+[0])
                    if own > .5: note = "repeats %.2f" % own; break
                Z = Query(q)
                for k, t, h in hays(len(q)):
                    s, j, sh = h.best(Z)
                    key = (k, t.split("|")[0]); z = (round(s, 3), round(float(r), 3), sh, round(j/fps+int(t.split("|")[1]), 1)); res.setdefault(key, []).append(z)
            for k in res: res[k] = sorted(res[k], reverse=True)[:3]+[z for z in res[k] if z[1] == 1.0][:1]
            out.write(f"{tag}\t{x[1]}\t{note}\t{json.dumps({k+':'+s: v for (k, s), v in res.items()})}\n"); out.flush(); print(tag, x[1], note, round(time.time()-T, 1), flush=True)


if __name__ == "__main__": {"prep": prep, "search": search}[sys.argv[1]](sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
