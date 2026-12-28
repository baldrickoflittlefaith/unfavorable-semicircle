"""speed_rule.py: which picture is shown after a change of speed, against the rules of Shotcut (MLT) and ffmpeg. Marks: CHECKS.txt, mark 1.
Run from the project folder: nice PYTHON -B analysis/shotcut/speed_rule.py > analysis/shotcut/speed_rule.txt   (needs numpy, PIL, ffmpeg)
Columns: wrong = share of the colour changes that fall on a frame which the rule makes a repeat."""
import csv, glob, re, subprocess, sys
import numpy as np
from PIL import Image
C = "viewer/composites/"
key = lambda p: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p)]
rgb = lambda p: np.fromfile(p, np.uint8).reshape(-1, 3).astype(float)
def plain(n, F, f, p): return np.floor(np.arange(n) * F / f + p + 1e-9).astype(int)
def mlt(n, F, f): return (np.arange(n) / float(f) * float(F) + .5).astype(np.int64)   # producer_avformat.c, 64-bit floating point
FF = {}
def ff(n, F, f):
    """the pictures ffmpeg shows, read from numbered pictures sent through it"""
    if (F, f) not in FF:
        k = np.arange(60000, dtype=np.uint32); a = np.zeros((60000, 16 * 2, 3), np.uint8); a[:, :, 0] = (k & 255)[:, None]; a[:, :, 1] = (k >> 8 & 255)[:, None]
        b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "16x2", "-r", str(F), "-i", "-", "-r", str(f), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], input=a.tobytes(), capture_output=True).stdout
        z = np.frombuffer(b, np.uint8).reshape(-1, 32, 3)[:, 0].astype(int); FF[F, f] = z[:, 0] + 256 * z[:, 1]
    s = FF[F, f]; return s[:n] if len(s) >= n else np.r_[s, np.arange(n - len(s)) * F // f + s[-1]]
def wrong(d, s): return d[np.diff(s) == 0].sum() / max(1, d.sum())
G = np.arange(600) / 600 + 1e-7
def ranges(ok):
    e = np.flatnonzero(np.diff(np.r_[0, ok.astype(int), 0])); return " and ".join(f"{G[a]:.3f}-{G[b - 1]:.3f}" for a, b in zip(e[::2], e[1::2]))
def repeats(name, x, F, f):
    d = np.abs(np.diff(x, axis=0)).max(1) > 4; n = len(x); w = np.array([wrong(d, plain(n, F, f, p)) for p in G]); m = w.min()
    a, b, c = wrong(d, plain(n, F, f, .5)), wrong(d, mlt(n, F, f)), wrong(d, ff(n, F, f)); moved = int((mlt(n, F, f) != plain(n, F, f, .5)).sum())
    v = "EXCLUDED" if a > .01 and m <= .001 else "open"
    if a <= .001 and c > .001: v = "FITS RULE p = 0.5" + (", TO THE FRAME" if b < a else f", not to the frame ({moved} misplaced repeats due)" if b > a else "")
    print(f"{name}\t{F}>{f}\t{n}\t{int(d.sum())}\tbest {m:.4f} at {ranges(w <= m + 1e-12)}\tp=0.5 {a:.4f}\tShotcut as written {b:.4f}\tffmpeg {c:.4f}\t{v}", flush=True)
def yuv(p):
    o = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "scale=48:48:flags=area", "-pix_fmt", "yuv444p", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(o, np.uint8).reshape(-1, 3, 48 * 48).mean(2)
def known(name, x, Q, F, f, first):
    y = x.mean(1); sc = lambda s: np.corrcoef(y[(s >= 0) & (s < len(Q))], Q[s[(s >= 0) & (s < len(Q))]])[0, 1]; n = len(y)
    P = np.arange(-240, 241) / 60 + 1e-7; r = np.array([sc(plain(n, F, f, p) + first) for p in P]); m = r.max(); ok = P[r > m - 1e-6]
    a, b, c = sc(plain(n, F, f, .5) + first), sc(mlt(n, F, f) + first), sc(ff(n, F, f) + first)
    print(f"{name}\t{F}>{f}\t{n}\tbest likeness {m:.5f} at p {ok.min():.3f} to {ok.max():.3f}\tp=0.5 {a:.5f}\tShotcut as written {b:.5f}\tffmpeg {c:.5f}\t{'EXCLUDED (from the first picture on)' if m - a >= .01 else 'open'}", flush=True)
D = "sources/community-wiki/docs/"
L0 = lambda: np.asarray(Image.open(D + "june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3).astype(float).mean(1)
B0 = lambda: np.asarray(Image.open(D + "june_22_brill_composite.jpg").convert("RGB")).reshape(-1, 3).astype(float).mean(1)
if __name__ == "__main__":
    print("ffmpeg here:", subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.split("\n")[0].split(" Copy")[0])
    print("== CONTROLS made here, colours at random, coded and read back")
    R = np.random.default_rng(5)
    for F, f in ((25, 30), (15, 30), (23, 30), (14, 15)):
        c = R.integers(30, 226, (6000, 3), np.uint8)
        for rule in ("ffmpeg", "Shotcut", "Shotcut, moved by one frame"):
            s = ff(6000, F, f) if rule == "ffmpeg" else mlt(6000, F, f)
            if "moved" in rule: s = np.r_[0, s[:-1]]
            raw = np.repeat(c[s][:, None], 32 * 32, 1).tobytes()
            for enc, ext in ((["-c:v", "libvpx", "-b:v", "400k"], "webm"), (["-c:v", "libx264", "-crf", "24"], "mp4")):
                t = f"{sys.argv[1] if len(sys.argv) > 1 else '/tmp'}/control.{ext}"
                subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "32x32", "-r", str(f), "-i", "-", *enc, "-pix_fmt", "yuv420p", t], input=raw, check=True)
                repeats(f"made by {rule}, {ext}", yuv(t), F, f)
    print("== VIDEOS WITH REPEATS, accepted accounts")
    for k in sorted(glob.glob(C + "series/brother-*.rgb"), key=key): repeats("BROTHER " + k[len(C) + 15:-4], rgb(k), 23, 30)
    repeats("HARVEST", rgb(C + "one-offs/harvest.rgb"), 14, 15)
    for k in sorted(glob.glob(C + "series/fond-*.rgb"), key=key): repeats("FOND " + k[len(C) + 12:-4], rgb(k), 4, 30)
    for k in sorted(glob.glob(C + "series/dual-*.rgb"), key=key): repeats("DUAL " + k[len(C) + 12:-4], rgb(k), 15, 30)
    for k in sorted(glob.glob(C + "belt/*.rgb"), key=key): repeats("BELT " + k[len(C) + 5:-4], rgb(k), 15, 30)
    print("== VIDEOS WITH PICTURES LEFT OUT, against the pictures posted in 2022")
    L, B = L0(), B0()
    known("LOCK", rgb(C + "one-offs/lock.rgb"), L, 38, 30, 0); known("RELOCK", rgb(C + "one-offs/relock.rgb"), L, 38, 30, 0); known("BRILL 49999", rgb(C + "one-offs/brill-49999-long.rgb"), B, 38, 30, 0)
    for k in range(16): known(f"BRINE {k}", rgb(C + f"brine/{k}.rgb"), B, 55.5, 30, 10000 * k)
    print("== DISPUTED ACCOUNTS, made at 25")
    for w in ("azo-0", "azo-1", "azo-2", "azo-3", "azo-4", "cfo", "coef", "diff", "gen", "node", "port", "run", "revi"): repeats(w.upper(), rgb(C + f"one-offs/{w}.rgb"), 25, 30)
    for r in csv.DictReader(open("analysis/file-habits/measures.tsv"), delimiter="\t"):
        if r["work"] in ("FMI", "SECOND", "STRAND") and r["fps"] == "30": repeats(r["work"] + " " + r["item"], yuv(r["path"]), 25, 30)
