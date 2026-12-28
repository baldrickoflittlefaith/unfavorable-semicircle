"""frame_rule.py: when a video made at F pictures a second was saved at 30, exactly when did each picture come on? -> frame_rule.tsv
Saved frame i shows picture floor(i x F/30 + p). p, the head start, is the habit: it depends on the program that did it. ffmpeg gives p = F/60 (checked with ffmpeg 9.1
at the end of this script). At 25 a second, p from 0.333 to 0.500 repeats frame 3 of each six, and 0.500 to 0.667 repeats frame 4. "wrong" = colour changes that
land on a frame that should be a repeat. The first frames count too, so nothing is allowed for extra frames at the start, except where "lead" says so.
Speeds are given: they come from habits.txt no. 2 and from the wiki's true sizes. Run: nice python3 -I analysis/file-habits/frame_rule.py"""
import csv, os, subprocess, sys
sys.path.insert(0, os.path.abspath("analysis/file-habits"))
import numpy as np
from measure import yuv
G = np.arange(-2, 600) / 600 + 1e-7   # just above each step, so exact ties are told apart
def head(d, f):
    i = np.arange(len(d) + 1); best = []
    for lead in (0, 1, 2):
        w = np.array([d[lead:][np.diff(np.floor((i[:len(i) - lead]) * f / 30 + p)) == 0].sum() + d[:lead].sum() for p in G]); m = w.min(); g = G[w <= m]; g = np.sort(np.where(g > .99, g - 1, g)) if g.min() < 0 and g.max() > .99 else g; best.append((int(m), lead, g.min(), g.max()))
        if m <= .001 * d.sum(): break
    return min(best)
def steps(x): return np.abs(np.diff(x[:, :3], axis=0)).max(1) > 4
SPEED = {"STEM": 25, "BROTHER": 23, "FOND": 4, "BELT": 15, "DUAL": 15, "CULLET": 25, "MOTH": 25, "AZO": 25, "CFO": 25, "COEF": 25, "DIFF": 25, "GEN": 25, "NODE": 25, "PORT": 25, "RUN": 25, "FMI": 25, "REVI": 25, "SECOND": 25, "STRAND": 25}
if __name__ == "__main__":
    out = open("analysis/file-habits/frame_rule.tsv", "w"); print("account work item speed changes wrong lead head_start_from to ffmpeg_would_give".replace(" ", "\t"), file=out)
    for r in csv.DictReader(open("analysis/file-habits/measures.tsv"), delimiter="\t"):
        f = SPEED.get(r["work"])
        if not f or r["fps"] != "30" or r["account"] == "copy" or (r["work"] in ("BROTHER", "DUAL", "MOTH") and " 0" not in r["item"]): continue
        d = steps(yuv(r["path"], int(r["w"]), int(r["h"]), [], ["-frames:v", "40000"])); w, l, a, b = head(d, f)
        print(r["account"], r["work"], r["item"], f, int(d.sum()), w, l, f"{a:.3f}", f"{b:.3f}", f"{f / 60:.3f}", sep="\t", file=out, flush=True)
    raw = np.random.default_rng(1).integers(0, 256, (900, 3), np.uint8).repeat(256, 0).tobytes()
    for f in (4, 15, 23, 25):
        for name, o in (("-r 30", ["-r", "30"]), ("fps filter", ["-vf", "fps=30"]), ("fps filter, down", ["-vf", "fps=30:round=down"]), ("fps filter, up", ["-vf", "fps=30:round=up"])):
            b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "16x16", "-r", str(f), "-i", "-", *o, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], input=raw, capture_output=True).stdout
            d = steps(np.frombuffer(b, np.uint8).reshape(-1, 256, 3)[:, 0].astype(float)); w, l, a, c = head(d, f); print("test", "ffmpeg", name, f, int(d.sum()), w, l, f"{a:.3f}", f"{c:.3f}", f"{f / 60:.3f}", sep="\t", file=out)
