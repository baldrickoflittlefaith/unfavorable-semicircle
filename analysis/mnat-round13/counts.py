"""Tests 1, 2, 4, 5 and 6 of CHECKS.txt: counts, no fitting. From the project folder: nice PY -B analysis/mnat-round13/counts.py > analysis/mnat-round13/counts.txt"""
import glob, os, re, subprocess, numpy as np
A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"
def sh(*a): return subprocess.run(a, capture_output=True, stdin=subprocess.DEVNULL).stdout
print("1. POINT"); full, sent = 256512, 5819 * 44; r = lambda n: int(n ** .5)
print("   5,804 + 15 =", 5804 + 15, "; 5,819 x 44 =", sent, "= 506 x 506:", sent == 506 ** 2, "; largest square in the full list of 256,512:", r(full), "squared =", r(full) ** 2, "; left out:", full - sent)
q = [k for k in range(5000, 5831) if r(44 * k) ** 2 == 44 * k]; print("   clip counts from 5,000 to 5,830 that give a square:", q, "of 831")
print("2. CLEAN, digits as read in analysis/clean-last"); rng = np.random.default_rng(1)
for x in "56":
    for y in "23":
        s = np.array([int(c) for c in "4456" + "684359" + "3456784217674334457" + "87" + x + "0234" + "59" + y + "23"]); d = np.diff(s); k = int((abs(d) == 1).sum())
        p = np.array([(abs(np.diff(rng.permutation(s))) == 1).sum() for _ in range(100000)]); print(f"   open digits {x} and {y}: {len(s)} digits, {k} of {len(d)} neighbours differ by one (up {int((d==1).sum())}, down {int((d==-1).sum())}, equal {int((d==0).sum())}); same digits in random order: mean {p.mean():.1f}, as many or more in {(p>=k).mean():.6f}")
print("4. The note of the writing program, whole files")
for f in sorted(glob.glob(A + "Twitter/♐REVI*") + glob.glob("sources/**/*REVI*", recursive=True) + glob.glob("archive-org/**/*REVI*", recursive=True)) + sorted(glob.glob(A + "Twitter/FMI series/*"))[:3]:
    if os.path.isfile(f):
        b = open(f, "rb").read(); print("  ", os.path.basename(f), len(b), "bytes;", sorted(set(m.decode() for m in re.findall(rb"Lav[fc][0-9.]+", b))) or "no note")
print("5 and 6. BRING and DIAGONAL")
for g in ("BRING", "DIAGONAL"):
    for f in sorted(glob.glob(f"one-offs/second-channel/*{g}-*") + glob.glob(f"archive-org/**/*{g}*.mp4", recursive=True) + glob.glob(os.environ.get("RAR", "none") + f"/*{g}*.mp4")):
        c = sh("ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,channels,sample_rate", "-of", "csv=p=0", f).decode().strip(); n = int(c.split(",")[2]); sr = int(c.split(",")[1])
        x = np.frombuffer(sh("ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"), "<f4").reshape(-1, n); print("  ", os.path.basename(f), c)
        for h in range(n):
            y = x[:, h].astype("f8"); rest = (abs(y[1:-1] - y[:-2]) < .01) & (abs(y[1:-1] - y[2:]) < .01) & (abs(y[1:-1]) > .2); H, e = np.histogram(abs(y[1:-1][rest]), bins=np.arange(.2, 1.12, .02)); o = H.argsort()[::-1][:3]; print("      side", h, "commonest resting heights", [(round(e[i] + .01, 2), round(H[i] / max(1, H.sum()), 2)) for i in o], "| last value over 0.1, 0.02, 0.005, 0.001, 0.0002 at", [round(np.nonzero(abs(y) > t)[0][-1] / sr, 2) for t in (.1, .02, .005, .001, .0002)], "of", round(len(y) / sr, 2))
        if n == 2: print("      left equals right:", round(float(np.corrcoef(x[::7].T)[0, 1]), 5))
