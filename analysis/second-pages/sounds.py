"""Small checks on soundtracks of the second channel, for their pages.
Run from the project folder: nice python3 -I analysis/second-pages/sounds.py > analysis/second-pages/sounds.txt
Levels: loudest possible sound = 1. Likeness: correlation, 1 identical, 0 unrelated."""
import glob, subprocess
import numpy as np
D = "one-offs/second-channel/"
def snd(f, r=44100, ss=0, t=None, c=1):
    a = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", f, "-map", "0:a:0", "-ac", str(c), "-ar", str(r), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).reshape(-1, c).astype(float)
def one(v): return next(f for f in sorted(glob.glob(D + "*")) if f.split("/")[-1].lstrip("♐").split(".")[0].split("-")[0] == v)
def slide(a, b, m):                       # b[k] fits a[k + lag]; lag from -m to m
    n = min(len(a), len(b)); a, b = a[:n], b[:n]; A = np.fft.rfft(a - a.mean(), 2 * n); B = np.fft.rfft(b - b.mean(), 2 * n)
    x = np.fft.irfft(A * B.conj()); l = np.arange(-m, m + 1); i = np.abs(x[l]).argmax(); g = l[i]
    p, q = (a[g:], b[:n - g]) if g >= 0 else (a[:n + g], b[-g:])
    return g, np.corrcoef(p, q)[0, 1], p.std() / q.std()

print("1. HOLDOUT and RESET STRANGE YD, 20 seconds at each place, at 44,100 samples a second")
for t in (10, 600, 1500, 2700, 3900, 5000, 5450):
    g, r, k = slide(snd(one("HOLDOUT"), ss=t, t=20)[:, 0], snd(one("RESET_STRANGE_YD"), ss=t, t=20)[:, 0], 22050)
    print(f"   {t:5d} s: RESET is later by {-g} samples ({-g / 44.1:.1f} ms), likeness {r:.3f}, HOLDOUT is {k:.2f} times as loud")

print("2. HOLDOUT: does the sound change on whole seconds? Spectra of 50 ms, change from one to the next, averaged by place in the second")
y = np.concatenate([snd(one("HOLDOUT"), 16000, t, 300)[:4800000, 0] for t in (0, 1500, 3000, 4500)])
w = 800; F = np.log(np.abs(np.fft.rfft(y[:len(y) // w * w].reshape(-1, w) * np.hanning(w), axis=1))[:, 2:200] + .01)
d = np.abs(np.diff(F, axis=0)).mean(1); d = np.r_[0, d]; d = d[:len(d) // 20 * 20].reshape(-1, 20)
print("   change into each twentieth of a second:", d.mean(0).round(3), " seconds:", len(d))
print("   largest change of the second is in twentieth:", np.bincount(d.argmax(1), minlength=20))

print("3. HULL: left minus right, second by second (swing), beside the swing of the left")
y = snd(one("HULL"), c=2)
for i in range(0, len(y), 44100): print(f"   {i // 44100:3d} s  {(y[i:i+44100, 0] - y[i:i+44100, 1]).std():.4f}  {y[i:i+44100, 0].std():.3f}")

print("4. RECOVER: how the left channel repeats, and the tones of the right")
y = snd(one("RECOVER"), c=2); a = y[:, 0] - y[:, 0].mean(); n = len(a); s = np.fft.irfft(np.abs(np.fft.rfft(a, 2 * n)) ** 2)[:n]
e = np.cumsum(a ** 2); norm = np.sqrt(np.maximum(e[::-1] * (e[-1] - np.r_[0, e[:-1]]), 1e-9)); r = s / norm; r[:int(.3 * 44100)] = 0; r[int(5 * 44100):] = 0
i = r.argmax(); print(f"   left: likeness with itself {r[i]:.3f} at {i / 44100:.4f} s; the track is {n / 44100:.3f} s = {n / i:.2f} times that")
for t in np.arange(0, 6.9, .5):
    b = y[int(t * 44100):int((t + .5) * 44100), 1]; f = np.abs(np.fft.rfft((b - b.mean()) * np.hanning(len(b)), 2 ** 18)); print(f"   right {t:.1f} s: average {b.mean():+.3f} swing {b.std():.3f} strongest {f.argmax() * 44100 / 2 ** 18:.1f} Hz")

print("5. Pulses: when the loudness (20 ms steps) is most like itself again, 0.2 to 5 s")
for v in ("LANYARD", "FOLD", "RAPID"):
    y = snd(one(v), 8000, t=52 if v == "RAPID" else None)[:, 0]; y = y - y.mean(); q = np.log(y[:len(y) // 160 * 160].reshape(-1, 160).std(1) + .001)
    s = [np.corrcoef(q[:-l], q[l:])[0, 1] for l in range(10, 250)]; o = np.argsort(s)[::-1][:6]; print("  ", v, " ".join(f"{(k + 10) * .02:.2f} s: {s[k]:.2f}" for k in o))
print("6. Lengths of the sister channel's BELT videos")
for f in sorted(glob.glob("stabilitory-newing-BELT/*"))[:30]:
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()
    if p: print("  ", f.split("/")[-1], p)
