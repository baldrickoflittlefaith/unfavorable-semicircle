"""Lead's check of "one pattern returns every 14,130 frames through SLIM 0 to 3". Shares no code with rounds.py. Reads the WebM files; every pair of videos is scanned on its own, without joining them.
Pattern: for each frame, is the frame g later (g = 3 to 60) of the same colour (each of red, green, blue of the middle element within 1 level)? Two stretches agree when the same pairs are equal in both.
Prediction, fixed before running: if frame f of video i is place 21600 i + f of one stream with a round of 14,130, then videos i and j agree at the offsets o with 21600 (j - i) + o = a multiple of 14,130, and nowhere else.
PASS: in each of the six pairs the best offset of all (at least 1,500 shared frames) is a predicted one. Control: the second video backwards; its best must be under half the forward best.
Also: is the cloud of colours the same in all four? Counts in cubes of 10 levels compared, against STEM, DUAL 0 and CULLET 0 moved to the same middle and scale."""
import glob, itertools, subprocess, numpy as np
def frames(f, w=50):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-fps_mode", "passthrough", "-vf", "crop=20:20,format=gbrp", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    p = np.frombuffer(r, np.uint8).reshape(-1, 3, 400); return np.median(p, 2)[:, [2, 0, 1]].astype(np.int16)
V = [frames(glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*SLIM {i}-*.webm")[0])[:21600] for i in range(4)]; N = 21600; P = 14130; G = range(3, 61); n2 = 65536
def pat(v): return np.stack([np.r_[(np.abs(v[g:] - v[:-g]) <= 1).all(1), np.zeros(g, bool)] for g in G]).astype(float)
def scan(a, b):
    s = np.fft.irfft((np.conj(np.fft.rfft(a, n2)) * np.fft.rfft(b, n2)).sum(0), n2); L = np.arange(n2); L[L > n2 // 2] -= n2; m = N - np.abs(L); ok = m >= 1500
    e = m[ok] * (a.mean(1) * b.mean(1)).sum(); L = L[ok]; s = s[ok]; z = (s - e) / np.sqrt(e); o = np.argsort(-z)[:4]; return [(int(L[k]), int(round(s[k])), round(float(e[k]), 1), round(float(z[k]), 1)) for k in o]
Q = [pat(v) for v in V]; good = 0
print("equal pairs per frame:", [round(float(q.sum(0).mean()), 3) for q in Q], "\npair | predicted offsets | best offsets of all: (offset, pairs seen, expected, score)")
for i, j in itertools.combinations(range(4), 2):
    pred = [k * P - N * (j - i) for k in range(1, 7) if abs(k * P - N * (j - i)) <= N - 1500]; r = scan(Q[i], Q[j]); w = scan(Q[i], pat(V[j][::-1])); good += r[0][0] in pred
    print(f"SLIM {i}, {j} | {pred} | {r} | backwards best {w[0]}")
print("best offset is a predicted one in", good, "of 6 pairs")
for i in range(4): m = N - P; a, b = Q[i][:, :m], Q[i][:, P:]; print(f"SLIM {i} with itself one round later: seen {int((a * b).sum())}, expected {m * (a.mean(1) * b.mean(1)).sum():.1f}")
def cube(v, s=None):
    v = v - v.mean(0); v = v if s is None else v * s / np.sqrt((v ** 2).sum(1).mean()); return np.histogramdd(v, [np.arange(-105, 106, 10)] * 3)[0].ravel()
sz = float(np.sqrt(((V[0] - V[0].mean(0)) ** 2).sum(1).mean())); c = lambda a, b: round(float(np.corrcoef(a, b)[0, 1]), 3); T = cube(V[0].astype(float)); print("cloud against SLIM 0:", {f"SLIM {i}": c(T, cube(V[i].astype(float))) for i in (1, 2)}, "SLIM 3 up to frame 5,850:", c(T, cube(V[3][:5850].astype(float))), "after it:", c(T, cube(V[3][5850:].astype(float))), "| halves of SLIM 0:", c(cube(V[0][:10800].astype(float)), cube(V[0][10800:].astype(float))))
gn = np.random.default_rng(1).multivariate_normal([0, 0, 0], np.cov((V[0] - V[0].mean(0)).T), N); O = {"a plain cloud of SLIM 0's spread (ours)": c(T, cube(gn))}
for k in ("series/stem-0", "series/dual-0", "series/cullet-0"):
    try: O[k] = c(T, cube(np.fromfile(f"viewer/composites/{k}.rgb", np.uint8).reshape(-1, 3).astype(float), sz))
    except OSError: pass
print("others:", O)
