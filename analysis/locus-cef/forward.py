"""forward.py DLL FOLDER: second route. The library is turned into sound and excerpts of the videos' own sound are sought in it, over the whole library. See CHECKS.txt. python3 -I -B"""
import sys, subprocess, pathlib, numpy as np, scipy.fft as sf
def alaw(code):                                        # ITU-T G.711, written out for one code
    c = code ^ 0x55; seg = (c >> 4) & 7; q = c & 15; v = (2*q+1) if seg == 0 else (2*q+33) << (seg-1); return v if c & 128 else -v
T = np.array([alaw(c) for c in range(256)], "f4"); R = 360; M = 1 << 20
f = np.fromfile(sys.argv[1], "u1"); N = 2*len(f)
def band(n): q = np.fft.rfftfreq(n, 1/R); return (np.clip((q-10)/4, 0, 1)*np.clip((172-q)/4, 0, 1)).astype("f4")
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True).stdout)
def cut(p, t): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-t", "64", "-i", str(p), "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")
E = []
for n in (3, 1, 15, 12, 8, 0, 13, 4, 9):
    p = next(pathlib.Path(sys.argv[2]).glob(f"♐LOCUS {n}-*.webm")); d = dur(p)
    for k in (1, 3, 5):
        t = d*k/6; x = cut(p, t); x = sf.irfft(sf.rfft(x)*band(len(x)), len(x))[720:720+60*R]; E += [(n, t+2, x-x.mean(), 1), (n, t+2, x[::-1]-x.mean(), -1)]
W = 60*R; B = band(M); assert B.dtype == np.float32; best = [[] for _ in E]; Z = [np.conj(sf.rfft((e[2]/np.sqrt((e[2]**2).sum())).astype("f4"), M)) for e in E]
for o in range(0, N, M-W-8192):                       # only one block of the library as sound at a time
    o0 = max(0, o-2048) & ~1; h = f[o0//2:(o0+M)//2]; y = np.zeros(M, "f4"); y[0:2*len(h):2] = T[0]; y[1:2*len(h):2] = T[h ^ 128]; Y = sf.rfft(y)*B; y = sf.irfft(Y, M); q = np.cumsum(np.r_[0, y.astype("f8")**2]); g = np.sqrt(np.maximum(q[W:]-q[:-W], W*4.))[:M-W]
    for i in range(len(E)):
        r = sf.irfft(Y*Z[i], M)[:len(g)]/g; j = int(r.argmax()); best[i].append((float(r[j]), j+o0)); r[max(0, j-16):j+17] = -1; j = int(r.argmax()); best[i].append((float(r[j]), j+o0))
for e, b in zip(E, best):
    b.sort(reverse=True); v, a = b[0]; nx = next(w for w, c in b if abs(c-a) > 16); print(f"LOCUS {e[0]:2d} at {e[1]:9.2f} s {'' if e[3] > 0 else 'BACKWARDS'} best {v:.3f} at byte {a//2:,}; next {nx:.3f}; start of the sound at byte {a/2-e[1]*R/2:,.1f}", flush=True)
import resource; print("most memory used %.2f GB" % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/2**20))
