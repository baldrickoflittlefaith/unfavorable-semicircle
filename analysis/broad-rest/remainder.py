"""remainder.py BROAD.npy FOLDER HP.tsv HPS.tsv OUT.npz from=0 to=3198 : the file (g A) and the layer B taken apart along the sound, at 11,025 samples a second. Windows of 0.5 s, half overlapping. The place comes from the lines of hp.py (long and short windows); where none fits (likeness over 520 Hz under 0.3) B is solved without a file."""
import sys; sys.argv, AV = [sys.argv[0], sys.argv[1], sys.argv[2], sys.argv[3], "/dev/null", "lib"]+[a for a in sys.argv if a.startswith("cut=")], sys.argv
src = open(__file__.replace("remainder.py", "joint.py")).read(); exec(src[:src.index('if "made" in sys.argv')].replace("step", "step"))
kw = dict(a.split("=") for a in AV if "=" in a); a0, a1 = float(kw.get("from", 0)), float(kw.get("to", 3198)); L = []
for p, w in ((AV[3], 8192/RR), (AV[4], 1024/RR)):
    for l in open(p):
        t, name, o, v, on, snd = l.rstrip("\n").split("\t")
        if on == "1": L.append((float(t), float(t)+w, name, float(o)-float(t)*RR))
L.sort(); S = np.array([l[0] for l in L]); hop = n//2; I = range(int(a0*FS/hop), int(a1*FS/hop)); N1 = len(T); win = torch.hann_window(N1, periodic=True, device=dev); tot = int((a1-a0)*FS/d)+2*N1; OB = np.zeros(tot, "f4"); OA = np.zeros(tot, "f4"); info = []; g0 = torch.arange(-1, 1.01, .1, dtype=torch.float64); buf = []
def flush():
    global buf
    if not buf: return
    Y = torch.stack([b[1] for b in buf]); A = torch.stack([b[2] for b in buf]); g, B, m = solve2(Y, A, 1000); c = m.clamp(0, 255); r = (like(c, Y), g, B.mean(1), B.std(1), ((Y > 1.5) & (Y < 253.5)).float().mean(1)); r = torch.stack(r, 1).cpu().numpy(); BB = (B*win).cpu().numpy(); AA = (g[:, None]*A*win).cpu().numpy()
    for k, b in enumerate(buf): s = b[0]*hop//d-int(a0*FS/d); s = max(s, 0); OB[s:s+N1] += BB[k]; OA[s:s+N1] += AA[k]; info.append((b[0]*hop/FS, b[3], b[4], b[5], *r[k]))
    buf = []
for i in I:
    y, t = wave(x, i*hop/FS, n); c = t+.25; cand = {}
    for l in L[max(0, np.searchsorted(S, c-1.9)):np.searchsorted(S, c+.02)]:
        if l[1] >= c: cand[(l[2], round(l[3]))] = l
    best = (0, None, 0.); hy = hp(y)
    for l in cand.values():
        v = like(hp(lay(F[l[2]], l[3]+t*RR+g0, n, RR)), hy); k = int(v.argmax())
        if float(v[k]) > best[0]: best = (float(v[k]), l[2], l[3]+t*RR+float(g0[k]))
    if best[0] < .3: best = (best[0], None, 0.)
    A = lay(F[best[1]], best[2], n, RR)[0][::d]-128 if best[1] else torch.zeros(N1, device=dev); buf.append((i, y[::d].clone(), A, best[1] or "-", best[2], best[0]))
    if len(buf) == 128: flush()
flush(); np.savez(AV[5], B=OB, A=OA, t=[q[0] for q in info], f=[q[1] for q in info], q=[q[2] for q in info], M=np.array([q[3:] for q in info]))
e = np.array([q[1] != "-" for q in info]); print("%d windows, %d = %.1f%% with a file; likeness of model and wave there, tenths: %s" % (len(e), e.sum(), 100*e.mean(), np.quantile([q[4] for q in info if q[1] != "-"], [.1, .25, .5, .75, .9]).round(3)))
