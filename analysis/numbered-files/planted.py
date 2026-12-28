"""Reach of test A. PY planted.py FEATURES K N > planted-K.tsv: the first 900 s with sound of every soundtrack (left side) are cut into files of 7.3, 31 and 120 s, joined in text order with the last 0.2 s of each file lost, and judged by joins.py."""
import sys, os, glob, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *; import joins
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/"; J = {r[0].replace("/", "~"): r for r in (l.rstrip("\n").split("\t") for l in open(P + "analysis/hidden-pieces/sounds.tsv"))}
for f in sorted(glob.glob(sys.argv[1] + "/*.npz"), key=os.path.getsize)[int(sys.argv[2])::int(sys.argv[3])]:
    n = os.path.basename(f)[:-4]
    if n not in J: continue
    r = J[n]; sr, ch = int(r[2]), int(r[3]); on = np.flatnonzero(np.load(f)["O0"]); s0 = on[0] / 100 if len(on) else 0
    p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(s0), "-t", "900", "-i", P + r[5], "-map", "0:a:0", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout
    x = np.frombuffer(p[:len(p) // (4 * ch) * 4 * ch], "<f4").reshape(-1, ch)[:, 0]; x = x[:min(len(x), int((on[-1] / 100 - s0) * sr))] if len(on) else x; o = []
    for L in (7.3, 31., 120.):
        N = int(np.ceil(len(x) / (L * sr)))
        if len(x) / sr < 5.5 * L: o.append(f"{L}: too short"); continue
        k = int(L * sr); lost = int(.2 * sr); y = np.concatenate([x[i * k:(i + 1) * k][:k - lost] for i in textorder(N, 0) if (i + 1) * k <= len(x)]); R = track(y, sr); hit = []
        joins.show("", R, lambda s: hit.append(s.split("\t")), 2); good = [h[1] for h in hit if h[-1] == "BLOCKS" and abs(float(h[5]) / (L - .2) - 1) < .002]; o.append(f"{L}: {'found by ' + ', '.join(good) if good else 'missed'}")
    print(n + "\t" + "\t".join(o), flush=True)
