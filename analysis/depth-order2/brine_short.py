"""Does BRINE hold more of DEPTH's recording than the known stretches? Right minus what the left predicts, with the prediction refitted over short stretches, then every sound slid over it.
python -B brine_short.py SIDES.npz BRINE*.webm     whole sounds (2.2 s) and loudest 0.8 s; forwards, and backwards as the control; 40 to 1,700 Hz, evened out by the file's own spectrum"""
import sys, pathlib, subprocess, numpy as np
from scipy.signal import resample_poly; from scipy.fft import rfft, irfft
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent/"depth-elsewhere")); from clean_brine import st, ist, rest
z = np.load(sys.argv[1]); C = resample_poly((z["L"].astype(float) + z["R"])[:, 1100:-1100]/2, 1, 10, axis=1); r = 4410; NF = 1 << 20
def pieces(c): i = int(np.argmax(np.convolve(c**2, np.ones(3528), "valid"))); return c, c[i:i+3528], i
allb = []
KN = {"BRINE 0": [(33.6, 35.7), (105.0, 107.0), (134.4, 137.4)], "BRINE 2": [(104.4, 110.3)], "BRINE 3": [(130.4, 134.2)], "BRINE 7": [(83.7, 89.6)], "BRINE 8": [(98.4, 105.7)], "BRINE 9": [(174.3, 177.8)], "BRINE 14": [(98.4, 105.7)]}
for f in sys.argv[2:]:
    nm = pathlib.Path(f).stem; nm = nm[:nm.index("-")]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", "22050", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).T.astype(float); n = x.shape[1]; A, B = st(x[0]), st(x[1])
    for sec in (10, 20, 40, 0):
        k = len(A) if not sec else int(sec*22050/1024); E = np.zeros_like(B)
        for a in range(0, len(A), k): b = min(len(A), a+k); a0 = max(0, b-k); e, _ = rest(A[a0:b], B[a0:b]); E[a:b] = e[a-a0:]
        y = resample_poly(ist(E, n), 1, 5); assert len(y) + 10000 < NF; F = np.fft.rfft(y, NF); fr = np.fft.rfftfreq(NF, 1/r); m = int(NF/r); P = np.convolve(np.minimum(np.abs(F)**2, 1e30), np.ones(4*m)/(4*m), "same")
        Y = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y, 4096)[::2048]*np.hanning(4096)))**2; P = np.interp(fr, np.fft.rfftfreq(4096, 1/r), np.median(Y, 0)) + 1e-12
        H = ((fr > 40) & (fr < 1700))/np.sqrt(P); H2 = np.interp(np.fft.rfftfreq(1 << 15, 1/r), fr, H); yw = np.fft.irfft(F*H, NF)[:len(y)]; cs = np.r_[0, np.cumsum(yw**2)]; Fw = rfft(yw.astype(np.float32), NF); top = {0: [], 1: []}
        for j in range(100):
            for back in (0, 1):
                c = C[j][::-1] if back else C[j]; c = np.fft.irfft(np.fft.rfft(c, 1 << 15)*H2, 1 << 15)[:C.shape[1]]; whole, part, i = pieces(c)
                for kind, q in enumerate((whole, part)):
                    s = irfft(Fw*np.conj(rfft(q.astype(np.float32), NF)), NF)[:len(y)-len(q)]/np.sqrt((cs[len(q):-1] - cs[:-len(q)-1] + 1e-9)*(q@q)); s = s.copy()
                    ts = (np.arange(len(s)) - (i if kind else 0) - 110)/r; kn = np.zeros(len(s), bool)
                    for a, b in KN.get(nm, []): kn |= (ts > a - 2.3) & (ts < b)
                    for w_, u in ((1, kn), (0, ~kn)):
                        if u.any(): p = int(np.where(u, s, -1).argmax()); top[back].append((float(s[p]), kind, j+1, round(float(ts[p]), 2), bool(w_)))
        for kind in (0, 1):
            fw = sorted((t for t in top[0] if t[1] == kind), reverse=True); bk = max(t[0] for t in top[1] if t[1] == kind and not t[4]); new = [t for t in fw if not t[4]]
            allb.append((bk, kind)); print(f"{nm:9s} {'whole file' if not sec else str(sec)+' s'} {'loudest 0.8 s' if kind else 'whole sound'}: known places {[(t[2], t[3], round(t[0], 2)) for t in fw if t[4]][:4]} | elsewhere {[(t[2], t[3], round(t[0], 3)) for t in new[:3]]} | backwards, elsewhere {bk:.3f}", flush=True)
for kind in (0, 1): print("largest backwards score in any file,", ("whole sound", "loudest 0.8 s")[kind], round(max(b for b, k in allb if k == kind), 3))
