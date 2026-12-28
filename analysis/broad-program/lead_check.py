"""lead_check.py VIDEO FOLDER : check by the lead, own code, from the video's sound itself. The bytes of a Silverlight file, joined by straight lines at 4,419.19 a second, are laid on BROAD at the place given in cover.tsv.
30 windows of one second, drawn by seed 11 from the rows of cover.tsv of 5 s or more, each row weighted by its length. Shift allowed: 6 ms either way. Compared after a filter 60 to 1,800 Hz, both sides added.
Controls for each window, with the same freedom: 40 other places of the same file, 40 places of the file reversed.
Said beforehand: PASS if in 27 of 30 the given place is at least three times the best of its 80 controls. Digest: the last file's signature is not repeated here."""
import subprocess, sys, csv, numpy as np
import os; from scipy.signal import butter, sosfiltfilt
sr = 11025; R = 4419.19; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
f = butter(4, [60, 1800], "band", fs=sr, output="sos"); x = sosfiltfilt(f, x); g = np.random.default_rng(11)
L = [r for r in csv.reader(open("analysis/broad-program/cover.tsv"), delimiter="\t") if r and r[0][0].isdigit() and float(r[1])-float(r[0]) >= 5]; w = np.array([float(r[1])-float(r[0]) for r in L]); print("rows of 5 s or more:", len(L), "together", round(w.sum()), "s"); F = {}; ok = 0; sg = []
def lay(b, p, n):          # n samples of the bytes from place p on, with 200 samples of margin before and after
    t = p+(np.arange(-300, n+300))*R/sr; o = max(int(t[0])-2, 0); c = b[o:int(t[-1])+3]; return sosfiltfilt(f, np.interp(t-o, np.arange(len(c)), c))[100:-100]
def like(y, a, m=66):      # best likeness with a shift of 6 ms
    n = len(a); return max((np.dot(a, y[200+k:200+k+n])/np.linalg.norm(a)/np.linalg.norm(y[200+k:200+k+n]) for k in range(-m, m+1)), key=abs)
for i in np.sort(g.choice(len(L), 30, p=w/w.sum())):
    r = L[i]; t = float(r[0])+g.random()*(w[i]-1); b = F.setdefault(r[3], np.fromfile(f"{sys.argv[2]}/{r[3]}", "u1").astype(float)-128); p = float(r[4])+(t-float(r[0]))*R; a = x[int(t*sr):int(t*sr)+sr]; v = like(lay(b, p, sr), a)
    C = [abs(like(lay(c, q, sr), a)) for c in (b, b[::-1]) for q in g.uniform(6000, len(b)-12000, 40) if np.ptp(c[int(q):int(q)+4500]) > 0]; good = v > 3*max(C); ok += good; print(f"{int(t//60)}:{t%60:05.2f} {r[3]:32s} byte {p:9.0f} | {v:.3f} | best of {len(C)} controls {max(C):.3f} | {'yes' if good else 'NO'}")
print("passed:", ok, "of 30")
