"""Check 1b: our held video with DIAGONAL's own dots on it.   python held_dots.py make | python held_dots.py"""
import sys, subprocess, numpy as np; from common import *
c = np.load(f"{W}/colours.npy"); n = len(c) // 3; T = c.reshape(n, 3, 3)
if sys.argv[1:] == ["make"]:
    m = np.rint(np.median(T, 1)).repeat(3, 0); v = np.memmap(f"{W}/v.yuv", np.uint8, "r").reshape(-1, 3750); f = open(f"{W}/heldd.yuv", "wb")
    for i in range(0, len(v), 2000):
        b = v[i:i + 2000].astype(np.float32); o = np.zeros_like(b)
        for k, (s, e) in enumerate(((0, 2500), (2500, 3125), (3125, 3750))): p = b[:, s:e]; d = p - np.median(p, 1)[:, None]; o[:, s:e] = m[i:i + 2000, k:k + 1] + np.where(np.abs(d) > 3, d, 0)
        f.write(np.clip(np.rint(o), 0, 255).astype(np.uint8).tobytes())
    f.close(); rate = str(sum(int(l.split(",")[1]) for l in open(f"{W}/packets.csv") if l.split(",")[1].isdigit()) * 8 // 1470); com = ["nice", "ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "1", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "50x50", "-r", "30", "-i", f"{W}/heldd.yuv", "-c:v", "libvpx", "-g", "128", "-auto-alt-ref", "1", "-lag-in-frames", "25", "-b:v", rate]
    for name, more in (("helddots1", []), ("helddots2", ["-qmin", "40", "-qmax", "63"])):
        for p in "12": subprocess.run(com + more + ["-pass", p, "-passlogfile", f"{W}/{name}", f"{W}/{name}.webm"], check=True)
        subprocess.run(["nice", "ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{W}/{name}.webm", "-f", "rawvideo", "-pix_fmt", "yuv420p", f"{W}/{name}.yuv"], check=True); print(name, "bytes", len(open(f"{W}/{name}.webm", "rb").read()), flush=True)
    sys.exit()
for name, x in (("DIAGONAL", c), ("OURS, held, with dots, same rate", video("helddots1")), ("OURS, held, with dots, coarse", video("helddots2"))):
    p = rgb(x[:n * 3].reshape(n, 3, 3)); d = [L(p[:, i] - p[:, j]) for i, j in ((0, 1), (1, 2), (0, 2))]; into = np.r_[0, L(p[1:, 0] - p[:-1, 2])]; k = into > 6
    print(f"== {name}: {len(x)} frames; differences 1-2, 2-3, 1-3, 50th 90th 99th in 100:", *(np.percentile(q, [50, 90, 99]).round(2) for q in d)); print("   share of threes with d23 over 2, 4, 6, 10:", [round(float((d[1] > q).mean()), 4) for q in (2, 4, 6, 10)], f"| after a change over 6 into the three ({k.sum()}): middle d12 {np.median(d[0][k]):.2f}, d23 {np.median(d[1][k]):.2f}", "| video against the colour sent, middle and 99th: %s" % np.percentile(L(p - rgb(np.median(T, 1))[:, None]), [50, 99]).round(2))
