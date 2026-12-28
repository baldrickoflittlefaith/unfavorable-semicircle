"""Makes analysis/layout/tab.npz: the colour and the darkest dot of each of the 77,417 short clips of the first channel.

    python3 analysis/layout/make_tab.py        in the main folder; about 3 minutes with four processor cores

Needs numpy, ffmpeg, and the clips in the folder "unfavorable semicircle" (python3 tools/get_videos.py --channel first).
It joins the programs ext.py and table.py of analysis/hunt/pictures, which made the table first. The rows are those of
the first version of the list of videos (LIST below), whose order differs from analysis/videos.csv. Each is measured on
the clip's 31st frame, 50 x 50 pixels, or on its last frame if it is shorter:

    y, u, v, rgb      the middle value (median) of brightness and of both colour values, and the colour these give
    dx, dy, depth     column and row of the darkest pixel, and by how much it is darker than y
    wid, std          the number of pixels more than 3 levels from y, and the spread of the brightness
    ok                whether the clip has a picture; nine have only sound
    season, num, ch, t, mrgb     season (99 for BRILL), number, letter, time and colour, copied from that list"""
import csv
import gzip
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor

import numpy as np

PICTURE, COLOUR = 50 * 50, 25 * 25                         # bytes of brightness, and of each colour value, in a frame
FRAME = PICTURE + 2 * COLOUR
TOGETHER = 60                                              # clips given to one run of ffmpeg
LIST = "analysis/hunt/kept/videos-first-version.csv.gz"
OUT = "analysis/layout/tab.npz"


def ffmpeg(*words):
    return subprocess.run(["ffmpeg", "-v", "error", "-nostdin", *words, "-f", "rawvideo", "-"], capture_output=True).stdout


def alone(path):
    """The 31st frame of one clip, or its last."""
    raw = ffmpeg("-threads", "1", "-i", "file:" + path, "-map", "0:v:0", "-pix_fmt", "yuv420p", "-vf", "scale=50:50", "-frames:v", "31")
    n = len(raw) // FRAME
    return raw[(n - 1) * FRAME:n * FRAME] if n else None


def together(paths):
    """The 31st frame of each of these clips."""
    if all(os.path.isfile(p) for p in paths):
        n = len(paths)
        take = "".join(f"[{i}:v]trim=start_frame=30:end_frame=31,setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v{i}];" for i in range(n))
        inputs = [w for p in paths for w in ("-an", "-threads", "1", "-i", "file:" + p)]
        raw = ffmpeg("-threads", "1", *inputs, "-filter_complex", take + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[o]",
                     "-map", "[o]", "-fps_mode", "passthrough")
        if len(raw) == FRAME * n:
            return [raw[i * FRAME:(i + 1) * FRAME] for i in range(n)]
    return [alone(p) for p in paths]                       # one of them is too short, has no picture, or another size


def main():
    with gzip.open(LIST, "rt", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    paths = ["unfavorable semicircle/" + os.path.basename(r["path"]) for r in rows]
    frames, ok = np.zeros((len(rows), FRAME), np.uint8), np.zeros(len(rows), bool)
    with ThreadPoolExecutor(4) as pool:
        starts = range(0, len(rows), TOGETHER)
        for start, group in zip(starts, pool.map(together, (paths[s:s + TOGETHER] for s in starts))):
            for i, raw in enumerate(group, start):
                if raw:
                    frames[i], ok[i] = np.frombuffer(raw, np.uint8), True
            if start // TOGETHER % 200 == 199:
                print(f"{start + len(group):,} of {len(rows):,} clips", flush=True)
    lost = [paths[i] for i in np.flatnonzero(~ok) if not paths[i].endswith(".m4a")]
    if lost:
        raise SystemExit(f"{len(lost)} clips are missing or cannot be read, the first of them {lost[0]}")
    bright, blue, red = frames[:, :PICTURE], frames[:, PICTURE:PICTURE + COLOUR], frames[:, PICTURE + COLOUR:]
    y, u, v = (np.median(a, 1).astype(np.float32) for a in (bright, blue, red))
    scaled = 1.164383 * (y - 16)
    rgb = np.stack([scaled + 1.596 * (v - 128), scaled - .3918 * (u - 128) - .813 * (v - 128), scaled + 2.0172 * (u - 128)], 1).clip(0, 255)
    darkest = bright.argmin(1)
    np.savez(OUT, y=y, u=u, v=v, rgb=rgb, dx=darkest % 50, dy=darkest // 50, depth=y - bright.min(1).astype(float),
             wid=(np.abs(bright.astype(np.int16) - y[:, None]) > 3).sum(1), ok=ok, std=bright.astype(np.float32).std(1),
             season=np.array([int(r["season"] or 99) for r in rows]),
             num=np.array([int(r["number"]) if r["number"].isdigit() else -1 for r in rows]), ch=np.array([r["char"] for r in rows]),
             t=np.array([int(r["time_utc_epoch"] or 0) for r in rows]), mrgb=np.array([[int(r[c] or -1) for c in "rgb"] for r in rows]))
    print(f"{OUT}: {len(rows):,} clips, {(~ok).sum()} without a picture")


if __name__ == "__main__":
    main()
