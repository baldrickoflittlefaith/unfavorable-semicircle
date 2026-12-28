"""gen18.py WORK: test B5. Do the outermost pixels of GEN's frames carry anything that the frame's colour does not explain? Marks in CHECKS.txt.   python -B gen18.py WORK > gen18.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, subprocess, pathlib, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; F = str(P / "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐GEN.mp4"); W = pathlib.Path(sys.argv[1]); W.mkdir(parents=True, exist_ok=True); rng = np.random.default_rng(18)
def read(f, n=None):
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:v:0", "-fps_mode", "passthrough"] + (["-frames:v", str(n)] if n else []) + ["-pix_fmt", "yuv420p", "-f", "rawvideo", "-"]
    b = np.frombuffer(subprocess.run(c, capture_output=True, stdin=subprocess.DEVNULL).stdout, np.uint8); s = 50 * 50 + 2 * 625; b = b[:len(b) // s * s].reshape(-1, s); return b[:, :2500].reshape(-1, 50, 50), b[:, 2500:3125].reshape(-1, 25, 25), b[:, 3125:].reshape(-1, 25, 25)
def rings(Y):
    Y = Y.astype("f4"); m = np.median(Y[:, 20:30, 20:30].reshape(len(Y), -1), 1); o = {}
    for n, a in (("border, outer 4 pixels", 0), ("pixels 12 to 16", 12)):
        b = 50 - a; o[n] = np.stack([Y[:, a:a + 4, 16:34].mean((1, 2)), Y[:, b - 4:b, 16:34].mean((1, 2)), Y[:, 16:34, a:a + 4].mean((1, 2)), Y[:, 16:34, b - 4:b].mean((1, 2))], 1) - m[:, None]
    return o, m
def test(name, Y, U, V):
    o, m = rings(Y); u = np.median(U[:, 8:17, 8:17].reshape(len(U), -1), 1); v = np.median(V[:, 8:17, 8:17].reshape(len(V), -1), 1); C = np.stack([m, u, v], 1).astype("f8") - 128; D = np.diff(C, axis=0, prepend=C[:1]); D2 = np.roll(D, 1, 0); B = np.concatenate([np.ones((len(C), 1)), C, D, D2, np.abs(D), C ** 2 / 128, (C[:, :1] < -110)], 1); k = len(C) // 2; out = []
    for n, y in o.items():
        w = np.linalg.lstsq(B[:k], y[:k], rcond=None)[0]; r = y[k:] - B[k:] @ w; s = []
        for j in range(4):
            q = r[:, j] - r[:, j].mean(); f = np.abs(np.fft.rfft(q[:len(q) // 4096 * 4096].reshape(-1, 4096) * np.hanning(4096))) ** 2; p = f.mean(0)[4:]; loc = np.array([np.median(p[max(0, i - 40):i + 41]) for i in range(len(p))]); s.append((y[k:, j].std(), q.std(), float((q[1:] * q[:-1]).mean() / (q.var() + 1e-12)), float((p / (loc + 1e-12)).max())))
        s = np.array(s); print("  %-24s %-24s spread before %s, left over %s levels; next frame alike %s; highest line %s times its surroundings" % (name, n, *("/".join("%.2f" % x for x in s[:, i]) for i in range(4))), flush=True); out.append((r, s))
    return out
if __name__ == "__main__":
    Y, U, V = read(F); print("GEN: %d frames (sides: top/bottom/left/right)" % len(Y)); test("GEN", Y, U, V)
    n = 12000; m = [np.median(z[:n].reshape(n, -1), 1) for z in (Y, U, V)]; bits = rng.integers(0, 2, n // 2).repeat(2)[:n]
    for lv in (0, 1, 2, 4):
        y = np.clip(m[0][:, None, None].repeat(50, 1).repeat(50, 2), 16, 235); R = np.ones((50, 50), bool); R[4:-4, 4:-4] = False; y = np.where(R[None] & (bits[:, None, None] > 0), y + lv, y).astype(np.uint8); b = np.concatenate([y.reshape(n, -1), m[1][:, None].repeat(625, 1).astype(np.uint8), m[2][:, None].repeat(625, 1).astype(np.uint8)], 1).tobytes(); f = W / ("plant%d.mp4" % lv)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "50x50", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "23", "-threads", "1", str(f)], input=b); o = test("planted, %d levels" % lv, *read(f)); r = o[0][0].mean(1); z = bits[len(bits) // 2:][:len(r)] * 2. - 1; print("      likeness of what is left with the planted marks: %.2f" % np.corrcoef(r, z)[0, 1])
