"""Test 3a, second half: is an alike window a copy of the recording?   python -B copies.py   reads FOLDER/same-A-B.txt; lays the 20 s of A as an evened wave on B at the same speed, in pieces of 20 s and of 1 s"""
from lib import *; import re
N = 1 << 21; Y = {v: torch.tensor(ready(v), device=G) for v in VID}
def lay(p, r): H = p.shape[1]; n = r.shape[1]; c = torch.fft.irfft((torch.fft.rfft(p, N).conj() * torch.fft.rfft(r, N)).sum(0), N)[:n - H]; e = torch.nn.functional.pad((r.double() ** 2).cumsum(1), (1, 0)); e = (e[:, H:] - e[:, :-H]).sum(0)[:n - H].float(); return c / (e.clamp(min=.4 * H).sqrt() * p.norm())
for f in sorted(W.glob("same-*.txt")):
    o = []
    for l in open(f):
        m = re.match(r"forwards (\S+) in (\S+) +(\d+) s: notes +(\d+).*best +(\d+) \((.*?)\), time x([\d.]+), step ([+-]\d+), from (-?[\d.]+) s.*ALIKE", l)
        if not m or not m[2].isdigit(): continue
        a, b, s, u, st = int(m[1]), int(m[2]), int(m[3]), float(m[7]), int(m[8]); p = Y[a][:, s * SR:(s + 20) * SR]; c = lay(p, Y[b]) if abs(u - 1) < .01 and st == 0 else torch.zeros(1, device=G); v, i = c.max(0); one = []; at = []
        for k in range(20): q = p[:, k * SR:(k + 1) * SR]; w = lay(q, Y[b]); z, j = w.max(0); one.append(float(z)); at.append(float(j) / SR - k)
        line = max(sum(abs(x - y) < .003 for y, z in zip(at, one) if z > .35) for x in at); o.append("%d s: 20 s as one %.2f at %.2f s; single seconds over 0.35: %d of 20, on one line %d" % (s, float(v), int(i) / SR, sum(z > .35 for z in one), line))
    if o: print(f.stem, "\n   " + "\n   ".join(o), flush=True)
