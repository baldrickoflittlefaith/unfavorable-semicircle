"""Measures the tables of the wiki page "The pictures' true sizes" again, with code separate from check.py. Differences:
- which frames repeat is not taken from an assumed speed: in windows of G frames (G = saved speed, or 15 for 4 a second) each place is counted for changes;
- every score is the likeness (correlation) of BRIGHTNESS, nothing smoothed or removed, as on the page Composites. Each distance is calculated directly.
Printed for each: frames, frames x speed, colours left, share of changes at the repeats and elsewhere, likeness at the row, one place off on both sides,
half and double, the best distance from 20 to 3,400, the middle of all these, and the remainder in the last row.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -I analysis/true-sizes-page/remeasure.py > analysis/true-sizes-page/remeasure.txt"""
import glob, re, numpy as np
C = "viewer/composites/"; key = lambda p: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", p)]
def load(pat): return [np.fromfile(p, np.uint8).reshape(-1, 3) for p in sorted(glob.glob(C + pat), key=key) if "2b" not in p]
def like(a, w): return float(np.corrcoef(a[:-w], a[w:])[0, 1])
def every(a, top):
    a = a - a.mean(); n = len(a); m = 2 ** int(np.ceil(np.log2(n + top + 1))); s = np.fft.rfft(a, m)
    return np.fft.irfft(s * np.conj(s), m)[:top + 1] / a.var() / (n - np.arange(top + 1))
def quiet(v, f, g):
    """places of a cycle at which the colour changes least. Cycle g frames, f of them new"""
    out, at, ch, k = [], 0, 0, 0; q = np.gcd(f, g); f, g = f // q, g // q
    for x in v:
        d = np.r_[True, np.abs(np.diff(x.astype(int), axis=0)).max(1) > 1]; n = len(d) // g * g
        rate = d[:n].reshape(-1, g)[1:].mean(0); drop = np.zeros(g, bool); drop[np.argsort(rate)[:g - f]] = True
        r = drop[np.arange(len(x)) % g]; r[0] = False; out.append(x[~r]); at += d[r].sum(); k += r.sum(); ch += d[~r].sum()
    N = sum(map(len, v)); return np.concatenate(out), at / k, ch / (N - k), k
T = [("LOCK", "one-offs/lock.rgb", 0, 30, 197.36), ("RELOCK", "one-offs/relock.rgb", 0, 30, 197.36), ("BRILL 49999", "one-offs/brill-49999-long.rgb", 0, 30, 789.5), ("BRINE", "brine/*.rgb", 0, 30, 540.6),
     ("BROTHER", "series/brother-*.rgb", 23, 30, 512), ("HARVEST", "one-offs/harvest.rgb", 14, 15, 700), ("FOND", "series/fond-*.rgb", 4, 30, 200), ("GOLDEN", "one-offs/golden.rgb", 0, 30, 769),
     ("BROAD", "series/broad-*.rgb", 0, 30, 1000), ("JALVINSACH", "one-offs/jalvinsach.rgb", 0, 30, 1000), ("LOYAL", "one-offs/loyal.rgb", 0, 30, 256), ("RAPID", "one-offs/rapid.rgb", 0, 30, 500),
     ("PORT", "one-offs/port.rgb", 25, 30, 332), ("RUN", "one-offs/run.rgb", 25, 30, 449), ("NODE", "one-offs/node.rgb", 25, 30, 699), ("CFO", "one-offs/cfo.rgb", 25, 30, 365), ("GEN", "one-offs/gen.rgb", 25, 30, 240),
     ("COEF", "one-offs/coef.rgb", 25, 30, 83), ("REVI", "one-offs/revi.rgb", 25, 30, 32), ("CLEAN", "series/clean-*.rgb", 0, 30, 495.5), ("BRING", "one-offs/bring.rgb", 0, 30, 73.5), ("DUAL", "series/dual-*.rgb", 15, 30, 769), ("CULLET", "one-offs/cullet.rgb", 25, 30, 960)]
for n, pat, f, g, w in T:
    v = load(pat); N = sum(map(len, v))
    if f: k, at, ch, r = quiet(v, f, g); s = f"{N} frames x {f}/{g} = {N * f / g:.1f}; {r} repeats, change there {at:.2%}, elsewhere {ch:.1%}; left {len(k)}"
    else: k = np.concatenate(v); s = f"{N} frames, all kept"
    if n in ("LOYAL", "RAPID"): k = k[1:]; s += "; first frame left out"
    a = k.astype(np.float64).mean(1); W = int(round(w)); top = min(3400, len(a) // 3); c = every(a, top); b = int(np.argmax(c[20:])) + 20
    print(f"{n}: {s}\n   row {w}: {like(a, W):.3f}; one less {like(a, W - 1):.3f}, one more {like(a, W + 1):.3f}; half {like(a, max(1, round(w / 2))):.3f}, double {like(a, int(round(2 * w))):.3f}; best {b} ({c[b]:.3f}); middle, sign ignored, {np.median(np.abs(c[20:])):.3f}; rows {len(a) / w:.3f}, left over {len(a) - int(len(a) / w + 1e-9) * w:.1f}", flush=True)
