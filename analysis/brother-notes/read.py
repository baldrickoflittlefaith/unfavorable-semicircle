"""Reads one soundtrack with samples learned from itself.   WORK=FOLDER python -B read.py VIDEO LENGTH   -> FOLDER/dict-V-L.npz, notes-V-L.tsv, a line in FOLDER/read-V-L.txt"""
from reader import *; import scipy.signal as ss
v = sys.argv[1]; Lsec = float(sys.argv[2]); L = int(Lsec * SR); Y = ready(v if v == "RATE" else int(v)); S = Sound(Y); LS = list(range(-12, 13)); FS = list(range(-24, 25)); rg = np.random.default_rng(5); t0 = time.time(); tag = "%s-%s" % (v, sys.argv[2])
raw = [level(even(dec(path(v if v == "RATE" else int(v)))[c]), .1)[:S.n] for c in (0, 1)]; live = np.stack([r > .02 * r.max() for r in raw])
def onsets(y):                                   # change of loudness in 24 bands between the 30 ms before and after
    f, t, Z = ss.stft(y, SR, nperseg=180, noverlap=150, boundary=None); p = np.abs(Z) ** 2; b = np.array_split(np.arange(2, 70), 24); q = np.log10(np.stack([p[i].mean(0) for i in b]) + 1e-3); h = 6; a = np.cumsum(np.pad(q, ((0, 0), (1, 0))), 1); m = (a[:, h:] - a[:, :-h]) / h; d = np.abs(m[:, h:] - m[:, :-h]).mean(0); pk = ss.find_peaks(d, height=.2, distance=10)[0]; return [(int((t[k + h]) * SR), float(d[k])) for k in pk]
on = [(c, k) for c in (0, 1) for k, d in onsets(Y[c]) if k + L < S.n and live[c][k + L // 2]]; D_, thr, refs, info = [], [], [], []; tried = set()
def frac(c, k): return float((S.R[c, k:k + L].norm() / S.X[c, k:k + L].norm().clamp(min=1e-6)))
while len(D_) < 24 and time.time() - t0 < 1500:
    left = [(c, k) for c, k in on if (c, k) not in tried and frac(c, k) > .75]
    if not left: break
    best = (0,); pickd = [left[i] for i in rg.choice(len(left), min(24, len(left)), replace=False)]
    for c, k in pickd:
        k0 = max(0, k - int(.005 * SR)); ref = S.R[c, k0:k0 + L].cpu().numpy(); A = atoms(ref, LS[::1], L, tun=(0.,)); V = table(S, A, 1)[0]; t = max(.12, float(table(S, atoms(ref, LS, L, True, tun=(0.,)), 1)[0].max())); q = (V / t).amax((0, 1)); b = int(k0 / SR / BIN); q[max(0, b - 3):b + 4] = 0; w = int(Lsec / BIN); q = torch.nn.functional.max_pool1d(q[None, None], 2 * w + 1, 1, w)[0, 0] * (torch.nn.functional.max_pool1d(q[None, None], 2 * w + 1, 1, w)[0, 0] == q); g = q >= 1.5; n = int(g.sum()); score = float((q * g).sum())
        if n < 3: tried.add((c, k))
        if n >= 3 and score > best[0]: best = (score, ref, c, k0, n)
    if best[0] == 0:
        if len(left) <= 24: break
        continue
    ref = best[1]; refs.append(ref); D_.append(atoms(ref, LS, L)); thr.append(bound(S, ref, LS, L)); info.append((best[2], best[3] / SR, best[4])); old = {}
    for _ in range(3):                           # this sample's notes off, then the next is sought
        o = pick(S, D_[-1:], thr[-1:], LS)
        if not o: break
        take(S, D_[-1:], o)
S = Sound(Y); D_ = [atoms(r, FS, L) for r in refs]; thr = [bound(S, r, FS, L) for r in refs]; nt = read(S, D_, thr, FS) if refs else []
cov = np.zeros((2, S.n), bool)
for c, i, s, k, l, q, j, u in nt: cov[c, k:k + len(D_[i][3 * j])] = True
share = (cov & live).sum() / live.sum(); np.savez(W / ("dict-%s.npz" % tag), **{"r%02d" % i: r for i, r in enumerate(refs)})
with open(W / ("notes-%s.tsv" % tag), "w") as f:
    print("side", "sample", "semitone", "seconds", "likeness", "times_backwards", sep="\t", file=f); [print("LR"[c], "S%02d" % i, s, "%.4f" % (k / SR), "%.3f" % l, "%.2f" % q, sep="\t", file=f) for c, i, s, k, l, q, j, u in sorted(nt, key=lambda x: x[3])]
if refs:                                         # planted notes
    base = nt; out = []
    for lab, g in (("equal", 1.), ("6 dB under", .5)):
        Z = torch.tensor(Y, device=G); pl = []; tries = 0; busy = []
        while len(pl) < 100 and tries < 20000:
            tries += 1; c = int(rg.integers(2)); k = int(rg.integers(S.n - L)); i = int(rg.integers(len(refs))); s = int(rg.integers(-12, 13)); a = D_[i][3 * (s + 24) + 1]; m = len(a)
            if not live[c][k + m // 2] or any(c == b[0] and abs(k - b[1]) < 1.0 * L for b in busy): continue
            busy.append((c, k)); Z[c, k:k + m] += a * float(g * torch.tensor(Y[c, k:k + m]).norm()); pl.append((c, i, s, k))
        S2 = Sound(Z.cpu().numpy()); n2 = read(S2, D_, thr, FS); ok = sum(any(x[0] == c and x[1] == i and x[2] == s and abs(x[3] - k) < .05 * SR for x in n2) for c, i, s, k in pl)
        bs = collections.defaultdict(list); [bs[x[:3]].append(x[3]) for x in base]; new = sum(1 for x in n2 if not any(abs(x[3] - q) < .05 * SR for q in bs[x[:3]]) and not any(x[0] == c and abs(x[3] - k) < .4 * SR for c, i, s, k in pl)); out.append("%s: %d of %d right, %d new far from any" % (lab, ok, len(pl), new))
else: out = ["no samples"]
line = "BROTHER %s, length %s: %d samples, %d notes, time with sound covered %.2f; planted %s; %.0f s" % (v, sys.argv[2], len(refs), len(nt), share, "; ".join(out), time.time() - t0); print(line, flush=True); open(W / ("read-%s.txt" % tag), "w").write(line + "\n" + "".join("  S%02d from %s %.3f s, returned %d times when learned; notes %d, pitches %s\n" % (i, "LR"[a], b, n, sum(x[1] == i for x in nt), dict(collections.Counter(x[2] for x in nt if x[1] == i).most_common(8))) for i, (a, b, n) in enumerate(info)))
