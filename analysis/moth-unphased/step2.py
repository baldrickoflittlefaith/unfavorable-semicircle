"""Step 2: which noise, loudness, feedback and mix give MOTH's stretch? Run: python -B step2.py"""
from lib import *
from scipy.signal import welch
from scipy.optimize import minimize
NF = 16384; F = np.fft.rfftfreq(NF, 1 / SR)[1:-1]; U = np.pi * F / SR; TU = np.tan(U); T = np.arange(4, 672, 8.); ODD = (T // 20).astype(int) % 2 == 0
E3 = 40 * 2 ** (np.arange(27) / 3); BANDS = [(100, 300), (300, 1000), (1000, 3000), (3000, 8000), (8000, 16000)]
def measure(y, t):                                                        # y: 4 s of one channel; t: its middle
    p = welch(y, SR, nperseg=NF)[1][1:-1]; l = 10 * np.log10(p + 1e-14); th = np.array([10 * np.log10(p[(F >= a) & (F < a * 2 ** (1 / 3))].mean() + 1e-14) if ((F >= a) & (F < a * 2 ** (1 / 3))).any() else np.nan for a in E3])
    c = cgain(t); w = 48 * np.arctan(TU / c) + 2 * U; sp = np.gradient(w); q = np.cos(w); h = []
    from scipy.ndimage import uniform_filter1d
    for a, b in BANDS:
        m = (F >= a) & (F < b) & (sp < .5); on, off = m & (q > .95), m & (q < -.8)
        if on.sum() < 2 or off.sum() < 4: h.append(np.nan); continue
        k = np.polyfit(np.log(F[off]), l[off], 1); h.append(10 * np.log10(np.mean(10 ** ((l[on] - np.polyval(k, np.log(F[on]))) / 10))))
    return np.concatenate([[np.mean(np.abs(y) > .95), (np.diff(np.signbit(y)) != 0).sum() / 4], th, h])
def noise(n, slope, rng): X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); f[0] = f[1]; X *= np.maximum(f, 20.) ** (slope / 6.0206) * (f > 10); x = np.fft.irfft(X, n); return x / x.std()
def sim(slope, fb, wet, seed=0, T=T): rng = np.random.default_rng(seed); return [fwd(noise(6 * SR, slope, rng), fb, wet, t0=t - 4)[2 * SR:] for t in T]
def summary(M, m): return np.concatenate([np.nanmean(M[m][:, :2], 0), np.nanmean(M[m][:, 2:29], 0), np.nanmean(M[m][:, 29:], 0)])
def cost(a, b): d = a - b; z = d[2:29]; return abs(d[0]) / .05 + abs(np.log(a[1] / b[1])) / .15 + np.nanmedian(np.abs(z)) / 2 + np.nanmean(np.minimum(np.abs(d[29:]), 12)) / 2
def tell(a, b): d = a - b; return f"limit {a[0]:.3f}/{b[0]:.3f}, crossings {a[1]:.0f}/{b[1]:.0f}, thirds middle error {np.nanmedian(np.abs(d[2:29])):.2f} dB, lines {np.round(a[29:], 1)}/{np.round(b[29:], 1)}"
if __name__ == "__main__":
    x = moth(); R = np.array([np.mean([measure(x[int((t - 2) * SR):int((t + 2) * SR), k], t) for k in (0, 1)], 0) for t in T]); np.save(f"{W}/moth_meas.npy", R); o, e = summary(R, ODD), summary(R, ~ODD); print("MOTH odd | even:", tell(o, e)); res = []; TT = T[::2]; OT = ODD[::2]
    for slope in (0, -3, -6):
        for fb in (.5, .8, .9, .95, .99):
            for wet in (1., .8, .5, .3):
                Y = sim(slope, fb, wet, T=TT)
                for db in range(-20, 41, 6): M = np.array([measure(np.clip(y * 10 ** (db / 20), -1, 1), t) for y, t in zip(Y, TT)]); res.append((cost(summary(M, OT), o), slope, fb, wet, db, summary(M, OT), summary(M, ~OT)))
    res.sort(key=lambda r: r[0])
    for r in res[:12]: print(f"cost {r[0]:.2f}: slope {r[1]}, feedback {r[2]}, wet {r[3]}, loudness {r[4]} dB | even, model/MOTH: {tell(r[6], e)}")
    for s in (0, -3, -6): r = next(r for r in res if r[1] == s); print(f"best of slope {s}: cost {r[0]:.2f}, feedback {r[2]}, wet {r[3]}, {r[4]} dB |", tell(r[6], e))
    print("MOTH thirds", np.round(e[2:29], 1)); print("best thirds", np.round(res[0][6][2:29], 1))
