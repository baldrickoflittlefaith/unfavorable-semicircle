"""Lead's check of the table in BRILL 49999, right channel, 1:51.6 to 2:10.4, without the agent's programs.
1. The sound is read at 2,400 values a second (bands 20 to 1,150 Hz; also at wrong clocks). Rows of n values: how alike are neighbouring rows, as deviations from the mean row? For n = 60 to 76.
2. Rows of 68: for every ordered pair of places (a, b), does place b of the next row minus place b of this row follow place a of this row (modulo 256, on the circle)? Score: resultant length of the angles against 200 shuffles of place a, in standard deviations. The claim: one pair, 4 places apart, is far above all others, forwards only."""
import subprocess, numpy as np
from scipy.signal import resample_poly, firwin, fftconvolve
F = "one-offs/second-channel/♐BRILL 49999-D9X9r2QYFlc.webm"
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "111.6", "-t", "18.8", "-i", F, "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
y = fftconvolve(x, firwin(1201, [20, 1150], pass_zero=False, fs=48000), "same")
def rows(clock, phase, n):
    i = np.arange(phase, len(y) - 1, 48000 / clock); v = np.interp(i, np.arange(len(y)), y); m = len(v) // n; return v[:m * n].reshape(m, n)
def alike(M): D = M - M.mean(0); return float(np.mean([np.corrcoef(D[i], D[i + 1])[0, 1] for i in range(len(D) - 1)])), float(M.mean(0).std() / M.std())
for c in (2400, 2376, 2424): print(f"clock {c}: strength of the mean row by width:", " ".join(f"{n}:{alike(rows(c, 10, n))[1]:.2f}" for n in range(62, 75)))
best = max(range(0, 20), key=lambda p: rows(2400, p, 68).mean(0).std()); M = rows(2400, best, 68); print("place in the step", best, "of 20; rows", M.shape[0])
rng = np.random.default_rng(1)
def pairs(M, name):
    # heights to 0..256 by the range of the sound (1st to 99th hundredth); the circle forgives a wrong zero, not a wrong scale
    lo, hi = np.percentile(M, [1, 99]); B = (M - lo) / (hi - lo) * 256; A = np.exp(2j * np.pi * B / 256); n = B.shape[1]; S = np.zeros((n, n)); T = A[1:] * np.conj(A[:-1]); U = np.conj(A[:-1])
    R = np.abs(U.T @ T) / len(T); Z = np.array([np.abs(U[rng.permutation(len(U))].T @ T) / len(T) for _ in range(200)]); S = (R - Z.mean(0)) / Z.std(0); np.fill_diagonal(S, 0)
    o = np.dstack(np.unravel_index(np.argsort(-S.ravel())[:6], S.shape))[0]; print(name, "best pairs (a, b, b - a, score):", [(int(a), int(b), int((b - a) % n), round(float(S[a, b]), 1)) for a, b in o])
k = len(M); pairs(M, "first form, scale from the range, all rows:")
# Second form, written after the first showed only neighbours smeared into each other: the scale comes from the table itself (three neighbouring high columns = 255, the 28 columns of the empty part = 0, taken row by row),
# the smear between neighbours is undone with one filter fitted to nothing but the coder-free roll-off (inverse of the 1,150 Hz edge), and only pairs 3 or more places apart are ranked. Same shuffles.
m = M.mean(0); h = int(np.argmax([m[[j % 68, (j + 1) % 68, (j + 2) % 68]].sum() for j in range(68)])); G = np.roll(M.ravel(), -h + 1)[:(len(M) - 1) * 68].reshape(-1, 68)   # column 1 to 3 = the high ones
print("columns by height, 0 = first of the row:", " ".join("%d" % round(v) for v in (G.mean(0) - G[:, 36:64].mean()) / (G[:, 1:4].mean() - G[:, 36:64].mean()) * 255))
z = np.median(G[:, 36:64], 1, keepdims=True); B = np.clip((G - z) / (np.median(G[:, 1:4]) - np.median(z)) * 255, 0, 255)
def excess(B, r, label):
    B = B[r]; d = lambda a, b: np.angle(np.exp(2j * np.pi * (B[1:, b] - B[:-1, b] - a) / 256)); out = []
    for a in range(68):
        if B[:, a].std() < 12: continue
        for b in range(68):
            if min((b - a) % 68, (a - b) % 68) < 3 or B[:, b].std() < 12: continue
            f = lambda v: np.abs(np.exp(1j * d(v, b)).mean()); q = [f(B[rng.permutation(len(B) - 1), a]) for _ in range(200)]; e = np.exp(1j * d(B[:-1, a], b)).mean(); out.append(((abs(e) - np.mean(q)) / np.std(q), a, b, abs(e), np.angle(e) * 128 / np.pi))
    out.sort(reverse=True); print(label, len(out), "pairs; best (score, a, b, resultant, centre):", [(round(o[0], 1), o[1], o[2], round(o[3], 2), round(o[4])) for o in out[:4]], "| (24, 28):", [(n + 1, round(o[0], 1)) for n, o in enumerate(out) if o[1:3] == (24, 28)])
for r, l in ((slice(200, 400), "rows 200 to 400:"), (slice(400, 200, -1), "the same read upwards:"), (slice(0, 200), "rows 0 to 200:"), (slice(400, 650), "rows 400 to 650:")): excess(B, r, l)
# Third form, after the second: places that hardly vary fill the ranking (they agree with anything). The lowest byte of an offset and of a size must vary widely, so only places with a spread over 40 of 255 are compared, at every place in the step (20), rows 200 to 400.
print("third form: rank and score of (24, 28) among pairs of widely varying places, by place in the step")
def third(phase, back=False, w=68):
    M = rows(2400, phase, w); m = M.mean(0); h = int(np.argmax([m[[j % w, (j + 1) % w, (j + 2) % w]].sum() for j in range(w)])); G = np.roll(M.ravel(), -h + 1)[:(len(M) - 1) * w].reshape(-1, w)
    z = np.median(G[:, 36:64], 1, keepdims=True); B = np.clip((G - z) / (np.median(G[:, 1:4]) - np.median(z)) * 255, 0, 255)[200:400]; B = B[::-1] if back else B; ok = [c for c in range(w) if B[:, c].std() > 40]; out = []
    for a in ok:
        for b in ok:
            if min((b - a) % w, (a - b) % w) < 3: continue
            e = lambda v: np.exp(2j * np.pi * (B[1:, b] - B[:-1, b] - v) / 256).mean(); q = [abs(e(B[rng.permutation(len(B) - 1), a])) for _ in range(300)]; out.append(((abs(e(B[:-1, a])) - np.mean(q)) / np.std(q), a, b, np.angle(e(B[:-1, a])) * 128 / np.pi))
    out.sort(reverse=True); return ok, out
for ph in range(0, 20, 2):
    ok, o = third(ph); _, u = third(ph, True); t = lambda o: [(n + 1, round(float(v[0]), 1), round(float(v[3]))) for n, v in enumerate(o) if v[1] in (23, 24, 25) and v[2] in (27, 28, 29) and v[2] - v[1] == 4][:2]
    print(f"place {ph:2d}: varying places {ok}; {len(o)} pairs; best {[(round(float(v[0]), 1), v[1], v[2]) for v in o[:3]]}; size to offset (rank, score, centre) {t(o)}; upwards best {round(float(u[0][0]), 1) if u else '-'}, size to offset {t(u)}")
