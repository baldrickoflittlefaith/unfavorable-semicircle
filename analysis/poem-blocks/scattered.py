"""scattered.py   Do the 1,147 characters outside the poem stand where the blocks would put them?   nice python3 -B analysis/poem-blocks/scattered.py > analysis/poem-blocks/scattered.txt"""
from lib import *
g = np.random.default_rng(21); LAST = 121784; path = set(PL); LST = []
S0 = sorted(int(r["place"]) for r in R if r[KEY] == "" and r["certainty"] not in ("edge", "faint")); F = sorted(int(r["place"]) for r in R if r[KEY] == "" and r["certainty"] == "faint"); free = np.array([p for p in range(LAST + 1) if p not in path])
pa = np.array(PL); start = pa[:-1]; frac = lambda s: None
def feats(s):
    s = np.sort(s); o = {}; v = np.zeros(LAST + 1); v[s] = 1; f = np.fft.rfft(v, 2 ** 18); ac = np.rint(np.fft.irfft(abs(f) ** 2)[1:2001]); o["most pairs at one distance, 1 to 2,000"] = ac.max(); D0 = int(ac.argmax()) + 1
    for d in (235, 236, 237): o["pairs %d apart" % d] = ac[d - 1]
    for m in (235, 236): c = np.bincount(s % m, minlength=m); o["unevenness of the places mod %d" % m] = (c * c).sum()
    k = np.searchsorted(pa, s) - 1; ok = (k >= 0) & (k < len(pa) - 1); off = s[ok] - pa[k[ok]]; gap = pa[k[ok] + 1] - pa[k[ok]]
    o["marks that touch a mark of the poem in the string"] = (np.isin(s - 1, pa) | np.isin(s + 1, pa)).sum(); o["marks 235 or 236 from a mark of the poem"] = sum(np.isin(s + q, pa).sum() for q in (235, 236, -235, -236)); u = (off - 1) / np.maximum(gap - 1, 1); o["unevenness of the place inside the blocks, tenths"] = (np.bincount(np.minimum((u * 10).astype(int), 9), minlength=10) ** 2).sum()
    o["marks inside the six long steps"] = sum(((s > pa[k]) & (s < pa[k + 1])).sum() for k in range(609) if BL[k] > REM[k]); return o, D0
for nm, s in (("1,147 marks", S0), ("with the 24 faint ones", S0 + F)):
    s = np.array(sorted(s)); s = s[s <= LAST]; x, d0 = feats(s); nul = [feats(g.choice(free, len(s), replace=False))[0] for _ in range(2000)]; print(nm, len(s), "| commonest distance", d0)
    for k in x: n = np.array([q[k] for q in nul]); hi = p_of(x[k], n); lo = p_of(-x[k], -n); p = min(1, 2 * min(hi, lo)); LST.append(p); print("  %s: %d | anywhere: mean %.1f, %d to %d | p (both sides) %.4f" % (k, x[k], n.mean(), n.min(), n.max(), p))
print("tests", len(LST), "corrected mark p <", round(.05 / len(LST), 4), "| least p", min(LST))
B = np.concatenate([[0], np.cumsum(BL)]); print("\nthe end of the page: last mark of the poem at place", PL[-1], "| places after it up to the last saved one:", LAST - PL[-1], "=", (LAST - PL[-1]) // 235, "blocks +", (LAST - PL[-1]) % 235, "| blocks inside the poem:", sum(BL))
