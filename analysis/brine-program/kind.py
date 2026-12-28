"""kind.py DIR PROGRAM ...: is a stretch machine code? Pairs of neighbouring values (24 x 24 classes), as more or less than by chance, compared with known 64-bit code and other sections degraded in the same way (nothing above 2,400 Hz, error of 14 levels). Likeness of the excess tables."""
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(sys.argv[1]).parent/"tools")); import pe
D = sys.argv[1]; rng = np.random.default_rng(0)
def deg(q): F = np.fft.rfft(q); F[int(len(F)*.955):] = 0; F[:len(F)//100] = 0; return np.fft.irfft(F, len(q))+rng.normal(0, 14, len(q))
def tab(q):
    q = (q-q.mean())/q.std(); e = np.linspace(-2, 2.4, 25); o = []
    for d in (1, 2, 3): h = np.histogram2d(np.clip(q[:-d], -1.99, 2.39), np.clip(q[d:], -1.99, 2.39), e)[0]; x = h.sum(1)[:, None]*h.sum(0)/h.sum(); o.append(((h-x)/np.sqrt(x+5)).ravel())
    return np.concatenate(o)
ref = {}
for f in sys.argv[2:]:
    b = open(f, "rb").read()
    for s in pe.secs(b)[2]:
        if s[3] > 250000: q = np.frombuffer(b, "u1", s[3], s[4]).astype(float); ref[pathlib.Path(f).stem[:7]+s[0]] = tab(deg(q[-800000:]))
print(f"{'':16s}", " ".join(f"{k[:13]:>13s}" for k in ref)); like = lambda a, b: np.corrcoef(a, b)[0, 1]
for k, v in ref.items(): print(f"{k[:16]:16s}", " ".join(f"{like(v, w):13.2f}" for w in ref.values()))
for n, regs in {0: ((110, 350), (400, 700)), 1: ((0, 450), (450, 900)), 2: ((0, 900),), 3: ((0, 190), (190, 378)), 4: ((0, 130), (130, 268), (280, 860)), 5: ((0, 900),), 6: ((0, 900),), 7: ((0, 900),), 8: ((0, 900),), 9: ((0, 280), (280, 560), (570, 890)), 10: ((0, 900),), 11: ((0, 900),), 12: ((0, 540), (560, 900)), 13: ((0, 180), (200, 900)), 15: ((0, 240), (260, 900))}.items():
    u = np.load(f"{D}/BRINE_{n}_f.npy").astype(float)
    for a, b in regs: t = tab(u[a*1000:b*1000]); print(f"BRINE {n:2d} {a}-{b}k".ljust(16), " ".join(f"{like(t, w):13.2f}" for w in ref.values()))
