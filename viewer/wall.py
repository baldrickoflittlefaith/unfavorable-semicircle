#!/usr/bin/env python3
"""What the wall of clips knows about each clip beside its color: time, YouTube address, dots, the straightened order of five seasons, and the BRILL frames put together again.

    nice python3 viewer/timeline.py && nice python3 viewer/wall.py        # then build the wiki

Reads wall.json, which timeline.py wrote, and writes beside it:
  wall-times.bin   for each section in turn, for each cell: the time in seconds less that of the cell before (zigzag, 7 bits a byte), then runs of [cells, how the time is known]
  wall-dots.bin    one byte for each clip held, in the order of wall.rgb: the number of dots, 255 where they are not counted
  wall-ids/ID.txt  11 characters for each cell of a section on YouTube: the video's name there, spaces where it is not known
  wall-made.bin    BRILL clips not held but shown in longer videos (analysis/lost-frames): number (2 bytes), color (3), source (1), number of dots (1), and for each dot its place, row * 50 + column (2), and level (2)
  wall-more.json   the source and certainty of each row length, the straightened layouts, and the titles of listed videos nobody saved
"""
import csv, gzip, json, struct, sys
import numpy as np
import timeline as t
OUT, ROOT = t.OUT, t.ROOT
SOURCES = ["BRILL 49999", "N* BRILL", "BRINE, color only"]
LEAST = 28   # the rule of analysis/lost-frames for a dot
# How the row length of a section is known. The seasons' come from analysis/original-series/parts.tsv, the others from the pages of the series.
KNOWN = dict(brill="measured", el="measured", lee="measured", ria="weak", cab="count", mul="count", nil="measured", point="tried", **{"april-10": "nil"})
STRAIGHT = {"season-4": ("4", 92), "season-5": ("5", 100), "season-7": ("7b", 100), "season-16": ("16", 100), "season-17": ("17", 100)}


def main():
    walls = json.loads((OUT / "wall.json").read_text()); by = {s.id: s for s in t.series}
    for s in t.series: s.fill()
    rows = t.read("analysis/videos.csv"); tab = np.load(ROOT / "analysis/layout/tab.npz")   # the one dark dot of each clip of the original series
    dark = {(int(n), int(s)): int(d >= 15) for n, s, d in zip(tab["num"], tab["t"], tab["depth"]) if n >= 0}
    b = np.load(ROOT / "analysis/brill-dots/dots.npz"); brilldots = dict(zip(b["num"].tolist(), b["count"].tolist()))
    lost = {}
    for i, title in t.lost.items():
        if i not in t.held and (m := t.re.search(r"BRILL (\d+)$", title)) and int(m[1]) < 49999: lost[int(m[1])] = i
    brill = {int(r["number"]): r["youtube_id"] for r in rows if r["series"] == "brill"}
    late = {int(r["title"].split()[1]): r["youtube_id"] for r in t.read("transcripts/brill-second-channel.csv")}
    times, dots, more, unmatched = bytearray(), bytearray(), {}, 0
    (OUT / "wall-ids").mkdir(exist_ok=True)
    for w in walls:
        s, held = by[w["id"]], [i for a, n in w["runs"] for i in range(a, a + n)]; ids = None; m = more[w["id"]] = {}
        if w["id"].startswith("season"):
            k = int(w["id"][7:]); group = t.seasons[k]; when = [None] * w["n"]; ids = [None] * w["n"]; gone = {}
            order = order_of(group)
            for cell, i in zip(held, order):
                r = group[i]; when[cell] = (t.database.get(r["youtube_id"], int(r["time_utc_epoch"])), t.DB if r["youtube_id"] in t.database else t.FILE); ids[cell] = r["youtube_id"]
                d = dark.get((int(r["number"]), int(r["time_utc_epoch"]))); unmatched += d is None; dots.append(255 if d is None else d)
            for r in t.gone:   # as in timeline.py: listed, never saved
                span = [x[0] for x in when if x]
                if span[0] <= (at := t.sheet[r["youtube_id"]]) <= span[-1]: c = when.index(None); when[c] = (at, t.DB); ids[c] = r["youtube_id"]; gone[c] = int(float(r["title"]))
            if gone: m["gone"] = gone
        elif w["id"] == "april-10":
            of = {x[0]: x for x in s.v}; put = dict(zip(held, w["numbers"])); when = [None] * w["n"]
            for c, n in put.items(): when[c] = (of[n][2], of[n][3])
            for n, c in t.april.items(): when[c] = when[c] or (of[n][2], of[n][3]) if n in of else when[c]
        else:
            first = w["first"]; of = {x[0]: x for x in s.v}; when = [(of[first + i][2], of[first + i][3]) if first + i in of else None for i in range(w["n"])]
            if w["id"] == "brill": ids = [brill.get(i) or lost.get(i) for i in range(w["n"])]
            if w["id"] == "brill-50000": ids = [late.get(first + i) for i in range(w["n"])]
        if not w["id"].startswith("season"): dots.extend(brilldots.get(i, 255) if w["id"] == "brill" else 255 for i in held)
        if ids: (OUT / "wall-ids" / f"{w['id']}.txt").write_text("".join(i or " " * 11 for i in ids)); m["ids"] = sum(i is not None for i in ids)
        before, i, how = 0, 0, [255 if x is None else x[1] for x in when]
        for x in when:
            x = before if x is None else int(x[0]); t.varint(t.zig(x - before), times); before = x
        while i < len(how):
            j = i
            while j < len(how) and how[j] == how[i]: j += 1
            t.varint(j - i, times); times.append(how[i]); i = j
        m["how"] = KNOWN.get(w["id"], "none")
    for r in t.read("analysis/original-series/parts.tsv", "\t"):
        if r["part"] != "7a": more["season-" + r["part"].rstrip("b")]["how"] = r["width_is"]
    for id, (part, width) in STRAIGHT.items():   # a place for each clip held, as steps from the one before
        at = {r["youtube_id"]: int(r["position"]) for r in t.read(f"analysis/straighten2/season-{part}.csv")}; names = (OUT / "wall-ids" / f"{id}.txt").read_text(); w = next(x for x in walls if x["id"] == id)
        held = [names[i * 11:i * 11 + 11] for a, n in w["runs"] for i in range(a, a + n)]; early = [x for x in held if x not in at]; shift = -(-len(early) // width) * width   # season 7a comes first, as posted
        assert len(early) == (270 if id == "season-7" else 0), (id, len(early))
        place = [at[x] + shift if x in at else early.index(x) for x in held]; assert len(set(place)) == len(place), id
        more[id]["straight"] = dict(width=width, steps=[b - a for a, b in zip([0] + place, place)])
    made, kinds = bytearray(), {}
    for r in csv.DictReader((x for x in gzip.open(ROOT / "analysis/lost-frames/lost-frames.tsv.gz", "rt") if x[0] != "#"), delimiter="\t"):
        n = int(r["number"])
        if r["kind"] == "never" or n in brill or n == 37067: continue
        spots = [tuple(map(int, d.split(",")[:3])) for d in (r["dots"] or "").split()]; spots = [(y * 50 + x, v) for x, y, v in spots if abs(v) >= LEAST]
        made += struct.pack("<H5B", n, int(r["red"]), int(r["green"]), int(r["blue"]), SOURCES.index(r["source"].replace("colour", "color")), len(spots)); kinds[r["kind"], r["source"]] = kinds.get((r["kind"], r["source"]), 0) + 1
        for p, v in spots: made += struct.pack("<Hh", p, v)
    more["brill"]["made"] = SOURCES
    (OUT / "wall-times.bin").write_bytes(times); (OUT / "wall-dots.bin").write_bytes(dots); (OUT / "wall-made.bin").write_bytes(made); (OUT / "wall-more.json").write_text(json.dumps(more, separators=(",", ":")))
    print(len(times), "bytes of times;", len(dots), "clips, dots not matched for", unmatched, "of the original series;", len(made), "bytes of frames put together:", kinds)
    print("YouTube names:", {k: m["ids"] for k, m in more.items() if "ids" in m}); print("rows:", {k: m["how"] for k, m in more.items()}); print("listed, never saved:", {k: m["gone"] for k, m in more.items() if "gone" in m})


WHERE = {r["youtube_id"]: (r["part"], int(r["place"])) for r in t.read("analysis/original-series/parts/videos.tsv", "\t")}
def order_of(group): return sorted(range(len(group)), key=lambda i: WHERE[group[i]["youtube_id"]])   # the order of the wall


if __name__ == "__main__": sys.exit(main())
