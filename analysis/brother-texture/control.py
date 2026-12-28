"""Controls, all made by this project. python -B -I control.py make STORE LIST.tsv WORK N        python -B -I control.py run STORE LIST.tsv WORK OUT.tsv exact|even|drift
make: textures drawn by seed 100 -> edges by Pillow or ffmpeg -> BROTHER's floor and steps -> one pixel a frame, 23 a second saved as 30, H.264, 50 x 50 -> read back
run: every control against its own texture and 100 others drawn by its number"""
import sys, os, subprocess, tempfile; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + "/../pictures-study"); import numpy as np
from PIL import Image, ImageFilter; from unrate import fit, source_index
mode, store, lst, work = sys.argv[1:5]; L = [l.rstrip("\n").split("\t") for l in open(lst)][1:]
FF = ["ffmpeg", "-v", "error", "-nostdin", "-y"]
def edges(a, how):
    """a: 512 x 512 x 3 uint8; padded round the edge so that it still tiles"""
    p = np.pad(a, ((8, 8), (8, 8), (0, 0)), mode="wrap")
    if how == 0: b = np.asarray(Image.fromarray(p).filter(ImageFilter.FIND_EDGES))
    else:
        v = "format=gbrp," + ("prewitt" if how == 1 else "edgedetect=low=0.04:high=0.12:mode=wires:planes=r+g+b") + ",format=rgb24"
        r = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "528x528", "-i", "-", "-vf", v, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], input=p.tobytes(), stdout=subprocess.PIPE, check=True); b = np.frombuffer(r.stdout, np.uint8).reshape(528, 528, 3)
    return b[8:-8, 8:-8].astype(np.float32)
def steps(e):
    g = e.mean(2); lo, hi = np.quantile(g, [.83, .97]); hi = max(hi, lo + 1); v = np.clip((e - lo) / (hi - lo), 0, 1); return np.array([0, 64, 128, 255], np.uint8)[(v * 3).round().astype(int)]
def video(a, d):
    p = a.reshape(-1, 3); f = np.repeat(np.repeat(p[:, None, None], 50, 1), 50, 2)
    f0 = subprocess.Popen(FF + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", "-r", "23", "-i", "-", "-vf", "fps=30", "-c:v", "libx264", "-threads", "1", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-b:v", "12k", d + "/a.mp4"], stdin=subprocess.PIPE)
    for i in range(0, len(f), 4096): f0.stdin.write(f[i:i + 4096].tobytes())
    f0.stdin.close(); assert f0.wait() == 0; r = subprocess.run(["ffmpeg", "-v", "error", "-i", d + "/a.mp4", "-vf", "scale=1:1:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, check=True).stdout; os.remove(d + "/a.mp4")
    x = np.frombuffer(r, np.uint8).reshape(-1, 3).astype(np.float32); w, ph, _ = fit(x, 23); s = source_index(len(x), 23, ph); s -= s[0]; m = np.maximum(np.bincount(s), 1); o = np.stack([np.bincount(s, x[:, c]) / m for c in range(3)], 1)
    return np.pad(o, ((0, max(0, 262144 - len(o))), (0, 0)))[:262144].reshape(512, 512, 3).astype(np.float32)
def rgb(n): a = np.load(f"{store}/{n}.npy"); return (np.repeat(a[..., :1], 3, 2) if a.shape[2] < 3 else a[..., :3]).copy()
def size(a, w): return np.asarray(Image.fromarray(a).resize((w, w), Image.LANCZOS))
if mode == "make":
    os.makedirs(work, exist_ok=True); R = np.random.default_rng(100); ok = [l[0] for l in L if min(int(l[3]), int(l[4])) >= 512]; pick = R.choice(len(ok), 48, replace=False); f = open(work + "/made.tsv", "a"); d = tempfile.mkdtemp(dir=work)
    for i in range(int(sys.argv[5])):
        n, n2 = ok[pick[i]], ok[pick[24 + i]]; how = i % 3; tn, dy, dx = R.integers(8), R.integers(512), R.integers(512); s = float(np.exp(R.uniform(np.log(.25), np.log(4)))); m = round(512 * s)
        for kind in ("plain", "layered", "resized"):
            o = f"{work}/{kind}-{i:02d}.npy"
            if os.path.exists(o): continue
            if kind == "resized": a = size(rgb(n), m); r = -(-1024 // m); a = np.tile(a, (r, r, 1)); a = a[dy % (a.shape[0] - 511):, dx % (a.shape[1] - 511):][:512, :512]; e = edges(a, how)
            else: e = edges(size(rgb(n), 512), how); e = np.roll(e, (dy, dx), (0, 1))
            q = steps(e)
            if kind == "layered": q = np.maximum(q, steps(edges(size(rgb(n2), 512), how)))
            q = np.rot90(q if tn < 4 else q[:, ::-1], tn % 4); b = video(np.ascontiguousarray(q), d); np.save(o, b); c = np.corrcoef(b.mean(2).ravel(), q.mean(2).ravel())[0, 1]
            f.write(f"{kind}\t{i}\t{n}\t{n2 if kind == 'layered' else ''}\t{how}\t{tn}\t{dy}\t{dx}\t{s if kind == 'resized' else 1:.4f}\t{c:.3f}\t{(b.mean(2) < 4).mean():.3f}\n"); f.flush(); print(kind, i, "kept by the video %.3f" % c, flush=True)
else:
    from lib import *; from layout import remake; fo = open(sys.argv[5], "a"); M = [l.rstrip("\n").split("\t") for l in open(work + "/made.tsv")]; done = {tuple(l.split("\t")[:2]) for l in open(sys.argv[5])}
    for m in M:
        if (m[0], m[1]) in done: continue
        g = target(remake(np.load(f"{work}/{m[0]}-{int(m[1]):02d}.npy").reshape(-1, 3), sys.argv[6], 500 + int(m[1]))); 
        if not g.std() > 0: fo.write(f"{m[0]}\t{m[1]}\tblank\t0\t0\t0\n"); fo.flush(); print(m[0], m[1], "blank: the edge program found no edge"); continue
        TC, TF, TP = targets([g]); R = np.random.default_rng(1000 + int(m[1])); o = [L[j][0] for j in R.choice(len(L), 101, replace=False) if L[j][0] != m[2]][:100 if m[0] != "resized" else 25]; res = []
        for n in [m[2]] + o:
            ch = channels(np.load(f"{store}/{n}.npy"))
            if not ch or (m[0] == "resized" and not {"grey", "alpha"} & {q for q, _ in ch}): continue
            with torch.no_grad(): r = (stageB if m[0] == "resized" else stageA)(ch, TC, TP if m[0] == "resized" else TF)[0]
            res.append((n, r))
        if res[0][0] != m[2]: print(m[0], m[1], "own texture has no usable channel"); fo.write(f"{m[0]}\t{m[1]}\tblank\t0\t0\t0\n"); fo.flush(); continue
        for n, r in res: fo.write(f"{m[0]}\t{m[1]}\t{n}\t{int(n == m[2])}\t{r[0]:.3f}\t{r[1]:.4f}\t" + "\t".join(map(str, r[2:])) + "\n")
        fo.flush(); print(m[0], m[1], "own %.1f, best other %.1f" % (res[0][1][0], max(r[0] for _, r in res[1:])), res[0][1][3:], "true size", m[8], flush=True)
