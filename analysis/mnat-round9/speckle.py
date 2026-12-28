"""speckle.py OUTDIR: what makes the maps of the highest value alike in the two halves? See CHECKS.txt."""
import sys; sys.argv = sys.argv[:2]+["-"]; sys.path.insert(0, "analysis/mnat-round9"); from stack import *
def r(a, b): a = a.ravel()-a.mean(); b = b.ravel()-b.mean(); s = np.sqrt((a*a).sum()*(b*b).sum()); return (a*b).sum()/s if s else 0
for f in files():
    if not any(k in f for k in ("GOLDEN", "BROAD", "PORT", "RUN", "HARVEST", "RAPID", "CULLET", "LOYAL", "CLEAN 0", "CFO", "MOTH 0", "DUAL 0", "RELOCK", "BREADTH 0", "STEM", "FEND 5")): continue
    w, h, du = probe(f); H = []; N = []; n = 0
    for t in ((0, du/2) if du > 2400 else (0, du/2)):
        hi = np.zeros((h, w)); c = np.zeros((h, w))
        for x in frames(f, w, h, t, min(1200, du/2-1)):
            y = x.astype(np.int16).max(3); y = y-np.median(y.reshape(len(y), -1), 1)[:, None, None]; hi = np.maximum(hi, y.max(0)); c += (y > 40).sum(0); n += len(y)
        H.append(hi); N.append(c)
    s = slice(4, 44); z16 = lambda m: (lambda u: u-u.reshape(-1, 16, 3, 16).mean((0, 2), keepdims=True).reshape(1, 16, 1, 16).repeat(3, 0).repeat(3, 2).reshape(48, 48))(m-m.reshape(3, 16, 3, 16).mean((1, 3), keepdims=True).repeat(16, 1).repeat(16, 3).reshape(48, 48))
    k = [z16(m[:48, :48])[3:45, 3:45] for m in N]; np.save(O/("dots-"+pathlib.Path(f).stem[:20]+".npy"), N[0]+N[1]); q = lambda M, d=0: r(M[0][s, s], M[1][s, slice(4+d, 44+d)]); c = N[0]+N[1]; e = c[s, s].mean(); top = np.argwhere(c > 0); z = sorted(((int(c[a, b]), int(a), int(b)) for a, b in top), reverse=True)[:5]
    print("%-22s highest inside %.2f, 1 px aside %.2f | number of dots inside %.2f, aside %.2f, blocks taken off %.2f; dots a pixel %.1f, spread %.1f (even: %.1f); most (number, row, column) %s" % (pathlib.Path(f).stem[:22], q(H), q(H, 1), q(N), q(N, 1), r(*k), e, c[s, s].std(), e**.5, z), flush=True)
