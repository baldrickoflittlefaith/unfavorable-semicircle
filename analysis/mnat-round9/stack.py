"""stack.py OUTDIR [part]: test 2. Highest, lowest and mean of every pixel, less the middle colour of its frame, in two halves of a video. Run from the project folder. Marks in CHECKS.txt."""
import os; os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, subprocess, pathlib, glob, numpy as np, resource
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30)); O = pathlib.Path(sys.argv[1])/"stack"; O.mkdir(parents=True, exist_ok=True)
Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"
def files():
    f = sum([sorted(glob.glob("one-offs/%s/*.*" % d)) for d in ("first-channel", "second-channel", "ot-channel", "stabilitory-newing")], [])
    f += ["one-offs/twitter/depth-joined/DEPTH concat-EZjXKBDxSE0.mp4"]+sum([sorted(glob.glob(Y+p)) for p in ("*BREADTH 0*", "*LOCUS 0*", "*LOCUS 1-*", "*MOTH 0*", "*DUAL 0*", "*BROAD 0*", "FEND 0*", "FEND 1-*", "FEND 5*", "FOND 0*", "*SLIM 0*", "*SLIM 1-*", "*CLEAN 0*", "*CLEAN 1-*", "*/♐BROTHER 0*", "♐BROTHER 0*", "544105*")], [])
    f += sorted(glob.glob("brine/BRINE 0*"))+sorted(glob.glob("stabilitory-newing-BELT/⊕BELT 0.*"))+sorted(glob.glob("stabilitory-newing-BROTHER/*BROTHER 0-*"))+sorted(glob.glob(T+"*.*m*"))+sorted(glob.glob(T+"*/*0*.mp4"))
    return [x for x in f if x.endswith((".mp4", ".webm", ".mkv"))]
def probe(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split(); w, h = map(int, r[0].strip(",").split(",")[:2]); return w, h, float(r[1])
def frames(f, w, h, t0=0, du=None):
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1"]+(["-ss", str(t0)] if t0 else [])+(["-t", str(du)] if du else [])+["-i", str(f), "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    p = subprocess.Popen(c, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL); n = w*h*3*100
    while True:
        b = p.stdout.read(n)
        if len(b) < w*h*3*20: break
        yield np.frombuffer(b[:len(b)//(w*h*3)*(w*h*3)], np.uint8).reshape(-1, h, w, 3)
    p.stdout.close(); p.wait()
def maps(it):
    hi, lo, me = [], [], []; n = 0
    for x in it:
        x = x.astype(np.float32); x -= np.median(x.reshape(len(x), -1, 3), axis=1)[:, None, None]; x[:, :2] = 0; x[:, -2:] = 0; x[:, :, :2] = 0; x[:, :, -2:] = 0
        hi.append(x.max(0)); lo.append(x.min(0)); me.append(x.mean(0)); n += len(x)
    return np.array(hi), np.array(lo), np.array(me), n
def clean(m): m = m-np.median(m, 0, keepdims=True); return (m-np.median(m, 1, keepdims=True)).ravel()
def like(c, op, g=0, rng=None):
    H, W = c.shape[1:3]
    if g: c = np.array([np.roll(z, (g*rng.integers(H//g), g*rng.integers(W//g)), (0, 1)) for z in c])
    k = len(c)//2; a, b = clean(op(c[:k])), clean(op(c[k:])); s = a.std()*b.std(); return float((a*b).mean()-a.mean()*b.mean())/s if s > 1e-9 else 0.
OPS = (("highest", 0, lambda c: c.max(0)), ("lowest", 1, lambda c: c.min(0)), ("mean", 2, lambda c: c.mean(0)))
def judge(name, M, out, rng):
    H, W = M[0].shape[1:3]; g = 16 if min(H, W) >= 48 else 4; s = []
    for n, i, op in OPS:
        v = like(M[i], op); L = [like(M[i], op, g, rng) for _ in range(25)]; s += ["%s %.2f (luck %.2f)%s" % (n, v, max(L), " PASS" if v >= .2 and v > max(L) else "")]
    mm = M[2].mean(0); print("%-46s %3dx%-3d %6d frames  %s  strength: mean map %.2f, highest %.0f, lowest %.0f" % (name[:46], W, H, M[3], "  ".join(s), clean(mm).std(), M[0].max(), M[1].min()), flush=True); np.savez_compressed(O/(name.replace("/", "_")+".npz"), hi=M[0].max(0), lo=M[1].min(0), me=M[2].mean(0), h1=M[2][:len(M[2])//2].mean(0), h2=M[2][len(M[2])//2:].mean(0))
    return "PASS" in "".join(s)
def word():   # the letters O X H L T, 5 x 7
    G = ["0111010001100011000110001100010111 0", "1000110001010100010001010100011000 1", "1000110001100011111110001100011000 1", "1000010000100001000010000100001111 1", "1111100100001000010000100001000010 0"]
    m = np.zeros((48, 48), bool)
    for k, s in enumerate(G): m[20:27, 8+6*k:13+6*k] = np.array(list(s.replace(" ", "")), int).reshape(7, 5) == 1
    return m
def plants(rng):
    f = glob.glob(Y+"*LOCUS 0*")[0]; x = np.concatenate(list(frames(f, 50, 50, 600, 100)))[:3000]; base = np.median(x.reshape(len(x), -1, 3), 1)[:, None, None].repeat(50, 1).repeat(50, 2)
    for every in (1, 100):
        for lv in (0, 2, 5, 10, 20, 40):
            y = base.astype(float).copy(); m = np.zeros((50, 50), bool); m[:48, :48] = word(); y[::every, m] += np.where(y[::every, :1, 0] > 200, -lv, lv); y = np.clip(y, 0, 255).astype(np.uint8); q = O/"plant.mp4"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "23", "-pix_fmt", "yuv420p", "-threads", "1", str(q)], input=y.tobytes()); judge("PLANT %d levels, one frame in %d" % (lv, every), maps(frames(q, 50, 50)), O, rng)
if __name__ == "__main__":
    rng = np.random.default_rng(9)
    if len(sys.argv) > 2 and sys.argv[2] == "plants": plants(rng); sys.exit()
    for f in files():
        if len(sys.argv) > 2 and sys.argv[2] not in f: continue
        w, h, du = probe(f); n = pathlib.Path(f).stem; n = n if "AZO" in n or "FORM" in n or len(n) < 40 else n[:40]
        if "stabilitory-newing-BROTHER" in f: n = "SN "+n
        if f.endswith(".mp4") and "one-offs/s" in f: n += " mp4"
        it = frames(f, w, h) if du <= 2400 else (z for t in (0, du/2) for z in frames(f, w, h, t, 1200)); M = maps(it)
        if M[3] < 60 or len(M[0]) < 2: print(n, "too short", M[3]); continue
        judge(n, M, O, rng)
