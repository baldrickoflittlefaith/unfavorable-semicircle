"""Checks the letter of every distinct sound file of the first channel against the full reading (video 100453).
Each video's label rests on its sound track being one of these files, so one check covers every video that has it.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -B analysis/letters-pages/check_labels.py > analysis/letters-pages/check_labels.txt
Uses decoding and placing from analysis/voice-page/measure.py. About a minute."""
import csv, json, os, sys, collections as C
sys.path.insert(0, "analysis/voice-page"); from measure import dec, place, FULL, A, R
import numpy as np
segs = {s["letter"]: s for s in json.load(open("viewer/review/segments.json"))}; x = dec(FULL)
n = C.Counter(); ex = {}; lab = C.defaultdict(set); ser = C.defaultdict(C.Counter)
for v in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")):
    h = v["audio_md5"]; lab[h].add(v["char"]); n[h] += 1; ser[h][v["series"]] += 1
    ex.setdefault(h, f"archive-org/first-channel-clips/{'original' if v['series'] == 'unnamed' else 'brill'}/" + os.path.basename(v["path"]))
print("sound files with more than one label:", sum(len(s) > 1 for s in lab.values()))
low, nxt, bad, vids, per = [], [], [], 0, C.Counter()
for h, s in lab.items():
    c = next(iter(s))
    if len(c) != 1: continue
    p = place(dec(ex[h]), x); mid = (p[0] + p[1]) / 2
    got = min(A, key=lambda k: abs(segs[k]["start"] + segs[k]["length"] / 2 - mid)); vids += n[h]; per[c] += 1
    low.append((p[2], c, h[:8], n[h])); nxt.append((p[3], c, h[:8]))
    if got != c: bad.append((c, got, round(p[0], 2), round(p[2], 3), h[:8], n[h]))
print(f"one-character sound files: {len(low)}, in {vids} videos; characters {len(per)}, files for each {min(per.values())} to {max(per.values())}")
print("files whose best place in the reading is another character:", len(bad), bad)
print("lowest likeness at the best place:", sorted(low)[:6]); print("highest likeness at any other place:", sorted(nxt)[-6:])
for h, s in lab.items():
    c = next(iter(s))
    if c.startswith("ABC"):
        a = dec(ex[h]); m = 1 << (len(a) + len(x)).bit_length(); q = np.fft.irfft(np.fft.rfft(a, m) * np.conj(np.fft.rfft(x[:len(a)], m)), m).max() / np.linalg.norm(a) / np.linalg.norm(x[:len(a)])
        print("whole reading or its start:", h[:8], c[:3], n[h], "videos", dict(ser[h]), f"length {len(a)/R:.2f} s, likeness {q:.4f}")
