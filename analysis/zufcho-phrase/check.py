"""Check C9 of CHECKS.txt for every find above a bound outside ZUFCHO's own files.   python -B check.py > check.txt   (needs finds.tsv)"""
from lib import *
D = Path(__file__).resolve().parent; S, _ = sources(); K = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(P / "analysis/side-difference/list.tsv")}; G = [l.rstrip("\n").split("\t") for l in open(D / "finds.tsv")][1:]; G = [g for g in G if "ZUFCHO" not in g[-1]]; print(len(G), "finds"); LEN = 60
def flatten(x): X = torch.fft.rfft(torch.tensor(np.ascontiguousarray(x), device=DEV)); f = torch.fft.rfftfreq(len(x), 1 / WR, device=DEV); return torch.fft.irfft(whiten(X, max(4, int(2.3 * len(x) / WR * 50 / 2.3 / 2))) * ((f > LO) & (f < HI)), len(x)).cpu().numpy()
def look(x, name, sp, rev, at):                 # x: 60 s and more of one side; at = place of the start in it; gives each part's value and the share of other positions that reach it
    y = x[::-1] if rev else x; a = len(x) / SR - at - len(S[name]) / SR / sp if rev else at; y = flatten(ss.resample(y, int(len(y) * sp * WR / SR)).astype("f4")); l = 3 * 1.4826 * np.median(np.abs(y)); y = np.clip(y, -l, l) if l else y; t = flatten(ss.resample(S[name], int(len(S[name]) * WR / SR)).astype("f4")); o = []
    N = sf.next_fast_len(len(y) + len(t)); Y = sf.rfft(y, N); e = np.r_[0, np.cumsum(y.astype("f8") ** 2)]
    lag = None
    for c in ("whole", "first", "second"):
        i, j = (int(q * WR) for q in CUT[c]); p = t[i:min(j, len(t))]; r = np.abs(sf.irfft(Y * np.conj(sf.rfft(p, N)), N)[:len(y) - len(p)]) / np.sqrt(np.maximum(e[len(p):len(y)] - e[:len(y) - len(p)], 1e-9)) / np.linalg.norm(p); w = int(.003 * sp * WR)
        if lag is None: k = int(a * sp * WR); q = r[max(0, k - int(.3 * WR)):k + int(.3 * WR)]; lag = max(0, k - int(.3 * WR)) + int(q.argmax()); v = q.max()
        else: v = r[lag + i - w:lag + i + w + 1].max()
        z = np.random.default_rng(8).integers(w, len(r) - w - 1, 2000); z = z[np.abs(z - lag - i) > WR // 2]; o.append((float(v), float(np.mean([r[u - w:u + w + 1].max() >= v for u in z]))))
    return o
def text(o): return " ".join("%.3f(%.2f%%)" % (v, 100 * s) for v, s in o), all(s <= .01 for v, s in o[1:])
n = [0, 0]
for g in G:
    side, name, at, sp, rev = int(g[1]), g[2], float(g[4]), float(g[10]) if float(g[10]) else float(g[6]), int(g[8]); l = K[g[0]]; s0 = max(0, at - LEN / 2); a = ff(["-ss", "%.3f" % s0, "-t", str(LEN + 6), "-i", str(P / l[4]), "-ar", str(SR)], int(l[2])); x = (a[side] if side < 2 else a[0] - a[1]).copy()
    o, ok = text(look(x, name, sp, rev, at - s0)); y = speed(S[name], sp); y = y[::-1] if rev else y; i = int((at - s0) * SR) + len(y) // 2; h = x.copy(); f = lambda q: band(q, LO * sp, min(TOP, HI * sp)).std(); h[i:i + len(y)] += y / f(y) * f(x[i:i + len(y)]) * 10 ** (-12 / 20); o2, ok2 = text(look(h, name, sp, rev, i / SR)); n[0] += ok2; n[1] += 1
    print("%s %s side %s %s s, %s, speed %.4f%s, shape %s wave %s: whole, first, second (share of other positions) %s %s | planted 12 dB under: %s %s" % (g[0], l[4].split("/")[-1][:36], "LRD"[side], g[4], name, sp, " backwards" if rev else "", g[3], g[9], o, "CONFIRMED" if ok else "no", o2, "found" if ok2 else "missed"), flush=True)
print("positive control: %d of %d" % tuple(n))
