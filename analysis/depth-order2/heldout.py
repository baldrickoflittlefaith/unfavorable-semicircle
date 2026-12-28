"""The ten test joins, scored once with the frozen weights.  python -B heldout.py SCORE2DIR EDGES FOLD EVENTS NET.npz PITCH.npz OUT.npy"""
import sys, numpy as np
out = sys.argv.pop(); from tune import PARTS, balance, ranks, mlr, tune
test = [(18, 82), (82, 30), (30, 97), (97, 13), (13, 68), (76, 54), (54, 39), (39, 34), (38, 60), (60, 50)]
S = balance(2*PARTS["net"] + .5*PARTS["hum"] + 2*PARTS["rhythm"]); np.save(out, S); r = ranks(S, test)
for (a, b), q in zip(test, r): print(f"{a:3d} > {b:3d}: true next is number {q[0]} of 99, true previous number {q[1]} of 99")
k = sum(q[0] == 1 for q in r); print(f"first: {k} of 10 (mark 7): {'PASS' if k >= 7 else 'FAIL'} | in the top five: {sum(q[0] <= 5 for q in r)} | mean log rank {mlr(r):.2f} (luck {np.log(np.arange(1, 100)).mean():.2f}; tuning joins {mlr(ranks(S, tune)):.2f})")
for n in ("net", "hum", "rhythm", "pitch"): q = ranks(PARTS[n], test); print(f"   {n} alone: next {[x[0] for x in q]} | mean log rank {mlr(q):.2f}")
