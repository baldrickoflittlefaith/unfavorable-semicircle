"""high.py : ben's second claim. Every 0.1 s of BELT 2 (= 12) with sound above 5 kHz at least a fifth of its strength, slowed 3.5 to 9.05 times, over the whole of BELT 2, both sides."""
from match import *
LO = float(sys.argv[2]) if len(sys.argv) > 2 else 3.5
x = load("BE12"); sr = 32000; rows = []
for c in (0, 1):
    F = Lib(x[:, c], sr, 14000.); F.y = x[:, c]
    for t in np.arange(.1, 370, .1):
        y = x[int(t * sr):int((t + .1) * sr), c].astype(float); S = np.abs(np.fft.rfft((y - y.mean()) * np.hanning(len(y)))) ** 2; f = np.fft.rfftfreq(len(y), 1 / sr)
        if S[f > 5000].sum() < .04 * S.sum() or np.sqrt((y ** 2).mean()) / 32000 < .02: continue
        rows.append((float(np.sqrt((y**2).mean())), c, float(t)))
    print("LR"[c], len(rows), flush=True)
random.Random(1).shuffle(rows); print("windows", len(rows)); L = {c: Lib(x[:, c], sr, 14000.) for c in (0, 1)}
for c in L: L[c].y = x[:, c]
for _, c, t in rows[:int(sys.argv[1])]:
    r = one(x[:, c], sr, t, .1, 10000, L[c], 14000., LO, 9.05, 3)
    print("%s %.1f " % ("LR"[c], t), " ".join("%+.2f:%.2f@%.2f(%.2f)" % (12 * np.log2(q), s, p, off) for q, s, pl, p, off, bk in r), flush=True)
