"""overlap_all.py > overlap_all.txt : the wave of each of the seven laid on the others, at normal speed."""
import numpy as np; from feat import *; from collections import Counter
FS = 16000; L = FS//4; X = {k: seven(k)[:, 0].astype(float) for k in SEV}
for ka, a in X.items():
    for kb, b in X.items():
        if ka == kb: continue
        n = 2**21; F = np.fft.rfft(b, n); c = np.r_[0, np.cumsum(b**2)]; en = np.maximum(c[L:]-c[:-L], 0); o = []
        for d in (1, -1):
            C = Counter(); best = 0
            for s in range(0, len(a)-L, L):
                p = a[s:s+L][::d]; p = p-p.mean()
                if p.std() < .02: continue
                r = np.fft.irfft(F*np.conj(np.fft.rfft(p, n)), n)[:len(b)-L+1]/np.sqrt((p@p)*np.maximum(en, .05*(p@p))); j = int(r.argmax()); best = max(best, r[j])
                if r[j] > .8: C[round((s-j)/8)] += 1
            m = C.most_common(1); o.append("%s: best %.2f, pieces over 0.8 %d, most at one distance %s" % ("forwards" if d == 1 else "backwards", best, sum(C.values()), "%d at %.4f s" % (m[0][1], m[0][0]*8/FS) if m else "0"))
        print("%s on %s | %s" % (ka, kb, " | ".join(o)), flush=True)
