"""Part A of CHECKS.txt: is the order of the colours in viewer/composites/ red, green, blue?
Run from the project folder:  OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/colour_order.py WORK > analysis/composite-check/colour_order.txt"""
import glob, itertools, json, os, subprocess, sys
import numpy as np
from PIL import Image
W = sys.argv[1] + "/png"; os.makedirs(W, exist_ok=True); PERMS = list(itertools.permutations(range(3))); N = lambda p: "".join("RGB"[i] for i in p)
FF = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "1"]
def raw(src, w, h):   # exactly as viewer/composites.py reads a video
    b = subprocess.run(FF + ["-i", src, "-map", "0:v:0", "-fps_mode", "passthrough", "-sws_flags", "accurate_rnd+full_chroma_int+full_chroma_inp", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, w * h, 3).mean(1)
print("A1. Pure colours through the reading of viewer/composites.py")
for name, want in (("0xFF0000", (255, 0, 0)), ("0x00FF00", (0, 255, 0)), ("0x0000FF", (0, 0, 255))):
    for ext, codec in (("mp4", ["-c:v", "libx264", "-pix_fmt", "yuv420p"]), ("webm", ["-c:v", "libvpx", "-pix_fmt", "yuv420p"])):
        subprocess.run(FF + ["-f", "lavfi", "-i", f"color={name}:s=50x50:d=1:r=30", *codec, f"{W}/t.{ext}"], check=True)
        got = raw(f"{W}/t.{ext}", 50, 50).mean(0); print(f"  {name} {ext}: {got.round(1).tolist()}", "PASS" if np.abs(got - want).max() <= 3 else "FAIL")
m = json.load(open("viewer/web/manifest.json")); path = {r["url"]: r["path"] for r in json.load(open("viewer/routes.json"))}
print("A2. The first 300 frames, as PNG files read by Pillow. Average difference from viewer/composites/ in each order of its channels (video's R G B against ours)"); bad = grey = 0
for v in m["videos"]:
    f = f"viewer/composites/{v['coll']}/{v['slug']}.rgb"
    for q in glob.glob(W + "/f*.png"): os.unlink(q)
    subprocess.run(FF + ["-i", path[v["src"]["original"].split("?")[0]], "-map", "0:v:0", "-fps_mode", "passthrough", "-frames:v", "300", W + "/f%04d.png"], check=True)
    a = np.stack([np.asarray(Image.open(q).convert("RGB")).reshape(-1, 3).mean(0) for q in sorted(glob.glob(W + "/f*.png"))]); b = np.fromfile(f, np.uint8).reshape(-1, 3)[:len(a)].astype(float)
    d = {N(p): np.abs(a - b[:, p]).mean() for p in PERMS}; o = sorted(d, key=d.get); colour = np.abs(a - a.mean(1, keepdims=True)).mean()
    ok = d["RGB"] <= 2 and (o[0] == "RGB" or colour < 2); bad += not ok; grey += colour < 2
    print(f"  {v['coll']}/{v['slug']}: {len(a)} frames, colour {colour:.1f}, RGB {d['RGB']:.2f}, next {next(x for x in o if x != 'RGB')} {min(d[x] for x in d if x != 'RGB'):.2f}", "" if ok else "  <-- LOOK", "(nearly grey)" if colour < 2 else "", flush=True)
print(f"  {len(m['videos'])} videos, {bad} fail, {grey} nearly grey in these frames")
print("A3. By hand from the stored Y, U and V (BT.601: red = Y + 1.402 V, blue = Y + 1.772 U), first 300 frames")
for s in ("one-offs/lock", "series/fond-0", "one-offs/port"):
    v = next(v for v in m["videos"] if f"{v['coll']}/{v['slug']}" == s); src = path[v["src"]["original"].split("?")[0]]
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2])
    b = subprocess.run(FF + ["-i", src, "-map", "0:v:0", "-fps_mode", "passthrough", "-frames:v", "300", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    c = ((w + 1) // 2) * ((h + 1) // 2); x = np.frombuffer(b, np.uint8).reshape(-1, w * h + 2 * c).astype(float); y = (x[:, :w * h].mean(1) - 16) * 255 / 219; u = (x[:, w * h:w * h + c].mean(1) - 128) * 255 / 224; r = (x[:, w * h + c:].mean(1) - 128) * 255 / 224
    a = np.stack([y + 1.402 * r, y - .344136 * u - .714136 * r, y + 1.772 * u], 1).clip(0, 255); b = np.fromfile(f"viewer/composites/{s}.rgb", np.uint8).reshape(-1, 3)[:len(a)].astype(float)
    print(" ", s, {N(p): round(float(np.abs(a - b[:, p]).mean()), 2) for p in PERMS})
