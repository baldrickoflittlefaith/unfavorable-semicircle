"""Second check of HULL's typed numbers by plain distance: every pair (limit L, position Q) from 1000 to 9999, each used with and without a minus sign. coordinator_check.py BYTES.npy"""
import sys, numpy as np
b = np.load(sys.argv[1]).ravel(); g = {}
for name, k in (("-Q", 7653), ("L", 12816), ("-L", 13975), ("Q", 18947)):
    q = b[k - 12:k + 14]; n = 5 if name[0] == "-" else 4; j = next(x for x in range(len(q)) if (q[x:x + 4] > 44).all() and (q[x:x + 4] < 60).all()); g[name] = q[j:j + n]; print(name, np.round(g[name], 1))
N = np.arange(1000, 10000); D = np.array([[ord(c) for c in str(n)] for n in N], float)
def pair(m, p): return ((g[m][1:] - D) ** 2).sum(1) + ((g[p] - D) ** 2).sum(1)
for t, e in (("position Q", pair("-Q", "Q")), ("limit L", pair("-L", "L"))): o = np.argsort(e); print(t, "best:", [(int(N[i]), round(float(np.sqrt(e[i] / 8)), 2)) for i in o[:6]], "| rank of 1499:", int(np.where(N[o] == 1499)[0][0]) + 1, "of 1500:", int(np.where(N[o] == 1500)[0][0]) + 1)
e = pair("-L", "L")[1:] + pair("-Q", "Q")[:-1]; o = np.argsort(e); print("rule Q = L - 1, L best:", [(int(N[1:][i]), round(float(np.sqrt(e[i] / 16)), 2)) for i in o[:5]])
