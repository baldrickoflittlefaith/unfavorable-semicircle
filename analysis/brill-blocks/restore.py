"""Puts the right side back in order.   PY restore.py WORK > restore.txt ; WORK/tapeA.npy (places -1 to 614), WORK/tapeB.npy (the rest), 44,100 a second"""
from common import *
RR = [l.split() for l in list(open(H + "/placed.tsv"))[1:]]; RR = [(int(a), int(b), float(u), float(v), int(d), s) for a, b, u, v, d, s in RR if s != "OPEN"]
x = np.array(A[:, 1], float); N = 34544                                    # samples in a block (34,544.255)
def block(k, d, x=x, n=N):
    u = (P0 + k * B + ((np.arange(n) + .5) / n * B if d == 0 else B - (np.arange(n) + .5) / n * B)) * R - .5; i = np.floor(u).astype(int); f = u - i; i = np.clip(i, 0, len(x) - 2); return x[i] * (1 - f) + x[i + 1] * f
VOICE = set(range(127, 143)) | set(range(802, 818)) | set(range(1270, 1286)); where = {}
for a, b, u, v, d, s in RR:
    for k in range(a, b + 1): where.setdefault(round(u + (k - a) * (1 - 2 * d), 4), []).append((k, d))
lk = lambda a, b: float(np.corrcoef(np.diff(a), np.diff(b))[0, 1])
tape = {}; nc = []; al = []
for m in sorted(where):
    v = [q for q in where[m] if q[0] not in VOICE] or where[m]; bl = [block(*q) for q in v]
    if len(bl) > 1:
        C = np.array([[lk(p, q) for q in bl] for p in bl]); j = int(C.sum(1).argmax()); ok = [i for i in range(len(bl)) if C[j, i] >= .8]; al += [C[j, i] for i in range(len(bl)) if i != j]; bl = [bl[i] for i in ok]
    nc.append(len(bl)); tape[m] = np.mean(bl, 0)
ma = [m for m in tape if m <= 614 and m % 1 == 0]; mb = [m for m in tape if m > 614]; full = [m for m in range(-1, 615)]; miss = [m for m in full if m not in tape]
print(f"output blocks placed (proven or likely): {sum(b - a + 1 for a, b, *_ in RR)} of {NB} = {sum(b - a + 1 for a, b, *_ in RR) / NB:.1%}; of these, reading A {sum(len(where[m]) for m in ma)}, reading B {sum(len(where[m]) for m in mb)}")
print(f"reading A: source places -1 to 614 = 616 blocks = {616 * B:.2f} s; missing: {miss}; reading B on the right: {len(mb)} places = {len(mb) * B:.0f} s, between {min(mb):.2f} and {max(mb):.2f}")
print(f"a source place is averaged from {np.mean(nc):.2f} copies; likeness of a copy with the others, middle {np.median(al):.3f}, a tenth under {np.percentile(al, 10):.3f}")
np.save(W + "tapeA.npy", np.concatenate([tape.get(float(m), tape.get(m, np.zeros(N))) for m in full]).astype("f4")); np.save(W + "tapeB.npy", np.concatenate([tape[m] for m in sorted(mb)]).astype("f4")); np.save(W + "mb.npy", np.array(sorted(mb)))
r = []
for m in sorted(mb):
    if r and abs(m - r[-1][1] - 1) < .01: r[-1][1] = m
    else: r.append([m, m])
print("reading B, stretches:", ", ".join(f"{a:.2f}-{b:.2f}" for a, b in r))
# one clock through the whole of A?
T = np.load(W + "tapeA.npy").astype(float); fs = N / B; n = 8 * N
for f0 in (2400., 1200., 5000.):
    ph = []; st = []
    for i in range(0, len(T) - n, n):
        v = np.diff(T[i:i + n]) ** 2; v = np.minimum(v / v.mean(), 20); v = (v - v.mean()) * np.hanning(n - 1); t = (np.arange(n - 1) + i) / fs; F = lambda f: (v * np.exp(-2j * np.pi * f * t)).sum(); z = F(f0); bg = np.median([abs(F(f0 + e)) for e in np.r_[np.linspace(-12, -3, 12), np.linspace(3, 12, 12)]]); ph.append(np.angle(z)); st.append(abs(z) / bg)
    st = np.array(st); ph = np.array(ph); g = st > 4; rr = abs(np.exp(1j * ph[g]).mean()); print(f"line at {f0:.0f} a second in A, 77 pieces of eight blocks: over 4 x its neighbours in {g.sum()}; their phases agree {rr:.2f} (1 = one clock without a break; chance about {1 / np.sqrt(max(g.sum(), 1)):.2f}); phases by piece in degrees:", " ".join(f"{np.degrees(p):.0f}" if q else "-" for p, q in zip(ph, g)))
