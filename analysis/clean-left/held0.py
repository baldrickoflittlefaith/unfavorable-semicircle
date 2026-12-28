"""held0.py [WORDLIST] : CLEAN 0's short sound, line ends held; words of both sounds against a word list. Run: PYTHON -B held0.py [WORDLIST]"""
import sys; from lib import *
from words import loopread, show
from held import rounds, out
PAT = "x||x||||x||||x||xxxxxx||x||xx||x||xx||x||x||||x||xx||x||x||x||x||x||xx||x||x||xx||||xxxxx||||xxxxx||xxxxx||xxxxx||xxxxxx||x||x||x||x||xxx||xx||"
if __name__ == "__main__":
    assert len(PAT) == 143, len(PAT)
    H = {}; i = 0
    while i < 143:
        if PAT[i] == "|": H[i] = 13; H[i+1] = 10; i += 2
        else: i += 1
    x = left(video(0), 356.88551, 363.1777); al = rounds(x, 1, 143, 1, 4); t = sorted((loopread(al, 143, p, K, H)[1], p, K) for p in np.arange(-.5, .5, .02) for K in (68, 69, 70)); print("best starts:", "; ".join("%.2f, %d: %.3f" % (p, K, e) for e, p, K in t[:5]), "| 0.1 away: %.2f" % min(e for e, p, K in t if abs(p-t[0][1]) > .09))
    e, p, K = t[0]; v, e = loopread(al, 143, p, K, H); out("CLEAN 0", v, e, H)
    r = np.array([loopread(al[k:k+1], 143, p, K, H)[0] for k in range(4)]); print("  spread over four rounds: largest %.2f" % np.ptp(r, 0).max()); sw = {k: 10 if q == 13 else 13 for k, q in H.items()}; print("  LF CR instead: misfit %.2f" % min(loopread(al, 143, q, K, sw)[1] for q in np.arange(-.5, .5, .02)))
    if len(sys.argv) > 1:
        W = sorted({w.strip().lower() for w in open(sys.argv[1], errors="ignore") if w.strip().isalpha() and w.strip().isascii()}); g = np.array([102.0, 101.8, 109.3, 101.6, 113.5, 97.6, 115.6, 105.4, 110.8, 109.9])
        def rank(q): c = np.array([[ord(z) for z in w] for w in W if len(w) == len(q)]); m = np.abs(c-q).mean(1); o = np.argsort(m)[:4]; nm = [w for w in W if len(w) == len(q)]; return len(nm), [(nm[j], round(float(m[j]), 2)) for j in o]
        print("CLEAN 2's word:", rank(g), "backwards:", rank(g[::-1])[1][:2]); import re
        for m in re.finditer("x{5,6}", PAT):
            if m.start() > 60: print("CLEAN 0's word at %d:" % m.start(), np.round(v[m.start():m.start()+5], 1).tolist(), rank(v[m.start():m.start()+5]), "backwards:", rank(v[m.start():m.start()+5][::-1])[1][:1])
