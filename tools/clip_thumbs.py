#!/usr/bin/env python3
"""Thumbnails and lengths for the playlists of short clips on the wiki. One small picture per clip, half a second in, 25 by 25 pixels, plus the clip's length.
Needs only ffmpeg and numpy. Results are kept in wiki/_thumbs/clips.npz, and only new clips are read, so running it again is quick.
    nice python3 tools/clip_thumbs.py          # every clip in wiki/_thumbs/clips.list, which wiki/build.py writes
"""
import re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; HERE = ROOT / "wiki/_thumbs"; KEEP = HERE / "clips.npz"; N = 25

def read(name):
    for at in ("0.5", "0"):   # a clip shorter than half a second still has a first frame
        r = subprocess.run(["ffmpeg", "-nostdin", "-threads", "1", "-ss", at, "-i", ROOT / name, "-map", "0:v:0", "-frames:v", "1", "-vf", f"scale={N}:{N}:flags=area,format=rgb24", "-f", "rawvideo", "-"], capture_output=True)
        if len(r.stdout) == N * N * 3: break
    m = re.search(rb"Duration: (\d+):(\d+):([\d.]+)", r.stderr)
    return name, np.frombuffer(r.stdout, np.uint8).reshape(N, N, 3) if len(r.stdout) == N * N * 3 else np.zeros((N, N, 3), np.uint8), int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else 0

def main():
    want = (HERE / "clips.list").read_text().splitlines(); old = {}
    if KEEP.exists():
        z = np.load(KEEP); old = {n: (p, s) for n, p, s in zip(z["name"].tolist(), z["picture"], z["seconds"])}
    todo = [n for n in want if n not in old]; print(len(want), "clips,", len(todo), "new", flush=True)
    def save():
        names = sorted(old); tmp = KEEP.with_name("clips.new.npz"); np.savez_compressed(tmp, name=np.array(names), picture=np.array([old[n][0] for n in names]), seconds=np.array([old[n][1] for n in names], np.float32)); tmp.replace(KEEP)
    with ThreadPoolExecutor(6) as pool:
        for i, (n, p, s) in enumerate(pool.map(read, todo), 1):
            old[n] = (p, s)
            if i % 20000 == 0: save(); print(i, flush=True)
    if todo: save()
if __name__ == "__main__": sys.exit(main())
