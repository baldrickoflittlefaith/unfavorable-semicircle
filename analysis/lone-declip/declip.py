"""The overload of LONE partly undone. Used by gate.py, planted.py and passage.py.
Model: file = coders(LIMIT * cut(u + 2.27 sin(1,294 Hz))), cut = nothing beyond -1 and 1. Wanted: the simplest u, with pitches from LOW to TOP only, that gives the file."""
import sys, subprocess, numpy as np
from scipy.optimize import minimize
from scipy.signal import hilbert, butter, sosfiltfilt
sys.path.insert(0, "analysis/lone-page"); from measure import dec, bp, ncc, level, db, O, R, TONE
A = 2.27                                                       # tone times gain, in limits (../lone-page, G2)
def tone(n, phase, f=TONE, a=A): return a * np.sin(2 * np.pi * (f * np.arange(n) / R + phase))
def phase_of(x, a, b):                                         # phase of the tone (as a sine, counted from the first sample of x), from a to b seconds
    i = np.arange(int(a * R), int(b * R)); return float(np.angle((x[i] * np.hanning(len(i)) * np.exp(-2j * np.pi * TONE * i / R)).sum()) / 2 / np.pi + .25) % 1
def less_tone(y, ph): i = np.arange(len(y)); c = np.exp(-2j * np.pi * TONE * i / R); return y - np.real(2 * (y * c).mean() / c)
def smooth(p, k): return np.convolve(np.pad(p, k, mode="edge"), np.hanning(2 * k + 1) / k, "valid")
FROZEN = dict(limit=.45, height=.4, bend=800, fall=3, err=.2)  # chosen on the opening handshake only, 75 settings tried (CHECKS.txt)
def coders(x, folder):                                         # as an MP3 of 128 kbit/s, then as Vorbis near 75 kbit/s
    ff = ["ffmpeg", "-nostdin", "-v", "error", "-y"]; raw = ["-f", "f32le", "-ar", str(R), "-ac", "1"]; a, b = f"{folder}/c.mp3", f"{folder}/c.ogg"; run = lambda q, i=None: subprocess.run(q, input=i, capture_output=True, check=True).stdout
    run([f for f in ff if f != "-nostdin"] + raw + ["-i", "-", "-c:a", "libmp3lame", "-b:a", "128k", a], x.astype("<f4").tobytes()); run(ff + ["-i", a, "-c:a", "libvorbis", "-b:a", "75k", b]); z = np.frombuffer(run(ff + ["-i", b] + raw + ["-"]), "<f4").astype(float); return np.pad(z, (0, max(0, len(x) - len(z))))[:len(x)]
def noise(n, rng, height=3.3): z = bp(rng.normal(size=n + R), 200, 1600)[:n]; return height * z / z.std()   # LONE's kind of noise, in limits (../lone-page/patches.py)
def undo(y, t, limit=.45, height=3., rounds=1, width=15., low=5, top=4000, steps=300, second=True, treble=2000, err=.11, floor=1e-3, bend=400, fall=2., notch=8., pitch=TONE, power=None):
    """y the file, t the tone, both of one length. The pull towards simplicity: every pitch costs its power over an expected power P. P at first falls with pitch above `bend` Hz (whole sound `height` limits high) and is nothing within `notch` Hz of the tone, which u may not cancel; or is given as `power` (pitches, power per Hz); then, `rounds` - 1 times,
    the power found itself, smoothed over `width` Hz: strong pitches become cheap, weak ones dear. First a fit that cannot get stuck, then (second) the fit to the true model, in which the file's errors are `err` limits and grow above `treble` Hz."""
    n = len(y); y = y / limit; f = np.fft.rfftfreq(n, 1 / R); b = (f >= low) & (f <= top); m = b.sum(); P = 1 / (1 + (f[b] / bend) ** fall); P = P * height ** 2 / P.sum() if power is None else np.maximum(np.interp(f[b], *power), 1e-12) * R / n; no = abs(f[b] - pitch) < notch; P[no] *= 1e-6; W = 1 / (1 + (f / treble) ** 2); u = None; z = np.zeros(2 * m)
    def wave(z, s): U = np.zeros(len(f), complex); U[b] = (z[:m] + 1j * z[m:]) * s; return np.fft.irfft(U, n) * n / 2 ** .5
    def back(g, s): G = np.fft.rfft(g)[b] * 2 ** .5 * s; return np.r_[G.real, G.imag]
    def easy(z, s): v = wave(z, s) + t; c = np.clip(v, -1, 1); return ((c * v - c * c / 2 - np.clip(y, -1, 1) * v).sum() / err + z @ z / 2, back(c - np.clip(y, -1, 1), s) / err + z)
    def true(z, s): v = wave(z, s) + t; e = np.clip(v, -1, 1) - y; e2 = np.fft.irfft(np.fft.rfft(e) * W, n); return (e @ e2 / 2 / err ** 2 + z @ z / 2, back(e2 * (abs(v) < 1), s) / err ** 2 + z)
    for r in range(rounds):
        s = np.sqrt(P); fit = lambda F, z: minimize(F, z, args=(s,), jac=True, method="L-BFGS-B", options=dict(maxiter=steps, maxfun=2 * steps, maxcor=20)).x
        if r == 0: z = fit(easy, z)
        if second: z = fit(true, z)
        elif r: z = fit(easy, z)
        u = wave(z, s); p = smooth((z[:m] ** 2 + z[m:] ** 2) * P, max(2, int(width * n / R))); new = np.maximum(p, floor * p.max()); new[no] *= 1e-6; z = np.r_[z[:m] * s, z[m:] * s] / np.tile(np.sqrt(new), 2); P = new
    return u
# the buzz rule of ../lone-page/patches.py, unchanged
LP = butter(3, 450, fs=R, output="sos"); D = 9
def env(x): return sosfiltfilt(LP, np.abs(hilbert(bp(x, 1800, 3500))))[::D]
def comb(e, t):                                                # best likeness of the loudness curve with itself, 70 to 400 times a second, 0.2 s from t
    q = R / D; p = e[int(t * q):int((t + .2) * q)]; p = p - p.mean(); f = np.fft.rfft(p, 4096); a = np.fft.irfft(np.abs(f) ** 2)[:len(p)]; a = a / a[0] * len(p) / (len(p) - np.arange(len(p))); return float(a[int(q / 400):int(q / 70) + 1].max())
