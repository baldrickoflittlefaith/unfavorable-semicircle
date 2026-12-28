"""Test K of CHECKS.txt: the turns of the two tones, and the picture tones.png of them.   nice python3 -B tones.py RECOVER.webm RECOVER.mp4 > tones.txt"""
import sys, subprocess, resource, numpy as np
resource.setrlimit(resource.RLIMIT_AS, (3 << 30,) * 2); np.set_printoptions(legacy="1.25", linewidth=230)
sound = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-vn", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float)[:, 1]
cc = lambda a, b: np.corrcoef(a, b)[0, 1]; keep = {}
for n, p, off in (("copy here", sys.argv[1], 0), ("archive's copy", sys.argv[2], 1609)):
    y = sound(p); print("=====", n)
    for name, a, b in (("tone 1", 2600, 21000), ("tone 2", 232000, 254500)):
        z = y[a + off:b + off]; N = len(z); l = np.array([-1.] * 10 + [cc(z[:N - 2000], z[k:N - 2000 + k]) for k in range(10, 2000)]); T = next(k for k in range(10, 2000) if l[k] >= .99 * l[10:].max() and l[k] >= max(l[k - 1:k + 2]))
        print(name, "shortest turn", T, "samples = %.3f Hz, likeness %.4f | at its multiples, lowest %.4f | best that is no multiple %.3f" % (44100 / T, l[T], min(l[T::T]), max(l[k] for k in range(10, 2000) if k % T)))
        M = z[:N // T * T].reshape(-1, T); m = (M.mean(0) * 128 + 128); keep[n, name] = m
        print("   turns", len(M), "| spread of a height over the turns, middle %.2f, largest %.2f steps of 256" % (np.median(M.std(0)) * 128, M.std(0).max() * 128), "| heights as bytes:", m.round(1).tolist())
        e = np.flatnonzero(np.abs(y) > .05); e = e[(e > a - 3000 + off) & (e < b + 5000 + off)]; print("   sounding", e[0], "to", e[-1], "=", e[-1] - e[0] + 1, "samples = %.2f turns" % ((e[-1] - e[0] + 1) / T))
        s = np.abs(np.fft.rfft(z[:N // T * T])); q = N // T; print("   overtones, dB of the strongest:", [(h, round(20 * np.log10(s[h * q] / s[1:].max()), 1)) for h in range(1, min(T // 2, 30))])
for name in ("tone 1", "tone 2"):
    u, w = keep["copy here", name], keep["archive's copy", name]; k = min(range(len(u)), key=lambda k: np.abs(np.roll(w, k) - u).mean()); d = np.abs(np.roll(w, k) - u); print(name, "the two copies: heights differ by %.2f steps on average, %.2f at most" % (d.mean(), d.max()), "| printable %.0f%%" % (100 * np.mean((u.round() >= 32) & (u.round() < 127))))
np.savez(sys.argv[3], **{a[:4] + b[-1]: v for (a, b), v in keep.items()})
