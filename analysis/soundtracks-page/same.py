#!/usr/bin/env python3
"""same.py: do soundtracks whose files differ still hold the same recording? Run from the project folder: nice python3 -B analysis/soundtracks-page/same.py > analysis/soundtracks-page/same.txt
YouTube saves every upload again, so one recording uploaded twice can end in two files that differ. A checksum counts those as two soundtracks.
Method: one file for each different checksum in the player's list. For every two whose lengths differ by less than 2%, take the left channels at 4,000 values a second,
10 seconds at five places (a tenth, three, five, seven and nine tenths of the part with sound, of the shorter one), and slide one over the other by up to 0.25 s either way, one value at a time.
Likeness is the correlation at the best shift: 1 is identical. Places where either is silent are left out. A pair is printed as the same if its middle score is 0.9 or more; the highest middle score below that shows what different recordings give.
"apart" is what is left after taking one from the other at the best place, in dB below the sound: compression alone leaves roughly 15 to 40 dB."""
import json, pathlib, subprocess, itertools
import numpy as np
P = pathlib.Path("."); R = 4000; index = {}
for d in ("one-offs", "archive-org", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "sources"):
    for f in (P / d).rglob("*"):
        if f.suffix in (".webm", ".mp4", ".mkv"): index.setdefault(f.name, f)
seen, L = set(), []
for v in json.load(open("viewer/web/manifest.json"))["videos"]:
    if v["audio"] not in seen: seen.add(v["audio"]); L.append((v["duration"], f"{v['coll']}/{v['slug']}", index[v["file"]]))
last = {r[0]: float(r[7]) for r in (l.rstrip("\n").split("\t") for l in open("analysis/soundtracks-page/measures.tsv")) if len(r) > 7 and r[7][:1].isdigit()}
def cut(path, t, d, memo={}):
    k = path, round(t, 2), d
    if k not in memo:
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", f"{t:.2f}", "-i", str(path), "-t", str(d), "-map", "0:a:0", "-af", f"pan=mono|c0=c0,aresample={R}", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout
        memo[k] = np.frombuffer(r, "<f4").astype(float)
    return memo[k]
def like(a, b, t):
    x, y = cut(a, t, 10), cut(b, t, 10); m = R // 4; n = min(len(x), len(y)) - 2 * m
    if n < 4 * R: return None
    x = x[m:m + n] - x[m:m + n].mean(); y = y[:n + 2 * m]; y = y - y.mean()
    if x.std() < 1e-3 or y.std() < 1e-3: return None
    N = 1 << (len(y) + n).bit_length(); q = np.fft.irfft(np.fft.rfft(y, N) * np.conj(np.fft.rfft(x, N)), N)[:2 * m + 1]; c = np.r_[0, np.cumsum(y * y)]; q /= np.sqrt((c[n:n + 2 * m + 1] - c[:2 * m + 1]) * (x @ x)) + 1e-12; j = int(q.argmax())
    z = y[j:j + n]; g = (x @ z) / (x @ x); return q[j], (j - m) / R, 10 * np.log10(((z - g * x) ** 2).sum() / (z @ z) + 1e-12)
same, other, tried, none = [], [], 0, []
for (da, a, fa), (db, b, fb) in itertools.combinations(sorted(L, key=lambda v: v[0]), 2):
    if da < 12 or db / da > 1.02 or not last.get(a) or not last.get(b): continue
    e = min(last[a], last[b]) - 11; r = [q for q in (like(fa, fb, max(.0, e * k)) for k in (.1, .3, .5, .7, .9)) if q]; tried += 1
    if not r: none.append((a, b)); continue
    s = sorted(q[0] for q in r); m = s[len(s) // 2]; row = (m, a, b, s[0], s[-1], len(r), sorted({f"{q[1]:+.4f}" for q in r if q[0] > .9}), min(q[2] for q in r)); (same if m >= .9 else other).append(row)
print(tried, "pairs compared,", len(none), "of them without two places with sound:", " ".join(f"{a}~{b}" for a, b in none)); print("\nTHE SAME RECORDING\nmiddle score | pair | lowest and highest of the places | places | shift, s | apart, dB")
for r in sorted(same, key=lambda r: (r[1], r[2])): print(f"{r[0]:.4f}  {r[1]} ~ {r[2]}  {r[3]:.4f} to {r[4]:.4f}  {r[5]}  {','.join(r[6])}  {r[7]:.0f}")
print(f"\nNOT SHOWN TO BE THE SAME: {len(other)} pairs. The highest middle scores")
for r in sorted(other, reverse=True)[:15]: print(f"{r[0]:.3f}  {r[1]} ~ {r[2]}  {r[3]:.3f} to {r[4]:.3f}  {r[5]}")
