"""Downloads videos of Unfavorable Semicircle from the Internet Archive and checks each one.
Needs Python 3 only.

    python3 get_files.py files.tsv LOCK                          one long video, by its title
    python3 get_files.py files.tsv "FEND 12" --archive 2019      one copy, where both archives have it:
                                                                 2019 as YouTube's WebM, 2023 as MP4
    python3 get_files.py files.tsv "BRINE *"                     all videos whose title fits
    python3 get_files.py clips.tsv original-series --season 25   short clips: a series, and if wanted a
                                                                 season or --number
    ... --list                                                   only says what would be downloaded

files.tsv and clips.tsv are the two lists beside this program on the wiki's page "Repeating the work". They
were made from the archives' own file lists. The files are saved in the current folder. A file that is there
already is only checked, and a download that was broken off is continued.

tools/get_videos.py, which fills a whole copy of the project, uses the functions of this program.
"""
import argparse
import csv
import fnmatch
import hashlib
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib

PROGRAM = "get_files.py (Python)"  # what the servers are told. No person and no address
SILENCE = 60                       # a download that is silent for this many seconds is broken off
PAUSE = "the server asks for a pause"
WAITS = (5, 20, 60)                # seconds before the second, third and fourth try

ITEM_2019 = "https://archive.org/download/unfavorablesemicircle_201912/"
# The second archive is one packed file of 12.8 GB. archive.org hands out single files from inside it here.
ITEM_2023 = "https://archive.org/download/unfavorable-semicircle-archive/Unfavorable%20Semicircle%20Archive.rar/"


def address(archive, path):
    if archive == "2019":
        return ITEM_2019 + urllib.parse.quote(path)
    return ITEM_2023 + urllib.parse.quote("Unfavorable Semicircle Archive/" + path, safe="")


def is_good(name, size, checksum):
    kind, wanted = checksum.split(":")
    if os.path.getsize(name) != size:
        return False
    sha1, crc32 = hashlib.sha1(), 0
    with open(name, "rb") as file:
        while block := file.read(1 << 20):
            sha1.update(block)
            crc32 = zlib.crc32(block, crc32)
    return wanted == (sha1.hexdigest() if kind == "sha1" else f"{crc32:08x}")


def download(url, name, size, first=0, progress=None):
    """Saves SIZE bytes of the file at URL, from byte FIRST on. What has arrived stays in NAME.part, and the next try
    goes on from there. Returns "" if everything arrived, otherwise the reason why not."""
    part, waits = name + ".part", list(WAITS)
    while True:
        have = os.path.getsize(part) if os.path.exists(part) else 0
        if have > size:
            os.remove(part)
            continue
        if have == size and os.path.exists(part):
            os.replace(part, name)
            return ""
        request = urllib.request.Request(url, headers={"User-Agent": PROGRAM})
        if have or first:
            request.add_header("Range", f"bytes={first + have}-{first + size - 1}")
        pause = 0
        try:
            with urllib.request.urlopen(request, timeout=SILENCE) as answer, open(part, "ab") as out:
                if request.has_header("Range") and answer.status != 206:
                    if first:
                        return "the server does not give out parts of this file"
                    out.truncate(0)                        # it sends the file from the beginning again
                while block := answer.read(1 << 18):
                    out.write(block)
                    if progress:
                        progress(len(block))
            reason = "the connection ended early"
        except urllib.error.HTTPError as error:
            reason = str(error)
            if error.code in (401, 403, 404, 410):
                return reason
            asked = error.headers.get("Retry-After", "")   # the server says when to come back, and is obeyed
            pause = int(asked) if asked.isdigit() else 0
            if pause > 900:
                return f"{PAUSE} of {pause // 60} minutes. Start again after that"
        except OSError as error:
            reason = str(error)
        arrived = os.path.getsize(part) if os.path.exists(part) else 0
        if arrived == size:
            continue
        if arrived - have > 1 << 24:                       # it went well for a while: count the tries afresh
            waits = list(WAITS)
        if not waits:
            return reason
        time.sleep(max(pause, waits.pop(0)))


def fetch(row, name):
    """One file of the lists. True if it arrived."""
    reason = download(address(row["archive"], row["path"]), name, int(row["bytes"]))
    if reason:
        print("       ", name, "not received:", reason, flush=True)
    time.sleep(0.5)                                        # one at a time, and not in a hurry
    return not reason


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("table")
    parser.add_argument("name")
    for option in ("--season", "--number", "--archive", "--channel"):
        parser.add_argument(option)
    parser.add_argument("--list", action="store_true")
    wanted = parser.parse_args()

    with open(wanted.table, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE))
    rows = [row for row in rows if fnmatch.fnmatchcase(row.get("title") or row.get("series"), wanted.name)]
    for column in ("season", "number", "archive", "channel"):
        value = getattr(wanted, column)
        if value is not None:
            rows = [row for row in rows if row.get(column) == value]
    print(len(rows), "files,", round(sum(int(row["bytes"]) for row in rows) / 1e6, 1), "MB")

    bad = 0
    for row in rows:
        name = os.path.basename(row["path"])
        if wanted.list:
            print(f"{int(row['bytes']):>12}  {row['checksum']}  {address(row['archive'], row['path'])}")
            continue
        if not os.path.exists(name) and not fetch(row, name):
            bad += 1
            continue
        good = is_good(name, int(row["bytes"]), row["checksum"])
        bad += not good
        print("ok     " if good else "WRONG  ", name, flush=True)
    if bad:
        sys.exit(f"{bad} files were not received, or are not what the archive's list says. "
                 "Delete the wrong ones and start again.")


if __name__ == "__main__":
    main()
