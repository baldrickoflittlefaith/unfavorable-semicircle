"""check.py: small measurements for the page on DEPTH. Run from the project folder: nice PYTHON -B analysis/depth-page/check.py > analysis/depth-page/check.txt
1. Sounds 37 and 36: which moments of the handshake lie at the end of one and the start of the other.
2. The quiet parts of all 100 sounds: level and pitch, the 28 with a known place against the other 72."""
import sys, glob, numpy as np; sys.path[:0] = ["analysis/depth-bytes"]
from lib import *; from ruler import place, bp
hs = load(glob.glob("one-offs/second-channel/ZUFCHO*")[0], 2.81, .98)[1]; S = {k: load(P/f"analysis/depth/sounds/{k:03d}.flac", ch=1)[0] for k in range(1, 101)}
print("== 1. A piece of the handshake (ZUFCHO, right side, from 2.81 s) slid along the sounds, 60 to 3,500 Hz; start and likeness")
for a, b in ((.02, .22), (.30, .50)):
    r = sorted(((lambda p: (round(p[1], 3), k, round(p[0]/R, 4)))(place(hs[int(a*R):int(b*R)], S[k], 60, 3500)) for k in S), reverse=True)
    print(f"handshake {a} to {b} s: best (likeness, sound, start in the file)", r[:3])
    if a == .02: z37 = r[0]
    else: z36 = r[0]
t = load(T5).mean(0); q36, l36 = place(cut(36), t); q45, _ = place(cut(45), t)
print("handshake .30 to .50 in 574016:", [round(v, 4) for v in (lambda p: (p[0]/R, p[1]))(place(hs[int(.3*R):int(.5*R)], t[:R], 60, 3500))])
h36 = z36[2]-.30; h37 = z37[2]-.02; q = q36/R-.1
print(f"handshake's own zero lies at {h37:.4f} s in the file of sound {z37[1]}, at {h36:.4f} s in that of sound {z36[1]}")
print(f"so one sound file starts {h37-h36:.4f} s after the other, if there is one handshake across both; every known pair of neighbours: 45 after 36 = {(q45-q36)/R:.4f} s")
print("== 2. The quiet parts: the quietest fifth of each sound in steps of 0.05 s, from 0.1 to 2.15 s. Level in dB per band")
B = [(40, 80), (80, 200), (200, 600), (600, 2000)]; K = {k for r in RUNS for k in r}; V = {}
for k in S:
    x = cut(k); h = int(.05*R); n = len(x)//h; tot = (bp(x, 200, 2000)[:n*h].reshape(n, h)**2).mean(1); e = tot <= np.quantile(tot, .2); V[k] = [10*np.log10((bp(x, *b)[:n*h].reshape(n, h)**2).mean(1)[e].mean()+1e-12) for b in B]
for n, g in (("28 placed", sorted(K)), ("72 open", [k for k in S if k not in K])): v = np.array([V[k] for k in g]); print(f"{n} ({len(g)}): middle", np.round(np.median(v, 0), 1), "| 10% and 90%", np.round(np.quantile(v, [.1, .9], 0), 1).tolist())
if len(sys.argv) > 1:
    print("== 3. The same with the exact edges of the cuts (edges.npz and fold.npz of analysis/depth-order/run.sh; folder given on the command line). Description, no mark was set beforehand")
    m = np.load(sys.argv[1]+"/edges.npz")["med"].astype(float)/32768; f = np.load(sys.argv[1]+"/fold.npz"); s0 = f["S0"].astype(int).copy(); s0[35] -= 798; C = {k: m[k-1][s0[k-1]:s0[k-1]+99328] for k in S}
    p, l = place(hs[int(.02*R):int(.22*R)], C[37], 60, 3500); z7 = p-.02*R; p6, l6 = place(hs[int(.30*R):int(.50*R)], C[36], 60, 3500); z6 = p6-.30*R
    print(f"handshake's zero: {z7/R:.4f} s after the start of cut 37 (likeness {l:.3f}), {z6/R:.4f} s from the start of cut 36 ({l6:.3f})")
    print(f"so, if one handshake ran through both, cut 36 would start {(z7-z6):.0f} samples after cut 37. Known neighbours: 101,529. Difference {(z7-z6-101529)/R*1000:+.1f} ms")
    # where the sound itself begins and ends inside each cut: first and last sample over 1% of the cut's own highest value
    on = {k: np.flatnonzero(np.abs(C[k]) > .01*np.abs(C[k]).max()) for k in S}; a = {k: on[k][0] for k in S}; b = {k: 99328-1-on[k][-1] for k in S}
    print("samples of silence at the start of a cut, the five longest:", sorted(((int(v), k) for k, v in a.items()), reverse=True)[:5], "| middle", np.median(list(a.values())))
    print("samples of silence at the end of a cut, the five longest:", sorted(((int(v), k) for k, v in b.items()), reverse=True)[:5], "| middle", np.median(list(b.values())))
    print(f"moment of the handshake at which cut 37 stops: {(on[37][-1]-z7)/R:.4f} s; at which cut 36 starts: {(on[36][0]-z6)/R:.4f} s")
    q, l = place(C[36][4410:88200], t); d = q-4410; ot = np.flatnonzero(np.abs(t) > .01*np.abs(t[:R]).max())[0]
    print(f"cut 36 lies at {d/R:.4f} s in 574016 (likeness {l:.3f}). First sound: {ot/R:.4f} s in 574016, {(d+on[36][0])/R:.4f} s in DEPTH's cut laid on it; {(d+on[36][0]-ot)/R*1000:+.2f} ms apart")
    e36, e37 = C[36][on[36][0]:on[36][0]+441], C[37][on[37][-1]-440:on[37][-1]+1]; print("highest value in the first 10 ms of sound of cut 36: %.2f, in the last 10 ms of sound of cut 37: %.2f (1 = full scale)" % (np.abs(e36).max(), np.abs(e37).max()))
