"""Are the ten numbered videos of July 2016 the BRINE videos again?
Reduces each numbered video to one average colour per frame, as viewer/composites.py does for BRINE, and compares it with
all 16 BRINE videos, frame by frame: brightness, and each channel after the colours are mirrored green to magenta.
Run: python3 -I analysis/numbered-brine/compare.py      (from the project folder; about a minute)"""
import glob, os, subprocess, json
import numpy as np
V = "archive-org/unfavorablesemicircle_201912/youtube2/"
ORDER = "260265 673624 160096 629096 544105 537539 953125 254167 347862 113450".split()
CACHE = os.environ.get("NB_CACHE", "/tmp/numbered-brine/"); os.makedirs(CACHE, exist_ok=True)      # reduced videos, made again when missing


def numbered(n):
    c = CACHE + n + ".rgb"
    if not os.path.exists(c):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", glob.glob(V + n + "-*")[0], "-vf", "scale=1:1:flags=area", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", c], check=True)
    return np.fromfile(c, np.uint8).reshape(-1, 3).astype(float)


def corr(a, b):
    n = min(len(a), len(b)); return np.corrcoef(a[:n], b[:n])[0, 1]


audio = {}
for v in json.load(open("viewer/web/manifest.json"))["videos"]:
    if v["coll"] == "brine": audio.setdefault(v["audio"], []).append("BRINE " + v["slug"])
sound = {v["slug"][9:]: v["audio"] for v in json.load(open("viewer/web/manifest.json"))["videos"] if v["slug"].startswith("numbered-")}
B = [np.fromfile(f"viewer/composites/brine/{i}.rgb", np.uint8).reshape(-1, 3).astype(float) for i in range(16)]
for n in ORDER:
    a = numbered(n)
    r = [corr(a.mean(1), b.mean(1)) for b in B]
    o = np.argsort(r)[::-1]
    b = B[o[0]]; m = min(len(a), len(b))
    ch = " ".join("%s-%s %+.2f" % (p, q, corr(a[:, i], b[:, j])) for i, p in enumerate("RGB") for j, q in enumerate("RGB"))
    ctl = max(abs(corr(np.roll(a[:m].mean(1), s), b[:m].mean(1))) for s in np.random.default_rng(1).integers(50, m - 50, 200))
    print(n, len(a), "frames | same soundtrack:", audio.get(sound[n]), "| brightness best: BRINE %d %.3f, next BRINE %d %.3f, slid out of step %.3f |" % (o[0], r[o[0]], o[1], r[o[1]], ctl), ch)
