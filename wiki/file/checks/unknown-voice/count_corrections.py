"""Counts how many entries of the older transcripts were corrected and filled. Written to be read.

    python3 count_corrections.py retranscribed.csv

GIVEN. The table retranscribed.csv has one row for each saved clip: what the older transcripts said
(old_transcript), what the comparison with the recording gave (transcript), and a fingerprint of
the sound (audio_md5).

HOW. The two texts of each row are compared. The column "status", in which the result was noted at
the time, is not used.

CONTROL. Clips with the same fingerprint play exactly the same sound and must have the same text.
The program counts the sounds that have more than one text, in the new and in the older transcripts.

EXPECTED. 77,423 clips: 9,595 corrected, 11,542 blanks filled, 56,280 unchanged, 6 still blank. No
sound has more than one text, in the new or in the older transcripts. The control therefore finds
mistakes in single clips, but not a sound that was heard wrongly every time.

NOT SHOWN. That the new texts are right. one_recording.py compares any clips with the table.

Needs Python 3 only.
"""
import collections
import csv
import os
import sys


def sounds_with_two_texts(rows, column):
    texts = collections.defaultdict(set)
    for row in rows:
        if row[column]:
            texts[row["audio_md5"]].add(row[column])
    return sum(len(found) > 1 for found in texts.values()), len(texts)


def main(name):
    with open(name, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    count = collections.Counter()
    for row in rows:
        old, new = row["old_transcript"], row["transcript"]
        if old == new:
            count["blank in both" if not old else "the same"] += 1
        elif not old:
            count["blank before, now filled"] += 1
        else:
            count["corrected"] += 1
    print(f"{len(rows):,} clips")
    for kind, number in count.most_common():
        print(f"   {kind}: {number:,}")
    for title, column in (("new", "transcript"), ("older", "old_transcript")):
        double, sounds = sounds_with_two_texts(rows, column)
        print(f"CONTROL, {title} transcripts: {double:,} of {sounds:,} different sounds "
              "have more than one text")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r} in this folder.")
    main(sys.argv[1])
