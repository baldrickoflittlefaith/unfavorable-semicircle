"""Shared: which files are copies of which video (better-copies/groups.tsv), and decoding of every frame. SCRATCH = folder with arc/, the 2023 archive's files unpacked."""
import resource; resource.setrlimit(resource.RLIMIT_AS, (2900 << 20,) * 2)
import csv, os, subprocess
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; P = H.parents[1]
S = Path(os.environ.get("HELD", Path(__file__).resolve().parents[2] / "work/held-pictures")); ARC = S / "arc/Unfavorable Semicircle Archive"
real = lambda f: str(ARC / f[7:]) if f.startswith("packed/") else str(P / f)
def groups():
    G = {}
    for r in csv.DictReader(open(P / "analysis/better-copies/groups.tsv", encoding="utf-8"), delimiter="\t"):
        if r["v_codec"]: G.setdefault(r["video"], []).append(r)
    return G
def size(f):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", "file:" + real(f)], capture_output=True, text=True).stdout.strip().split(",")
    return int(o[0]), int(o[1])
def stream(f, pix="rgb24", block=1000):
    w, h = size(f); n = w * h * (3 if pix == "rgb24" else 1)
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", "file:" + real(f), "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", pix, "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    while True:
        b = p.stdout.read(n * block)
        if not b: break
        yield np.frombuffer(b[:len(b) // n * n], np.uint8).reshape((-1, h, w, 3) if pix == "rgb24" else (-1, h, w))
def load(f, pix="rgb24"): return np.concatenate(list(stream(f, pix)))
