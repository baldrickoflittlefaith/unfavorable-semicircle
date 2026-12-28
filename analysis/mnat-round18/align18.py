"""align18.py NAME|plants: test A2. Frames lined up by half pixels before they are averaged; the two halves of a video by themselves. Marks in CHECKS.txt.   python -B align18.py all OUTDIR > align18.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, glob, subprocess, pathlib, resource, numpy as np, scipy.fft as sf
from PIL import Image
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30)); P = pathlib.Path(__file__).resolve().parents[2]; O2 = str(P / "one-offs/second-channel") + "/"; O1 = str(P / "one-offs/first-channel") + "/"
F = {"UPRIGHT": O2 + "*UPRIGHT*", "LOVE": O2 + "LOVE*", "HULL": O2 + "*HULL*", "RECOVER": O2 + "*RECOVER*", "LANYARD": O2 + "*LANYARD*", "CREM": O2 + "CREM*", "RETIO": O2 + "RETIO*", "WINGSET": O2 + "WINGSET*", "REDLOC": O2 + "REDLOC*", "LONE": O2 + "LONE*", "PER": O1 + "*PER*", "DELOCK": O1 + "*DELOCK*", "CRIMP": O2 + "*CRIMP*"}
M = 4; rng = np.random.default_rng(18)
def frames(f):
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2])
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
    x = np.frombuffer(b, np.uint8); x = x[:len(x) // (w * h) * w * h].reshape(-1, h, w); keep = np.r_[True, (np.abs(np.diff(x.astype(np.int16), axis=0)).mean((1, 2)) > .5)]; y = x[keep]; y = y[y.reshape(len(y), -1).std(1) > 2]
    if len(y) > 600: y = y[np.linspace(0, len(y) - 1, 600).astype(int)]
    y = y.astype("f4"); return y - y.mean((1, 2), keepdims=True), len(x), int(keep.sum())
S = np.arange(-2 * M + 1, 2 * M) / 2; SH = [(a, b) for a in S for b in S]
def slid(x, dy, dx):
    """by parts of a pixel, as mnat does: the mean of the four pixels round the place, weighted"""
    n, h, w = x.shape; yy = np.clip(np.arange(h) + dy, 0, h - 1); xx = np.clip(np.arange(w) + dx, 0, w - 1); y0 = yy.astype(int); x0 = xx.astype(int); y1 = np.minimum(y0 + 1, h - 1); x1 = np.minimum(x0 + 1, w - 1); fy = (yy - y0)[None, :, None].astype("f4"); fx = (xx - x0)[None, None].astype("f4"); a = x[:, y0] * (1 - fy) + x[:, y1] * fy; return a[:, :, x0] * (1 - fx) + a[:, :, x1] * fx
def align(x, rounds=3):
    p = x.mean(0)
    for _ in range(rounds):
        t = p[M:-M, M:-M]; t = t - t.mean(); best = np.full(len(x), -9.); which = np.zeros(len(x), int)
        for i, (dy, dx) in enumerate(SH):
            v = slid(x, dy, dx)[:, M:-M, M:-M]; v = v - v.mean((1, 2), keepdims=True); r = (v * t).sum((1, 2)) / np.sqrt((v * v).sum((1, 2)) * (t * t).sum() + 1e-9); b = r > best; best[b] = r[b]; which[b] = i
        q = np.zeros_like(p)
        for i in np.unique(which): q += slid(x[which == i], *SH[i]).sum(0)
        p = q / len(x)
    return p, np.array(SH)[which]
def like(a, b):
    """best likeness of two averages over shifts of up to 4 pixels"""
    t = b[M:-M, M:-M]; t = t - t.mean(); r = []
    for dy in range(-M, M + 1):
        for dx in range(-M, M + 1): v = a[M + dy:a.shape[0] - M + dy, M + dx:a.shape[1] - M + dx]; v = v - v.mean(); r.append(float((v * t).sum() / np.sqrt((v * v).sum() * (t * t).sum() + 1e-9)))
    return max(r)
def halves(x): k = len(x) // 2; return x[:k], x[k:]
def judge(name, x, note="", out=None, luck=10):
    a, b = halves(x); pa, _ = align(a); pb, _ = align(b); r1 = like(pa, pb); r0 = like(a.mean(0), b.mean(0)); L = []; n, h, w = x.shape; g = 8 if min(h, w) >= 32 else 4
    for _ in range(luck):
        y = np.stack([np.roll(f, (g * rng.integers(h // g), g * rng.integers(w // g)), (0, 1)) for f in x]); c, d = halves(y); L.append(like(align(c)[0], align(d)[0]))
    ok = r1 >= .3 and r1 >= r0 + .1 and r1 > max(L); full, s = align(x)
    if out is not None:
        im = np.concatenate([x.mean(0), full, pa, pb], 1); im = (im - im.min()) / (np.ptp(im) + 1e-9) * 255; Image.fromarray(im.astype(np.uint8)).resize((im.shape[1] * 4, im.shape[0] * 4), 0).save(pathlib.Path(out) / (name + ".png"))
    print("%-9s %4d frames of %3d x %-3d%s halves alike: as posted %.2f, lined up %.2f, luck %.2f; spread of the slides %.1f x %.1f px; strength of the average %.1f -> %.1f  %s" % (name, n, w, h, note, r0, r1, max(L), s[:, 0].std(), s[:, 1].std(), x.mean(0).std(), full.std(), "SLIDING PICTURE" if ok else "-"), flush=True); return ok
def plants(power=.32, name="LOVE", n=20):
    """a known picture, a tenth as strong as the noise of LOVE's frames, sliding"""
    v = np.fromfile(P / "viewer/composites/one-offs/bring.rgb", np.uint8).reshape(-1, 3)[:147 * 73].mean(1).reshape(73, 147); base, _, _ = frames(glob.glob(F[name])[0]); h, w = base.shape[1:]; ok = 0
    for i in range(n):
        y0, x0 = rng.integers(0, v.shape[0] - h - 10), rng.integers(0, v.shape[1] - w - 10); x = np.stack([np.roll(f, tuple(rng.integers(0, 32, 2)), (0, 1)) for f in base]).astype("f4"); sd = x.std()
        for j in range(len(x)): a, b = rng.integers(0, 9, 2); q = v[y0 + a:y0 + a + h, x0 + b:x0 + b + w]; x[j] += (q - q.mean()) / q.std() * sd * power
        ok += judge("plant%d" % i, x, luck=4)
    print("planted pictures found: %d of %d (strength %.2f of the noise's spread; frames of %s)" % (ok, n, power, name))
if __name__ == "__main__":
    out = sys.argv[2] if len(sys.argv) > 2 else None
    if sys.argv[1] == "plants": plants(*([float(sys.argv[2]), sys.argv[3]] if len(sys.argv) > 2 else [])); sys.exit()
    for k in F if sys.argv[1] == "all" else [sys.argv[1]]:
        f = glob.glob(F[k]); f = [z for z in f if not (k == "LANYARD" and z.endswith(".webm"))][0]; x, n, m = frames(f)
        if len(x) < 40: print(k, "too few different frames:", len(x)); continue
        judge(k, x, " (%d frames, %d different)" % (n, m), out)
