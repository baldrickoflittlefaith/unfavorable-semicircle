"""whole.py NAME SIDE LO HI [from seconds] : one steady rate over a whole sound (up to 400 s), all in one phase: strength of R and of the eight bands at h x F, h = 1 to 8, for F from LO to HI by .0005. Prints the best rate and what each overtone gives there (power over the median of the range)."""
import sys, numpy as np, torch; from sounds import *; import scan; from follow import find
n, side, lo, hi = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); a, d = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0, 400); f, ch, sr, D = find(n); x = read(f, a, d, ch, sr)[side].copy(); X = torch.from_numpy(x)
R = torch.log(scan.loud(scan.lines_out(X, sr)**2, 11)+1e-2).numpy(); B, rb = scan.bands(X, sr); V = [("R", R, 11025/11)]+[("B%d" % (i+1), b, rb) for i, b in enumerate(B.numpy())]; g = np.arange(lo, hi, max(.0005, .02/(len(x)/sr))); tot = np.zeros(len(g)); T = {}
for k, v, rt in V:
    m = int(rt/2)|1; v = v-np.convolve(np.pad(v, m//2, "edge"), np.ones(m)/m, "valid"); v = np.clip(v/(1.48*np.median(np.abs(v))+1e-9), -5, 5)*np.hanning(len(v)); N = 1 << int(np.ceil(np.log2(len(v)))+3); S = np.abs(np.fft.rfft(v, N))**2; fr = rt/N
    for h in range(1, 9):
        q = S[np.round(g*h/fr).astype(int)]; w = int(3/fr/8); c = int((lo+hi)/2*h/fr); bg = np.median(S[max(0, c-8*w):c+8*w:7])/np.log(2); T[k, h] = q/bg; tot += np.minimum(q/bg, 60)
i = tot.argmax(); far = np.abs(g-g[i]) > .06; far = far if far.any() else slice(None); print("%s side %d, %.0f s: best rate %.4f = %.2f samples at 44,100, %.3f ms; sum %.0f (elsewhere at most %.0f, middle %.0f; by chance 72 +- 9)" % (n, side, len(x)/sr, g[i], 44100/g[i], 1000/g[i], tot[i], tot[far].max(), np.median(tot))); 
for k, _, _ in V: print("   %-2s " % k+" ".join("%5.1f" % T[k, h][i] for h in range(1, 9)))
