"""right7.py : the words at the breaks of CLEAN 0's right channel with the pulse of the left channel"""
from short7 import *
L_ = "...stabilitory...hold"; S = ""
for b in range(147): S += ("" if b == 0 or (b - 1) % 7 == 0 else "...") + "stabilitory...hold" + L_ * 95 + "......testing" + ("...no_results" if b % 7 == 0 else "")
C = np.array([ord(c) for c in S], float)
def main(n=0, kind="webm"):
    x = left(video(n, kind), 0, 1000, 1); base = 129
    x = x.astype("f4")
    def Yat(k, m, ds=0.):
        t = base + ds + 147 * (k + np.arange(m)[:, None] + np.arange(PH)[None] / PH); i = np.floor(t).astype(int); w = t - i; return x[i] * (1 - w) + x[i + 1] * w + 128.
    q = Yat(0, 6000)[:, 0]; c = C[:3000] - C[:3000].mean(); r = [np.corrcoef(q[o:o+3000], C[:3000])[0, 1] for o in range(0, 600)]; o = int(np.argmax(r)); print("text of %d characters begins at value %d (%.3f s), likeness %.4f" % (len(S), o, (base + 147 * o) / 44100, max(r)))
    # volume, constant and start on plain loop
    a = 4000; v = C[a-LAG:a+1000+LAG]; X = np.c_[rows(v), np.ones(1000)]; Mo = X @ P.T; best = []
    for ds in np.arange(-15, 15.1, 1):
        Y = Yat(o + a, 1000, ds); g, h = np.polyfit(Mo.ravel(), Y.ravel(), 1); best.append((np.sqrt(((g * Mo + h - Y)**2).mean()), ds, g, h))
    e, ds, g, h = min(best); print("plain loop: misfit %.3f, start %+.0f samples, volume %.4f, constant %+.2f" % (e, ds, g, h))
    Q = P * g; Q[:, -1] = P[:, -1] * g + h
    def read(ks, m):
        Y = np.mean([Yat(o + k, m, ds) for k in ks], 0); return solve(Q, Y, ctx=(C[ks[0]-LAG:ks[0]], C[ks[0]+m:ks[0]+m+LAG]), held={}, ridge=1e-5)
    rng = np.random.default_rng(5)
    for m in (7, 10, 13, 26):
        d = []
        for _ in range(30): k0 = 2300 + int(rng.integers(0, 1500)); ks = [k0 + 14213 * i for i in range(20)]; d.append(read(ks, m)[0] - C[k0:k0+m])
        d = np.concatenate(d); print("control, %d characters unknown, 20 places averaged: rounded right %.3f, RMS %.2f, worst %.2f" % (m, (abs(d) < .5).mean(), np.sqrt((d**2).mean()), abs(d).max()))
    i = S.index("no_results"); sp = 14213; ks = [i + sp * j for j in range(21) if S[i + sp * j:i + sp * j + 10] == "no_results"]; print(len(ks), "places")
    for nm, k, m in (("no_results", i, 10), ("testing + ... + no_results", i - 10, 20)): v, sd, mis = read([k + sp * j for j in range(len(ks))], m); print(nm, " ".join("%.2f" % t for t in v), "misfit %.2f" % mis)
    t = S.index("testing", 2100); v, sd, mis = read([t + sp * j for j in range(20)], 7); print("testing", " ".join("%.2f" % z for z in v), "misfit %.2f" % mis)
    for w in ("stabilitory", "hold"): k = S.index(w, 4000); v, sd, mis = read([k + sp * j for j in range(20)], len(w)); print(w, " ".join("%.2f" % z for z in v), "wanted", " ".join(str(ord(c)) for c in w), "misfit %.2f" % mis)
if __name__ == "__main__":
    for a in ((0, "webm"), (1, "webm"), (0, "mp4")): print("CLEAN %d %s" % a); main(*a)
