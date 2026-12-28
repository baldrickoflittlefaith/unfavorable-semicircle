"""pieces.py OUT.npz BROAD.npy BRILL.f32 SLIMDIR HARVEST.i16 HARVESTCLEAN.npy NOISE.pkl BELT20.mp4 BRINE5.mp4 BRINE4.mp4 LOCUS9.webm
Cuts the pieces of 4,096 values that seek.py lays on the files. Run from the project folder."""
import sys, pickle, subprocess, numpy as np
a = sys.argv[1:]; N = 4096; P = []; M = []
def add(snd, fmt, val, ph, x):
    x = np.asarray(x, "f4")
    if len(x) == N and np.isfinite(x).all() and x.std() > 1e-3*max(1e-9, np.abs(x).max()): P.append(x.copy()); M.append((snd, fmt, int(val), ph))
def at(y, s):      # cubic between samples
    h = np.floor(s).astype(np.int64); q = s-h; f = lambda k: np.asarray(y[np.clip(h+k, 0, len(y)-1)], "f8"); A, B, C, D = f(-1), f(0), f(1), f(2); return B+.5*q*(C-A+q*(2*A-5*B+4*C-D+q*(3*(B-C)+D-A)))
def audio(f, sr, ch, t0=0, t=None):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t0)]+(["-t", str(t)] if t else [])+["-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout; r = np.frombuffer(r, "<f4").reshape(-1, 2); return r[:, 0]-.594*r[:, 1] if ch == "brine" else r[:, ch]
def cutall(snd, fmt, y, sr, rate, times, starts):
    for t in times:
        for q in range(starts):
            s = (t+(q/starts+np.arange(N))/rate)*sr
            if s[-1] < len(y)-3: add(snd, fmt, round(t*rate), q, at(y, s))
b = np.load(a[1], mmap_mode="r"); cutall("BROAD", "u8", b, 44100, 4419.19, list(np.arange(5., 3195, 20))+[3197.03, 3196.1], 2)
r = np.memmap(a[2], "<f4", "r").reshape(-1, 2)[:, 1]; T = np.arange(1., 1212, 20)
cutall("BRILL49999-2400", "u8", r, 48000, 2400., list(T)+[111., 112.5, 114.], 2); cutall("BRILL49999-5000", "u8", r, 48000, 5000., T, 2); cutall("BRILL49999-2500", "u8", r, 48000, 2500., T, 2)
for k in (0, 1):
    v = np.load(f"{a[3]}/SLIM{k}.npy")
    for i in range(2000, len(v)-N, 10000): add(f"SLIM{k}", "vox", i, 0, v[i:i+N])
h = np.memmap(a[4], "<i2", "r")
for i in range(100000, len(h)-N, 2000000): add("HARVEST", "vox", i, 0, h[i:i+N])
c = np.load(a[5], mmap_mode="r").reshape(-1)
for i in range(1000, len(c)-N, 50000): add("HARVEST-clean", "vox", i, 0, c[i:i+N])
KNOWN = {"0ab8597b": None, "8f9439bb": ["u8"], "d66ea459": ["s8"], "fa8ce465": ["alaw"], "d23dbbbe": ["s16a", "s16b"], "ff765913": ["s16a", "s16b"], "caf5ccfe": ["u8"], "d7eb3980": ["alaw"], "06c77a84": ["alaw"], "a77b5c54": ["ulaw"], "425f50ca": ["ulaw"], "58d1586a": ["vox"]}
d = pickle.load(open(a[6], "rb"))
for k, w in d.items():
    if 15 not in w["seasons"]: continue
    if k[:8] in ("f47ccf3f", "5e1085c4"): continue      # GSM: see gsm_clips.py
    x = np.asarray(w["a"], "f4"); x = x.reshape(len(x), -1); first = min(w["ids"])[1]; f = KNOWN.get(k[:8], ["u8", "s8", "alaw", "ulaw", "s16a", "s16b", "vox"])
    if f is None: 
        X = np.fft.rfft(x[:42000], axis=0); X[np.fft.rfftfreq(42000, 1/44100) >= 2500] = 0; x = np.fft.irfft(X, 42000, axis=0)
        for q in range(9):
            t = 1600+q+8.82*np.arange(4300); y = np.stack([at(x[:, c], t) for c in (0, 1)], 1).reshape(-1)
            for i in (0, 2000, 4000): add("S15-"+first, "u8", i, q, y[i:i+N])
        continue
    y = x[1600:].reshape(-1) if k[:8] == "8f9439bb" else x[1600:, 0]; on = np.flatnonzero(np.abs(y) > .02); e = on[-1] if len(on) else 0; st = max(2048, (e-N)//5) if e > N else 0
    for i in (range(0, e-N+1, st) if st else [0]):
        for g in f: add("S15-"+first, g, i, 0, y[i:i+N])
y = audio(a[7], 48000, 0, 270, 9)
cutall("BELT20", "s8", y, 48000, 68/.0052625, [4.46, 4.6, 4.75, 4.86], 4)
for f, n, T in ((a[8], "BRINE5", (100, 103)), (a[9], "BRINE4", (10, 13, 100))): cutall(n, "u8", audio(f, 48000, "brine"), 48000, 5000., T, 4)
y = audio(a[10], 2880, 0, 2000, 60)
for q in range(16): add("LOCUS9", "alawtop", 0, q, y[q::16][:N])
np.savez(a[0], P=np.stack(P), M=np.array([f"{s}\t{f}\t{v}\t{q}" for s, f, v, q in M])); from collections import Counter; print(len(P), Counter((m[0], m[1]) for m in M))
