"""36 pieces of other people's speech in place of the 36 characters: same lengths, same places, the usual voice's spectrum. others.make(W, set) -> sound of 16,000 a second, as long as the reading"""
import json, numpy as np
def make(W, k):
    V = np.load("analysis/voice-hunt/inputs/voice-reading-16k.npy").astype(float).ravel(); seg = json.load(open("viewer/review/segments.json")); rng = np.random.default_rng(70 + k); N = [l.split("\t")[0] for l in open(W + "/list.tsv") if l.split("\t")[1] == "reading" and abs(float(l.rstrip("\n").split("\t")[3]) - 1) < .01]; O = np.zeros(len(V))
    for s in seg:
        x = np.load(f"{W}/k/{N[int(rng.integers(len(N)))]}.npy").astype(float); m = int(len(x) * 16000 / 44100); X = np.fft.rfft(x)[:m // 2 + 1]; x = np.fft.irfft(X, m); n = int((max(s["length"], .3) + .08) * 16000); cs = np.r_[0, np.cumsum(x * x)]; E = (cs[n:] - cs[:-n])[::160]; a = int(rng.choice(np.flatnonzero(E > np.quantile(E, .7)))) * 160; w = np.hanning(640); y = x[a:a + n].copy(); y[:320] *= w[:320]; y[-320:] *= w[320:]; i = max(0, int((s["start"] - .03) * 16000)); O[i:i + n] += y[:len(O) - i] / y.std()
    A, B = np.abs(np.fft.rfft(V)) ** 2, np.abs(np.fft.rfft(O)) ** 2; q = np.ones(4001) / 4001; return np.fft.irfft(np.fft.rfft(O) * np.sqrt(np.convolve(A, q, "same") / (np.convolve(B, q, "same") + 1e-9)), len(V))
