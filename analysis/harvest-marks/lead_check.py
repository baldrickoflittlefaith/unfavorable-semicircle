"""python lead_check.py : the three main results once more in plain steps, without the other scripts. Needs only numpy."""
import numpy as np
h = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3).max(2); h = np.array([[r[i] for i in range(750) if i % 15 != 8] for r in h[[0, 699]]]); first = [int(v > 40) for v in h[0]]; last = [int(v > 40) for v in h[1]]
print("1. row 700 backwards with colours swapped, equal to row 1 in", sum(a == 1 - b for a, b in zip(first, last[::-1])), "of 700")
lit = np.fromfile("viewer/composites/one-offs/jalvinsach.rgb", np.uint8).reshape(-1, 3).astype(int).mean(1) > 12; white = np.array(first) == 1; tot = [0, 0]; starts = []
for b in range(1, 29):
    s = min(range(b * 1000 - 25, b * 1000 + 26), key=lambda s: lit[s:s + 700][white].sum() / max(1, lit[s:s + 700].sum())); starts.append(s); tot[0] += lit[s:s + 700][white].sum(); tot[1] += lit[s:s + 700].sum()
print("2. JALVINSACH, blocks 1 to 28: %d of %d lit frames lie on white marks (%.1f%%); by chance about 53%%" % (*tot, 100 * tot[0] / tot[1])); wrong = [lit[s + 5000 * 0 + 300:s + 1000][white].mean() / lit[s + 300:s + 1000].mean() * white.mean() for s in starts]; print("   the same marks laid 300 frames too far to the right: %.1f%%" % (100 * np.mean(wrong)))
st = sum(lit[s:s + 975].astype(int) for s in starts); a = st[700:975]; w = white[:275]; print("3. columns 701 to 975: lit in all %d on the white marks of 1 to 275 (%d columns), %d on the black ones (%d columns); never or once lit against white: agree in %d of 275" % (a[w].sum(), w.sum(), a[~w].sum(), (~w).sum(), ((a <= 1) == w).sum()))
