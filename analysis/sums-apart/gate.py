"""The gate: ten planted sums.   PY -B gate.py WORK LETTER SUM [SUM ...]     (after sources.py WORK; about 12 minutes a sum)"""
import sys, time
from plant import *
SUMS = "jalvA+jalvB loveloud+lovequiet loyal+brill49999 bring+loveloud jalvB+loyal crimp+jalvA retio+relock brill49999+retio lock+bring lovequiet+jalvB".split()
if __name__ == "__main__":
    W = sys.argv[1]
    for k in map(int, sys.argv[3:]):
        A, B = SUMS[k - 1].split("+"); t0 = time.time(); tag = f"g{k}"; al, x, ta, tb, d = planted(W, A, B); rng = np.random.default_rng(100 + k); torch.manual_seed(100 + k); L = wide(W, rng, A, B); net = Net()
        o, base, n = score(choices(x, ta.astype(float), ta, tb)); T = tapes(W, al, L, rng, tag); train(net, T, 600, rng); train(net, T, 600, rng, lr=1e-3); y = say(net, x); r = [score(choices(x, y, ta, tb))[0]]; np.save(f"{W}/y1-{k}.npy", y)
        for _ in range(2): A1, B1 = apart(x, y); T = tapes(W, al, L, rng, tag, 12, B1, .7) + tapes(W, A1, L, rng, tag, 12, B1, .7); train(net, T, 400, rng, lr=1e-3); y = say(net, x); r.append(score(choices(x, y, ta, tb))[0])
        np.save(f"{W}/y3-{k}.npy", y); torch.save(net.state_dict(), f"{W}/gate-{k}.pt"); m = r[-1] >= .9 and r[-1] >= base + .15
        print("%2d\t%s\t%d\t%.3f\t%.3f\t%.3f\t%.3f\t%.3f\t%s\t%.0f s" % (k, SUMS[k - 1], n, o, base, *r, "met" if m else "not met", time.time() - t0), flush=True)
