#!/usr/bin/env python3
"""How many of the held clips of BRILL say "A, B, C" instead of one character, counted from the transcripts.

    python3 -B analysis/letters-pages/count_abc.py > analysis/letters-pages/count_abc.txt        (from the project folder)

retranscribed.csv lists every held video of the first channel, brill-second-channel.csv BRILL 50000 to 50099 of the second.
Two more clips of BRILL are held and stand in neither: 37067, which says "8", and the short BRILL 49999, which says one character."""
import csv
read = lambda name: list(csv.DictReader(open(f"transcripts/{name}.csv", encoding="utf-8")))
first = [r["transcript"] for r in read("retranscribed") if r["title"].startswith("♐BRILL ") and r["title"][7:].isdigit()]
second = [r["transcript"] for r in read("brill-second-channel")]
for name, clips in (("first channel", first), ("BRILL 50000 to 50099", second), ("together", first + second)):
    print(f'{name}: {len(clips):,} clips, {sum(len(c) == 1 for c in clips):,} say one character and {clips.count("ABC")} say "A, B, C"')
