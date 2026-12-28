"""Every colour list as true pixels: name -> (pixels, row length or 0, rate factor). The rate factor is pixels made per pixel shown (1 unless pixels were dropped)."""
import glob, re, pathlib, numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[2]; C = str(ROOT / "viewer/composites") + "/"
key = lambda p: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p)]
def raw(p): a = np.fromfile(p, np.uint8); return a[:len(a) // 3 * 3].reshape(-1, 3)
def undo(x, f, g=30):
    "takes out the frames that must be repeats if the video was made at f and saved at g; also: changes at those frames, and by luck"
    d = np.abs(np.diff(x.astype(np.int16), axis=0)).max(1) > 1; best = None
    for ph in np.arange(0, 1, 1 / 60):
        r = np.diff(np.floor(np.arange(len(x)) * f / g + ph + 1e-9).astype(int)) == 0; q = d[r].sum()
        if best is None or q < best[0]: best = (q, d.mean() * r.sum(), r)
    return x[np.r_[True, ~best[2]]], best[0], best[1]
RATE = dict(port=25, run=25, node=25, cfo=25, gen=25, coef=25, brother=23, dual=15)
ROW = {"port": 332, "run": 449, "node": 699, "cfo": 365, "gen": 240, "coef": 83, "brother": 512, "harvest": 700, "fond": 200, "golden": 769, "broad": 1000, "jalvinsach": 1000, "rapid": 500, "loyal": 256, "form": 1664,
       "lock": 197.36, "relock": 197.36, "brill-49999-long": 789.5, "brine": 540.5, "clean": 495.5, "bring": 73.5, "strand": 599, "rate": 128, "belt": 365}
DROP = {"lock": 38 / 30, "relock": 38 / 30, "brill-49999-long": 38 / 30, "brine": 55.5 / 30, "clean": 31 / 30, "bring": 2.}
FIRST_TWICE = {"loyal", "rapid"}
SERIES = ["brother", "fond", "form", "broad", "clean", "dual", "fend", "slim"]
def lists():
    import sys; sys.path.insert(0, str(ROOT / "analysis/mnat-repo/solids"))
    done = set()
    for s in SERIES:
        P = [p for p in sorted(glob.glob(C + f"series/{s}-*.rgb") + glob.glob(C + f"one-offs/{s}-*.rgb"), key=key) if "2b" not in p]; done |= set(P)
        if s == "fond":
            from fond_load import colours
            x = colours()
        else: x = np.concatenate([undo(raw(p), RATE[s])[0] if s in RATE else raw(p) for p in P])
        yield s, x, ROW.get(s, 0), DROP.get(s, 1.)
    yield "brine", np.concatenate([raw(p) for p in sorted(glob.glob(C + "brine/*.rgb"), key=key)]), ROW["brine"], DROP["brine"]
    yield "belt", raw(C + "belt.rgb"), 0, 1.
    for p in sorted(glob.glob(C + "one-offs/*.rgb") + glob.glob(C + "clips/*.rgb") + glob.glob(C + "series/*.rgb"), key=key):
        if p in done: continue
        n = p[len(C):-4]; b = n.split("/")[1]
        if b.startswith("moth") and b not in ("moth-0", "moth-6", "moth-15", "moth-30", "moth-45") or b.startswith("locus") and b not in ("locus-0", "locus-12"): continue
        x = raw(p); note = ""
        if len(x) < 480: continue
        if b == "harvest": x = x.reshape(700, 750, 3)[:, [c for c in range(750) if c % 15 != 8]].reshape(-1, 3)
        elif b in RATE: x = undo(x, RATE[b])[0]
        elif b not in ("cullet", "stem", "stem-one-round", "root") and not b.startswith("locus"):
            for f in (15, 20, 24, 25, 23, 10, 12, 5, 6):                    # an unknown rule of repeats: at least 200 changes expected by luck, under 2% of them seen
                y, q, luck = undo(x, f)
                if luck > 200 and q < .02 * luck: x = y; n += f"@{f}"; break
        if b in FIRST_TWICE: x = x[1:]
        yield n, x, ROW.get(b, 0), DROP.get(b, 1.)
