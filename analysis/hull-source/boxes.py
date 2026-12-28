"""boxes.py BYTES.npy PATHLIST OUT.tsv [show] [wide] : test 4 of CHECKS.txt. Boxes begin at the stored text K2Node. A box is a row of (distance from K2Node, stored length, letters); texts of 3 letters and more. Files are only read as bytes."""
import sys, re, numpy as np
b = np.load(sys.argv[1])[:22079]; NUM = re.compile(r"-?[0-9.]+$")
def hull_texts():
    o = []; i = 1294
    while i < len(b)-8:
        h = None
        if 2.5 <= b[i] <= 60 and (b[i+1:i+4] <= 3.5).all():
            for n in sorted({int(round(b[i]))+d for d in (-2, -1, 0, 1, 2)}, key=lambda n: abs(n-b[i])):
                if n >= 4 and i+4+n <= len(b) and b[i+3+n] <= 3.5 and (b[i+4:i+3+n] > 29).all() and (b[i+4:i+3+n] < 128).all(): h = n; break
        if h: o.append((i, b[i+4:i+3+h])); i += h+4
        else: i += 1
    return o
def file_texts(x):
    return [(m.start(), np.frombuffer(m.group(2), "u1").astype(float)) for m in re.finditer(rb"(?s)(?=(.)\0\0\0([ -~]{3,60})\0)", x) if m.group(1)[0] == len(m.group(2))+1]
K = np.array(list(b"K2Node"), float); isk = lambda q: len(q) == 6 and np.sqrt(((q-K)**2).mean()) < 3
def boxes(T, end):
    s = [i for i, q in T if isk(q)]; return [(a, z-a, [(i-a, q) for i, q in T if a < i < z]) for a, z in zip(s, s[1:]+[end])]
def numeric(q): return ((q > 43) & (q < 59)).all()
def same(h, f):
    F = {d: q for d, q in f[2]}; ok = 0
    for d, q in h[2]:
        for e in (0, -1, 1):
            g = F.get(d+e)
            if g is not None and len(g) == len(q) and (np.sqrt(((g-q)**2).mean()) < 2.5 or numeric(g) and numeric(q)): ok += 1; break
    return ok/max(1, len(h[2]))
def match(H, F):
    S = np.array([[same(h, f) for f in F] for h in H]) if F else np.zeros((len(H), 1)); used = set(); n = 0; pair = [None]*len(H)
    for i in np.argsort([(S[i] >= .9).sum() for i in range(len(H))]):
        c = [j for j in np.argsort(-S[i]) if S[i, j] >= .9 and j not in used]
        if c: used.add(c[0]); n += 1; pair[i] = int(c[0])
    return n, pair, S
def main():
    H = boxes(hull_texts(), 22079)[:-1]; H = [h for h in H if len(h[2]) >= 3]; out = open(sys.argv[3], "w"); print("whole boxes in HULL's first piece:", len(H))
    for f in open(sys.argv[2]):
        x = open(f[:-1], "rb").read(4_000_000)
        if x[:4] != b"\xc1\x83\x2a\x9e" or b"\7\0\0\0K2Node\0" not in x or "wide" not in sys.argv and (b"\0NewLocation\0" not in x or b"\0InVec\0" not in x): continue
        F = [g for g in boxes(file_texts(x), len(x)) if len(g[2]) >= 3]
        if len(F) < 12: continue
        n, pair, S = match(H, F); out.write("%d\t%d\t%d\t%s\t%s\n" % (n, len(H), len(F), int.from_bytes(x[12:16], "little"), "/".join(f[:-1].split("/")[-2:]))); out.flush()
        if "show" in sys.argv:
            for h, p, s in zip(H, pair, S): print("  %6d %5.2f s length %5d  %s  best %.2f  %s" % (h[0], .1243+h[0]/1829.7245, h[1], "partner %d" % F[p][0] if p is not None else "none", s.max(), " ".join("".join(chr(int(round(c))) for c in q) for d, q in h[2])[:150]))
if __name__ == "__main__": main()
