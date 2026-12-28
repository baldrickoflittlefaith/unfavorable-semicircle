"""TESTS 2 to 4: events at sample precision, chance, and the second copy.   PY noframes.py PCM > noframes.txt"""
from common import *; g = np.random.default_rng(1)
def line(t, L, ph, w=.02):
    """events on the comb, straight line through their times"""
    for _ in range(3):
        k = np.round((t - ph) / L); on = np.abs(t - ph - k * L) <= w / 2 + .002; a = np.polyfit(k[on], t[on], 1); L, ph = a
    r = t[on] - np.polyval(a, k[on]); n = on.sum(); e = r.std(ddof=2) / np.sqrt(((k[on] - k[on].mean()) ** 2).sum()) if n > 3 else np.nan
    return t[on], k[on].astype(int), L, e, r.std(), ph
for name, f, ch, side, cut, length, flag, D, tries in PLACES:
    keep = {}
    for copy in ("", "-mp4"):
        x = sound(f + copy, ch, side); x = x[cut * R:][:length * R if length else None]; T = len(x) / R
        for kind in ("click", "level"):
            if copy == "" or kind in keep:
                t = events(x, kind); L, s, c, p = comb(t, T); j = int(s.argmax()); near = np.abs(L - D) < .1 / (T / D); i = int(np.where(near, s, -1).argmax()); same = near[j]
                print(f"{name}{' MP4' if copy else ' WebM'} {kind}: {len(t)} events; best {L[j]:.4f} s, score {s[j]:.1f}, {c[j]} events; at {D}: {s[i]:.1f}, {c[i]} events", end="", flush=True)
                if copy == "":
                    n = 200; top = np.array([comb(np.clip(t + g.uniform(-1, 1, len(t)), 0, T), T)[1].max() for _ in range(n)]); b = top.std() * 6 ** .5 / np.pi; q = -np.expm1(-np.exp(-(s[i] - top.mean() + .5772 * b) / b)); print(f"; 200 moved sets: middle {np.median(top):.1f}, highest of 20 {top[:20].max():.1f}, of 200 {top.max():.1f}; TEST 2 {'MET' if same and s[j] >= 13 and s[j] > 1.25 * top[:20].max() else 'missed'}; chance x {tries} = {min(1, q * tries):.2g}", end="")
                if s[i] >= 9 or kind in flag:
                    u, k, l, e, r, ph = line(t, L[i], p[i]); z = np.abs(np.exp(2j * np.pi * u * R / 1024).sum()) ** 2 / len(u); keep.setdefault(kind, u) if copy == "" else None
                    print(f"\n    {len(u)} on the comb from {u[0] + cut:.2f} to {u[-1] + cut:.2f} s (blocks {k[0]} to {k[-1]}); distance {l:.5f} +- {e:.5f} s; scatter {r * 1000:.1f} ms; tied to frames of 1,024: p {np.exp(-z):.2g}", end="")
                    if copy: 
                        v = keep[kind]; a = events(x, kind); best = max(((np.abs(a[None] - v[:, None] - h).min(1) < .01).sum(), -abs(h)) for h in np.arange(-.12, .12, .004)); print(f"; {best[0]} of {len(v)} events of the WebM found within 10 ms, shift {abs(best[1]) * 1000:.0f} ms", end="")
                    elif kind in flag: print("\n    blocks: " + " ".join(map(str, k)), end="")
                print(flush=True)
