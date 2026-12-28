"""One planted sum: sound A alone, then A + B, stored as the videos are."""
import sys, numpy as np
from pathlib import Path
from model import *
def load(W, n): return np.load(Path(W) / "src" / (n + ".npy")).astype("f8")
def planted(W, A, B, secs=30):
    p, q = load(W, A), load(W, B); n = secs * S; k = min(55 * S, len(p) - n - 2 * S); g = k + 2 * S; b = q[5 * S:5 * S + n]; p, x = p[:g + n].copy(), None; x = a * p; x[g:] += a * b; y, d = store(x, W, f"{A}-{B}")
    return y[:k] / a, y[g:g + n], truth(p[g:g + n]), truth(b), d
def library(W, *no):
    fam = {FAMILY(n) for n in no}; O = []
    for f in sorted((Path(W) / "src").glob("*.npy")):
        if FAMILY(f.stem) in fam: continue
        c = Path(W) / "lib"; c.mkdir(exist_ok=True); g = c / f.name
        if not g.exists(): np.save(g, (store(a * np.load(f).astype("f8"), W, "lib-" + f.stem)[0] / a).astype("f4"))
        O.append(np.load(g))
    return O
def made(rng, n=S * 25):             # overloaded noise with a random color, random hums and random swells, so that the network meets many second sounds
    f = np.fft.rfftfreq(n, 1 / S); lo, hi = np.exp(rng.uniform(np.log(8), np.log(150))), np.exp(rng.uniform(np.log(200), np.log(4000))); g = (np.maximum(f, 1) / lo) ** -rng.uniform(0, 1.6) * (f > lo) / (1 + (f / hi) ** 4)
    for _ in range(rng.integers(0, 5)): c = np.exp(rng.uniform(np.log(30), np.log(1500))); g += rng.uniform(.5, 6) * g[np.searchsorted(f, c)] * np.exp(-((f - c) / (.02 * c + 1)) ** 2)
    x = np.fft.irfft(g * (rng.normal(size=len(f)) + 1j * rng.normal(size=len(f))), n); t = np.arange(0, n, S // 8); x *= np.exp(np.interp(np.arange(n), t, rng.normal(0, rng.uniform(0, .8), len(t)))); x = x / x.std() + rng.normal(0, .3); return np.clip(x / np.quantile(np.abs(x), rng.uniform(.05, .25)), -1, 1).astype("f4")
def wide(W, rng, *no):              # the library at three speeds each, and as many made sounds
    L = library(W, *no); O = [z[:S * 60] for z in L]
    for z in L:
        for v in np.exp(rng.uniform(np.log(.5), np.log(2), 2)): O.append(np.interp(np.arange(0, min(len(z) - 1, S * 40 * v), v), np.arange(len(z)), z).astype("f4"))
    return O + [made(rng) for _ in range(len(O) // 2)]
def tapes(W, al, L, rng, tag, n=40, own=None, share=0., bend=.03):      # sound A as it is known, with other sounds laid over it, and stored in the same way as the sum
    clean = lambda z: np.clip(1.04 * z, -1, 1); al = clean(al); T = []
    for i in range(n):
        v = np.exp(rng.uniform(-bend, bend)); s = np.interp(np.arange(0, len(al) - 1, v), np.arange(len(al)), al); s = np.roll(s, rng.integers(len(s))); b = []; m = 0
        while m < len(s): z = own if own is not None and rng.random() < share else L[rng.integers(len(L))]; k = min(len(z), int(rng.uniform(3, 10) * S)); j = rng.integers(len(z) - k + 1); b.append(clean(z[j:j + k]) * rng.choice((-1, 1))); m += k
        b = np.concatenate(b)[:len(s)]; x = store(a * (s + b), W, tag)[0]; T.append((x.astype("f4"), truth(s).astype("i1"), truth(b).astype("i1")))
    return T
def apart(x, y):                    # both sounds from the sum and the answers for sound A
    A = np.clip(np.repeat(y, Q) * .5, -1, 1); A = np.r_[A, np.zeros(max(0, len(x) - len(A)))][:len(x)]; u = x / a; h = np.abs(u) > 1.2; A = np.where(h, np.sign(u), np.sign(A)); return A, np.clip(u - A, -1, 1)
