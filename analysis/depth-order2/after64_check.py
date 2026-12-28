"""64 > 38 looked at again, another way: raw BRINE 3 cleaned here over 20 s round the place, 64 fitted for level only, then each sound's start slid freely +-10 ms.
python -B after64_check.py "BRINE 3 file" SIDES.npz S.npy"""
import sys, pathlib, subprocess, numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent/"depth-elsewhere")); from clean_brine import st, ist, rest
R = 22050; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", "121", "-t", "22", "-i", sys.argv[1], "-map", "0:a:0", "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).T.astype(float)
A, B = st(x[0]), st(x[1]); e, _ = rest(A, B); y = resample_poly(ist(e, x.shape[1]), 2, 1); z = np.load(sys.argv[2]); C = (z["L"].astype(float) + z["R"])/2; so = butter(3, [40, 1200], "band", fs=44100, output="sos"); yl = sosfiltfilt(so, y); CL = sosfiltfilt(so, np.pad(C, ((0, 0), (6000, 6000))), axis=1)[:, 6000:-6000]
c = CL[63, 3000:96000]; r = [float(yl[p+3000:p+96000]@c/np.linalg.norm(yl[p+3000:p+96000])/np.linalg.norm(c)) for p in range(465000, 469500)]; p = 465000 + int(np.argmax(r)); u = yl[p+3000:p+96000]; g = u@c/(u@u); print(f"64 at {121+p/44100:.4f} s, score {max(r):.3f}")
env = np.sqrt(np.convolve((sosfiltfilt(butter(2, [40, 200], "band", fs=44100, output="sos"), y)*g)**2, np.ones(441)/441, "same")); q = p + 101529; print("loudness (40-200 Hz) every 10 ms from 60 ms before the next cut's start:", env[q-2646:q+6200:441].round().astype(int).tolist())
print("the unfaded part only (from 23 ms after the start), like against like, sliding +-10 ms:")
for L in (900, 1300, 1700, 2100):
    o = []
    for j in range(100):
        k = CL[j, 1024:1024+L]; s = [float(yl[q+d+1024:q+d+1024+L]@k/np.linalg.norm(yl[q+d+1024:q+d+1024+L])/np.linalg.norm(k)) for d in range(-441, 442, 3)]; i = int(np.argmax(s)); o.append((s[147], s[i], (i-147)*3, float(np.linalg.norm(k)/np.linalg.norm(yl[q+1024:q+1024+L])/g), j+1))
    o.sort(reverse=True); print(f"  {1000*L/44100:.0f} ms, on the grid: " + ", ".join(f"{a[4]}: {a[0]:.3f} (best {a[1]:.3f} at {a[2]:+d} samples, level x{a[3]:.2f})" for a in o[:4]))
S = np.load(sys.argv[3]); print("in the frozen score, 38 is next number", int((S[63] >= S[63, 37]).sum()), "for 64, and 64 is previous number", int((S[:, 37] >= S[63, 37]).sum()), "for 38")
