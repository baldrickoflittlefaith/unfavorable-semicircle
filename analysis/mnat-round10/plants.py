"""plants.py WORK LIMIT VIDEO... : TEST CASES made by this project. Lays words, drawings and squares (or a lighter frame) on single frames of a video, codes it again as its file is coded, and counts how many frames.c + judge.py find.
Prints, for each shape and level, the share found at LIMIT units. Marks: CHECKS.txt. Run from the project folder; WORK holds the program frames."""
import os; os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, subprocess, pathlib, zlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from judge import *
LEV = [3, 5, 10, 20, 40, 80, 120]; SH = ["word", "drawing", "square"]
G5 = {"O": "01110 10001 10001 10001 10001 10001 01110", "X": "10001 10001 01010 00100 01010 10001 10001", "H": "10001 10001 10001 11111 10001 10001 10001", "L": "10000 10000 10000 10000 10000 10000 11111", "T": "11111 00100 00100 00100 00100 00100 00100"}
G3 = {"O": "111 101 101 101 111", "X": "101 101 010 101 101", "H": "101 101 111 101 101", "L": "100 100 100 100 111", "T": "111 010 010 010 010"}
def word(W, H):
    G, w, h = (G5, 5, 7) if W >= 32 else (G3, 3, 5); L = ["OXHLT"] if W >= 32 else ["OXH", "LT"]; m = np.zeros((len(L)*(h+1)-1, len(L[0])*(w+1)-1), bool)
    for j, s in enumerate(L):
        for i, a in enumerate(s): m[j*(h+1):j*(h+1)+h, i*(w+1):i*(w+1)+w] = np.array([list(r) for r in G[a].split()]) == "1"
    return m
def ring():
    y, x = np.mgrid[-4:5, -4:5]; r = np.hypot(x, y); return ((r > 3.4) & (r < 4.6)) | ((x == 0) & (r < 3.4)) | ((y == 0) & (r < 3.4))
def info(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,width,height,avg_frame_rate:format=duration", "-of", "default=nw=1", str(f)], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout; d = dict(l.split("=", 1) for l in r.split()); a, b = map(int, d["avg_frame_rate"].split("/")); return d["codec_name"], int(d["width"]), int(d["height"]), a/b, float(d["duration"])
def cut(f, t, n, W, H, out=None):
    c = ["ffmpeg", "-nostdin", "-v", "fatal", "-threads", "1", "-ss", "%.3f" % t, "-i", str(f), "-map", "0:v:0", "-frames:v", str(n), "-fps_mode", "passthrough"]
    if out: return subprocess.run(c+["-c", "copy", "-y", str(out)], stdin=subprocess.DEVNULL)
    b = subprocess.run(c+["-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL).stdout; k = W*H+2*((W+1)//2)*((H+1)//2); return np.frombuffer(b[:len(b)//k*k], "u1").reshape(-1, k).copy()
def size(f, t, n):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=size", "-of", "csv=p=0", "-read_intervals", "%.3f%%+#%d" % (t, n), str(f)], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.split(); return np.mean([int(x.strip(",")) for x in r[1:]])
EXTRA = []   # further settings of the VP8 coder (rival.py)
def code(x, W, H, fps, codec, want, out):
    """coded again; for H.264 the quality is moved until the bytes a frame agree within 10 %"""
    base = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "%dx%d" % (W, H), "-r", "30", "-i", "-"]; got = 0
    if codec in ("vp8", "vp9"):
        q = want
        for _ in range(4):
            for p in (1, 2): subprocess.run(base+["-c:v", "libvpx" if codec == "vp8" else "libvpx-vp9", "-b:v", str(max(1000, int(q*8*30))), "-g", "128", "-threads", "1", "-quality", "good", "-cpu-used", "1", *EXTRA, "-pass", str(p), "-passlogfile", str(out)+".log"]+(["-f", "null", "-"] if p == 1 else [str(out)]), input=x.tobytes(), stderr=subprocess.DEVNULL)
            got = size(out, 0, 100000)
            if abs(got/want-1) < .1: break
            q *= want/got
    else:
        lo, hi = 5., 50.
        for _ in range(8):
            q = (lo+hi)/2; subprocess.run(base+["-c:v", "libx264", "-crf", "%.1f" % q, "-threads", "1", "-pix_fmt", "yuv420p", str(out)], input=x.tobytes()); got = size(out, 0, 100000)
            if abs(got/want-1) < .1: break
            lo, hi = (q, hi) if got > want else (lo, q)
    return got
def stats(D, f, o): subprocess.run([str(D/"frames"), str(f), str(o)], check=True, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL); return np.fromfile(o, DT)
def run(D, f, limit, places=40, pic=False, quiet=False, seed=10):
    codec, W, H, fps, du = info(f); tag = "%08x" % zlib.crc32(str(f).encode()); r0 = stats(D, f, D/(tag+".st")); N = len(r0); cuts, scs = scale(r0); r0t = r0['t'].copy(); del r0; (D/(tag+".st")).unlink(); rng = np.random.default_rng([seed, zlib.crc32(str(f).encode())])
    jobs = [(s, l) for s in range(3) for l in range(len(LEV)) for _ in range(places)]; rng.shuffle(jobs); hit = {}; seg = min(5000, N-2); jobs = list(map(tuple, jobs)); near = []; M = [word(W, H), ring(), np.ones((12, 12) if W >= 32 else (6, 6), bool)]
    while jobs:
        t = rng.uniform(0, max(0, du-seg/fps-1)) if N > seg+60 else 0; x = cut(f, t, seg, W, H); n = len(x); at = []; p = 6
        if n < 20: break
        while p < n-6 and jobs: s, l = jobs.pop(); at.append((p, s, l)); p += int(rng.integers(12, 20))
        y = x.copy(); sc = scs[min(len(scs)-1, max(0, int(np.searchsorted(cuts, np.searchsorted(r0t, t+seg/fps/2), 'right'))-1))]
        for p, s, l in at:
            a = y[p, :W*H].reshape(H, W).astype(int); sg = lambda b: round(LEV[l]*219/255)*(1 if np.median(b) < 126 else -1)
            if s == 2 and pic: a += sg(a)
            else: m = M[s]; j, i = rng.integers(0, H-m.shape[0]+1), rng.integers(0, W-m.shape[1]+1); b = a[j:j+m.shape[0], i:i+m.shape[1]]; b[m] += sg(b[m])
            y[p, :W*H] = np.clip(a, 0, 255).reshape(-1)
        want = size(f, t, seg); o = D/(tag+(".webm" if codec[0] == "v" else ".mp4")); got = code(y, W, H, fps, codec, want, o); r = stats(D, o, D/(tag+".st")); zz = height(r["s"], cls(r), sc); z = zz.max(1); free = np.ones(len(z), bool); free[:3] = False
        for p, s, l in at:
            if p < len(z): hit.setdefault((s, l), []).append((z[p], int(zz[p].argmax()))); free[max(0, p-3):p+4] = False
        near.append((got/want, np.quantile(z[free], .5) if free.any() else 0, (z[free] > limit).mean() if free.any() else 0))
    for e in (".webm", ".mp4", ".st", ".webm.log-0.log", ".mp4.log-0.log"): (D/(tag+e)).unlink(missing_ok=True)
    return hit, near, N
def table(hit, limit):
    out = []
    for s in range(3): out.append(SH[s]+": "+" ".join("%d:%3.0f%%" % (LEV[l], 100*np.mean([h[0] > limit for h in hit[(s, l)]])) if (s, l) in hit else "%d:-" % LEV[l] for l in range(len(LEV))))
    return " | ".join(out)
def least(hit, limit, s):
    """the faintest level from which on every level is found in 90 % or more"""
    b = None
    for l in reversed(range(len(LEV))):
        if (s, l) not in hit or np.mean([h[0] > limit for h in hit[(s, l)]]) < .9: break
        b = LEV[l]
    return b
if __name__ == "__main__":
    D = pathlib.Path(sys.argv[1]); C = float(sys.argv[2])
    for f in sys.argv[3:]:
        pic = f.startswith("pic:"); f = f[4:] if pic else f; h, near, N = run(D, f, C, pic=pic); print(pathlib.Path(f).name[:30], N, "bytes made/asked %s, middle height of free frames %.2f, free frames over the limit %.5f" % (" ".join("%.2f" % a[0] for a in near), np.mean([a[1] for a in near]), np.mean([a[2] for a in near]))); print("   ", table(h, C)); print("    faintest at C, 2.5, 3, 4:", [[least(h, c, s) for s in range(3)] for c in (C, 2.5, 3, 4)], flush=True)
