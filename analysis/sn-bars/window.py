"""The rule behind the 50 bars.  Claim: every frame has 37 hidden numbers u2..u38, and
     bar k = the smallest of u[ceil(k/2)+1] .. u[k]      (bar 1 = full height; numbers after 38 do not exist)
Test: the largest numbers the bars allow are L[i] = tallest bar whose window holds i.  The rule can hold only if the
smallest L in every window gives back that bar exactly.  Any other set of 50 heights would fail.  Also tries other windows, and shuffled bars."""
import numpy as np
P = "viewer/composites/columns/"
def windows(lo, last): return [[i for i in range(lo(k), k + 1) if 2 <= i <= last] for k in range(2, 51)]
def bounds(a, W):
    L = np.full((51, a.shape[1]), -1)
    for k, w in enumerate(W, 2): L[w] = np.maximum(L[w], a[k - 1])
    return L
def misses(a, W):
    L = bounds(a, W); return np.array([L[w].min(0) != a[k - 1] for k, w in enumerate(W, 2)])
RULE = windows(lambda k: (k + 1) // 2 + 1, 38)
if __name__ == "__main__":
    rng = np.random.default_rng(0)
    for n in ("rate", "belt", "brother"):
        a = np.fromfile(P + n + ".col", np.uint8).reshape(50, -1).astype(int); m = misses(a, RULE)
        print(f"{n}: {a.shape[1]} readings. Frames where all 49 bars obey: {(~m.any(0)).mean():.5f}; single bars that disobey: {m.sum()} of {m.size}")
        for name, lo, last in (("k//2+1..k", lambda k: k // 2 + 1, 38), ("ceil(k/2)..k", lambda k: (k + 1) // 2, 38), ("last 37", lambda k: (k + 1) // 2 + 1, 37), ("last 39", lambda k: (k + 1) // 2 + 1, 39)):
            print(f"   other window {name}: frames that obey {(~misses(a, windows(lo, last)).any(0)).mean():.5f}")
        s = a.copy()
        for k in range(1, 50): s[k] = rng.permutation(s[k])
        print(f"   each bar shuffled in time: frames that obey {(~misses(s, RULE).any(0)).mean():.5f}")
