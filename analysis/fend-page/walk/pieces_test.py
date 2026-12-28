"""Are the squares that "Remove Disconnected Pieces" takes away present in FEND?   PYTHON -B pieces_test.py WORK (decode.py's files) FOLDER (pieces.py's files). From the project folder.
For each calculated square in the five complete boxes: is there a square of FEND within one step of the grid (1.107 levels)? Asked for the squares kept with the option on, and for those that only the option off has.
Control: the same squares moved by 3 levels in depth, off the sheet. Order: the place in FEND's list of the nearest square, against the place in the list with the option off."""
import sys, numpy as np; sys.path.insert(0, "analysis/dual-faces"); from points import fend; from scipy.spatial import cKDTree
W, O = sys.argv[1:3]; f = fend(W)[2 + 3 * 29403:]; f = f[:len(f) // 3 * 3].reshape(-1, 3, 3).mean(1); on, off = np.load(O + "/pieces-on.npy"), np.load(O + "/pieces-off.npy"); mid = np.array([127.5, 127.5, 98.5]); box = lambda p: ((p > mid) * [4, 2, 1]).sum(1); five = lambda p: box(p) < 5
print("in the eight boxes: FEND", np.bincount(box(f), minlength=8).tolist()); [print("  option", n, np.bincount(box(x), minlength=8).tolist(), "five boxes", five(x).sum(), "against FEND %.2f%%" % (100 * (five(x).sum() / five(f).sum() - 1))) for n, x in (("on ", on), ("off", off))]
d, _ = cKDTree(on).query(off); extra = d > .05; print("squares only with the option off:", extra.sum(), "| in the five boxes", (extra & five(off)).sum()); T = cKDTree(f)
for shift in ((0, 0, 0), (0, 0, 3), (0, 0, -3)):
    for n, w in (("kept", ~extra & five(off)), ("only off", extra & five(off))): e, i = T.query(off[w] + shift); print("  moved by", shift, n, w.sum(), "| with a square of FEND within 1.107 levels %.1f%%, within 0.55 %.1f%%, middle distance %.2f" % (100 * (e < 1.107).mean(), 100 * (e < .55).mean(), np.median(e)))
# Only the removed squares that lie well away from every kept one can decide. Piece by piece: groups of removed squares that touch (1.7 levels), and the number of FEND's squares within 1.107 levels of the group against the number calculated
from scipy.sparse.csgraph import connected_components; from scipy.sparse import coo_matrix
K = cKDTree(on); X = off[extra & five(off)]; far = K.query(X)[0] > 2.2; e = T.query(X[far])[0]; print("removed squares over 2.2 levels from any kept one:", far.sum(), "| with a square of FEND within 1.107 levels %.1f%%" % (100 * (e < 1.107).mean()))
p = cKDTree(X).query_pairs(1.7, output_type="ndarray"); n, g = connected_components(coo_matrix((np.ones(len(p)), p.T), shape=(len(X),) * 2), directed=False); near = lambda Q: (cKDTree(Q).query(f, distance_upper_bound=1.107)[0] < 1.107).sum()
print("removed pieces in the five boxes:", n, "| the ten largest: middle, squares calculated, share with a FEND square within 1.107, FEND squares within 1.107")
for k in np.argsort(-np.bincount(g))[:10]: Q = X[g == k]; print("  ", Q.mean(0).round().astype(int).tolist(), len(Q), "%.0f%%" % (100 * (T.query(Q)[0] < 1.107).mean()), near(Q))
