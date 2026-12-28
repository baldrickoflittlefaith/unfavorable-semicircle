"""by_product.py: the rule of old_ffmpeg.py on every file whose speed was changed, as calculated and moved by one frame; and, for LOCK and BRILL 49999, the filter "fps" of the ffmpeg here.
Not planned beforehand. Run from the project folder: nice PYTHON -B analysis/shotcut/by_product.py > analysis/shotcut/by_product.txt"""
import glob, subprocess, sys
import numpy as np
sys.path.insert(0, "analysis/shotcut")
from speed_rule import C, G, L0, B0, key, plain, rgb, wrong
from old_ffmpeg import old
def fps_filter(n, F, f):
    k = np.arange(int(n * F / f) + 50); a = np.zeros((len(k), 32, 3), np.uint8); a[:, :, 0] = (k & 255)[:, None]; a[:, :, 1] = (k >> 8)[:, None]
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "16x2", "-r", str(F), "-i", "-", "-vf", f"fps={f}", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], input=a.tobytes(), capture_output=True).stdout
    z = np.frombuffer(b, np.uint8).reshape(-1, 32, 3)[:, 0].astype(int); return (z[:, 0] + 256 * z[:, 1])[:n]
S = [("BROTHER", "series/brother-*.rgb", 23, 30), ("HARVEST", "one-offs/harvest.rgb", 14, 15), ("FOND", "series/fond-*.rgb", 4, 30), ("DUAL", "series/dual-*.rgb", 15, 30), ("BELT", "belt/*.rgb", 15, 30)] + [(w.upper(), f"one-offs/{w}*.rgb", 25, 30) for w in ("azo", "cfo", "coef", "diff", "gen", "node", "port", "run", "revi")]
for name, pat, F, f in S:
    r = []
    for q in sorted(glob.glob(C + pat), key=key):
        x = rgb(q); d = np.abs(np.diff(x, axis=0)).max(1) > 4; s = old(len(x), F, f); m = np.r_[0, s[:-1]]
        r.append((min(wrong(d, plain(len(x), F, f, p)) for p in G[::5]), wrong(d, s), wrong(d, m)))
    r = np.array(r); fit = lambda c: (r[:, c] <= r[:, 0] + .001)
    print(f"{name}\t{F}>{f}\t{len(r)} files\tfit the rule as calculated {fit(1).sum()}\tmoved by one frame {(fit(2) & ~fit(1)).sum()}\tneither {(~fit(1) & ~fit(2)).sum()}\twrong where fitted: at most {np.minimum(r[:, 1], r[:, 2]).max():.4f}", flush=True)
B = B0()
for k in range(16):
    y = rgb(C + f"brine/{k}.rgb").mean(1); n = len(y); sc = lambda s: np.corrcoef(y[(s >= 0) & (s < len(B))], B[s[(s >= 0) & (s < len(B))]])[0, 1]
    print(f"BRINE {k}\t55.5>30\trule as calculated {sc(old(n, 55.5, 30) + 10000 * k):.5f}\tbest even rule, 1,200 starts {max(sc(plain(n, 55.5, 30, p) + 10000 * k) for p in np.arange(-600, 600) / 100 + 1e-7):.5f}\tmoved by one frame {sc(np.r_[0, old(n, 55.5, 30)[:-1]] + 10000 * k):.5f}", flush=True)
for name, q, Q in (("LOCK", "one-offs/lock.rgb", L0()), ("RELOCK", "one-offs/relock.rgb", L0()), ("BRILL 49999", "one-offs/brill-49999-long.rgb", B)):
    y = rgb(C + q).mean(1); s = fps_filter(len(y), 38, 30); print(f"{name}\t38>30\tfps filter of the ffmpeg here {np.corrcoef(y, Q[s])[0, 1]:.5f}\tknown rule, p = 0.35 {np.corrcoef(y, Q[plain(len(y), 38, 30, .35)])[0, 1]:.5f}\tframes that differ {(s != plain(len(y), 38, 30, .35)).sum()}", flush=True)
