"""L1: do BRINE's frames carry the dots of the BRILL videos? Offset from colours, then likeness of patterns at the calculated number and at others.
nice PYTHON -B analysis/lost-frames/brine.py > analysis/lost-frames/brine.txt   (after harvest.py brill)"""
from lib import *
B = np.load(WORK + "brill.npz"); num = B["where"]; row = {int(n): i for i, n in enumerate(num)}; col = B["c"].astype(float)
def pat(y): return pattern(np.repeat(y[:, None], 1, 1))
P = pat(B["y"])                                                    # 29,158 x 2,500, 300 MB
L = glob.glob("one-offs/second-channel/*BRILL 49999-D9X9*.webm")[0]
lv = np.concatenate(list(pieces(L))); ln = np.array([int(38 * k / 30 + .35) for k in range(len(lv))]); LP = pattern(lv); lrow = {int(n): i for i, n in enumerate(ln)}; lc = np.median(lv.reshape(len(lv), 3, -1), 2)
F = {int(re.search(r"(\d+)", os.path.basename(f))[1]): f for f in glob.glob("brine/*.webm")}; M = {int(re.search(r"(\d+)", os.path.basename(f))[1]): f for f in glob.glob("archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/*.mp4")}
def test(name, v, first, rows, R, C, off):
    c = np.median(v.reshape(len(v), 3, -1), 2); q = pattern(v)
    if off is None:
        best = []
        for o in np.arange(-6, 6.01, .05):
            n = first + np.floor(1.85 * np.arange(len(v)) + o).astype(int); ok = [(k, rows[x]) for k, x in enumerate(n.tolist()) if x in rows]; a, b = map(list, zip(*ok)); best.append((float((np.abs(c[a, 0] - C[b, 0]) <= 3).mean()), round(float(o), 2)))
        m = max(best)[0]; w = [o for s, o in best if s == m]; off = w[len(w) // 2]; print(f"{name}: offset from colours {off} ({w[0]} to {w[-1]}), {m:.3f} of the frames within 3 levels of brightness; middle of all offsets {np.median([s for s, o in best]):.3f}")
    n = first + np.floor(1.85 * np.arange(len(v)) + off).astype(int); r = []
    for k, x in enumerate(n.tolist()):
        if x in rows: r.append([float(q[k] @ R[rows[x + s]]) if x + s in rows else np.nan for s in (0, 1, 2, 3, 10, 1000)])
    r = np.array(r); print(f"  {len(r)} frames; middle likeness 0, 1, 2, 3, 10, 1000 away {np.round(np.nanmedian(r, 0), 3).tolist()}; own number best in {(r[:, 0] >= np.nanmax(r[:, 1:], 1)).mean():.3f}; own 0.3 or more in {(r[:, 0] >= .3).mean():.3f}", flush=True)
    return off, q
off = {}
for tag, S in (("WebM", F), ("MP4", M)):
    for b in (0, 1, 2):
        v = np.concatenate(list(pieces(S[b]))); off[b], q = test(f"BRINE {b} {tag} against the saved videos", v, 10000 * b, row, P, col, None)
        hi = 0; H = 0
        for i in range(0, len(q), 500): x = q[i:i + 500] @ P.T; H += int((x.max(1) >= .5).sum()); hi = max(hi, float(x.max()))
        print(f"  against all {len(P)} saved videos wherever they stand: highest likeness {hi:.3f}; frames with a likeness of 0.5 or more to any: {H}")
    for b in (2, 3, 4):
        v = np.concatenate(list(pieces(S[b]))); test(f"BRINE {b} {tag} against the long BRILL 49999", v, 10000 * b, lrow, LP, lc, None)
test("CONTROL, must be the same: BRILL 49999 at 38 a second", lv[:0], 0, row, P, col, 0) if 0 else None
r = np.array([[LP[lrow[n]] @ P[row[n + s]] if n + s in row else np.nan for s in (0, 1, 2, 3, 10, 1000)] for n in ln.tolist() if n in row]); print(f"CONTROL that must be found, BRILL 49999 against the saved videos: {len(r)} frames, {np.round(np.nanmedian(r, 0), 3).tolist()}, own number best in {(r[:, 0] >= np.nanmax(r[:, 1:], 1)).mean():.3f}")
for lo, hi in ((0, 21001), (21002, 29273)):
    w = [i for i, n in enumerate([n for n in ln.tolist() if n in row]) if lo <= n <= hi]; print(f"  numbers {lo} to {hi}: {np.median(r[w, 0]):.3f}")
