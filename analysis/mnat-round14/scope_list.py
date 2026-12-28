"""Test 1, step 1: which held soundtracks have two channels? One file per title; short clips of Twitter and of the first channel are left out except season 15 to 26 sounds that occur (one clip per checksum). Writes scope_list.tsv. Run from the project folder."""
import glob, subprocess, csv, re, os, json
F = []
for d in ("one-offs/*", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "archive-org/unfavorablesemicircle_201912/youtube2", "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube", "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/*", "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/First Youtube/*", "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Second YouTube"):
    for e in ("webm", "mkv", "mp4"): F += sorted(glob.glob(f"{d}/*.{e}"))
seen = {}; out = []
for f in F:
    t = re.sub(r"-[A-Za-z0-9_-]{11}$", "", os.path.splitext(os.path.basename(f))[0]).replace("♐", "").replace("⊕", "+").strip()
    if t in seen or (t.startswith("MOTH") and t not in ("MOTH 0", "MOTH 47")): continue
    seen[t] = f; out.append((t, f))
sums = {}
for r in csv.reader(open("analysis/videos.csv")):
    if r[2] in ("15", "19", "20", "21", "22", "23", "24", "25", "26") and r[11] not in sums: sums[r[11]] = r
have = {os.path.basename(p): p for p in glob.glob("archive-org/first-channel-clips/original/*.mp4")}
for s, r in sums.items():
    b = os.path.basename(r[12])
    if b in have: out.append((f"S{r[2]} {r[4]}", have[b]))
with open("analysis/mnat-round14/scope_list.tsv", "w") as o:
    for t, f in out:
        j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels:format=duration", "-of", "json", f], capture_output=True, text=True).stdout or "{}")
        s = j.get("streams") or [{}]
        o.write(f"{t}\t{s[0].get('channels', 0)}\t{float(j.get('format', {}).get('duration', 0)):.0f}\t{f}\n")
