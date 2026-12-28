"""plant.py OUTDIR: sounds with known text, compressed as YouTube does, for scan.py, levels.py and loops.py. Writes OUTDIR/items.tsv."""
import sys, pathlib, subprocess, numpy as np
from scipy.signal import resample_poly
O = pathlib.Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); SR = 44100; rng = np.random.default_rng(2); rows = []
B = lambda t: (np.array([ord(a) for a in t])-128)/128
def held(t, s, g): return np.repeat(B(t)*g, int(s*SR))
def loop(t, r, g, sec, smooth):
    v = np.tile(B(t)*g, int(sec*r/len(t))+1); n = int(sec*SR); x = np.arange(n)*r/SR
    if not smooth: return v[(x % len(v)).astype(int)]
    F = np.fft.rfft(B(t)*g)/len(t); return np.real(sum((1 if k == 0 or 2*k == len(t) else 2)*F[k]*np.exp(2j*np.pi*k*(x-.5)/len(t)) for k in range(len(F))))
cases = {}
for g in (1, .34, .1):
    cases["held-0.3s-g%g" % g] = held("WAITFORMEATTHEGATE", .3, g); cases["held-2s-g%g" % g] = held("NOTHINGLASTS", 2, g); cases["held-0.03s-g%g" % g] = held("WAITFORMEATTHEGATE"*3, .03, g)
    for r in (17.64, 200, 1000): cases["loopstep-%g-g%g" % (r, g)] = loop("HELLO WORLD ", r, g, 12, 0); cases["loopsmooth-%g-g%g" % (r, g)] = loop("HELLO WORLD ", r, g, 12, 1)
for n, y in cases.items():
    noise = np.convolve(rng.normal(0, .1, 3*SR), np.ones(8)/8, "same"); z = np.r_[np.zeros(SR//2), noise, np.zeros(SR//2), y, np.zeros(SR)]
    p = O/(n+".f32"); z.astype("<f4").tofile(p)
    for cod, ext, arg in (("aac", "m4a", ["-c:a", "aac", "-b:a", "128k"]), ("opus", "webm", ["-c:a", "libopus", "-b:a", "128k", "-ar", "48000"])):
        for hp in (0, 3, 20):
            if hp == 20 and n.startswith("held"): continue
            f = O/("%s-%s-hp%d.%s" % (n, cod, hp, ext)); subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", str(p)]+(["-af", "highpass=f=%d:p=1" % hp] if hp else [])+arg+[str(f)], stdin=subprocess.DEVNULL, check=True)
            rows.append("\t".join((f.stem.replace(".", "_"), "48000" if cod == "opus" else "44100", "1", "%.1f" % (len(z)/SR), "1", f.stem, str(f))))
    p.unlink()
(O/"items.tsv").write_text("\n".join(rows)+"\n"); print(len(rows))
