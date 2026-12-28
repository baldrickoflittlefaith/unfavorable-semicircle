"""R1-R6, A4: the hue rule on the odd bands.   nice PYTHON -B analysis/breadth-mixed/rule.py WORK > analysis/breadth-mixed/rule.txt   (after align.py)"""
import sys; sys.path.insert(0, "analysis/breadth-mixed"); from holds import *; from align import scores, path, BD
W = sys.argv[1]; F6 = np.array([[1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 1, 1], [0, 0, 1], [1, 0, 1.]]); NAME = ["red", "yellow", "green", "cyan", "blue", "magenta", "untouched"]; rng = np.random.default_rng(0)
def forms(Q): lo, hi = Q.min(1), Q.max(1); return np.concatenate([lo[:, None, None] + (hi - lo)[:, None, None] * F6, Q[:, None]], 1)
def read(O, Q): e = np.abs(forms(Q) - O[:, None]).max(-1); h = e.argmin(1); s = np.sort(e, 1); return h, s[:, 0], s[:, 1]
def r1(O, Q): return np.mean((np.abs(O.max(1) - Q.max(1)) < 6) & (np.abs(O.min(1) - Q.min(1)) < 6))
def wide(Q): s = np.sort(Q, 1); return (s[:, 2] - s[:, 0] > 60) & (np.diff(s, axis=1).min(1) > 12)
def r2(O, Q):
    w = wide(Q); O, Q = O[w], Q[w]; h, m, _ = read(O, Q); ch = np.abs(O - Q).max(1) > 8; md = np.median(Q, 1); return int(w.sum()), np.mean(m <= 8), int(ch.sum()), np.mean((np.abs(O[ch] - md[ch, None]) < 6).any(1))
show = lambda nm, O, Q: print(f"{nm:58s} R1 {r1(O, Q):.3f} | R2 wide frames %d, one of seven forms %.3f; changed %d, of these with the middle number %.3f" % r2(O, Q), flush=True)
fr, O, Q, b, s, co, edge, flip = table(W); odd = b % 2 == 1; print("frames, odd bands:", odd.sum()); show("ODD BANDS", O[odd], Q[odd]); show("even bands (looked at before)", O[~odd], Q[~odd])
sh = np.concatenate([pred(i, [min(edge[i] + 5, len(C) - 1)], flip[i])[0] for i in range(3053)]); show("control: corner of the band 5 later", O[odd], sh[odd])
h, m, m2 = read(O, Q); clear = (m < 6) & (m2 > 12); H = np.where(clear, h, -1)
B = np.arange(4000, 5500); S = scores(P, B, 5); j = path(S); Qc = np.concatenate([pred(i, [i + 5 - BD + x], f)[0] for i, x, f in zip(B, j, S[np.arange(len(B)), j].argmax(1))]); Oc = P[LIM[4000]:LIM[5500]]; n = len(Oc); er = Oc - Qc
hs = h[odd]; hs = np.resize(hs, n); lay = lambda Q, h: forms(Q)[np.arange(len(Q)), h]
show("clean bands as sent", Oc, Qc); show("KNOWN: clean bands with the hues of the odd bands, by us", lay(Oc, hs), Qc)
sl = np.repeat(rng.integers(0, 3, n // 7 + 1), 7)[:n]; show("RIVAL by us: colours slipped by 0, 1 or 2 places", np.take_along_axis(Oc, (np.arange(3) + sl[:, None]) % 3, 1), Qc); show("RIVAL by us: each colour x, y or z at random", np.take_along_axis(Oc, rng.integers(0, 3, (n, 3)), 1), Qc)
print("\nforms, odd bands, wide frames:", {NAME[i]: round(float(np.mean(h[odd & wide(Q) & (m <= 8)] == i)), 3) for i in range(7)})
w = odd & wide(Q) & (m > 8); print("wide frames in none of the seven forms:", int(w.sum()), "; largest and smallest number kept in", round(float(r1(O[w], Q[w])), 3))
lum = lambda v: (v * [.3, .59, .11]).sum(-1); w = odd & wide(Q) & (h < 6); q = Q[w]; r = np.ptp(q, axis=1)[:, None, None] * F6; r = r + (lum(q)[:, None] - lum(r))[..., None]; print(f"R6, wide frames in a changed form: largest and smallest kept {np.mean(m[w] <= 8):.3f}; brightness kept {np.mean(np.abs(r - O[w][:, None]).max(-1).min(1) <= 8):.3f}")
key = np.stack([b, (s + STEP[co]) % 16, END[co]], 1); samec = (key[1:] == key[:-1]).all(1); pr = (H[1:] >= 0) & (H[:-1] >= 0) & odd[1:] & odd[:-1]; df = H[1:] != H[:-1]; print(f"R3a: form differs from the frame before: same corner {df[pr & samec].mean():.3f} of {int((pr & samec).sum())}, other corner {df[pr & ~samec].mean():.3f} of {int((pr & ~samec).sum())}")
cm = odd & wide(Q) & (m <= 8); srt = np.ptp(Q, axis=1); X, Y, Z = Q.T; mx, mn = Q.max(1), Q.min(1); d = np.maximum(mx - mn, 1e-9); hue = np.where(mx == X, ((Y - Z) / d) % 6, np.where(mx == Y, 2 + (Z - X) / d, 4 + (X - Y) / d)); al = np.bincount(h[cm], minlength=7) / cm.sum(); worst = 0; print("R3b: form shares by the corner's own hue (sixths); wide frames never lie on a whole sixth, so nothing is left out")
for i in range(6): z = cm & (hue >= i) & (hue < i + 1); v = np.bincount(h[z], minlength=7) / z.sum(); worst = max(worst, np.abs(v - al).max()); print("    ", i, int(z.sum()), v.round(3).tolist())
print("     greatest distance from the whole:", round(float(worst), 3))
D = 1214; N = len(H); A, G = H[:-D], H[D:]; ok = (A >= 0) & (G >= 0); eq = ok & (A == G); cs = lambda v: np.r_[0, np.cumsum(v)]; co1, co2 = cs(ok), cs(eq); i = np.arange(20, N - D - 21); k1 = co1[i + 21] - co1[i - 20] - ok[i]; k2 = co2[i + 21] - co2[i - 20] - eq[i]; g = (k1 >= 20) & (k2 >= .9 * k1) & (h[i] >= 0) & (m[i] < 6) & (m2[i] > 12) & (np.ptp(Q[i + D], axis=1) > 25) & (b[i + D] % 2 == 1); i = i[g]; good = lambda f: np.mean(np.abs(lay(Q[i + D], f) - O[i + D]).max(1) <= 8)
print(f"R4: {len(i)} frames, repeated stretch: predicted {good(h[i]):.3f}; untouched corner {good(np.full(len(i), 6)):.3f}; form of a random frame {good(h[rng.permutation(i)]):.3f}")
t = np.diff(h[i], prepend=-1) != 0; I = i[t]; vv = lambda q: np.mean(np.abs(lay(Q[q], h[I]) - O[q]).max(1) <= 8); from list import entry
en = entry(414, fr); print(f"R5: {len(I)} frames of these where the form is new: frame lag 1213, 1214, 1215:", [round(float(vv(I + x)), 3) for x in (1213, 1214, 1215)], end="; ")
res = []
for L_ in range(1373, 1380): q = np.searchsorted(en, en[I] + L_); q = np.minimum(q, N - 1); hit = en[q] == en[I] + L_; res.append((L_, round(float(np.mean((np.abs(lay(Q[q], h[I]) - O[q]).max(1) <= 8)[hit])), 3)))
print("corner lag:", res, flush=True)
B = np.arange(3053, band.max()); S = scores(P, B, 35); j = path(S, .7); u = j >= 0; B, j = B[u], j[u]; fl = S[np.flatnonzero(u), j].argmax(1); print("\nA4: bands after 3,052 in BREADTH 0:", len(B)); tot = 0; out = []
for x, y, f in zip(B, j, fl):
    q = pred(x, [x + 35 - BD + y], f)[0]; o = P[LIM[x]:LIM[x + 1]]; a, mm, _ = read(o, q); z = (np.abs(o - q).max(1) > 15); tot += len(o); out += [(int(LIM[x] + v), int(x), NAME[a[v]] if mm[v] < 8 else "?") for v in np.flatnonzero(z)]
print("frames searched", tot, "; over 15 levels from the calculated corner", len(out), "; of these in one of the six hues", sum(v[2] not in "?untouched" for v in out), out[:12])
z = np.flatnonzero(np.abs(O - Q).max(1) > 15); print("last frames over 15 levels off in the mixed part:", fr[z][-12:].tolist(), "; the ring of 16 faces 3,052 ends at frame", LIM[3053] - 1, "; first such frames:", fr[z][:5].tolist())
x = np.ptp(Q, axis=1) > 30; ch = x & (np.abs(O - Q).max(1) > 12); print("share of changed frames (corner's range over 30) per 200 rings:", [round(float(ch[(b >= v) & (b < v + 200)].sum() / max(x[(b >= v) & (b < v + 200)].sum(), 1)), 2) for v in range(0, 3053, 200)])
pl = lambda V: np.sort(np.abs(V - V[:, [1, 2, 0]]), 1)[:, 0]; far = L(O - CEN) > 95; print(f"DISCS: frames over 95 levels from the middle {far.sum()}: within 4 levels of a plane of two equal colours as sent {np.mean(pl(O[far]) < 4):.3f}, their calculated corners {np.mean(pl(Q[far]) < 4):.3f}; calculated corners over 95 levels out {np.mean(L(Q[far] - CEN) > 95):.3f}, farthest {L(Q - CEN).max():.1f}; with the rule laid on, over 95 out {np.mean(L(lay(Q[far], h[far]) - CEN) > 95):.3f}; farthest sent {L(O - CEN).max():.1f}, by the rule {L(lay(Q, h) - CEN).max():.1f}"); np.savez(W + "/rule.npz", fr=fr, h=h, m=m, H=H)
