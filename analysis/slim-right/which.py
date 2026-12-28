"""which.py VDIR FILE... : the three states of SLIM's numbers against soundtracks. Marks in CHECKS.txt."""
import sys, subprocess, numpy as np, scipy.fft as sf, pathlib; from words16 import wave, M
def states(nm):
    w, k = wave(nm); v = w[::M]; off = (k+2) % 4; Q = v[off:]; Q = Q[:len(Q)//4*4].reshape(-1, 4); R = np.median(Q[np.ptp(Q, axis=1) > 100][:3000], 0); r0 = np.array([-82.5+90.9*np.cos(np.pi/2*(j+off-k)) for j in range(4)]).clip(-128.7); top = np.abs(Q-r0).max(1) < 12; ramp = np.ptp(Q, axis=1) < 9
    return top.astype(float)-ramp
RATES = (44100, 48000, 22050, 32000)
def hp(x, fs): n = sf.next_fast_len(len(x)); F = sf.rfft(x, n); F[:max(1, int(20*n/fs))] = 0; return sf.irfft(F, n)[:len(x)]
def like(p, x):
    """correlation of p with x at every place"""
    p = p-p.mean(); m = len(p); n = sf.next_fast_len(len(x)+m); c = sf.irfft(sf.rfft(x, n)*np.conj(sf.rfft(p, n)), n)[:len(x)-m+1]; s = np.cumsum(np.r_[0, x*x]); e = s[m:]-s[:-m]; return c/np.sqrt((p @ p)*np.maximum(e, 1e-3*e.mean()+1e-12))
if __name__ == "__main__":
    P = {}
    for nm in ("SLIM 0", "SLIM 1"): 
        s = states(nm); print(nm, "states top, ramp, between:", [(s == q).mean().round(3) for q in (1, -1, 0)], flush=True); P[nm] = {f"{r} a second": (s, r) for r in RATES}
    R = []
    if "control" in sys.argv:
        sys.argv.remove("control"); y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-map", "0:a:0", "-t", "200", "-af", "pan=mono|c0=c0", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype("f8"); a = 40*44100; c = y[a:a+51164]; c = c/c.std()*12; s = np.where(c >= 1, 1., np.where(c <= -1, -1., 0)); l = like(hp(s, 44100), hp(y, 44100)); b = like(hp(s, 44100)[::-1], hp(y, 44100)); print("CONTROL, OURS: found at %.4f s (true 40) with %.3f, backwards %.3f, states between %.2f" % (l.argmax()/44100, l.max(), np.abs(b).max(), (s == 0).mean()), flush=True)
    for f in map(pathlib.Path, sys.argv[2:]):
        for fs in RATES:
            y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-map", "0:a:0", "-t", "200", "-ac", "2", "-ar", str(fs), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2)
            if len(y) < 60000: continue
            for ch in (0, 1):
                x = y[:, ch].astype("f8")
                if x.std() < 1e-4 or (ch and np.allclose(y[:, 0], y[:, 1])): continue
                for k0 in range(0, len(x), 8000000):
                    z = hp(x[k0:k0+8000000+60000], fs)
                    if len(z) < 60000: continue
                    for nm in P:
                        for t, (s, r) in P[nm].items():
                            if r != fs: continue
                            h = hp(s, fs); c = like(h, z); b = like(h[::-1], z); i = int(np.abs(c).argmax()); R.append((abs(c[i]), float(np.abs(b).max()), nm, t, f.stem[:14], "LR"[ch], round((k0+i)/fs, 4), "up" if c[i] > 0 else "down"))
        print(f.stem[:14], "best so far %.3f" % max(R)[0] if R else "", file=sys.stderr, flush=True)
    for nm in P:
        q = sorted((r for r in R if r[2] == nm), reverse=True)[:12]; print(nm, "highest backwards in all files: %.3f" % max(r[1] for r in R if r[2] == nm)); [print("  %.3f  backwards %.3f  %s  %s  %s  at %s s  %s" % (r[0], r[1], *r[3:])) for r in q]
