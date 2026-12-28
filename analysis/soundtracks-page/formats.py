#!/usr/bin/env python3
"""formats.py OUT.tsv: how the sound is saved in the files we hold. Run from the project folder.
Long videos: every file, with a checksum of its undecoded sound stream (ffmpeg -c copy -f md5). Short clips: 150 files from each series, evenly spaced by name.
Columns: folder | file | codec | rate | channels | seconds | checksum (long videos only)"""
import pathlib, subprocess, sys
A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive"
short = ["archive-org/first-channel-clips/original", "archive-org/first-channel-clips/brill"] + [f"{A}/Twitter/{s}" for s in ("EL series", "RIA series", "LEE series", "NIL series", "POINT series", "April 10 Twitter series", "CAB series", "MUL series", "FMI series")]
def row(f, sum_):
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,sample_rate,channels:format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.split()
    head = q[0].split(",") if len(q) == 2 else ["none", "", ""]
    md5 = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-map", "0:a:0", "-c", "copy", "-f", "md5", "-"], capture_output=True, text=True).stdout.strip()[4:] if sum_ and len(q) == 2 else ""
    print(f.parent, f.name, *head[:3], q[-1] if q else "", md5, sep="\t", file=out, flush=True)
with open(sys.argv[1], "w") as out:
    for d in short:
        fs = sorted(p for p in pathlib.Path(d).iterdir() if p.suffix in (".mp4", ".webm", ".mkv")); n = min(150, len(fs))
        for i in range(n): row(fs[i * len(fs) // n], False)
    done = {pathlib.Path(d) for d in short}
    for d in ("one-offs", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "archive-org", "sources/web-finds"):
        for f in sorted(pathlib.Path(d).rglob("*")):
            if f.suffix in (".webm", ".mp4", ".mkv") and f.parent not in done: row(f, True)
