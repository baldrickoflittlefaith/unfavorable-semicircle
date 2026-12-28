"""MOTH's order of reading, calculated from the way Blender cuts faces, and the place of every frame inside its square of the chart. Marks in CHECKS.txt. The chain of tools (grid, Subdivide, Split,
Subdivide three times) is mnat's, 25 December 2026; the code is this project's, and no Blender is run.
Rules, from bmo_subdivide.c and bmo_dupe.c of 2.78 and from the way Blender hands out memory:  a face that is cut in four keeps its place in the list as the first quarter; the other three get new places;
the faces are cut from the last to the first;  Split copies every face in order and then deletes the old ones;  places set free are used again, the last one freed first, before the list grows."""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import pathlib, numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[3]; F = 99 * 99
def subdivide(L, free, level):                              # L: rows of (square, quarter at each level); free: places set free, in the order in which they are used again
    old = L.copy(); full = np.ones(len(L), bool); full[free] = False; faces = np.where(full)[0]; new = 3 * len(faces); grow = max(0, new - len(free)); L = np.concatenate([L, np.zeros((grow, L.shape[1]), L.dtype)])
    places = np.concatenate([free, np.arange(len(old), len(old) + grow)])[:new].astype(int); src = np.repeat(faces[::-1], 3); L[places] = old[src]; L[places, level] = np.tile([1, 2, 3], len(faces)); return L
def chain(split_after=1, rounds=4):
    L = np.zeros((F, 1 + rounds), np.int32); L[:, 0] = np.arange(F); none = np.zeros(0, int)
    for r in range(rounds):
        free = none
        if r == split_after: m = len(L); L = np.concatenate([L, L]); free = np.arange(m)[::-1]
        L = subdivide(L, free, r + 1)
    return L
if __name__ == "__main__":
    BASIC = [(54, 55, 99), (6, 99, 0), (18, 0, 99), (54, 55, 0), (18, 0, 99)]; known = []             # as on the page MOTH, found from the videos on 22 December
    for slower, back in ((1, False), (3, True), (9, False), (3, True)): known += [(slower * h, b, a) if back else (slower * h, a, b) for h, a, b in (BASIC[::-1] if back else BASIC)]
    want = np.concatenate([np.repeat((np.arange(a * 99, b * 99) if b > a else np.arange(a * 99 - 1, b * 99 - 1, -1)), h // 6) for h, a, b in known])      # the square of the chart for every six frames
    for name, s in (("grid, Subdivide, Split, Subdivide x 3", 1), ("without Split", 9), ("Split before the first Subdivide", 0), ("Split after two", 2), ("Split after three", 3)):
        q = F - 1 - chain(s)[:, 0]; best = max(((q if way else F - 1 - q) == want).mean() for way in (0, 1))                                             # square 0 of Blender is the last of the chart
        print(f"{name}: {len(q):,} faces, {6 * len(q):,} frames; places in the list with MOTH's square: {best:.6f}")
    # inside the squares: the residue of each frame against the average colour of its square, sorted by the quarter that the calculation gives it
    L = chain(); N = 6 * len(L); q = F - 1 - L[:, 0]; code = L[:, 1] * 64 + L[:, 2] * 16 + L[:, 3] * 4 + L[:, 4]
    len_ = {n: (1000000 if n != 47 else 998332) for n in range(56)}
    def video(n):
        x = np.fromfile(ROOT / f"viewer/composites/series/moth-{n}.rgb", np.uint8).reshape(-1, 3).astype(np.float32)
        if len(x) == 1000001: x = x[1:]
        return x
    chart = np.zeros((F, 3)); cn = np.zeros(F); sel = [n for n in range(0, 45)]
    st = {}
    for half in (0, 1):
        for n in sel[half::2]:
            x = video(n); t = (np.arange(len(x)) + n * 1000000) % N; f = t // 6; sq = q[f]
            for k in range(3): chart[:, k] += np.bincount(sq, x[:, k], F)
            cn += np.bincount(sq, minlength=F)
    chart /= cn[:, None]; X = np.stack([np.arange(F) % 99, np.arange(F) // 99, np.ones(F)], 1); M = np.linalg.lstsq(X, chart, rcond=None)[0]; B = np.linalg.pinv(M[:2])          # colour difference -> columns, rows
    print("\nplain rule, levels for one column, one row:", M[0].round(3), M[1].round(3))
    place = []
    for half in (0, 1):
        s = np.zeros((256, 3)); m = np.zeros(256)
        for n in sel[half::2]:
            x = video(n); t = (np.arange(len(x)) + n * 1000000) % N; f = t // 6; d = x - chart[q[f]]
            d -= d.mean(0)
            for k in range(3): s[:, k] += np.bincount(code[f], d[:, k], 256)
            m += np.bincount(code[f], minlength=256)
        place.append(s / m[:, None] @ B)
    p = np.mean(place, 0); print("even and odd videos agree on the 256 places inside a square: correlation, columns %.3f, rows %.3f" % tuple(np.corrcoef(place[0][:, k], place[1][:, k])[0, 1] for k in (0, 1)))
    print("place of the four quarters of the first cut, in squares of the chart (columns, rows); a true quarter lies at 0.25 from the middle both ways:")
    for a in range(4): print("   quarter", a, p[a * 64:a * 64 + 64].mean(0).round(3))
    print("the 16 of the second cut:"); print(p.reshape(16, 16, 2).mean(1).round(3).tolist())
    # the sheets: distance of each video from the average sheet, at right angles to it
    nrm = np.cross(M[0], M[1]); nrm /= np.linalg.norm(nrm); nrm *= np.sign(nrm[0]); print("\ndistance of each round from the average sheet, levels, one number for each video (rounds begin at videos 0, 15.05, 30.1, 45.2):", nrm.round(3)); row = []
    for n in list(range(0, 46)) + list(range(47, 56)):
        x = video(n); t0 = n * 1000000 + (1667 if n == 48 else 0); x = x[1667:] if n == 48 else x; t = (np.arange(len(x)) + t0) % N; row.append((n, float(((x - (X @ M)[q[t // 6]]) @ nrm).mean())))
    for a, b in ((0, 15), (16, 30), (31, 45), (46, 56)): print("  ", " ".join(f"{n}:{v:+.2f}" for n, v in row if a <= n < b))
