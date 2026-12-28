"""Looked at before the marks were written: distances after which each soundtrack returns.   WORK=FOLDER python -B look.py"""
from lib import *
import scipy.signal as ss
for v in VID:
    Y = ready(v); o = []
    for c in (0, 1):
        y = torch.tensor(Y[c], device=G); w = 12 * SR; acc = 0
        for a in range(0, len(y) - w - 10 * SR, 3 * SR):      # 12 s against the following 10 s, each window's own scale
            p = y[a:a + w]; q = y[a:a + w + 10 * SR]; N = 2 ** 18; r = torch.fft.irfft(torch.fft.rfft(p, N).conj() * torch.fft.rfft(q, N), N)[:10 * SR].abs() / (p.norm() ** 2 + 1e-9); acc = torch.maximum(acc, r) if torch.is_tensor(acc) else r
        r = acc.cpu().numpy(); r[:int(.1 * SR)] = 0; pk = ss.find_peaks(r, height=.12, distance=int(.02 * SR))[0]; pk = pk[np.argsort(-r[pk])][:16]; o.append(" ".join("%.4f(%.2f)" % (k / SR, r[k]) for k in sorted(pk)))
    print(v, "L", o[0]); print("   R", o[1], flush=True)
