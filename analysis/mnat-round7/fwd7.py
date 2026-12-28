"""fwd7.py : is the pulse of 100 a second also that of 200 a second? forward misfit with all bytes known"""
from short7 import *
x = left(video(2), 284.49426, 321.1); a, b = 95, 670
def fm(Q, o, s):
    Y = grid(x, 1 + s / 200, 200, 767, o)[a:b]; X = np.c_[rows(T[a-LAG:b+LAG]), np.ones(b - a)]; M = X @ Q.T; e = np.where(Y > FLOOR, M - Y, np.maximum(M - FLOOR, 0)); return np.sqrt((e**2).mean()), e, Y
for nm, Q in (("pulse of 100 a second", P), ("ideal", ideal())):
    print(nm, [(round(s, 2), round(fm(Q, 1528, s)[0], 2)) for s in np.arange(.12, .25, .01)])
m, e, Y = fm(P, 1528, .18); print("error by phase", np.round(np.sqrt((e**2).mean(0)), 2), "| by place", np.round(np.sqrt((e**2).mean(1)).reshape(-1, 25).mean(1), 1)); print("mean where high (Y>150)", e[Y > 150].mean(), "low", e[(Y > 1.2) & (Y < 60)].mean())
for s in (.16, .17, .18, .19, .20):
    V = [T[a-LAG:b+LAG]]; Ys = [grid(x, 1 + s / 200, 200, 767, o)[a:b] for o in (1528, 3827, 6132)]
    Q, tr = fit(V * 2, Ys[:2], ridge=10, base=ideal(.9545)); print("own pulse, start %.2f: in the fit %.3f, on play 3 %.3f; largest difference from the other pulse %.4f" % (s, tr, fm(Q, 6132, s)[0], abs(Q - P)[:, :-1].max()))
for o in (1528, 3827, 6132): print(o, "best start", min((fm(P, o, s)[0], round(s, 3)) for s in np.arange(.1, .3, .005)))
