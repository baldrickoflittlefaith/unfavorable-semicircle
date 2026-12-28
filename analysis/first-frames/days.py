"""I of CHECKS.txt: kind of start against the day. (1) The other single videos and the sister channels: frames 0 and 1, where the sound begins, day of posting from the wiki. (2) All files of ends.tsv, sound.tsv, copies.tsv by day of YouTube's MP4.
Run from the project folder:  nice PYTHON -B analysis/first-frames/days.py > analysis/first-frames/days.txt"""
import sys, os, glob, re, csv, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from files import key; from ends import probe, read, pair
date = {}
for p in glob.glob("wiki/pages/**/*.md", recursive=True):
    m = re.search(r"^date: (\S+)", open(p).read(), re.M); date[os.path.basename(p)[:-3]] = m[1] if m else ""
def sound(p):
    x = np.abs(np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", "20", "-i", p, "-vn", "-ar", "44100", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, "<f4")); return int(np.argmax(x > 0)) if len(x) and x.max() > 0 else ("silent" if len(x) else "none")
print("(1) title, day, file kind, rate, frames 0-1 (verdict, largest difference, dots), frames 1-2, sound begins at sample"); R = []
for p in sorted(glob.glob("one-offs/*/*.*") + glob.glob("stabilitory-newing-B*/*.webm")):
    if not p.endswith((".webm", ".mp4", ".mkv")): continue
    k = ("⊕" if "stabilitory" in p else "") + re.sub(r"-\S{11}\.\w+$|\.\w+$", "", key(p)); j = probe(p); v = [s for s in j["streams"] if s["codec_type"] == "video"][0]
    if v["width"] > 400: continue
    f = read(p, v["width"], v["height"], None, 4)
    if len(f) < 3: continue
    a, b = pair(f[0], f[1]), pair(f[1], f[2]); s = re.sub(r"[^a-z0-9]+", "-", k.lower()).strip("-"); R.append(("sister channel" if k[:1] == "⊕" else date.get(s, date.get(s.split("-")[0], "")) or "?", k, p[-4:].strip("."), v["r_frame_rate"], a[0], a[1], a[3], b[0], sound(p)))
for r in sorted(R, key=lambda r: (str(r[0]), r[1])): print("  ", *r, sep="\t")
print("(2) day of the MP4 (YouTube), title, frame 1 = 0 in WebM, in MP4, sound begins in WebM, in MP4")
for r in sorted(csv.DictReader(open("analysis/first-frames/copies.tsv"), delimiter="\t"), key=lambda r: r["MP4 made"]): print("  ", r["MP4 made"], r["title"], r["frame 1 = 0 in WebM"], r["in MP4"], r["sound WebM"], r["sound MP4"], sep="\t")
