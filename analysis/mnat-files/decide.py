"""Step 2 of CHECKS.txt. usage: PYTHON -B decide.py a.f32 FILE [LINES]   LINES: side,direction,constant,first,last;...   (default: the four lines found with 8u66)"""
import sys, numpy as np
args = sys.argv; sys.argv = [args[0], args[1], args[2], "/dev/null"]; from search import read, F
LINES = args[3] if len(args) > 3 else "1,1,16362787,0,180;1,1,15963296,280,520;1,-1,22319226,1040,1180;1,-1,21798320,700,740"
B = F.astype(float); W = B[:len(B) // 64 * 64].reshape(-1, 64)[:, ::-1].ravel(); rg = np.random.default_rng(1); N = 20000
def like(x, G, p):
    if p < 0 or p + N + 1 > len(G): return np.nan
    d = np.diff(G[p:p + N + 1]); return float(d @ x / np.sqrt((x @ x) * max(d @ d, N * 100.0)))
def piece(side, t, d, ph): x = read(side, t, 5000, phase=ph)[:N][::d]; return x if d > 0 else -x
def place(C, t, d): return C + 5000 * t if d > 0 else C - 5000 * (t + 4)
def main():
    tot = {}
    for l in LINES.split(";"):
        side, d, C, t0, t1 = map(int, l.split(",")); S = range(t0, t1 + 1, 20)
        q, C1, ph = max((np.nanmean([like(piece(side, t, d, ph), B, place(C + k, t, d)) for t in S]), C + k, ph) for k in range(-2, 3) for ph in (0, .25, .5, .75))
        print(f"line: side {'LR'[side]}, {'forwards' if d > 0 else 'backwards'}, constant {C1}, phase {ph}, search pieces {t0} to {t1} s, mean {q:.3f}")
        for t in range(t0 + 10, t1, 20):
            x = piece(side, t, d, ph); p = place(C1, t, d); m, z, u = (like(x, B, p + k) for k in (-1, 0, 1)); R = [like(x, B, int(v)) for v in rg.integers(0, len(B) - N - 1, 1000)]; w = [like(x, W, p + k) for k in (-1, 0, 1)]; Rw = [like(x, W, int(v)) for v in rg.integers(0, len(W) - N - 1, 1000)]
            ok = z > max(m, u, max(R)); okw = w[1] > max(w[0], w[2], max(Rw)); a = tot.setdefault("forwards" if d > 0 else "backwards", [0, 0, 0]); a[0] += ok; a[1] += 1; a[2] += okw
            print(f"   {t // 60}:{t % 60:02d}  byte {p}  -1: {m:.3f}  0: {z:.3f}  +1: {u:.3f}  best of 1,000 places: {max(R):.3f}  {'PASS' if ok else 'no'}   spread of the bytes {B[p:p + N].std():.0f} | blocks turned: {w[1]:.3f}{' PASS' if okw else ''}")
    print("passed, scored, passed with blocks turned:", tot, "all", np.sum(list(tot.values()), 0))
if __name__ == "__main__": main()
