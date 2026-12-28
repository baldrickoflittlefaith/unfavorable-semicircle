"""Do SLIM and HARVEST share a stretch of sound? Marks set before the run: likeness of 4-second blocks over 0.9 at one constant shift, under 0.2 outside the stretch and at the shift plus 10 seconds.
Run: python3 slim_harvest.py HARVEST SLIM [SLIM ...]"""
import subprocess, sys, numpy as np
R = 8000
def ch(p, c, s=0, t=None): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(s)] + (["-t", str(t)] if t else []) + ["-i", p, "-vn", "-af", f"pan=mono|c0=c{c}", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
def nc(a, b): a = a - a.mean(); b = b - b.mean(); return (a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-20)
def seek(big, x): n = 1 << int(np.ceil(np.log2(len(big) + len(x)))); x = x - x.mean(); X = np.fft.irfft(np.fft.rfft(big, n) * np.conj(np.fft.rfft(x, n)), n)[:len(big) - len(x) + 1]; e = np.concatenate([[0], np.cumsum(big ** 2)]); s = X / np.sqrt((e[len(x):] - e[:-len(x)]) * (x @ x) + 1e-12); i = int(np.abs(s).argmax()); return i, s[i]
for hc in (0, 1):
    H = ch(sys.argv[1], hc, 24000, 1200)
    for p in sys.argv[2:]:
        for c in (0, 1):
            x = ch(p, c); i, v = seek(H, x[480 * R:488 * R]); sh = i - 480 * R; print("HARVEST channel", "LR"[hc], "|", p.split("/")[-1][:12], "LR"[c], "| 8 s from 8:00 best at %.3f s, likeness %.3f" % (24000 + i / R, v))
            if abs(v) > .5:
                b = [(k * 4, nc(x[k * 4 * R:(k * 4 + 4) * R], H[k * 4 * R + sh:(k * 4 + 4) * R + sh])) for k in range(len(x) // R // 4) if 0 <= k * 4 * R + sh and (k * 4 + 4) * R + sh <= len(H)]; g = [t for t, q in b if q > .8]; o = [abs(q) for t, q in b if not min(g) - 4 <= t <= max(g) + 4]
                w = [nc(x[t * R:(t + 4) * R], H[t * R + sh + 10 * R:(t + 4) * R + sh + 10 * R]) for t in g]; print("   shift %.3f s; blocks over 0.8 from %d to %d s (%d), median %.3f, least %.3f; outside at most %.3f; ten seconds off at most %.3f" % (24000 + sh / R, min(g), max(g) + 4, len(g), np.median([q for t, q in b if t in g]), min(q for t, q in b if t in g), max(o), max(map(abs, w))))
import sys as _s
print("\nadded after the first run: is one shift better than all others, although the noise repeats? HARVEST left, SLIM (last file given) left, 100 s from 6:40; and how loud the stretch is")
H = ch(sys.argv[1], 0, 24000, 1200); x = ch(sys.argv[-1], 0); y = x[400 * R:500 * R]; i, v = seek(H, y); print("  best at %.3f s: %.4f" % (24000 + i / R, v))
o = []
for s in range(-40 * R, 40 * R + 1): 
    if abs(s) > R // 20 and s % 4 == 0: o.append((abs((y[::16] * H[i + s:i + s + len(y)][::16]).sum() / np.sqrt((y[::16] ** 2).sum() * (H[i + s:i + s + len(y)][::16] ** 2).sum())), s / R))
print("  best at any other shift up to 40 s away (every 16th value):", [(round(a, 3), round(b, 3)) for a, b in sorted(o)[::-1][:3]])
rms = lambda a: float(np.sqrt((a ** 2).mean())); print("  loudness, SLIM 6:05, 6:40, 9:50, 10:00:", [round(rms(x[t * R:(t + 3) * R]), 4) for t in (365, 400, 590, 600)], " HARVEST at the same shift:", [round(rms(H[i - 400 * R + t * R:i - 400 * R + (t + 3) * R]), 4) for t in (365, 400, 590, 600)])
