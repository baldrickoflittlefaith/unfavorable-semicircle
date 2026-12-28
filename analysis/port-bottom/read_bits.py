"""One pixel a bit: every start, polarity, bit order, direction, 7 or 8 bits, with and without a separator. See CHECKS.txt.
    python3 read_bits.py PORT.npy set.npz en_US.dic > bits.txt"""
import re, sys
import numpy as np
from scipy import ndimage as nd
port = np.load(sys.argv[1]).astype(int); Z = np.load(sys.argv[2])
WORDS = {w.split("/")[0].strip() for w in open(sys.argv[3], encoding="utf-8", errors="ignore")}
WORDS = {w.lower() for w in WORDS if w.isascii() and w.isalpha() and len(w) >= 4}
PLAIN = re.compile(r"[A-Za-z0-9 .,!?'\-]+")

from read_bits_ways import ways

def words(t):
    best = ""
    for w in re.findall("[A-Za-z]+", t):
        for i in range(len(w)):
            for j in range(len(w), i + max(4, len(best) + 1) - 1, -1):
                x = w[i:j]
                if (x.islower() or x.isupper() or x.istitle()) and x.lower() in WORDS: best = x; break
    return best

def runs(b):
    t = b.decode("latin1"); out = ("", "")
    for m in PLAIN.findall(t):
        m = m.strip()
        if len(set(m)) < 3: continue
        if len(m) > len(out[0]): out = (m, out[1])
        w = words(m)
        if len(w) > len(out[1]): out = (out[0], w)
    return out

def bits(rows):
    "rows: list of 0/1 arrays, one a way. Returns the best (S1 text, S2 word) with the setting."
    s1 = ("", None); s2 = ("", None)
    for v, a in enumerate(rows):
        for d in (0, 1):
            x0 = a[::-1] if d else a
            for pol in (0, 1):
                x = (x0 ^ bool(pol)).astype(int)
                for n in (7, 8):
                    for sep in (0, 1):
                        g = n + sep
                        for st in range(g):
                            m = (len(x) - st) // g
                            if m < 3: continue
                            q = x[st:st + m * g].reshape(m, g)[:, sep:]
                            for o in (0, 1):
                                k = 1 << (np.arange(n) if o else np.arange(n)[::-1])
                                A, B = runs((q @ k).astype(np.uint8).tobytes())
                                set_ = f"V{v+1} {'right to left' if d else 'left to right'} {'reversed' if pol else 'as is'} {n} bits sep {sep} start {st} {'low first' if o else 'high first'}"
                                if len(A) > len(s1[0]): s1 = (A, set_)
                                if len(B) > len(s2[0]): s2 = (B, set_)
    return s1, s2

def own(p):
    "S3: the top row's own rule"
    s = ["1" if v.min() > 200 else "0" if v.max() < 55 else "g" for v in p]; best = ""
    for k in range(len(s) - 8):
        w, j = "", k
        while j + 9 <= len(s) and s[j] == "g" and "g" not in s[j+1:j+9]: w += chr(int("".join(s[j+1:j+9]), 2)); j += 9
        for m in PLAIN.findall(w):
            m = m.strip()
            if len(set(m)) >= 3 and len(m) > len(best): best = m
    return best

def score(p, rows, c0=0, c1=None):
    W = ways(p); out = {}
    for r in rows:
        a, b = bits([w[r, c0:c1] for w in W]); out[r] = (a, b, own(p[r, c0:c1]))
    return out
def top(name, L):
    for i, s in enumerate(("S1", "S2", "S3")):
        n = np.array([len(x[i] if i == 2 else x[i][0]) for x in L]); print(f"  {name} {s}: largest {n.max()}, rows at the largest {(n == n.max()).sum()} of {len(n)}, mean {n.mean():.2f}, counts by length {np.bincount(n).tolist()}")
    return [max(len(x[i] if i == 2 else x[i][0]) for x in L) for i in range(3)]
def show(r, x): print(f"  row {r}: S1 {len(x[0][0])} {x[0][0]!r} [{x[0][1]}]  S2 {len(x[1][0])} {x[1][0]!r}  S3 {len(x[2])} {x[2]!r}")

P = score(port, range(332))
print("WHOLE ROWS\ntop row (test of the method)"); show(0, P[0])
print("bottom rows"); [show(r, P[r]) for r in range(320, 332)]
print("chance"); m = top("PORT rows 1-319", [P[r] for r in range(1, 320)])
O = []; who = []
for nm in Z.files:
    if nm == "PORT": continue
    q = Z[nm].astype(int)
    for c in range(0, max(1, q.shape[1] - 63), 332):
        piece = q[:, c:c+332]; H = len(piece)
        s = score(piece, range(max(0, H - 12), H)); O += list(s.values()); who += [(nm, r, c) for r in s]
o = top("other pictures, last 12 rows", O)
for i in range(3):
    j = max(range(len(O)), key=lambda j: len(O[j][i] if i == 2 else O[j][i][0])); print(f"  longest S{i+1} there: {who[j]} {O[j][i]}")
def verdict(xs, m, o=None):
    for r, x in xs:
        n = [len(x[0][0]), len(x[1][0]), len(x[2])]
        a = any(v > k for v, k in zip(n, m)); print(f"  row {r}: {n} against {m}" + (f" and {o}" if o else "") + (": above PORT's rows" if a else ": not above") + (", above both" if o and any(v > max(k, l) for v, k, l in zip(n, m, o)) else ""))
print("verdict"); verdict([(r, P[r]) for r in [0, *range(320, 332)]], m, o)
print("\nSTRIP, columns 0 to 63")
T = score(port, range(327, 332), 0, 64); [show(r, T[r]) for r in T]
C = []
for c in range(0, 320, 64): C += list(score(port, range(1, 320), c, c + 64).values())
m = top("PORT rows 1-319 in pieces of 64", C); verdict(T.items(), m)
print("\nPLAIN DECODING of the strip's rows, V4 and V6, 8 bits, start 0, high first")
W = ways(port)
for v in (3, 5):
    for r in range(327, 332):
        b = W[v][r, :64].astype(int); print(f"  V{v+1} row {r} {''.join(map(str, b))} {np.packbits(b).tolist()}")

print("\nTHE NINE PLACES of row 331 (columns 0 to 63 that are not purple)")
q = port[331, :64]; x = np.abs(q - np.array([185, 17, 185])).max(1) > 40; print("  columns", np.where(x)[0].tolist(), "bytes", np.packbits(x).tolist())
a, b = bits([x]); print("  V1 below stands for: not purple"); print("  longest plain run", a, " longest word", b)
