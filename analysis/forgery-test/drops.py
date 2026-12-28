"""Which pixels go missing when N numbered frames at F a second are saved at 30 (or another speed) by ffmpeg's defaults?
Frame number is written in the colour of a 2x2 frame (raw video in, raw video out: no compression)."""
import subprocess, sys, numpy as np
def kept(n, fin, fout, how=("-r",)):
    a = np.arange(n, dtype=np.uint32); px = np.stack([a >> 16 & 255, a >> 8 & 255, a & 255], 1).astype(np.uint8)
    raw = np.repeat(px[:, None, :], 4, 1).tobytes()
    args = ["-r", str(fout)] if how[0] == "-r" else ["-vf", f"fps={fout}" + (":round=" + how[1] if len(how) > 1 else "")]
    o = run(raw, fin, args)
    q = np.frombuffer(o, np.uint8).reshape(-1, 4, 3)[:, 0].astype(int); return q[:, 0] << 16 | q[:, 1] << 8 | q[:, 2]
def run(raw, fin, args):
    return subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "2x2", "-framerate", str(fin), "-i", "pipe:0", *args,
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"], input=raw, stdout=subprocess.PIPE, check=True).stdout
if __name__ == "__main__":
    print("size: 49342 / 197.36^2 =", round(49342 / 197.36 ** 2, 4), "(38/30 =", round(38 / 30, 4), "); 197.36 x that =", round(49342 / 197.36, 2))
    true = np.floor(np.arange(49342) * 19 / 15 + .35).astype(int); un = np.setdiff1d(np.arange(62500), true)
    for how in (("-r",), ("fps",), ("fps", "down"), ("fps", "up"), ("fps", "zero")):
        k = kept(62500, 38, 30, how); g = np.setdiff1d(np.arange(62500), k); m = min(len(k), len(true))
        print("38 -> 30", how, "frames", len(k), " same frame at", (k[:m] == true[:m]).mean().round(4), " dropped", len(g), " exactly the right ones:", np.array_equal(g, un), " in common", len(np.intersect1d(g, un)))
    print("frames a slower or faster public format could have shown, made from the 38-a-second file:")
    for f in (6, 12, 15, 25, 60):
        k = np.unique(kept(62500, 38, f)); print(f"  {f:3d} a second: pictures {len(k)}, of the 13158 unseen {len(np.intersect1d(k, un))}, every pixel: {len(k) == 62500}")
