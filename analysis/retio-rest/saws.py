"""saws.py SOUND RECORD START Q T0 T1 P0 P1 : scanp.py's excess for whole numbers of samples P0 to P1, with the stretch free from 1.0014 to 1.0024 in steps of 0.00005 (drift taken up in the place, one reading of the sound)."""
import sys, numpy as np; from pieces import *
def ex(t, C, q, L, P, dl, phases=16):
    x0 = t % P; r = []
    for ph in range(phases): x = (x0-ph*P/phases) % P; i = np.round((x*(q-1/L)-t*dl)*1000/SR+D).astype(int); K = np.flatnonzero((i > 25) & (i < 2*D-25)); r.append([C[K, i[K]+e].mean() for e in range(-24, 25, 3)])
    v = np.stack([np.convolve(z, np.ones(3)/3, "valid") for z in r]); return (v-v.mean(0)).max()
if __name__ == "__main__":
    a = read(sys.argv[1]); b = shift(read(sys.argv[2]), float(sys.argv[3]), 0, len(a)); q, t0, t1 = [float(v) for v in sys.argv[4:7]]; L = 1.0019; t, C = cmap(a, b, q, L, t0, t1); g = np.isfinite(C[:, 0]); t, C = t[g], C[g]; V = np.array([(ex(t, C, q, L, P, 1/L-1/l), l, P) for P in range(int(sys.argv[7]), int(sys.argv[8])+1) for l in np.arange(1.0014, 1.00241, .00005)]); z = (V[:, 0]-np.median(V[:, 0]))/(1.48*np.median(np.abs(V[:, 0]-np.median(V[:, 0])))); o = np.argsort(-z); u = []
    for i in o:
        if all(V[i, 2] != V[j, 2] for j in u): u.append(i)
        if len(u) == 6: break
    print(sys.argv[1].split("/")[-1], "q %.2f, %g-%g s, %d tries: " % (q, t0, t1, len(V))+"  ".join("%d at %.5f (%.1f)" % (V[i, 2], V[i, 1], z[i]) for i in u), flush=True)
