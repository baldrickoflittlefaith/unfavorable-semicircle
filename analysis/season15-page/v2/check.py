"""Measures the main figures of the page "Season 15: files played as sound" again, from the list of videos and from the
sound of the video 970558. Written separately from the programs that first gave them.

    PYTHON -B analysis/season15-page/v2/check.py        in the project folder; PYTHON with numpy; ffmpeg"""
import collections
import csv
import datetime
import glob
import subprocess

import numpy as np

# 1. The videos of the season, by the sound they hold
rows = [r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed" and r["season"] == "15"]
times = sorted(int(r["time_utc_epoch"]) for r in rows)
clock = [datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%d %B %Y %H:%M:%S") for t in (times[0], times[-1])]
sounds = collections.Counter(r["audio_md5"] for r in rows)
first = {}
for r in sorted(rows, key=lambda r: int(r["order"])):
    first.setdefault(r["audio_md5"], r["number"])
print(len(rows), "videos,", clock, "|", len(sounds), "different sound files, by first video:")
print("  ", {first[s]: n for s, n in sounds.items()})

# 2. The noise of 970558, step by step as on the page
name = glob.glob("archive-org/first-channel-clips/original/\u2650970558-*.mp4")[0]
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", name, "-map", "0:a:0", "-f", "f32le", "-"], capture_output=True).stdout
probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=sample_rate,channels", "-of", "csv=p=0", name],
                       capture_output=True, text=True).stdout.strip()
sides = int(probe.split(",")[1])
x = np.frombuffer(raw, "<f4").astype(float).reshape(-1, sides).mean(1)
print("rate, channels", probe, "| heights 7748 to 7761:", x[7748:7762].round(2).tolist())
print("   as bytes", (x[7748:7762] * 128 + 128).round().astype(int).tolist(), "| at", round(7748 / 44100, 4), "s")
layer = x[7762:7762 + 6144] * 128 + 128
print("first row, bytes 1, 4, 7 ... 46:", layer[0:48:3].round().astype(int).tolist())
print("   above the middle, 128:", "".join("1" if b > 128 else "0" for b in layer[0:48:3]))
print("tenth row:", layer[9 * 48:10 * 48:3].round().astype(int).tolist(), "".join("1" if b > 128 else "0" for b in layer[9 * 48:10 * 48:3]))
bits = layer > 128
print("first bit equal to that N bytes later:", {n: round(float((bits[n:] == bits[:-n]).mean()), 3) for n in (46, 47, 48, 49, 50)})
# whole picture in panel 3 and the three heights where brightness is 1 for a whole run of blocks
B = layer.reshape(128, 48).reshape(128, 16, 3)
one = (B[:, :, 0] > 128) & (np.roll(B[:, :, 0], 1, 1) > 128) & (np.roll(B[:, :, 0], -1, 1) > 128)
one[:, 0] = one[:, -1] = False
print("three heights inside areas of brightness 1:", B[one].mean(0).round().astype(int).tolist(), "in", int(one.sum()), "groups")
