"""BROTHER 3, 9 and their copies: the exact time of every pulse, and whether 9 and 3 are one recording (J1).   PY pulses.py PCM > pulses.txt
A pulse holds the lowest height for 0.09 s, jumps to the highest and falls back; its time is the jump."""
from common import *
def jumps(x):
    """from under -0.35 to over 0.35 within 3 ms, after at least 60 ms almost all below -0.35 and before 60 ms almost all above"""
    lo = np.r_[0, np.cumsum(x < -.35)]; hi = np.r_[0, np.cumsum(x > .35)]; w = 2646; o = 132; i = np.arange(w + o, len(x) - w - o)
    p = i[(lo[i - o] - lo[i - o - w] > .95 * w) & (hi[i + o + w] - hi[i + o] > .95 * w)]
    if not len(p): return np.zeros(0)
    return np.array([(lambda q: q[0] - o + np.flatnonzero(x[q[0] - o:q[-1] + o] > 0)[-1] * 0 + int(np.argmax(np.diff(x[q[0] - o:q[-1] + 2 * o]))))(q) for q in np.split(p, np.flatnonzero(np.diff(p) > 100) + 1)]) / R
A = {}
for f in ("b3", "b3-mp4", "b23", "b23-mp4", "b9", "b9-mp4", "b30", "b30-mp4"):
    x = sound(f, 2, 1); t = jumps(x)
    if len(t) < 5: print(f, "pulses found:", len(t)); continue
    d = np.median(np.diff(t)); 
    for _ in range(3): k = np.round((t - t[0]) / d); d, a = np.polyfit(k, t, 1)
    r = t - a - d * k; on = np.abs(r) < .01; k0, t0 = k[on], t[on]; d, a = np.polyfit(k0, t0, 1); r = t0 - a - d * k0; e = r.std(ddof=2) / np.sqrt(((k0 - k0.mean()) ** 2).sum())
    A[f] = (a, d, e, len(x) / R, k0); print(f"{f}: {on.sum()} pulses of {int(k0[-1]) + 1} places, {t0[0]:.4f} to {t0[-1]:.4f} s; every {d:.6f} +- {e:.6f} s = {d * R:.2f} samples; scatter {r.std() * 1000:.3f} ms; length of the sound {len(x) / R:.4f} s; off the line: {np.round(t[~on], 2).tolist()}; places without: {sorted(set(range(int(k0[-1]) + 1)) - set(k0.astype(int)))}")
for u, v in (("b9", "b3"), ("b3", "b9"), ("b30", "b23"), ("b23", "b30")):
    a, d, e, T, k = A[u]; b, d2, e2, T2, k2 = A[v]; x = (T + b - a) / d; print(f"end of {u} laid on the beginning of {v}: {x:.4f} places between the first pulses, {(x - round(x)) * d * 1000:+.1f} ms off the line")
