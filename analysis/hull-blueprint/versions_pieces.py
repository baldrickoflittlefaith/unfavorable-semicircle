"""versions_pieces.py DIR : each piece in windows of 256 values against the Blueprints of each version alone. Run: python3 versions_pieces.py DIR"""
import sys, numpy as np
V = ["352-385", "401-413", "434-434", "451-451", "482-482"]; D = {(p, v): np.load("%s/v_%s_%s.npz" % (sys.argv[1], p, v)) for p in "AB" for v in V}
print("piece, versions | files | windows | middle likeness | lowest tenth | windows over 0.97 | over 0.97 here and under 0.9 in all versions outside 401 to 434")
for p in "AB":
    O = np.max([D[p, v]["best"][:, 0] for v in V if v not in V[1:3]], 0)
    for v in V: b = D[p, v]["best"][:, 0]; print("%s %-8s | %4d | %3d | %.3f | %.3f | %3d | %3d" % (p, v, len(D[p, v]["names"]), len(b), np.median(b), np.quantile(b, .1), (b > .97).sum(), ((b > .97) & (O < .9)).sum()))
    t = .8+D[p, V[0]]["start"]/1829.725; N = np.max([D[p, v]["best"][:, 0] for v in V[3:]], 0); M = np.max([D[p, v]["best"][:, 0] for v in V[1:3]], 0); q = D[p, "434-434"]["best"][:, 0]; r = D[p, "401-413"]["best"][:, 0]
    print("   windows that 4.8 to 4.10 fit better than 4.5 to 4.7 by 0.02 or more:", np.round(t[N > M+.02], 2).tolist()); print("   windows that 4.7 fits better than 4.5 and 4.6 by 0.05 or more:", np.round(t[q > r+.05], 2).tolist())
