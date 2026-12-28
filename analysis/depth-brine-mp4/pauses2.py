"""Step 4 again: own cuts that are coded as BRINE was, and three readings of an edge. ORDER=... PYTHON -B pauses2.py WORK > pauses2.txt"""
from pauses import *; import coder
T = coder.learn(); rng = np.random.default_rng(5); L = webm(1)[0][:180*R].astype("f8"); L = L[:len(L)//N*N]; d = np.zeros(len(L)); it = []; g1 = float(np.median([Z[f"{p}/grid"][4] for p in PL]))
for i in range(44):
    k = int(rng.integers(100)); c = int(rng.uniform(1.05, 1.2)*R); f = (0, 5, 10)[i % 3]*44.1; t = int((i*4+.5)*R); x = C[k]*g1; n = np.arange(LEN); dn = np.clip((c-n)/f if f else (n < c), 0, 1); up = np.clip((n-c)/f if f else (n >= c), 0, 1); a = c-R; d[t:t+R+2] += (x*dn)[a:a+R+2]; t2 = t+R+int(1.5*R); e = min(LEN, c+R); d[t2:t2+e-c] += (x*up)[c:e]; it.append((k, c, f, t+R, t2))
# the recording is on both sides, 1.68 times louder on the right, as in BRINE; d is what right less left x 2^(-3/4) should show
Lm = L+d*G3/(1-G3**2); W4 = coder.vorbis(Lm, d+L*(1/1.6705-G3), 0, WORK/"own.ogg"); M4_, lock = coder.aac(Lm, d, T, rng); h = np.ones(len(mdct(Lm)), bool); LW, RW = mdct(W4[0].astype("f8")), mdct(W4[1].astype("f8")); g = J.fit(LW, RW, h); Dw = RW-g[J.wide]*LW
s_ = lambda Q: np.add.reduceat(Q**2, SFB[:-1], 1); lev = s_(Dw); lev = (lev+np.r_[lev[:1], lev[:-1]]+np.r_[lev[1:], lev[-1:]])/3/np.median(s_(LW), 0); B = np.stack([Dw, M4_, LW*0]); V = {"webm": imdct(Dw), "mp4": imdct(M4_), "joined": imdct(J.apply(B, lev, lock, M))}
on = np.add.reduceat(mdct(d)**2, SFB[:-1], 1)[:, :16].sum(1) > 1e-6; print(f"own cuts: right a plain multiple of left in {lock[on][:, :16].mean():.0%} of block-bands where the recording is on, {lock[~on][:, :16].mean():.0%} in hiss"); E = {}; KIND = ("silent ends", "half-way points", "straight cuts")
def three(e, alt, way): return e[1], (e[1]+e[2])/2, alt[0][1]
for v, y in V.items():
    st = []
    for k, c, f, t1, t2 in it:
        ok = np.ones(len(y), bool); x = C[k]*g1; s = np.zeros(len(y)); s[t1-c:t1-c+LEN] = x; u = slice(t1-R, t1-2000); a, b = bp(y[u], lo, hi), bp(s[u], lo, hi); a = float(a@b/(b@b)); e, alt = edge(y, s*a, t1, -1, ok); o1 = three(e, alt, -1); s = np.zeros(len(y)); i = t2-c; q_ = s[i:i+LEN]; q_[:] = x[:len(q_)]; e, alt = edge(y, s*a, t2, 1, ok); o2 = three(e, alt, 1); st.append([((p-t2)-(q-t1))/44.1 for p, q in zip(o2, o1)])
    st = np.array(st); fd = np.array([i[2] for i in it])/44.1
    for j, kn in enumerate(KIND): E[v, j] = float(np.quantile(np.abs(st[:, j]), .9)); print(f"   {v:6s} {kn:16s} true step 0: middle {np.median(st[:, j]):+.2f} ms, 90% within {E[v, j]:.1f} ms, worst {np.abs(st[:, j]).max():.1f}; by fade 0, 5, 10 ms, 90% within", [round(float(np.quantile(np.abs(st[np.abs(fd-u) < .1, j]), .9)), 1) for u in (0, 5, 10)], flush=True)
b_ = min(E, key=E.get); print("   decides:", b_[0], KIND[b_[1]], f"E3 = {E[b_]:.1f} ms"); print("== BRINE: steps in ms, by version and reading")
for p, q_, k in (("B3", "B0a", 38), ("B0a", "B0b", 38), ("B0b", "B0c", 60), ("B2", "B7", 97)):
    for v in V:
        o = []
        for P_, way in ((p, -1), (q_, 1)):
            a, o0, o1, t0, g = Z[f"{P_}/grid"]; y = Z[f"{P_}/{v}"].astype("f8"); b0 = t0+dict(SL[P_])[k]*STEP; i = int(np.floor(b0)); s = np.zeros(len(y)); ok = np.zeros(len(y), bool); s[i:i+LEN] = move(C[k-1], b0-i); ok[i+N:i+LEN-N] = True; r = Z[f"{P_}/ruler"]; u = slice(int(o0+900), int(o1-6000)); A, B_ = bp(y, lo, hi)[u], bp(r, lo, hi)[u]; e, alt = edge(y, s*float(A@B_/(B_@B_))*g, o0 if way > 0 else o1, way, ok); o.append([(z-b0)/44.1 for z in three(e, alt, way)])
        print(f"   {p} > {q_}, piece {k}, {v:6s}: " + " | ".join(f"{kn} {o[1][j]-o[0][j]:+.2f} (stops {o[0][j]:.2f}, resumes {o[1][j]:.2f})" for j, kn in enumerate(KIND)), "<- decides: "+KIND[b_[1]] if v == b_[0] else "", flush=True)
