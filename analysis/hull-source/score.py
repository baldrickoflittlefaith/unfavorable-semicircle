"""score.py BYTES.npy PATHLIST OUT.tsv [power|LIMIT] : HULL's bytes against files, see CHECKS.txt test 1. Files are only read as bytes. "power": each file is given HULL's errors and set against itself."""
import sys, collections, numpy as np, scipy.fft as sf
A0, W, ST = 1294, 120, 60
b = np.load(sys.argv[1])[:22079]
def rows(p): return [(a, p[a:a+W]) for a in range(0, len(p)-W, ST) if p[a:a+W].std() > 12]
def score(x, R, lim=.95):
    if len(x) < W + 50: return 0., 0, 0.
    n = sf.next_fast_len(len(x)+240, real=True); F = sf.rfft(x, n); c1 = np.r_[0, np.cumsum(x)]; c2 = np.r_[0, np.cumsum(x*x)]; v = np.sqrt(np.maximum(c2[W:]-c2[:-W]-(c1[W:]-c1[:-W])**2/W, 100.*W)); hit = collections.Counter(); top = 0
    for a, p in R:
        q = p-p.mean(); q = q/np.sqrt((q*q).sum()); r = sf.irfft(F*sf.rfft(q, n).conj(), n)[:len(v)]/v; top = max(top, r.max())
        for k in np.flatnonzero(r >= lim): hit[int(k)-a] += 1
    if not hit: return 0., 0, top
    d, k = hit.most_common(1)[0]; return k/len(R), d, top
def main():
    mode = sys.argv[4] if len(sys.argv) > 4 else ""; H = b[A0:]; R = rows(H); B = [(a, p[::-1]) for a, p in R]; out = open(sys.argv[3], "w")
    K = []                                                                              # HULL's own errors, from words known for certain
    for w in ("Target", "K2Node", "struct", "object", "float", "bool"):
        p = np.array([len(w)+1, 0, 0, 0, *w.encode(), 0], float)
        for i in range(A0, len(b)-len(p)):
            d = b[i:i+len(p)]-p
            if (d*d).mean() < 4: K.append(d)
    K = np.concatenate(K); rng = np.random.default_rng(1)
    for f in open(sys.argv[2]):
        f = f.rstrip("\n")
        try: raw = open(f, "rb").read(3_000_000)
        except OSError: continue
        if raw[:4] != b"\xc1\x83\x2a\x9e": continue
        x = np.frombuffer(raw, "u1").astype(float)
        if mode == "power":
            if len(x) < 40000: continue
            s = len(x)//3; y = np.clip(x[s:s+22079-A0]+rng.choice(K, 22079-A0)[:len(x[s:s+22079-A0])], 0, 255); r = rows(y); q = score(x, r); z = score(x, [(a, p[::-1]) for a, p in r])
        else: q = score(x, R); z = score(x, B) if q[0] > .03 else (0, 0, 0)
        out.write("%.4f\t%d\t%.3f\t%.4f\t%d\t%s\n" % (*q, z[0], len(x), "/".join(f.split("/")[-2:]))); out.flush()
if __name__ == "__main__": main()
