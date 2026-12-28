"""H1, H2: probability of each of the seven forms for every frame.   nice PYTHON -B analysis/breadth-hidden/hues.py WORK > analysis/breadth-hidden/hues.txt   (WORK holds align.npz of breadth-mixed)   Leaves WORK/hues.npz"""
import sys; sys.path[:0] = ["analysis/breadth-mixed"]; from holds import *; from align import scores, path, BD; from list import entry
W = sys.argv[1]; F6 = np.array([[1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 1, 1], [0, 0, 1], [1, 0, 1.]]); rng = np.random.default_rng(0)
def forms(Q): lo, hi = Q.min(1), Q.max(1); return np.concatenate([lo[:, None, None] + (hi - lo)[:, None, None] * F6, Q[:, None]], 1)
B = np.arange(4000, 5500); S = scores(P, B, 5); j = path(S); f = S[np.arange(len(B)), j].argmax(1); Qc = np.concatenate([pred(b, [b + 5 - BD + x], g)[0] for b, x, g in zip(B, j, f)]); Oc = P[LIM[4000]:LIM[5500]]
A = np.linalg.lstsq(np.c_[Qc - CEN, np.ones(len(Qc))], Oc, rcond=None)[0]; fix = lambda Q: np.c_[Q - CEN, np.ones(len(Q))] @ A; E = Oc - fix(Qc); I = np.linalg.inv(np.cov(E.T)); print("noise on clean bands (red, green, blue):", E.std(0).round(2))
def post(O, Q):
    """squared miss in noise widths of the seven forms -> probability (equal chance before; tails of Student kind, 5 degrees), miss"""
    d = O[:, None] - forms(Q); m = np.einsum("nki,ij,nkj->nk", d, I, d); l = -4 * np.log1p(m / 5); p = np.exp(l - l.max(1, keepdims=True)); return p / p.sum(1, keepdims=True), m
fr, O, Q, b, s, co, edge, flip = table(W); Q = fix(Q); p, m = post(O, Q); h = p.argmax(1); pr = p.max(1); en = entry(414, fr) - 6
q = fix(Qc); hh = np.resize(h[pr > .95], len(q)); Ok = forms(q)[np.arange(len(q)), hh] + E[rng.permutation(len(E))]; pk, mk = post(np.rint(Ok), q); keep = pk.max(1) > .95; print(f"KNOWN ANSWER (hues laid on clean bands by us): kept {keep.mean():.3f}, of these right {np.mean(pk.argmax(1)[keep] == hh[keep]):.4f}")
kc = post(Oc, q)[0]; k = kc.max(1) > .95; print(f"clean bands as sent: kept {k.mean():.3f}, read as unchanged {np.mean(kc.argmax(1)[k] == 6):.4f}")
keep = pr > .95; print(f"MIXED PART: {len(h)} frames, kept {keep.mean():.3f} ({keep.sum()}); by the earlier limits {np.mean(np.load(W + '/rule.npz')['H'] >= 0):.3f}"); print("shares red yellow green cyan blue magenta unchanged:", (np.bincount(h[keep], minlength=7) / keep.sum()).round(4).tolist()); w = np.ptp(Q, axis=1) > 20; print("  same, corners with a range over 20:", (np.bincount(h[keep & w], minlength=7) / (keep & w).sum()).round(4).tolist(), int((keep & w).sum()))
print("places of the list below 293,088:", 293088, "; with a frame", int(((en >= 0) & (en < 293088)).sum()), "; two frames on one place:", int((np.diff(en) == 0).sum()))
# other hues
lo, hi = Q.min(1), Q.max(1); g = np.linspace(0, 6, 73)[:-1]; T = np.stack([np.clip(np.abs((g - c + 3) % 6 - 3) * -1 + 2, 0, 1) for c in (0, 2, 4)], 1); fm = lo[:, None, None] + (hi - lo)[:, None, None] * T; d = O[:, None] - fm; mm = np.einsum("nki,ij,nkj->nk", d, I, d); gh = g[mm.argmin(1)]; best = mm.min(1)
oth = (m.min(1) > 25) & (best < 9); oth2 = w & (m.min(1) > 25); print(f"OTHER HUES: frames with a range over 20: {w.sum()}; all seven forms over 5 noise widths off: {oth2.sum()} ({oth2.sum()/w.sum():.4f}); of these a full-range colour of another hue: {(oth & w).sum()}"); fz = lambda x: np.abs((x + .5) % 1 - .5) * 60
print("   degrees from the nearest whole sixth:", np.histogram(fz(gh[oth & w]), [0, 5, 10, 15, 20, 25, 31])[0].tolist(), "; between sixths (0 = red to yellow):", np.bincount(gh[oth & w].astype(int), minlength=6).tolist())
con = np.einsum("nki,ij,nkj->nk", (Oc[:, None] - forms(q)), I, (Oc[:, None] - forms(q))).min(1); print("   clean bands, all forms over 5 off:", int((con > 25).sum()), "of", len(con))
np.savez(W + "/hues.npz", en=en, h=h, p=pr, P=p.astype(np.float32), oth=oth & w, gh=gh, rngs=np.ptp(Q, axis=1), wide=w, fr=fr, Q=Q, O=O)
