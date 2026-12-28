"""named.py ITEMS: the loops named in the task, one by one: exact round, last clear overtone, best numbers of steps N (3 to 60) with the agreement R of
the overtones' phases, the mean and the range of the wave, and the best reading for each N that the overtones allow. Shuffled control: the same strengths
of overtones with random phases, 300 times: how often does any N reach the best R?"""
import sys, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).parent)); import loops as L
its = [l.rstrip("\n").split("\t") for l in open(sys.argv[1], encoding="utf-8")]
NAMED = [("FOLD", 0, .6, 4.6, .0081), ("MOTH 0", 0, 3.2, 4.8, 1/126.8), ("MOTH 0", 1, 9.2, 10.8, 1/126.8), ("RECOVER", 1, .03, .5, 110/44100), ("RECOVER", 1, 5.25, 5.78, 54/44100), ("RECOVER", 0, 0, 6.93, 1.7294),
 ("CLEAN 0", 1, .1, .4, .01), ("CLEAN 0", 1, 20.5, 26.5, .07), ("CLEAN 0", 1, 997.66, 997.98, .012), ("SLIM 0", 0, 20, 60, 1.9), ("SLIM 1", 0, 20, 60, 1.9), ("LANYARD", 0, 5, 85, .66665), ("LANYARD", 0, 5, 85, 3.33326), ("WINGSET", 0, 47.5, 60.5, 1/215.),
 ("WINGSET", 0, 5, 140, 1.91), ("UPRIGHT", 0, 7.42, 7.6, 1/241.6), ("HULL", 0, .1, .8, None), ("LONE", 0, None, None, 1/1294.), ("QUOT", 0, 0, 10, None), ("DUAL 5", 0, 40, 100, 1.19362)]
def rcurve(c, se):
    K = len(c)-1; good = np.abs(c) > 5*se; good[0] = False; u = np.where(good, c/np.maximum(np.abs(c), 1e-12), 0); w = np.minimum(np.abs(c)/np.maximum(se, 1e-12), 81)**.25; res = []
    for N in range(3, 61):
        z = 0; s = 0; n = 0
        for k in range(1, K+1):
            if not good[k] or k % N == 0: continue
            if N-k > k and N-k <= K and good[N-k]: a = min(w[k], w[N-k]); z += a*u[k]*u[N-k]; s += a; n += 1
            if N+k <= K and good[N+k]: a = min(w[k], w[N+k]); z -= a*u[N+k]*np.conj(u[k]); s += a; n += 1
        if n >= 4: res.append((abs(z)/s, N, n))
    return sorted(res, key=lambda r: -(r[0]-1/np.sqrt(r[2])))
for nm, q, a, b, per in NAMED:
    if per is None or a is None: continue
    it = [i for i in its if nm+"-" in i[5] or i[5].startswith("♐"+nm)][0]; x = L.load_all(it, [(a, b-a)])[0][:, q]; sr = int(it[1])
    pp = L.refine(x, per*sr, 2); K = int(min(150, pp/2.2)); F = L.rounds(x, pp, K); c = F.mean(0); se = F.std(0)/np.sqrt(len(F)); share = (np.abs(c[1:])**2).sum()/((np.abs(F[:, 1:])**2).sum(1).mean()); good = np.abs(c) > 5*se; good[0] = False
    y = np.fft.irfft(c*(2*K+2), 2*K+2); r = rcurve(c, se); rng = np.random.default_rng(0); top = r[0][0]-1/np.sqrt(r[0][2]) if r else 0; hit = 0
    if r:
        for _ in range(100): d = c*np.exp(2j*np.pi*rng.random(len(c))); s = rcurve(d, se); hit += s[0][0]-1/np.sqrt(s[0][2]) >= top
    H = int(np.flatnonzero(good & (np.abs(c)**2 > 1e-5*(np.abs(c[1:])**2).max())).max()) if good.any() else 0
    print("%s side %d, %.2f to %.2f s: round %.4f ms, %d rounds, repeating share %.3f, clear overtones %d of %d, last strong %d | mean %.3f, lowest %.3f, highest %.3f" % (nm, q, a, b, pp/sr*1000, len(F), share, good.sum(), K, H, c[0].real, y.min(), y.max()))
    print("    overtones, dB:", (20*np.log10(np.abs(c[1:25])/np.abs(c[1:]).max()+1e-9)).round(0).astype(int).tolist())
    print("    N by phases (R, N, pairs):", [(round(float(v), 3), n, m) for v, n, m in r[:6]], "random phases as good: %d of 100" % hit)
    j, _ = L.judge(c, se, 1000); print("    readings:", [(round(z[0], 3),)+z[1:] for z in j[:5]], flush=True)
