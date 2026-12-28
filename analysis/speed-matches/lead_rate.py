"""Lead's check of RATE = BROTHER 16 at 1.132 times, without the agent's programs. 40 pieces of 0.5 s, evenly from 5 to 195 s of RATE's left channel, sped up by a factor, are laid by wave over the whole left channel of a BROTHER video (300 to 3,000 Hz). A piece counts when its best likeness is over 0.5.
Rivals: other factors, the pieces backwards, and three other BROTHER videos at the same factor."""
import subprocess, glob, sys, numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve
R = 8000; sos = butter(4, [300, 3000], "band", fs=R, output="sos")
def load(f, rate=R, a=()):
    # reading at rate R * factor and calling it R is a plain speed-up: pitch and time together
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", f"pan=mono|c0=c0,aresample={rate}", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
B = {n: sosfiltfilt(sos, load(glob.glob(f"stabilitory-newing-BROTHER/*BROTHER {n}-*")[0])) for n in (16, 15, 17, 1)}
E = {n: np.concatenate([[0], np.cumsum(v * v)]) for n, v in B.items()}
rate = sys.argv[1]
def run(f, n, back=False):
    x = sosfiltfilt(sos, load(rate, round(R / f))); L = R // 2; r = []; at = []
    for t in np.linspace(5, 195, 40):
        i = int(t / f * R); s = x[i:i + L]; s = s[::-1] if back else s; e = (s * s).sum()
        if e < 1e-6: continue
        q = fftconvolve(B[n], s[::-1], "valid") / np.sqrt(e * np.maximum(E[n][L:] - E[n][:-L], 1e-9)); r.append(q.max()); at.append(q.argmax() / R)
    r = np.array(r); print(f"factor {f:.3f}, BROTHER {n}{', backwards' if back else ''}: {(r > .5).sum()} of {len(r)} pieces, middle likeness {np.median(r):.2f}, best {r.max():.2f}", "| first places", np.round(at[:6], 1) if f == 1.132 and n == 16 and not back else "", flush=True)
for f in (1.0, 1.08, 1.12, 1.128, 1.132, 1.136, 1.143, 1.2, 1 / 1.132): run(f, 16)
run(1.132, 16, True)
for n in (15, 17, 1): run(1.132, n)
