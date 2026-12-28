#!/usr/bin/env python3
"""short_sound.py: the pitch below which 99% of the sound's energy lies, for the series of short clips. soundtracks-page/measures.tsv has it for the long videos only.
Takes the clips listed in analysis/file-habits/files.tsv (up to 12 a series), decodes each at its own rate, and uses the same measure: spectra of whole seconds,
Hann window, the second's own mean taken off, seconds at or under -60 dB left out. Prints series, clips measured, clips with sound, rates, channels, middle of the clips' values, lowest, highest.
Run from the project folder: nice python3 -B analysis/compared-page/short_sound.py > analysis/compared-page/short_sound.tsv"""
import csv, subprocess, statistics as st
import numpy as np
want = lambda w: w.startswith("unnamed-") and w != "unnamed 2021" or w in ("brill-", "April 10 Twitter", "CAB", "EL", "LEE", "MUL", "NIL", "POINT", "RIA", "SECOND", "STRAND")
groups = {}
for r in csv.DictReader(open("analysis/file-habits/files.tsv"), delimiter="\t"):
    if want(r["work"]): groups.setdefault(r["work"], []).append(r["path"])
print("work", "clips", "with_sound", "rates", "channels", "p99_middle", "p99_low", "p99_high", sep="\t")
for work, paths in groups.items():
    vals, rates, chans, n = [], set(), set(), 0
    for p in paths[:12]:
        q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate,channels", "-of", "csv=p=0", "file:" + p], capture_output=True, text=True).stdout.strip().split(",")
        n += 1
        if len(q) < 2: continue
        rate, ch = int(q[0]), int(q[1]); rates.add(rate); chans.add(ch)
        a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", "file:" + p, "-map", "0:a:0", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, ch).astype(float)
        spec = np.zeros((ch, rate // 2 + 1)); win = np.hanning(rate)[:, None]
        for i in range(0, len(a) - rate + 1, rate):
            y = a[i:i + rate] - a[i:i + rate].mean(0)
            if np.sqrt((y ** 2).mean(0)).max() > 1e-3: spec += (np.abs(np.fft.rfft(y * win, axis=0)) ** 2).T
        if spec.sum() > 0: vals.append(max(int(np.searchsorted(np.cumsum(s) / s.sum(), .99)) for s in spec if s.sum() > 0))
    print(work, n, len(vals), "/".join(map(str, sorted(rates))), "/".join(map(str, sorted(chans))), *((round(st.median(vals)), min(vals), max(vals)) if vals else ("", "", "")), sep="\t", flush=True)
