"""index_in.py : test 7 of CHECKS.txt. HULL's search index (615 letters, two bytes each) on the sound of 150399 and of the other sounds."""
import sys, re, numpy as np
sys.path.insert(0, "analysis/pong-others"); import lib; from hull_in import like; import scipy.fft as sf
t = [l.rstrip("\n") for l in open("analysis/hull-blueprint/index.txt") if l.startswith('{"973')][0]; rng = np.random.default_rng(2)
two = lambda s: np.array([x for c in s for x in (ord(c), 0)], "u1"); up = lambda s, k: re.sub(r"\d+", lambda m: str(int(m[0])+k), s)
def run(c, s, ph=0):
    S = lib.noise(c); y = lib.wave(two(s), c, ph); n = sf.next_fast_len(len(S)+len(y), real=True); r = like(S, y, n, sf.rfft(S, n), np.r_[0, np.cumsum(S)], np.r_[0, np.cumsum(S*S)]); i = int(r.argmax()); far = np.r_[r[:max(0, i-50)], r[i+50:]].max(); return r, i, far
r, i, far = run("150399", t); print("letters", len(t)); print("150399: best %.3f at byte %d, next more than 50 away %.3f" % (r[i], i, far)); p = i
for nm, s in [("every number + 1", up(t, 1)), ("every number + 2", up(t, 2)), ("every number + 10", up(t, 10)), ("backwards", t[::-1])]: q, j, _ = run("150399", s); print("   %-18s at the same byte %.3f, best anywhere %.3f" % (nm, q[p] if p < len(q) else 0, q.max()))
S = lib.noise("150399"); s = S[p:p+2*len(t)]; f = [np.corrcoef(s, lib.wave(two(re.sub(r"\d", lambda m: str(rng.integers(10)), t)), "150399"))[0, 1] for _ in range(1000)]; print("   1,000 times other digits in the same places: best %.3f, middle %.3f" % (max(f), np.median(f)))
for c in ("809259", "176309"): r, i, far = run(c, t); print("%s: best %.3f at %d" % (c, r[i], i))
