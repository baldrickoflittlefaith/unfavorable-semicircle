"""lowered.py : part 3 (i) and (ii) of CHECKS.txt. Is LOCK's own sound still there beneath the voice, only quieter? Pauses only, where no letter is in the way.
  lowered.py HEARTHSTONE.exe DOOM3.exe   (the programs are only read, never run)"""
from common import *; import json, sys
P = json.load(open(W+"place.json")); L = dec(LOCK, 2, 0, 120); R = 6000; Q = [(p//8+150, q//8-150) for c, p, q in P["pauses"] if q-p > 40000]; rng = np.random.default_rng(3)
r = bp(L[:, 1], 15, 320)[::8]; l = bp(L[:, 0], 100, 700)[::8]; per = 11815.4/8; idx = np.concatenate([np.arange(p, q) for p, q in Q]); half = [idx[idx < Q[2][0]], idx[idx >= Q[2][0]]]
# (i) the loop beneath is taken off first, so that a weak pattern can be seen
B = 1 << 21
def blocks(pc, y):
    "best likeness of either sign, its place, and the best more than 600 away; in blocks to save memory"
    n = len(pc); h = []
    for a in range(0, len(y)-n+1, B):
        c = np.abs(ncc(pc, y[a:a+B+n-1]))
        for _ in range(3): m = int(c.argmax()); h.append((float(c[m]), a+m)); c[max(0, m-600):m+600] = 0
    h.sort(reverse=True); return h[0][0], h[0][1], next(v for v, k in h if abs(k-h[0][1]) > 600)
def loopfit(y, i, n=35516/8):
    b = (i % n).astype(int); m = np.bincount(b, y[i], int(n)+1)/np.maximum(np.bincount(b, minlength=int(n)+1), 1); return y[i]-m[b]
print("(i) right. Pattern held before or after the break, repeated through the pauses: strength found, relative to its own, dB")
def ext(t0): x0 = int(t0*R); return lambda i, ph: np.interp((i+ph) % per, np.arange(int(per)+2), r[x0:x0+int(per)+2])
def strength(y, i, tp, ph): z = tp(i, ph); z = z-z.mean(); return (z@y)/(z@z)
for nm, t0 in (("before", 25.70), ("after", 34.20)):
    tp = ext(t0); true = (-int(t0*R)) % per; i = idx; y = loopfit(r, i)
    phs = np.arange(0, per, per/400); s = np.array([strength(y, i, tp, p) for p in phs]); s0 = strength(y, i, tp, true); h = [phs[np.argmax([strength(loopfit(r, k), k, tp, p) for p in phs])] for k in half]
    print(f"  {nm}: at the phase it had {db(abs(s0)):.0f} dB; largest at any phase {db(s.max()):.0f} dB; 95% of phases under {db(np.percentile(abs(s), 95)):.0f} dB; best phase in the two halves {h[0]/R*1000:.0f} and {h[1]/R*1000:.0f} ms of 246")
    for g in (-10, -20, -30):
        k = r.copy(); k[idx] += 10**(g/20)*tp(idx, true+300); y2 = loopfit(k, idx); q = np.array([strength(y2, idx, tp, p) for p in phs]); print(f"     planted at {g} dB: found {db(q.max()):.0f} dB, {abs(((phs[q.argmax()]-true-300+per/2) % per)-per/2)/R*1000:.0f} ms from its phase")
# (ii) the programs, backwards
def sound(f, sp):
    b = np.frombuffer(open(f, "rb").read(), "u1")[::-1].astype(float)-128; n = int(len(b)*sp/8); y = np.interp((np.arange(n)*8+4)/sp-.5, np.arange(len(b)), b); return bp(y, 100, 700, R)
for nm, f, sp in (("Hearthstone", sys.argv[1], 32.), ("Doom 3", sys.argv[2], 32.698)):
    y = sound(f, sp); print(f"(ii) left, {nm}.")
    if nm == "Hearthstone":
        for a, b in ((8, 24), (36, 56), (60, 80)): q2, m, u = blocks(l[a*R:b*R], y); z = m-a*R; print(f"  {a} to {b} s of LOCK in the program: likeness {q2:.3f}, next place {u:.3f}, start of LOCK = byte {z*8/sp:.1f} from the end"); keep = z if a == 36 else locals().get("keep", z)
        d = np.arange(-2000*4, 2000*4+1); v = [np.zeros(len(d))]; pw = []
        Y = y[idx.min()+keep-9000:idx.max()+keep+9000]; ii = idx-idx.min()+9000
        def across(src): return np.array([cor(src, Y[ii+k]) for k in d])
        q = across(l[idx]); m = int(np.abs(q).argmax()); own = {nn: round(float(np.abs(q[np.abs(d-c) < 9]).max()), 3) for nn, c in (("0", 0), ("+223", 223*4), ("-223", -223*4))}
        print("  in the pauses, all delays from -2,000 to 2,000 bytes: best", round(float(q[m]), 3), "at", d[m]/4, "bytes | at the delays before and after the break", own, "| 99% of delays under", round(float(np.percentile(np.abs(q), 99)), 3))
        for g in (-10, -20, -30): z = Y[ii+500]; w = across(l[idx]+z/rms(z)*rms(l[36*R:56*R])*10**(g/20)); m = int(np.abs(w).argmax()); print(f"     planted at {g} dB under LOCK's own level, 125 bytes off: best {w[m]:.3f} at {d[m]/4} bytes")
    for rev in (0, 1):
        z = y[::-1] if rev else y; o = []
        for p, q in Q: t, m, u = blocks(l[p:q], z); o.append((round(t, 3), m, round(u, 3)))
        print("  each pause against the whole program,", "forwards" if rev else "backwards as in LOCK", "likeness, place less place in LOCK (samples of 6,000), next best:", [(a, b-p, c) for (a, b, c), (p, q) in zip(o, Q)])
