"""figure.py REST.npz BROAD.npy OUT.png : 40 ms of the wave, the known file and the layer; and their spectra."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R = np.load(sys.argv[1]); x = np.load(sys.argv[2], mmap_mode="r"); fs = 11025; bg = "#0c0c0c"; ink = "#d8d8d4"; dim = "#8a8a86"; C = ("#d8d8d4", "#3987e5", "#d95926"); plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12, "text.color": ink, "axes.labelcolor": dim, "xtick.color": dim, "ytick.color": dim, "axes.edgecolor": "#3a3a38"})
t = float(sys.argv[4]) if len(sys.argv) > 4 else 1530.0; n = int(.06*fs); i = int(t*fs); A = R["A"][i:i+n]; B = R["B"][i:i+n]; j = np.arange(n)*4+i*4; y = np.asarray(x[j]).astype(float)/128+128; s = np.arange(n)/fs*1000
fig = plt.figure(figsize=(15, 11), facecolor=bg); G = fig.add_gridspec(4, 1, height_ratios=[1, 1, 1, 1.35], hspace=.55, left=.07, right=.975, top=.95, bottom=.07)
rows = [(y, C[0], "The wave of BROAD at 25:30, in byte values. It is cut off at 0 and 255"), (A+128, C[1], "Taken out: the bytes of System.Windows.dll at the fitted level"), (B, C[2], "What is left: a layer below 480 Hz. The faint line is the sum of both, before the cut")]
for k, (v, c, name) in enumerate(rows):
    a = fig.add_subplot(G[k], facecolor=bg)
    if k == 2: a.plot(s, A+B, color=dim, lw=.8, alpha=.7)
    a.axhline(0, color="#3a3a38", lw=.8); a.axhline(255, color="#3a3a38", lw=.8); a.plot(s, v, color=c, lw=1.6); a.set_title(name, loc="left", fontsize=13, color=ink); a.set_xlim(0, 60); a.set_ylim(-110, 370); a.set_yticks([0, 128, 255]); [a.spines[q].set_visible(False) for q in ("top", "right")]
a.set_xlabel("milliseconds"); a = fig.add_subplot(G[3], facecolor=bg); p0, p1 = 1500, 1600
def sp(u, r): m = r; p = np.mean([np.abs(np.fft.rfft((u[q:q+m]-u[q:q+m].mean())*np.hanning(m)))**2 for q in range(0, len(u)-m, m//2)], 0)/m; p = np.convolve(p, np.ones(5)/5, "same"); return 10*np.log10(p[5:2600]+1e-6)
Y = np.asarray(x[p0*44100:p1*44100]).astype(float)/128; r = [(sp(Y, 44100)-10*np.log10(4), C[0], "wave"), (sp(R["A"][p0*fs:p1*fs], fs), C[1], "known file"), (sp(R["B"][p0*fs:p1*fs], fs), C[2], "layer")]; top = max(q[0].max() for q in r); f = np.arange(5, 2600)
for v, c, name in r: v = np.where(v-top > -75, v-top, np.nan); a.plot(f, v, color=c, lw=1.6, label=name)
a.axvline(480, color=dim, lw=.8, ls=(0, (3, 3))); a.text(488, -6, "the solver allows the layer nothing above 480 Hz", color=dim, fontsize=11); a.set_ylim(-62, 3); a.set_xlim(0, 2500); a.set_title("Loudness by pitch, mean of 25:00 to 26:40 (decibels below the strongest)", loc="left", fontsize=13, color=ink); a.set_xlabel("Hz"); [a.spines[q].set_visible(False) for q in ("top", "right")]; a.legend(frameon=False, loc="upper right", labelcolor=ink); fig.savefig(sys.argv[3], dpi=100, facecolor=bg)
