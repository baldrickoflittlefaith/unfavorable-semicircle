"""Part 2, controls C2 and C3 of CHECKS.txt.   python -B controls.py OUTFOLDER > controls.txt     (needs OUTFOLDER/bounds.json of judge.py)"""
import sys, json, numpy as np
from search import *
W = sys.argv[1]; l = lib(W); T = template(); B = json.load(open(W + "/bounds.json")); rng = np.random.default_rng(21); q = np.loadtxt(D / "wave.tsv", skiprows=1)[:45]; full = q[:, 1] * np.exp(1j * q[:, 2])
def play(rate, sec, back=False): t = np.arange(int(sec * SR)) / SR; k = np.arange(1, 46); k = k[k * rate < 20000]; y = sum(np.real(full[i - 1] * np.exp(2j * np.pi * i * rate * t)) for i in k); return (y[::-1] if back else y) / y.std()
def ff(x, *o, fmt="ogg"):
    e = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ch_layout", "mono", "-i", "-", *o, "-f", fmt, "-"], input=x.astype("<f4").tobytes(), capture_output=True).stdout
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "-", "-ar", str(SR), "-f", "f32le", "-"], input=e, capture_output=True).stdout, "<f4")
def found(x, rate, d=0, off=False):             # three windows of one length at the planted rate
    y = Tally(); scan(l, T, [(0, x[None])], y); o = []
    for N in SIZES:
        t = y.top[N, d]; w, s, _ = B["%d_%d" % (N, d)]; u = t[abs(t[:, 4] / rate - 1) < .005] if len(t) else t; o.append((N, len(u), round(float(u[:, 2].max()), 3) if len(u) else 0, round(float(np.median(u[:, 2])), 3) if len(u) else 0, len(set(u[(u[:, 2] >= w) & (u[:, 5] >= s), 0]) if len(u) else ()), len(set(u[u[:, 2] >= w, 0]) if len(u) else ())))
    return (any(a[4] >= 3 for a in o), any(a[5] >= 3 for a in o)), o
print("C3. the wave alone, 6 s; for each window length: windows at the rate, best W, middle W, passing by rule A, by rule B"); VOR = ("-c:a", "libvorbis", "-b:a", "96k")
for r in (60, 401, 900, 1500):
    for n, o, f in (("Vorbis 96", VOR, "ogg"), ("AAC 96", ("-c:a", "aac", "-b:a", "96k"), "adts"), ("MP3 96", ("-c:a", "libmp3lame", "-b:a", "96k"), "mp3"), ("Opus 64", ("-c:a", "libopus", "-b:a", "64k"), "ogg"), ("high-pass 100", ("-af", "highpass=f=100", *VOR), "ogg"), ("high-pass 400", ("-af", "highpass=f=400", *VOR), "ogg"), ("low-pass 5000", ("-af", "lowpass=f=5000", *VOR), "ogg"), ("low-pass 1500", ("-af", "lowpass=f=1500", *VOR), "ogg")):
        print("  rate %5d %-14s" % (r, n), *found(ff(play(r, 6) * .2, *o, fmt=f), r))
    print("  rate %5d backwards     " % r, *found(ff(play(r, 6, True) * .2, *VOR), r, 1))
S = [a for a in (q.rstrip("\n").split("\t") for q in open(P / "analysis/side-difference/list.tsv", encoding="utf-8")) if float(a[1]) > 60 and "RECOVER" not in a[4]]; pick = [S[i] for i in rng.permutation(len(S))[:12]]; DB = (0, -6, -12, -18, -24, -30, -36, -40); R = (60, 150, 401, 900, 1500); H = np.zeros((2, len(R), len(DB)), int); base = []
print("\nC2. laid for 3 s under 12 soundtracks:")
for a in pick:
    t = rng.uniform(5, min(float(a[1]) - 20, 3000)); x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "%.3f" % t, "-i", str(P / a[4]), "-map", "0:a:0", "-ar", str(SR), "-t", "12", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout, "<f4").reshape(-1, channels(P / a[4]))[:, 0]
    s = rng.integers(0, max(1, len(x) - 3 * SR)); g = max(x[s:s + 3 * SR].std(), 1e-3); row = []
    for i, r in enumerate(R):
        e = 0
        for j, db in enumerate(DB):
            y = x.copy(); z = play(r, 3)[:len(y) - s]; y[s:s + len(z)] += z * g * 10 ** (db / 20); m = abs(y).max(); y = y / m * .9 if m > .9 else y; h = found(ff(y, *VOR), r)[0]; H[:, i, j] += h; e += h[1]
        row.append(e)
    base.append(found(ff(x, *VOR), 401)[0][1]); print("  ", a[4].split("/")[-1][:30], "at %.0f s, steps found of %d at each rate: %s" % (t, len(DB), row))
print("found of 12 at strengths", DB); [print("  rate %5d by rule A" % r, H[0, i].tolist(), "by rule B", H[1, i].tolist()) for i, r in enumerate(R)]; print("   without the wave, false finds at 401:", sum(base))
