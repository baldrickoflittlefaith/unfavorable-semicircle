"""python -B depth.py OUT.npz      DEPTH: the two joined videos, every frame, cut at the starts found earlier (analysis/depth/clips.tsv). Same measure as measure.py, on the 48 x 48 pixels from 40 on: the clip of 50 x 50 stands in a black border."""
import sys, csv, glob, subprocess, numpy as np
from measure import bg
D = "one-offs/twitter/depth-joined/"; S, N, F, L, A = [], [], [], [], []
for name, f in (("short", glob.glob(D + "*EZjX*")[0]), ("long", glob.glob(D + "*full*")[0])):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:v:0", "-vf", "crop=48:48:40:40", "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); s = 48 * 48 * 3 // 2; O = []
    while b := p.stdout.read(s * 1024):
        a = np.frombuffer(b, np.uint8).reshape(-1, s).astype(np.int16); n = len(a); P = a[:, :2304].reshape(n, 48, 48), a[:, 2304:2880].reshape(n, 24, 24), a[:, 2880:].reshape(n, 24, 24); o = np.zeros((n, 15), np.float32)
        for c, x in enumerate(P):
            h = x.shape[1] // 2; o[:, c] = bg(x.reshape(n, -1))
            for q, (i, j) in enumerate(((0, 0), (0, h), (h, 0), (h, h))): o[:, 3 + 3 * q + c] = bg(x[:, i:i + h, j:j + h].reshape(n, -1))
        O.append(o)
    O = np.concatenate(O); r = [(float(x["start_seconds"]), int(x["depth_number"])) for x in csv.DictReader(open("analysis/depth/clips.tsv"), delimiter="\t") if x["file"] == name]; b = [round(t * 30) for t, _ in r] + [len(O)]
    for k, (t, n) in enumerate(r): S.append("DEPTH-" + name); N.append(n); F.append(f"{name}-{n}"); L.append(b[k + 1] - b[k]); A.append(O[b[k]:b[k + 1]])
    print(name, len(O), "frames", len(r), "clips", flush=True)
np.savez(sys.argv[1], S=S, N=N, F=F, L=L, W=[48] * len(S), A=np.concatenate(A))
