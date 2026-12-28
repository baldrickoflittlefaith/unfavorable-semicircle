"""Links the videos held by this project into a folder, under the names that the programs of "Repeating the work" use.

    python3 -I analysis/repeat-page/gather.py NEWFOLDER        then give NEWFOLDER to run_page.py as FOLDER_OF_VIDEOS

Nothing is downloaded. The programs check every file against the checksum of the public one."""
import csv
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
new = Path(sys.argv[1])
new.mkdir(parents=True)
clips = root / "archive-org/first-channel-clips/original"
y2 = root / "archive-org/unfavorablesemicircle_201912/youtube2"
third = root / "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive"
one = root / "one-offs"
FILES = {
    "LOCK.mkv": one / "first-channel/\u2650LOCK-P5VLrA8M-Y8.mkv",
    "PORT.mp4": third / "Third YouTube/\u2650PORT.mp4",
    "DIFF.webm": third / "Third YouTube/\u2650DIFF.webm",
    "BRILL 49999.mp4": third / "Second YouTube/\u2650BRILL 49999.mp4",
    "STEM.webm": one / "second-channel/\u2650STEM-rlb7_ofpoSY.webm",
    "CULLET.mp4": one / "ot-channel/\u2650\u2650CULLET.mp4",
    "BREADTH-1.webm": y2 / "\u2650BREADTH 1-YjNPCIEXtEU.webm",
    "FEND 12-aHdHjDQxbOo.webm": y2 / "FEND 12-aHdHjDQxbOo.webm",
    "FOND 0-3a9LSIXuKNc.webm": y2 / "FOND 0-3a9LSIXuKNc.webm",
    "\u2650MAX_TEND MALFORM-rc__oa08k4Q.webm": one / "second-channel/\u2650MAX_TEND MALFORM-rc__oa08k4Q.webm",
    "917263.mp4": clips / "\u2650917263-4kixnzQ9wFQ.mp4",
    "Blueprint_Effect_Fire.uasset": root / "analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset",
}
with open(root / "analysis/repeat/clips.tsv", encoding="utf-8", newline="") as file:
    rows = [r for r in csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE) if r["series"] == "original-series"]
(new / "season8").mkdir()
for r in rows:
    name = Path(r["path"]).name
    if r["season"] == "8":
        FILES["season8/" + name] = clips / name
    if r["season"] == "25" or name.startswith("\u2650100453-"):
        FILES[name] = clips / name
for name, source in FILES.items():
    if source.exists():
        (new / name).symlink_to(source)
    else:
        print("not held:", name)
print(len(FILES), "files wanted")
