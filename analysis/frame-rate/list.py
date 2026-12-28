"""list.py: every held file of 300 frames or more that can carry a rhythm -> list.tsv (name, saved frames a second, path). Both formats where both are held."""
import csv, glob, json, os, re, subprocess
A = "archive-org/unfavorablesemicircle_201912/youtube2/"; T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"
R = {x["url"]: x["path"] for x in json.load(open("viewer/routes.json"))}; rows = {}
for v in json.load(open("viewer/web/manifest.json"))["videos"]:
    if v.get("pixels") and v["pixels"]["frames"] >= 300: rows[R[v["src"]["original"].split("?")[0]]] = v["coll"] + "/" + v["slug"]
for p in glob.glob(A + "*.mp4") + glob.glob("one-offs/*/*.mp4") + glob.glob(T + "Third YouTube/**/*.mp4", recursive=True) + glob.glob(T + "Twitter/*.mp4") + glob.glob("archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/**/*.mp4", recursive=True):
    if p not in rows: rows[p] = "other/" + os.path.basename(p)[:-4]
for r in csv.DictReader(open("analysis/file-habits/files.tsv"), delimiter="\t"):
    if r["account"] in ("twitter2", "third", "OT") and r["path"] not in rows: rows[r["path"]] = "other/" + r["work"] + " " + r["item"]
with open("analysis/frame-rate/list.tsv", "w") as f:
    f.write("name\tfps\tcodec\tframes\tpath\n")
    for p, n in sorted(rows.items(), key=lambda t: t[1]):
        q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=codec_name,avg_frame_rate,nb_read_packets", "-of", "json", p], capture_output=True, text=True).stdout
        s = json.loads(q)["streams"]
        if s and int(s[0]["nb_read_packets"]) >= 300: a, b = map(int, s[0]["avg_frame_rate"].split("/")); f.write(f"{n}\t{a / max(b, 1):.4f}\t{s[0]['codec_name']}\t{s[0]['nb_read_packets']}\t{p}\n")
