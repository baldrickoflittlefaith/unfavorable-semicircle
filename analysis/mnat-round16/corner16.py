"""Test 8 of CHECKS.txt: is a square of 4 x 4 pixels in the top left corner darker than its surroundings, and in which files?   usage: PY -B corner16.py RAR > corner16.txt    RAR = folder with YouTube's MP4 copies of the archive of 2023"""
import collections, os, re, subprocess, sys; import numpy as np
R = os.path.dirname(os.path.abspath(__file__)) + "/../../"; d = collections.defaultdict(dict)
for r in ("one-offs", "brine", "stabilitory-newing-BROTHER", "youtube2", sys.argv[1]):
    for p, _, fs in os.walk(r if r[0] == "/" else R + r):
        for f in sorted(fs):
            m = re.match(r"^[♐⊕ ]*(.*?)(-[\w-]{11})?\.(webm|mp4|mkv)$", f)
            if m and not re.fullmatch(r"\d+|BRILL \d+|EL \d+|(NIL|LEE|RIA|CAB|MUL|DEPTH|POINT) ?\d+", m[1].strip()): d[m[1].strip().replace("_", " ")].setdefault("mp4" if m[3] == "mp4" else "webm", p + "/" + f)
def look(f):
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,width,height", "-show_entries", "packet=flags", "-read_intervals", "%+#300", "-of", "csv", f], stdin=subprocess.DEVNULL, capture_output=True, text=True).stdout.split("\n"); s = [l.split(",") for l in q if l.startswith("stream")][0]; key = [("K" in l.split(",")[1]) for l in q if l.startswith("packet")]
    if min(int(s[2]), int(s[3])) < 48: return None
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:v:0", "-frames:v", "300", "-fps_mode", "passthrough", "-vf", "crop=16:16:0:0", "-pix_fmt", "gray", "-f", "rawvideo", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout; a = np.frombuffer(raw, np.uint8)[:len(raw) // 256 * 256].reshape(-1, 16, 16).astype(float); c = a[:, :4, :4].mean((1, 2)); ring = (a[:, :8, :8].sum((1, 2)) - 16 * c) / 48; v = c - ring; other = a[:, 4:8, 4:8].mean((1, 2)) - (a[:, :8, :8].sum((1, 2)) - 16 * a[:, 4:8, 4:8].mean((1, 2))) / 48; k = np.array(key[:len(v)] + [False] * (len(v) - len(key)))[:len(v)]
    big = lambda x: (np.sign(np.median(x)) * x >= 4).mean() if len(x) else np.nan
    return s[1], int(s[2]), len(v), float(np.median(v)), float(big(v)), float(big(v[k])), int(k.sum()), float(big(v[~k])), float(big(other)), float(np.median(c)), float(np.median(ring))
print("video | format | width | frames | corner less ring, middle | share of frames with 4 levels or more in one direction | the same in whole frames (count) | in others | the same for the square next to it, diagonally | middle brightness of corner and ring"); T = {}
for n in sorted(d):
    for w, f in sorted(d[n].items()):
        try: z = look(f)
        except Exception as e: print(n, w, "not read", type(e).__name__); continue
        if z: T[n, w] = z; print(f"{n} | {z[0]} | {z[1]} | {z[2]} | {z[3]:+.1f} | {z[4]:.2f} | {z[5]:.2f} ({z[6]}) | {z[7]:.2f} | {z[8]:.2f} | {z[9]:.0f} {z[10]:.0f}", flush=True)
two = [n for n in d if (n, "mp4") in T and (n, "webm") in T]; p = lambda n, w: T[n, w][4] >= .5; a = [n for n in two if p(n, "mp4") and p(n, "webm")]; b = [n for n in two if p(n, "mp4") != p(n, "webm")]
print(len(two), "videos in both formats | present in both:", a, "| in one only:", [(n, "mp4" if p(n, "mp4") else "webm") for n in b], "| in neither:", len(two) - len(a) - len(b)); c = collections.Counter((T[k][0], T[k][4] >= .5) for k in T); print("by format:", dict(c))
