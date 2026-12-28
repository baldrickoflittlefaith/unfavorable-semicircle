"""Which sounds of LIMIT come back, with the two channels kept apart? And the changes in the MP4's picture. Later additions 1 and 2 of CHECKS.txt. After measure.py, from the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/limit-page/returns.py WORK > analysis/limit-page/returns.txt"""
import sys; sys.path.insert(0, "analysis/limit-page")
from measure import *
W = sys.argv[1]; L, E, T, _ = loud(WEBM); start = {i: T[i - 1][0] - 1 for i in range(1, 25)}; N = []
for i in range(1, 25):
    x = np.load(f"{W}/s{i}.npy"); k = len(x) // 2205; e = dB((x[:k * 2205].reshape(k, 2205, 2).astype(float) ** 2).mean(1)); two = i == 12
    for c in (0, 1):
        on = np.flatnonzero(e[:, c] > -70)
        if len(on) == 0 or (two and c): continue
        for q in np.split(on, np.flatnonzero(np.diff(on) * .05 >= 2) + 1):
            if len(q) >= 10: N.append([i, c, q[0] * .05, (q[-1] + 1) * .05])
cnt = {}
for n in N: cnt[n[0]] = cnt.get(n[0], 0) + 1
seen = {}
for n in N:
    i, c = n[:2]
    if cnt[i] == 1: n.append(str(i))
    elif c == 0: n.append(f"{i} left")
    else: seen[i] = seen.get(i, 0) + 1; n.append(f"{i} right {seen[i]}")
print(f"SOUNDS, channel by channel (over -70 dB, joined over gaps under 2 s): {len(N)}")
for i, c, a, b, n in N: print(f"  {n:10s} {S(start[i] + a)} to {S(start[i] + b)}, {b - a:5.2f} s, {'both' if i == 12 else 'left' if c == 0 else 'right'}, {dB((np.load(f'{W}/s{i}.npy')[int(a * R):int(b * R), c].astype(float) ** 2).mean()):.1f} dB")
def wave(n, pad=0.): i, c, a, b, _ = n; x = np.load(f"{W}/s{i}.npy")[:, c]; return x[max(0, int((a - pad) * R)):int((b + pad) * R)].astype(np.float32)
def spec(x, h=882):
    f, t, Z = stft(x, R, "hann", 2048, 2048 - h); return np.log10(np.array([v.mean(0) for v in np.array_split(np.abs(Z[2:372]) ** 2, 60)]) + 1e-8)
def lay(A, B):
    if A.shape[1] > B.shape[1]: A, B = B, A
    n = A.shape[1]; A = A - A.mean(1, keepdims=True); num = sum(fftconvolve(B[k], A[k][::-1], "valid") for k in range(len(A))); cs = np.cumsum(np.c_[np.zeros(len(B)), B], 1); c2 = np.cumsum(np.c_[np.zeros(len(B)), B * B], 1); v = (c2[:, n:] - c2[:, :-n] - (cs[:, n:] - cs[:, :-n]) ** 2 / n).sum(0); return (num / np.sqrt((A * A).sum()) / np.sqrt(v.clip(1e-3 * v.max()))).max()
P = [spec(wave(n)[int(.1 * R):-int(.2 * R)]) for n in N]; Q = [spec(wave(n, .1)) for n in N]; o = []
for i in range(len(N)):
    for j in range(i + 1, len(N)): a, b = (i, j) if P[i].shape[1] <= P[j].shape[1] else (j, i); o.append((lay(P[a], Q[b]), i, j))
o.sort(reverse=True); print(f"\nEVERY PAIR AS SPECTROGRAMS: {len(o)} pairs, middle likeness {np.median([v[0] for v in o]):.2f}. The 16 best:")
for v, i, j in o[:16]: d = [N[k][3] - N[k][2] for k in (i, j)]; print(f"  {N[i][4]} and {N[j][4]}: {v:.3f}, lengths {d[0]:.2f} and {d[1]:.2f}, starts {start[N[j][0]] + N[j][2] - start[N[i][0]] - N[i][2]:.2f} s apart{'  SAME SOUND AGAIN' if v >= .85 and abs(d[0] - d[1]) <= .2 else ''}")
print("\nSOUND 12 AND THE LEFT OF 16"); A = next(n for n in N if n[4] == "12"); B = next(n for n in N if n[4] == "16 left"); a, b = wave(A).astype(float), wave(B, .5).astype(float)
G1, G2 = spec(a[int(.1 * R):-int(.3 * R)].astype(np.float32), 128), spec(b.astype(np.float32), 128); m = G1.shape[1]; G = G1 - G1.mean(1, keepdims=True); num = sum(fftconvolve(G2[k], G[k][::-1], "valid") for k in range(60)); j = int(num.argmax()); d = j * 128 / R - .5 - .1; far = start[B[0]] + B[2] - start[A[0]] - A[2] + d; print(f"  the left of 16 comes {far:.3f} s after sound 12 by the spectrograms")
off = int(round((d + .5) * R)); lowp = butter(4, 1500, fs=R, output="sos"); fa, fb = sosfiltfilt(lowp, a), sosfiltfilt(lowp, b)
def piece(t, wrong=0., n=2.):
    p = fa[int(t * R):int((t + n) * R)]; k = off + int((t + wrong) * R); w = 882; q = fb[k - w:k + len(p) + w]; c = fftconvolve(q, p[::-1], "valid"); e = np.r_[0, np.cumsum(q * q)]; e = e[len(p):] - e[:-len(p)]; c = c / np.sqrt(e * (p @ p)); z = int(np.abs(c).argmax()); return c[z], (z - w) * 1000 / R
print("  2-second pieces of 12, best likeness of the waves within 20 ms (to 1,500 Hz), and where in ms:", "; ".join("%d s %.2f at %+.1f" % (t, *piece(t)) for t in range(1, 57, 3))); print("  the same 2 s wrong:", " ".join("%.2f" % piece(t, 2.)[0] for t in range(1, 55, 3)))
def lines(x, a0, b0): y = x[int(a0 * R):int(b0 * R)]; N_ = len(y); G = np.abs(np.fft.rfft(y * np.blackman(N_), 1 << 18)) * 2 / (N_ * .42); F = np.fft.rfftfreq(1 << 18, 1 / R); m = (F > 60) & (F < 140); f = F[m][G[m].argmax()]; return f, [20 * np.log10(G[abs(F - k * f) < 6].max()) for k in range(1, 12)]
for n, x, s in (("12", a, 0), ("left of 16", b, .5 + d)):
    for u in (2, 34): f, l = lines(x, u + s, u + 5 + s); print(f"  {n}, seconds {u} to {u + 5} of it: tone {f:.2f} Hz, level of it and its multiples 1 to 11, dB of the limit:", [round(v) for v in l])
    print(f"    highest value {np.abs(x).max():.3f}; loudness in the quiet part (2 to 7 s) {dB((x[int((2 + s) * R):int((7 + s) * R)] ** 2).mean()):.1f} dB, in the burst from 28 to 32 s {dB((x[int((28.5 + s) * R):int((32 + s) * R)] ** 2).mean()):.1f} dB")
print("\nTHE PICTURE OF THE MP4: steps with any change, average and largest"); p = frames(MP4).astype(int); q = np.abs(np.diff(p, axis=0)); st = np.flatnonzero(q.max((1, 2, 3)) > 0) + 1; big = [i for i in st if q[i - 1].max() > 2]
print("  over 2 levels:", [(int(i), round(q[i - 1].mean(), 2), int(q[i - 1].max())) for i in big], "| of 2 levels or less:", len(st) - len(big), "from frame", min(set(st) - set(big)), "to", max(st)); m = p.mean((1, 2, 3)); print("  average brightness in frames 0 to 2, 3 to 14, 15 to 59, 60 to 99:", [round(m[a:b].mean(), 2) for a, b in ((0, 3), (3, 15), (15, 60), (60, 100))], "| whole pictures (key frames) at", [i for i, l in enumerate(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "frame=pict_type", "-of", "csv=p=0", MP4], capture_output=True, text=True).stdout.split()) if l.startswith("I")])
