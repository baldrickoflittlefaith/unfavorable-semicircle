"""Draws restored.png: the left channel as uploaded and restored.   python -B figure.py FOLDER   (after clear.py)"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; import clear as C
x = C.zufcho(); y = np.load(sys.argv[1] + "/restored.npy").astype("f8"); SR = 44100; plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
f, a = plt.subplots(3, 1, figsize=(11, 9.5), constrained_layout=True); i = int(.915 * SR); n = int(.045 * SR); t = np.arange(i, i + n) / SR
a[0].plot(t, y[i:i + n], color="#e07b00", lw=1.2, label="restored"); a[0].plot(t, x[i:i + n], color="#1f5fa8", lw=1.4, label="as uploaded"); a[0].set(title="A twentieth of a second of the wave", xlabel="seconds into the video", ylabel="height (1 = limit)", xlim=(t[0], t[-1])); a[0].legend(frameon=False, loc="upper left", ncols=2)
for b, z, n_ in ((a[1], x, "As uploaded, pitches evened out"), (a[2], y, "Restored, pitches evened out")): z = C.even(z); b.specgram(z / np.abs(z).max(), NFFT=1024, noverlap=896, Fs=SR, cmap="magma", vmin=-115, vmax=-55, scale="dB"); b.set(ylim=(0, 5000), xlim=(.3, 2.75), title=n_, xlabel="seconds into the video", ylabel="pitch in Hz")
f.savefig(C.D / "restored.png", dpi=85)
