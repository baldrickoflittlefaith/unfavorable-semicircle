"""lead_check.py : check by the lead, own code, from the videos' sound. Is the name FindInBlueprintManager, one letter every second value with a constant between, in the sounds?
Sounds: those drawn by seed 11 for analysis/sn-clock/lead_check.txt and lead_check_rate.txt, before this name was known: the 8 of BELT whose values resemble the one two places later, and the 12 windows of RATE.
The letters are joined with a constant by straight lines at the stated clock, filtered as the sound is (300 Hz upwards), and laid on every place of the sound. Score: the best likeness. The same for 2,000 other orders of the 22 letters, each at its own best place.
Said beforehand: a sound counts if the name leads all 2,000 orders and has 0.8 or more. PASS if at least 5 of 8 in BELT and 6 of 12 in RATE count (the first program: 138 of 187). Backwards: none."""
import subprocess, glob, numpy as np
from scipy.signal import butter, sosfiltfilt
sr = 44100; f = butter(3, 300, "high", fs=sr, output="sos"); g = np.random.default_rng(11); NM = np.frombuffer(b"FindInBlueprintManager", "u1").astype(float)
S = []
for l in open("analysis/sn-clock/lead_check.txt"):
    if l.startswith("file") and ("rows of 2 " in l or ", 2 (" in l or "rows of 4 " in l): p = l.split(); S.append((p[1], float(p[2]), float(p[4]), float(l.split("stated ")[1].split(",")[0])))
n8 = len(S)
for l in open("analysis/sn-clock/lead_check_rate.txt"):
    if l.startswith("file  "): p = l.split(); S.append((p[1], float(p[2]), float(p[4]), float(l.split("stated ")[1].split(",")[0])))
def load(k, t, n):
    v = glob.glob(f"stabilitory-newing-BELT/*BELT {k[2:-1]}.mp4")[0] if k.startswith("BE") else "one-offs/stabilitory-newing/RATE.webm"; a = max(t-.05, 0)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(n+.1), "-i", v, "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2)[:, "LR".find(k[-1])].astype(float); return x
for i, (k, t, n, r) in enumerate(S):
    x = sosfiltfilt(f, load(k, t, n)); m = int(44*sr/r); q = np.arange(-600, m+600)*r/sr
    M = np.stack([np.interp(q, np.arange(-1, 46), np.r_[0, np.eye(22)[j].repeat(2)*np.tile([1, 0], 22), 0, 0][:47]) for j in range(22)]); M = sosfiltfilt(f, M, axis=1)[:, 600:-600]; w = M.shape[1]
    X = np.lib.stride_tricks.sliding_window_view(x, w); C = np.stack([np.correlate(x, M[j], "valid") for j in range(22)]); u = np.sqrt((X*X).sum(1)); Q = M@M.T
    def best(o):          # orders o x 22 -> best likeness over places
        E = np.sqrt(np.einsum("ij,jk,ik->i", o, Q, o)); return np.concatenate([(o[a:a+100]@C/u/E[a:a+100, None]).max(1) for a in range(0, len(o), 100)])
    a = best(NM[None])[0]; b = best(NM[None, ::-1])[0]; o = np.array([g.permutation(NM) for _ in range(2000)]); z = best(o).max(); good = a >= .8 and a > z; print(f"{k} {t:7.2f} s {r:8.1f}/s | name {a:.3f} | best of 2,000 orders {z:.3f} | backwards {b:.3f} | {'yes' if good else 'no'}", flush=True)
