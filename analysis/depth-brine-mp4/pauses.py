"""Step 4: where the recording stops and resumes. PYTHON -B pauses.py WORK > pauses.txt"""
from lib import *; import joined as J, pickle, os
WORK = pathlib.Path(sys.argv[1]); C = np.load(WORK/"pieces.npy"); Z = np.load(WORK/"places.npz"); M = pickle.load(open(WORK/"weights_all.pkl", "rb")); lo, hi = 40, 1700; HW = int(.06*R); q = 11
def edge(y, s, e0, way, valid):
    """y, s: sound and ruler on one clock (level fitted already); e0 rough edge; way +1 the recording starts, -1 it stops. -> silent end of the ramp, loud end, misfit"""
    a = max(int(e0)-HW-1024, 0); b = int(e0)+HW+1024; c = int(e0)-a; Y = bp(y[a:b], lo, hi); S = s[a:b]; k = np.zeros(b-a, bool); k[c-HW:c+HW] = True; k &= valid[a:b]; n = np.arange(b-a); best = []
    F = sf.rfftfreq(8192, 1/R); G = np.clip((F-lo)/8+.5, 0, 1)*np.clip((hi-F)/30+.5, 0, 1); T = np.arange(c-int(.045*R), c+int(.045*R), q); fs = np.r_[0:31]*44.1
    for f in fs:                                                                                 # t = silent end; the loud end is f samples inside
        r = np.clip((n-T[:, None])*way/f if f else ((n-T[:, None])*way > 0).astype(float), 0, 1); X = sf.irfft(sf.rfft(S*r, 8192, axis=1)*G, 8192, axis=1)[:, :b-a]; m = ((X-Y)[:, k]**2).sum(1); i = int(m.argmin()); best.append((float(m[i]/(Y[k]**2).sum()), T[i]+a, T[i]+a+way*f, f/44.1))
    return min(best), [min((x for x in best if abs(x[3]-w) < .1), key=lambda x: x[0]) for w in (0, 5, 10)]
if __name__ == "__main__":
    # our own cuts
    rng = np.random.default_rng(4); h = webm(1)[0][:180*R].astype("f8"); d = np.zeros(len(h)); it = []; g0 = float(np.median([Z[f"{p}/grid"][4] for p in PL]))/(1-G3**2)
    for i in range(44):
        k = int(rng.integers(100)); c = int(rng.uniform(1.05, 1.2)*R); f = (0, 5, 10)[i % 3]*44.1; t = int((i*4+.5)*R); x = C[k]*g0; n = np.arange(LEN); dn = np.clip((c-n)/f if f else (n < c), 0, 1); up = np.clip((n-c)/f if f else (n >= c), 0, 1)
        a = c-R; d[t:t+R+2] += (x*dn)[a:a+R+2]; t2 = t+R+int(1.5*R); e = min(LEN, c+R); d[t2:t2+e-c] += (x*up)[c:e]; it.append((k, c, f, t+R, t2))
    mix = np.stack([h+G3*d, h/1.6705+d]).astype("<f4"); raw = mix.T.tobytes(); dec = []
    for ext, cod in (("ogg", ["-c:a", "libvorbis", "-q:a", "4"]), ("m4a", ["-c:a", "aac", "-b:a", "96k"])):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", *cod, str(WORK/f"own.{ext}")], input=raw, check=True); y = load(WORK/f"own.{ext}"); l, _ = slide(y[0][R:R+R*5+8000], mix[0][R+4000:R+4000+R*4], 40, 2400); dec.append((y, round(l-4000)))
    n = 179*R//N*N; w, m = [np.pad(y, ((0, 0), (0, 8000)))[:, max(0, l):][:, :n] for y, l in dec]; print("own cuts: lag of the two coded files, samples:", dec[0][1], dec[1][1])
    b, lev, lock, _, _ = J.basis(w, m, 10**9, 0) if False else J.basis(w, m, n, n); V = {"webm": imdct(b[0]), "mp4": imdct(b[1]), "joined": imdct(J.apply(b, lev, lock, M))}; print(f"   right a multiple of left in {lock[:, :16].mean():.0%} of block-bands of our AAC file")
    E = {}
    for v, y in V.items():
        st = []; ed = []
        for k, c, f, t1, t2 in it:
            ok = np.ones(len(y), bool); s = np.zeros(len(y)); x = C[k]*g0*(1-G3**2); s[t1-c:t1-c+LEN] = x; g = like(bp(y[t1-R:t1-2000], lo, hi), bp(s[t1-R:t1-2000], lo, hi)); a = float(bp(y[t1-R:t1-2000], lo, hi)@bp(s[t1-R:t1-2000], lo, hi)/(bp(s[t1-R:t1-2000], lo, hi)**2).sum())
            o1, _ = edge(y, s*a, t1, -1, ok); s = np.zeros(len(y)); i = t2-c; s[i:i+LEN][:] = x[:len(s[i:i+LEN])]; o2, _ = edge(y, s*a, t2, 1, ok); ed += [(o1[1]-t1)/44.1, (o2[1]-t2)/44.1]; st.append(((o2[1]-t2)-(o1[1]-t1))/44.1)
        st, ed = np.array(st), np.array(ed); fd = np.array([i[2] for i in it])/44.1; E[v] = np.quantile(np.abs(st), .9); print(f"   {v:6s} true step 0: middle error {np.median(st):+.2f} ms, 90% within {E[v]:.1f} ms, worst {np.abs(st).max():.1f}; by fade 0, 5, 10 ms, 90% within", [round(float(np.quantile(np.abs(st[np.abs(fd-u) < .1]), .9)), 1) for u in (0, 5, 10)], f"; single edge, 90% within {np.quantile(np.abs(ed), .9):.1f} ms")
    best = min(E, key=E.get); print("   decides:", best, f"E = {E[best]:.1f} ms")
    # BRINE
    ST = [("B3", "B0a", 38), ("B0a", "B0b", 38), ("B0b", "B0c", 60), ("B2", "B7", 97)]; wv = wav(); wd = wv[1]-G3*wv[0]
    def one(p, k, way, v):
        a, o0, o1, t0, g = Z[f"{p}/grid"]; s_ = dict(SL[p])[k]; y = wd[int(a):int(a)+len(Z[f"{p}/webm"])].astype("f8") if v == "wav" else Z[f"{p}/{v}"].astype("f8"); b0 = t0+s_*STEP
        an = [x for x, s in SL[p] if s == 0][0]; 
        i = int(np.floor(b0)); s = np.zeros(len(y)); ok = np.zeros(len(y), bool); s[i:i+LEN] = move(C[k-1], b0-i); ok[i+N:i+LEN-N] = True; u, vv = int(max(o0+900, i+N)), int(min(o1-900, i+LEN-N))
        if vv-u < .1*R: r = Z[f"{p}/ruler"]; u, vv = int(o0+900), int(o1-6000); aa = float(bp(y, lo, hi)[u:vv]@bp(r, lo, hi)[u:vv]/(bp(r, lo, hi)[u:vv]**2).sum())*g
        else: Y, S = bp(y, lo, hi)[u:vv], bp(s, lo, hi)[u:vv]; aa = float(Y@S/(S@S))
        e, alt = edge(y, s*aa, o0 if way > 0 else o1, way, ok); return [(x[1]-b0)/R*1000 for x in (e, *alt)], (e[2]-e[1])/44.1, e[0], (e[1]+a)/R, [x[0] for x in alt]
    print("== BRINE. stop and start as ms into the piece; ramp length; misfit (share of the sound within 60 ms not explained). step = start less stop")
    for p, q_, k in ST:
        for v in ("webm", "mp4", "joined", "wav"):
            if v == "wav" and "B3" == p or v == "wav" and p == "B2": continue
            A, B = one(p, k, -1, v), one(q_, k, 1, v); print(f"{p} > {q_}, piece {k}, {v:6s}: stops {A[0][0]:8.2f} (at {A[3]:.4f} s, ramp {abs(A[1]):.0f} ms, misfit {A[2]:.3f}), resumes {B[0][0]:8.2f} (at {B[3]:.4f} s, ramp {abs(B[1]):.0f} ms, misfit {B[2]:.3f}) | step {B[0][0]-A[0][0]:+.2f} ms | with ramps held at 0, 5, 10 ms: {', '.join(f'{B[0][i]-A[0][i]:+.2f}' for i in (1, 2, 3))}")
    print("== the outer edges, for completeness (joined): place, start s, stop s, ramps")
