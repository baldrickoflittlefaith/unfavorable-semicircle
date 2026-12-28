"""voice.py RECORD SCRATCH > voice.txt : step 4. Loudness at the rate of syllables (S1) and a moving pitch at 70 to 300 Hz (S2) in the corrected layer, against copies with random phases, the record alone, and OURS (a reading put through the same chain)."""
from base import *; from undo import smooth, lin, pitch_only, kn; from scipy.signal import resample_poly
W = sys.argv[2]; rng = np.random.default_rng(11); full = smooth(kn); SP = (.5, .63, .8, 1, 1.26, 1.6, 2)
def down(x): return resample_poly(x, 160, 441)                                                          # 16,000 a second
def randomphase(x, n=32000):
    """phases at random in blocks of 2 s: colour and slow course of loudness and pitch are kept, everything quicker is lost"""
    h = n // 2; w = np.sin(np.pi * (np.arange(n) + .5) / n); x = np.r_[np.zeros(h), x, np.zeros(n)]; o = np.zeros(len(x))
    for s in range(0, len(x) - n, h): X = np.fft.rfft(x[s:s + n] * w); o[s:s + n] += np.fft.irfft(np.abs(X) * np.exp(2j * np.pi * rng.random(len(X))), n) * w
    return o[h:h + len(x) - h - n]
def s1(x, sp):
    fs = 16000 * sp; f, t, X = stft(x, 16000, nperseg=512, noverlap=512 - 80, boundary=None); P = np.abs(X) ** 2; fr = 200 * sp; ed = np.geomspace(150, 4000, 5) / sp; o = []; n = int(8 * 200)
    for a, b in zip(ed, ed[1:]):
        e = np.log(P[(f >= a) & (f < min(b, 7900))].mean(0) + 1e-9); q = 0
        for s in range(0, max(len(e) - n, 1), n // 2): c = e[s:s + n]; c = c - np.polyval(np.polyfit(np.arange(len(c)), c, 2), np.arange(len(c))); q = q + np.abs(np.fft.rfft(c * np.hanning(len(c)), 4096)) ** 2
        v = np.fft.rfftfreq(4096, 1 / fr); o.append(q[(v >= 3) & (v < 8)].sum() / q[(v >= .5) & (v < 20)].sum())
    return np.mean(o)
def s2(x, sp):
    fs = 16000 * sp; n = int(.04 * fs); h = int(.01 * fs); lo, hi = int(fs / 300), int(fs / 70); k = np.arange(0, len(x) - n - hi, h); pit = np.zeros(len(k))
    for c in range(0, len(k), 2000):
        i = k[c:c + 2000, None] + np.arange(n + hi)[None]; Y = x[i] - x[i].mean(1, keepdims=True); m = 1 << int(np.ceil(np.log2(n + 2 * hi + n))); A = np.fft.irfft(np.conj(np.fft.rfft(Y[:, :n], m)) * np.fft.rfft(Y, m), m)[:, :hi + 1]; e = np.c_[np.zeros(len(Y)), np.cumsum(Y * Y, 1)]; E = e[:, n:n + hi + 1] - e[:, :hi + 1]; r = A / np.sqrt(E[:, :1] * E + 1e-12); j = r[:, lo:hi].argmax(1) + lo; pk = r[np.arange(len(Y)), j]
        pit[c:c + 2000] = np.where((pk > .6) & (j > lo + 1) & (j < hi - 2), np.log2(fs / j) * 12, 0)
    g = (pit[4:] > 0) & (pit[:-4] > 0) & (pit[2:-2] > 0); d = np.abs(pit[4:] - pit[:-4]) / .04; mid = np.abs(pit[2:-2] - (pit[4:] + pit[:-4]) / 2) < .7; return (g & mid & (d >= 1) & (d <= 20)).mean(), (pit > 0).mean()
def notch(x, tau=None, src=None):
    """the notes taken out: lines that stay level for 2 s or more (their excess over the surroundings)"""
    f, t, X = stft(x, 16000, nperseg=4096, noverlap=3072); P = np.abs(X) ** 2; from scipy.ndimage import median_filter; L = np.log(uf(P, int(2 * 16000 / 1024), axis=1) + 1e-9); e = L - median_filter(L, (31, 1)); return istft(X * np.exp(-np.clip(e - .7, 0, 6)), 16000, nperseg=4096, noverlap=3072)[1][:len(x)]
def judge(name, x, base, n=10):
    """x: the sound at 16,000 a second; both halves; spreads over n copies with random phases; base: scores of the record"""
    hs = [x[:len(x) // 2], x[len(x) // 2:]]; res = np.array([[[s1(h, s), *s2(h, s)] for s in SP] for h in hs]); nul = np.array([[[[s1(r, s), *s2(r, s)] for s in SP] for r in [randomphase(h) for _ in range(n)]] for h in hs]); z = (res - nul.mean(1)) / (nul.std(1) + 1e-4); ok = ((z[:, :, :2] > 3).all(-1) & ((res[:, :, :2] > base[:, :, :2]).all(-1) if base is not None else True)).all(0)
    print("%-54s S1 spreads %s | S2 spreads %s | passes at %s" % (name, " ".join("%+.0f/%+.0f" % tuple(z[:, i, 0]) for i in range(len(SP))), " ".join("%+.0f/%+.0f" % tuple(z[:, i, 1]) for i in range(len(SP))), ", ".join(str(s) for s, o in zip(SP, ok) if o) or "no speed")); print("%-54s    values S1 %s | S2 %s | clear pitch at all %s" % ("", " ".join("%.2f/%.2f" % tuple(res[:, i, 0]) for i in range(len(SP))), " ".join("%.3f/%.3f" % tuple(res[:, i, 1]) for i in range(len(SP))), " ".join("%.2f/%.2f" % tuple(res[:, i, 2]) for i in range(len(SP))))); sys.stdout.flush(); return res
if __name__ == "__main__":
    print("scores by speed %s, first half / second half" % (SP,)); a = snd(F); c = np.load(W + "/corrected.npz"); r = np.load(W + "/record_corrected.npz"); z = np.load(W + "/layer.npz"); tau = c["tau"]; g = np.arange(len(tau)) * .01
    # OURS: reading falling in the same course, filter, + noise, clipped as RETIO, the fall undone again
    o = np.load(W + "/ours.npz"); bp = lambda x: sosfiltfilt(butter(4, [100, 700], "band", fs=R, output="sos"), x)
    base = {k: judge("record alone, treated as the layer, " + n, down(r[k].astype(float)), None) for k, n in (("R", "resampled"), ("P", "pitch alone"))}
    for k, n in (("R", "resampled"), ("P", "pitch alone")):
        x = down(c[k].astype(float)); judge("LAYER, %s, notes in" % n, x, base[k]); judge("LAYER, %s, notes taken out" % n, notch(x), base[k])
    low = lambda x: sosfiltfilt(butter(8, 760, fs=R, output="sos"), x)
    y, _ = lin(low(inv(z["Z"] * z["Gw"], len(a)))[:len(a)], full); judge("LAYER, resampled, mask laid 10 s wrong", down(y), base["R"])
    v = bp(o["fr"].astype(float)); v /= v.std(); noise = bp(rng.standard_normal(len(v))); noise /= noise.std()
    for d in (0, -6, -12):
        m = noise + v * 10 ** (d / 20); m = np.clip(m / m.std(), -1.2, 1.2); y, _ = lin(low(m), full); judge("OURS: falling reading %d dB against noise, undone" % d, down(y), base["R"])
