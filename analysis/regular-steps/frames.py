"""TEST 1: the first search with frames of 9.7, 10 and 10.3 ms.   PY frames.py PCM > frames.txt"""
from common import *; from numbers import Number
N = ("click", "level", "spectrum", "gap")
for name, f, ch, side, cut, length, flag, D, _ in PLACES:
    x = sound(f, ch, side); x = x[cut * R:][:length * R if length else None]; T = len(x) / R; ok = {s: 0 for s in flag}
    for ms in (9.7, 10., 10.3):
        q = lib.track(x, int(round(R * ms / 10))); o = []
        for i, s in enumerate(N):
            t = np.flatnonzero(q[i] <= .003).astype(float); L = lib.lengths(q.shape[1], 1000 / ms, 60000 / ms); c, p = lib.fold(t, L); K = np.ceil(q.shape[1] / L); S = lib.tail(c, K, min(1, 2 * len(t) / q.shape[1])); j = int(S.argmax()); l = L * ms / 1000; near = np.abs(l - D) < .1 / (T / D); same = near[j]
            o.append(f"{s} {l[j]:.4f} s {S[j]:.1f}" + ("" if same else f" (at {D}: {S[near].max():.1f})"))
            if s in ok: ok[s] += bool(same and S[j] >= 13)
        print(f"{name}, frames {ms} ms: " + "; ".join(o), flush=True)
    print(f"{name}: " + "; ".join(f"{s} {'STAYS' if n == 3 else 'does not stay'} ({n} of 3)" for s, n in ok.items()), flush=True)
