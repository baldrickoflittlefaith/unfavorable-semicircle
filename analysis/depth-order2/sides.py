"""Left and right of each DEPTH sound, averaged over two halves of its copies.  python -B sides.py VIDEO EDGES.npz FOLD.npz OUT.npz
OUT: L, R (100 x 99328, middle value of up to 40 copies), and Lh, Rh (2 halves, averages). Prints how much of one side is not in the other."""
import sys, subprocess, numpy as np
R = 44100; z = np.load(sys.argv[2]); lags = z["lags"]; PRE = int(z["PRE"]); s0 = np.load(sys.argv[3])["S0"].copy(); s0[35] -= 798; n = 99328
want = sorted((int(p) - PRE + int(s0[j]), int(j)) for i, j, p in lags); got = [[] for _ in range(100)]
P = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", sys.argv[1], "-vn", "-ac", "2", "-ar", str(R), "-f", "s16le", "-"], stdout=subprocess.PIPE)
buf = np.zeros((0, 2), np.int16); o = 0; k = 0; CH = R*60
while k < len(want):
    b = P.stdout.read(CH*4)
    if not b: break
    buf = np.concatenate([buf, np.frombuffer(b, np.int16).reshape(-1, 2)])
    while k < len(want) and want[k][0] + n <= o + len(buf):
        q, j = want[k]; k += 1
        if q >= o: got[j].append(buf[q-o:q-o+n].copy())
    cut = max(0, min(len(buf), (want[k][0] if k < len(want) else o + len(buf)) - o)); buf = buf[cut:]; o += cut
P.kill(); L = np.zeros((100, n), np.float32); Rr = L.copy(); Lh = np.zeros((2, 100, n), np.float32); Rh = Lh.copy()
for j, g in enumerate(got):
    g = np.array(g); L[j] = np.median(g[..., 0], 0); Rr[j] = np.median(g[..., 1], 0)
    for h in (0, 1): Lh[h, j] = g[h::2, :, 0].mean(0); Rh[h, j] = g[h::2, :, 1].mean(0)
np.savez(sys.argv[4], L=L, R=Rr, Lh=Lh, Rh=Rh); print("copies used per sound: least", min(map(len, got)), "most", max(map(len, got)))
f = np.fft.rfftfreq(n - 2048, 1/R)
def rest(a, b):
    A, B = np.fft.rfft(a[:, 1024:-1024]), np.fft.rfft(b[:, 1024:-1024]); out = []
    for lo, hi in ((60, 4000), (20, 40), (40, 70), (70, 110), (110, 150), (150, 400), (400, 800), (800, 1600), (1600, 4000), (4000, 16000)):
        k = (f >= lo) & (f < hi); a_, b_ = A[:, k], B[:, k]; g = (a_.conj()*b_).sum(1).real/(np.abs(a_)**2).sum(1); r = (np.abs(b_ - g[:, None]*a_)**2).sum(1)/(np.abs(b_)**2).sum(1); out.append((f"{lo}-{hi}", f"{100*np.median(r):.3f}", f"{100*r.max():.2f}", f"gain {np.median(g):.4f}"))
    return out
for nm, a, b in (("left half 1 against right half 1", Lh[0], Rh[0]), ("left half 1 against left half 2", Lh[0], Lh[1])):
    print(nm, "| band Hz, % left over: middle, largest of 100"); [print("   ", *r) for r in rest(a, b)]
D1, D2 = Lh[0] - Rh[0], Lh[1] - Rh[1]; print("is the left-minus-right difference the same in both halves of the copies? correlation, middle of 100: %.3f" % np.median([np.corrcoef(a[1024:-1024], b[1024:-1024])[0, 1] for a, b in zip(D1, D2)]))
