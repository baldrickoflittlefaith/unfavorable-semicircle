"""Lays programs along LOCK's left channel at the place their own 256-pixel icon fixes, and scores every slice of 4,096 bytes there and at every place up to 400 bytes around.
  python3 -I -B analysis/lock-ico/online.py LOCK.f32 PROGRAM ...
Mark (CHECKS.txt, THE BUILD): of the slices with a likeness over 0.2 anywhere, at least 90% are best at the same distance from the line."""
import sys, os, collections, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pe_icons import icons
N, W = 4096, 400; x = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); q = (len(x) - 16) // 32; fast = lambda v: v - np.convolve(v, np.ones(9) / 9, "same")
s = fast(np.asarray(x[16:16 + q * 32, 0], float).reshape(-1, 32).mean(1)).clip(-.6, .6); M = 8192
def run(d, end, name):
    line = end + 1827; got = []; n = flat = 0; mean = []
    for a in range(min(end + 1024, len(d) - N), 0, -N):
        p = line - a - N
        if p < 0: continue
        if p + N + W > len(s): break
        v = d[a:a + N][::-1].astype(float)
        if v.std() < 5: flat += 1; continue
        n += 1; v = fast(v); v -= v.mean(); lo = max(0, p - W); w = s[lo:p + N + W]; r = np.fft.irfft(np.fft.rfft(w, M) * np.fft.rfft(v, M).conj(), M)[:len(w) - N + 1]; c = np.r_[0, np.cumsum(w * w)]; r = r / np.sqrt((v * v).sum() * (c[N:] - c[:-N])[:len(r)] + 1e-9)
        i = int(abs(r).argmax()); mean.append(r[p - lo]); 
        if abs(r[i]) > .2: got.append((a, i + lo - p, r[i], p))
    C = collections.Counter(g[1] for g in got); k = sum(v for u, v in C.items() if abs(u) <= 1); far = [g for g in got if abs(g[1]) <= 1]
    print(f"{name:12} {n} slices, {flat} flat | over 0.2 somewhere: {len(got)}, on the line {k} ({100 * k / max(1, len(got)):.0f}%) | mean likeness on the line {np.mean(mean):.4f} | last one on the line at {max([g[3] for g in far], default=0) * 32 / 48000:.0f} s | commonest distances {C.most_common(6)}", flush=True); return got
if __name__ == "__main__":
    for f in sys.argv[2:]:
        b = open(f, "rb").read(); G, ic = icons(b); o = next(o for o, z in ic.values() if z == 270376); run(np.frombuffer(b, "u1"), o + 40 + 262144, f.split("/")[-1])
