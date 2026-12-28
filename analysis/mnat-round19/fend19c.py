"""Test 2c of CHECKS.txt: the squares of FEND off the sheet that the calculated list lacks.   PY -B fend19c.py DUALFACES_WORK OLDBLENDER_WORK FOLDER_WITH_pieces-off.npy > fend19c.txt"""
from fend19b import *
print("\n2c"); y = np.load(sys.argv[3] + "/pieces-off.npy"); on = np.load(sys.argv[3] + "/pieces-on.npy"); print("list with the option on", len(on), "off", len(y)); ey = T.query(y, workers=2)[0]
for lim in (8, 12):
    a = np.flatnonzero(em > lim); B = x[ex > lim]; d = cKDTree(B).query(m[a])[0]; rest = a[d > 3]; F = y[ey > lim]
    print(f"limit {lim}: rest {len(rest)}; within 2, 3 levels of the list with the option off: %.3f %.3f; turned by half %.3f; mirrored in red %.3f, in green %.3f; blue + 8 %.3f, - 8 %.3f" % tuple([(cKDTree(F).query(m[rest])[0] <= q).mean() for q in (2, 3)] + [(cKDTree(c).query(m[rest])[0] <= 3).mean() for c in (np.c_[255 - F[:, 0], 255 - F[:, 1], F[:, 2]], np.c_[255 - F[:, 0], F[:, 1:]], np.c_[F[:, 0], 255 - F[:, 1], F[:, 2]], F + [0, 0, 8], F - [0, 0, 8])]))
    print("   all of FEND's off the sheet, within 3 of the list with the option off: %.3f; the off-sheet squares before the stop, option off: near one of FEND's %.3f" % ((cKDTree(F).query(m[a])[0] <= 3).mean(), (cKDTree(m[a]).query(F[(F[:, 0] < 127)])[0] <= 3).mean()))
    t = cKDTree(m[rest]); lab = -np.ones(len(rest), int); n = 0
    for i in range(len(rest)):
        if lab[i] < 0:
            st = [i]; lab[i] = n
            while st:
                for k in t.query_ball_point(m[rest[st.pop()]], 4):
                    if lab[k] < 0: lab[k] = n; st.append(k)
            n += 1
    c = np.bincount(lab); print("   pieces of the rest (steps up to 4 levels):", n, "| largest:", "; ".join("%d squares about red %.0f, green %.0f, blue %.0f, %.0f%% above the sheet's blue" % (c[k], *m[rest[lab == k]].mean(0), 100 * (dm[rest[lab == k]] > 0).mean()) for k in np.argsort(-c)[:6]))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
if len(sys.argv) > 4:
    a, b = np.flatnonzero(em > 8), np.flatnonzero(ex > 8); b = b[b < STOP]; fig, ax = plt.subplots(1, 3, figsize=(13, 4.6), facecolor="white"); E = [0, 255, 255, 0]
    ax[0].imshow(C3[..., 2], extent=E, cmap="gray"); ax[0].set_title("Chart 3: blue as brightness")
    for q, p, n in ((1, m[a], "FEND: %d squares away from the sheet" % len(a)), (2, x[b], "Calculated by Blender's Remesh: %d" % len(b))): ax[q].imshow(C3[..., 2], extent=E, cmap="gray", alpha=.35); s = ax[q].scatter(p[:, 0], p[:, 1], c=p[:, 2], s=2, cmap="viridis", vmin=120, vmax=165); ax[q].set_title(n)
    for v in ax: v.set_xlim(0, 255); v.set_ylim(255, 0); v.set_xlabel("red"); v.set_ylabel("green")
    plt.tight_layout(); plt.colorbar(s, ax=ax, label="blue of the square", fraction=.02); plt.savefig(sys.argv[4], dpi=80)
