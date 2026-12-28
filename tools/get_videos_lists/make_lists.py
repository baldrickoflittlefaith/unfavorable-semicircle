"""Makes the two lists of tools/get_videos.py from the files that this project holds. It is needed again only if files are added.

    python3 tools/get_videos_lists/make_lists.py        in the main folder of a complete copy; about a minute

files.tsv has one row for each file that is not in Git and can be downloaded:
    group, name        what the choices --channel and --name of get_videos.py compare
    place              where the programs of this project expect the file
    bytes, sha1        of the file held here
    source             2019: the archive of 2019. 2019-packed: inside youtube1.7z there. 2023: inside the packed archive of 2023.
                       web: an address of its own
    path               the path in the archive, or the address
    first, length      for 2023, the bytes of the packed archive that hold this file
series.tsv has one row for each long series of clips; the clips themselves are listed in analysis/repeat/clips.tsv.
Every video is compared with the lists of the two archives (analysis/repeat) by its size and checksum."""
import csv
import hashlib
import os
import re
import subprocess
import urllib.parse
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
A2019, A2023 = "archive-org/unfavorablesemicircle_201912/", "archive-org/unfavorable-semicircle-archive/"
CLIPS = "archive-org/first-channel-clips/"
TOP = "Unfavorable Semicircle Archive/"
PACKED = A2023 + "Unfavorable Semicircle Archive.rar"
WIKI = "sources/community-wiki/"
WIKI_ADDRESS = "https://raw.githubusercontent.com/ufscwiki/Unfavorable-Semicircle-Wiki/"
MNAT_ADDRESS = "https://raw.githubusercontent.com/MaheshNat/unfavorable-semicircle/61aed88866db27ba06088ecbbe7082c3dce85667/"
# Three pictures and a text of the community's wiki show personal details of somebody who may have nothing to do with the
# videos. They are left out here, as they are in Git.
PERSONAL = re.compile(r"/(withheld_1|withheld_2|withheld_3\.jpg)")
SERIES = {"original-series": ("first", CLIPS + "original/", ""), "brill": ("first", CLIPS + "brill/", ""),
          "brill-50000": ("second", A2019, "")}
for name, folder in (("april-10", "April 10 Twitter"), ("cab", "CAB"), ("el", "EL"), ("lee", "LEE"), ("mul", "MUL"),
                     ("nil", "NIL"), ("point", "POINT"), ("ria", "RIA")):
    SERIES[name] = ("twitter", A2023 + "extracted/" + TOP, f"Twitter/{folder} series/")


def number(data, at):
    """A whole number as RAR 5 writes it: seven bits a byte, the lowest first."""
    value = shift = 0
    while True:
        byte = data[at]
        value, shift, at = value | (byte & 127) << shift, shift + 7, at + 1
        if byte < 128:
            return value, at


def packed_places():
    """{path in the packed archive: (first byte, number of bytes)}, from the headers between the packed files."""
    found = {}
    with open(PACKED, "rb") as file:
        assert file.read(8) == b"Rar!\x1a\x07\x01\0"
        while len(start := file.read(12)) >= 7:
            at = file.tell() - len(start)
            size, i = number(start, 4)
            file.seek(at + i)
            head = file.read(size)
            kind, i = number(head, 0)
            flags, i = number(head, i)
            packed = 0
            if flags & 1:
                _, i = number(head, i)
            if flags & 2:
                packed, i = number(head, i)
            end = file.tell() + packed
            if kind == 2:                      # a file: flags, size, attributes, time, checksum, method, system, name
                more, i = number(head, i)
                _, i = number(head, i)
                _, i = number(head, i)
                i += 4 * bool(more & 2) + 4 * bool(more & 4)
                _, i = number(head, i)
                _, i = number(head, i)
                long, i = number(head, i)
                found[head[i:i + long].decode().removeprefix(TOP)] = (at, end - at)
            file.seek(end)
    return found


def checksums(path):
    sha1, crc32 = hashlib.sha1(), 0
    with open(path, "rb") as file:
        while block := file.read(1 << 20):
            sha1.update(block)
            crc32 = zlib.crc32(block, crc32)
    return sha1.hexdigest(), f"{crc32:08x}"


def table(name):
    with open(name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE))


def main():
    inside = packed_places()
    known = {}
    for row in table("analysis/repeat/files.tsv"):
        known.setdefault((int(row["bytes"]), row["checksum"]), []).append(row)
    committed = set(subprocess.run(["git", "ls-files", "-z"], capture_output=True, text=True, check=True).stdout.split("\0"))
    rows, left = [], []

    def add(group, name, place, source, path, sha1):
        first, length = inside[path] if source == "2023" else ("", "")
        rows.append((group, name, place, os.path.getsize(place), sha1, source, path, first, length))

    folders = ("one-offs", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", A2019 + "youtube2",
               A2023 + "extracted", A2023 + "extracted-brine-mp4")
    clips = {SERIES[r["series"]][1] + r["path"] for r in table("analysis/repeat/clips.tsv") if SERIES[r["series"]][0] != "first"}
    for folder in folders:
        for place in sorted(p.as_posix() for p in Path(folder).rglob("*") if p.is_file()):
            if place in clips:
                continue
            sha1, crc32 = checksums(place)
            size, base = os.path.getsize(place), os.path.basename(place)
            same = known.get((size, "sha1:" + sha1)) or known.get((size, "crc32:" + crc32))
            if place.startswith("one-offs/first-channel/"):
                add("first", re.sub(r"-.{11}\.\w+$", "", base).strip("♐") or "(no title)", place, "2019-packed", base, sha1)
            elif same:
                row = min(same, key=lambda r: (os.path.basename(r["path"]) != base, r["path"]))
                add(row["channel"].split()[0], row["title"], place, row["archive"], row["path"], sha1)
            elif place.endswith(".txt"):
                path = place.removeprefix(A2023 + "extracted/" + TOP)
                group = {"Twitter": "twitter", "Third YouTube": "third"}.get(path.split("/")[0], "documents")
                add(group, path.replace("/", " "), place, "2023", path, sha1)
            else:
                left.append(place)
    add("first", "youtube1.7z", A2019 + "youtube1.7z", "2019", "youtube1.7z", checksums(A2019 + "youtube1.7z")[0])
    for item, name in (("httpsdocs.google.comdocumentd1kyuh3ynvrngwsttixzateknyxwfwql8uq4scflnluxm",
                        "The Parallels of Unfavorable Semicircle and John Dee.pdf"),
                       ("youtube-VnKjjBgF3Vc", "VnKjjBgF3Vc.mp4"), ("youtube-VnKjjBgF3Vc", "VnKjjBgF3Vc.webp")):
        place = f"archive-org/{item}/{name}"
        add("documents", name, place, "web", f"https://archive.org/download/{item}/{urllib.parse.quote(name)}", checksums(place)[0])
    commit = Path(WIKI + "COMMIT.txt").read_text().split()[0]
    for place in sorted(p.as_posix() for p in Path(WIKI).rglob("*") if p.is_file()):
        if place not in committed and not PERSONAL.search(place):
            path = place.removeprefix(WIKI)
            add("community-wiki", os.path.basename(path), place, "web", WIKI_ADDRESS + commit + "/" + urllib.parse.quote(path),
                checksums(place)[0])
    for path in ("LICENSE", "README.md", "findings/connections.jsonl", "findings/findings.jsonl", "findings/series.jsonl",
                 "manifests/archive.json", "manifests/references.json"):      # the lists that programs here compare with
        place = "sources/mnat-github/repo/" + path
        add("documents", "mnat " + path, place, "web", MNAT_ADDRESS + path, checksums(place)[0])
    for row in table("sources/web-finds/INDEX.tsv"):
        place, address = "sources/web-finds/" + row["file"], row["original_address"]
        if place not in committed and os.path.isfile(place):
            if address.startswith("https://web.archive.org/web/"):
                stamp, original = address.removeprefix("https://web.archive.org/web/").split("/", 1)
                add("tomasf", os.path.basename(place), place, "web", f"https://web.archive.org/web/{stamp}id_/{original}",
                    checksums(place)[0])
            else:
                left.append(place)
    with open(HERE / "files.tsv", "w", encoding="utf-8", newline="\n") as file:
        print("group", "name", "place", "bytes", "sha1", "source", "path", "first", "length", sep="\t", file=file)
        for row in rows:
            print(*row, sep="\t", file=file)
    with open(HERE / "series.tsv", "w", encoding="utf-8", newline="\n") as file:
        print("series", "group", "folder", "first", "length", sep="\t", file=file)
        for name, (group, folder, path) in SERIES.items():
            places = [inside[p] for p in inside if path and p.startswith(path)]
            first = min((f for f, _ in places), default="")
            print(name, group, folder, first, max(f + n for f, n in places) - first if places else "", sep="\t", file=file)
    print(f"{len(rows)} files listed. Held, but with no address:", *left, sep="\n  ")


if __name__ == "__main__":
    main()
