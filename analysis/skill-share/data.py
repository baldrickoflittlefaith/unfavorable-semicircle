"""1A and 1E: are the 411 colors and their order in Suspects' Season11.json the same as in this project's lists, and do the sounds say "10X10"?
Run from the project folder: python3 -I analysis/skill-share/data.py Season11.json > analysis/skill-share/data.txt      (needs ffmpeg and the clips)"""
import csv, json, subprocess, sys
from collections import Counter
F = json.load(open(sys.argv[1]))["first_frames"]
for f in F: f["video_id"] = f["video_id"].lstrip("'")          # a spreadsheet mark before addresses that begin with - or =
S = [r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed" and r["season"] == "11"]
by = {r["youtube_id"]: r for r in S}
up = {r["youtube_id"]: r["upload_time_as_listed"] for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", encoding="utf-8"), delimiter="\t")}
print("videos: JSON", len(F), "here", len(S), "same addresses", len({f["video_id"] for f in F} & set(by)))
def first(path):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
    n = len(b) // 3; return [sorted(b[c::3])[n // 2] for c in range(3)] if n else None      # the middle value of all pixels, so that the dot does not count
mine = {v: first(r["path"]) for v, r in by.items()}
print("clips that could be read:", sum(m is not None for m in mine.values()))
for name, other in (("first frame read here", lambda v: mine[v]), ("this project's list (videos.csv)", lambda v: [int(by[v][c]) for c in "rgb"])):
    d = [max(abs(f[c] - o) for c, o in zip(("red", "green", "blue"), other(f["video_id"]))) for f in F if f["video_id"] in by and other(f["video_id"])]
    print(f"largest difference in a channel, JSON against {name}: 0 in {sum(x == 0 for x in d)}, at most 3 in {sum(x <= 3 for x in d)}, at most 8 in {sum(x <= 8 for x in d)} of {len(d)}; highest {max(d)}")
place = {r["youtube_id"]: i for i, r in enumerate(S)}
move = [abs(place[f["video_id"]] - i) for i, f in enumerate(F) if f["video_id"] in place]
print("order against videos.csv: same place", sum(m == 0 for m in move), "largest shift", max(move))
U = sorted((v for v in by if up.get(v)), key=lambda v: up[v]); at = {v: i for i, v in enumerate(U)}; G = [f["video_id"] for f in F if f["video_id"] in at]
move = [abs(at[v] - i) for i, v in enumerate(G)]
print("order against upload times:", len(U), "listed; same place", sum(m == 0 for m in move), "middle shift", sorted(move)[len(move) // 2], "largest", max(move), "; from", up[U[0]], "to", up[U[-1]])
print("file times: ", len({f["modified_utc"] for f in F}), "different among 411; largest group with one time", max(Counter(f["modified_utc"] for f in F).values()))
print("commonest colors", Counter((f["red"], f["green"], f["blue"]) for f in F).most_common(6))
print("green (more than 200, red under 50): places", [i + 1 for i, f in enumerate(F) if f["green"] > 200 and f["red"] < 50])
print("sounds:", Counter("one character" if len(r["char"]) == 1 else "whole reading" if len(r["char"]) >= 36 else r["char"] for r in S))
for name, L in (("file order", [f["video_id"] for f in F if f["video_id"] in by]), ("upload order", U)):
    t = "".join(by[v]["char"] if len(by[v]["char"]) == 1 else "*" for v in L); print(f"characters in {name}: {t}"); print("  10X10 in a row:", "10X10" in t, "; 10X:", "10X" in t, "; X10:", "X10" in t)
