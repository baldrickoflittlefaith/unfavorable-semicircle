"""Q2: looks in every video for a stretch that comes again turned.   nice PYTHON -B analysis/turned-shapes/search.py [NAME PART...] > analysis/turned-shapes/search.txt"""
import sys; sys.path.insert(0, "analysis/turned-shapes"); from common import *
def judge(A, B):
    st = max(1, len(A) // 5000); A, B = A[::st], B[::st]
    f = fit(A, B); m = len(A); r = np.random.default_rng(1); need = f["held"] >= .5 or f["free"] >= .9     # below that no slid fit can change the verdict
    sl = max(fit(A, np.roll(B, int(j), 0))["held"] for j in r.integers(m // 20 + 1, m - m // 20, 20)) if need else -9.; sv, sp = f["sv"], f["spread"]; ok = f["held"] >= .9 or (f["held"] >= .5 and f["held"] >= sl + .3); solid = sp[2] > 1 and sp[2] > sp[0] / 20; even = sv[2] > .85 * sv[0]
    if ok and not solid:                                        # a flat piece can be turned either of two ways: take the one that is a plain turn, and look at stretches inside its plane
        n = np.linalg.svd(A - A.mean(0), full_matrices=False)[2][2]; r = f["r"]; r = r if np.linalg.det(r) > 0 else r @ (np.eye(3) - 2 * np.outer(n, n)); f["angle"] = float(np.degrees(np.arccos(np.clip((np.trace(r) - 1) / 2, -1, 1)))); f["mirror"] = False
    sheet = sp[1] > 1.5 and sp[1] > sp[0] / 8 and sv[1] > .85 * sv[0]
    kind = "-" if not ok and f["free"] < .9 else "recoloured" if not ok else ("line of colours" if not sheet else "flat sheet TURNED" if f["angle"] >= 5 else "plain repeat, flat") if not solid else "uneven" if not even else "TURNED" if f["angle"] >= 5 or f["mirror"] else "plain repeat"; f["slid"] = sl; f["kind"] = kind; return f
def windows(n):
    if n < 200: return [(s, n // 4) for s in (0, n // 4, n // 2)]
    out = []
    for parts, cnt in ((4, 4), (16, 16), (64, 48)):
        w = n // parts
        if w >= 40: out += [(int(s), w) for s in np.linspace(0, n - w, cnt)]
    return out
def look(P, near, pairs=400, both=True):
    n = len(P); X = [np.ascontiguousarray(P[:, k], np.float32) for k in range(3)]; XR = [np.ascontiguousarray(x[::-1]) for x in X]; R = np.random.default_rng(0); res = []
    for s, w in windows(n):
        i, j = R.integers(0, w, (2, pairs)); k = np.abs(i - j) > max(2, w // 200); i, j = i[k], j[k]; a = np.linalg.norm(P[s + i] - P[s + j], axis=1)
        if a.std() < .3: continue
        for back in ((0, 1) if both else (0,)):
            v = scan(XR if back else X, i, j, a, n - w)         # place p in the (reversed) list
            p = np.arange(n - w); q = n - p - w if back else p; v = np.where(np.abs(q - s) < max(near, w if back else 0), -1, v)
            if not back: v = np.where(q < s, -1, v)             # each pair of places once
            if v.max() < .3: continue
            rest = float(np.percentile(v[v > -1], 99)); 
            for _ in range(3):
                b = int(v.argmax()); c = float(v[b])
                if c < .4: break
                B = (P[::-1] if back else P)[b:b + w]; f = judge(P[s:s + w], B); res.append((s, w, back, int(q[b]) - s, c, rest, f)); v[max(0, b - w // 20 - 2):b + w // 20 + 2] = -1
    return res
if __name__ == "__main__":
    want = [x for x in sys.argv[1:] if not x.startswith("from=") and x != "notmoth"]; start = next((x[5:] for x in sys.argv[1:] if x.startswith("from=")), None)      # from=NAME: carry on from there
    for n in names():
        if start and n != start: continue
        start = None
        if "one-round" in n or (want and not any(x in n for x in want)): continue
        if "notmoth" in sys.argv and "moth" in n: continue
        P = raw(n)[::3 if "moth" in n else 1]                   # MOTH: each colour lasts about six frames, so every third is enough
        if len(P) < 60 or P.std() < .3: print(f"{n}: too short or one colour", flush=True); continue
        near = min(1000, len(P) // 10); res = look(P, near); best = max(res, key=lambda r: r[4]) if res else None; kinds = {}
        for r in res: kinds.setdefault(r[6]["kind"], []).append(r)
        print(f"{n}: {len(P)} {'thirds of ' if 'moth' in n else ''}frames, {len(res)} places tried;", ", ".join(f"{k} {len(v)}" for k, v in kinds.items() if k != "-") or "nothing", f"| highest agreement of distances {best[4]:.3f} at lag {best[3]}" if best else "", flush=True)
        for k in ("TURNED", "flat sheet TURNED", "plain repeat", "plain repeat, flat", "recoloured", "uneven", "line of colours"):
            for s, w, back, lag, c, rest, f in sorted(kinds.get(k, []), key=lambda r: -r[1] * 10 - r[6]["held"])[:4 if "TURNED" in k else 2]: print(f"    {k}: from {s}, {w} frames, lag {lag}{' backwards' if back else ''}; distances {c:.3f} (99th in 100 of all places {rest:.3f}); turn {f['angle']:.1f}{' mirrored' if f['mirror'] else ''}, scale {f['scale']:.3f}, held-out {f['held']:.3f} (slid {f['slid']:.3f}, free {f['free']:.3f}, unturned {f['same']:.3f}), miss {f['miss']:.2f}, stretches {f['sv']}, spread {f['spread']}")
