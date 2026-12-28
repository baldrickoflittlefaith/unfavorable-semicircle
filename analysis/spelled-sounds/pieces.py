"""Stage 2 for one channel: beat, number of kinds, separation.  TORCHPYTHON -B pieces.py ID CHANNEL [START END] [OUT.npz]   (ID from analysis/side-difference/list.tsv, or a file of ours)
Kinds without any beat: a piece that occurs k times is hit by a random stretch k times as often, so kinds = pieces x average of 1 / (returns + 1).
Beat: the step P for which the distances between SHORT returns are whole multiples (up to 60 s first, then all). Then the sound is cut at P and grouped as in analysis/holdout-file/lead_check.py: likeness under 0.6 to all kinds starts a new one."""
import sys, numpy as np, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from recur import *
ID, c = sys.argv[1], int(sys.argv[2]); q = [l.rstrip("\n").split("\t") for l in open(P/"analysis/side-difference/list.tsv") if l.startswith(ID)]
f, ch = (q[0][-1], min(2, int(q[0][2]))) if q else (ID, 1); x = load(f, ch)[:, c]; a, b = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0, len(x)/R); y = whiten(x)[int(a*R):int(b*R)]; rng = np.random.default_rng(2); print("==", f.split("/")[-1], "channel", c, "%.0f to %.0f s" % (a, b))
D, L, E = [], [], []
for sec, T in SIZE.items():
    pos = probes(y, T, 300); h, bw = [], []
    for i in range(0, len(pos), 64): u, v = search(y, pos[i:i+64], T); h += u; bw += list(v)
    n = np.array([len(w) for w, _ in h]); ln = []
    for p, (w, v), k in zip(pos, h, bw):
        if len(w) < 1 or len(w) < 3*k: continue
        for r in rng.permutation(w)[:12]:
            l, m = extent(y, p, r, T); ln.append(l+m)
            if l+m < 12: D.append(abs(r-p)/R); E.append(p/R-l)
    ln = np.array(ln) if ln else np.zeros(1); m = np.median(ln[ln < 12]) if (ln < 12).any() else np.nan
    print("  stretches of %g s: %d; with a return %.2f, three or more %.2f, backwards %.2f; common part 10/50/90 %% %s s; kinds about %.0f of %.0f pieces" % (sec, len(pos), (n > 0).mean(), (n > 2).mean(), (np.array(bw) > 0).mean(), np.round(np.percentile(ln, [10, 50, 90]), 2), (b-a)/m*np.mean(1/(n+1)) if m == m else 0, (b-a)/m if m == m else 0))
D = np.array(D); d = D[D < 20]; d = d if len(d) > 60 else D[D < 200] if (D < 200).sum() > 60 else D; d = rng.permutation(d)[:1500]
if len(d) > 20:
    Q = np.exp(np.arange(np.log(.03), np.log(12), 8e-5)); g = lambda d, Q: np.concatenate([np.abs(np.exp(2j*np.pi*d[None]/Q[i:i+500, None]).mean(1)) for i in range(0, len(Q), 500)]); v = g(d, Q); lk = g(d+rng.uniform(-.5, .5, len(d)), Q[::5]).max(); top = Q[v > .9*v.max()].max(); i = np.abs(Q-top).argmin(); i = max(0, i-200)+v[max(0, i-200):i+200].argmax(); B0 = Q[i]
    for lim in (300, 1500, 1e9): d = D[D < lim]; w = B0*(1+np.linspace(-1, 1, 801)*(.1*B0/max(1, np.percentile(d, 90)))*2); v2 = g(d, w); B0 = w[v2.argmax()]
    print("  beat from %d distances: %.6f s, in step %.3f (%.3f short ones; moved at random %.3f)" % (len(D), B0, v2.max(), v[i], lk)); T = int(.8*B0*R); n = int((len(y)-T)/R/B0)-1
    if T > 150 and n > 20:
        ph = np.angle(np.exp(2j*np.pi*np.array(E)/B0).mean())/(2*np.pi)*B0 % B0; M = 1 << int(np.ceil(np.log2(T+400))); reps, seq, top, sec = [], [], [], []; F = torch.zeros((0, M//2+1), dtype=torch.complex64, device=dev); e0 = np.sqrt(np.mean(y.astype("f4")**2))
        for k in range(min(n, 8000)):
            p = y[int((ph+(k+.1)*B0)*R):][:T].astype("f4"); s = np.sqrt((p**2).mean())
            if s < .03*e0: seq.append(-1); continue
            p = (p-p.mean()); p /= np.sqrt((p**2).sum())+1e-9; G = torch.fft.rfft(torch.tensor(p, device=dev), M)
            if len(F): z = torch.fft.irfft(F.conj()*G, M); z = torch.maximum(z[:, :40].max(1)[0], z[:, -40:].max(1)[0]).cpu().numpy(); o = np.argsort(-z)
            if len(F) and z[o[0]] >= .6: seq.append(int(o[0])); top.append(z[o[0]]); sec.append(z[o[1]] if len(o) > 1 else 0)
            else:
                if len(F) >= 3000: break
                F = torch.cat([F, G[None]]); reps.append(k); seq.append(len(F)-1)
        s = np.array(seq); u = np.bincount(s[s >= 0]); print("  cut at %.6f s, first edge at %.3f s: %d pieces, %d silent, %d kinds, %d of them once; own kind: middle %.3f, lowest %.3f; next kind: highest %.3f, middle %.3f; commonest %.3f" % (B0, ph, len(s), (s < 0).sum(), len(u), (u == 1).sum(), np.median(top) if top else 0, min(top, default=0), max(sec, default=0), np.median(sec) if sec else 0, u.max()/max(1, len(s)))); print("  first 60:", " ".join(map(str, s[:60])))
        if len(sys.argv) in (4, 6): np.savez(sys.argv[-1], seq=s, B=B0, ph=ph, start=a)
