"""Test 1b, step 1: seconds in which both the common and the opposite part of a two-channel sound repeat 15 to 120 times a second. Writes scope_loop.tsv. Run: python3 -B scope_loop.py"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import sys, csv, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from scope_scan import read, SR
D = "analysis/mnat-round14/"; N = 1 << 17; A, B = SR // 120, SR // 15
def parts(x):
    x = x - x.mean(0); s = x.std(0)
    if s.min() < 1e-4: return None
    x = x / s; a, b = x[:, 0] + x[:, 1], x[:, 0] - x[:, 1]; sa, sb = a.std(), b.std()
    return None if min(sa, sb) < .05 else (a / sa, b / sb)
def loop(x):                                                               # P and its delay in samples
    p = parts(x)
    if p is None: return None
    c = []
    for v in p:
        F = np.fft.rfft(v, N); q = np.fft.irfft(F * np.conj(F), N)[A:B + 1]; e = np.append(0, np.cumsum(v ** 2)); L = np.arange(A, B + 1); c.append(q / np.sqrt(np.maximum(e[len(v) - L] * (e[-1] - e[L]), 1e-9)))
    m = np.minimum(*c); j = int(m.argmax()); return float(m[j]), A + j
if __name__ == "__main__":
    F = {l.split("\t")[0]: l.rstrip("\n").split("\t")[3] for l in open(D + "scope_list.tsv")}; seen = []; out = open(D + "scope_loop.tsv", "w"); out.write("title\tseconds tested\tseconds with P of 0.8 or more\tbest seconds (second:P:rounds a second)\n")
    for r in sorted((r for r in csv.DictReader(open(D + "scope_scan.tsv"), delimiter="\t") if r["lowest"]), key=lambda r: float(r["lowest"])):
        k = (float(r["lowest"]), int(r["at second"])); t = r["title"]
        if t in ("BERING", "MOTH 47") or any(abs(k[0] - a) < .012 and abs(k[1] - b) <= 1 for a, b in seen): continue
        seen.append(k); S = []; n = 0; tested = 0
        for x in read(F[t]):
            for i in range(0, len(x) - SR // 2, SR):
                y = x[i:i + SR]
                if y.std() > 1e-4:
                    q = loop(y.astype(float)); 
                    if q: tested += 1; S.append((q[0], n, SR / q[1]))
                n += 1
        S.sort(reverse=True); g = [s for s in S if s[0] >= .8]; best = []
        for s in g:
            if all(abs(s[1] - b[1]) >= 5 for b in best): best.append(s)
            if len(best) == 4: break
        out.write(f"{t}\t{tested}\t{len(g)}\t" + " ".join(f"{s[1]}:{s[0]:.2f}:{s[2]:.1f}" for s in best) + (f"\tbest of all {S[0][0]:.2f}" if S else "") + "\n"); out.flush()
