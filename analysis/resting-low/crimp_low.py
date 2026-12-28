"""crimp_low.py OUTDIR : which low parts give CRIMP's low level? OURS, no originals. Run: PYTHON -B crimp_low.py OUTDIR"""
import sys; from lib import *
def go(low, f):
    b = np.concatenate([np.tile(np.r_[np.full(200, c), low], 50) for c in (76, 73, 83, 84)]).astype(float)-128; R = 1e4; M = int(len(b)*FS/R); u = np.arange(M)*R/FS; k = np.round(u).astype(int); w = np.r_[np.full(80, b[-1]), b, np.zeros(80)]; o = np.zeros(M)
    for d in range(-60, 61): t = u-(k+d); o += np.sinc(.9545*t)*.9545*np.cos(np.pi*t/124)**2*w[np.clip(k+d+80, 0, len(w)-1)]
    left = np.resize(read("CRIMP", 0, 15), M); subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(FS), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-q:a", "4", f], input=np.stack([left, np.clip(o/128, -1, 1)], 1).astype("<f4").tobytes(), check=True)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-af", "pan=mono|c0=c1", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)*128+128; return [np.median([np.median(x[i*2646+a:i*2646+c]) for i in range(200)]) for a, c in ((982, 1664), (1864, 2500))]
F = {"constant %.1f" % v: np.full(400, v) for v in (9, 10, 10.5, 11, 11.5, 12, 13)}; F.update({"13 10 by turns": np.tile([13, 10], 200), "10 13 by turns": np.tile([10, 13], 200), "13 held, 10 held": np.repeat([13, 10], 200), "10 held, 13 held": np.repeat([10, 13], 200), "13 10 10 by turns": np.resize([13, 10, 10], 400)})
print("CRIMP              : 10.80 10.91")
for n, v in F.items(): a, b = go(v, sys.argv[1]+"/OURS-low.ogg"); print("OURS %-18s: %.2f %.2f  %s" % (n, a, b, "possible" if max(abs(a-10.80), abs(b-10.91)) < .15 else "no"), flush=True)
