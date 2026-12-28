#!/usr/bin/env python3
"""Adds the public addresses of each video to web/manifest.json, for "More" in the player. build.py does it too; alone it takes a second.

    archive   the identical file at archive.org, from the list of files that tools/get_videos.py downloads
    posted    the video's name on YouTube, for those still there when the third channel was read (sources/web-finds/third-channel-live)
"""
import csv, json, re, sys
from pathlib import Path
from urllib.parse import unquote
import addresses

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "analysis/repeat-page"))
from get_files import address

# The archive of 2019 has these only inside youtube1.7z. The archive of 2023 gives out the same bytes (compared by CRC-32) as single files.
# OR 110001 is in neither as a single file.
UNPACKED = {"lock": "♐LOCK.mkv", "delock": "♐DELOCK.mp4", "nameless": "♐.mp4", "per": "♐PER.mp4", "brill-b": "♐BRILL B.mp4", "quot": "♐QUOT.mkv"}


def add(videos, routes):
    with open(ROOT / "tools/get_videos_lists/files.tsv", encoding="utf-8") as f:
        listed = {r["place"]: r for r in csv.DictReader(f, delimiter="\t")}
    live = json.loads((ROOT / "sources/web-finds/third-channel-live/channel.json").read_text(encoding="utf-8"))["videos"]
    plain = lambda title: re.sub(r"[^a-z0-9]+", "-", title.replace("♐", "").strip().lower())
    posted = {plain(v["title"]).replace("root-0", "root"): v["id"] for v in live}
    where = {unquote(r["url"]): r["path"] for r in routes}
    for v in videos:
        v.pop("archive", None), v.pop("posted", None)
        r = listed.get(where[unquote(v["src"]["original"].partition("?")[0])])
        if r and r["source"] in ("2019", "2023"):
            v["archive"] = address(r["source"], r["path"])
        elif v["coll"] == "one-offs" and v["slug"] in UNPACKED:
            v["archive"] = address("2023", "First Youtube/" + UNPACKED[v["slug"]])
        if v["coll"] == "one-offs" and v["slug"] in posted:
            v["posted"] = posted[v["slug"]]
    print(sum("archive" in v for v in videos), "videos with an address at archive.org,", sum("posted" in v for v in videos), "on YouTube; neither:",
          [v["slug"] for v in videos if not {"archive", "posted"} & v.keys()])


if __name__ == "__main__":
    source = HERE / "web/manifest.json"
    manifest = json.loads(source.read_text(encoding="utf-8"))
    add(manifest["videos"], addresses.load())
    addresses.dump(source, manifest)
