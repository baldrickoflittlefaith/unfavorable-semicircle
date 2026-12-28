"""LANYARD: a new picture every three frames in the archive's copy? Later additions 3 to 5 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/thirds.py FOLDER > analysis/lanyard-page/thirds.txt
FOLDER holds LANYARD, HULL, UPRIGHT and LOVE (.mp4) from "Second YouTube" of the archive of 2023"""
import os, sys; sys.path.insert(0, "analysis/lanyard-page")
from measure import *
W = sys.argv[1]; arc = lambda n: [os.path.join(W, f) for f in sorted(os.listdir(W)) if f.lstrip("♐") == n + ".mp4"][0]
size = lambda f: int(run("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width", "-of", "csv=p=0", f).decode().strip().strip(","))
b = frames(arc("LANYARD")).astype(np.float32).mean(3); a = frames(FILE).astype(np.float32).mean(3); x = sound(FILE)
for n, q in (("archive", b), ("here", a)):
    d = np.abs(np.diff(q, axis=0)).mean((1, 2))[14:]; k = np.arange(15, 15 + len(d)); print(n, "| share of all change on arriving at frames with remainder 0, 1, 2 of 3:", [f"{100 * d[k % 3 == r].sum() / d.sum():.1f}%" for r in range(3)], "| average change", [round(float(d[k % 3 == r].mean()), 2) for r in range(3)], "| steps of 4 or more", [int((d[k % 3 == r] >= 4).sum()) for r in range(3)], "of", [int((k % 3 == r).sum()) for r in range(3)])
    for i in range(3): m = slice(i * 145, i * 145 + 145); print("   third", i + 1, [f"{100 * d[m][k[m] % 3 == r].sum() / d[m].sum():.1f}%" for r in range(3)])
    print("   first 45 steps:", " ".join(f"{v:.0f}" for v in d[:45]))
print("\nCONTROL, other MP4s of the archive")
for n in ("HULL", "UPRIGHT", "LOVE"):
    f = arc(n); q = change(frames(f, size(f))); N = list(range(2, 31)); v, z, c = lattice(q, N); o = np.argsort(-z)[:4]; print(f"  {n}: {len(q) + 1} frames; best {[(N[i], round(float(v[i]), 2), round(float(z[i]), 1)) for i in o]}; at 3: {z[1]:.1f}")
d = np.abs(np.diff(b, axis=0)).mean((1, 2)); k = np.arange(1, 450); r = max(range(3), key=lambda r: d[14:][k[14:] % 3 == r].sum()); T = [t for t in range(15, 450) if t % 3 == r]; P = np.array([b[t + 2 if t + 2 < 450 else 449] for t in T]); e = np.abs(np.diff(P, axis=0)).mean((1, 2))
print(f"\nPICTURES: {len(P)}, changes at frames {T[0]}, {T[1]}, ... {T[-1]} | difference between neighbours: smallest {e.min():.1f}, tenth {np.percentile(e, 10):.1f}, middle {np.median(e):.1f}, largest {e.max():.1f}")
F = features(x, len(b) - 14, 13)      # loudness of frame 14 on
S = [np.array([level(y[t * STEP:(t + 3) * STEP], 3 * STEP)[0] for t in T[1:]]) for y in (x, band(x, 0, 150), band(x, 2000, 3800))]; S += [np.r_[0, np.diff(s)] for s in S]
for t, dl in (("no delay", (0,)), ("delay of -3 to 3 pictures", range(-3, 4))): v, c, s = insync(e, S, dl, range(5, len(e) - 4)); print(f"  4. sound, {t}: {v:.3f}, reached by {100 * s:.1f}% of the shifts | {c.round(2).tolist()}")
M = np.abs(P[:, None] - P[None]).mean((2, 3)); i, j = np.triu_indices(len(P), 3); m = M[i, j]; o = np.argsort(m)[:6]; print(f"  5. pairs 3 or more apart: smallest {[(int(i[q]), int(j[q]), round(float(m[q]), 1)) for q in o]}, middle {np.median(m):.1f}; under the tenth of the neighbours: {(m < np.percentile(e, 10)).sum()} of {len(m)}")
print("   average difference by distance in pictures:", [round(float(np.diagonal(M, h).mean()), 1) for h in (1, 2, 3, 4, 5, 10, 20, 50, 100)])
