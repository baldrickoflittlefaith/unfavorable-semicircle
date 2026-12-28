"""letters.py OUT.npz : tables of letter order from English that ships with this computer (Opticks, first three quarters; Vim manual). No text of this project."""
import sys, re, glob, numpy as np
SY = [10, 13, 9] + list(range(32, 127)); IX = np.full(256, -1); IX[SY] = range(len(SY)); K = len(SY)
def corpus():
    o = open("/usr/lib/go/src/testdata/Isaac.Newton-Opticks.txt", encoding="utf-8", errors="replace").read(); o = o[:len(o)*3//4]
    v = "\n".join(open(f, encoding="utf-8", errors="replace").read() for f in sorted(glob.glob("/usr/share/vim/vim92/doc/usr_*.txt")))
    v = "\n".join(l for l in v.split("\n") if re.match(r"^[A-Z a-z,.;:'\"()?!-]{20,}$", l)); return o, v
def main(out):
    o, v = corpus(); t = o+"\n"+v; low = t.lower(); crlf = v.replace("\n", "\r\n"); flat = re.sub(r"\s+", " ", t)
    C1 = np.zeros(K); C2 = np.zeros((K, K)); C3 = np.zeros((K, K, K), np.float32)
    for s, w in ((t, 1.), (low, .5), (crlf, .5), (flat, 1.)):
        a = IX[np.frombuffer(s.encode("latin1", "replace"), np.uint8)]; a = a[a >= 0]; C1 += w*np.bincount(a, minlength=K)
        np.add.at(C2, (a[:-1], a[1:]), w); np.add.at(C3, (a[:-2], a[1:-1], a[2:]), w)
    p1 = (C1+1)/(C1+1).sum(); p2 = (C2+8*p1)/(C2.sum(1, keepdims=True)+8); p3 = (C3+6*p2[None])/(C3.sum(2, keepdims=True)+6)
    a = np.frombuffer(flat.encode("latin1", "replace"), np.uint8).astype(float); r = np.random.default_rng(0); q = {}
    for n in (24, 64):
        i = r.integers(0, len(a)-n, 20000); w = a[i[:, None]+np.arange(n)]+r.normal(0, 5, (20000, n)); q[n] = np.sort(w, 1).mean(0)
    np.savez(out, sy=np.array(SY), p1=p1, p2=p2, p3=p3.astype(np.float32), q24=q[24], q64=q[64], letters=len(t)); print(len(t), "letters; entropy 1, 2, 3:", -(p1*np.log2(p1)).sum(), -(p1[:, None]*p2*np.log2(p2)).sum(), -((C3/C3.sum())*np.log2(p3)).sum())
if __name__ == "__main__": main(sys.argv[1])
