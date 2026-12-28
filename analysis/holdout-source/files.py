"""files.py POINTS.npz CORPUS.bin CORPUS.tsv OUT.tsv [START END] : rows of points of single noises on every byte of the files (signed bytes), forwards and backwards. Files are data and never run. Needs torch; uses the graphics card only if 6 GB of it are free, else two processor threads."""
import sys, numpy as np, torch
torch.set_num_threads(2); dev = "cuda" if torch.cuda.is_available() and torch.cuda.mem_get_info()[0] > 6e9 else "cpu"
if dev == "cuda": torch.cuda.set_per_process_memory_fraction(.25)
P = np.load(sys.argv[1])["P"]; T = 1/.2708476; AL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "; per = 44106.16/8.82/4/T; X = []; nm = []
for c in "aehinotsluAdg":
    k = AL.index(c); a = int(k*per)+6; q = P[a:a+326]
    if np.isfinite(q).all(): X.append(np.clip(q-np.median(q), -60, 60)); nm.append((c, a))
X = np.array(X); X -= X.mean(1, keepdims=True); X /= np.linalg.norm(X, axis=1, keepdims=True); L = X.shape[1]; N = 1 << (24 if dev == "cuda" else 22)
def ft(x): b = torch.zeros(len(x), N); b[:, :L] = torch.tensor(x.astype("f4").copy()); return torch.fft.rfft(b.to(dev)).conj()
F = ft(np.concatenate([X, X[:, ::-1]])); O = ft(np.ones((1, L)))[0]; K = len(X)
def scan(y):
    """best likeness and place for each row"""
    z = torch.zeros(N, device=dev); z[:len(y)] = y.to(dev); s = torch.fft.rfft(z); m = len(y)-L; mu = torch.fft.irfft(s*O, N)[:m]/L; e = torch.fft.irfft(torch.fft.rfft(z*z)*O, N)[:m]-L*mu*mu; e = torch.sqrt(torch.clamp(e, min=L*4.)); r = []
    for f in F: c = torch.fft.irfft(s*f, N)[:m]/e; v, i = torch.topk(c, 3); r.append((v.cpu().numpy(), i.cpu().numpy()))
    return r
if __name__ == "__main__":
    rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[3])]; st = np.array([int(r[0]) for r in rows]); M = np.memmap(sys.argv[2], "i1", "r"); a, e = (int(float(v)) for v in sys.argv[5:7]) if len(sys.argv) > 6 else (0, len(M)); out = open(sys.argv[4], "a"); print(dev, nm, flush=True); best = np.zeros((2*K, 1))
    for p in range(a, e, N-L):
        y = torch.tensor(np.array(M[p:min(p+N, len(M))], "f4"))
        if len(y) <= L+3: break
        for j, (v, i) in enumerate(scan(y)):
            best[j] = max(best[j, 0], v[0])
            for vv, ii in zip(v, i):
                if vv > .45: b = p+int(ii); f = rows[np.searchsorted(st, b, "right")-1]; out.write("%.3f\t%s%s\t%d\t%s\t%d\n" % (vv, nm[j % K][0], "" if j < K else " backwards", nm[j % K][1], f[4], b-int(f[0])))
        out.flush()
    print("highest, forwards ", " ".join("%s %.2f" % (nm[j][0], best[j, 0]) for j in range(K))); print("highest, backwards", " ".join("%s %.2f" % (nm[j][0], best[K+j, 0]) for j in range(K)))
