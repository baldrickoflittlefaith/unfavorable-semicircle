"""Frame means of videos, 3 bytes per frame (same method as viewer/composites.py). Usage: reduce.py OUTDIR VIDEO..."""
import os, re, subprocess, sys, time
import numpy as np
out = sys.argv[1]
for src in sys.argv[2:]:
    name = re.sub(r"[^a-z0-9]+", "-", os.path.basename(src).lower().split("-")[0]).strip("-")
    dst = f"{out}/{name}.rgb"
    if os.path.exists(dst): continue
    t = time.time()
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src],
                                   check=True, capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2])
    p = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", src, "-map", "0:v:0", "-fps_mode", "passthrough",
                          "-sws_flags", "accurate_rnd+full_chroma_int+full_chroma_inp", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    n = 0
    with open(dst + ".part", "wb") as f:
        while buf := p.stdout.read(w * h * 3 * 1024):
            a = np.frombuffer(buf, np.uint8).reshape(-1, w * h, 3)
            n += len(a); f.write(((a.sum(1, dtype=np.uint32) * 2 + w * h) // (2 * w * h)).astype(np.uint8).tobytes())
    assert p.wait() == 0, src
    os.replace(dst + ".part", dst); print(name, f"{w}x{h}", n, f"{time.time() - t:.0f}s", flush=True)
