"""Second round of small checks, added after reading sounds.txt. Run from the project folder: nice python3 -I analysis/second-pages/sounds2.py > analysis/second-pages/sounds2.txt"""
import importlib.util, sys, io, contextlib
import numpy as np
src = open("analysis/second-pages/sounds.py").read().split('print("1.')[0]; exec(src)
print("1. HOLDOUT and RESET STRANGE YD again, decoded from the very start of each file (no jumping), at 48,000 samples a second")
a = snd(one("HOLDOUT"), 48000, t=60)[:, 0]; b = snd(one("RESET_STRANGE_YD"), 48000, t=60)[:, 0]
for t in (0, 10, 30, 40):
    g, r, k = slide(a[t * 48000:][:960000], b[t * 48000:][:960000], 24000); print(f"   {t} s: RESET later by {-g} samples of 48,000 ({-g / 48:.2f} ms), likeness {r:.4f}, ratio {k:.3f}")
print("   after sliding and scaling, HOLDOUT minus RESET has a swing of", end=" ")
d = -g; p, q = a[:2400000], b[d:d + 2400000]; k = (p @ q) / (q @ q); print(f"{(p - k * q).std():.3f}, beside {p.std():.3f} for HOLDOUT")

print("2. HOLDOUT: spectra every 10 ms. How alike the 'change' curve is to itself some time later")
y = snd(one("HOLDOUT"), 16000, 1500, 600)[:, 0]; w = 160; n = len(y) // w - 2
F = np.stack([np.log(np.abs(np.fft.rfft(y[i * w:i * w + 320] * np.hanning(320)))[2:140] + .01) for i in range(n)])
D5 = np.abs(F[10:] - F[:-10]).mean(1); s = np.array([np.corrcoef(D5[:-l], D5[l:])[0, 1] for l in range(5, 1100)]); o = np.argsort(s)[::-1]
print("   best:", " ".join(f"{(i + 5) / 100:.2f} s: {s[i]:.2f}" for i in o[:8]), "| at 1.00 s %.2f, 2.00 s %.2f, 10.00 s %.2f" % (s[95], s[195], s[995]))
L = np.stack([F[i:i + 100].mean(0) for i in range(0, 60000 - 200, 1)][:200]) if 0 else None
G = np.array([[np.abs(F[t - 40:t].mean(0) - F[t:t + 40].mean(0)).mean() for t in range(100 * k + ph, 100 * k + ph + 1)][0] for ph in range(0, 100, 5) for k in range(1, n // 100 - 2)]).reshape(20, -1)
print("   change of the average spectrum, 0.4 s before against 0.4 s after, by place in the second (steps of 0.05 s):", G.mean(1).round(3))

print("3. RECOVER, left channel: every strong repeat")
y = snd(one("RECOVER"), c=2); a = y[:, 0] - y[:, 0].mean(); n = len(a)
for lag in np.arange(.3, 6, .01):
    pass
z = [(np.corrcoef(a[:n - l], a[l:])[0, 1], l) for l in range(int(.3 * 44100), int(6 * 44100), 3)]
z.sort(reverse=True); got = []
for r, l in z:
    if all(abs(l - m) > 2000 for _, m in got): got.append((r, l))
    if len(got) == 6: break
print("  ", " ".join(f"{l / 44100:.3f} s: {r:.2f}" for r, l in got), "| length", round(n / 44100, 3))
r = y[:, 1]; e = np.array([r[i:i + 441].std() for i in range(0, n - 441, 441)]); on = np.flatnonzero(e > .02); br = np.flatnonzero(np.diff(on) > 3)
for p, q in zip(np.r_[on[0], on[br + 1]], np.r_[on[br], on[-1]]):
    b = r[p * 441:(q + 1) * 441]; f = np.abs(np.fft.rfft((b - b.mean()) * np.hanning(len(b)), 2 ** 19)); f[:600] = 0
    print(f"   right: sound from {p / 100:.2f} to {(q + 1) / 100:.2f} s, average {b.mean():+.3f}, strongest above 50 Hz {f.argmax() * 44100 / 2 ** 19:.1f} Hz")

print("4. LANYARD: pulses of the bass (below 150 Hz), loudness in 20 ms steps")
y = snd(one("LANYARD"), 4000)[:, 0]; X = np.fft.rfft(y); X[int(150 * len(y) / 4000):] = 0; y = np.fft.irfft(X, len(y))
q = np.log(y[:len(y) // 80 * 80].reshape(-1, 80).std(1) + .001); s = [np.corrcoef(q[:-l], q[l:])[0, 1] for l in range(10, 250)]
pk = [i for i in range(1, 239) if s[i] > s[i - 1] and s[i] >= s[i + 1]]; pk.sort(key=lambda i: -s[i]); print("  ", " ".join(f"{(i + 10) * .02:.2f} s: {s[i]:.2f}" for i in pk[:6]))
