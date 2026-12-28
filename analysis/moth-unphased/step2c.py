"""Step 2c: which source, loudness, feedback and mix give MOTH's two-level wave? Run: python -B step2c.py [fine]"""
from lib import *
from scipy.signal import welch
NF = 16384; F = np.fft.rfftfreq(NF, 1 / SR)[1:-1]; U = np.pi * F / SR; TU = np.tan(U); T = np.arange(12, 672, 16.); ODD = (T // 32).astype(int) % 2 == 0
E3 = 1.25 * 2 ** (np.arange(41) / 3); BANDS = [(100, 300), (300, 1000), (1000, 3000), (3000, 8000), (8000, 16000)]; NL = 4 * SR; FL = np.fft.rfftfreq(NL, 1 / SR); HW = np.hanning(NL)
CS = np.stack([np.searchsorted(FL, E3), np.searchsorted(FL, E3 * 2 ** (1 / 3))], 1); CS[:, 1] = np.maximum(CS[:, 1], CS[:, 0] + 1)
def cross(y): s = np.where(y > .5, 1, np.where(y < -.5, -1, 0)); s = s[s != 0]; return (np.diff(s) != 0).sum() / (len(y) / SR)
def measure(y, t):
    p = welch(y, SR, nperseg=NF)[1][1:-1]; l = 10 * np.log10(p + 1e-14); q2 = np.append(0, np.cumsum(np.abs(np.fft.rfft((y - y.mean()) * HW)) ** 2)); th = 10 * np.log10((q2[CS[:, 1]] - q2[CS[:, 0]]) / (CS[:, 1] - CS[:, 0]) / SR / (HW ** 2).sum() * 2 + 1e-14)
    w = 48 * np.arctan(TU / cgain(t)) + 2 * U; sp = np.gradient(w); q = np.cos(w); h = []
    for a, b in BANDS:
        m = (F >= a) & (F < b) & (sp < .5); on, off = m & (q > .95), m & (q < -.8)
        if on.sum() < 2 or off.sum() < 4: h.append(np.nan); continue
        k = np.polyfit(np.log(F[off]), l[off], 1); h.append(10 * np.log10(np.mean(10 ** ((l[on] - np.polyval(k, np.log(F[on]))) / 10))))
    return np.concatenate([[np.mean(np.abs(y) < .7), cross(y)], th, h])
def noise(n, f0, slope, rng): X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); h = (1 + (f / f0) ** 2) ** (-slope / 6.0206 / 2) if slope else 1.; x = np.fft.irfft(X * h, n); return x / np.sqrt(np.mean((np.fft.irfft(X * h * (f > 100), n)) ** 2))        # loudness = that above 100 Hz
def sim(f0, slope, fb, wet, T, seed=0): rng = np.random.default_rng(seed); return [fwd(noise(12 * SR, f0, slope, rng), fb, wet, t0=max(t - 10, 0))[8 * SR:] for t in T]
def moments(x, T): return np.array([np.mean([measure(x[int((t - 2) * SR):int((t - 2) * SR) + NL, k], t) for k in (0, 1)], 0) for t in T])
def summary(M): return np.nanmean(M, 0)
def cost(a, b): d = a - b; return abs(d[0]) / .03 + abs(np.log(a[1] / b[1])) / .15 + np.nanmedian(np.abs(d[2:43])) / 2 + np.nanmean(np.minimum(np.abs(d[43:]), 12)) / 2
def tell(a, b): d = a - b; return f"between {a[0]:.3f}/{b[0]:.3f}, crossings {a[1]:.0f}/{b[1]:.0f}, thirds middle error {np.nanmedian(np.abs(d[2:43])):.2f} dB, lines {np.round(a[43:], 1)}/{np.round(b[43:], 1)}"
def lim(Y, db, kind="none"):
    Y = [np.clip(y * 10 ** (db / 20), -1, 1) for y in Y]
    if kind == "none": return Y
    z = codec(np.stack([np.concatenate(Y)] * 2, 1) * [1, .5], kind)[:, 0]; return [z[i * NL:(i + 1) * NL] for i in range(len(Y))]
if __name__ == "__main__":
    R = moments(moth(), T); np.save(f"{W}/meas_c.npy", R); o, e = summary(R[ODD]), summary(R[~ODD]); print("MOTH odd | even:", tell(o, e)); To, Te = T[ODD][::2], T[~ODD]; res = []
    G = [(f0, s, fb, w) for f0, s in ((.1, 3), (.1, 4.5), (.1, 6), (20, 6), (140, 6), (500, 6), (.1, 9)) for fb in (.8, .9, .97) for w in (1., .5)]
    for f0, s, fb, wet in G:
        Y = sim(f0, s, fb, wet, To)
        for db in range(10, 41, 10): m = summary(np.array([measure(y, t) for y, t in zip(lim(Y, db), To)])); res.append((cost(m, o), f0, s, fb, wet, db, m))
        b = min(res[-4:], key=lambda r: r[0]); print(f"level to {f0} Hz, then {s} dB, feedback {fb}, wet {wet}: best loudness {b[5]}, cost {b[0]:.2f} | {tell(b[6], o)}", flush=True)
    res.sort(key=lambda r: r[0])
    for r in res[:3]: m = summary(np.array([measure(y, t) for y, t in zip(lim(sim(*r[1:5], Te, 5), r[5], "vorbis"), Te)])); print(f"JUDGED {r[1:6]} through Vorbis, even: {tell(m, e)}\n   thirds, model less MOTH: {np.round((m - e)[2:43], 1)}")
