"""The other way round: write out the whole text claimed for CLEAN's right channel, make its wave, and compare it with the video.   python lead_clean.py VIDEO
One character lasts 147 samples (300 a second). Every seventh "testing..." is followed by "no_results" and then the loop, without dots. Nothing is solved for: one volume, one level and one starting place for the whole video. Rival words of equal length are put in place of the claimed ones."""
import subprocess, sys, numpy as np
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
def low(y, top=143): F = np.fft.rfft(y); F[np.fft.rfftfreq(len(y), 1 / 44100) > top] = 0; F[:20] = 0; return np.fft.irfft(F, len(y))
x = low(x); LOOP = "stabilitory...gold..."
def text(a="testing", b="no_results", n=147, first=0, every=7):
    return "".join(LOOP * 96 + "..." + a + "..." + (b if i % every == first else "") for i in range(n))
print("one turn:", len(LOOP * 96 + "...testing..."), "characters; whole text:", len(text()))
def score(t, at=None):
    w = np.repeat(np.frombuffer(t.encode(), np.uint8).astype(float) - 46, 147); y = np.zeros(len(x)); m = min(len(w), len(x) - 147 * 3000); y[:m] = w[:m]; y = low(y)
    if at is None: c = np.fft.irfft(np.fft.rfft(x) * np.conj(np.fft.rfft(y)), len(x)); at = int(np.argmax(c)); at -= len(x) * (at > len(x) // 2)
    y = np.roll(y, at); s = slice(max(at, 0) + 44100, min(at + len(w), 299000 * 147)); a, b = x[s], y[s]; a = a - a.mean(); b = b - b.mean(); g = a @ b / (b @ b); return a @ b / np.sqrt((a @ a) * (b @ b)), at, a - g * b, g, s, b
def best():
    r = [(score(text(first=f))[0], f) for f in range(7)]; print("likeness, by which turn first has no_results:", [(f, round(c, 5)) for c, f in r]); return max(r)[1]
f = best(); c, at, left, g, s, _ = score(text(first=f)); print("claimed text: likeness %.5f over %.1f s, starting at %.3f s" % (c, (s.stop - s.start) / 44100, at / 44100))
T = text(first=f); shuf = LOOP * (len(T) // 21); print("the loop alone, without the breaks: %.5f" % score(shuf, at)[0])
# The way one character smears into its neighbours, learned from the loop alone (200 characters or more from any break), then each word is put to the test at the breaks
t0 = min(range(-60, 61), key=lambda d: -np.corrcoef(x[at + d + 73 + 147 * 5000:][:147 * 4000:147], np.frombuffer(T[5000:9000].encode(), np.uint8))[0, 1]) + at + 73
n = min(len(T), (len(x) - t0) // 147) - 200; first = max(200, -t0 // 147 + 400); q = x[t0 + 147 * first:t0 + 147 * n:147]; K = 60
near = np.zeros(len(T), bool); i = -1
while (i := T.find("testing", i + 1)) >= 0: near[max(0, i - 200):i + 200] = True
def rows(t, at): c = np.frombuffer(t.encode(), np.uint8).astype(float) - 46; return np.stack([c[at + k] for k in range(-K, K + 1)] + [np.ones(len(at))], 1)
P = np.arange(first, n); far = P[~near[first:n]]; A = rows(T, far[::7]); y = x[t0 + 147 * far[::7]]; k = np.arange(-K, K + 1); fits = []
for fc in np.arange(.85, 1.0001, .002):      # the smear of a cut-off at fc x 150 Hz; the loop repeats every 21 characters, so it cannot teach a free shape
    g = fc * np.sinc(fc * k) * np.kaiser(2 * K + 1, 4.); c = np.polyfit(A[:, :-1] @ g, y, 1); fits.append((np.std(y - np.polyval(c, A[:, :-1] @ g)), fc, g * c[0], c[1]))
z, fc, g, c0 = min(fits, key=lambda f: f[0]); h = np.r_[g, c0]; peak = np.polyfit(A[:, :-1] @ (g / g.sum()), y, 1)[0]; print("cut-off %.3f; left over in the plain loop, in steps of one letter: %.2f" % (fc, z / peak))
def test(name, words):
    spots = [i for i in range(first, n - 400) if T.startswith(name, i)]; out = []
    for w in words:
        t = T.replace(name, w); L = np.array([[i + d for d in range(-3, len(name) + 3)] for i in spots]); r = x[t0 + 147 * L] - (rows(t, L.ravel()) @ h).reshape(L.shape); out.append((round(float(np.sqrt(np.mean((r.mean(0) / peak) ** 2))), 2), w))
    print(name, "at", len(spots), "places; left over in steps of one letter:", sorted(out)[:8])
W7 = sorted({w.strip().lower() for w in open("analysis/ramps/data/english-words.txt") if len(w.strip()) == 7 and w.strip().isalpha() and w.strip().isascii()} | {"testing", "results"}); print(len(W7), "words of seven letters")
import random; random.seed(1); test("testing", ["testing", "setting", "vesting", "resting", "tasting", "texting", "vetting", "uesting", "tesuing"] + random.sample(W7, 60))
test("no_results", ["no_results", "mo_results", "on_results", "no results", "no-results", "no_nervous", "no_persist", "my_results", "no_resules"] + ["no_" + w for w in random.sample(W7, 60)])
