"""Tests A2, E2, H, I and J of CHECKS.txt. Same arguments as measure.py.   nice python3 -B more.py RECOVER.webm RECOVER.mp4 > more.txt"""
import sys, subprocess, resource, numpy as np
resource.setrlimit(resource.RLIMIT_AS, (3 << 30,) * 2); np.set_printoptions(legacy="1.25", linewidth=200)
ff = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i"]; R = 44100
film = lambda p: np.frombuffer(subprocess.run(ff + [p, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 52, 52, 3).astype(float)
sound = lambda p: np.frombuffer(subprocess.run(ff + [p, "-vn", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float)
cc = lambda a, b: np.corrcoef(np.ravel(a), np.ravel(b))[0, 1]
for n, p in (("copy here", sys.argv[1]), ("archive's copy", sys.argv[2])):
    x = film(p); g = x.mean(3); y = sound(p); L, Q = y.T; print("=====", n)
    k = np.array([1] + [cc(g[i], g[i - 1]) for i in range(1, 208)]); cut = [i for i in range(1, 208) if k[i] < .6]
    ins = [i for i in cut if 18 <= i <= 153]; rng = np.random.default_rng(2); hit = 0
    for _ in range(100000):
        c = rng.choice(np.arange(18, 154), len(ins), replace=False); hit += np.gcd.reduce(np.diff(np.sort(c))) >= 15
    print("A2. cuts", [(i, round(k[i], 2)) for i in cut], "| lowest likeness elsewhere", sorted((round(k[i], 2), i) for i in range(1, 208) if i not in cut)[:5], "| chance %d of 100,000" % hit)
    J = []
    for j in range(5):
        c = int(.0117 * R + (0 if n == "copy here" else .0365 * R) + j * 76265); a = max(8, c - 1100); b = min(len(L), c + 1100); d = np.abs(L[a:b] - L[a - 8:b - 8]); J.append((a + int(d.argmax())) if len(d) else None)
    on = [int(np.flatnonzero(np.abs(Q) > .02)[0]), int(2.5 * R + np.flatnonzero(np.abs(Q[int(2.5 * R):]) > .02)[0])]
    print("E2. jumps of the left channel, samples", J, "s", [round(q / R, 4) for q in J], "| tones begin", on, [round(q / R, 4) for q in on], "| tone 2 less jump 4: %.2f ms; tone 1 less jump 1: %.2f ms" % ((on[1] - J[3]) / 44.1, (on[0] - J[0]) / 44.1))
    m = np.median(g[154:208], 0); D = lambda f: np.array([np.diagonal(f, d).mean() for d in range(-45, 46)])
    for ch in range(3): print("H. blue picture,", "red green blue".split()[ch], {a: round(cc(D(np.median(x[154:, :, :, ch], 0)), D(np.median(g[a:e], 0))), 2) for a, e in ((17, 20), (20, 40), (40, 60), (60, 80), (80, 100), (100, 120), (140, 154))})
    off = 0 if n == "copy here" else .0365
    for a, b, f in ((.06 + off, .47 + off, 1202.75), (5.25 + off, 5.76 + off, 2450.)):
        z = Q[int(a * R):int(b * R)]; t = np.arange(len(z)) / R; h = len(z) // 2
        ph = [np.angle((z[s] * np.exp(-2j * np.pi * f * t[s])).sum()) for s in (slice(0, h), slice(h, None))]; df = np.angle(np.exp(1j * (ph[1] - ph[0]))) / (2 * np.pi * h / R)
        q = (t * (f + df) * 24 % 24).astype(int); w = np.array([z[q == i].mean() for i in range(24)]); s = np.array([z[q == i].std() for i in range(24)])
        print("I. tone %.4f Hz, %.4f samples a turn | one turn in 24 steps, as bytes" % (f + df, R / (f + df)), (w * 128 + 128).round().astype(int).tolist(), "| spread inside a step, largest %.3f" % s.max())
        if abs(R / (f + df) - round(R / (f + df))) < .01: r = round(R / (f + df)); print("   every sample of the turn, bytes", (np.array([z[i::r].mean() for i in range(r)]) * 128 + 128).round(1).tolist())
    r = L[J[1]:J[2]]; sp = np.abs(np.fft.rfft(r - r.mean())) ** 2; fr = np.fft.rfftfreq(len(r), 1 / R)
    print("J. left, power by octave, dB of the whole", [(u, round(10 * np.log10(sp[(fr >= u) & (fr < 2 * u)].sum() / sp[1:].sum() + 1e-12), 1)) for u in (.5, 1, 2, 4, 8, 16, 31, 62, 125, 250, 500, 1000, 2000, 4000, 8000)])
    print("   shape of one round, 60 values, thousandths", (np.array([q.mean() for q in np.array_split(r, 60)]) * 1000).round().astype(int).tolist())
