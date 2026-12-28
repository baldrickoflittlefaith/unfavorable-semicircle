"""map.py DIR OUT.png: one strip a video. Left to right: 900,000 bytes. Upper part: how often each height occurs in blocks of 5,000 values. Lower part: likeness with itself 1 to 48 places on."""
import sys, pathlib, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D = pathlib.Path(sys.argv[1]); N = [n for n in range(16) if n != 14]; fig, ax = plt.subplots(len(N)*2, 1, figsize=(20, 36), gridspec_kw={"hspace": .03}, facecolor="#0c0c0c")
for k, n in enumerate(N):
    q = np.load(D/f"BRINE_{n}_e.npy").astype(float)[:900000].reshape(-1, 5000); H = np.array([np.histogram(b, 48, (-3, 3))[0] for b in q]).T; ax[2*k].imshow(H, aspect="auto", origin="lower", cmap="magma", vmin=0, vmax=250)
    F = np.fft.rfft(q-q.mean(1)[:, None], 1 << 14, axis=1); c = np.fft.irfft(abs(F)**2, axis=1); c /= c[:, :1]; ax[2*k+1].imshow(c[:, 1:49].T, aspect="auto", cmap="RdBu_r", vmin=-.4, vmax=.4)
    ax[2*k].set_ylabel(n, color="w", rotation=0, fontsize=16)
for a in ax: a.set_yticks([]); a.set_xticks([])
plt.savefig(sys.argv[2], dpi=70, bbox_inches="tight", facecolor="#0c0c0c")
