"""upright_half.py : UPRIGHT lined up in steps of 1, 1/2, 1/4 pixel (mnat's method, upright.rs, MIT, Copyright (c) 2026 MaheshNat), laid on DELOCK as a tile of 39. Marks: CHECKS.txt, step 6"""
import sys; sys.path.insert(0, "../families/lock-links")
from common import *
from scipy.ndimage import shift
U = frames(find("*UPRIGHT*")).astype(float); D = frames(find("*DELOCK*")).astype(float); d = D.mean(0); print(len(U), "frames of UPRIGHT", U.shape[1:], "|", len(D), "of DELOCK", D.shape[1:])
co = lambda a, b: float(np.corrcoef(a.ravel(), b.ravel())[0, 1])
def align(F, st, rounds=5):
    if not st: return F.mean(0), np.zeros((len(F), 2))
    r = np.arange(-int(3.5 / st), int(3.5 / st) + 1) * st; G = [(y, x) for y in r for x in r]; A = F.mean(0); c = (slice(4, -4),) * 2; B = np.zeros((len(G), len(F), (F.shape[1] - 8) ** 2), "f4")
    for k, s in enumerate(G): b = np.array([shift(f, s, order=1, mode="nearest")[c].ravel() for f in F]); b -= b.mean(1)[:, None]; B[k] = b / np.maximum(np.linalg.norm(b, axis=1), 1e-9)[:, None]
    for _ in range(rounds): t = A[c].ravel(); t = t - t.mean(); k = (B @ t.astype("f4")).argmax(0); A = np.mean([shift(f, G[i], order=1, mode="nearest") for f, i in zip(F, k)], 0)
    return A, np.array([G[i] for i in k])
def tile(a, n=39): e = np.linspace(0, len(a), n + 1); W = np.array([[max(0, min(j + 1, e[i + 1]) - max(j, e[i])) for j in range(len(a))] for i in range(n)]); return W @ a @ W.T / W.sum(1).mean() ** 2
def lay(P, t): n = len(t); T = np.tile(t, (3, 3)); return max((co(P, T[y:y + len(P), x:x + len(P)]), y, x) for y in range(n) for x in range(n))
R = {}
for st in (0, 1, .5, .25):
    A, s = align(U, st); R[st] = A; r = lay(A, tile(d)); w = {q: round(lay(A, tile(f(d)))[0], 3) for q, f in ways.items() if q != "turned 0"}; pr = [round(co(A[k:], A[:-k]), 3) for k in (38, 39, 40)]; print("step %-4s likeness with DELOCK %.3f at %s | best turned or mirrored %.3f | against itself 38, 39, 40 down %s | slides used: %.2f pixels rms" % (st, r[0], r[1:], max(w.values()), pr, np.sqrt((s ** 2).mean())), flush=True)
# between the bars: seconds of DELOCK
A = R[.5]; _, y, x = lay(A, tile(d)); far = D.max(0) < 0; pk = D.max(0) > 100; from scipy.ndimage import distance_transform_edt as edt
dist = edt(~np.tile(pk, (3, 3)))[100:200, 100:200] if pk.shape == (100, 100) else edt(~pk); keep = np.tile(tile((dist < 4).astype(float)), (3, 3))[y:y + 50, x:x + 50] < .05; print("pixels away from the bars:", int(keep.sum()), "of 2500"); fps = len(D) / 173. if False else None
import subprocess; fps = eval(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", find("*DELOCK*")], capture_output=True, text=True).stdout.strip().strip(","))
n = int(len(D) / fps); Sx = [tile(D[int(k * fps):int((k + 1) * fps)].mean(0)) for k in range(n)]; T = lambda t, dy=0, dx=0: np.tile(t, (3, 3))[(y + dy) % 39:(y + dy) % 39 + 50, (x + dx) % 39:(x + dx) % 39 + 50][keep]
for a, b, h in (("frames 1 to 180", "the rest", 0), ("the rest", "frames 1 to 180", 1)):
    P = [align(U[:180], .5)[0][keep], align(U[180:], .5)[0][keep]]; P = P[::-1] if h else P; v = np.array([co(P[0], T(t)) for t in Sx]); u = np.array([co(P[1], T(t)) for t in Sx]); k = int(np.nanargmax(v)); wr = [co(P[1], T(Sx[k], i, j)) for i in range(-19, 20, 2) for j in range(-19, 20, 2) if max(abs(i), abs(j)) > 5]; print("chosen on %s: second %d (%.3f); on %s the same second %.3f, place %d of %d; seconds 0 to 2 there: %s; that second slid away: highest %.3f; median of all seconds %.3f" % (a, k, v[k], b, u[k], 1 + (u > u[k]).sum(), n, np.round(u[:3], 3), max(wr), np.nanmedian(u)))
