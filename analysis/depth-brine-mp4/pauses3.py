"""Step 4, last: own cuts at BRINE's own four moments. ORDER=... PYTHON -B pauses3.py WORK > pauses3.txt"""
from pauses import *; import coder
T = coder.learn(); base = webm(1)[0].astype("f8"); g1 = float(np.median([Z[f"{p}/grid"][4] for p in PL])); MO = [("B3", "B0a", 38, 51.0), ("B0a", "B0b", 38, 1565.5), ("B0b", "B0c", 60, 778.0), ("B2", "B7", 97, 413.0)]; KIND = ("silent ends", "half-way points", "straight cuts")
def three(e, alt): return np.array([e[1], (e[1]+e[2])/2, alt[0][1]])
s_ = lambda Q: np.add.reduceat(Q**2, SFB[:-1], 1); res = {}
for mix in (0, 1):
    rng = np.random.default_rng(7+mix); L = base[448+mix*1500:][:176*R//N*N]; d = np.zeros(len(L)); it = []
    for i in range(48):
        m = i % 4; k, c = MO[m][2], int(round(MO[m][3]*44.1)); fd = (0, 5, 10)[(i//4) % 3]; f = fd*44.1; t = int((i*3.6+1.2)*R); x = C[k-1]*g1; n = np.arange(LEN); dn = np.clip((c-n)/f if f else (n < c), 0, 1); up = np.clip((n-c)/f if f else (n >= c), 0, 1)
        a = max(0, c-R); d[t-(c-a):t+3] += (x*dn)[a:c+3]; t2 = t+int(1.2*R); e = min(LEN, c+R); d[t2:t2+e-c] += (x*up)[c:e]; it.append((m, k, c, fd, t, t2))
    Lm = L+d*G3/(1-G3**2); w = coder.vorbis(Lm, d+L*(1/1.6705-G3), 0, WORK/"own.ogg"); lw, rw = mdct(w[0].astype("f8")), mdct(w[1].astype("f8")); D = rw-J.fit(lw, rw, (mdct(d)**2).sum(1) < 1e-9)[J.wide]*lw; A, lock = coder.aac(Lm, d, T, rng)
    lev = s_(D); lev = (lev+np.r_[lev[:1], lev[:-1]]+np.r_[lev[1:], lev[-1:]])/3/np.median(s_(lw), 0); V = {"webm": imdct(D), "mp4": imdct(A), "joined": imdct(J.apply(np.stack([D, A, lw*0]), lev, lock, M))}; on = np.add.reduceat(mdct(d)**2, SFB[:-1], 1)[:, :16].sum(1) > 1e-6; print(f"mix {mix}: right a plain multiple of left in {lock[on][:, :16].mean():.0%} of block-bands with the recording, {lock[~on][:, :16].mean():.0%} without", flush=True)
    for v, y in V.items():
        for m, k, c, fd, t, t2 in it:
            o = []
            for tt, way in ((t, -1), (t2, 1)): s = np.zeros(len(y)+LEN); ok = np.zeros(len(s), bool); s[tt-c:tt-c+LEN] = C[k-1]*g1; ok[tt-c+N:tt-c+LEN-N] = True; e, alt = edge(y, s[:len(y)], tt, way, ok[:len(y)]); o.append(three(e, alt)-tt)
            res.setdefault((v, m, fd), []).append((o[1]-o[0])/44.1)
real = {}
for m, (p, q_, k, _) in enumerate(MO):
    for v in ("webm", "mp4", "joined"):
        o = []
        for P_, way in ((p, -1), (q_, 1)):
            a, o0, o1, t0, g = Z[f"{P_}/grid"]; y = Z[f"{P_}/{v}"].astype("f8"); b0 = t0+dict(SL[P_])[k]*STEP; i = int(np.floor(b0)); s = np.zeros(len(y)); ok = np.zeros(len(y), bool); s[i:i+LEN] = move(C[k-1], b0-i); ok[i+N:i+LEN-N] = True; r = Z[f"{P_}/ruler"]; u = slice(int(o0+900), int(o1-6000)); A, B_ = bp(y, lo, hi)[u], bp(r, lo, hi)[u]; e, alt = edge(y, s*float(A@B_/(B_@B_))*g, o0 if way > 0 else o1, way, ok); o.append(three(e, alt)-b0)
        real[v, m] = (o[1]-o[0])/44.1
E = {}
for v in ("webm", "mp4", "joined"):
    for j, kn in enumerate(KIND):
        E[v, j] = float(np.quantile(np.abs(np.concatenate([np.array(res[v, m, 0])[:, j] for m in range(4)])), .9)); print(f"== {v}, {kn}: 90% error for straight cuts {E[v, j]:.1f} ms")
        for fd in (0, 5, 10):
            R_ = [np.array(res[v, m, fd])[:, j] for m in range(4)]; inn = [r.min()-1 <= real[v, m][j] <= r.max()+1 for m, r in enumerate(R_)]; note = [min(sum(not (r.min()-1 <= z <= r.max()+1) for z in r+sg*w) for sg in (1, -1)) for w in (5, 10, 20) for r in R_]
            print(f"   fade {fd:2d} ms, own cuts:", " | ".join(f"{MO[m][0]}>{MO[m][1]} {r.min():+.1f} to {r.max():+.1f}, middle {np.median(r):+.1f}; BRINE {real[v, m][j]:+.2f} {'in' if i else 'OUT'}" for m, (r, i) in enumerate(zip(R_, inn))), f"| {sum(inn)} of 4 in; wrong steps of 5, 10, 20 ms noticed, of 32: {sum(note[:4])}, {sum(note[4:8])}, {sum(note[8:])}")
b = min(E, key=E.get); print("decides:", b[0], KIND[b[1]], f"{E[b]:.1f} ms")
