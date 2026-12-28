"""python why.py OUT : added after the gate had failed. The 40 gate cases with less damage. HARVEST is not compared with anything here."""
from lib_year import *
share = float((pr.pan.max(2) < 30)[core].mean()); gate = gate_cases()
def others(i): return np.abs(t - t[i]) > 1
SH = {i: shade(fill(raw[i]), land) for i in gate}
def cut2(i, amp): return seen(damage(SH[i], (amp, .8, 4.), share, np.random.default_rng(200 + i)), core, lo, hi)
for lo, hi, rule in ((3., 25., "B"), (2., 12., "A")):
    D = details(lo, hi); Z = Field(D, core).at()
    def plain(i): v = cut(dog(fill(raw[i]), land, lo, hi))[core]; return (v - v.mean()) / v.std()
    for name, f in (("no damage", plain), ("cut to two levels, no noise", lambda i: cut2(i, 0.)), ("half the noise", lambda i: cut2(i, .4)), ("damage as in the gate", lambda i: cut2(i, .8))):
        y = s = n = 0
        for i in gate: o = others(i); a, b = score(like(f(i), Z, o), o, rule); y += a.argmax() == grp[i]; s += b.argmax() == sea[i]
        print("LO %.0f HI %.0f rule %s, %s: years right %d, season right %d of 40" % (lo, hi, rule, name, y, s), flush=True)
