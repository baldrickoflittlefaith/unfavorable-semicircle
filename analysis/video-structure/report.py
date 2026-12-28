"""Sum up files.jsonl by group: python3 -I report.py files.jsonl.gz > summary.txt

To make WORKFOLDER (an empty folder, about 14 GB) for nal.py, from the project root, with
RAR="archive-org/unfavorable-semicircle-archive/Unfavorable Semicircle Archive.rar":
    7z l -slt "$RAR" | sed -n 's/^Path = //p' | grep '\\.mp4$' | grep -vE '/First Youtube/|/Twitter/' > WORKFOLDER/rar.want
    7z x -scsUTF-8 -oWORKFOLDER/rar-x "$RAR" @WORKFOLDER/rar.want
    7z x -oWORKFOLDER/yt1-x archive-org/unfavorablesemicircle_201912/youtube1.7z \\
        'unfavorable semicircle/OR_110001-*.mp4' 'unfavorable semicircle/*198571-CGNxb9vXLUw.mp4' \\
        'unfavorable semicircle/*606318-0TOjKREcViQ.mp4'
(those three are the only MP4 files in youtube1.7z that differ from every file in the RAR, by size and CRC.)
"""
import collections, gzip, json, sys

groups = collections.defaultdict(list)
seen, dups, errors, not264 = {}, collections.Counter(), [], []
for line in (gzip.open if sys.argv[1].endswith(".gz") else open)(sys.argv[1], "rt"):
    r = json.loads(line)
    if "error" in r:
        errors.append((r["path"], r["error"]))
        continue
    if r["md5"] in seen:
        dups[r["group"]] += 1
        continue
    seen[r["md5"]] = r["path"]
    if not {"avc1", "avc3"} & set(r["codecs"]):
        not264.append((r["group"], r["path"], r["codecs"]))
        continue
    groups[r["group"]].append(r)

pc = lambda a, b: "%.4f%%" % (100 * a / b) if a else "0"
short = lambda p: p.split("/extracted/")[-1]
total = collections.Counter()
for name in sorted(groups):
    rs = groups[name]
    n, by, where, sei, careless, handlers, types, boxes = (collections.Counter() for _ in range(8))
    prefix = zeros = size = 0
    for r in rs:
        n.update(r["nal_n"]); by.update(r["nal_bytes"]); where.update(r["where"]); sei.update(r["sei"])
        careless.update(r["careless"]); boxes.update(r["boxes"])
        handlers[" / ".join(r["handlers"])] += 1
        types.update(r["nal_n"].keys())
        prefix += r["prefix"]; zeros += r["zeros"]; size += r["size"]
    video = prefix + sum(by.values())
    pict = sum(by[str(k)] for k in range(1, 6))
    ext = by["14"] + by["20"]
    other = {k: v for k, v in by.items() if k not in ("1", "2", "3", "4", "5", "6", "12", "14", "20", "unparsed")}
    mkv = name[0] in "CMN"
    print("\n== " + name)
    print("files %d, copies left out %d, %d bytes" % (len(rs), dups[name], size))
    print("video track %d bytes: picture %s, types 14+20 %s, notes(6) %s, padding(12) %s, other %s, length numbers %s, unreadable %s"
          % (video, pc(pict, video), pc(ext, video), pc(by["6"], video), pc(by["12"], video),
             pc(sum(other.values()), video), pc(prefix, video), pc(by["unparsed"], video)))
    print("units by type:", dict(sorted(n.items(), key=lambda x: int(x[0]))), " bytes:", dict(by))
    print("files holding each type:", dict(types))
    print("zero bytes at the ends of units:", zeros)
    if not mkv:
        head = sum(v for k, v in where.items() if k.startswith("box ") or k == "mdat header")
        rest = {k: v for k, v in where.items() if k.startswith("other track")}
        print("whole file: video %s, audio %s, other tracks %s, headers %s, unreferenced %s, after last box %s"
              % (pc(where["video"], size), pc(where["audio"], size), pc(sum(rest.values()), size), pc(head, size),
                 pc(where["unreferenced in mdat"], size), pc(where["after last box"], size)))
        print("header boxes, bytes:", {k: v for k, v in where.items() if k.startswith("box ") or k == "mdat header"})
        gap = [r for r in rs if r["where"].get("unreferenced in mdat") or r["where"].get("after last box")]
        print("files with bytes no track points to, or after the last box:", len(gap))
        for r in gap[:30]:
            print("   ", short(r["path"]), "gaps (position, size):", r["gaps"], "after:", r["where"]["after last box"])
    print("careless scan, false 'type 14' hits by place:", dict(careless), "in",
          sum(1 for r in rs if r["careless"]), "files")
    print("handler names:", handlers.most_common(8), "(%d different)" % len(handlers))
    kinds = collections.Counter()
    for k, v in sei.items():
        kinds[json.loads(k)[0]] += v
    print("notes: %d different by type and readable text; counts by payload type %s" % (len(sei), dict(kinds)))
    for k, v in sei.most_common(30):
        print("    type %d, %d times: %r" % (*[json.loads(k)[0]], v, json.loads(k)[1][:200]))
    probs = [r for r in rs if r["problems"]]
    print("files with parsing problems:", len(probs))
    for r in probs[:20]:
        print("   ", short(r["path"]), r["problems"][:4])
print("\nnot H.264:", len(not264), not264[:10])
print("could not be read:", len(errors), [(short(p), e) for p, e in errors[:20]])
print("distinct H.264 files:", sum(len(v) for v in groups.values()))
