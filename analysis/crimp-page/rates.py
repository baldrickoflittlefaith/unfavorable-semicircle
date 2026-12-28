"""How many values a second do HULL and BROAD play?   python3 rates.py HULL.webm BROAD0.webm   (ffmpeg, numpy, matplotlib)
A list of held values can change only at the ticks of one clock. So the square of the change from sample to sample, a list of moments of change,
has a steady tone at the rate. Its spectrum is taken from 300 to 7,000 Hz and divided by the middle of its surroundings (300 Hz wide).
The rate is not given to the program. Same idea as lead_check.py in analysis/resting-low/, here at the files' own 44,100 samples a second.
Control: the same stretch with its spectrum's phases drawn at random (same strength at every pitch, no clock)."""
import subprocess, sys, numpy as np
FS = 44100
def load(p, a, d): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-t", str(d), "-i", p, "-af", "pan=mono|c0=c0", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
def spectrum(y):
    q = np.diff(y) ** 2; q = np.minimum(q, np.percentile(q, 99)); q -= q.mean(); S = np.abs(np.fft.rfft(q * np.hanning(len(q)))); f = np.fft.rfftfreq(len(q), 1 / FS)
    w = (f > 300) & (f < 7000); f, S = f[w], S[w]; k = int(300 / (f[1] - f[0])); g = range(0, len(S), k // 4); return f, S / np.interp(f, f[::k // 4], [np.median(S[max(0, i - k // 2): i + k // 2]) for i in g])
def top(f, r, n=4):
    out = []
    for i in np.argsort(-r):
        if all(abs(f[i] - u) > 3 for u, _ in out): out.append((round(float(f[i]), 2), round(float(r[i]), 1)))
        if len(out) == n: return out
def mixed(y, seed=1): F = np.fft.rfft(y); return np.clip(np.fft.irfft(np.abs(F) * np.exp(2j * np.pi * np.random.default_rng(seed).random(len(F))), len(y)), -1, None)
if __name__ == "__main__":
    for name, p, want, places in (("HULL", sys.argv[1], 1829.76, ((0.2, 11.8), (12, 4), (16.2, 4))), ("BROAD", sys.argv[2], 4419.2, ((95, 30), (449, 30), (617, 30), (697, 30), (1584, 30), (1900, 30), (2962, 30)))):
        for a, d in places:
            y = load(p, a, d); f, r = spectrum(y); z = np.abs(f - want) < .5; n = 1 + np.flatnonzero(-np.sort(-r) == r[z].max())[0]; fc, c = spectrum(mixed(y))
            print(f"{name} {a} s, {d} s long: strongest (Hz, times the surroundings) {top(f, r)} | near {want}: {r[z].max():.1f} at {f[z][r[z].argmax()]:.2f} | control: strongest {c.max():.1f}")
