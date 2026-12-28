"""Second test of "the file, or the clip slowed?", without turning heights back into bytes. Written after file_or_clip.py came out undecided (heights better in 19 of 22 pieces, but by 1.2 times, not 1.5; that comparison favours the heights, because the way back to bytes multiplies their noise).
Unreal files are full of the bytes 0 and 255. By the A-law rule 0 becomes the height -0.168 and 255 becomes +0.026: both in the middle of the clip's range of -1 to 1. As plain bytes they are the lowest and the highest value there is.
So: take runs of 0 (4 or more samples of the clip within 0.012 of -0.168) and of 255 (3 or more within 0.012 of +0.026), and look at BRILL 49999 at the same places. Its other values are cut into ten classes by the clip's height.
PREDICTIONS, written before running. File: the runs of 0 lie below, and those of 255 above, the average of every one of the ten classes. Clip slowed: the averages rise with the clip's height, so 0 and 255 lie between the classes on either side of -0.168 and +0.026, and the lowest class (height under about -0.5) lies far below 0.
Both cases are also made by us from the clip and shown beside (our own simulations: bytes or heights, low-passed at 1,050 Hz and with noise added to give the likeness measured)."""
import numpy as np, contextlib, io
with contextlib.redirect_stdout(io.StringIO()): exec(open("analysis/brill49999-package/lead_check.py").read())
x = dec(clip, 0); b = to_bytes(x); V24 = read(2400); rng = np.random.default_rng(3)
line = [k for k, q, _ in P if abs(q - 1152) <= 3]
def hp(v, w=241): k = np.ones(w) / w; return v - np.convolve(v, k, "same")
def runs(h, c, n):
    m = np.abs(h - c) < .012; out = np.zeros(len(h), bool); i = 0
    while i < len(m):
        if m[i]:
            j = i
            while j < len(m) and m[j]: j += 1
            if j - i >= n: out[i + 1:j - 1] = True
            i = j
        else: i += 1
    return out
z, f = runs(x, -.168, 4), runs(x, .026, 3); print(f"clip: {z.sum()} samples inside runs of 0, {f.sum()} inside runs of 255, of {len(x)}")
edges = np.array([-9, -.7, -.45, -.3, -.2, -.13, -.05, 0, .05, .2, 9])
def show(Y, name):
    Z, F, C, W = [], [], [[] for _ in range(10)], []
    for t in line:
        p = round((t - .327) * 2400) + 1152; s = slice(p, p + 4800); y = Y(t, s); y = (y - y.mean()) / y.std(); h = x[s]; Z += y[z[s]].tolist(); F += y[f[s]].tolist(); o = ~z[s] & ~f[s]; q = np.digitize(h, edges) - 1
        for k in range(10): C[k] += y[o & (q == k)].tolist()
    print(f"{name}: runs of 0: {np.mean(Z):+.2f} ({len(Z)}) | runs of 255: {np.mean(F):+.2f} ({len(F)}) | other values by the clip's height, low to high: " + " ".join(f"{np.mean(c):+.2f}" if len(c) > 30 else "  -  " for c in C)); return np.mean(Z), np.mean(F), [np.mean(c) if len(c) > 30 else np.nan for c in C]
r = show(lambda t, s: hp(V24)[t * 2400:t * 2400 + 4800], "BRILL 49999")
spec = np.fft.rfft(np.ones(1)); 
def low(v): S = np.fft.rfft(v); q = np.fft.rfftfreq(len(v), 1 / 2400); S[(q > 1050) | (q < 10)] = 0; return np.fft.irfft(S, len(v))
for name, v in (("ours, the file as bytes", b), ("ours, the clip slowed", x)): L = low(v); L = L / L.std(); N = L + 4 * low(rng.normal(size=len(v))) ; show(lambda t, s: N[s], name)
print("file predicted: 0 below every class and 255 above every class:", bool(r[0] < np.nanmin(r[2])), bool(r[1] > np.nanmax(r[2])))
