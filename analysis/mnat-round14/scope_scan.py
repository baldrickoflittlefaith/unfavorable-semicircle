"""Test 1, step 2: every second of every two-channel soundtrack, left against right. Writes scope_scan.tsv: title, seconds heard, seconds with two different channels, lowest entropy difference, its second, 1% value. Run: python3 -B scope_scan.py"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import subprocess, numpy as np, sys
SR = 44100; K = 48; D = "analysis/mnat-round14/"
rng = np.random.default_rng(14)
def cells(u, v):
    a = np.floor((u + 2.5) / 5 * K).astype(np.int32); b = np.floor((v + 2.5) / 5 * K).astype(np.int32); ok = (a >= 0) & (a < K) & (b >= 0) & (b < K)
    c = np.bincount(a[ok] * K + b[ok], minlength=K * K); p = c[c > 0] / c.sum(); return -(p * np.log2(p)).sum()
def white(x):
    x = x - x.mean(0); s = x.std(0)
    if s.min() < 1e-4: return None
    x = x / s; r = float((x[:, 0] * x[:, 1]).mean())
    if abs(r) > .999: return None
    a = (x[:, 0] + x[:, 1]) / np.sqrt(2 * (1 + r)); b = (x[:, 0] - x[:, 1]) / np.sqrt(2 * (1 - r)); return np.stack([(a + b) / 2 ** .5, (a - b) / 2 ** .5], 1)
def score(x):
    w = white(x)
    if w is None: return None
    return cells(w[:, 0], w[:, 1]) - cells(w[:, 0], rng.permutation(w[:, 1]))
def read(f, chunk=SR * 60, ss=0, t=None):
    c = ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", f, "-vn", "-ar", str(SR), "-f", "f32le", "-"]
    p = subprocess.Popen(c, stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    while True:
        b = p.stdout.read(chunk * 8)
        if len(b) < 8: break
        yield np.frombuffer(b[:len(b) // 8 * 8], "<f4").reshape(-1, 2)
if __name__ == "__main__":
    out = open(D + "scope_scan.tsv", "w"); out.write("title\tseconds heard\ttwo channels\tlowest\tat second\t1% value\tmiddle\n")
    for l in open(D + "scope_list.tsv"):
        t, ch, dur, f = l.rstrip("\n").split("\t")
        if ch != "2": continue
        S = []; heard = 0; n = 0
        for x in read(f):
            for i in range(0, len(x) - SR // 2, SR):
                y = x[i:i + SR]; 
                if y.std() > 1e-4:
                    heard += 1; s = score(y.astype(np.float64))
                    if s is not None: S.append((s, n))
                n += 1
        if S: v = np.array([s for s, _ in S]); m = min(S); out.write(f"{t}\t{heard}\t{len(S)}\t{m[0]:.3f}\t{m[1]}\t{np.quantile(v, .01):.3f}\t{np.median(v):.3f}\n")
        else: out.write(f"{t}\t{heard}\t0\t\t\t\t\n")
        out.flush()
