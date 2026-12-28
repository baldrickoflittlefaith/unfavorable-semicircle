"""python reverse.py [N] : check 6. The known texts, written in each code, laid along H at every place."""
import sys, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
from tables import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; rng = np.random.default_rng(7); n = 700; F = 4096
SENT = "Art is a diverse range of human activities in creating visual, auditory or performing artifacts - artworks, expressing the author's"; assert len(SENT) == 131
T = {"the sentence": SENT, "Did you hear my song": "Did you hear my song", "help song": "help song", "help me": "help me"}
def targets(s):
    o = {}
    for c in [*CODE, "UTF-16", "Varicode", "Morse, unit 1", "Morse, unit 2", "Morse, unit 3"]:
        fixed = c in CODE or c == "UTF-16"
        for v in ({s, s.lower(), s.upper()} if c in ("ASCII 7", "ASCII 8", "UTF-16", "EBCDIC", "Base64 order") else {s}):
            for order in ((1, -1) if fixed else (1,)):
                for gap in ((0, 1, 2) if fixed else (0,)): b = write(v, c, order, gap); o[(c, v[:9], order, gap)] = np.where(b < 0, 0, 2 * b - 1).astype(np.float32)
    return o
def prep(tg, need):
    K, FT, M = [], [], []
    for k, b in tg.items():
        for d in (1, -1):
            e = b[::d]; m = np.abs(e); ov = np.fft.irfft(np.fft.rfft(np.ones(n), F) * np.conj(np.fft.rfft(m, F)), F).round(); lim = need if need else m.sum(); w = np.where(ov >= lim, 1 / np.sqrt(np.maximum(ov, 1)), 0); 
            if not w.any(): continue
            K.append(k + ("backwards" if d < 0 else "forwards",)); FT.append(np.conj(np.fft.rfft(e, F))); M.append(w)
    return K, np.array(FT, np.complex64), np.array(M, np.float32)
def best(b, P):
    r = (0, None)
    for nm, x in (("marks", 2. * b - 1), ("changes", 2. * np.r_[b[1:] != b[:-1], False] - 1)):
        q = np.abs(np.fft.irfft(np.fft.rfft(x, F) * P[1], F)) * P[2]; k = q.argmax(); r = max(r, (float(q.flat[k]), (nm,) + P[0][k // F] + (int((k % F + F // 2) % F - F // 2),)))
    return r
B = [shufB(H, rng) for _ in range(N)]
for nm, s in T.items():
    tg = targets(s); P = prep(tg, 100 if nm == "the sentence" else 0); h = best(H, P); S = np.array([best(b, P)[0] for b in B]); L = [np.abs(v).sum() for v in tg.values()]
    print("%-21s %3d ways of writing | H %.2f %s | %d shuffles B: middle %.2f, highest %.2f, as high as H %d | needed %.2f" % (nm, len(P[0]), h[0], h[1], N, np.median(S), S.max(), (S >= h[0]).sum(), S.max() + 1)); need = S.max() + 1
    f = {}
    for k, v in tg.items():
        if k[1] != nm[:9] and nm != "the sentence" or k[2:] != (1, 0) or v.size > 5000: continue
        x = shufB(H, rng); b = v[:n]; e = rng.random(len(b)) < .05; x[:len(b)] = np.where(e, 1 - (b > 0), b > 0); f[k[0]] = "yes" if best(x, P)[0] > need else "no"
    print("     planted with 5% wrong marks, found:", f)
print("\nwhole phrase present without an error, in any way of writing:")
for nm, s in T.items():
    hit = []
    for k, v in targets(s).items():
        for d in (1, -1):
            e = v[::d]; m = e != 0
            if len(e) > n: continue
            for xn, x in (("marks", H), ("changes", (H[1:] != H[:-1]).astype(int))):
                for i in range(len(x) - len(e) + 1):
                    if len(set((x[i:i + len(e)][m] ^ (e[m] > 0)).tolist())) == 1: hit.append((k, d, xn, i))
    print("  ", nm, hit or "no")
