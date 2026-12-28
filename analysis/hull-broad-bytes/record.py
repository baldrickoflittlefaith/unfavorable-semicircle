"""record.py DIR LIST : the fields round K2Node in genuine Blueprint packages, laid on HULL. Run: PYTHON -B record.py DIR LIST"""
import sys, re; from solver import *; from collections import Counter
D = sys.argv[1]; x = np.load(D+"/hull.npy"); A, P0 = .75, .70; per = 3; rng = np.random.default_rng(3)
def wave(R): return cuts(x, [A+P0/R], R, int(11.37*R)-2, per)[0].clamp(0, 255)
def lay(z, T, lo, hi):
    """T: records x bytes; misfit over places lo to hi of the record, at every value of the wave -> records x places"""
    n = T.shape[1]; pos = torch.arange(lo, hi, 1/per, device=dev); K = kern(pos[:, None]-torch.arange(n, device=dev, dtype=torch.float32)[None], .955, 60); m = torch.clamp(torch.tensor(T, device=dev, dtype=torch.float32)@K.T, 0, 255); F = z.unfold(0, m.shape[1], per); return (((F**2).sum(1)[None]-2*m@F.T+(m**2).sum(1)[:, None])/m.shape[1]).clamp(min=0).sqrt()
C = Counter()
for f in open(sys.argv[2]).read().split():
    b = open(f, "rb").read()
    for m in re.finditer(rb"\x07\0\0\0K2Node\0", b): C[b[m.start()-9:m.start()+33]] += 1
S = list(C); T = np.array([np.frombuffer(s, "u1") for s in S], "f4"); print("different records of 42 bytes in the genuine files:", len(S)); z = wave(1829.72); e = lay(z, T, 6, 38).cpu().numpy()
best = e.min(0); k = np.argsort(best); pl = []
for i in k:
    if best[i] > 8: break
    if all(abs(i-j) > 20 for j in pl): pl.append(i)
print("places with misfit under 8 over the 32 middle bytes: %d" % len(pl)); C1 = Counter(); ok = 0
def moved(t, d):
    """the bytes after K2Node 0 (place 20 on) moved by d values"""
    u = t.copy(); u[20:] = 0; u[20+d:] = t[20:len(t)-d]; return u
print("place (value), best genuine record, misfit | its fields moved by 1, 2, 3 | best and median of 200 shuffles of its bytes")
for i in sorted(pl):
    r = e[:, i].argmin(); t = T[r]; w = re.sub(rb"[^ -~]+", b" ", S[r][9:]).decode(); q = lay(z, np.array([moved(t, d) for d in (1, 2, 3)]), 6, 38)[:, i].cpu().numpy(); s = lay(z, np.array([rng.permutation(t) for _ in range(200)]), 6, 38)[:, i].cpu().numpy(); good = e[r, i] < min(q.min(), s.min())/2; ok += good; C1[w] += 1; print("  %6d  %-28s %.2f | %s | %.1f %.1f %s" % (i+9, w, e[r, i], " ".join("%.1f" % a for a in q), s.min(), np.median(s), "PASSES" if good else ""))
print("passes at %d places; records: %s" % (ok, dict(C1)))
al = lay(z, np.array([rng.permutation(T[e[:, pl[0]].argmin()]) for _ in range(1000)]), 6, 38); print("1,000 shuffles of the bytes of the best record, at ALL places of the sound: lowest %.2f" % al.min().item())
for q in (.98, .99, .995, 1.005, 1.01, 1.02): print("rate x %.3f, best place at any of 20 starts: %.2f" % (q, min(lay(cuts(x, [A+p/20/1829.72], 1829.72*q, int(11.3*1829.72*q), per)[0].clamp(0, 255), T, 6, 38).min().item() for p in range(20))))
