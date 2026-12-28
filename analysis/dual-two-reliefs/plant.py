"""Makes and measures planted pair K.  PYTHON -B plant.py SCRATCH K SEED_FROM     Adds lines to planted.tsv; the next seed is printed."""
import json, sys, time
from common import *

W, k, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
t = time.time()
while True:
    ps = pieces(seed)
    f = stack_field(ps)
    true = true_double(f)
    if true >= 300:
        break
    print("seed", seed, "passed over: true double area", true)
    seed += 1
for kind, g in (("stack", f), ("two-relief", hull_field(ps))):
    P, area = sample(g, seed)
    e, how = errors(P, W, seed)
    np.savez_compressed(f"{W}/{kind}-{k}.npz", P=P.astype(np.float32), e=e.astype(np.float32))
    for size in (1, .55):
        q = whole(P + size * e)
        m = measure(q)
        row = [k, seed, kind, size, len(P) // 3, round(area), len(np.unique(q, axis=0)), round(how["sent"], 2), round(how["made"], 2), true_double(g), int(m[2][3].sum()), m[2][1], m[2][2], m[0][1], m[1][1], f"{held_out(q):.4f}"]
        open(os.path.join(HERE, "planted.tsv"), "a").write("\t".join(map(str, row)) + "\n")
        print(*row, "| %.0f s" % (time.time() - t), flush=True)
print("NEXT", seed + 1)
