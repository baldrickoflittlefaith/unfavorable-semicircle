"""N2: two enlargements one after the other.   nice PYTHON -B analysis/breadth-hidden/scale2.py WORK > analysis/breadth-hidden/scale2.txt   (after hues.py)"""
from scale import *
def source(x, A, S, W=1376): return ((2 * ((2 * x + 1) * A // (2 * W)) + 1) * S) // (2 * A)
def odds(e, n, m, u): return e * np.log(.96 / u) + (n - e) * np.log(.04 / (1 - u))
if __name__ == "__main__":
    e, n = pairs(M, slice(0, None, 2)); e2, n2 = pairs(M, slice(1, None, 2)); u = .47; w = odds(e, n, None, u); x = np.arange(W0); res = []
    for A in range(1300, 1451):
        for S in range(900, 1201):
            s = source(x, A, S); res.append((float(w[np.diff(s) == 0].sum()), A, S))
    res.sort(reverse=True); print("COLUMNS, even rows, best (log units, A, S):", [(round(a, 1), b, c) for a, b, c in res[:8]]); one = max(r for r in res if r[1] == 1376); print("   best with one step:", one)
    for a, b in ((res[0][1], res[0][2]), (1376, one[2])): m = np.diff(source(x, a, b)) == 0; print(f"   {b} to {a} to 1376: repeats {m.sum()}, agree on odd rows {e2[m].sum() / n2[m].sum():.3f}, others {e2[~m].sum() / n2[~m].sum():.3f}; lowest repeat {np.min(e2[m] / n2[m]):.2f}")
    e, n = pairs(M.T, slice(0, None, 2)); e2, n2 = pairs(M.T, slice(1, None, 2)); w = e * np.log(.93 / .1) + (n - e) * np.log(.07 / .9); y = np.arange(213); res = []
    for q in np.arange(.55, .65, .00005):
        for b in np.arange(0, 1.0001, .02): s = np.floor(y * q + b + 1e-9); res.append((float(w[np.diff(s) == 0].sum()), q, b))
    res.sort(reverse=True); top = [r for r in res if r[0] > res[0][0] - 3]; print("ROWS: source rows per list row, best:", [(round(a, 1), round(b, 5), round(c, 2)) for a, b, c in res[:3]], f"; within 3 log units: {min(r[1] for r in top):.5f} to {max(r[1] for r in top):.5f}, start {min(r[2] for r in top):.2f} to {max(r[2] for r in top):.2f}")
    a, q, b = res[0]; s = np.floor(y * q + b + 1e-9); m = np.diff(s) == 0; print(f"   repeats {m.sum()}, agree on odd columns {e2[m].sum() / n2[m].sum():.3f}, others {e2[~m].sum() / n2[~m].sum():.3f}; source rows used {int(s[0])} to {int(s[-1])}; worst repeats", [(int(i), round(e2[i] / n2[i], 2)) for i in np.flatnonzero(m) if e2[i] / n2[i] < .8], "others over 0.4", [(int(i), round(e2[i] / n2[i], 2)) for i in np.flatnonzero(~m) if e2[i] / n2[i] > .4])
    print("   128 rows would be", round(128 / q, 2), "list rows; 1,299 list rows would be", round(1299 * q, 1), "source rows")
    print("   whole heights T with S source rows, no offset (rows at floor((y + .5) S / T)):", sorted(((round(float(w[np.diff((2 * y + 1) * S // (2 * T)) == 0].sum()), 1), T, S) for T in range(200, 1320) for S in range(int(.594 * T), int(.602 * T) + 2)), reverse=True)[:12])
