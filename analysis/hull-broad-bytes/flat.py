"""flat.py DIR : heights of flat runs (5 values and more) in BROAD, and function beginnings after them. Run: PYTHON -B flat.py DIR"""
import sys; from solver import *
x = np.load(sys.argv[1]+"/broad.npy", mmap_mode="r"); R = 4419.19; FS = 44100; n = int(4.2*FS/R); H = np.zeros(300); W30 = {}; places = []
for a in range(0, int(3199*FS), 60*FS):
    y = np.asarray(x[a:a+60*FS+n]).astype("f8")/128+128; c = np.cumsum(np.r_[0, y]); c2 = np.cumsum(np.r_[0, y*y]); m = (c[n:]-c[:-n])/n; s = np.sqrt(np.maximum((c2[n:]-c2[:-n])/n-m*m, 0)); g = (s < 6) & (m > 12) & (m < 243); i = np.flatnonzero(g); 
    if not len(i): continue
    for r in np.split(i, np.flatnonzero(np.diff(i) > n//2)+1): k = r[s[r].argmin()]; H[int(round(m[k]))] += 1; W30.setdefault(int(round(m[k])), set()).add((a+k)//FS//30); places.append(((a+k)/FS, m[k]))
np.save(sys.argv[1]+"/flat.npy", np.array(places)); base = np.median([H[h] for h in range(20, 236) if not 200 <= h <= 208]); print("flat runs %d; median count for one height, 20 to 235: %.0f" % (H.sum(), base)); o = np.argsort(-H[20:236])[:16]+20; print("highest: "+"  ".join("%d: %d (%d places of 30 s)" % (h, H[h], len(W30[h])) for h in o)); print("heights 196 to 212:", H[196:213].astype(int).tolist(), "| 136 to 152:", H[136:153].astype(int).tolist())
P = np.array(places); t = P[np.abs(P[:, 1]-204) < 6, 0]; print("runs near 204 by 100 s:", np.histogram(t, np.arange(0, 3301, 100))[0].tolist()); q = P[np.abs(P[:, 1]-180) < 6, 0]; print("runs near 180 by 100 s:", np.histogram(q, np.arange(0, 3301, 100))[0].tolist())
rng = np.random.default_rng(6); per = 3
def model(T): T = torch.tensor(T, device=dev, dtype=torch.float32); L = T.shape[1]; pos = torch.arange(1, L-2.5, 1/per, device=dev); return torch.clamp(kern(pos[None, :]-torch.arange(L, device=dev, dtype=torch.float32)[:, None], .955, 60).T@T.T, 0, 255).T
for nm, b in (("55 8B EC (32 bits)", [85, 139, 236]), ("8B FF 55 8B EC (32 bits)", [139, 255, 85, 139, 236]), ("48 83 EC (64 bits)", [72, 131, 236]), ("48 89 5C 24 (64 bits)", [72, 137, 92, 36]), ("40 53 48 83 EC (64 bits)", [64, 83, 72, 131, 236]), ("83 EC (32 bits)", [131, 236]), ("8B 44 24 (32 bits)", [139, 68, 36]), ("56 8B F1 (32 bits)", [86, 139, 241]), ("55 8B EC 6A FF 68 (32 bits)", [85, 139, 236, 106, 255, 104])):
    import itertools; o = [b]+[list(p) for p in set(itertools.permutations(b)) if list(p) != b][:120]; T = np.array([[204]*6+p+[128, 128] for p in o]); m = model(T); cnt = np.zeros(len(o))
    for i in range(0, len(t), 400):
        F = torch.stack([cuts(x, t[i:i+400]+d/8/R, R, 16+len(b), per) for d in range(-16, 24)], 1).clamp(0, 255)
        e = torch.stack([((F[:, :, j:j+m.shape[1]][None]-m[:, None, None])**2).mean(3).sqrt().amin(2) for j in (0,)]).amin(0); cnt += (e < 10).sum(1).cpu().numpy()
    print("after CC CC CC CC: %-28s %5d places; its bytes in %d other orders: highest %d, median %d" % (nm, cnt[0], len(o)-1, cnt[1:].max(), np.median(cnt[1:])))
