"""key.py KINDS.npz [poem.txt] : fits a key (sign -> character) between the row of signs and the published poem, tests it on the other half, then reads the whole row and finds its joins."""
import sys, re, pathlib, collections, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; lab = np.load(sys.argv[1])["lab"]; n = lab.max()+1; rng = np.random.default_rng(2)
poem = re.sub(r"[\[\]\n]", "", open(sys.argv[2] if len(sys.argv) > 2 else P/"analysis/poem/poem.txt").read())   # line ends have no sign in the row
st = np.flatnonzero(lab == 0); row = lab[st[1]:st[2]]
def align(r, t, S):
    """global alignment; S[sign][char] = score; returns pairs"""
    a, b = len(r), len(t); D = np.zeros((a+1, b+1)); D[:, 0] = -np.arange(a+1); D[0] = -np.arange(b+1); B = np.zeros((a+1, b+1), int); B[1:, 0] = 1; B[0, 1:] = 2
    for i in range(1, a+1):
        for j in range(1, b+1): v = (D[i-1, j-1]+S[r[i-1]].get(t[j-1], -1.), D[i-1, j]-1., D[i, j-1]-1.); B[i, j] = k = int(np.argmax(v)); D[i, j] = v[k]
    i, j, o = a, b, []
    while i or j:
        k = B[i, j]
        if k == 0: i -= 1; j -= 1; o.append((i, j))
        elif k == 1: i -= 1; o.append((i, None))
        else: j -= 1; o.append((None, j))
    return o[::-1]
def fit(r, t, rounds=6):
    sp = np.bincount(r).argmax(); S = [dict() for _ in range(n)]; S[sp] = {" ": 1.}
    for _ in range(rounds):
        o = align(r, t, S); c = collections.defaultdict(collections.Counter)
        for i, j in o:
            if i is not None and j is not None: c[r[i]][t[j]] += 1
        S = [({ch: (1. if m == max(c[g].values()) else -.5) for ch, m in c[g].items()} if g in c else {}) for g in range(n)]
    return {g: c[g].most_common(1)[0][0] for g in c}, o, c
def share(key, r, t):
    S = [({key[g]: 1.} if g in key else {}) for g in range(n)]; o = align(r, t, S); hit = sum(i is not None and j is not None and key.get(r[i]) == t[j] for i, j in o); return hit/len(r), hit/len(t), o
if __name__ == "__main__":
    key, o, c = fit(row, poem); print("KEY fitted on the whole turn:"); print("  "+"  ".join("%d=%s(%d/%d)" % (g, repr(key[g]), c[g][key[g]], sum(c[g].values())) for g in sorted(key)))
    print("two signs for one character:", [ch for ch, m in collections.Counter(key.values()).items() if m > 1]); a, b, o = share(key, row, poem); print("agree: %.4f of the row, %.4f of the poem's characters" % (a, b))
    h = len(row)//2; co = [j for i, j in o if i is not None and i < h and j is not None][-1]+1
    for nm, tr, te in (("first half -> second", (row[:h], poem[:co]), (row[h:], poem[co:])), ("second half -> first", (row[h:], poem[co:]), (row[:h], poem[:co]))):
        k2, _, _ = fit(*tr); s = np.array([g in k2 for g in te[0]]); a, b, oo = share(k2, *te); d = [(i, j) for i, j in oo if i is not None and j is not None and te[0][i] in k2]; print("%s: %.4f of the paired places whose sign was seen agree (%d of %d)" % (nm, np.mean([k2[te[0][i]] == te[1][j] for i, j in d]), sum(k2[te[0][i]] == te[1][j] for i, j in d), len(d)))
    w = poem.split(" "); L = []
    for _ in range(20): t = " ".join(rng.permutation(w)); k3, _, _ = fit(row, t, 4); L.append(share(k3, row, t)[0])
    k3, _, _ = fit(row[::-1], poem, 4); print("LUCK: words of the poem in another order (20 times): %.3f to %.3f; row backwards %.3f" % (min(L), max(L), share(k3, row[::-1], poem)[0]))
    t = "".join(key.get(g, "?") for g in row); print("\nTHE ROW READ WITH THE KEY (%d signs):\n%s" % (len(t), t)); print("\nPLACES WHERE THE ROW AND THE PUBLISHED POEM DIFFER ({row|poem}):")
    out, A, B = "", "", ""
    for i, j in o+[(None, None)]:
        x = t[i] if i is not None else ""; y = poem[j] if j is not None else ""
        if x == y and x: out += ("{%s|%s}" % (A, B) if A or B else "")+x; A = B = ""
        else: A += x; B += y
    print(out+("{%s|%s}" % (A, B) if A or B else "")); np.save(sys.argv[1].replace("kinds.npz", "key.npy"), key, allow_pickle=True)
    print("\nWHOLE ROW, one line for each start of the poem:"); T = "".join(key.get(g, "?") for g in lab); e = [*st, len(lab)]
    for a, b in zip(e, e[1:]): print("%5d %s\n" % (a, T[a:b]))
