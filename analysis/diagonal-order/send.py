"""Send our own lists through video as DIAGONAL was: 50 x 50, 30 a second, VP8, DIAGONAL's picture bit rate, its own bright dots.   WORK=... send.py NAME..."""
import sys, subprocess, numpy as np; from data import *
v = np.memmap(f"{W}/v.yuv", np.uint8, "r").reshape(-1, 3750); rate = str(sum(int(l.split(",")[1]) for l in open(f"{W}/packets.csv") if l.split(",")[1].isdigit()) * 8 // 1470)
for name in sys.argv[1:]:
    T = np.load(f"{W}/made-{name}.npy")[:14700]; c = np.rint(yuv(np.clip(T.reshape(-1, 3), 0, 255))); f = open(f"{W}/s.yuv", "wb")
    for i in range(0, len(c), 2000):
        m = c[i:i + 2000]; b = v[i:i + len(m)].astype(np.float32); o = np.zeros_like(b)
        for k, (s, e) in enumerate(((0, 2500), (2500, 3125), (3125, 3750))): p = b[:, s:e]; d = p - np.median(p, 1)[:, None]; o[:, s:e] = m[:, k:k + 1] + np.where(np.abs(d) > 3, d, 0)
        f.write(np.clip(np.rint(o), 0, 255).astype(np.uint8).tobytes())
    f.close(); com = ["nice", "ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "1", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "50x50", "-r", "30", "-i", f"{W}/s.yuv", "-c:v", "libvpx", "-g", "128", "-auto-alt-ref", "1", "-lag-in-frames", "25", "-b:v", rate]
    for p in "12": subprocess.run(com + ["-pass", p, "-passlogfile", f"{W}/s", f"{W}/s.webm"], check=True)
    subprocess.run(["nice", "ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{W}/s.webm", "-f", "rawvideo", "-pix_fmt", "yuv420p", f"{W}/v-{name}.yuv"], check=True)
    X = load("v-" + name); d = L(X - T[:len(X)]); e = np.sort(np.stack([L(X[:, i] - X[:, (i + 1) % 3]) for i in range(3)], 1), 1); print(f"{name}: {len(X)} triangles sent, {len(open(f'{W}/s.webm','rb').read())} bytes (DIAGONAL's pictures {int(rate)*1470//8}); colour received against sent, middle {np.median(d):.2f}, 90th {np.percentile(d,90):.2f} levels; two corners within half a level: {(e[:,0]<.5).mean():.2f}; sides short, middle, long (medians) {np.median(e,0).round(2)}", flush=True)
