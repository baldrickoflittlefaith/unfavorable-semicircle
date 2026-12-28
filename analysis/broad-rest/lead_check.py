"""lead_check.py FOLDER VIDEO : check by the lead, own code. How much of BROAD plays one of the four files, if only the sound from 540 to 2,050 Hz is compared?
120 places of 3 s, drawn by seed 24 over the whole soundtrack. In each, the first and the last 1.5 s are laid separately on every place of the four files (bytes joined by straight lines at 4,419.19 a second).
A place counts if both halves choose the same file and places 1.5 s apart to within 3 ms, a coincidence that luck gives in about one case of 1,000,000. Control: the four files reversed, same rule.
Said beforehand: PASS if 55 to 75% count (the first program: 64.8% of the time) and none reversed. Places in sound that changes file inside the 3 s are lost, so the share may lie somewhat lower."""
import subprocess, sys, csv, numpy as np
from collections import Counter
from scipy.signal import butter, sosfiltfilt
from scipy.fft import rfft, irfft, next_fast_len
sr = 11025; R = 4419.19; f = butter(6, [540, 2050], "band", fs=sr, output="sos"); g = np.random.default_rng(24)
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float); x = sosfiltfilt(f, x); print("seconds", round(len(x)/sr, 1))
N = [k for k, _ in Counter(r[3] for r in csv.reader(open("analysis/broad-program/cover.tsv"), delimiter="\t") if r and r[0][0].isdigit()).most_common(4)]; print(N); w = int(1.5*sr)
def ref(b): c = b.astype(float)-128; y = sosfiltfilt(f, np.interp(np.arange(int(len(c)*sr/R))*R/sr, np.arange(len(c)), c)); return y
REF = []
for n in N:
    b = np.fromfile(f"{sys.argv[1]}/{n}", "u1")
    for d, c in (("forwards", b), ("reversed", b[::-1])):
        y = ref(c); m = next_fast_len(len(y)+w, real=True); s = np.r_[0, np.cumsum(y*y)]; REF.append((n, d, m, rfft(y, m).astype("c8"), np.sqrt(np.maximum(s[w:]-s[:-w], 1e-3*w)).astype("f4")))
def best(a, d):
    r = (-1, None, 0); a = a/np.linalg.norm(a)
    for n, e, m, F, u in REF:
        if e == d: c = irfft(F*np.conj(rfft(a, m)).astype("c8"), m)[:len(u)]/u; k = int(np.abs(c).argmax()); r = max(r, (float(abs(c[k])), n, k))
    return r
T = np.sort(g.uniform(0, len(x)/sr-3, 120)); H = {"forwards": 0, "reversed": 0}; W = Counter()
for t in T:
    i = int(t*sr)
    for d in H:
        p, q = best(x[i:i+w], d), best(x[i+w:i+2*w], d); ok = p[1] == q[1] and abs(q[2]-p[2]-w) <= 33; H[d] += ok
        if ok: W[(d, p[1])] += 1
        if d == "forwards": print(f"{int(t//60)}:{t%60:05.2f} {p[0]:.2f} {q[0]:.2f} {'yes '+p[1] if ok else 'no'}", flush=True)
print("count", {d: f"{v} of 120" for d, v in H.items()}, dict(W))
