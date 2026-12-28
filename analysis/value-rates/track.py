"""track.py ID_OR_NAME SIDE CURVE RATE [SECONDS] : follows one line through a sound. Prints its strength and phase in short stretches, and the rate from the drift of the phase over the whole track.
A value clock keeps one phase from start to end; a melody, hum or two tones do not."""
import sys, numpy as np, torch; from rates import *
def find(k):
    for l in open(P/"analysis/side-difference/list.tsv"):
        i, d, ch, _, f = l.rstrip("\n").split("\t")
        if i == k or k in f.split("/")[-1]: return i, float(d), min(int(ch), 2), f
def follow(k, side, cu, R0, T=None):
    i, d, ch, f = find(k); c, sr = probe(P/f); T = T or min(30., max(2., d/12)); n = int(T*sr)//2*2; o = []
    for j, a in enumerate(stretches(P/f, ch, sr, n)):
        s = sides(a); x = s.get(side, a[0] if side != "R" or len(a) == 1 else a[1])
        if x.std() < 1e-5: continue
        q = curves(torch.tensor(x[None].copy(), device=dev), sr)[cu][0]; S, k0, fr = score(q[None], sr); m = len(q); t = torch.arange(m, device=dev, dtype=torch.float64)/(2*sr)
        w = torch.hann_window(m, device=dev, dtype=torch.float64); z = torch.sum((q-q.mean()).double()*w*torch.exp(-2j*np.pi*R0*t)).cpu().numpy(); b = round(R0/fr)-k0
        o.append((j*n/sr, float(S[0, max(0, b-1):b+2].max()), np.angle(z*np.exp(-2j*np.pi*((R0*j*n/sr) % 1)))/2/np.pi))
    return np.array(o), T
def drift(o, T, R0, thr=6.):
    g = o[o[:, 1] > thr]
    if len(g) < 3: return None
    D = np.linspace(-.6/T, .6/T, 40001); best = [0, 0]; t = g[:, 0]
    for k in range(0, len(D), 2000):
        v = np.abs(np.exp(2j*np.pi*(g[:, 2][None]-D[k:k+2000, None]*t[None])).mean(1)); a = v.argmax()
        if v[a] > best[0]: best = [v[a], D[k+a]]
    return R0+best[1], best[0], len(g), len(o)
if __name__ == "__main__":
    R0 = float(sys.argv[4]); o, T = follow(sys.argv[1], sys.argv[2], sys.argv[3], R0, float(sys.argv[5]) if len(sys.argv) > 5 else None); print(" ".join("%.0f:%.0f/%.2f" % tuple(x) for x in o[:60])); r = drift(o, T, R0)
    print(sys.argv[1:], "no drift" if r is None else "rate %.5f, phase agrees %.2f (chance %.2f), in %d of %d stretches of %.1f s" % (r[0], r[1], (max(1, np.log(max(2, o[-1,0]*1.2/T)))/r[2])**.5, r[2], r[3], T))
