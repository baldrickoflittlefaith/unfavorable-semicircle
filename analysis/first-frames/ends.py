"""A of CHECKS.txt: the first 12 and last 12 frames of every file, and 10 stretches of 60 frames at random places. Writes ends.tsv (one line a file) and WORK/frames/*.npy (scratch, not kept).
Run from the project folder:  OMP_NUM_THREADS=1 nice PYTHON -B analysis/first-frames/ends.py SCRATCH WORK > analysis/first-frames/ends.tsv"""
import sys, os, re, subprocess, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from files import files
rng = np.random.default_rng(1)
def probe(p): return json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,start_time:format=duration,start_time", "-of", "json", p], capture_output=True, text=True).stdout)
def read(p, w, h, at=None, n=12):
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1"] + (["-ss", f"{at:.3f}"] if at else []) + ["-i", p, "-an", "-fps_mode", "passthrough", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True).stdout, np.uint8).reshape(-1, h, w, 3).astype(int)
def dots(f): g = f.mean(-1); return np.abs(g - np.median(g)) > 40
def pair(a, b):
    big = int(np.abs(a.mean(-1) - b.mean(-1)).max()); col = float(np.abs(np.median(a, (0, 1)) - np.median(b, (0, 1))).max()); x, y = dots(a), dots(b); n = min(x.sum(), y.sum()); o = (x & y).sum() / max(1, (x | y).sum()) if n >= 3 else np.nan
    v = "SAME" if big <= 3 or (o >= .8 and col <= 3) else "NEWDOTS" if col <= 3 and o <= .3 else "DIFF" if col > 3 else "?"
    return v, big, round(col, 1), (None if np.isnan(o) else round(float(o), 2))
if __name__ == "__main__":
    S, W = sys.argv[1:3]; os.makedirs(W + "/frames", exist_ok=True)
    print("title", "copy", "vcodec", "rate", "seconds", "sound", "v0-1", "biggest", "colour", "dots", "1-2", "2-3", "3-4", "last3", "last2", "last1", "control SAME", "control NEWDOTS", "pairs", "first six colours", "last six colours", sep="\t")
    for t, ch, cp, p in files(S):
        j = probe(p); v = [s for s in j["streams"] if s["codec_type"] == "video"][0]; a = [s for s in j["streams"] if s["codec_type"] == "audio"]; w, h = v["width"], v["height"]; d = float(j["format"].get("duration", 0))
        f = read(p, w, h); e = read(p, w, h, max(0, d - 3), 400)[-12:]; ctl = []
        for at in np.sort(rng.uniform(3, max(4, d - 6), 10)): c = read(p, w, h, at, 60); ctl += [pair(c[i], c[i + 1])[0] for i in range(len(c) - 1)]
        P = [pair(f[i], f[i + 1]) for i in range(4)]; Q = [pair(e[i - 1], e[i])[0] for i in (-3, -2, -1)] if len(e) > 3 else ["-"] * 3; m = lambda x: " ".join(",".join(str(int(k)) for k in np.median(i, (0, 1))) for i in x); n = max(1, len(ctl))
        np.save(f"{W}/frames/{t} {cp}.npy", f.astype(np.uint8)); np.save(f"{W}/frames/{t} {cp} end.npy", e.astype(np.uint8))
        print(t, ch + " " + cp, v["codec_name"], v["r_frame_rate"], round(d, 3), a[0]["codec_name"] if a else "none", *P[0], P[1][0], P[2][0], P[3][0], *Q, round(ctl.count("SAME") / n, 3), round(ctl.count("NEWDOTS") / n, 3), len(ctl), m(f[:6]), m(e[-6:]), sep="\t", flush=True)
