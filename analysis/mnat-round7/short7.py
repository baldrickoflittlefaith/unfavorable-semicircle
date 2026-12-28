"""short7.py : the short texts of CLEAN 2 (4:45) and CLEAN 0 (5:58) with the fitted pulse and nothing given"""
from lib7 import *
TMP = os.environ.get("ROUND7_TMP", ".") + "/"; P = np.load(TMP + "p100-2webm.npz")["P"]; TL = np.r_[B[:92], [33, 13, 10, 147, 13, 10, 35, 13, 10, 36, 13, 10, 13, 10, 120, 37, 120, 13, 10, 145], B[112:760]]
FIX = {93: 33, 96: 147, 99: 35, 102: 36, 105: 13, 106: 10, 107: 120, 108: 37, 109: 120, 112: 145, 760: 153, 763: 174, 766: 169}
T = B.copy()
for i, t in FIX.items(): T[i] = t
def openall(x, s0, n, Q=P, rate=200, W=500, sweeps=4):
    """every value of a stretch that has silence (byte 128) before and after; solved in windows of W values (16 MB each), each with the values round it as they stand, in several sweeps"""
    s0 = list(s0)
    def run(s, n, sweeps):
        Y = grid(x, 1 + s / rate, rate, n); q = np.r_[np.full(LAG, 128.), Y[:, 0], np.full(LAG, 128.)]; mm = []
        for w in range(sweeps):
            mm = []
            for a in range(-(W // 2) * (w % 2), n, W):
                a0, b0 = max(a, 0), min(a + W, n)
                if b0 - a0 < 1: continue
                v, sd, m = solve(Q, Y[a0:b0], ctx=(q[a0:a0 + LAG], q[b0 + LAG:b0 + 2 * LAG])); q[a0 + LAG:b0 + LAG] = v; mm.append(m)
        return float(np.sqrt(np.mean(np.square(mm)))), q[LAG:-LAG]
    s = min((run(s, min(n, 600), 1 if n > 600 else 3)[0], s) for s in s0)[1] if len(s0) > 1 else s0[0]; m, q = run(s, n, sweeps); return m, s, q
if __name__ == "__main__":
    print("bytes 90 to 115 of the list:", T[90:115].astype(int)); x = left(video(2), 284.49426, 321.1)
    m, s, q = openall(x, np.arange(.14, .25, .01), 6920); print("CLEAN 2: start %.2f misfit %.3f" % (s, m)); e = []
    for o in (1528, 3827, 6132):
        d = q[o:o+767] - T; ch = T > 13; e.append(d); print("  list at %d: characters rounded right %.3f, RMS %.2f, worst %.2f, mean %+.2f; line ends right %.3f, RMS %.2f" % (o, (abs(d[ch]) < .5).mean(), np.sqrt((d[ch]**2).mean()), abs(d[ch]).max(), d[ch].mean(), (abs(d[~ch]) < .5).mean(), np.sqrt((d[~ch]**2).mean())))
    np.save(TMP + "clean2-all.npy", q)
