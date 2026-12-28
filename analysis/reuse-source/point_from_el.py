"""point_from_el.py WORK: was POINT's voice made from the earlier public Twitter clips? Uses the lined-up sounds saved by voice.py. See CHECKS.txt, last test."""
import sys, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt
W = sys.argv[1]; R = 44100; bp = butter(6, (90, 1700), "band", fs=R, output="sos")
def aac(x, rate, pad):
    y = np.r_[np.zeros(pad), x, np.zeros(3000)].astype(np.float32); p = W+"/p.m4a"; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", rate, p], input=y.tobytes(), check=True)
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)[pad:pad+len(x)]
out = {k: [] for k in ("P", "copy of T")}
for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789":
    z = np.load(f"{W}/line_{c}.npz"); f = lambda x: sosfiltfilt(bp, x.astype(float)); T = f(z["T"])[2000:-2000]; fit = lambda x: x*(x@T)/(x@x)
    S = {"P": fit(f(z["P"])[2000:-2000]), "copy of T": fit(f(aac(z["T"], "32k", 290))[2000:-2000])}; V = [fit(f(z[k])[2000:-2000]) for k in ("U190", "U94", "B72", "B94")]
    for k in S: out[k].append([((T-S[k])@(T-v))/(T@T) for v in V])
for k, v in out.items(): v = np.array(v); print("%-10s own(T; %s, V) with V = U190, U94, B72, B94:" % (k, k), " ".join("%.2e" % x for x in v.mean(0)), "| above 0 in", (v > 0).sum(0), "of 36 letters")
