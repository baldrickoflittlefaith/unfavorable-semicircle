"""How far wrong pairs get in the frozen score, over the rows and columns of the 22 known joins. Description only; no join is taken from it.  python -B wrong.py S.npy"""
import sys, numpy as np
S = np.load(sys.argv[1]); np.fill_diagonal(S, -1e9); R = [[36,45,51,52,95,26,71,48,6,1],[18,82,30,97,13,68],[76,54,39,34],[56,64,38,60,50],[11,47]]; J = [(a-1, b-1) for r in R for a, b in zip(r, r[1:])]; w = []; good = bad = 0
for a, b in J:
    for v, t in ((S[a], b), (S[:, b], a)): u = np.sort(np.delete(v, t))[::-1]; w.append(u[0] - u[1])
    n = int(S[a].argmax()); mutual = int(S[:, n].argmax()) == a; good += mutual and n == b; bad += mutual and n != b
r = [int((S[a] >= S[a, b]).sum()) for a, b in J]; lead = [float(min(S[a, b] - np.sort(S[a])[-2], S[a, b] - np.sort(S[:, b])[-2])) for a, b in J]
print(len(J), "known joins; true next is number", r); print("first both ways (best next and best previous of each other):", good, "right,", bad, "wrong"); print("largest lead of a wrong pair over the runner-up: %.2f; largest lead of a true join: %.2f" % (max(w), max(lead)), "| true joins leading by more than any wrong pair:", sum(l > max(w) for l in lead))
