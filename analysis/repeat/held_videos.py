#!/usr/bin/env python3
"""Of the videos held here as files of their own, how many are in one of the two archives with the same content?

    nice python3 -I -B analysis/repeat/held_videos.py > analysis/repeat/held_videos.txt      from the project folder, a few minutes

Every file is compared with files.tsv and clips.tsv by size and checksum. The files are then sorted by account and title, because some videos are
held in two formats or twice. A video of the first channel is known by its full file name, since titles repeat there."""
import collections, csv, hashlib, re, zlib
from pathlib import Path
MEDIA = (".mp4", ".webm", ".mkv", ".m4a", ".mov"); known = set()
for name in ("files.tsv", "clips.tsv"):
    for r in csv.DictReader(open("analysis/repeat/" + name, encoding="utf-8"), delimiter="\t"): known.add((int(r["bytes"]), *r["checksum"].split(":")))
known.add((661450702, "crc32", "d3e6d562"))   # OR_110001, inside youtube1.7z of 2019: or_110001.txt
sizes = {k[0] for k in known}
FOLDERS = (("first-channel", "first"), ("First Youtube", "first"), ("ot-channel", "ot"), ("Third YouTube", "third"), ("Twitter/", "both Twitter accounts"), ("stabilitory", "stabilitory-newing"),
           ("Second YouTube", "second"), ("youtube2", "second"), ("brine", "second"), ("second-channel", "second"))
account = lambda p: next((b for a, b in FOLDERS if a in str(p)), "copies among the sources")
def title(n):
    t = re.sub(r"(?<=.)-[\w-]{11}$", "", re.sub(r"\.\w+$", "", n)); return re.sub("[\u2650\u2295\ufe0e]\\s*", "", t).strip()


files, videos = collections.Counter(), collections.defaultdict(list)
for top in ("one-offs", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "archive-org", "sources"):
    for p in sorted(Path(top).rglob("*")):
        if p.suffix not in MEDIA or not p.is_file() or (n := p.stat().st_size) not in sizes: continue
        sha, crc = hashlib.sha1(), 0
        with open(p, "rb") as f:
            while b := f.read(1 << 22): sha.update(b); crc = zlib.crc32(b, crc)
        if (n, "sha1", sha.hexdigest()) not in known and (n, "crc32", f"{crc:08x}") not in known: continue
        a = account(p); t = p.stem if a == "first" else "BRILL 49999, short" if "T52oX_Onz2A" in p.name else title(p.name); files[a] += 1; videos[a, t].append(p)
count = collections.Counter(a for a, _ in videos)
print("account: files with the content of a file in an archive, different titles among them")
for a in files: print(f"  {a:26s} {files[a]:7,} {count[a]:7,}")
print(f"  {'together':26s} {sum(files.values()):7,} {len(videos):7,}")
less = [k for k in videos if k[0].startswith("copies") or k[1] == "BERING"]
print("not among the creator's or the disputed accounts' videos counted on the page channels:", len(less), sorted(k[1] for k in less))
place = {r["position"] for r in csv.DictReader(open("transcripts/twitter/point-positions.csv", encoding="utf-8"))}; twice = sum("POINT series" in str(v[0]) for v in videos.values()) - len(place)   # these files are named by their time
print("clips of POINT saved a second time under another file name:", twice)
print("videos counted there that are in an archive:", f"{len(videos) - len(less) - twice:,}", "of the separate files counted in analysis/one-story/totals.txt; the remaining one is BRILL 37067, a copy from YouTube")
print("\nheld in more than one file:"); [print("  ", *k, len(v)) for k, v in videos.items() if len(v) > 1]
