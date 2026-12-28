"""The figure.  PY -B figure.py WORK OUT.png     (fond.f32 and held1000.f32 in WORK)"""
import sys, numpy as np
from scipy.fft import rfft, irfft, next_fast_len
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W, O = sys.argv[1:3]; sys.argv = sys.argv[:1]; from clock import jumps, spectrum
SR = 44100; P = 11386434.4701; x = np.fromfile(W + "/fond.f32", "f4").reshape(-1, 2)[:, 0]; n = len(x)
INK, MUT, BLUE, GREEN, ORANGE = "#0b0b0b", "#52514e", "#2a78d6", "#1baf7a", "#eb6834"
plt.rcParams.update({"font.size": 11, "axes.edgecolor": "#c3c2b7", "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": MUT, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left"})
fig, a = plt.subplots(3, 1, figsize=(12, 11), facecolor="#fcfcfb")
s = np.where(x > -.15, 1, -1).astype("f4"); s -= s.mean(); N = next_fast_len(2 * n, real=True); r = irfft(np.abs(rfft(s, N)) ** 2, N)[:n - 60 * SR] / (n - np.arange(n - 60 * SR)) / s.var()
b = SR // 5; k = len(r) // b; e = np.abs(r[:k * b]).reshape(k, b).max(1); t = np.arange(k) * b / SR; a[0].plot(t, e, color=BLUE, lw=1.4); a[0].set(title="The left channel against itself, moved along", xlabel="moved by, seconds", ylabel="likeness (1 = identical)", ylim=(0, 1.08), xlim=(0, t[-1]))
for c in range(1, 7): a[0].annotate(f"{c*P/SR:.1f} s", (c * P / SR, 1), xytext=(6, -4), textcoords="offset points", color=INK)
T = 100.; L = int(.12 * SR)
for c, col, nm in ((0, BLUE, "1:40.0"), (3, GREEN, "14:34.6"), (6, ORANGE, "27:29.2")):
    i = T * SR + c * P; j = np.arange(L); a[1].plot(j / SR * 1000, np.interp(i + j, np.arange(int(i) - 2, int(i) + L + 3), x[int(i) - 2:int(i) + L + 3]) - c / 3 * 1.7, color=col, lw=1.6); a[1].text(121, -c / 3 * 1.7 - .15, nm, color=INK, va="center")
a[1].set(title="The same 0.12 s in the first, fourth and seventh turns (drawn one below another)", xlabel="milliseconds", yticks=[], xlim=(0, 131)); a[1].spines["left"].set_visible(False)
for f, col, nm in ((None, BLUE, "FOND, left channel"), ("held1000", ORANGE, "Test sound: random values held 1,000 a second (not from the channel)")):
    y = x[:300 * SR] if f is None else np.fromfile(f"{W}/{f}.f32", "f4"); F, Q, _ = spectrum(jumps(y), 10); g = np.floor(np.log(F / 20) / .004).astype(int); u = np.unique(g, return_index=True)[1]; a[2].semilogx(F[u], np.maximum.reduceat(Q, u) ** .5, color=col, lw=1.6, label=nm)
a[2].set(title="How well the jumps keep to a clock, for every rate", xlabel="ticks a second", ylabel="1 = every jump on a tick", ylim=(0, 1.08), xlim=(20, 20000)); a[2].set_xticks([20, 100, 1000, 10000], ["20", "100", "1,000", "10,000"]); a[2].legend(frameon=False, loc="upper left")
for z in a: z.set_facecolor("#fcfcfb"); z.grid(axis="y", color="#e1e0d9", lw=.6)
plt.tight_layout(); plt.savefig(O, dpi=100)
