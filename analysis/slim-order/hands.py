"""LOCUS: do the mirrored copies go round each face the other way? Marks at the end of CHECKS.txt.   nice PYTHON -B analysis/slim-order/hands.py WORK > analysis/slim-order/hands.txt"""
from locus import *
G = [np.concatenate([groups(raw(f"series/locus-{2*k+e}"), 1) for e in (0, 1)]) for k in range(8)]; S = back(G); n = S.shape[1]; HELD = .0025
d = S[:, :, 1] - S[:, :, 4]; e = S[:, :, 0] - S[:, :, 2]; tab = lambda d: np.array([[np.nan if a == b else np.nanmean((d[a] * d[b]).sum(1)) for b in range(8)] for a in range(8)])
print("average product between copies (rows and columns: copies 1 to 8), square levels\n places 2-5:\n", tab(d), "\n places 1-3:\n", tab(e)); same = [0, 3, 5, 6]; opp = [1, 2, 4, 7]; t = tab(d); print(" 2-5: same hand %.3f to %.3f, opposite hand %.3f to %.3f" % (min(np.nanmin(t[np.ix_(x, x)]) for x in (same, opp)), max(np.nanmax(t[np.ix_(x, x)]) for x in (same, opp)), t[np.ix_(same, opp)].min(), t[np.ix_(same, opp)].max()))
def swap(S, c): Z = S.copy(); Z[c, :, 1], Z[c, :, 4] = S[c, :, 4], S[c, :, 1]; return Z
Z = S.copy(); [Z.__setitem__((k,), S[k][:, [0, 4, 2, 3, 1, 5]]) for k in opp]
_, kp = show("LOCUS, places 2 and 5 exchanged in the mirrored copies", table(Z, H8), HELD); shape(Z, kp)
for q in range(4): show(f"   quarter {q+1}", table(Z, H8, slice(q * n // 4, (q + 1) * n // 4)), HELD)
B = S.copy(); [B.__setitem__((k,), S[k][:, [0, 4, 2, 3, 1, 5]]) for k in (1, 3, 5, 7)]; show("CONTROL: exchanged in copies 2, 4, 6, 8 instead", table(B, H8), HELD)
K = np.stack([np.concatenate([np.pad(keys(path(2 * k + e))[1:], (0, 6))[:6 * 131025].reshape(-1, 6) for e in (0, 1)]) for k in range(8)]); print("key frames: %d; by place in six" % K.sum(), K.sum((0, 1))); Y = Z.copy(); Y[K[:, :n].any(2)] = np.nan; show("LOCUS exchanged, groups with a key frame left out", table(Y, H8), HELD)
c = np.nanmean(Z, 0); F = np.stack([c[:, 0], c[:, 1], c[:, 2:4].mean(1), c[:, 4]], 1); np.save(W + "/locus-faces.npy", F.astype(np.float32)); np.save(W + "/locus-hands.npy", np.nanmean(Z, 0).astype(np.float32))
