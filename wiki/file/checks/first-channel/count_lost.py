"""Counts how many videos of the first channel are lost, from two lists of February 2016.
Written to be read.

    python3 count_lost.py database.html list.xlsx videos.csv

WHAT IT SHOWS. 1. Of the 48,262 videos of the original series that a list of February 23, 2016,
names, all but three are held. 2. The series BRILL had reached number 40220 when the channel was
closed, and about 10,850 of its videos are lost.

THE FILES.
database.html  The page "Video Database" of a site that followed the channel, as the Internet
   Archive saved it on February 26, 2016, hours after the closure:
   https://web.archive.org/web/20160226003608/http://unfavorablesemicircle.com/database
   It states how many videos the channel had and names the last twenty.
list.xlsx      The list of all videos without BRILL, made by its_safer_indoors while the channel was
   still open. It is the Google sheet
   https://docs.google.com/spreadsheets/d/1v8QMBkjsxCse_YTTr43XZuveiKoI1WFXkir3EXdn5Kk
   saved as .xlsx, which is a packed folder of text files.
videos.csv     The videos held, from this wiki. A line has the number, the address and the checksum
   of the sound of one video.

HOW. A video on YouTube has an address of eleven characters that no other video has. The addresses
of both lists are compared. BRILL is counted as what is left of the database's total without the
original series and the ten videos of other names (OTHERS).

GIVEN. The ten other names. That the database's total is complete. The database counted the videos
itself, and whether it missed any cannot be tested. The number of lost videos may therefore be a
little too low.

CONTROL. Each address must stand beside the same number in both lists. If the addresses are moved
by one line, one in forty does, because many numbers were used more than once.

EXPECTED. 48,259 of 48,262 held, without 337276, 450261 and 819728; no video held that the list
lacks. BRILL: 40,010 posted, 29,158 held, 10,852 not among them. One of these, 37067, survives in
a recording. The last video is BRILL 40220.

Needs Python 3 only. The tables are read as text, and nothing in them is run.
"""
import csv
import os
import re
import sys
import zipfile

# The videos of the first channel that belong neither to BRILL nor to the original series
OTHERS = ("the video without a name", "BRILL B", "DELOCK", "LOCK", "OR (four videos)", "PER",
          "QUOT")
OTHER_VIDEOS = 10


def database_page(name):
    """The total that the page states, and the titles of the last videos."""
    with open(name, encoding="utf-8", errors="replace") as file:
        page = file.read()
    total = re.search(r"There are over\D*(\d+)", page)
    if not total:
        sys.exit(f"{name!r} is not the page of the database.")
    titles = re.findall(r"BRILL\s+(\d+)", page)
    return int(total[1]), sorted({int(number) for number in titles})


def list_of_2016(name):
    """Address -> number, from the first two columns of the sheet."""
    with zipfile.ZipFile(name) as folder:
        words = folder.read("xl/sharedStrings.xml").decode("utf-8")
        sheet = folder.read("xl/worksheets/sheet1.xml").decode("utf-8")
    words = ["".join(re.findall(r"<t[^>]*>([^<]*)</t>", word))
             for word in re.findall(r"<si>(.*?)</si>", words, re.S)]
    found = {}
    # Column A holds the number, column B a reference to the table of words
    for number, word in re.findall(r'<c r="A\d+"[^>]*><v>([\d.]+)</v></c>'
                                   r'<c r="B\d+"[^>]*t="s"><v>(\d+)</v>', sheet):
        if re.fullmatch(r"[\w-]{11}", words[int(word)]):
            found[words[int(word)]] = int(float(number))
    return found


def main(database, sheet, table):
    total, last = database_page(database)
    listed = list_of_2016(sheet)
    with open(table, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    held = {row["youtube_id"]: int(row["number"]) for row in rows if row["series"] == "unnamed"}
    brill = {int(row["number"]) for row in rows if row["series"] == "brill"}

    print(f"1. the original series: {len(listed):,} videos in the list, {len(held):,} held, "
          f"{len(held.keys() & listed.keys()):,} in both")
    missing = sorted(listed[address] for address in listed.keys() - held.keys())
    print(f"   listed but not held: {', '.join(map(str, missing))}")
    print(f"   held but not listed: {len(held.keys() - listed.keys())}")
    both = [address for address in listed if address in held]
    same = sum(listed[address] == held[address] for address in both)
    moved = sum(listed[address] == held[other] for address, other in zip(both, both[1:]))
    print(f"   the same number beside the address: {same:,} of {len(both):,}")
    print(f"   CONTROL, addresses moved by one line: {moved:,}")

    print(f"\n2. BRILL: the database names {last[0]} to {last[-1]} as the last ones")
    posted = total - len(listed) - OTHER_VIDEOS
    print(f"   {total:,} videos in all - {len(listed):,} - {OTHER_VIDEOS} of other names "
          f"= {posted:,} of BRILL")
    print(f"   {len(brill):,} are held, from {min(brill)} to {max(brill)}. Not held: "
          f"{posted - len(brill):,}")
    print(f"   Numbers up to {last[-1]}: {last[-1] + 1:,}, so {last[-1] + 1 - posted} of them "
          "never had a video.")
    print(f"   {max(brill) + 1 - len(brill)} numbers are missing up to {max(brill)}; "
          f"{last[-1] - max(brill):,} numbers follow it")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    for file_name in sys.argv[1:]:
        if not os.path.isfile(file_name):
            sys.exit(f"There is no file {file_name!r} in this folder. Run the program without a "
                     "file name to read where the files come from.")
    main(*sys.argv[1:])
