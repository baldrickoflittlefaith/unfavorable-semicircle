#!/usr/bin/env python3
"""check.py: compares series.csv with the saved files themselves, one video for each row that has a player link and one clip for each short series.
Counts the frames packet by packet. YouTube's VP8 files also hold packets that are never shown, so where that count is too high the video is decoded and
the frames that come out are counted. Reads size, saved speed, length, and the sound's rate and channels with ffprobe. Decodes five frames and gives the middle share of
pixels within 12 levels of the frame's own middle colour: near 1 for a frame of one colour, lower for a pattern. (A still black frame gives 1 too.)
Run from the project folder: nice python3 -B analysis/compared-page/check.py > analysis/compared-page/check.txt"""
import csv, json, pathlib, subprocess
import numpy as np
P = pathlib.Path("."); index = {}
for d in ("one-offs", "archive-org", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "sources"):
    for f in (P / d).rglob("*"):
        if f.suffix in (".webm", ".mp4", ".mkv"): index.setdefault(f.name, f)
vids = {f"{v['coll']}/{v['slug']}": index.get(v["file"]) for v in json.load(open("viewer/web/manifest.json"))["videos"]}
clip = {}
for r in csv.DictReader(open("analysis/file-habits/files.tsv"), delimiter="\t"): clip.setdefault(r["work"], pathlib.Path(r["path"]))
WORK = {"brill": "brill-", "el": "EL", "ria": "RIA", "lee": "LEE", "cab": "CAB", "mul": "MUL", "april-10": "April 10 Twitter", "nil": "NIL", "point": "POINT", "fmi": "FMI"}
def within(text, x, slack):
    lo, _, hi = text.partition(" to "); return float(lo) - slack <= x <= float(hi or lo) + slack
good = bad = 0
for r in csv.DictReader(open("analysis/compared-page/series.csv")):
    f = vids.get(r["player"][2:]) if r["player"] else clip.get("unnamed-" + "".join(c for c in r["name"] if c.isdigit()) if r["name"].startswith("Season") else WORK.get(r["page"]))
    if not f or not f.exists(): print(f"{r['name']:24} not checked: no file"); continue
    q = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries", "stream=codec_type,width,height,avg_frame_rate,nb_read_packets,sample_rate,channels:format=duration", "-of", "json", f"file:{f}"], capture_output=True, text=True).stdout)
    v = next(s for s in q["streams"] if s["codec_type"] == "video"); a = next((s for s in q["streams"] if s["codec_type"] == "audio"), None)
    n, w, h, long = int(v["nb_read_packets"]), v["width"], v["height"], float(q["format"]["duration"]); x, y = map(int, v["avg_frame_rate"].split("/")); fps = x / y if y else 0
    if not within(r["frames"], n, 0):
        n = int(subprocess.run(["ffprobe", "-v", "error", "-threads", "1", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", f"file:{f}"], capture_output=True, text=True).stdout.strip().strip(","))
    pic = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(min(n / max(fps, 1), long) * .4), "-i", f"file:{f}", "-an", "-frames:v", "5", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
    p = np.frombuffer(pic[:len(pic) // (w * h * 3) * w * h * 3], np.uint8).reshape(-1, w * h, 3).astype(int)
    one = float(np.median([(np.abs(i - np.median(i, 0)).max(1) <= 12).mean() for i in p])) if len(p) else float("nan")
    wrong = [t for t, ok in (("frames", within(r["frames"], n, 0)), ("size", f"{w} x {h}" in r["frame_size"]), ("speed", any(abs(float(s) - fps) < .6 for s in r["saved_fps"].split("/"))), ("length", within(r["length_s"], long, .2)),
             ("rate", a is None and not r["sound_rate"] or a is not None and a["sample_rate"] in r["sound_rate"].split("/")), ("channels", a is None and not r["sound_channels"] or a is not None and (not r["sound_channels"] or str(a["channels"]) in r["sound_channels"].split("/")))) if not ok]
    good += not wrong; bad += bool(wrong)
    print(f"{r['name']:24} {n:8} frames {w}x{h} at {fps:.3g}, {long:.1f} s, sound {a['sample_rate'] + ' x ' + str(a['channels']) if a else 'none'}; {r['frame']}: {one:.2f}; {'agrees' if not wrong else 'DIFFERS in ' + ', '.join(wrong)}", flush=True)
print(f"{good} rows agree in all six measures, {bad} do not")
