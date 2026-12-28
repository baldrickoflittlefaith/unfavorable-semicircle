"""The gate, then DUAL, then the guard.  PYTHON -B dual.py SCRATCH     Stops before DUAL is touched if the gate is not passed."""
import csv, sys
from common import *

W = sys.argv[1]
sys.argv = ["x", W]
rows = [r for r in csv.DictReader(open(os.path.join(HERE, "planted.tsv")), delimiter="\t")]
A = lambda kind, size: [int(r["blue_double_area"]) for r in rows if r["kind"] == kind and r["errors_times"] == size]
for size in ("1", "0.55"):
    t, s = A("two-relief", size), A("stack", size)
    print("errors times", size, "| two-relief solids:", sorted(t), "| stacks:", sorted(s), "| stacks above the largest two-relief solid: %d of %d" % (sum(v > max(t) for v in s), len(s)))
t, s = A("two-relief", "1"), A("stack", "1")
assert len(t) == len(s) == 10
wrong = {c: sum(int(r[c + "_double_area"]) > int(r["blue_double_area"]) for r in rows if r["kind"] == "two-relief" and r["errors_times"] == "1") for c in ("red", "green")}
print("two-relief solids with more double area along the wrong direction than along blue:", wrong)
if sum(v > max(t) for v in s) < 8:
    sys.exit("GATE NOT PASSED. DUAL is not measured.")
print("GATE PASSED")

sys.path.insert(0, os.path.join(HERE, "..", "dual-raw"))
from depths import first, P as DUAL, U
m = measure(DUAL)
np.savez_compressed(W + "/dual-map.npz", keep=m[2][0], whole=m[2][3])
print("\nDUAL: outline %d square levels; double area along blue %d (largest %d), red %d, green %d; held-out points over 6 levels inside %.4f; different points %d" % (m[2][3].sum(), m[2][1], m[2][2], m[0][1], m[1][1], held_out(DUAL), len(U)))
lab, n = nd.label(m[2][0])
for i in range(1, n + 1):
    x, y = np.nonzero(lab == i)
    print("  area %d: %d square levels, red %d to %d, green %d to %d" % (i, len(x), x.min(), x.max(), y.min(), y.max()))

F = first()
U0 = U.copy()
U[:, 2] = 124 - U[:, 2]
B = 124 - first()
U[:] = U0
ok = ~np.isnan(F) & ~np.isnan(B)
i = nd.distance_transform_edt(~ok, return_distances=False, return_indices=True)
F, B = F[tuple(i)], B[tuple(i)]
B = np.maximum(B, F + 1)
d = nd.distance_transform_edt(ok) - nd.distance_transform_edt(~ok)
x, y = np.meshgrid(X, Y, indexing="ij")
on = lambda a: nd.map_coordinates(a, [255 - y, x], order=1, mode="nearest")
p, area = sample(relief_field(on(F), on(B), on(d)), 99)
e, how = errors(p, W, 99)
np.savez_compressed(W + "/guard.npz", P=p.astype(np.float32), e=e.astype(np.float32))
for size in (1, .55):
    q = whole(p + size * e)
    g = measure(q)
    print("GUARD, DUAL's own first and last surface, errors times %g: %d triangles, surface %d, double area along blue %d (largest %d), red %d, green %d; held-out %.4f" % (size, len(p) // 3, area, g[2][1], g[2][2], g[0][1], g[1][1], held_out(q)))
    if size == 1:
        guard = g[2][1]
D = m[2][1]
print("\nMARK: largest two-relief solid %d, DUAL %d, guard %d:" % (max(t), D, guard), "ACCEPTED" if D <= max(t) else "UNDECIDED (guard)" if guard >= D / 2 else "REFUSED")
