"""D, H and I of CHECKS.txt: two copies of one video by YouTube, compared at the start. For every pair: is frame 1 = frame 0 in each; which frame of the MP4 is which frame of the WebM (by the dots, first 200 frames); times of the first frames; where the sound begins; creation time.
Run from the project folder:  nice PYTHON -B analysis/first-frames/copies.py SCRATCH MP4FOLDER > analysis/first-frames/copies.tsv      (MP4FOLDER: the 14 files named under H)"""
import sys, os, glob, subprocess, json, re, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from files import files, key; from ends import pair
S, M = sys.argv[1:3]; F = files(S); web = {t: p for t, c, k, p in F if k == "webm"}; mp4 = {}
for t, c, k, p in F:
    if "mp4" in k and c != "THIRD": mp4[t] = p
for p in glob.glob(M + "/*.mp4"): mp4[re.sub(r"-\S{11}$", "", key(p)[:-4])] = p
web["RATE"] = "one-offs/stabilitory-newing/RATE.webm"; sh = lambda *a: subprocess.run(a, capture_output=True).stdout
def times(p): return [round(float(x) * 1000) for x in re.findall(r"[\d.]+", sh("ffprobe", "-v", "error", "-select_streams", "v:0", "-read_intervals", "%+#5", "-show_entries", "packet=pts_time", "-of", "csv=p=0", p).decode())][:5]
def pic(p, n=230): return np.frombuffer(sh("ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-an", "-vf", "scale=50:50", "-fps_mode", "passthrough", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "gray", "-"), np.uint8).reshape(-1, 50, 50).astype(float)
def sound(p):
    x = np.frombuffer(sh("ffmpeg", "-nostdin", "-v", "error", "-t", "5", "-i", p, "-vn", "-ar", "44100", "-ac", "1", "-f", "f32le", "-"), "<f4"); return x, (int(np.argmax(np.abs(x) > 0)) if len(x) and np.abs(x).max() > 0 else -1)
print("title", "MP4 made", "frame 1 = 0 in WebM", "in MP4", "MP4 frame minus WebM frame: share of 200 (dots)", "first times WebM ms", "MP4 ms", "sound WebM", "sound MP4", "MP4 sound late by (samples, likeness)", sep="\t")
for t in sorted(mp4, key=lambda t: (t.split()[0], int((re.findall(r"\d+", t) or [0])[0]))):
    if t not in web: continue
    a, b = pic(web[t]), pic(mp4[t]); pass
    na, nb = [(lambda g: (g - g.mean(1, keepdims=True)) / (g.std(1, keepdims=True) + 1e-6))(np.clip(f - np.median(f, (1, 2), keepdims=True), -120, 120).reshape(len(f), -1)) for f in (a, b)]
    C = nb @ na.T / 2500; best = [int(C[i, max(0, i - 6):i + 7].argmax()) + max(0, i - 6) for i in range(2, min(200, len(b)))]; ok = [C[i + 2, j] > .5 for i, j in enumerate(best)]; d = [i + 2 - j for (i, j), k in zip(enumerate(best), ok) if k]; h = {k: d.count(k) for k in sorted(set(d))}
    x, sa = sound(web[t]); y, sb = sound(mp4[t]); lag = "-"
    if len(x) > 1e5 and x.std() > 1e-4 and len(y) > 1e5: n = 1 << 19; c = np.fft.irfft(np.fft.rfft(y, n) * np.conj(np.fft.rfft(x, n)), n); l = int(np.argmax(c)); l = l - n if l > n // 2 else l; lag = f"{l} ({c.max() / np.linalg.norm(x) / np.linalg.norm(y):.3f})"
    r = lambda f: (lambda big, c: f"{'yes' if big <= 3 or c > .8 else 'no'} ({big}, {c})")(round(float(np.abs(f[1] - f[0]).max())), round(float(np.corrcoef(f[0].ravel(), f[1].ravel())[0, 1]), 2))
    print(t, sh("ffprobe", "-v", "error", "-show_entries", "format_tags=creation_time", "-of", "default=nw=1:nk=1", mp4[t]).decode()[:10] or "none", r(a), r(b), h, times(web[t]), times(mp4[t]), sa, sb, lag, sep="\t", flush=True)
