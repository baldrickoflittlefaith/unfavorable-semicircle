"""Step 3, later addition 2: opposite edges without a search over shifts.   -> joins2.txt"""
import re
src = open("analysis/brother-level/joins.py").read().split("P = {k: prof")[0].replace('"joins.txt"', '"joins2.txt"'); exec(src)
def b0(a, b): return max(np.nan_to_num(np.corrcoef(a[max(0, s):N + min(0, s)], b[max(0, -s):N + min(0, -s)])[0, 1]) for s in (-1, 0, 1))
rng = np.random.default_rng(5); P = {k: prof(g, *v) for k, v in ED.items()}
RND = {k: [prof(g, *(np.floor(rng.integers(0, 512, 2)) - .5), 2 * rng.integers(4) + k)[::-1] for _ in range(1000)] for k in (0, 1)}
sh = lambda a, z, k: np.mean([b0(a, w) >= z for w in RND[k]])
for k in (0, 1):
    ok, v = 0, []
    for _ in range(100):
        r, c = rng.integers(0, 512, 2) - .5; d = 2 * rng.integers(4) + k; a, b = prof(g, r, c, d), prof(g, r, c, (d + 4) % 8)[::-1]; z = b0(a, b); v.append(z); ok += sh(a, z, k) < .0125
    say(f"control, 100 {'slanted' if k else 'row or column'} cuts joined again: {ok} pass (80 asked); middle likeness {np.median(v):.2f}")
for a, b in (("top", "bottom"), ("left", "right"), ("cut upper right", "cut lower left"), ("cut lower right", "cut upper left")):
    k = ED[a][2] % 2; z = b0(P[a], P[b][::-1]); print(end=""); say(f"{a} with {b}: likeness {z:.3f}, random lines as high {sh(P[a], z, k):.3f}")
