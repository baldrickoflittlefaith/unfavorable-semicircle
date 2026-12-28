#!/usr/bin/env python3
"""sound.py OUT.tsv: for one file of every distinct long soundtrack, how much sound it has and whether left and right differ.
Decodes to 8 kHz stereo and works second by second. "sound" = seconds louder than -60 dB; "alike" = correlation of left and right over the whole track;
"apart" = level of (left - right) against (left + right), in dB, very negative when both sides are the same. Files come from the player's manifest."""
import json, pathlib, subprocess, sys
import numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; SR = 8000
index = {}
for d in ("one-offs", "archive-org", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "sources"):
    for f in (P / d).rglob("*"):
        if f.suffix in (".webm", ".mp4", ".mkv"): index.setdefault(f.name, f)
done = {l.split("\t")[0] for l in open(sys.argv[1])} if pathlib.Path(sys.argv[1]).exists() else set()
out = open(sys.argv[1], "a")
for v in sorted(json.load(open(P / "viewer/web/manifest.json"))["videos"], key=lambda v: v["duration"]):
    if v["audio"] in done or v["file"] not in index: 
        if v["file"] not in index: print("not found", v["file"])
        continue
    done.add(v["audio"])
    ch = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", str(index[v["file"]])], capture_output=True, text=True).stdout.strip()
    if not ch: out.write(f"{v['audio']}\t{v['coll']}/{v['slug']}\t0\t0\t0\t\t\t\n"); continue
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(index[v["file"]]), "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE)
    n = loud = first = last = 0; ll = rr = lr = 0.0
    while True:
        b = p.stdout.read(SR * 8)
        if not b: break
        a = np.frombuffer(b[:len(b) // 8 * 8], "<f4").reshape(-1, 2).astype(float); n += 1
        a = a - a.mean(0); e = np.sqrt((a ** 2).mean(0)).max()
        if e > 1e-3: loud += 1; last = n; first = first or n
        ll += a[:, 0] @ a[:, 0]; rr += a[:, 1] @ a[:, 1]; lr += a[:, 0] @ a[:, 1]
    p.wait(); alike = lr / np.sqrt(ll * rr) if ll * rr > 0 else float("nan"); apart = 10 * np.log10((ll + rr - 2 * lr + 1e-12) / (ll + rr + 2 * lr + 1e-12))
    out.write(f"{v['audio']}\t{v['coll']}/{v['slug']}\t{ch}\t{n}\t{loud}\t{last}\t{alike:.3f}\t{apart:.0f}\n"); out.flush()
