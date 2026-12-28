"""Follow-up of test 1: is the H at 1,075.5 s chance?   PY -B followup17b.py FOLDER > followup17b.txt"""
import sys; from common17 import *
R = 16000; T = bank(seasons()); E = np.load(sys.argv[1] + "/rest.npy").astype(float); rng = np.random.default_rng(5); o = {1: [], -1: []}
for d in (1, -1):
    for a in range(20 * R, len(E) - 20 * R, 20 * R):
        e = E[a:a + 20 * R][::d]
        if e.std() < 1e-7: continue
        M = Matched(e, R, 200, 1600); o[d] += [(round(M.score(t)[0], 3), c, a // R) for c, t in T.items()]
for d, n in ((1, "forwards"), (-1, "backwards")): print(n, len(o[d]), "scores, eight highest:", sorted(o[d], reverse=True)[:8], "| H alone:", sorted((x for x in o[d] if x[1] == "H"), reverse=True)[:4])
a = 1060 * R; e = E[a:a + 20 * R]; M = Matched(e, R, 200, 1600); q, k = M.score(T["H"]); h = T["H"]; from scipy.signal import butter, sosfiltfilt; so = butter(4, [200, 1600], "bandpass", fs=R, output="sos"); y, g = sosfiltfilt(so, e)[k:k + len(h)], sosfiltfilt(so, np.pad(h, 800))[800:-800]; k2 = max(range(-20, 21), key=lambda s: abs(sosfiltfilt(so, e)[k + s:k + s + len(h)] @ g)); y = sosfiltfilt(so, e)[k + k2:k + k2 + len(h)]; amp = (y @ g) / (g @ g); lev = 20 * np.log10(abs(amp) * np.sqrt((h ** 2).mean()) / .0390); print("H at %.3f s: level %.1f dB against the quiet sound, share of the wave there explained %.3f" % (1060 + k / R, lev, (y @ g) ** 2 / (g @ g) / (y @ y))); s = []
for _ in range(20):
    b = rng.integers(20, 1280) * R; z = E[b:b + 20 * R].copy(); p = rng.integers(R, 18 * R); z[p:p + len(h)] += amp * h; s.append(round(Matched(z, R, 200, 1600).score(h)[0], 3))
print("20 plants of H at this level:", sorted(s, reverse=True))
