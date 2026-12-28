"""Every main figure of the SLIM page, measured again from the four saved WebM files by a program that uses none of the earlier ones.
    nice PYTHON -B analysis/slim-page/measure.py > analysis/slim-page/measure.txt       (from the project folder; numpy, ffmpeg, ffprobe)"""
import glob, hashlib, itertools, subprocess
import numpy as np
F = [glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*SLIM {i}-*.webm")[0] for i in range(4)]
run = lambda *a: subprocess.run(a, capture_output=True, check=True).stdout
print("1. FILES")
C, inside = [], []
for i, f in enumerate(F):
    info = run("ffprobe", "-v", "error", "-count_frames", "-show_entries", "stream=codec_name,width,height,avg_frame_rate,nb_read_frames,sample_rate,channels:format=duration,size", "-of", "compact=p=0:nk=0", f).decode().split()
    px = np.frombuffer(run("ffmpeg", "-v", "error", "-i", f, "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"), np.uint8).reshape(-1, 50, 50, 3)
    m = np.median(px[:, 5:45, 5:45].reshape(len(px), -1, 3), 1); C.append(px[:, 5:45, 5:45].reshape(len(px), -1, 3).mean(1)); far = np.abs(px.astype(np.int16) - m[:, None, None].astype(np.int16)).max(3)
    print(f"SLIM {i}", *info); print(f"   picture elements over 8 levels from the frame's middle colour: median frame {np.median((far > 8).mean((1, 2))):.2%}, 95% of frames under {np.percentile((far > 8).mean((1, 2)), 95):.2%} | frames whose colour is within 1 level of the one before: {(np.linalg.norm(np.diff(C[-1], axis=0), axis=1) < 1).mean():.2%}")
C = [c - c.mean(0) for c in C]; N = len(C[0])
print("\n2. IS A STRETCH OF ONE VIDEO SENT AGAIN, TURNED? Only distances between frames 1 to 40 apart are compared, which no turn or mirror changes.")
D = [np.stack([(d := np.linalg.norm(c[k:N - 40 + k] - c[:N - 40], axis=1)) - d.mean() for k in range(1, 41)]) for c in C]
def best(a, b, skip=False):
    n = 65536; s = np.fft.irfft((np.conj(np.fft.rfft(a, n)) * np.fft.rfft(b, n)).sum(0), n); L = np.arange(n); L[L > n // 2] -= n; m = a.shape[1] - np.abs(L); ok = m > 1000
    if skip: ok &= L > 0
    z = s[ok] / np.sqrt(m[ok]); z /= 1.4826 * np.median(np.abs(z)); o = np.argsort(-z)[:2]; return [(int(L[ok][k]), round(float(z[k]), 1)) for k in o]
print("   the two best offsets, each with its score in units of the usual spread")
for i, j in itertools.combinations(range(4), 2):
    bw = C[j][::-1]; R = np.stack([(d := np.linalg.norm(bw[k:N - 40 + k] - bw[:N - 40], axis=1)) - d.mean() for k in range(1, 41)]); print(f"   SLIM {i} and {j}: forwards {best(D[i], D[j])} | second one backwards {best(D[i], R)}")
for i in range(4): print(f"   SLIM {i} with itself, later: {best(D[i], D[i], True)}")
print("\n3. THE TURN")
O = 5850; a = C[0][:N - O]; b = C[3][O:]; n = len(a); a = a - a.mean(0); b = b - b.mean(0); print("   shared frames", n, f"= {n / N:.1%} of each video, {n / 30:.1f} s")
def turn(p, q):
    u, s, vt = np.linalg.svd(q.T @ p); d = np.sign(np.linalg.det(u @ vt)); return u @ vt, u @ np.diag([1, 1, d]) @ vt, d   # best turn or mirror; best true turn
def say(R):
    ang = np.degrees(np.arccos((np.trace(R) - 1) / 2)); ax = np.array([R[1, 2] - R[2, 1], R[2, 0] - R[0, 2], R[0, 1] - R[1, 0]]); ax /= np.linalg.norm(ax); g = np.degrees(np.arccos(abs(ax.sum()) / 3 ** .5)); return f"angle {ang:.1f}, axis in red, green, blue {ax.round(2)}, {g:.0f} degrees from the grey axis"
cor = lambda x, y: float(np.corrcoef(x.ravel(), y.ravel())[0, 1]); rms = lambda x: float(np.sqrt((x ** 2).sum(1).mean()))
h = n // 2; Rm, R, d = turn(a, b); print("   all frames:", say(R), "| best fit is a", "turn" if d > 0 else "mirror", f"| correlation {cor(a, b @ R):.3f}")
for nm, fit, tst in (("first half, tested on second", slice(0, h), slice(h, n)), ("second half, tested on first", slice(h, n), slice(0, h))): r = turn(a[fit], b[fit])[1]; print(f"   {nm}: {say(r)} | correlation {cor(a[tst], b[tst] @ r):.3f}")
print("   no turn at all: correlation %.3f" % cor(a, b))
bs = np.random.default_rng(1); v = []
for _ in range(400): k = (bs.integers(0, n // 100, n // 100)[:, None] * 100 + np.arange(100)).ravel(); v.append(np.degrees(np.arccos((np.trace(turn(a[k], b[k])[1]) - 1) / 2)))
print("   angle over 400 redrawings of blocks of 100 frames: %.1f to %.1f (middle 95%%)" % tuple(np.percentile(v, [2.5, 97.5])))
# best mirror: flip the weakest direction
u, s, vt = np.linalg.svd(b.T @ a); M = u @ np.diag([1, 1, -np.sign(np.linalg.det(u @ vt))]) @ vt; print("   best mirror instead: correlation %.3f" % cor(a, b @ M))
for o in (-2, -1, 1, 2): x, y = (C[0][:N - O - 2], C[3][O + o:][:N - O - 2]); r = turn(x[:h], y[:h])[1]; print(f"   offset {O + o}: correlation on the second half {cor(x[h:], y[h:] @ r):.3f}")
g = np.ones(3) / 3 ** .5; best_h = max((cor(a, b @ (np.cos(t) * np.eye(3) + np.sin(t) * np.array([[0, -g[2], g[1]], [g[2], 0, -g[0]], [-g[1], g[0], 0]]) + (1 - np.cos(t)) * np.outer(g, g))), np.degrees(t)) for t in np.radians(np.arange(0, 360, 1))); print("   the best turn about the grey axis (a change of hue): correlation %.3f at %d degrees" % best_h)
B = b @ R; w, V = np.linalg.eigh((a.T @ B + B.T @ a) / 2 / n); V = V[:, ::-1]; w = w[::-1]; sa, sb = (a @ V).std(0), (B @ V).std(0)
print("\n4. SIZE AND NOISE, in levels (standard deviation), along the three main directions of the shared part")
print("   SLIM 0", sa.round(1), "| SLIM 3 turned back", sb.round(1), "| ratio", (sb / sa).round(2)); print("   shared part", np.sqrt(w).round(1), "| left over in SLIM 0", np.sqrt(sa ** 2 - w).round(1), "| left over in SLIM 3", np.sqrt(sb ** 2 - w).round(1))
print("   distance between the two copies of a point, median %.1f; between two random points of SLIM 0, %.1f" % (np.median(np.linalg.norm(a - B, axis=1)), np.median(np.linalg.norm(a - a[bs.permutation(n)], axis=1))))
print("   whole length of the averaged shape, 1st to 99th percentile, three directions", np.sort(np.ptp(np.percentile((a + B) / 2 @ V, [1, 99], axis=0), axis=0)).round(0))
A = (a + B) / 2; print("   averaged: median distance to the next point %.1f, to a random one %.1f" % (np.median(np.linalg.norm(np.diff(A, axis=0), axis=1)), np.median(np.linalg.norm(A - A[bs.permutation(n)], axis=1))))
print("\n5. THE FOUR CLOUDS, spread along their own three main directions, mean colour")
for i in range(4): print(f"   SLIM {i}", np.sqrt(np.linalg.eigvalsh(np.cov(C[i].T)))[::-1].round(1), "| share within 2 levels of the frame three later: %.2f%%; random pairs %.2f%%" % (100 * (np.linalg.norm(C[i][3:] - C[i][:-3], axis=1) < 2).mean(), 100 * (np.linalg.norm(C[i] - C[i][bs.permutation(N)], axis=1) < 2).mean()))
print("   threes: share of threes whose point (row 1, 2, 3) is within 2 levels of a point (column) of the next three, by first frame")
for i in range(4):
    for s0 in range(3):
        t = C[i][s0:s0 + (N - s0) // 3 * 3].reshape(-1, 3, 3); print(f"   SLIM {i} from frame {s0}: " + " | ".join(" ".join("%.1f%%" % (100 * (np.linalg.norm(t[:-1, p] - t[1:, q], axis=1) < 2).mean()) for q in range(3)) for p in range(3)))
print("\n6. THE SLOW WAVE"); T = np.arange(N); P = np.arange(300, 400, .1)
for i in range(4): s = np.array([np.abs(np.exp(-2j * np.pi * T / p) @ C[i]) for p in P]) * 2 / N; k = (s ** 2).sum(1).argmax(); print(f"   SLIM {i}: strongest period {P[k]:.1f} frames = {P[k] / 30:.2f} s, size in red, green, blue {s[k].round(1)} levels; median over the other periods {np.median(s, 0).round(1)}")
print("\n7. SOUND")
for i, f in enumerate(F):
    x = np.frombuffer(run("ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"), "<f4").reshape(-1, 2) * 128
    for c, nm in enumerate(("left", "right")):
        y = x[:, c].astype(float); m = len(y) // 44100; z = y[:m * 44100].reshape(m, -1); t = np.arange(44100) / 44100
        line = lambda q: 2 * np.abs(z @ np.exp(-2j * np.pi * q * t)) / 44100
        on = line(71.25); off = np.median([line(q) for q in (61, 66, 76, 81)], 0); lag = {}
        for l in (1.9, 3.8): r = round(l * 44100); lag[l] = cor(y[:-r], y[r:])
        print(f"   SLIM {i} {nm:5s}: md5 {hashlib.md5(x[:, c].tobytes()).hexdigest()[:8]} | {len(y) / 44100:.2f} s | seconds with a line at 71.25 Hz ten times its surroundings: {(on > 10 * off).sum()} of {m} | likeness with itself 1.9 s later {lag[1.9]:.3f}, 3.8 s later {lag[3.8]:.3f}")
print(f"   numbers in 720.09 s at 71.25 a second: {720.09 * 71.25:.0f} = {720.09 * 142.5:.0f} bytes; played at 8,000 a second {720.09 * 71.25 / 8000:.1f} s, at 44,100 {720.09 * 71.25 / 44100:.2f} s")
