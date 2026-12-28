"""draw.py WORK UNSTRETCHED OUT.png : passes drawn at their own widths. One dot per sample, plain grey from the 1st to the 99th hundredth of the values, nothing else done."""
import sys; import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.fft import rfft, irfft
W, U, O = sys.argv[1:]; SR = 44100; X = {n: np.load(f"{U}/{n}.npy", mmap_mode="r")[0] for n in ("form0", "form1", "form2")}; X["crimp right"] = np.load(W+"/crimp.npy")[1]
def far(x, base, hi=70000):
    x = x-x.mean(); n = len(x); hi = min(hi, n//2); r = irfft(np.abs(rfft(x, 1 << int(np.ceil(np.log2(n+hi)))))**2)[:hi]; c = np.cumsum(np.r_[0, x*x]); w = np.arange(hi); r = r/np.sqrt(c[n-w]*(c[n]-c[w])); q = np.arange(base*2, hi, base); q = q[np.argsort(-r[q])[:8]]; return [(int(a), round(float(r[a]), 2)) for a in q], round(float(r[base]), 2)
S = [("form0", 173, 27, 56, 16), ("form0", 201, 1.4, 12, 64), ("form0", 21.5, 1.4, 32, 16), ("form1", 807.8, 9.4, 48, 16), ("form1", 769.8, 1.2, 16, 32), ("form2", 9.5, 7.9, 16, 64), ("form2", 633, 20, 16, 64), ("crimp right", 5, 4, 2646, 1)]
fig, ax = plt.subplots(2, 4, figsize=(19, 12), facecolor="white")
for a, (n, t, d, w, k) in zip(ax.flat, S):
    x = np.asarray(X[n][int(t*SR):int((t+d)*SR)], float); f, r1 = far(x, w); print(n, t, d, "width", w, "likeness", r1, "| best farther widths:", f)
    m = w*k; h = min(len(x)//m, m if n[0] == "f" else 10**6); im = x[:h*m].reshape(h, m); a.imshow(im, cmap="gray", vmin=np.percentile(im, 1), vmax=np.percentile(im, 99), aspect="auto", interpolation="antialiased")
    a.set_title(f"{n}, from {int(t)//60}:{t%60:04.1f}\nrows of {m} = {k} x {w}, {h} rows", loc="left", fontsize=10); a.axis("off")
fig.tight_layout(); fig.savefig(O, dpi=80)
