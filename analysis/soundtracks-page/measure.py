#!/usr/bin/env python3
"""measure.py K N OUT.tsv: measures one copy of every different long soundtrack in the player's list. Run from the project folder; K of N is this process's share.
Each soundtrack is decoded once, at the rate and with the channels it was saved in, in pieces of ten seconds, so no whole track is ever in memory.
Columns: address of the first video with this sound | codec | rate | channels | seconds | seconds with sound | last second with sound | last value that is not zero, s |
left mean | right mean | left lowest | left highest | right lowest | right highest | share of values below 0, left | right | likeness of left and right |
pitch below which 99% of the energy lies, left | right | the same for 99.9%.
A second counts as sound when its level, with its own mean taken off, is above -60 dB (0.001 of full scale) in either channel. Mean, lowest, highest and "below 0" are taken over those seconds.
Likeness is the correlation of the two channels over the seconds with sound. The pitch figures come from one second in every five (every one, in tracks under ten minutes)."""
import json, pathlib, subprocess, sys
import numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; K, N, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
index = {}
for d in ("one-offs", "archive-org", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "sources"):
    for f in (P / d).rglob("*"):
        if f.suffix in (".webm", ".mp4", ".mkv"): index.setdefault(f.name, f)
seen, todo = set(), []
for v in json.load(open(P / "viewer/web/manifest.json"))["videos"]:
    if v["audio"] not in seen: seen.add(v["audio"]); todo.append((v["duration"], f"{v['coll']}/{v['slug']}", index[v["file"]]))
todo.sort(key=lambda t: t[0])
with open(OUT, "w") as out:
    for _, name, path in todo[K::N]:
        q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,sample_rate,channels", "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout.strip().split(",")
        if len(q) < 3: print(name, "no sound stream", sep="\t", file=out, flush=True); continue
        codec, rate, ch = q[0], int(q[1]), int(q[2])
        p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(path), "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE)
        s = loud = last = 0; lastnz = 0.; m = np.zeros(ch); neg = np.zeros(ch); lo = np.full(ch, 9.); hi = -lo; C = np.zeros((2, 2)); n = 0; spec = np.zeros((ch, rate // 2 + 1)); step = 1 if _ < 600 else 5; win = np.hanning(rate)[:, None]
        while True:
            b = p.stdout.read(rate * 4 * ch * 10)
            if not b: break
            a = np.frombuffer(b[:len(b) // (4 * ch) * 4 * ch], "<f4").reshape(-1, ch).astype(float); nz = np.flatnonzero(a.any(1))
            if len(nz): lastnz = s + (nz[-1] + 1) / rate
            for i in range(0, len(a), rate):
                x = a[i:i + rate]; s += len(x) / rate; k = round(s); y = x - x.mean(0)
                if np.sqrt((y ** 2).mean(0)).max() <= 1e-3: continue
                loud += len(x) / rate; last = s; n += len(x); m += x.sum(0); neg += (x < 0).sum(0); lo = np.minimum(lo, x.min(0)); hi = np.maximum(hi, x.max(0))
                if ch == 2: C += y.T @ y
                if len(x) == rate and k % step == 0: spec += (np.abs(np.fft.rfft(y * win, axis=0)) ** 2).T
        p.wait(); edge = lambda c, f: int(np.searchsorted(np.cumsum(spec[c]) / max(spec[c].sum(), 1e-30), f)) if spec[c].sum() > 0 else ""
        R = ch - 1; g = lambda v: "" if not n else f"{v:.4f}"; like = C[0, 1] / np.sqrt(C[0, 0] * C[1, 1]) if ch == 2 and C[0, 0] * C[1, 1] > 0 else None
        print(name, codec, rate, ch, f"{s:.2f}", f"{loud:.0f}", f"{last:.0f}", f"{lastnz:.2f}", *[g(v) for v in ((m / max(n, 1))[0], (m / max(n, 1))[R], lo[0], hi[0], lo[R], hi[R], neg[0] / max(n, 1), neg[R] / max(n, 1))],
              "" if like is None else f"{like:.3f}", edge(0, .99), edge(R, .99), edge(0, .999), edge(R, .999), sep="\t", file=out, flush=True)
