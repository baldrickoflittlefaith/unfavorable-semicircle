"""clock3.py: our own file controls again, held values made without folding (CHANGE 2).  nice PYTHON -B clock3.py > clock3.txt"""
from clock2 import *
def held8(v, r, n):
    m = 8*n; x = v[np.minimum((np.arange(m)/(8*R)*r).astype(int), len(v)-1)]; return sf.irfft(sf.rfft(x)[:n//2+1], n)*n/m
t = load(T5).mean(0); t = t[int(.1*R):int(21*R)]; t = t[:len(t)//2*2]; prog = np.frombuffer(open("/usr/bin/bash", "rb").read()[200000:600000], "u1")/128.-1
for part, rates, hows in (("rates not used before", (1500, 1900, 3200, 4400, 5600), (held8, band)), ("earlier rates, held only", (1000, 1300, 2205, 2600, 3000, 3700, 5000, 6000, 7000, 8000), (held8,))):
    n = k = 0; print("== OURS,", part)
    for r in rates:
        m = int(len(t)/R*r)+2; own = sf.irfft(sf.rfft(t)[:m//2+1], m)*m/len(t); own = np.round(own/np.abs(own).max()*127)/128
        for kind, v in (("574016 as 8-bit values", own), ("program bytes", prog[:m])):
            for how in hows: n += report2(f"OURS {kind}, {r}, {how.__name__}", [aac(.7*how(v, r, len(t)))], r); k += 1
    print("found", n, "of", k)
