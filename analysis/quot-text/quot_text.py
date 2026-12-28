"""Lays QUOT's values along a guessed text, 4 characters to a value.   PYTHON -B quot_text.py VIDEO EMPTYFOLDER
Uses analysis/quot-sound/quot_read.py for the values. Marks in CHECKS.txt."""
import sys, os; sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../quot-sound")
import numpy as np
V, S = sys.argv[1:3]; sys.argv[1:5] = [V, V, V, S]
import quot_read as q
UNIT = "Estab Discon"; SG = .45; CAP = 12.; INS = 7.; DEL = 7.; ENDP = .7


def align(v, off, unit=UNIT, layout="LE", stride=4, trace=True):
    """Viterbi over characters. State: place in unit+CRLF (0..n+1) or n+2 = an added character; and the seen place mod stride.
    v[j] is byte j*stride+stride-1 of the text; the free start gives the phase. Returns cost and list of (char or None, v index or None)."""
    n = len(unit); t = unit+"\r\n"; P = n+2; code = np.array([ord(c) for c in t], float); N = len(v)*stride
    # state = 2*p + e (p template place reached, e = 1 if the last step added a character after it)
    hid = np.zeros(P*3)                                                   # hidden character before place p: for p=0 two kinds
    INF = 1e18; cost = np.zeros((P, 3)); cost[:, 1:] = INF; back = []      # second axis: 0 came normally, 1 came to E without line end, 2 added character
    prev = np.array([ord(t[p-1]) if p else 10 for p in range(P)], float)/256
    nxt = np.array([ord(t[(p+1) % P]) for p in range(P)], float)/256
    F = np.zeros((P, 3)); 
    if layout == "LE": F[:, 0] = prev; F[:, 1] = ord(unit[-1])/256
    elif layout == "BE": F[:, 0] = nxt; F[:, 1] = nxt
    order = [(p, k) for p in range(P) for k in range(3)]
    pred = {}                                                             # (p,k) <- list of (p0, price)
    for p in range(P):
        a = [((p-1) % P, ENDP if p == n else 0.)]; a.append(((p-2) % P if p != 0 else P-2, DEL))
        pred[p, 0] = a
    pred[0, 1] = [(n-1, ENDP), (n-2, DEL)]
    for b in range(N):
        new = np.full((P, 3), INF); bk = np.zeros((P, 3), int); m = cost.min(1); am = cost.argmin(1)
        for (p, k), lst in pred.items():
            c, w = min((m[p0]+pr, p0) for p0, pr in lst); new[p, k] = c; bk[p, k] = w*3+am[w]
        new[:, 2] = m+INS; bk[:, 2] = np.arange(P)*3+am
        if b % stride == stride-1:
            z = v[b//stride]-off[b//stride]; e = (z-code[:, None]-F)**2/2/SG**2; e = np.minimum(e, CAP); e[:, 2] = 1.5; new = new+e
        cost = new; back.append(bk.astype(np.int16))
    i = int(cost.argmin()); tot = cost.min()
    if not trace: return tot, None
    path = []
    for b in range(N-1, -1, -1): path.append((i//3, i % 3)); i = back[b][i//3, i % 3]
    path.reverse(); return tot, path


def text_of(path, unit=UNIT): t = unit+"\r\n"; return "".join("?" if k == 2 else t[p] for p, k in path)


def smooth_offset(r, ok, w=12):
    t = np.arange(len(r)); K = np.exp(-(t[:, None]-t[None])**2/2/w**2)*ok; return (K@np.where(ok, r, 0))/np.maximum(K.sum(1), 1e-9)


def fit(v, layout="LE", unit=UNIT, rounds=4):
    off = np.full(len(v), .1 if layout == "LE" else .4)
    for _ in range(rounds):
        c, p = align(v, off, unit, layout); s = text_of(p, unit); pr = predict(s, layout); r = v-pr; ok = np.abs(r-off) < 1.2; off = smooth_offset(r, ok)
    return c, p, s, pr, r-off, off


def predict(s, layout="LE", stride=4):
    a = np.array([ord(c) if c != "?" else np.nan for c in s]); seen = a[stride-1::stride]
    if layout == "LE": h = a[stride-2::stride]
    elif layout == "BE": h = np.r_[a[stride::stride], np.nan][:len(seen)]
    else: h = 0*seen
    return seen+np.where(np.isnan(h), 100 if layout != "8" else 0, h)/256


def show(s): return s.replace("\r", "<CR>").replace("\n", "<LF>\n")


if __name__ == "__main__":
    x = q.hold_tops(q.undo_filter(q.load(V)))[0]; v = x[::480]*128
    c, p, s, pr, r, off = fit(v)
    np.savez(S+"/fit.npz", v=v, pr=pr, r=r, off=off); open(S+"/text.txt", "w").write(s)
    print("cost", round(c, 1), "| values within 1:", round(np.nanmean(np.abs(np.where(np.isnan(r), 9, r)) < 1), 3), "| typical miss of those", round(r[np.abs(r) < 1].std(), 3), "| added", s.count("?"), "| copies", s.count(UNIT))
    print(show(s))
    print("values off by more than 0.8:"); 
    for j in np.flatnonzero(~(np.abs(r) < .8)): print(j, round(v[j]-off[j], 2), "wanted", repr(s[4*j+3]), round(pr[j], 2), "| text around", repr(s[max(0, 4*j-9):4*j+3]), "[", repr(s[4*j+3]), "]", repr(s[4*j+4:4*j+13]))
