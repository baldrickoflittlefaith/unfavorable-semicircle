"""clean_read.py: CLEAN's right channel read as 8-bit unsigned text at 300 bytes a second.
Decodes each CLEAN video, folds it in 21-byte cycles, restores the one harmonic (10/21 of the byte rate) that the resampler weakens (two numbers,
fitted only so that each run of three marks is level), and looks for any stretch of 210 bytes that does not hold the same cycle."""
import sys, pathlib, numpy as np
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H)); from textread import values
P = H.parents[1]; files = sorted((P/"archive-org/unfavorablesemicircle_201912/youtube2").glob("♐CLEAN [0-9]*.webm"))
n = np.arange(21); B = np.c_[np.cos(2*np.pi*10*n/21), np.sin(2*np.pi*10*n/21)]
def restore(m):
    rows, rhs = [], []
    for g in ((0, 1, 2), (14, 15, 16)):
        for i, j in ((g[0], g[1]), (g[1], g[2])): rows.append(B[i]-B[j]); rhs.append(m[j]-m[i])
    return m + B @ np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]
def cycle(seg):
    m = np.array([np.median(seg[i::21]) for i in range(21)]); low = m < 70
    s = [i for i in range(21) if all(low[(i+k) % 21] for k in range(3)) and not any(low[(i+k) % 21] for k in range(3, 14))]
    return (np.roll(m, -s[0]), s[0]) if len(s) == 1 else (None, None)
ref = None
for f in files:
    v, ph = values(str(f), 1, 300, ph=.875); name = f.name.split("-")[0]
    loud = np.abs(v - 128) > 3
    first, last = np.nonzero(loud)[0][[0, -1]]
    m = np.median([c for c in (cycle(v[i:i+210])[0] for i in range(first+210, last-420, 2100)) if c is not None], axis=0)
    if ref is None: ref = m
    odd = []
    for i in range(first, last-209, 105):
        seg = v[i:i+210]
        r = min(np.sqrt(np.median((seg - np.roll(ref, s)[np.arange(210) % 21])**2)) for s in range(21))
        if r > 3: odd.append((i, round(float(r), 1)))
    w = restore(m)
    print(name, "bytes", len(v), "sound from byte", first, "to", last, "| text", repr("".join(chr(int(round(x))) for x in w)), "| differs from CLEAN 0 by at most %.2f" % np.abs(m-ref).max(), "| stretches unlike the cycle:", len(odd), odd[:12], flush=True)
    print("  values", np.round(w, 2).tolist())
    np.save(sys.argv[1] + "/" + name[1:].replace(" ", "") + ".npy", v)
# stricter: every single 21-byte cycle against the cycle, best rotation (the loop restarts 13 places on every 2,029 bytes, so rotation must be free),
# mean (not median) error, so that a few changed letters show
rot = np.array([np.roll(ref, s) for s in range(21)])
for f in files:
    name = f.name.split("-")[0]; v = np.load(sys.argv[1] + "/" + name[1:].replace(" ", "") + ".npy")
    k = len(v) // 21; A = v[:k*21].reshape(k, 21)
    e = np.sqrt(((A[:, None, :] - rot[None])**2).mean(2)).min(1); loud = np.abs(A - 128).mean(1) > 3; i = np.nonzero(loud)[0]; bad = i[e[i] > 4]
    # join neighbouring bad cycles into stretches
    runs = []
    for c in bad:
        if runs and c - runs[-1][1] <= 1: runs[-1][1] = c
        else: runs.append([c, c])
    print(name, "cycles with sound", len(i), "| error median %.2f, 99th percentile %.2f" % (np.median(e[i]), np.percentile(e[i], 99)), "| cycles over 4:", len(bad), "| longest run", max((b-a+1 for a, b in runs), default=0))
    gaps = np.diff([a for a, b in runs]) * 21 if len(runs) > 1 else []
    print("  bad cycles come every (bytes):", sorted(set(np.round(np.array(gaps)/21).astype(int)*21))[:12] if len(gaps) else "-", "| first at bytes", [int(a*21) for a, b in runs[:8]])
    for frac in (.10, .50, .85):
        c = int(frac * len(v) // 21); good = [j for j in range(c, c+10) if e[j] < 4]
        s = int(np.argmin(((A[good[0]][None] - rot)**2).sum(1))); m = np.median([np.roll(A[j], -int(np.argmin(((A[j][None]-rot)**2).sum(1)))) for j in good], 0)
        w = restore(m); print("  at %.2f: %r from %d cycles, within %.2f of CLEAN 0" % (frac, "".join(chr(int(round(x))) for x in w), len(good), np.abs(m-ref).max()))
