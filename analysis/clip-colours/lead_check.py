"""python -B lead_check.py SAMPLE.tsv      Second route, no code shared with measure.py: frames in RGB, and for each frame the share of the pixels that move by more than 2 levels in any channel since the frame before.
A colour change moves nearly all pixels at once, a dot or a smudge a few."""
import sys, subprocess, collections, numpy as np
R = collections.defaultdict(list)
for l in open(sys.argv[1], encoding="utf-8"):
    s, n, f = l.rstrip("\n").split("\t"); w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", "file:" + f], capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2])
    v = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", "file:" + f, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, h * w, 3).astype(np.int16)
    m = (np.abs(np.diff(v, axis=0)).max(2) > 2).mean(1); e = (np.abs(v[-1] - v[0]).max(1) > 2).mean(); R[s].append((m.max(), e, np.flatnonzero(m > .5) + 1, len(v)))
for s, r in R.items():
    c = np.concatenate([x[2] for x in r]).astype(int); h = [round(100 * (c % 3 == i).mean()) for i in range(3)] if len(c) else "-"
    print(f"{s:14s} clips {len(r):3d}  with a frame that moves over half of the pixels {sum(len(x[2]) > 0 for x in r):3d}; such frames a clip {np.median([len(x[2]) for x in r]):4.0f}; by frame number mod 3, % {h}; largest share moved, median {np.median([x[0] for x in r]):.3f}, most {max(x[0] for x in r):.3f}; first to last frame, most {max(x[1] for x in r):.3f}", flush=True)
