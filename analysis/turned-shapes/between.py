"""Q2, between videos.   nice PYTHON -B analysis/turned-shapes/between.py > analysis/turned-shapes/between.txt
MOTH is left out of part (b): its 55 videos are one known chart of 99 x 99 colours (analysis/ramps/model.py)."""
import sys, re; sys.path.insert(0, "analysis/turned-shapes"); from common import *; from search import judge
ALL = [n for n in names() if "one-round" not in n and n not in ("belt", "brine", "brother")]
def series(n): return "BROTHER" if "brother" in n else "NUMBERED and BRINE" if "numbered" in n or "brine" in n else "BELT" if "belt" in n else re.sub(r"-\d+$", "", n.split("/")[1]).upper() if n.startswith("series/") else None
S = {}; [S.setdefault(series(n), []).append(n) for n in ALL if series(n)]; S["AZO"], S["FORM"] = [n for n in ALL if "/azo" in n], [n for n in ALL if "/form" in n]
show = lambda f: f"turn {f['angle']:.1f}{' mirrored' if f['mirror'] else ''}, scale {f['scale']:.2f}, held-out {f['held']:.3f} (slid {f['slid']:.2f}, unturned {f['same']:.2f}), miss {f['miss']:.2f}, stretches {f['sv']}, spread {f['spread']}"
later = [] if "ALL" in sys.argv else list(S)[list(S).index(sys.argv[2]):] if len(sys.argv) > 2 else list(S)      # "b LOCUS": only part (b), from LOCUS on
print("(a) PLACE FOR PLACE inside each series")
for s, L in S.items() if "b" not in sys.argv else ():
    P = {n: raw(n) for n in L}; got = {}; best = []; np_ = 0
    for a in range(len(L)):
        for b in range(a + 1, len(L)):
            A, B = P[L[a]], P[L[b]]; m = min(len(A), len(B)); r = np.random.default_rng(0); i, j = r.integers(20, m - 21, (2, 2000)); d = np.linalg.norm(A[i] - A[j], axis=1); np_ += 1
            if m < 300 or d.std() < .3: continue
            v = scan(B[:m], i - 20, j - 20, d, 41); k = int(v.argmax()); c = float(v[k]); f = judge(A[20:m - 21], B[k:k + m - 41]) if c > .3 else None; best.append((c, L[a], L[b], k - 20))
            if f and f["kind"] != "-": got.setdefault(f["kind"], []).append((c, L[a], L[b], k - 20, f))
    best.sort(reverse=True); print(f"{s}: {len(L)} videos, {np_} pairs; ", ", ".join(f"{k} {len(v)}" for k, v in got.items()) or "nothing", f"| distances agree at best {best[0][0]:.3f} ({best[0][1].split('/')[-1]} and {best[0][2].split('/')[-1]}), middle pair {np.median([x[0] for x in best]):.3f}" if best else "", flush=True)
    for k in got: [print(f"    {k}: {x[1]} and {x[2]}, slid {x[3]}, distances {x[0]:.3f}; {show(x[4])}") for x in sorted(got[k], key=lambda x: -x[4]["held"])[:30 if "TURNED" in k else 3]]
def group(title, L, step, pairs=250, tops=4):
    X = [raw(n)[::step] for n in L]; X = [(n, x) for n, x in zip(L, X) if len(x) >= 60 and x.std() > .3]; st = np.cumsum([0] + [len(x) for _, x in X]); T = np.concatenate([x for _, x in X]); C = [[np.ascontiguousarray(T[:, k], np.float32) for k in range(3)] for _ in (0,)][0]; CR = [np.ascontiguousarray(x[::-1]) for x in C]; found = {}; n_ = 0; r = np.random.default_rng(0)
    for q, (n, x) in enumerate(X):
        for w, s in ((len(x) // 4, len(x) // 8), (len(x) // 4, len(x) * 5 // 8), (len(x) // 16, len(x) // 2), (len(x) // 16, len(x) // 16)):
            if w < 40: continue
            i, j = r.integers(0, w, (2, pairs)); a = np.linalg.norm(x[s + i] - x[s + j], axis=1)
            if a.std() < .3: continue
            for back in (0, 1):
                v = scan(CR if back else C, i, j, a, len(T) - w); lo, hi = (len(T) - st[q + 1] - w, len(T) - st[q]) if back else (st[q] - w, st[q + 1]); v[max(0, lo):hi] = -1      # not itself
                for _ in range(tops):
                    b = int(v.argmax()); n_ += 1
                    if v[b] < .4: break
                    f = judge(x[s:s + w], (T[::-1] if back else T)[b:b + w]); p = len(T) - b - w if back else b; o = int(np.searchsorted(st, p, "right") - 1)
                    if f["kind"] != "-": found.setdefault((f["kind"], n, X[o][0], bool(back)), []).append((float(v[b]), s * step, w * step, (p - int(st[o])) * step, f))
                    v[max(0, b - w // 20 - 2):b + w // 20 + 2] = -1
    kinds = {}; [kinds.setdefault(k[0], []).append(k) for k in found]; print(f"{title}: {len(X)} videos, {len(T)} points, {n_} places tried;", ", ".join(f"{k}: {len(v)} pairs" for k, v in kinds.items()) or "nothing", flush=True)
    for k, v in kinds.items():
        for key in sorted(v, key=lambda z: -max(y[4]["held"] for y in found[z]))[:40 if "TURNED" in k else 5]: y = max(found[key], key=lambda y: y[4]["held"]); print(f"    {k}: {key[1]} from {y[1]}, {y[2]} frames, in {key[2]} at {y[3]}{' backwards' if key[3] else ''}; distances {y[0]:.3f}; {show(y[4])}")
if "a" in sys.argv: sys.exit()
print("(b) EVERY LAG")
for s, L in S.items():
    if s != "MOTH" and s in later: group(s, L, 6 if s in ("MOTH", "LOCUS") else 1 if len(raw(L[0])) < 60000 else 3, 200 if s == "MOTH" else 250)
group("ALL VIDEOS BUT MOTH", [n for n in ALL if "moth" not in n], 6, 200)
