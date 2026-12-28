"What is moved between even and odd rows, and what is not?   PY -B analysis/golden-strip/fixed.py > analysis/golden-strip/fixed.txt"
import sys; sys.path.insert(0, "analysis/golden-strip")
from lib import *
g = golden(); L = lit(g)[676:768, :384]; col = L*(g[676:768, :384].min(2) < 100); E, O = L[::2], L[1::2]; D = lambda w: dens(w, 2, 4)
def share(s): return (D(col[s::2])+.002)/(D(L[s::2])+.004)
print("share of coloured among lit places, by column, even | odd:"); [print(f"  columns {c}-{c+11}: {col[::2, c:c+12].sum()/L[::2, c:c+12].sum():.2f} | {col[1::2, c:c+12].sum()/L[1::2, c:c+12].sum():.2f}") for c in range(264, 384, 12)]
def moved(a, b, x0, x1, ds): return {d: round(cor(a[:, x0+max(0, -d):x1-max(0, d)], b[:, x0+max(0, d):x1-max(0, -d)]), 2) for d in ds}
ds = (-46, -23, -16, -8, -4, 0, 4, 8, 16, 23, 46)
print("map of that share, odd rows taken d columns to the right:", moved(share(0), share(1), 270, 384, ds))
print("density of lit places, columns 0-79:", moved(D(E), D(O), 0, 80, ds[1:-1])); print("density, columns 80-383:", moved(D(E), D(O), 80, 384, ds))
w = L-L.mean(); P = np.abs(np.fft.rfft2(w[:, 80:290]*np.outer(np.hanning(92), np.hanning(210)), (368, 840)))**2; fy, fx = np.fft.fftfreq(368), np.fft.rfftfreq(840); med = np.median(P)
print("strongest regular patterns, columns 80-289 (waves per row, per column, power against the median):")
for _ in range(4):
    a, b = np.unravel_index(P.argmax(), P.shape); print(f"  {fy[a]:.3f} {fx[b]:.4f} {P[a, b]/med:.0f}"); y, x = np.ogrid[:368, :421]; e = abs(y-a); P[(np.minimum(e, 368-e) < 9) & (abs(x-b) < 9)] = 0
q = {(a, b): gaussian_filter(L[a::2, b::2], (1.2, 3)) for a in (0, 1) for b in (0, 1)}; k = list(q); print("kinds of place (row, column parity), in place:", {f"{k[i]} {k[j]}": round(cor(q[k[i]], q[k[j]]), 2) for i in range(4) for j in range(i+1, 4)})
