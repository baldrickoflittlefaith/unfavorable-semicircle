"""Make letters.pkl: one sound for every distinct clip of a single spoken character. It was first made by a command that was never saved as a script.
In WORK/hunt/audio, with the videos: python3 -I PROJECT/analysis/log-checks/letter_sounds.py ../videos.csv letters.pkl"""
import csv, pickle, subprocess, sys
import numpy as np
def dec(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-map", "0:a:0", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, "<f4")
ex = {}
for x in csv.DictReader(open(sys.argv[1], encoding="utf-8")):
    if x["series"] == "unnamed" and len(x["char"]) == 1: ex.setdefault(x["audio_md5"], (x["char"], x["season"], x["path"], x["number"]))
D = {m: (v, dec(v[2])) for m, v in ex.items()}
pickle.dump(D, open(sys.argv[2], "wb")); print(len(D), "sounds")
