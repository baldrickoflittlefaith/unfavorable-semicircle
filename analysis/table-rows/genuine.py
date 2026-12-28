"""genuine.py: does a genuine Unreal package obey the rule used here? For all pairs of the 17 four-byte places of a 68-byte row: b(next) = a + b. analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset"""
import numpy as np
b = open("analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset", "rb").read(); best = []
for s in range(0, len(b)-68*8, 1):
    a = np.frombuffer(b[s:s+68*8], "<u4").reshape(8, 17)
    if (a[1:, 7] == a[:-1, 7]+a[:-1, 6]).all() and (a[:, 6] > 0).all() and (a[:, 7] < len(b)).all(): best.append(s)
s = best[0]; n = 8
while s+68*(n+1) <= len(b):
    r = np.frombuffer(b[s+68*(n-1):s+68*(n+1)], "<u4").reshape(2, 17)
    if r[1, 7] != r[0, 7]+r[0, 6]: break
    n += 1
a = np.frombuffer(b[s:s+68*n], "<u4").reshape(n, 17); P = [(p, q) for p in range(17) for q in range(17) if p != q and a[:, p].any() and (a[1:, q] == a[:-1, q]+a[:-1, p]).all()]
print(f"table at byte {s}, {n} rows; pairs of four-byte places (size, offset) that obey: {P}; two-byte places {[(2*p, 2*q) for p, q in P]}"); print("four-byte places that are 0 in every row:", [k for k in range(17) if not a[:, k].any()])
