"""Is any video's colour plain text?  NEO's is: red/16 is the first half of each byte and green/16 the second half.
Try that on every frame-colour file: 6 orders of channels, 2 ways of rounding, 4 frame-rate repairs. Also one whole letter per channel.
Score: the share of bytes that are printable, and how much their letters look like English (likeness of letter counts)."""
import sys, glob, numpy as np
E = np.array([8.2,1.5,2.8,4.3,12.7,2.2,2.0,6.1,7.0,.15,.77,4.0,2.4,6.7,7.5,1.9,.1,6.0,6.3,9.1,2.8,1.0,2.4,.15,2.0,.07])
def score(b):
    b = b[b != 0]
    if len(b) < 60: return 0, 0
    ok = ((b >= 32) & (b < 127) | (b == 10) | (b == 13)).mean(); l = b | 32; l = l[(l >= 97) & (l < 123)]
    c = np.bincount(l - 97, minlength=26); return ok, (np.corrcoef(c, E)[0, 1] if len(l) > 40 and c.std() else 0)
rows = []; n = 0
for f in sorted(glob.glob("viewer/composites/**/*.rgb", recursive=True)):
    v = np.fromfile(f, np.uint8).reshape(-1, 3).astype(int); v = v[:300000]
    if len(v) < 60: continue
    best = (0, 0, "")
    for step in (1, 30 / 25, 30 / 24, 30 / 15):
        w = v[np.unique((np.arange(int(len(v) / step)) * step).astype(int))]
        tries = {}
        for how, fn in (("round", lambda a: np.minimum((a + 8) // 16, 15)), ("floor", lambda a: a // 16)):
            q = fn(w)
            for a in range(3):
                for b in range(3):
                    if a != b: tries[f"{'RGB'[a]}{'RGB'[b]} {how}"] = q[:, a] << 4 | q[:, b]
        for a in range(3): tries["RGB"[a] + " whole"] = w[:, a]; tries["RGB"[a] + " half"] = w[:, a] // 2
        for k, b in tries.items():
            n += 1; ok, e = score(b)
            if ok * max(e, 0) > best[0] * max(best[1], 0): best = (ok, e, f"{k}, step {step:.2f}")
    rows.append((best[0] * max(best[1], 0), f.split("composites/")[1], len(v), *best))
rows.sort(reverse=True); print(len(rows), "files,", n, "readings. Best reading of each, highest first:\nscore  printable  English  frames  file  reading")
for s, f, m, ok, e, k in rows: print(f"{s:.3f}  {ok:.3f}  {e:.2f}  {m}  {f}  {k}")
