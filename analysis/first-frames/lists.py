"""B of CHECKS.txt: which place of the list does each frame show, at the start and at the end of each file?  Input: one mean colour a frame, viewer/composites.
Run from the project folder:  OMP_NUM_THREADS=1 nice PYTHON -B analysis/first-frames/lists.py > analysis/first-frames/lists.txt
Shift = number of frames by which the list runs late. 0 = frame 0 shows the first entry and the list is in step from there; 1 = one frame too many before it."""
import numpy as np
from PIL import Image
V = "viewer/composites/"; rd = lambda p: np.fromfile(V + p + ".rgb", np.uint8).reshape(-1, 3).astype(float); st = lambda x: np.abs(np.diff(x, axis=0)).max(1)      # st[i] = step from frame i to i + 1
def ends(x, n=None): n = n or max(1000, len(x) // 10); return (("first tenth", 0, min(n, len(x))), ("last tenth", max(0, len(x) - n), len(x)))
print("MOTH: the shift at which the formula misses least (mean miss in levels at the frames round each change of colour)")
exec(open("analysis/moth-page/walk/every_frame.py").read().split("def video")[0].split('"""')[2])
MX = [k for k in range(56) if k != 46]; full = {k: rd(f"series/moth-{k}") for k in MX}; s0 = {k: k * 1000000 - (1668 if k > 47 else 0) for k in MX}; S, N = np.zeros((9801, 3)), np.zeros(9801)
for k in range(5):
    p, h = place(s0[k] + np.arange(len(full[k]))); N += np.bincount(p, minlength=9801)
    for c in range(3): S[:, c] += np.bincount(p, full[k][:, c], 9801)
C = S / np.maximum(N, 1)[:, None]; tab = {}
for k in MX:
    x = full.pop(k); r = []
    for nm, a, b in ends(x):
        f = np.arange(a + 4, b - 4); f = f[x[f].max(1) > 8]; e = [np.abs(x[f] - C[place(s0[k] + f - s)[0]]).mean() for s in range(-3, 4)]; r += [int(np.argmin(e)) - 3, round(min(e), 3), round(sorted(e)[1], 3)]
    f0 = [int(np.argmin([np.abs(x[f] - C[place(s0[k] + max(0, f - s))[0]]).max() for s in range(3)])) for f in range(3)]; tab.setdefault((len(x), r[0], r[3]), []).append(k)
for k, v in tab.items(): print(f"   {k[0]} frames, shift {k[1]} in the first tenth, {k[2]} in the last: MOTH {v}")
def groups(name, x, g, n=None):
    """mean step after each place of a group of g frames, in the first and in the last tenth"""
    d = np.minimum(st(x), 20); out = []
    for nm, a, b in ends(x, n): i = np.arange(a, b - 1); out.append(f"{nm} " + " ".join(f"{d[i[i % g == k]].mean():.2f}" for k in range(g)))
    print(f"   {name}: {len(x)} frames, {len(x) % g} over a multiple of {g} | " + " | ".join(out))
print("Groups of 6 (corners 1 2 3 3 4 1: the smallest step stands between places 2 and 3). Mean step after frame 0, 1, .. 5 of each six, counted from frame 0"); 
for k in range(16): groups(f"LOCUS {k}", rd(f"series/locus-{k}"), 6)
groups("STEM", rd("one-offs/stem"), 6); groups("CULLET", rd("one-offs/cullet"), 6); groups("ROOT (copy of LOCUS 12, third channel)", rd("one-offs/root"), 6)
print("Colours held for 2 frames (step after frame 0 must be the small one)"); [groups(f"DUAL {k}", rd(f"series/dual-{k}"), 2) for k in range(10)]
print("Groups of 3 (the large step stands after the last corner). FEND's list of 1,000,000 is divided into videos of 50,000, so video k must have its large step after place (2 - 50,000 k) mod 3")
D = [rd(f"series/fend-{k}") for k in range(20)]
for k, x in enumerate(D):
    d = np.minimum(st(x), 20); o = []
    for nm, a, b in ends(x[:50000]): i = np.arange(a, b - 1); o.append(int(np.argmax([d[i[i % 3 == j]].mean() for j in range(3)])))
    print(f"   FEND {k}: expected after place {(2 - 50000 * k) % 3}, found {o} | last steps {st(x)[-4:].round(1).tolist()}")
groups("DIAGONAL", rd("one-offs/diagonal"), 3); [groups(f"SLIM {k} from frame 2", rd(f"series/slim-{k}")[2:], 3) for k in range(4)]
print("Rate changes: frame f shows entry floor((f - s) x r / 30 + q). Best s (steps of 1/20 of a frame) from the places of the repeats, in the first and last tenth. 'in step' = s in 0 to 30/r covers entry 0 without surplus")
def rate(name, x, r, fps=30, n=None):
    d = np.minimum(st(x), 20); o = []; cyc = fps / r
    for nm, a, b in ends(x, n):
        f = np.arange(a, b); best = []
        for s in np.arange(0, fps / abs(fps - r) if fps != r else 1, .05):
            e = np.floor((f - s) * r / fps + 1e-9); rep = np.diff(e) == 0
            if 0 < rep.sum() < len(rep): best.append((d[a:b - 1][rep].mean() - d[a:b - 1][~rep].mean(), s))
        m = min(best)[0]; ss = [s for v, s in best if v < m + 1e-6]; o.append(f"{nm}: s {min(ss):.2f} to {max(ss):.2f}, step at repeats {m:.2f} below the others")
    print(f"   {name}: {len(x)} frames, first ten steps {d[:10].round(0).astype(int).tolist()} | " + " | ".join(o))
for k in range(32): rate(f"BROTHER {k}", rd(f"series/brother-{k}"), 23)
rate("HARVEST", rd("one-offs/harvest"), 14, 15)
for t in ("PORT", "RUN", "NODE"): rate(t + " (third channel)", rd("one-offs/" + t.lower()), 25)
print("FOND: 5,700 colours, 7.5 frames each. Frames of the first changes, and of the last; without surplus frame 0 opens the first colour and the changes fall at 7 or 8, 15, 22 or 23, 30")
for k in range(8):
    x = rd(f"series/fond-{k}"); c = np.flatnonzero(st(x) > 6) + 1; h = np.bincount(c % 15, minlength=15); h2 = np.bincount(c[c > 38000] % 15, minlength=15); print(f"   FOND {k}: {len(x)} frames, changes at {c[:8].tolist()} .. {c[-4:].tolist()} | changes by place in 15 {h.tolist()} | last tenth {h2.tolist()}")
print("BRILL's picture (posted in 2022): frame f shows pixel first + (f - s) x r / 30. Best s in frames, by likeness, first and last tenth")
Q = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).reshape(-1, 3).astype(float).mean(1)
def laid(name, x, r, first):
    y = x.mean(1); o = []
    for nm, a, b in ends(x):
        f = np.arange(a + 8, b); z = []
        for s in np.arange(-3, 6, .1): i = np.floor(first + (f - s) * r / 30 + 1e-9).astype(int); ok = (i >= 0) & (i < len(Q)); z.append((np.corrcoef(y[f][ok], Q[i[ok]])[0, 1], s))
        m = max(z); near = [s for v, s in z if v > m[0] - .003]; o.append(f"{nm}: s {m[1]:.1f} ({min(near):.1f} to {max(near):.1f}), likeness {m[0]:.3f}")
    print(f"   {name}: {len(x)} frames, first steps {st(x)[:5].round(0).astype(int).tolist()} | " + " | ".join(o))
for k in range(16): laid(f"BRINE {k}", rd(f"brine/{k}"), 55.5, 1e4 * k)
laid("BRILL 49999 long", rd("one-offs/brill-49999-long"), 38, 0)
print("Pictures by count: frames, nearest rectangle, rest"); [print(f"   {t}: {len(rd(p))} - {n} = {len(rd(p)) - n}") for t, p, n in (("RAPID", "one-offs/rapid", 250000), ("LOYAL", "one-offs/loyal", 65536), ("JALVINSACH", "one-offs/jalvinsach", 250000), ("GOLDEN", "one-offs/golden", 591361), *[(f"BROAD {k}", f"series/broad-{k}", 100000) for k in range(10)])]
print("CLEAN: 31 entries in 30 frames, rows of 512. Across each join of two videos: how many frames too many stand there? Likeness of the row before with the row after")
X = [rd(f"series/clean-{k}").mean(1) for k in range(8)]; tot = []
for k in range(7):
    a, b = X[k], X[k + 1]; z = []
    for e in np.arange(-3, 9, 1.):
        g = 0
        for m in range(1, 7):
            L = m * 512 * 30 / 31 + e; i = np.arange(int(len(a) - L) + 1, len(a)); i = i[i + L >= len(a) + 5]; j = i + L - len(a); g += np.corrcoef(a[i], np.interp(j, np.arange(len(b)), b))[0, 1] / 6
        z.append(g)
    tot.append(z); print(f"   join {k}-{k + 1}: best {int(np.argmax(z)) - 3} too many; by number -3 .. 8 {np.round(z, 2).tolist()}")
print("   all joins:", np.round(np.mean(tot, 0), 3).tolist())
print("BREADTH: equal neighbours by place in 90, both files"); H = []
for k in (0, 1):
    x = rd(f"series/breadth-{k}"); e = st(x) <= 1; H.append([np.array([e[a:b][np.arange(a, a + len(e[a:b])) % 90 == j].mean() for j in range(90)]) for a, b in ((len(x) - 250000, len(x)), (0, 250000), (len(x) // 2, len(x) // 2 + 200000))])
z = [np.corrcoef(H[0][0], np.roll(H[1][1], s))[0, 1] for s in range(90)]; o = np.argsort(z)[::-1][:3]; print(f"   end of BREADTH 0 against the start of BREADTH 1: likeness at shift {o.tolist()} = {np.array(z)[o].round(3).tolist()}; without surplus the shift is {788571 % 90} (turn {(-788571) % 90})")
