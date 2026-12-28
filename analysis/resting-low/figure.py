"""figure.py SOURCEDIR : crimp-list.png, hull-grid.png and golden-pieces.png. Run: PYTHON -B figure.py SOURCEDIR"""
import sys; from read_hull import *; from unstretch import P; from source import cut
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#ddd", "axes.labelcolor": "#ddd", "xtick.color": "#aaa", "ytick.color": "#aaa", "axes.edgecolor": "#555", "font.size": 12})
B, O, G = "#6fb1ff", "#ffb454", "#8fd18f"
x = read("CRIMP-R")*128+128; e = np.flatnonzero(np.diff((x > 45).astype(int)) > 0); e = e[(e+2700 < len(x))]; h = np.array([np.median(x[i+100:i+782]) for i in e]); k = (h > 70) & (h < 87); lv = {76: 75.8, 73: 72.9, 83: 82.66, 84: 83.84}
f, a = plt.subplots(2, 1, figsize=(12, 7.4)); a[0].plot(e[k]/FS, h[k], ".", color=B, ms=5)
for c, v in lv.items(): a[0].axhline(v, color=O, lw=.7, alpha=.6); a[0].text(90.5, v, "%s (%d)" % (chr(c), c), color=O, va="center")
a[0].set(xlim=(0, 90), ylim=(70, 87), xlabel="Seconds in CRIMP, right channel. Each dot is one pulse", ylabel="Height of the pulse, as a byte")
i = e[k][np.searchsorted(e[k]/FS, 6.45)]; j = np.arange(i-1200, i+13500); a[1].plot(j/FS, x[j], color=B, lw=1); a[1].axhline(11.5, color=G, lw=.7); a[1].text(j[-1]/FS+.003, 11.5, "11.5", color=G, va="center"); a[1].set(xlim=(j[0]/FS, j[-1]/FS), ylim=(0, 95), xlabel="Seconds: the last pulses of I and the first of S", ylabel="Byte")
f.tight_layout(); f.savefig("crimp-list.png", dpi=110)
x = read("HULL")*128+128; R = 1829.764; q = np.arange(0, 1, .05); v = np.load(sys.argv[1]+"/hull.npy"); f, a = plt.subplots(2, 1, figsize=(12, 7.4))
for r, c, n in ((R, B, "1,829.76 values a second"), (R*1.015, O, "1.5% faster"), (R*.985, G, "1.5% slower")): a[0].plot(q, np.median([[fit(x, .1+j*300/r, r, p, 60)[0] for p in q] for j in range(60)], 0), color=c, marker="o", ms=4, label=n)
a[0].legend(frameon=False); a[0].set(xlabel="Assumed start inside one value", ylabel="Misfit, in steps of 256", ylim=(0, 6)); n = np.arange(1640, 1800); a[1].vlines(n, 0, v[n], color=B, lw=2)
for s in range(1644, 1800, 36): a[1].axvline(s, color=O, lw=.8, ls=":")
a[1].set(xlim=(1639, 1800), xlabel="Number of the value in HULL. Dotted lines are 36 values apart", ylabel="Value read, 0 to 255"); f.tight_layout(); f.savefig("hull-grid.png", dpi=110)
x = read("GOLDEN", 1400, 120)*128+128; c, _ = cut(x); f, a = plt.subplots(figsize=(12, 5)); s = 1250
for j in range(5): u = np.arange(int(.05*P), int(.95*P)); w = ((s+j+c)*P+u).astype(int); a.plot((j*508+u)/FS*1000, x[w]+j*60, color=[B, O, G, "#e58fd0", "#ddd"][j], lw=1.6)
a.set(xlabel="Milliseconds, after each piece of 36.6 ms was moved back over the one before", ylabel="Byte (each piece raised by 60)"); f.tight_layout(); f.savefig("golden-pieces.png", dpi=110)
