"""How long is the slowest layer absent near 6:44 to 6:48 in HARVEST? Loudness every 0.05 s from 6:44:00 to 6:49:00, the sound decoded from 6:43:00. Run from the project folder."""
import subprocess, glob, numpy as np
f = glob.glob("one-offs/second-channel/*HARVEST-*.webm")[0]; R = 8000; T0 = 24180
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(T0), "-t", "360", "-i", f, "-vn", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4")
n = R // 20; r = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); s = np.array([np.median(r[max(0, i - 10):i + 11]) for i in range(len(r))])
q = np.flatnonzero(s < .1); hm = lambda i: "%d:%02d:%05.2f" % ((T0 + i / 20) // 3600, (T0 + i / 20) % 3600 // 60, (T0 + i / 20) % 60)
print("quiet from", hm(q[0]), "to", hm(q[-1] + 1), "=", (q[-1] + 1 - q[0]) / 20, "s, in one piece:", bool((np.diff(q) == 1).all()), "| loudness inside", round(float(np.median(r[q])), 4), "outside", round(float(np.median(np.delete(r, q))), 4))
# Added on December 26, 2026, after the line above had said that the quiet is not in one piece: when it is louder in between, and whether the hiss of the slowest layer, above 800 Hz, comes back then
at = np.flatnonzero(s[q[0]:q[-1] + 1] >= .1) + q[0]; runs = np.split(at, np.flatnonzero(np.diff(at) > 1) + 1)
print("louder in between:", ", ".join(f"{hm(a[0])} to {hm(a[-1] + 1)}" for a in runs), "=", len(at) / 20, "s in", len(runs), "pieces")
def share(t, d=3):   # of the power: below 20 Hz, and above 800 Hz
    y = x[round((t - T0) * R):round((t - T0 + d) * R)]; p = np.abs(np.fft.rfft(y * np.hanning(len(y)))) ** 2; f = np.fft.rfftfreq(len(y), 1 / R); return p[f < 20].sum() / p.sum(), p[f > 800].sum() / p.sum()
long = [T0 + a[0] / 20 for a in runs if len(a) >= 60]; out = [T0 + t for t in (5, 10, 15, 20, 25, 265, 270, 275, 280, 285)]
for name, times in (("in the louder pieces of 3 s or more", long), ("outside the gap", out)):
    v = np.array([share(t) for t in times]); print(f"{name}, first 3 s of {len(v)}: below 20 Hz {v[:, 0].min():.2f} to {v[:, 0].max():.2f} of the power, above 800 Hz {v[:, 1].min():.4f} to {v[:, 1].max():.4f}")
