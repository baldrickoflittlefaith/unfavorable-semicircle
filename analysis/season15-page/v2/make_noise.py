"""Prepares a copy of the repository for the programs of the page "Season 15: files played as sound". It downloads one
video for each of the 19 noises (3 MB in all) and decodes them into one file, which is not in the repository.

    python3 analysis/season15-page/v2/make_noise.py        in the main folder of the repository

Needs Python 3, numpy and ffmpeg. The videos come from the Internet Archive and are checked against its checksums by
get_files.py. A video that is there already is only checked. Writes:
    archive-org/first-channel-clips/original/*.mp4         the videos
    analysis/season15/inputs/noise.pkl                     for each noise the heights of the wave, one column a channel
    analysis/season15/ue4/firbase.npy                      the blur of YouTube's compression, the 25 numbers below
    analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset     the genuine file (8 KB), from Software Heritage
The programs name a noise by the first eight characters of the checksum of its sound, as in the table below."""
import glob
import hashlib
import os
import pickle
import subprocess
import sys
import urllib.request

import numpy as np

NOISES = {"8f9439bb": "809259", "ff765913": "719594", "0ab8597b": "917263", "d23dbbbe": "990284", "f47ccf3f": "621998",
          "caf5ccfe": "192733", "2f4171f0": "832347", "a77b5c54": "183263", "5e1085c4": "781246", "06c77a84": "86016",
          "425f50ca": "657683", "d66ea459": "176309", "d7eb3980": "958540", "fa8ce465": "150399", "0d41f5a2": "199018",
          "58d1586a": "456844", "4d5ae083": "318834", "c9b009c9": "984586", "6c5ca3fd": "838362"}
FURTHER = ["970558", "48930"]      # the worked example, and the second copy of 318834, which gsm_same_file.py compares
# How one byte is spread over its 12 neighbours on either side, measured on one of these noises (analysis/season15/ue4)
BLUR = [-0.0069474, 0.0122531, -0.0158117, -0.00202014, 0.0177521, -0.0282577, 0.0379183, -0.0266044, -0.0220829, 0.0820803,
        -0.126151, 0.219933, 0.722343, 0.190451, -0.133887, 0.0943237, -0.022004, -0.0137346, 0.041767, -0.050967, 0.0264075,
        0.0113369, -0.0233966, 0.0168689, -0.00735807]
UNREAL = "c99bd79d86e4469eb1f3a335fcb784b9b06267365a63e2343e86a242a4cef813"        # SHA-256 of the genuine file
here = os.getcwd()
folder = "archive-org/first-channel-clips/original"
os.makedirs(folder, exist_ok=True)
os.makedirs("analysis/season15/inputs", exist_ok=True)
for number in [*NOISES.values(), *FURTHER]:
    done = subprocess.run([sys.executable, here + "/analysis/repeat-page/get_files.py", here + "/analysis/repeat/clips.tsv",
                           "original-series", "--season", "15", "--number", number], cwd=folder)
    if done.returncode:
        sys.exit(f"The video {number} is not complete. Start this program again.")
os.makedirs("analysis/season15/ue4/genuine", exist_ok=True)
np.save("analysis/season15/ue4/firbase.npy", np.array(BLUR))
genuine = "analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset"
if not os.path.exists(genuine):
    try:
        urllib.request.urlretrieve(f"https://archive.softwareheritage.org/api/1/content/sha256:{UNREAL}/raw/", genuine)
    except OSError as problem:
        sys.exit(f"The genuine file could not be downloaded ({problem}). The videos are kept. Start this program again.")
with open(genuine, "rb") as file:
    if hashlib.sha256(file.read()).hexdigest() != UNREAL:
        sys.exit("The genuine file did not arrive whole. Delete it and start this program again.")
noises = {}
for name, number in NOISES.items():
    if name == "4d5ae083":
        continue                   # the programs read this one from its video
    video = glob.glob(f"{folder}/\u2650{number}-*.mp4")[0]
    sides = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of",
                                "csv=p=0", video], stdout=subprocess.PIPE, check=True, text=True).stdout)
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0", "-f", "f32le", "-"],
                         stdout=subprocess.PIPE, check=True).stdout
    wave = np.frombuffer(raw, "<f4").reshape(-1, sides)
    noises[name] = {"sr": 44100, "a": wave, "seasons": [15], "label": "noise", "count": 1}
with open("analysis/season15/inputs/noise.pkl", "wb") as file:
    pickle.dump(noises, file)
print(len(noises), "noises written to analysis/season15/inputs/noise.pkl")
