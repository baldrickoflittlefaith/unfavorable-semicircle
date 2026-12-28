"""How long the voice's recording of each character lasts, from three BRILL clips each: the time from the start of the clip to the last sample above 0.002 of full scale (the clip is padded with silence).
  python3 -I clip_lengths.py PROJECT > voice_lengths.tsv      (character, seconds, the three values)"""
import csv, subprocess, sys, os, collections, numpy as np
P = sys.argv[1]; D = {f[-15:-4]: f for f in os.listdir(P + "/archive-org/first-channel-clips/brill")}; got = collections.defaultdict(list)
for r in csv.DictReader(open(P + "/analysis/videos.csv", encoding="utf-8")):
    f = D.get(r["youtube_id"])
    if r["series"] != "brill" or len(r["char"]) != 1 or not f or len(got[r["char"]]) >= 3: continue
    a = np.abs(np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{P}/archive-org/first-channel-clips/brill/{f}", "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32)); got[r["char"]].append(np.nonzero(a > .002)[0].max() / 44100 if (a > .002).any() else 0)
for c, q in sorted(got.items(), key=lambda x: np.median(x[1])): print(c, round(float(np.median(q)), 3), [round(float(x), 3) for x in q], sep="\t")
