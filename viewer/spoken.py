#!/usr/bin/env python3
"""Add the spoken letters and digits to the Composites tab, one pixel per video.

Reads ../transcripts, and the seasons in ../analysis/videos.csv, and writes composites/spoken/*.sym: one byte per video in
series order, 0-25 for A-Z, 26-35 for 0-9, 255 where no single character is known.
Updates web/manifest.json and routes.json, so run it after composites.py (rebuild.sh does)."""
import csv, json, re
from pathlib import Path
import addresses

HERE = Path(__file__).resolve().parent
TEXT = HERE.parent / "transcripts"
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"


def series():
    with open(TEXT / "retranscribed.csv", encoding="utf-8") as f:
        rows = {r["youtube_id"]: r for r in csv.DictReader(f)}
    brill = {int(m[1]): r["transcript"] for r in rows.values() if (m := re.fullmatch(r"♐BRILL (\d+)", r["title"]))}
    yield "brill", "♐ BRILL", [brill.get(i, "") for i in range(max(brill) + 1)]
    yield "nil", "♐ NIL", (TEXT / "nil.txt").read_text().strip()
    yield "point", "♐ POINT", (TEXT / "point.txt").read_text().strip()
    seasons = {}
    with open(HERE.parent / "analysis/videos.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["series"] == "unnamed":
                seasons.setdefault(int(r["season"]), []).append(rows[r["youtube_id"]]["transcript"])
    yield "unnamed", "Original series, all", [t for s in sorted(seasons) for t in seasons[s]]
    for s, texts in sorted(seasons.items()):
        used = {t for t in texts if len(t) == 1}
        if sum(len(t) == 1 for t in texts) >= 200:
            kind = ", 0 and 1 only" if used <= set("01") else ", digits only" if used <= set("0123456789") else ""
            yield f"season-{s}", f"Original series, season {s}{kind}", texts


def main():
    out = HERE / "composites" / "spoken"
    out.mkdir(exist_ok=True)
    routes = addresses.load(without="/spoken/")
    manifest = json.loads((HERE / "web" / "manifest.json").read_text())
    manifest["spoken"] = []
    for key, title, texts in series():
        data = bytes(LETTERS.index(t) if len(t) == 1 and t in LETTERS else 255 for t in texts)
        (out / f"{key}.sym").write_bytes(data)
        # No likely widths: no spacing stood out from shuffled copies.
        manifest["spoken"].append(dict(key=key, title=title, pixels=dict(src=addresses.add(routes, out / f"{key}.sym", f"/spoken/{key}.sym"), frames=len(data), widths=[])))
        print(key, len(data), "videos,", data.count(255), "without a character")
    addresses.save(routes)
    addresses.dump(HERE / "web" / "manifest.json", manifest)


main()
