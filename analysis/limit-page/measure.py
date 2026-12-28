"""LIMIT measured again with separate code: the copies, the picture, the 24 sounds, the return, NODE's squeal. Marks in CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/limit-page/measure.py MP4 WORK > analysis/limit-page/measure.txt      (numpy, scipy; ffmpeg; under 1 GB)
MP4 = the file "Second YouTube/♐LIMIT.mp4" from the archive of 2023. WORK = an empty folder outside the project; the loud parts are kept there for pairs.py and draw.py"""
import glob, os, subprocess, sys, numpy as np
from scipy.signal import butter, sosfiltfilt, stft, fftconvolve, resample_poly
O = "one-offs/second-channel/LIMIT-lWOQ1qEzM0c."; WEBM, MP4 = O + "webm", O + "mp4"; R = 44100
raw = lambda f, *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, *a, "-"], capture_output=True, check=True).stdout
frames = lambda f: np.frombuffer(raw(f, "-map", "0:v", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24"), np.uint8).reshape(-1, 32, 32, 3)
S = lambda t: f"{int(t // 60)}:{t % 60:05.2f}"; dB = lambda p: 10 * np.log10(np.maximum(p, 1e-14))
def loud(f, gap=2.0, step=2205):
    """reads the whole sound as a stream and keeps the loud parts (over -70 dB in 0.05 s, joined over gaps under 2 s), each with 1 s on both sides"""
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE); E = []; keep = {}; i = 0; n = 0; tail = 0
    while True:
        b = p.stdout.read(step * 8 * 20)
        if not b: break
        x = np.frombuffer(b, np.float32).reshape(-1, 2); n += len(x); m = -(-len(x) // step); e = np.array([(x[k * step:k * step + step].astype(float) ** 2).mean(0) for k in range(m)]); E.append(e)
        if e.max() > 0: keep[i] = x.copy()
        i += 1
    E = np.concatenate(E); on = np.flatnonzero(dB(E.mean(1)) > -70); g = np.split(on, np.flatnonzero(np.diff(on) * .05 >= gap) + 1); T = [(q[0] * .05, min((q[-1] + 1) * .05, n / R)) for q in g if len(q) >= 10]
    def cut(a, b):
        i0, i1 = int(round(a * R)), int(round(b * R)); y = np.zeros((i1 - i0, 2), np.float32); B = step * 20
        for k, x in keep.items():
            s = k * B; u, v = max(i0, s), min(i1, s + len(x))
            if v > u: y[u - i0:v - i0] = x[u - s:v - s]
        return y
    return n / R, E, T, cut
def side(x): e = (x.astype(float) ** 2).mean(0); return int(e.argmax()), dB(e)
if __name__ == "__main__":
    ARC, W = sys.argv[1:3]; print("THE COPIES")
    P = {}
    for n, f in (("WebM", WEBM), ("MP4", MP4), ("MP4 of the 2023 archive", ARC)):
        p = P[n] = frames(f).astype(int); d = np.abs(np.diff(p, axis=0)).max((1, 2, 3)); y = np.frombuffer(raw(f, "-map", "0:a:0", "-ac", "2", "-t", "10", "-f", "f32le"), np.float32)
        dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split(); z = [int(l.split(",")[0]) for l in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "packet=size", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split()]
        print(f"  {n}: {os.path.getsize(f)} bytes, {dur} | frames {len(p)}, steps with any change {int((d > 0).sum())} of {len(d)}, brightest {p.max()} | bytes of each coded frame: first {z[0]}, others {sorted(set(z[1:]))} | sound of the first 10 s: {len(y) / 2 / R:.3f} s, highest {np.abs(y).max() if len(y) else 0:.5f}")
    a = P["WebM"][0]; b = a.max(2) > 40; r, c = np.where(b); print("  WebM: pixels over 40 in one colour", int(b.sum()), "| rows", r.min() + 1, "to", r.max() + 1, "| columns", c.min() + 1, "to", c.max() + 1, "| average of the frame", round(a.mean(), 2), "| the brightest in all three colours:", [(int(i) // 32 + 1, int(i) % 32 + 1, a.reshape(-1, 3)[i].tolist()) for i in np.argsort(-a.min(2).ravel())[:5]], "| blue the strongest colour in", int((a[b].argmax(1) == 2).sum()))
    for n in list(P)[1:]: print("  first frame of the WebM against", n, ": mean difference", round(np.abs(a - P[n][0]).mean(), 2), "largest", np.abs(a - P[n][0]).max(), "| likeness %.4f" % np.corrcoef(a.ravel(), P[n][0].ravel())[0, 1])
    print("\nTHE SOUNDS, WebM"); L, E, T, cut = loud(WEBM); print(f"  {L:.3f} s | parts of 0.05 s that are exactly silent: {100 * (E.max(1) == 0).mean():.1f}% | sounds {len(T)}, together {sum(b - a for a, b in T):.1f} s"); rows = []
    for i, (a, b) in enumerate(T, 1):
        x = cut(a, b); s, e = side(x); y = x[:, s]; f, t, Z = stft(y, R, "hann", 8192, 4096); q = (np.abs(Z) ** 2).mean(1); q[:2] = 0; k = np.cumsum(q) / q.sum(); np.save(f"{W}/s{i}.npy", cut(a - 1, b + 1)); cc = np.corrcoef(x[:, 0], x[:, 1])[0, 1] if e.min() > -100 else float("nan"); rows.append((a, b, s, e))
        print(f"  {i:2d} {S(a)} to {S(b)}, {b - a:5.2f} s, {'left' if s == 0 else 'right'}, left {e[0]:.1f} right {e[1]:.1f} dB, likeness of the channels {cc:.4f} | half of the power under {f[np.searchsorted(k, .5)]:.0f} Hz, 95% under {f[np.searchsorted(k, .95)]:.0f}, 99% under {f[np.searchsorted(k, .99)]:.0f} | strongest over 20 Hz {f[q.argmax()]:.0f} Hz")
    q = np.array([r[3].max() for r in rows]); print(f"  sound 12 in its louder channel is {q[11] - np.delete(q, 11).max():.1f} dB above the next loudest and {q[11] - np.median(np.delete(q, 11)):.1f} above the middle one"); i12 = np.load(f"{W}/s12.npy")[R:-R]; print("  sound 12, left minus right against left: %.1f dB" % dB(((i12[:, 0] - i12[:, 1]) ** 2).mean() / (i12[:, 0] ** 2).mean()))
    for i in (12, 13, 16, 17, 18):
        a, b, s, _ = rows[i - 1]; y = np.load(f"{W}/s{i}.npy")[R:-R, s].astype(float); N = 1 << 15; w = np.hanning(N); G = sum(np.abs(np.fft.rfft(y[k:k + N] * w)) ** 2 for k in range(0, len(y) - N, N // 2)); F = np.fft.rfftfreq(N, 1 / R); m = (F > 200) & (F < 600); f0 = F[m][G[m].argmax()]; o = []
        for k in range(1, 9): m = abs(F - k * f0) < 25; n = (abs(F - k * f0) < f0 / 2) & (abs(F - k * f0) > 60); o.append(f"{F[m][G[m].argmax()]:.0f} Hz +{dB(G[m].max()) - dB(np.median(G[n])):.0f}")
        print(f"  sound {i}: strongest between 200 and 600 Hz {f0:.1f} Hz; at its multiples, pitch and dB over the surroundings: {', '.join(o)}")
    print("\nMP4 AGAINST WebM"); L2, E2, T2, cut2 = loud(MP4); print(f"  MP4 sound {L2:.3f} s, sounds {[(S(a), S(b)) for a, b in T2]}")
    for i, ((a, b), (a2, b2)) in enumerate(zip(T, T2), 1):
        x, y = cut(a, b)[:, 0].astype(float), cut2(a - .1, b + .1)[:, 0].astype(float); c = fftconvolve(y, x[::-1], "valid"); j = int(c.argmax()); z = y[j:j + len(x)]; g = (x @ z) / (z @ z); print(f"  sound {i}: starts {S(a)} and {S(a2)}; the waves agree best {1000 * (j / R - .1):+.1f} ms apart; likeness {(x @ z) / np.sqrt((x @ x) * (z @ z)):.4f}; loudness {20 * np.log10(1 / g):+.2f} dB; left over {100 * ((x - g * z) ** 2).sum() / (x @ x):.2f}%")
    print("\nTHE RETURN: spectrogram of each of sounds 1 to 6 (2.9 ms steps, 60 bands to 8,000 Hz) laid on the whole sound that is 18 later")
    def spec(x):
        f, t, Z = stft(x, R, "hann", 2048, 2048 - 128); q = np.array([v.mean(0) for v in np.array_split(np.abs(Z[2:372]) ** 2, 60)]); return np.log10(q + 1e-9)
    def lay(A, B):
        A = A - A.mean(1, keepdims=True); n = A.shape[1]; h = np.sqrt((A * A).sum()); num = sum(fftconvolve(B[k], A[k][::-1], "valid") for k in range(len(A))); cs = np.cumsum(np.c_[np.zeros(len(B)), B], 1); c2 = np.cumsum(np.c_[np.zeros(len(B)), B * B], 1); v = (c2[:, n:] - c2[:, :-n] - (cs[:, n:] - cs[:, :-n]) ** 2 / n).sum(0); return num / h / np.sqrt(v.clip(1e-6))
    D = []
    for i in range(6):
        a, b = T[i]; A = spec(cut(a + .3, b - .6)[:, 0]); s0 = T[18 + i][0] + .3 - .3; B = spec(cut(s0, s0 + b - a - .9 + .6)[:, 0]); c = lay(A, B); j = int(c.argmax()); d = s0 + j * 128 / R - (a + .3); D.append(d); x = cut(a + .3, b - .6)[:, 0].astype(float); y = cut(a + .3 + d - .02, b - .6 + d + .02)[:, 0].astype(float); w = fftconvolve(y, x[::-1], "valid"); z = y[int(np.abs(w).argmax()):][:len(x)]; g = (x @ z) / (x @ x)
        print(f"  {i + 1} and {i + 19}: {d:.3f} s later, likeness {c.max():.3f} (more than 0.1 s beside it: {c[np.abs(np.arange(len(c)) - j) > 35].max():.3f}) | loudness {dB((y ** 2).mean()) - dB((x ** 2).mean()):+.2f} dB | wave, best line-up within 20 ms: left over {100 * ((z - g * x) ** 2).sum() / (z @ z):.1f}% | ends {b - a:.2f} and {T[18 + i][1] - T[18 + i][0]:.2f} s after the start")
    print(f"  distances: {min(D):.3f} to {max(D):.3f} s, so the gaps agree within {1000 * (max(D) - min(D)):.0f} ms | the sound track ends {L - T[23][0]:.3f} s after the start of sound 24; sound 6 lasts {T[5][1] - T[5][0]:.2f} s")
    for i in (6, 24): y = cut(T[i - 1][1] - .5, T[i - 1][1] + .1)[:, 0]; print(f"  end of sound {i}, level of each 0.05 s, last 0.5 s and 0.1 s after:", [round(float(dB((y[k:k + 2205].astype(float) ** 2).mean()))) for k in range(0, len(y) - 2204, 2205)])
    print("\nNODE'S SQUEAL (same speed, 11,025 values a second, every sound of LIMIT)"); N = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NODE.mp4"
    q = np.frombuffer(raw(N, "-ss", "483.8", "-t", "3", "-map", "0:a:0", "-ac", "1", "-ar", "11025", "-f", "f32le"), np.float32).astype(float); q -= q.mean()
    def ncc(q, l): r = np.abs(fftconvolve(l, q[::-1], "valid")); c = np.r_[0, np.cumsum(l * l)]; e = c[len(q):] - c[:-len(q)]; return (r / np.sqrt((e * (q @ q)).clip(1e-3 * e.max() * (q @ q) + 1e-12))).max()
    o = []; w = []; pl = []
    for i, (a, b, s, _) in enumerate(rows, 1):
        l = resample_poly(np.load(f"{W}/s{i}.npy")[:, s].astype(float), 1, 4); o.append(ncc(q, l)); w.append(ncc(q[::-1], l)); m = l.copy(); k = 11025; seg = m[k:k + len(q)]; seg += q * seg.std() / q.std(); pl.append(ncc(q, m))
    print(f"  best likeness {max(o):.3f} in sound {int(np.argmax(o)) + 1}, backwards {max(w):.3f}; planted by this project into each sound at that sound's level: {min(pl):.2f} to {max(pl):.2f}")
