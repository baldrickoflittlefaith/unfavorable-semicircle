"""make_list.py: the files to measure -> files.tsv (account, work, item, path in the project).
Long videos: all. Clips: up to 60 per series, evenly spaced through the sorted names. Run from the project folder: python3 -I analysis/file-habits/make_list.py"""
import re, pathlib, sys
P = pathlib.Path("."); V = (".webm", ".mp4", ".mkv"); out = []; A = P / "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive"
def add(acc, work, f, item=None): out.append((acc, work, item or f.stem, str(f)))
def files(d): return sorted(f for f in pathlib.Path(d).rglob("*") if f.suffix in V)
def some(fs, n=60): return fs if len(fs) <= n else [fs[int(i * len(fs) / n)] for i in range(n)]
def name(s): return re.sub(r"[-_ ]*[\w-]{11}$", "", s) if len(s) > 14 else s
for f in files("one-offs/first-channel"): add("first", name(f.stem).strip("♐ "), f)
for f in files(A / "First Youtube"): add("first", "OR", f)
import csv
rows = list(csv.DictReader(open("analysis/videos.csv"))); by = {}
for r in rows: by.setdefault(r["series"], []).append(r)
clips = {f.name: f for d in ("original", "brill") for f in (P / "archive-org/first-channel-clips" / d).rglob("*") if f.suffix in V}
for s, rs in by.items():
    fs = [clips[pathlib.Path(r["path"]).name] for r in rs if pathlib.Path(r["path"]).name in clips]
    seasons = {}
    for r in rs:
        n = pathlib.Path(r["path"]).name
        if n in clips: seasons.setdefault(r["season"], []).append(clips[n])
    for k, fs in seasons.items():
        for f in some(fs, 20): add("first", f"{s}-{k}" if s != "BRILL" else "BRILL", f)
for f in files("one-offs/second-channel"): add("second", re.sub(r"^♐", "", name(f.stem)).strip(), f)
for f in files("archive-org/unfavorablesemicircle_201912/youtube2"):
    n = f.stem.lstrip("♐ "); w = re.split(r"[ \-]", n)[0]
    add("others" if w == "BERING" else "second", "numbered" if w.isdigit() else w, f)
for f in files("brine"): add("second", "BRINE", f)
for f in files("one-offs/stabilitory-newing"): add("newing", "RATE", f)
for f in files("stabilitory-newing-BELT"): add("newing", "BELT", f)
for f in files("stabilitory-newing-BROTHER"): add("newing", "SN BROTHER", f)
for f in files("one-offs/ot-channel"): add("OT", f.stem.strip("♐ "), f)
for f in files(A / "Third YouTube"): add("third", re.split(r"[ ]", f.stem.strip("♐ "))[0], f)
for f in files("sources/web-finds/third-channel-live"): add("third", "AZO", f, "AZO 0 live")
for d in sorted((A / "Twitter").iterdir()):
    if d.is_dir(): 
        for f in some(files(d)): add("twitter2" if d.name.startswith("FMI") else "twitter1", d.name.replace(" series", ""), f)
    elif d.suffix in V: add("twitter1" if "574016" in d.name else "twitter2", d.stem.strip("♐ "), d)
# copies on YouTube of second-account tweets (so they went through both sites); other people's own videos; the rest are re-uploads of UFSC, not used
NAMED = {**{k: ("twitter2", "SECOND") for k in ("9tj_mZ8aAaE", "FC3TFXtwRKo", "r9Fsa2TjMXA", "ti-dVW442Q4", "vOra5i8zTsE")}, "_rWvYAIGyHo": ("twitter2", "STRAND"), "Zi-uLgHqHm0": ("twitter2", "STRAND"),
         "WDrP-kR5mFE": ("others", "TULLY"), "LktOEvuf53c": ("others", "unnamed 2021"), "3TwWqsNZkqc": ("others", "news film"), "gBwAFDbvBgs": ("others", "news clip"), "dlF3CK1TgOM": ("others", "LAN"), "eMac1rb_sY4": ("others", "WHR"), "uyC9p_vEv1E": ("others", "XR")}
for d in ("sources/web-finds/youtube-reuploads", "sources/web-finds/youtube-feb2016-coverage", "archive-org/youtube-VnKjjBgF3Vc", "sources/web-finds/youtube-stabilitory-newing-reupload"):
    for f in files(d): add(*NAMED.get(f.stem, ("copy", "copy")), f)
open("analysis/file-habits/files.tsv", "w").write("account\twork\titem\tpath\n" + "".join("\t".join(r) + "\n" for r in out))
import collections
c = collections.Counter((r[0], r[1]) for r in out); print(len(out)); print(dict(c))
