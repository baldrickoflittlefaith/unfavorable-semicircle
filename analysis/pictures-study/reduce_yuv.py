"""Quick frame means for the very long videos: averages the stored Y, U, V planes and converts the mean to RGB (BT.601, limited range).
Usage: reduce_yuv.py OUTDIR STEP VIDEO...   (STEP 2 keeps every second frame)"""
import os, re, subprocess, sys, time
import numpy as np
out, step = sys.argv[1], int(sys.argv[2])
for src in sys.argv[3:]:
    dst = f"{out}/" + re.sub(r"[^a-z0-9]+", "-", os.path.basename(src).lower().split("-")[0]).strip("-") + f".s{step}.rgb"
    if os.path.exists(dst): continue
    t = time.time(); fr = 50 * 50 * 3 // 2; parts = []
    p = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", src, "-map", "0:v:0", "-fps_mode", "passthrough",
                          "-vf", rf"select=not(mod(n\,{step}))", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    while b := p.stdout.read(fr * 4096):
        a = np.frombuffer(b, np.uint8).reshape(-1, fr)
        parts.append(np.stack([a[:, :2500].mean(1, dtype=np.float32), a[:, 2500:3125].mean(1, dtype=np.float32), a[:, 3125:].mean(1, dtype=np.float32)], 1))
    assert p.wait() == 0, src
    y, u, v = np.concatenate(parts).T; y = 1.164383 * (y - 16); u -= 128; v -= 128
    rgb = np.stack([y + 1.596027 * v, y - .391762 * u - .812968 * v, y + 2.017232 * u], 1)
    np.clip(rgb.round(), 0, 255).astype(np.uint8).tofile(dst + ".part"); os.replace(dst + ".part", dst); print(os.path.basename(dst), len(rgb), f"{time.time() - t:.0f}s", flush=True)
