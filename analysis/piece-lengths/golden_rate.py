"""golden_rate.py DIR : GOLDEN's joins a second, exactly. DIR: scratch of analysis/golden-source (ph.npy from phase.py: time, phase of the joins against 27.292217 a second, fit). One slope for all unbroken runs together, each run with its own start."""
import sys, numpy as np
t, s, r = np.load(sys.argv[1]+"/ph.npy").T; F = 27.292217; k = 0; R = []
for i in range(1, len(t)+1):
    if i == len(t) or abs((s[i]-s[i-1]+.5) % 1-.5) > .03 or abs((s[i]-s[k]+.5) % 1-.5) > .1:
        if t[i-1]-t[k] >= 60: j = np.arange(k+2, i-2); R.append((t[j]-t[j].mean(), (lambda u: u-u.mean())(np.unwrap(s[j]*2*np.pi)/2/np.pi), t[j].mean()))
        k = i
Q = np.array([(a@b, a@a, m) for a, b, m in R])
for sign in (1,): 
    f = lambda q: q[:, 0].sum()/q[:, 1].sum(); d = f(Q); rng = np.random.default_rng(1); e = np.std([f(Q[rng.integers(0, len(Q), len(Q))]) for _ in range(2000)]); n = len(Q)
print(len(R), "runs of 60 s or more, %.0f s in all; phase moves by %+.6f +- %.6f cycles a second; by thirds of the sound:" % (sum(len(a) for a, _, _ in R)*2, d, e), " ".join("%+.6f" % f(q) for q in np.array_split(Q[Q[:, 2].argsort()], 3)))
for g, nm in ((1, "rate = F + slope"), (-1, "rate = F - slope")): print("  %s: %.6f +- %.6f joins a second = %.5f samples" % (nm, F+g*d, e, 44100/(F+g*d)))
for sr, l in ((44100, 5160), (48000, 5616)):
    for v in (20.09, 20.10, 20.11): p = 2**(v/12); print("  %.2f semitones at %d: %.6f" % (v, sr, sr*p/l))
