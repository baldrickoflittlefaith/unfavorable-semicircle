"""hull_read.py OUT.npz VIDEO [VIDEO...] : the bytes of the Blueprint in HULL, 0:00.12 to 0:12.1, from all saved copies together. Marks: CHECKS.txt, test 2, "NEXT".
Method after mnat (src/verify/hull_ue4.rs, MIT licence, Copyright (c) 2026 MaheshNat): accelerated least squares within 0..255, one-sided error at the limits. New here: scale 128, several copies, level and place of each copy fitted."""
import sys, subprocess, numpy as np
from scipy.signal import resample_poly
RATE, OS = 1829.7245, 4; NB = int(sys.argv[4 + 0]) if 0 else 22079; W = .98
def load(v):
    r = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", v], stdout=subprocess.PIPE).stdout.split()[0])
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", v, "-vn", "-af", "pan=mono|c0=c0", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, "<f4").astype(float); return x, r
def at(x, t):                                                                              # exact band-limited reading, 32 taps
    k = np.floor(t).astype(int); f = t - k; return sum(x[k + i] * np.sinc(f - i) * np.cos(np.pi * (f - i) / 34) ** 2 for i in range(-16, 17))
n = 1 << int(np.ceil(np.log2(NB * OS + 800))); fr = 2 * OS * np.arange(n // 2 + 1) / n; H = OS * .5 * (1 - np.cos(np.pi * np.clip((W - fr) / .04, 0, 1)))
def F(s): return np.fft.irfft(np.fft.rfft(s, n) * H, n)
def model(b): s = np.zeros(n); s[:len(b) * OS:OS] = b - 128; return F(s)[:len(b) * OS] + 128
def err(e, z, hi=250., lo=4.): return np.where(z < lo, np.maximum(e, 0), np.where(z > hi, np.minimum(e, 0), e))
def solve(zs, it=400, b=None, pull=.02):
    m = len(zs[0]) // OS; b = np.clip(np.mean([z[::OS] for z in zs], 0), 0, 255) if b is None else b.copy(); y = b.copy(); t = 1.
    for _ in range(it):
        q = model(y); e = np.mean([err(q - z, z) for z in zs], 0); g = F(np.r_[e, np.zeros(n - len(e))])[:m * OS:OS]; nw = np.clip(y - (g + pull) / (1.1 * OS), 0, 255); t2 = .5 * (1 + np.sqrt(1 + 4 * t * t)); y = nw + (t - 1) / t2 * (nw - b); b = nw; t = t2
    q = model(b); return b, [float(np.sqrt((err(q - z, z) ** 2).mean())) for z in zs], q
def main():
    zs = []; ref = None
    for v in sys.argv[2:]:
        x, r = load(v); T = 5480.85 / 44100; g = lambda d, m=NB: at(x, (T + d + np.arange(m * OS) / (RATE * OS)) * r)
        if ref is None: ds = np.arange(-6, 6.1, 1) / 44100 
        else: ds = np.arange(-.08, .08, .25 / RATE)
        if ref is None: d = min(ds, key=lambda d: solve([np.r_[g(d, 2000) * 128 + 128]], 40)[1][0] if False else 0)
        if ref is not None:
            a = ref[4000 * OS:7000 * OS]; c = [np.corrcoef(a, at(x, (T + d + (4000 * OS + np.arange(len(a))) / (RATE * OS)) * r))[0, 1] for d in ds]; d = ds[int(np.argmax(c))]
            for st in (.05, .01): dd = d + np.arange(-6, 7) * st / RATE; c = [np.corrcoef(a, at(x, (T + e + (4000 * OS + np.arange(len(a))) / (RATE * OS)) * r))[0, 1] for e in dd]; d = dd[int(np.argmax(c))]
            print("second copy: moved by %.2f ms, likeness %.5f" % (1000 * d, max(c)))
        else: d = 0.
        z = g(d)
        if ref is None: ref = z
        zs.append(z * 128 + 128)
    for i, z in enumerate(zs): b, r, q = solve([z], 250); k = (z > 6) & (z < 248); p = np.polyfit(q[k], z[k], 1); print("copy", i, "alone: misfit %.2f bytes; limits heard %.2f %.2f" % (r[0], np.percentile(z, .5), np.percentile(z, 99.8)), "line", np.round(p, 4)); np.save(sys.argv[1] + f".{i}.npy", b)
    b, r, q = solve(zs, 600); print("together: misfit", np.round(r, 2)); np.savez(sys.argv[1], b=b, z=np.array(zs))
    for nm, b in [("copy 0", np.load(sys.argv[1] + ".0.npy"))] + ([("copy 1", np.load(sys.argv[1] + ".1.npy"))] if len(zs) > 1 else []) + [("together", b)]:
        tot = []; 
        for w in ("Target", "K2Node", "struct", "object", "float", "exec", "bool", "0, 0, 0", "false", "ReturnValue", "execute", "Vector"):
            p = np.array([len(w) + 1, 0, 0, 0, *w.encode(), 0], float); L = len(p); e = np.array([np.sqrt(((b[i:i + L] - p) ** 2).mean()) for i in range(1294, len(b) - L)]); hit = [i + 1294 for i in np.flatnonzero(e < 2) if e[i] == e[max(0, i - 3):i + 4].min()]; d = [b[i:i + L] - p for i in hit]
            if d: d = np.array(d); tot.append(d.ravel()); print("   %-8s %-12s %3d places, right %.0f%%, within 1 %.0f%%, mean %.2f" % (nm, w, len(d), 100 * (abs(d) < .5).mean(), 100 * (abs(d) < 1.5).mean(), d[:, 4:-1].mean()))
        tot = np.concatenate(tot); print(nm, "ALL: right %.1f%%, within 1 %.1f%% of %d bytes" % (100 * (abs(tot) < .5).mean(), 100 * (abs(tot) < 1.5).mean(), len(tot)))
main()
