"""Where every video is public: makes analysis/repeat/files.tsv (long videos, one row each) and clips.tsv (short clips).

    7z l -ba -slt "Unfavorable Semicircle Archive.rar" > RARLIST
    python3 -I analysis/repeat/make_table.py RARLIST > analysis/repeat/make_table.txt        from the project folder, about a minute

Every size and checksum is copied from the archives' own lists: the SHA-1 that archive.org publishes for each file of
unfavorablesemicircle_201912 (saved in listing/), and the CRC-32 that the .rar file holds for each file inside it.
Column "archive": 2019 is the item unfavorablesemicircle_201912, 2023 is the .rar in the item unfavorable-semicircle-archive.
get_files.py turns the two columns into an address. The .rar itself was compared with its published SHA-1. Then every video held by this project is looked up in those lists."""
import collections, csv, hashlib, json, re, sys, zlib
from pathlib import Path
ONE = "unfavorablesemicircle_201912"; TOP = "Unfavorable Semicircle Archive/"
MEDIA = (".mp4", ".webm", ".mkv", ".m4a", ".mov"); OUT = Path("analysis/repeat")
CLIPS = {"First Youtube/original unnamed series": "original-series", "First Youtube/BRILL series": "brill", "Second YouTube/BRILL series": "brill-50000"} | \
        {f"Twitter/{a} series": b for a, b in (("EL", "el"), ("RIA", "ria"), ("LEE", "lee"), ("CAB", "cab"), ("MUL", "mul"), ("April 10 Twitter", "april-10"), ("NIL", "nil"), ("POINT", "point"))}
WHERE = {"youtube2": "second", "stabilitory newing": "stabilitory-newing", "other": "ot", "First Youtube": "first", "Second YouTube": "second",
         "Third YouTube": "third (disputed)", "Twitter": "twitter", "Stabilitory Newing": "stabilitory-newing"}
key = lambda t: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", t)]


def title(name):                         # the title without symbol, video id or file ending
    t = re.sub(r"\.\w+$", "", name.split("/")[-1]); t = re.sub(r"(?<=.)-[\w-]{11}$", "", t)
    return re.sub(r"[\u2650\u2295]\s*", "", t).strip() or "(no title)"


def main():
    rows, clips, known = [], [], {}
    for x in json.load(open(OUT / f"listing/{ONE}.json"))["files"]:
        if x["source"] != "original" or not x["name"].endswith(MEDIA): continue
        known[int(x["size"]), "sha1", x["sha1"]] = x["name"]
        where = WHERE[x["name"].split("/")[0]]
        if re.match(r"BRILL 500\d\d$", title(x["name"])): clips.append(("brill-50000", "", title(x["name"])[6:], x["size"], "sha1:" + x["sha1"], "2019", x["name"]))
        else: rows.append((where, title(x["name"]), x["size"], "sha1:" + x["sha1"], "2019", x["name"]))
    season = {r["youtube_id"]: r["season"] for r in csv.DictReader(open("analysis/videos.csv")) if r["series"] == "unnamed"}
    known[661450702, "crc32", "d3e6d562"] = "youtube1.7z/OR_110001-Y-v7iJWWJlg.mp4"   # only in the packed first channel of the 2019 archive; or_110001.txt
    for part in open(sys.argv[1], encoding="utf-8").read().split("\n\n"):
        f = dict(l.split(" = ", 1) for l in part.splitlines() if " = " in l); p = f.get("Path", "")
        if not p.endswith(MEDIA) or f.get("Folder") == "+": continue
        p, n, crc = p.removeprefix(TOP), int(f["Size"]), f["CRC"].lower(); known[n, "crc32", crc] = p
        s = next((s for d, s in CLIPS.items() if p.startswith(d + "/")), None)
        if s == "brill-50000": continue                                 # the first archive has these too, as YouTube's WebM
        t = title(p)
        if s:
            v = re.search(r"-([\w-]{11})\.\w+$", p); num = (re.findall(r"\d+", t) or [""])[-1]
            clips.append((s, season.get(v[1], "") if v and s == "original-series" else "", num, n, "crc32:" + crc, "2023", p))
        else: rows.append((WHERE[p.split("/")[0]], t, n, "crc32:" + crc, "2023", p))
    rows.sort(key=lambda r: (r[0], key(r[1]), r[4])); clips.sort(key=lambda r: (r[0], key(r[1]), key(r[2]), r[6]))
    for name, head, data in (("files.tsv", "channel title bytes checksum archive path", rows), ("clips.tsv", "series season number bytes checksum archive path", clips)):
        with open(OUT / name, "w", encoding="utf-8") as f:
            f.write("\t".join(head.split()) + "\n"); f.writelines("\t".join(map(str, r)) + "\n" for r in data)
        print(f"{name}: {len(data)} rows, {sum(int(r[-4]) for r in data) / 1e9:.2f} GB")
    print("\nclips, by series: number, GB"); c = collections.defaultdict(list)
    for r in clips: c[r[0]].append(int(r[3]))
    for s, v in c.items(): print(f"  {s:16s} {len(v):6d}  {sum(v) / 1e9:.2f}")
    print("\nlong videos, by channel: titles, files, GB"); c = collections.defaultdict(list)
    for r in rows: c[r[0]].append((r[1], int(r[2])))
    for s, v in c.items(): print(f"  {s:20s} {len({a for a, _ in v}):4d} {len(v):4d}  {sum(b for _, b in v) / 1e9:.2f}")
    sizes = {k[0] for k in known}; print("\nheld by this project, and in neither archive with the same content:"); same = 0
    for top in ("one-offs", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "archive-org", "sources"):
        for p in sorted(Path(top).rglob("*")):
            if p.suffix not in MEDIA or not p.is_file(): continue
            n = p.stat().st_size
            if n in sizes:
                sha, crc = hashlib.sha1(), 0
                with open(p, "rb") as f:
                    while b := f.read(1 << 22): sha.update(b); crc = zlib.crc32(b, crc)
                if (n, "sha1", sha.hexdigest()) in known or (n, "crc32", f"{crc:08x}") in known: same += 1; continue
            if top == "archive-org" and "first-channel-clips" in p.parts and p.with_suffix(".mkv").exists(): continue   # an .mkv packed again as .mp4 for browsers
            print("  ", n, p)
    print("held and the same as a public file:", same)


main()
